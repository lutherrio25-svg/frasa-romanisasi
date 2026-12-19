# -*- coding: utf-8 -*-
"""UNDUH KAIKKI per bahasa -> laboratorium/sumber/kaikki-baru/<Nama>.jsonl
[siklus rebuildability: raw dihapus 2026-12-13, URL tercatat di sumber/README].

Idempoten + resume: curl -C - [lanjut dari byte terakhir]; file .bagian ->
rename atomik setelah tuntas. Setelah unduh tuntas, jalankan:
  python laboratorium/bangun/bangun_label_nama.py     # nama -> label guard
  python laboratorium/panen/panen_kandidat_3.py       # glosa -> kandidat
[ekstraksi berhenti pada file yang sudah LENGKAP saja — file .bagian
diabaikan, jadi aman 'panen yang sudah unduh, sisanya menyusul']."""
import os, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TUJUAN = os.path.join(R, "laboratorium", "sumber", "kaikki-baru")
os.makedirs(TUJUAN, exist_ok=True)

# nama file == nama direktori kaikki.org [14 bahasa lingkup]
BAHASA = ["Japanese", "Chinese", "Korean", "Thai", "Malay", "Tagalog",
          "Vietnamese", "Russian", "Khmer", "Lao", "Burmese", "Tetum",
          "English", "Indonesian"]
URL = "https://kaikki.org/dictionary/%s/kaikki.org-dictionary-%s.jsonl"

selesai = 0
for b in BAHASA:
    tujuan = os.path.join(TUJUAN, "%s.jsonl" % b)
    bagian = tujuan + ".bagian"
    if os.path.isfile(tujuan):
        print("ada    %-12s %.1f MB" % (b, os.path.getsize(tujuan) / 1e6), flush=True)
        selesai += 1
        continue
    print("unduh  %-12s ..." % b, flush=True)
    rc = subprocess.call(["curl", "-sL", "--max-time", "3000", "-C", "-",
                          "-o", bagian, URL % (b, b)])
    if rc == 0 and os.path.isfile(bagian) and os.path.getsize(bagian) > 1000:
        os.replace(bagian, tujuan)
        print("  tuntas %-12s %.1f MB" % (b, os.path.getsize(tujuan) / 1e6), flush=True)
        selesai += 1
    else:
        print("  GAGAL %s [rc=%d — .bagian dibiarkan utk resume]" % (b, rc), flush=True)
print("SELESAI: %d/%d file lengkap di %s" % (selesai, len(BAHASA), TUJUAN))
