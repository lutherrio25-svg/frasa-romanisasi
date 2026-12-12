# 06 — KELANCARAN (model bahasa Indonesia, adaptif)

**Peran**: model bahasa target statistik (tanpa LLM) — menilai susunan kata
mana yang "terdengar benar" dalam bahasa Indonesia. Semakin banyak korpus →
semakin pintar mesin.

## Isi

- `ngram-id.json` — **unigram 60.000 + bigram 162.383** tersimpan (dari korpus
  205.993 unigram · 3.614.535 bigram; bigram ≥2 disimpan). Trigram belum ada.
- Sumber korpus: **Tatoeba** kalimat Indonesia (CC BY 2.0 FR) + sisi IND
  pasangan ber-ID `03` — korpus mentah di `../../laboratorium/` (di-gitignore)

## Cara pakai (mesin memakai otomatis)

- `terjemahan._paling_lazim()` / `_rank_kand()` — memilih kandidat padanan
  yang paling lancar menurut bigram (adaptif: model tumbuh → pilihan membaik)
- `terjemahan.skor_kelancaran(kata)` — skor log-prob kalimat (validasi)

## Validasi (2026-12-11)

- Uji kocok: kalimat asli > kocokan acak pada **73,6%** dari 1.000 kalimat
- Peringkat versi: output mentah terdeteksi paling rendah (-16,2) vs 4 versi
  lancar (-14,2 … -14,5)

## Aturan

- Korpus wajib berlisensi (atribusi Tatoeba di `03`)
- Model dibangun offline; runtime mesin tetap tanpa jaringan
- `laboratorium/bangun_lm.py` idempoten — aman dijalankan ulang
