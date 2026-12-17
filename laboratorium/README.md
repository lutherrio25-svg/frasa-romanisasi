# Laboratorium — bench, korpus, panen & audit

## Ringkas

| Folder | Fungsi |
|---|---|
| `bench/` | bench terjemahan offline (834 pasangan Tatoeba) |
| `korpus-lirik/` | 204 lirik domain |
| `korpus/` · `korpus-paralel/` | korpus latih & paralel |
| `sumber/` | sumber data (Tatoeba, kamus luar, swadesh) |
| `panen/` · `kurasi-verif/` | panen kamus luar & kurasi verifikasi |
| `audit/` · `uji/` · `perawatan/` | audit pola, uji, perawatan |
| `mesin/` · `bangun/` | artefak build mesin |

## Sumber & bukti
- Tatoeba: 57.150 bukti penutur · 834 pasangan ber-ID untuk bench.
- Kamus luar: JMDict, Zdic, NIKL, SEALang, GNU, Wiktionary, PyThaiNLP.
- Hasil bench terkini: 0,516 / 0,494 / 0,163 (8 bahasa) · sacreBLEU 6,2 · chrF 38,9 · 12 bahasa `--semua` 0,421 / 0,382 / 0,123.

## Cara pakai
```bash
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py   # bench offline
python alat/uji_tahap7.py                          # gerbang angka README=disk
```

## Status
Bench 0,516 (2026-12-17) · 8 gerbang SEMUA HIJAU.
