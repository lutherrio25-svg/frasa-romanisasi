# 06 — KELANCARAN (model bahasa Indonesia, adaptif)

## Ringkas (fakta disk 2026-12-17)

| Aspek | Nilai |
|---|---|
| Ngram | **1,1 juta kalimat** |
| Indeks | O(1) (dipakai mesin otomatis) |
| Isi | `kosakata-01-<bahasa>.txt` (14 bahasa) + `ngram-indonesian.json` |

## Cara pakai
Mesin memakai otomatis (tahap 6 peringkat kelancaran) — tanpa konfigurasi manual. Gerbang `alat/uji_tahap6.py` ✅.

## Sumber & bukti
Dibangun dari korpus internal (1,1 juta kalimat); validasi adaptif; artefak turunan 01 di folder ini.

## Aturan
- Model adaptif — kelancaran hanya untuk memeringkat, tidak mengubah leksikon.
- Indeks O(1) wajib dipertahankan (performa kaskade).

## Status
1,1 juta kalimat + indeks · gerbang tahap 6 hijau.
