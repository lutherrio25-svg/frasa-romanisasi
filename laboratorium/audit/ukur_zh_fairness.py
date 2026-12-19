# -*- coding: utf-8 -*-
r"""UKUR ZH FAIRNESS — audit anomali mutu romanisasi zh (bench domain lirik).

Bench uji_domain_lirik.py memberi token-F1 ~0 untuk zh. Dugaan: sebagian besar
anomali berasal dari GAYA (spasi antar suku kata, tanda nada, kapitalisasi,
apostrof pemisah suku kata) bukan semata mutu. Skrip ini menghitung dua metrik
per baris lalu merata-ratakan (makro per baris, sama seperti bench):

  (a) token-F1  : identik dengan bench — token = [^\W\d_]+ dilipat huruf kecil,
                  F1 dari irisan Counter token (multiset).
  (b) fairness-F1 (karakter): normalisasi gaya dulu —
                  - buang SEMUA spasi,
                  - lipat tanda nada pinyin: NFKD lalu buang combining marks
                    (āáǎà->a, ēéěè->e, ǖǘǚǜü->u/v setara, dst),
                  - huruf kecil,
                  - lipat apostrof: varian ’ ` ´ ʼ -> ' lalu BUANG (apostrof
                    hanya pemisah suku kata bergaya),
                  lalu F1 dari irisan Counter KARAKTER.

Data: hasil/bench-kamus/domain-lirik/zh.jsonl — pasangan [asli, rom mesin
(romanisasi_baris), rom rujukan manusia (LyricsTranslate)] disusun persis
seperti bench (dict (versi,baris) -> teks, entri terakhir menang).

Keluaran: cetak 5 contoh pertama apa adanya, tabel per baris, lalu rata-rata
token-F1 dan fairness-F1. Tidak menulis/mengubah file apa pun.

Pakai: python laboratorium/audit/ukur_zh_fairness.py
"""
import io
import os
import re
import sys
import json
import unicodedata
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris  # mesin romanisasi yang sama dengan bench

D = os.path.join(R, "hasil", "bench-kamus", "domain-lirik")
F_DATA = os.path.join(D, "zh.jsonl")

APOSTROF = "\u2019\u2018\u02bc\u0060\u00b4\u2032"


def tok(s):
    """Tokenisasi IDENTIK dengan bench uji_domain_lirik.py."""
    return [w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]


def f1_counter(kandidat, rujukan):
    """F1 dari irisan dua Counter (multiset)."""
    kc, rc = Counter(kandidat), Counter(rujukan)
    sama = sum((kc & rc).values())
    p = sama / max(sum(kc.values()), 1)
    r = sama / max(sum(rc.values()), 1)
    f = 2 * p * r / max(p + r, 1e-9)
    return r, p, f


def token_f1(kandidat, rujukan):
    return f1_counter(tok(kandidat), tok(rujukan))


def normalisasi_fairness(s):
    """Hilangkan gaya: spasi, tanda nada (NFKD + buang combining marks),
    kapitalisasi, apostrof. Sisakan karakter apa adanya (tanda baca ikut)."""
    for a in APOSTROF:
        s = s.replace(a, "")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower()
    s = re.sub(r"\s+", "", s)
    return s


def fairness_f1(kandidat, rujukan):
    return f1_counter(normalisasi_fairness(kandidat), normalisasi_fairness(rujukan))


# ---- kumpulkan pasangan [asli, rom mesin, rom rujukan] persis seperti bench ----
rows = [json.loads(l) for l in io.open(F_DATA, encoding="utf-8")]
pasangan = []
for rec in rows:
    asli = {(v, l): x for v, l, x in rec["asli"]}
    rom = {(v, l): x for v, l, x in rec["romanisasi"]}
    for kunci, teks_asli in asli.items():
        if kunci in rom:
            pasangan.append((teks_asli, romanisasi_baris(teks_asli, "zh"), rom[kunci]))

print("dataset: %s | lagu=%d | pasangan baris=%d" % (F_DATA, len(rows), len(pasangan)))
print()
print("== 5 CONTOH PERTAMA (apa adanya) ==")
for a, m, r in pasangan[:5]:
    print("asli      :", a)
    print("rom mesin :", m)
    print("rom rujuk :", r)
    print("---")

print()
print("== SKOR PER BARIS ==")
print("%-4s %-8s %-8s  %s" % ("n", "tokF1", "fairF1", "asli"))
tot_tok = tot_fair = 0.0
for i, (a, m, r) in enumerate(pasangan, 1):
    _rt, _pt, ft = token_f1(m, r)
    _rf, _pf, ff = fairness_f1(m, r)
    tot_tok += ft
    tot_fair += ff
    print("%-4d %-8.3f %-8.3f  %s" % (i, ft, ff, a[:24]))

n = len(pasangan)
print()
print("== RATA-RATA (makro per baris, n=%d) ==" % n)
print("token-F1     : %.4f" % (tot_tok / max(n, 1)))
print("fairness-F1  : %.4f" % (tot_fair / max(n, 1)))

# ---- rincian jujur: pisahkan baris yang rujukannya BUKAN latin ----
# (beberapa lagu di dataset punya rujukan romanisasi bergaya Sirilik —
#  itu artifak dataset, bukan mutu mesin)
SIRILIK = re.compile(r"[\u0400-\u04FF]")
lat = [p for p in pasangan if not SIRILIK.search(p[2])]
cyr = [p for p in pasangan if SIRILIK.search(p[2])]
print()
print("== RINCIAN SUBSET (per SKRIP aksara rujukan) ==")
for nama, sub in (("rujukan LATIN  ", lat), ("rujukan SIRILIK", cyr)):
    if not sub:
        continue
    tk = sum(token_f1(m, r)[2] for _a, m, r in sub) / len(sub)
    ff = sum(fairness_f1(m, r)[2] for _a, m, r in sub) / len(sub)
    print("%s n=%-3d token-F1=%.4f fairness-F1=%.4f" % (nama, len(sub), tk, ff))
