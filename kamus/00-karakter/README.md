# 00 — KARAKTER (huruf · angka · simbol)

**Peran**: induk kelas karakter — murni menulis, membaca, mengelompokkan
karakter untuk semua aksara dunia (**tanpa terjemahan**; padanan arti di `01`).
Arbiter batas antar kelas: [`batas-kelas-karakter.md`](batas-kelas-karakter.md) (peta 7 kelas Unicode).

## Isi

| Folder | Kelas | Isi |
|---|---|---|
| [`huruf/`](huruf/) | `L*`+`M*` | inventaris huruf + daftar lengkap per blok (**L\* 158.172 + M\* 2.580**; 60 aksara unik, 53 kelompok bahasa/negara) |
| [`angka/`](angka/) | `N*` | **2.247 titik** (Nd 770 · Nl 562 · No 915) dalam 119 blok · 68 set digit lokal · romawi/pecahan/berlingkaran · 19 pemisah desimal/ribuan · 10 pola tanggal ISO 8601 |
| [`simbol/`](simbol/) | `P*`+`S*` | **P\* 860** (Po 643 · Ps 80 · Pe 78 · Pd 27 · Pi 12 · Pf 10 · Pc 10) + **S\* 8.760** (So 7.561 · Sm 1.005 · Sk 127 · Sc 67) — scan UCD 18.0.0 · 24 gaya kutip · emoji per blok |
| [`daftar-lengkap-teknis.md`](daftar-lengkap-teknis.md) | `Z*`+`C*` | Z\* 19 lengkap + Cc/Cf lengkap (Co/Cn rentang) |

## Aturan

1. **MENTAH, tanpa terjemahan** — padanan arti hanya di lapisan berikutnya.
2. **Sumber + lisensi wajib** per kelompok (UCD 18.0.0, CLDR, standar nasional).
3. **Verifikasi programatik** sebelum menyebut kode titik (`unicodedata`/Blocks.txt) — dilarang mengarang rentang; ragu → `perlu verifikasi`.
4. **Kelas tak boleh tertukar** — contoh: `₫`≠`đ`, `µ`=huruf, `卍`=Lo, tanda Thai ≠ Mark.

## Konsumen

`mesin/romanisasi.py` (kaidah per aksara) · `01-kata` (validasi bentuk kata).
