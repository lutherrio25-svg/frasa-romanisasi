# 00 — KARAKTER (huruf · angka · simbol)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| kelas karakter Unicode: huruf · angka · simbol [mentah, tanpa terjemahan] | L\* 158.172 + M\* 2.580 · N\* 2.247 · P\* 860 + S\* 8.760 titik [UCD 18.0.0] | selesai · gerbang `alat/uji_tahap1.py` 37/37 |

**Sumber / bukti:** UCD 18.0.0 · CLDR · arbiter [`batas-kelas-karakter.md`](batas-kelas-karakter.md)

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

**Peran fungsional = TAHAP 1 mesin: normalisasi & identifikasi skrip masukan**
(sebelum tokenisasi). Induk kelas karakter — murni menulis, membaca,
mengelompokkan karakter untuk semua aksara dunia (**tanpa terjemahan**;
padanan arti di `01`). Arbiter batas antar kelas:
[`batas-kelas-karakter.md`](batas-kelas-karakter.md) (peta 7 kelas Unicode).

## Gerbang mutu — `alat/uji_tahap1.py` ✅ 37/37 (2026-12-13, diulang pasca-panen kamus luar)

> Re-run setelah panen kamus luar [OMW · WordNet · CEDICT -> 5 lapisan]:
> **tetap 37/37** — lapisan karakter memang tak tersentuh data kamus
> [desain: karakter dihakimi Unicode, bukan leksikon].

| Properti | Hasil | Yang dijaga |
|---|---|---|
| **P1 SKRIP** | 16/16 | kelas Unicode `L*/N*/P*/S*/M*/Z*` terdeteksi benar per aksara [Latin·Han·Kana·Hangul·Kiril·Thai·Khmer·Lao·Burma + angka, tanda baca, diakritik menempel] |
| **P2 NORMALISASI** | 9/9 | NFC/NFD stabil · diakritik Latin [`nước`·`Cebú`·`café`] **utuh** · tanda vokal th/km/lo/my tak tercecer · stres Kiril tak memecah kata |
| **P3 ROMANISASI DASAR** | 12/12 | 8 aksara non-Latin → keluaran Latin · 4 bahasa Latin [vi/id/en/tl] **identik** [dialihaksarakan 2× = gagal] |

> Jalankan: `python alat/uji_tahap1.py` — cepat, tanpa muat bank.
> Hijau sejak run pertama: lapisan ini yang paling matang [diuji terhadap
> UCD 18.0.0 sejak awal proyek].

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
5. **Tanda Mn dua rezim** [dipelajari 2026-12-13]: bahasa beraksara [th/km/lo/my/ja/zh/ko] → tandanya **fonem, wajib utuh**; Latin/Kiril [ru stres, ar harakat] → tandanya **metadata pelafalan, dibuang di kunci lookup** — jangan campur keduanya.

## Konsumen

`mesin/romanisasi.py` (kaidah per aksara) · `mesin/terjemahan.py` (normalisasi masukan + `_kunci`) · `07-terverifikasi` (validasi bentuk kata) · **gerbang: `alat/uji_tahap1.py`**.


**Builder** — `(scan UCD 18.0.0 + CLDR — panen manual, tanpa skrip bangun di repo)`

**Gerbang** — `python alat/uji_tahap1.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau
