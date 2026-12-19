# -*- coding: utf-8 -*-
"""PANAS KAN CACHE DARING utk bahasa yang belum punya kandidat-online —
km/lo/my/tet [dan id/en bila perlu]. Mengambil padanan utk kata FREKUENSI
TINGGI yang belum punya arti bank [sasaran paling berguna utk runtime],
lewat resolver keyless [Wiktionary API -> MyMemory] yang diizinkan operator
['mesin harusnya online agar berfungsi maksimal'].

Hasil POSITIF tersimpan permanen ke online-cache + kandidat-online-<bhs>
[desain 'mesin belajar saat dipakai']; hasil negatif TIDAK dicache.
Idempoten: kata yang sudah ada di cache/bank dilewati. Aman diulang.

Pakai: python laboratorium/panen/panen_cache_daring.py [jumlah=30 per bahasa]"""
import io, os, re, sys, json, time

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
import terjemahan as T

BATAS = int(sys.argv[1]) if len(sys.argv) > 1 else 30
BHS_KERING = [("km", "khmer"), ("lo", "lao"), ("my", "burmese"), ("tet", "tetum")]

for kode, nama in BHS_KERING:
    # kata frekuensi tinggi dari inventaris yang BELUM di bank
    inv = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    bank = set()
    for f in sorted(os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(R, "kamus", "07-terverifikasi", f), encoding="utf-8", errors="ignore"):
                m = re.match(r"^\| \d+ \| ([^|]+) \|", ln)
                if m:
                    bank.add(T._kunci(kode, m.group(1)))
    antre = []
    for ln in io.open(inv, encoding="utf-8", errors="ignore"):
        if not ln.strip():
            continue
        w, _, fr = ln.rstrip("\n").rpartition("\t")
        if T._kunci(kode, w) not in bank:
            antre.append((int(fr), w))
    antre.sort()
    dipanaskan = 0
    for fr, w in antre[:BATAS]:
        hasil = T._cari_online(kode, w)
        if hasil:
            dipanaskan += 1
        time.sleep(0.4)          # santun pada API publik
    print("%-4s dipanaskan %d/%d kata berfrekuensi-tinggi tanpa arti bank" %
          (kode, dipanaskan, min(BATAS, len(antre))), flush=True)
print("SELESAI — cache tersimpan permanen di mesin/online-cache.json + kandidat-online-*")
