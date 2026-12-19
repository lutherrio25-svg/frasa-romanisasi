# -*- coding: utf-8 -*-
"""PANEN SEMUA — satu pintu untuk SELURUH siklus panen, 14 bahasa:
  1) unduh kaikki per bahasa        [panen/unduh_kaikki.py, resume]
  2) korpus multi-pivot Tatoeba     [panen/panen_corpus_multi_pivot.py]
  3) kandidat glosa+padanan         [panen/panen_kandidat_3.py + panen_glosa_8.py]
  4) label nama/toponim             [bangun/bangun_label_nama.py]
Semua langkah idempoten + aman parsial [file .bagian dilewati, yang lengkap
dipanen]. Aman dijalankan berulang. Pemakaian:
  python laboratorium/panen/panen_semua.py            # semua langkah
  python laboratorium/panen/panen_semua.py --skip-unduh  [utk uji cepat]"""
import os, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LANGKAH = [
    ("unduh kaikki 14 bahasa", "laboratorium/panen/unduh_kaikki.py", True),
    ("korpus multi-pivot", "laboratorium/panen/panen_corpus_multi_pivot.py", True),
    ("kandidat padanan", "laboratorium/panen/panen_kandidat_3.py", False),
    ("kandidat glosa", "laboratorium/panen/panen_glosa_8.py", False),
    ("label nama/toponim", "laboratorium/bangun/bangun_label_nama.py", False),
]

skip_unduh = "--skip-unduh" in sys.argv
for nama, rel, unduh in LANGKAH:
    if skip_unduh and unduh:
        print("== lewati %s [mode --skip-unduh]" % nama, flush=True)
        continue
    print("== %s" % nama, flush=True)
    rc = subprocess.call([sys.executable, os.path.join(R, rel)])
    print("   -> exit %d" % rc, flush=True)
# ===== RANTAI TURUNAN OTOMATIS [2026-12-15] =====
# panen menulis bank [07] -> invarian 07⊆01 & turunan WAJIB dibangun ulang,
# kalau tidak tahap7 P1/P2 akan merah [pelajaran: panen japanese memecah
# invarian karena rantai turunan dijalankan manual].
print("== bangun ulang turunan [01 -> 05 -> 02/03/04/06]", flush=True)
for skrip in ("laboratorium/perawatan/dedupe_07.py",
              "laboratorium/bangun/bangun_01_semua.py",
              "laboratorium/bangun/bangun_05_dari_01.py",
              "laboratorium/bangun/bangun_turunan_01.py"):
    rc = subprocess.call([sys.executable, os.path.join(R, skrip)],
                         stdout=subprocess.DEVNULL)
    print("   %s -> exit %d" % (os.path.basename(skrip), rc), flush=True)
print("PANEN SEMUA: selesai — jalankan gerbang >80% [perbarui_bank] untuk promosi.")
