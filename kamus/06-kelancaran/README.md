# 06 — KELANCARAN (model bahasa Indonesia, adaptif)

## Peran TAHAP 6 — MODEL BAHASA · gerbang `alat/uji_tahap6.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 6 [peringkat & pilih]**:
`06` = pemilih kelancaran akhir: backoff trigram→bigram→unigram + kunci ganda

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 FREK MENANG** | 5/5 | antar kandidat sinonim, kata paling lazim yang dipilih ['anak' > 'bocah'] |
| **P2 KUNCI GANDA** | 24/24 | pilihan statistik + arti bank = **terkunci**; beam tak boleh menggeser ke sinonim lain [diuji pada kaskade OFFLINE] |
| **P3 LM BACKOFF** | 5/5 | kalimat alami > kocokan — trigram→bigram→unigram bekerja |

> Jalankan: `python alat/uji_tahap6.py`. Catatan jujur: **jalur daring**
> [resolver online, diizinkan operator] berada di luar cakupan kunci ganda —
> mutunya milik sumber eksternal, di-cache permanen bila berhasil.


**Peran**: model bahasa target statistik (tanpa LLM) — menilai susunan kata
mana yang "terdengar benar" dalam bahasa Indonesia. Semakin banyak korpus →
semakin pintar mesin.

## Isi

- `ngram-indonesian.json` (21,3 MB) — **unigram 60.000 · bigram 162.357 · trigram 9.216.053**
  tersimpan (dari korpus 205.995 unigram · 3.614.561 bigram · 9.215.997 trigram).
- Sumber korpus (**1.029.375 kalimat**, 2026-12-13): **Tatoeba** Indonesia
  (CC BY 2.0 FR) + sisi IND pasangan ber-ID `03` + `korpus/*.txt` (leipzig
  news) — korpus mentah di `../../laboratorium/` (di-gitignore)

## Cara pakai (mesin memakai otomatis)

- `terjemahan._rank_kand()` — memilih kandidat padanan paling lancar menurut
  **trigram [konteks 2 kata] > bigram** (adaptif: model tumbuh → membaik)
- `terjemahan.skor_kelancaran(kata)` — log-prob dengan backoff
  **trigram→bigram→unigram**
- `terjemahan.skor_kelancaran(kata)` — skor log-prob kalimat (validasi)

## Validasi (2026-12-11)

- Uji kocok: kalimat asli > kocokan acak pada **73,6%** dari 1.000 kalimat
- Peringkat versi: output mentah terdeteksi paling rendah (-16,2) vs 4 versi
  lancar (-14,2 … -14,5)

## Aturan

- Korpus wajib berlisensi (atribusi Tatoeba di `03`)
- Model dibangun offline; runtime mesin tetap tanpa jaringan
- `laboratorium/bangun_lm.py` idempoten — aman dijalankan ulang


> Rebuild 2026-12-14: korpus 1.137.084 kalimat [Leipzig news 1M diunduh
> ulang + sisi id korpus-paralel 107rb] — bigram tersimpan 162.357 -> 167.905.
> Catatan insiden: model sebelumnya secara tak sengaja 'fossil' dari Leipzig
> yang sudah dihapus; rebuild jujur mengeksposnya, URL Leipzig yang salah di
> sumber/README diperbaiki [pola: corpora/ind_news_<tahun>_<ukuran>.tar.gz].

## Artefak turunan 01

- `kosakata-01-<bahasa>.txt` — batas kosakata LM dari leksikon induk [4,3jt kata].
