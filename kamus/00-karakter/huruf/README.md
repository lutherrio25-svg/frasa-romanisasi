# Karakter · Huruf (fondasi paling dasar)

## Ringkas
Inventaris huruf dunia (Latin + non-Latin) — datar, tanpa subfolder, anti-dobel.

| Aspek | Nilai |
|---|---|
| Cakupan | dunia (semua aksara Unicode berjenis huruf) |
| Normalisasi | NFC/NFD untuk non-Latin |
| Standar romanisasi | 10 bahasa (inventaris aksara) |
| Selesai | 2026-12-10 |

## Sumber & bukti
- UCD 18.0.0 (rekap per tipologi — aksara UNIK, anti-dobel; angka = isi file).
- Standar romanisasi per aksara (10 bahasa) di file inventaris.
- Gerbang `alat/uji_tahap1.py` ✅ hijau (2026-12-17).

## Aturan
- Batas kelas (WAJIB dibaca sebelum isi `../simbol`): hanya karakter berjenis huruf Unicode.
- Aturan anti-dobel: satu aksara = satu entri rekap; angka README = pengelompokan file.
- Konsumen: normalisasi karakter (`mesin/romanisasi.py`), lematisasi 15 bahasa.

## Status
Selesai · inventaris dunia · gerbang tahap 1 hijau.
