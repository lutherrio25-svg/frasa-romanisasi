# -*- coding: utf-8 -*-
"""HAPUS RAW — setelah audit cakupan ekstraksi [2026-12-13]:
semua dimensi terpanen; data turunan ada di korpus-paralel/ + kamus/ + mesin/.
URL unduh ulang dicatat di sumber/README.md. Hapus path eksplisit dari audit."""
import os, shutil

R = "C:/Users/STAR Corps/Documents/frasa/laboratorium"
TARGETS = [
 "sumber/tatoeba",          # sentences+links+TSV: panen_corpus_tatoeba SELESAI
 "sumber/kaikki-baru",      # km/lo/my: 7 runner selesai [bank/label/pos/glosa/kandidat/inventaris/verifikasi]
 "sumber/omw",              # serap_omw + penajam selesai
 "sumber/kamus-luar",       # cedict-sea terpanen
 "sumber/swadesh",          # serap_swadesh selesai
 # swadesh_wiktionary.json DIPERTAHANKAN: provenans/rujukan verifikasi
 # padanan Swadesh + daftar wajib uji_e2e — data kecil, bukan raw corpora
 "sumber/opus",             # halaman error OPUS [gagal unduh]
 "korpus/leipzig_ind_news.txt",  # frek-ind selesai [T1 11.365]
]
bebas = 0
for t in TARGETS:
    p = os.path.join(R, t)
    if not os.path.exists(p):
        print("sudah tiada:", t)
        continue
    if os.path.isfile(p):
        s = os.path.getsize(p)
        os.unlink(p)
    else:
        s = sum(os.path.getsize(os.path.join(dp, f))
                for dp, _, fs in os.walk(p) for f in fs)
        shutil.rmtree(p)
    bebas += s
    print("%-38s %6.1f MB dibebaskan" % (t, s / 1e6))
print("TOTAL dibebaskan: %.0f MB" % (bebas / 1e6))
