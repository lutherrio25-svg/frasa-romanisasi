# 00 — KARAKTER (huruf · angka · simbol)

## Ringkas

| Komponen | Isi |
|---|---|
| `huruf/` | inventaris huruf dunia (Latin + non-Latin) |
| `angka/` | inventaris angka dunia (mentah, tanpa terjemahan) |
| `simbol/` | inventaris simbol dunia (mentah, tanpa terjemahan) |

## Sumber & bukti
- UCD 18.0.0 (scan penuh, anti-dobel — angka = isi file).
- Inventaris dunia selesai 2026-12-10.
- Gerbang `alat/uji_tahap1.py` ✅ hijau (2026-12-17).

## Aturan
- Normalisasi NFC/NFD; kelas Unicode ditetapkan di sini.
- Batas kelas (huruf vs simbol) wajib dibaca di `huruf/README.md` & `simbol/README.md` sebelum mengisi.
- Konsumen: tahap 1 normalisasi karakter di `mesin/romanisasi.py`.

## Status
Selesai · inventaris dunia · terkunci UCD 18.0.0.
