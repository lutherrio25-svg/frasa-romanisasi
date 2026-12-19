# -*- coding: utf-8 -*-
"""UJI SEMUA TAHAP — satu pintu gerbang [2026-12-15].

Menjalankan berantai: tahap 1-7 + e2e, mengumpulkan exit code tiap baterai,
dan mencetak MATRIKS hasil. Keluar exit 1 bila SATU saja gagal.

  python alat/uji_semua_tahap.py          # lengkap
  python alat/uji_semua_tahap.py --cepat  # lewati tahap3 [berat]

Arsitektur yang dijaga: 01 [induk leksikon] -> turunan 02-07 · 07 = kunci
jawaban · mesin = mesin/. Lihat uji_tahap7 utk invarian turunan."""
import os, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BATERAI = [("tahap1", "alat/uji_tahap1.py"), ("tahap2", "alat/uji_tahap2.py"),
           ("tahap3", "alat/uji_tahap3.py"), ("tahap4", "alat/uji_tahap4.py"),
           ("tahap5", "alat/uji_tahap5.py"), ("tahap6", "alat/uji_tahap6.py"),
           ("tahap7", "alat/uji_tahap7.py"), ("e2e", "alat/uji_e2e.py")]

cepat = "--cepat" in sys.argv
hasil = []
for nama, rel in BATERAI:
    if cepat and nama == "tahap3":
        hasil.append((nama, "-", "LEWATI"))
        continue
    rc = subprocess.call([sys.executable, os.path.join(R, rel)], cwd=R)
    hasil.append((nama, rc, "OK" if rc == 0 else "GAGAL"))
    print("%-8s exit %d" % (nama, rc), flush=True)

print("\n===== MATRIKS TAHAP =====")
gagal = 0
for nama, rc, st in hasil:
    print("  %-8s %s" % (nama, st))
    if st == "GAGAL":
        gagal += 1
print("GAGAL: %d" % gagal)
sys.exit(1 if gagal else 0)
