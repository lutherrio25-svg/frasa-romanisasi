# Lapisan 6 — Kelancaran (model bahasa Indonesia, ADAPTIF)

**Pertanyaan: susunan/kata mana yang paling "terdengar benar" dalam bahasa Indonesia?**

Meniru komponen "model bahasa target" dari penerjemah manusia — secara statistik,
tanpa LLM. Semakin banyak korpus → semakin pintar mesin (jalur: tambah file
korpus → jalankan `bangun_lm.py` → mesin langsung memakai hasilnya).

## Isi
- `ngram-id.json` — model unigram+bigram (korpus 1jt kalimat → **60.000 unigram ·
  162.383 bigram**; disimpan bigram berfrekuensi ≥2)
- Sumber korpus: **Tatoeba** kalimat Indonesia (CC BY 2.0 FR) + sisi IND
  pasangan ber-ID `03` — korpus mentah di `../laboratorium/korpus/`

## Cara pakai (mesin memakai otomatis)
- `terjemahan._rank_kand()` — memilih antar kandidat padanan yang paling
  lancar menurut bigram dengan kata sebelumnya (adaptif: model tumbuh →
  pilihan otomatis membaik)
- `terjemahan.skor_kelancaran(kata)` — skor log-prob kalimat (utk validasi)

## Validasi (2026-12-11)
- **Uji kocok**: kalimat asli > kocokan acak pada **73,6%** dari 1.000 kalimat
- **Peringkat versi**: output mesin mentah terdeteksi paling rendah (-16,2)
  vs 4 versi lancar (-14,2 … -14,5) — memisahkan "lancar vs mentah" sudah
  berhasil; membedakan antar versi lancar butuh korpus lebih besar (adaptif)

## Aturan
- Semua korpus WAJIB berlisensi (Tatoeba CC BY 2.0 FR — atribusi di `03`)
- Model dibangun offline; runtime mesin tetap tanpa jaringan
- `bangun_lm.py` idempoten — aman dijalankan ulang tiap korpus bertambah
