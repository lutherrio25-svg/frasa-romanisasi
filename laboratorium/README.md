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
- Hasil bench terkini: 0,496 / 0,483 / 0,148 · sacreBLEU 3,13 · chrF 35,88.

## Cara pakai
```bash
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py   # bench offline
python alat/uji_tahap7.py                          # gerbang angka README=disk
```

## Status
Bench 0,496 (2026-12-17) · 8 gerbang SEMUA HIJAU.
