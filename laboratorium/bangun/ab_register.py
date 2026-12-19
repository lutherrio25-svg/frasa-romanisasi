# -*- coding: utf-8 -*-
"""ab_register.py — A/B deteksi register pada 60 tahanan hold-out per bahasa.
A = FRASA_GAYA=baku [baseline], B = auto [deteksi register sumber + sinonim-lisan].
Hold-out = 60 pasangan pertama korpus-paralel per bahasa [sama dgn tahanan kejar_bench].
Metrik sama dgn bench: recall/prec/bigram token Indonesia vs referensi.
Pakai: python laboratorium/bangun/ab_register.py [kode ...]
"""
import io, os, re, sys, json
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(R, "mesin"))
os.environ["TERJEMAH_ONLINE"] = "0"
os.environ["FRASA_CEPAT"] = "0"
BAHASA = sys.argv[1:] or ["th", "ja", "zh", "ko", "vi", "tl", "ms", "ru"]


def baca_paralel(kode):
    pasangan, lihat = [], set()
    for nama in ("%s.jsonl" % kode, "dump-%s.jsonl" % kode):
        p = os.path.join(R, "laboratorium", "korpus-paralel", nama)
        if not os.path.isfile(p):
            continue
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            try:
                d = json.loads(ln)
            except Exception:
                continue
            s = (d.get("s") or "").strip()
            r = (d.get("r") or "").strip()
            if s and r and s not in lihat:
                lihat.add(s)
                pasangan.append((s, r))
        if len(pasangan) >= 60:
            break
    return pasangan


tok = lambda s: Counter(w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE))


def bigram(s):
    w = [x.lower() for x in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]
    return set(zip(w, w[1:]))


import terjemahan as T


def ukur(uji, kode, mode):
    os.environ["FRASA_GAYA"] = mode
    n = 0
    sr = sp = sb = 0.0
    keluar = []
    for s, r in uji:
        out = T.terjemahkan(s, kode, target="id")
        keluar.append(out)
        a, b = tok(out), tok(r)
        irs = sum((a & b).values())
        sr += irs / max(1, sum(b.values()))
        sp += irs / max(1, sum(a.values()))
        bo, br = bigram(out), bigram(r)
        sb += (2 * len(bo & br) / (len(bo) + len(br))) if (bo or br) else 0.0
        n += 1
    n = max(1, n)
    return sr / n, sp / n, sb / n, keluar


tot_n = 0
ta = [0.0, 0.0, 0.0]
tb = [0.0, 0.0, 0.0]
tot_santai = tot_ubah = 0
print("=== A/B DETEKSI REGISTER [60 tahanan per bahasa] ===")
for kode in BAHASA:
    uji = baca_paralel(kode)[:60]
    if not uji:
        print("%-3s TANPA DATA hold-out" % kode)
        continue
    ra, pa, ba_, oa = ukur(uji, kode, "baku")
    rb, pb, bb_, ob = ukur(uji, kode, "auto")
    n = len(uji)
    msantai = sum(1 for s, _ in uji if T.deteksi_register(kode, s) == "santai")
    ubah = sum(1 for x, y in zip(oa, ob) if x != y)
    tot_n += n
    for i, v in enumerate((ra, pa, ba_)):
        ta[i] += v * n
    for i, v in enumerate((rb, pb, bb_)):
        tb[i] += v * n
    tot_santai += msantai
    tot_ubah += ubah
    print("%-3s n=%d | A rec %.3f prec %.3f bigram %.3f | B rec %.3f prec %.3f bigram %.3f | "
          "mode santai %d/%d | keluaran berubah %d"
          % (kode, n, ra, pa, ba_, rb, pb, bb_, msantai, n, ubah))
if tot_n:
    print("TOTAL n=%d | A rec %.3f prec %.3f bigram %.3f | B rec %.3f prec %.3f bigram %.3f | "
          "mode santai %d/%d | keluaran berubah %d"
          % (tot_n, ta[0] / tot_n, ta[1] / tot_n, ta[2] / tot_n,
             tb[0] / tot_n, tb[1] / tot_n, tb[2] / tot_n, tot_santai, tot_n, tot_ubah))
