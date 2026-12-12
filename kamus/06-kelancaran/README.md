# 06 — KELANCARAN (model bahasa Indonesia, adaptif)

**Peran**: model bahasa target statistik (tanpa LLM) — menilai susunan kata
mana yang "terdengar benar" dalam bahasa Indonesia. Semakin banyak korpus →
semakin pintar mesin.

## Isi

- `ngram-id.json` (21,3 MB) — **unigram 60.000 · bigram 162.357 · trigram 648.174**
  tersimpan (dari korpus 205.993 unigram · 3.614.535 bigram · 9.215.997 trigram).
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
