#!/usr/bin/env python3
"""Uji domain lirik: baca tiap .lrc -> romanisasi tiap baris via mesin -> hitung % baris terromanisasi utuh.

Baris "terromanisasi utuh" = keluaran romanisasi hanya huruf Latin/digit/tanda baca
(tidak menyisakan aksara asli: Han/Kana/Hangul/Thai/Cyrillic/dll).

Jalankan dari root repo:
    python laboratorium/korpus-lirik/uji_romanisasi_lirik.py
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "mesin"))
from mesin import romanize  # noqa: E402

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lrc")
BARIS_LRC = re.compile(r"^\[[^\]]*\]\s*(.*)$")
NON_LATIN = re.compile(r"[^\x00-\x7F\u00C0-\u024F\u1E00-\u1EFF]")


def baca_baris_lrc(path):
    hasil = []
    for line in open(path, encoding="utf-8"):
        m = BARIS_LRC.match(line.strip())
        if m and m.group(1).strip():
            hasil.append(m.group(1).strip())
    return hasil


def utuh(rom):
    """Terromanisasi utuh = tidak ada karakter non-Latin tersisa."""
    return not NON_LATIN.search(rom)


def main():
    per_bahasa = {}
    files = sorted(f for f in os.listdir(DIR) if f.endswith(".lrc"))
    for nama in files:
        kode = nama.split("-")[0]
        baris = baca_baris_lrc(os.path.join(DIR, nama))
        ok = sum(1 for t in baris if utuh(romanize(t, kode)))
        stat = per_bahasa.setdefault(kode, [0, 0, 0])
        stat[0] += 1          # jumlah berkas
        stat[1] += len(baris)  # total baris
        stat[2] += ok          # baris utuh

    print(f"{'bahasa':<8}{'berkas':>7}{'baris':>8}{'utuh':>8}{'%utuh':>8}")
    tot = [0, 0, 0]
    for kode in sorted(per_bahasa):
        f, n, ok = per_bahasa[kode]
        pct = 100.0 * ok / n if n else 0.0
        print(f"{kode:<8}{f:>7}{n:>8}{ok:>8}{pct:>7.1f}%")
        tot[0] += f; tot[1] += n; tot[2] += ok
    pct = 100.0 * tot[2] / tot[1] if tot[1] else 0.0
    print(f"{'TOTAL':<8}{tot[0]:>7}{tot[1]:>8}{tot[2]:>8}{pct:>7.1f}%")


if __name__ == "__main__":
    main()
