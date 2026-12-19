# -*- coding: utf-8 -*-
"""A/B frek-lisan: KATAID_FREK_LISAN=0 [OFF] vs =1 [ON] pada 60 kalimat
tahanan [hold-out korpus-paralel ja 30 + ko 30, sama metodologi kejar_bench]
+ pasangan bukti diagnosis [pemenang _paling_lazim OFF vs ON].
Keluar stdout: skor recall/prec/F1 OFF & ON, jumlah output berubah, daftar flip.
Pakai: python laboratorium/bangun/uji_ab_frek_lisan.py"""
import io
import json
import os
import re
import sys
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["TERJEMAH_ONLINE"] = "0"
os.environ["FRASA_CEPAT"] = "0"
sys.path.insert(0, os.path.join(R, "mesin"))
import terjemahan as T  # noqa: E402

RE_W = re.compile(r"[^\W\d_]+", flags=re.UNICODE)
PASANGAN = [("ngomong", "bicara"), ("artiin", "menerjemahkan"),
            ("banget", "sangat"), ("cepat", "segera")]


def _tok(s):
    return Counter(w.lower() for w in RE_W.findall(s))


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
    return pasangan


# ---- 1. pasangan bukti diagnosis: pemenang _paling_lazim ----
print("=== PASANGAN BUKTI DIAGNOSIS [_paling_lazim, OFF vs ON] ===")
for a, b in PASANGAN:
    os.environ["KATAID_FREK_LISAN"] = "0"
    off = T._paling_lazim([a, b])
    os.environ["KATAID_FREK_LISAN"] = "1"
    on = T._paling_lazim([a, b])
    flip = "" if off == on else "  <== FLIP"
    print("  %-12s vs %-14s OFF->%-12s ON->%-12s%s" % (a, b, off, on, flip))

# ---- 2. 60 kalimat tahanan: OFF vs ON ----
uji = baca_paralel("ja")[:30] + baca_paralel("ko")[:30]
print("\n=== A/B 60 KALIMAT TAHANAN [ja 30 + ko 30 hold-out] ===")
print("kalimat tahanan:", len(uji))

hasil = {}
for mode in ("0", "1"):
    os.environ["KATAID_FREK_LISAN"] = mode
    rc = pc = 0.0
    out = []
    for s, r in uji:
        pred = T.terjemahkan(s, "ja" if uji.index((s, r)) < 30 else "ko")
        out.append(pred)
        benar = _tok(r)
        p_t = _tok(pred)
        irisan = sum((p_t & benar).values())
        rc += irisan / max(1, sum(benar.values()))
        pc += irisan / max(1, sum(p_t.values()))
    n = max(1, len(uji))
    r_, p_ = rc / n, pc / n
    f1 = 2 * r_ * p_ / (r_ + p_) if (r_ + p_) else 0.0
    hasil[mode] = (out, [round(r_, 4), round(p_, 4), round(f1, 4)])
    print("  KATAID_FREK_LISAN=%s  recall %.4f | prec %.4f | F1 %.4f"
          % (mode, r_, p_, f1))

off_out, on_out = hasil["0"][0], hasil["1"][0]
berubah = [(uji[i][0], off_out[i], on_out[i])
           for i in range(len(uji)) if off_out[i] != on_out[i]]
print("\noutput berubah: %d / %d" % (len(berubah), len(uji)))
for s, o, n_ in berubah[:15]:
    print("  sumber : %s" % s)
    print("  OFF    : %s" % o)
    print("  ON     : %s" % n_)
