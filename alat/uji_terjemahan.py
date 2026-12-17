# -*- coding: utf-8 -*-
"""Bench mesin terjemahan TANPA LLM vs terjemahan manusia (Tatoeba ber-ID).
Kunci jawaban: 03/padanan-kalimat-tatoeba.md baris ber-pasangan (ind).
Metrik: recall/precision token Indonesia (multiset) + cocok-persis.
Keluaran: hasil/bench-kamus/uji-terjemahan.log
Pakai: python uji_terjemahan.py"""
import io, os, re, sys
try:
    import sacrebleu
except Exception:
    sacrebleu = None
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from collections import Counter
from terjemahan import terjemahkan
TARGET = "en" if "--en" in sys.argv else "id"
TANDA = "(eng)" if TARGET == "en" else "(ind)"

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
F = os.path.join(_ROOT, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")
LOG = os.path.join(_ROOT, "hasil", "bench-kamus", "uji-terjemahan%s.log" % ("" if TARGET == "id" else "-en"))
KODE = {"Thai": "th", "Japanese": "ja", "Chinese": "zh", "Korean": "ko", "Vietnamese": "vi", "Tagalog": "tl",
        "Malay": "ms", "Russian": "ru"}
tok = lambda s: Counter(w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE))
def bigram(s):
    w = [x.lower() for x in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]
    return set(zip(w, w[1:]))

baris = io.open(F, encoding="utf-8").read().splitlines()
kode = None
uji = []
seen = set()   # [audit-4.1] dedupe (kode, sumber): korpus ms berisi 10
               # kalimat diulang 10x [100/109 baris] -> rerata jangan dikunci
for ln in baris:
    m = re.match(r"^## \d+\. (\w+)", ln)
    if not m:
        m = re.match(r"^### (\w+)", ln)          # seksi tambahan: '### thai (tambahan)'
    if m:
        nama = m.group(1)
        kode = KODE.get(nama) or KODE.get(nama.capitalize())
        continue
    if not ln.startswith("|") or TANDA not in ln or kode in (None, "id", "en"):
        continue
    sel = [c.strip() for c in ln.strip().strip("|").split("|")]
    if len(sel) >= 5 and sel[0].isdigit():
        kunci_uji = (kode, sel[1])
        if kunci_uji in seen:
            continue
        seen.add(kunci_uji)
        uji.append((kode, sel[1], sel[3]))
print("pasangan (ind) terbaca: %d" % len(uji), flush=True)

keluaran = ["# Uji mesin terjemahan TANPA LLM (rute bank kata) vs terjemahan manusia",
            "# kunci jawaban: padanan-kalimat-tatoeba.md baris %s · %d pasangan · target=%s" % (TANDA, len(uji), TARGET), ""]
per = {}
per_kal = {}
tot_r = tot_p = tot_sama = tot_n = tot_bi = 0
for kode, src, ref in uji:
    out = terjemahkan(src, kode, target=TARGET)
    a, b = tok(out), tok(ref)
    irs = sum((a & b).values())
    r = irs / max(sum(b.values()), 1)
    p = irs / max(sum(a.values()), 1)
    sama = int(out.strip().lower() == ref.strip().lower())
    bo, br = bigram(out), bigram(ref)
    fbi = (2 * len(bo & br) / (len(bo) + len(br))) if (bo or br) else 0.0
    n, sr, sp, ss, sb = per.get(kode, (0, 0.0, 0.0, 0, 0.0))
    per[kode] = (n + 1, sr + r, sp + p, ss + sama, sb + fbi)
    per_kal.setdefault(kode, []).append((out, ref))
    tot_r += r; tot_p += p; tot_sama += sama; tot_n += 1; tot_bi += fbi
    keluaran.append("[%s] sumber : %s" % (kode, src))
    keluaran.append("        mesin   : %s" % out)
    keluaran.append("        manusia : %s   (recall %.2f prec %.2f%s)" % (ref, r, p, " · PERSIS" if sama else ""))

keluaran += ["", "=== REKAP ==="]

def _skor_korpus(pas):
    """sacreBLEU + chrF korpus per bahasa [kosong bila sacrebleu absen]."""
    if sacrebleu is None or not pas:
        return "", ""
    h = [x for x, _ in pas]
    rf = [y for _, y in pas]
    return (" · sacreBLEU %.1f" % sacrebleu.corpus_bleu(h, [rf]).score,
            " · chrF %.1f" % sacrebleu.corpus_chrf(h, [rf]).score)

for kode in sorted(per):
    n, sr, sp, ss, sb = per[kode]
    _b, _c = _skor_korpus(per_kal.get(kode, []))
    keluaran.append("%-4s n=%d · recall %.3f · prec %.3f · bigram %.3f · cocok-persis %d%s%s" % (kode, n, sr / n, sp / n, sb / n, ss, _b, _c))
_b, _c = _skor_korpus([p for k in sorted(per_kal) for p in per_kal[k]])
keluaran.append("TOTAL n=%d · recall %.3f · prec %.3f · bigram %.3f · cocok-persis %d%s%s" % (tot_n, tot_r / max(tot_n, 1), tot_p / max(tot_n, 1), tot_bi / max(tot_n, 1), tot_sama, _b, _c))
io.open(LOG, "w", encoding="utf-8", newline="\n").write("\n".join(keluaran) + "\n")
print("\n".join(keluaran[-15:]))
print("->", LOG)
