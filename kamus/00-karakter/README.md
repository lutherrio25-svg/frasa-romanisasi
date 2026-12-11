# Karakter — Induk Kelas (huruf · angka · simbol)

Fase BASIC paling awal: **murni menulis, membaca, mengelompokkan karakter** —
**tanpa terjemahan**. Arbiter batas antar kelas:
[`batas-kelas-karakter.md`](batas-kelas-karakter.md) (peta7 kelas Unicode).

## Isi folder

| Folder | Kelas | File inventaris | Rekap (angka = isi file) |
|---|---|---|---|
| [`huruf/`](huruf/) | `L*` | `huruf-universal.md` · `dunia-latinal.md` · `asia.md` · `dunia-lainnya.md` (datar, tanpa subfolder) | **60 aksara unik** (1 Latin +59 non-Latin per7 tipologi) · **53 kelompok** bahasa/negara per5 kawasan |
| [`angka/`](angka/) | `N*` | `digit-dunia.md` · `bilangan-lokal.md` · `angka-dalam-teks.md` | **2.247 titik** (Nd770/Nl562/No915) dalam**119 blok** ·**68 set digit lokal** · romawi+pecahan+berlingkaran ·19 pemisah desimal/ribuan ·10 pola tanggal (ISO8601) |
| [`simbol/`](simbol/) | `P*`+`S*` | `tanda-baca-dunia.md` · `simbol-dunia.md` · `simbol-bersejarah.md` | **P\*=860** (Po643·Ps80·Pe78·Pd27·Pi12·Pf10·Pc10) · **S\*=8760** (So7561·Sm1005·Sk127·Sc67) — scan UCD **18.0.0** ·24 gaya kutip · emoji per blok |

## Daftar lengkap karakter (scan UCD 18.0.0, 2026-12-10 — keluaran parser)
| File | Isi |
|---|---|
| [`huruf/daftar-lengkap-huruf.md`](huruf/daftar-lengkap-huruf.md) | **L\*** 158.172 + **M\*** 2.580 per blok (blok raksasa = rentang) |
| [`angka/daftar-lengkap-angka.md`](angka/daftar-lengkap-angka.md) | **N\*** 2.247 terenumerasi penuh (Nd 770 · Nl 562 · No 915) |
| [`simbol/daftar-lengkap-simbol.md`](simbol/daftar-lengkap-simbol.md) | **P\*** 860 + **S\*** 8.760 per blok |
| [`daftar-lengkap-teknis.md`](daftar-lengkap-teknis.md) | **Z\*** 19 lengkap + **C\*** (Cc/Cf lengkap, Co/Cn rentang) |

## Aturan fase ini
1. **MENTAH, tanpa terjemahan** — padanan arti baru di lapisan berikutnya.
2. **Sumber + lisensi wajib** per kelompok (UCD, CLDR, standar nasional).
3. **Verifikasi programatik** sebelum menyebut kode titik (`unicodedata`/
   Blocks.txt) — dilarang mengarang rentang; ragu → tandai `perlu verifikasi`.
4. **Kelas tak boleh tertukar** — baca `batas-kelas-karakter.md` dulu
   (contoh: `₫`≠`đ`, `µ`=huruf, `卍`=Lo, tanda Thai≠Mark).

## Status
- ✅ `huruf/` selesai (2026-12-10) · ✅ `angka/` selesai (2026-12-10) · ✅ `simbol/` selesai (2026-12-10)
- ⏳ Item `perlu verifikasi` tercatat di tiap README (mis.7 set digit kawasan, konvensi kutip `ms`, edisi ISO8601)
- ✅ Seluruh lapisan **00–05 kini terisi** (status 2026-12-11) — peta lengkap: [`../MAPPING.md`](../MAPPING.md)
