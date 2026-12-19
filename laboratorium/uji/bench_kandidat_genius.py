# -*- coding: utf-8 -*-
"""BENCH KANDIDAT vs MANUSIA (rujukan Genius — fetch langsung, --refresh).
Pakai ulang pengukur bench_tool._ukur: pipeline kini vs kandidat (uroman /
aksharamukha) per bahasa titik lemah (zh th my). Keluar: tabel stdout.
Pakai: python bench_kandidat_genius.py [zh th my]"""
import sys, os, importlib

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
sys.path.insert(0, os.path.join(R, "alat"))
sys.path.insert(0, os.path.join(R, "runner"))
import common
import bench_tool as bt
from uroman import Uroman
_u = Uroman()

def aksh(script):
    def f(t):
        from aksharamukha.transliterate import convert_default
        return convert_default(script, "ISO", t)
    return f

KAND = {
    "zh": {"uroman": lambda t: _u.romanize_string(t)},
    "th": {"uroman": lambda t: _u.romanize_string(t)},
    "my": {"uroman": lambda t: _u.romanize_string(t), "aksh-iso": aksh("Burmese")},
}
pilih = sys.argv[1:] or list(KAND)
common.set_refresh(True)
for kode in pilih:
    if kode not in KAND:
        continue
    print("\n=== %s ===" % kode, flush=True)
    mod = importlib.import_module(kode)
    bahasa = mod.BAHASA
    common.mulai_bahasa(kode)
    try:
        for nama, fn in KAND[kode].items():
            try:
                baris = bt._ukur(bahasa, fn)
            except Exception as e:
                print("  %s GALAT: %s" % (nama, str(e)[:60]), flush=True)
                continue
            if baris:
                n = len(baris)
                rp = sum(b["recall_pipeline"] for b in baris) / n
                rt = sum(b["recall_tool"] for b in baris) / n
                print("  n=%d · pipeline=%.3f · %s=%.3f · delta=%+.3f" % (n, rp, nama, rt, rt - rp), flush=True)
            else:
                print("  %s: tanpa rujukan manusia (Genius)" % nama, flush=True)
    finally:
        common.selesai_bahasa()
print("\nSELESAI")
