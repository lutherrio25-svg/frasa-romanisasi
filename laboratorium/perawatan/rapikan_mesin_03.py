# -*- coding: utf-8 -*-
"""RAPIKAN mesin/03-arti-dan-bukti — konsolidasi shard kelewat-banyak.

Masalah [audit 2026-12-14]: tiap gelombang panen menulis bagian baru
[nomor_berikut() -> maks+1] sehingga bahasa kecil pecah jadi 4-6 file
kecil [tetum 4 file = 79KB total]. Aturan rumah: satu file maksimal
49.999 baris [aturan operator] dan satu keluarga-bahasa = sesedikit
mungkin file.

Aksi per keluarga per bahasa: baca semua shard -> dedupe baris persis
[urut pertama menang] -> tulis ulang pecahan 49.999 -> hapus shard lama.
Prefix TIDAK berubah [pembaca memindai prefix: muat() · panen_kandidat_3 ·
alat ukur] — konsolidasi ini aman bagi semua konsumen. Idempoten."""
import io, os, re, json
from collections import defaultdict

M = "C:/Users/STAR Corps/Documents/frasa/kamus/03-arti-dan-bukti/mesin"
BATAS = 49999
KELUARGA = ("padanan-kandidat-", "padanan-en-", "omw-", "kandidat-online-", "cedict-")

def kunci_bahasa(f, pref):
    sisa = f[len(pref):]
    return re.sub(r"-\d+\.jsonl$", "", sisa)

total_sebelum = total_sesudah = n_file_sebelum = n_file_sesudah = 0
for pref in KELUARGA:
    per = defaultdict(list)          # bahasa -> [(nama file, [baris])]
    for f in sorted(os.listdir(M)):
        if f.startswith(pref) and f.endswith(".jsonl"):
            b = kunci_bahasa(f, pref)
            rows = [l.rstrip("\n") for l in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore") if l.strip()]
            per[b].append((f, rows))
            total_sebelum += len(rows)
            n_file_sebelum += 1
    for b, bagian in sorted(per.items()):
        semua, lihat = [], set()
        for f, rows in bagian:                      # urut nama file = urut lama
            for r in rows:
                if r not in lihat:
                    lihat.add(r)
                    semua.append(r)
        # tulis ulang pecahan
        n = 0
        for i in range(0, len(semua), BATAS):
            n += 1
            out = os.path.join(M, "%s%s-%d.jsonl" % (pref, b, n))
            with io.open(out, "w", encoding="utf-8", newline="\n") as fh:
                fh.write("\n".join(semua[i:i + BATAS]) + "\n")
        for f, _ in bagian:                          # hapus shard lama
            lama = os.path.join(M, f)
            if not re.fullmatch(re.escape("%s%s-%d.jsonl" % (pref, b, 1)) % () if False else r"%s%s-\d+\.jsonl" % (re.escape(pref), re.escape(b)), f):
                pass
        for f, _ in bagian:
            pola_baru = [os.path.join(M, "%s%s-%d.jsonl" % (pref, b, k)) for k in range(1, n + 1)]
            if os.path.join(M, f) not in pola_baru:
                os.remove(os.path.join(M, f))
        total_sesudah += len(semua)
        n_file_sesudah += n
        if len(bagian) != n:
            print("%-22s%-10s %d file [%d baris] -> %d file [%d baris]" %
                  (pref, b, len(bagian), sum(len(r) for _, r in bagian), n, len(semua)), flush=True)

print("\nTOTAL: baris %d -> %d [dedupe %d] · file %d -> %d" %
      (total_sebelum, total_sesudah, total_sebelum - total_sesudah,
       n_file_sebelum, n_file_sesudah))
