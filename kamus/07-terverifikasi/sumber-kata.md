# Sumber Kata — fondasi lapisan1 (MENTAH)

Seluruh daftar kata di lapisan ini **berasal dari sumber berlisensi** —
tak ada karangan. Setiap kelompok menyebut sumber + lisensinya.

##1. Kerangka Swadesh (daftar konsep universal)

File sumber: `../../laboratorium/sumber/swadesh_wiktionary.json`
— **lisensi CC BY-SA4.0** (Wiktionary).

| Komponen | Isi (terverifikasi) |
|---|---|
| `gloss` | **207 konsep** bernomor (kamus Swadesh standar: I, you, he/she, …) |
| `sw` | daftar bentuk kata **per bahasa** — entri bernomor berlink ke halaman Wiktionary |
| `halaman` | **4 halaman sumber**: Malay · Tagalog · Tetum · Vietnamese (Appendix Swadesh) |

**Cakupan entri per bahasa** (dihitung dari file):

| Bahasa | Entri `sw` | Dari207 | Catatan |
|---|---|---|---|
| `tet` Tetum | **207** | lengkap | — |
| `tl` Tagalog | **207** | lengkap | — |
| `vi` Vietnam | **181** | −26 | **RESOLUSI2026-12-10**: render halaman = **206 penuh** (json lama tak terisi25 +1 memang kosong di sumber) — lihat `07-terverifikasi/vietnamese.md` |
| `ms` Melayu | **162** | −45 | **RESOLUSI2026-12-10**: render halaman = **207 PENUH** (json lama kurang45) — lihat `07-terverifikasi/malay.md` |

##2. Provenance bank-kata (riwayat — DIBUANG operator 2026-12-10)

> ⚠️ **DIBUANG operator 2026-12-10 (file basi) — jangan dipulihkan** — seluruh isi `bank-kata/` dihapus dari disk atas perintah operator. Tabel di bawah = catatan provenance sejarah.

Sumber hidup kini = bank `07-terverifikasi/<lang>-N.md` (bank lama dibuang —
aturan anti-dobel). Semua kurasi **2026-12-10**:

| Bahasa | Lemma | Frasa umum | Sumber utama | Lisensi |
|---|---|---|---|---|
| `ms` Melayu | **370** | 50 | Wiktionary — Appendix:Malay Swadesh list | CC BY-SA |
| `tl` Tagalog | **377** | 68 | Wiktionary — Appendix:Tagalog Swadesh list | CC BY-SA |
| `tet` Tetum | **241** | 23 | Wiktionary — Appendix:Tetum Swadesh list (+ Wikivoyage phrasebook utk frasa) | CC BY-SA |
| `vi` Vietnam | **272** | 77 | Wiktionary — Appendix:Vietnamese Swadesh list | CC BY-SA |
| **Σ** | **1.260** | **218** | | |

##3. Antrean verifikasi penutur

~~`../../bank-kata/daftar_verifikasi.json`~~ (DIBUANG) — **42 entri** (tl26 · tet16) lestarinya di `sumber-kata.md [bagian 5]`
menunggu konfirmasi penutur asli sebelum arti/asal/ejaan dipertahankan.
Isi mentahnya: [`sumber-kata.md [bagian 5]`](sumber-kata.md [bagian 5]).

## 4. Berkas bench (uji romanisasi & kamus) — jalur 2026-12-10

| Berkas | Isi |
|---|---|
| `laboratorium/bench/<kode>/_bench_kata.txt` | sampel kata uji (dari bank 07-terverifikasi, urut `Frek`; TANPA arti — aman untuk referensi buta) |
| `laboratorium/bench/<kode>/_bench_referensi.txt` | referensi BUTA (`kata = arti` per baris; ditulis pihak lain) |
| `laboratorium/bench/<kode>/_bench_hasil.json` | hasil uji per kata |

> ~~`bank-kata/*_bench_*`~~ **dibuang operator 2026-12-10** — sumber kata bench
> kini = bank `07-terverifikasi` (`bench_kamus.py extract`). Bench mesin (romanisasi vs
> lirik Genius) tetap di `frasa/bench_tool.py`.

##5. Frekuensi — wordfreq3.1.1 + TNC via PyThaiNLP (status terkini2026-12-10)

| Status | Bahasa | Catatan |
|---|---|---|
| ✅ **asli (16)** | `id ja zh en ru ko ar tr fr hi ms vi de` + `fil` (alias sah utk `tl`) + `en` dipakai bersama `english-uk` | dipakai di file masing-masing — **diverifikasi tanpa warning fallback** |
| ❌ **tak ada** | `th` | `LookupError` — memang tak ada (bukan fallback) — **pengganti: TNC** `pythainlp.corpus.tnc` (`tnc_freq.txt`, CC0-1.0, 106.122 kata) dipakai di `thai.md` |
| ❌ **fallback asing → DITOLAK** | `jv`→`id` · `su`→`id` (kini dihapus dari kamus) · `bal`→`ur` (Urdu) · `plt`→`fr` (Prancis) | data asing = palsu, tidak dipakai |
| ⏳ **tak ada (5 lokal)** | `min mad ace btk` + korpus panjang utk semua | kandidat: korpus terbuka/penutur — menyusul |

> Syarat "frekuensi" untuk **penambahan bank** kini sebagian bisa diuji
> (wordfreq16 bahasa + TNC utk `th`); **korpus panjang** (coverage lirik) tetap `menyusul`.

## Sitasi
- Wiktionary Appendix (Swadesh list per bahasa) — CC BY-SA4.0
- Wikivoyage Tetum Phrasebook — CC BY-SA4.0
- Swadesh_wiktionary.json (turunan terstruktur) — CC BY-SA4.0
- Thai National Corpus (frekuensi `th`, via PyThaiNLP 5.4.0 `tnc_freq.txt`) — CC0-1.0


## 3. Perapian bank (2026-12-12 — operator: "tidak ada duplikat & menumpuk sumber")

Audit semua file (`hasil/bench-kamus/audit-bank.md`) menemukan **2.458 varian
kata tumpang tindih** antara tabel sumber (Swadesh `<lang>.md`) dan bank kerja
(`<lang>-N.md`) + 3 duplikat lintas file mesin + 3 baris kandidat berulang.
Perapian:
- varian yang SUDAH ada di bank dibuang dari tabel sumber (konsep Swadesh
  1-207 TETAP utuh; varian unik tak dihilangkan — pasangan romanisasi ikut
  terpangkas selaras bila jumlahnya cocok)
- mesin: baris ganda lintas file digabung (kandidat disatukan), daftar kandidat
  internal dide-duplikasi
- hasil akhir: **audit 0 temuan** · uji_e2e SEMUA HIJAU · bank kerja
  (`<lang>-N.md`) TAK TERSENTUH (mesin membacanya langsung)

## 4. Arsip sumber per bahasa (dari file yang digabung ke bank, 2026-12-12)

> Semua kata kini hidup di `07-terverifikasi/<lang>-N.md` (campur semua sumber).
> Bagian sumber+lisensi dari file lama diarsipkan di bawah.

### chinese.md

# Chinese — Mandarin (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Mandarin?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Hanzi (Hans/Hant)** — bukan Latin; baris biasa di lapisan kata (kolom metadata).

## Sumber (diverifikasi2026-12-10)


> Pinyin/kolom Latin di sumber = **romanisasi** — TIDAK disalin ke sini
> (romanisasi = engine `frasa/*.py`, lapisan lain).

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (213.210 baris, 11 file, urut abjad, nomor lanjut)

[`chinese-1.md`](chinese-1.md), [`chinese-2.md`](chinese-1.md), [`chinese-3.md`](chinese-1.md), [`chinese-4.md`](chinese-1.md), [`chinese-5.md`](chinese-1.md), [`chinese-6.md`](chinese-1.md), [`chinese-7.md`](chinese-1.md), [`chinese-8.md`](chinese-1.md), [`chinese-9.md`](chinese-1.md), [`chinese-10.md`](chinese-1.md), [`chinese-11.md`](chinese-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **213.210 baris** — urut abjad, 11 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 213.210** (mesin `../xx.py`) · **kolom Arti terisi 284** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 37.105 · typo 13 · tak-kamus 83.920

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### english.md [bagian English (UK)]

# English (UK) — British English (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang khas penutur Inggris (UK)?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.

> **Hubungan dengan [`english.md`](english-1.md)**: bahasa yang sama (`en`).
> Swadesh & frekuensi **dipakai bersama** di sana (tidak didobel di sini).
> File ini berisi **yang khas UK**: kosakata glossary + pasangan perbedaan.

## Sumber (diverifikasi2026-12-10)


##1. Kosakata khas UK — 103 headword (mentah, tanpa definisi)


##2. Istilah beda dengan AS — 6 pasangan


##3. Ejaan beda — 59 pasangan (tabel UK/US)


## Rekap (terverifikasi programatik)
- Glosarium istilah khas Inggris-Britania: **168** baris (103 entri + pasangan)
- Frekuensi/aliran = bersama [`english.md`](english-1.md) (file `english-1..7.md`)

## Status
- ✅ Selesai (2026-12-10): glosarium lengkap sesuai sumber
- ⏳ Klasifikasi ragam/istilah → `04-tata-bahasa` (menyusul)

### english.md

# English (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Amerika (English)?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Latin** — kolom metadata biasa (tak ada pembagian latin/non-latin).

## Sumber (diverifikasi2026-12-10)


> Varian: sumber memuat bentuk umum Inggris (termasuk arkaik `thou`) —
> American vs British (e.g. `color`/`colour`) tidak dibedakan di sini
> (catatan ortografi = menyusul bila perlu). Label gramatikal sumber
> `(masculine)` dsb. tidak disalin — hanya bentuk kata.

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (301.917 baris, 16 file, urut abjad, nomor lanjut)

[`english-1.md`](english-1.md), [`english-2.md`](english-1.md), [`english-3.md`](english-1.md), [`english-4.md`](english-1.md), [`english-5.md`](english-1.md), [`english-6.md`](english-1.md), [`english-7.md`](english-1.md), [`english-8.md`](english-1.md), [`english-9.md`](english-1.md), [`english-10.md`](english-1.md), [`english-11.md`](english-1.md), [`english-12.md`](english-1.md), [`english-13.md`](english-1.md), [`english-14.md`](english-1.md), [`english-15.md`](english-1.md), [`english-16.md`](english-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **301.917 baris** — urut abjad, 16 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 0** (mesin `../xx.py`) · **kolom Arti terisi 214** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 8.811 · web 125 · typo 1.136 · pendek 8.016

## Status
- ⚠️ 1 token kalimat Tatoeba TIDAK dimasukkan = typo di sumber asli (`dictionnary`) — jujur dicatat


- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### indonesian.md

# Indonesian — Bahasa Indonesia (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Bahasa Indonesia?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Latin** — kolom metadata biasa.

> **Bahasa lokal Indonesia**: **tidak ada lagi** di lapisan ini —
> javanese · sundanese · buginese · makassarese · musi · betawi · osing
> **dihapus** atas permintaan operator (2026-12-10) — tak ada di lapisan mana pun.

## Sumber (diverifikasi2026-12-10)


##1. Swadesh 207 konsep


## 2. Daftar kata — BANK PENUH (30.053 baris, 2 file, urut abjad, nomor lanjut)

[`indonesian-1.md`](indonesian-1.md), [`indonesian-2.md`](indonesian-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **30.053 baris** — urut abjad, 2 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 0** (mesin `../xx.py`) · **kolom Arti terisi 0** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 304 · web 65 · typo 7 · pendek 691

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ KBBI belum di-scrape (menyusul) — koreksi ejaan baku diterapkan di `03-arti-dan-bukti`
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### japanese.md

# Japanese (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Jepang?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Kana (hiragana/katakana) + Kanji** — bukan Latin; tetap baris biasa di
lapisan kata (tak ada pembagian latin/non-latin, sesuai keputusan struktur).

## Sumber (diverifikasi2026-12-10)


##1. Swadesh 207 konsep (5 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (160.898 baris, 9 file, urut abjad, nomor lanjut)

[`japanese-1.md`](japanese-1.md), [`japanese-2.md`](japanese-1.md), [`japanese-3.md`](japanese-1.md), [`japanese-4.md`](japanese-1.md), [`japanese-5.md`](japanese-1.md), [`japanese-6.md`](japanese-1.md), [`japanese-7.md`](japanese-1.md), [`japanese-8.md`](japanese-1.md), [`japanese-9.md`](japanese-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **160.898 baris** — urut abjad, 9 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 160.864** (mesin `../xx.py`) · **kolom Arti terisi 167** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 49.439 · typo 6 · fragmen 4.635

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### korean.md

# Korean (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Korea?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Hangul** — bukan Latin; baris biasa di lapisan kata (kolom metadata).

## Sumber (diverifikasi2026-12-10)


##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (26.968 baris, 2 file, urut abjad, nomor lanjut)

[`korean-1.md`](korean-1.md), [`korean-2.md`](korean-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **26.968 baris** — urut abjad, 2 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 26.966** (mesin `../xx.py`) · **kolom Arti terisi 141** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 3.150 · typo 14

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### malay.md

# Malay (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Melayu (Malaysia/Brunei/Singapura)?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Rumi (Latin)** — kolom metadata. **Jawi (aksara Arab Melayu)** juga ada
di sumber (aksara asli historis) — relevan untuk proyek romanisasi, dicatat di bawah.

## Sumber (diverifikasi2026-12-10)


> **Jawi**: kolom sumber memuat bentuk Jawi (`اکو` = aku) — **tidak disalin** ke
> sini (Rumi = baku modern); Jawi→Rumi justru domain romanisasi engine.

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (27.824 baris, 2 file, urut abjad, nomor lanjut)

[`malay-1.md`](malay-1.md), [`malay-2.md`](malay-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **27.824 baris** — urut abjad, 2 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 0** (mesin `../xx.py`) · **kolom Arti terisi 369** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 257 · web 56 · typo 3 · pendek 589

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### russian.md

# Russian (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Rusia?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Kiril** — bukan Latin; baris biasa di lapisan kata (kolom metadata).

## Sumber (diverifikasi2026-12-10)


> **Tanda tekanan** (`и́` = acute kombinasi) di sumber = metadata pelafalan —
> **dibuang** dari daftar mentah (seperti pinyin tidak ikut di `chinese.md`).

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (665.719 baris, 34 file, urut abjad, nomor lanjut)

[`russian-1.md`](russian-1.md), [`russian-2.md`](russian-1.md), [`russian-3.md`](russian-1.md), [`russian-4.md`](russian-1.md), [`russian-5.md`](russian-1.md), [`russian-6.md`](russian-1.md), [`russian-7.md`](russian-1.md), [`russian-8.md`](russian-1.md), [`russian-9.md`](russian-1.md), [`russian-10.md`](russian-1.md), [`russian-11.md`](russian-1.md), [`russian-12.md`](russian-1.md), [`russian-13.md`](russian-1.md), [`russian-14.md`](russian-1.md), [`russian-15.md`](russian-1.md), [`russian-16.md`](russian-1.md), [`russian-17.md`](russian-1.md), [`russian-18.md`](russian-1.md), [`russian-19.md`](russian-1.md), [`russian-20.md`](russian-1.md), [`russian-21.md`](russian-1.md), [`russian-22.md`](russian-1.md), [`russian-23.md`](russian-1.md), [`russian-24.md`](russian-1.md), [`russian-25.md`](russian-1.md), [`russian-26.md`](russian-1.md), [`russian-27.md`](russian-1.md), [`russian-28.md`](russian-1.md), [`russian-29.md`](russian-1.md), [`russian-30.md`](russian-1.md), [`russian-31.md`](russian-1.md), [`russian-32.md`](russian-1.md), [`russian-33.md`](russian-1.md), [`russian-34.md`](russian-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **665.719 baris** — urut abjad, 34 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 665.719** (mesin `../xx.py`) · **kolom Arti terisi 317** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 43.738 · typo 24 · pendek 3.358

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### tagalog.md

# Tagalog / Filipino (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Filipina?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Latin** — kolom metadata biasa. **Filipino = standar nasional** yang
berbasis Tagalog (keduanya merujuk kosakata yang sama di sumber ini).

## Sumber (diverifikasi2026-12-10)


##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (29.615 baris, 2 file, urut abjad, nomor lanjut)

[`tagalog-1.md`](tagalog-1.md), [`tagalog-2.md`](tagalog-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **29.615 baris** — urut abjad, 2 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 0** (mesin `../xx.py`) · **kolom Arti terisi 362** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 155 · web 59 · pendek 410

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### thai.md

# Thai (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Thailand?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Thai (abugida)** — bukan Latin; baris biasa di lapisan kata (kolom metadata).

## Sumber (diverifikasi2026-12-10)


> **Tanda `M*` DIPERTAHANKAN** untuk Thai (berbeda dari Arab/Rusia):
> vokal di atas/bawah (`ิ ี ุ ู`) & tanda nada (`่ ้ ๊ ๋`) = **fonem wajib**
> menempel huruf — membuangnya = merusak kata. Konsisten aturan
> [`batas-kelas-karakter.md`](../00-karakter/batas-kelas-karakter.md):
> `L*`+`M*` = huruf utuh (NFC). (Arab/Rusia beda: tanda mereka = metadata
> pelafalan opsional → boleh dibuang.)

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)


## 2. Daftar kata — BANK PENUH (26.592 baris, 2 file, urut abjad, nomor lanjut)

[`thai-1.md`](thai-1.md), [`thai-2.md`](thai-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **26.592 baris** — urut abjad, 2 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 26.592** (mesin `../xx.py`) · **kolom Arti terisi 267** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 55.481 · typo 51 · tak-kamus 24.032

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ✅ Frekuensi `th` = TNC (`tnc_freq.txt`, CC0-1.0) — wordfreq `th` memang tak ada (LookupError)
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

### vietnamese.md

# Vietnamese (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Vietnam?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Latin (Quốc ngữ)** — aksara khas `â ê ô ơ ư` +6 nada (huruf precomposed,
bukan `M*` menempel) — kolom metadata biasa.

## Sumber (diverifikasi2026-12-10)


> **Resolusi gap lama `vi−26`** (json Swadesh kita dulu cuma181):
> **25 konsep ternyata ADA** di halaman (json lama belum terisi — kini penuh)
> + **1 memang kosong** (#2 — halaman menunjuk artikel *Vietnamese pronouns*
> karena pronomina Vietnam kompleks). Jadi `perlu verifikasi` lama **terpecahkan**.

##1. Swadesh 207 konsep (1 kosong → tercatat jujur)


## 2. Daftar kata — BANK PENUH (9.987 baris, 1 file, urut abjad, nomor lanjut)

[`vietnamese-1.md`](vietnamese-1.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **9.987 baris** — urut abjad, 1 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 9.987** (mesin `../xx.py`) · **kolom Arti terisi 271** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 197 · web 52 · typo 5 · pendek 387

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ✅ Nada Vietnam = `M*` fonem, dipertahankan utuh (NFC)
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)

---
## 5. Antrean & keputusan kandidat [digabung 2026-12-13]


> File ini pernah hilang dari disk (tak pernah ter-commit) — **dibangun ulang
> 2026-12-11** dari rujukan 6 dokumen. Isinya = pintu masuk tunggal semua
> "yang menunggu keputusan manusia".

## 1. Antrean verifikasi penutur (riwayat bank-kata, 2026-12-10)

**42 entri** menunggu konfirmasi penutur asli (tl/Filipina 26 · tet/Timor-Leste 16) —
warisan kurasi bank lama (`~~bank-kata/~~` dibuang operator; provenance di
[`sumber-kata.md`](sumber-kata.md)). Entri aslinya berformat `kata = arti usulan`
— sebagian sudah tercakup oleh padanan sah `../03-arti-dan-bukti/`.

## 2. Antrean multi-sense — SUDAH DIGABUNG ke verifikasi-<lang>.md (2026-12-13)

Daftar multi-sense per bahasa pernah berdiri sendiri (`verifikasi-*-multi-sense.md`).
Aturan rumah: daftar isian **digabung satu file per bahasa** — kini semua ada di
[`../03-arti-dan-bukti/verifikasi-<lang>.md`](../03-arti-dan-bukti/README.md)
(vietnamese · tagalog · malay · thai · japanese). Baris Turki & Arab dibuang saat
bahasa itu keluar lingkup. Laporan cakupan:
[`laporan-cakupan.md`](../../hasil/bench-kamus/laporan-cakupan.md).

## 3. Format keputusan (satu baris per kata)

```
| kata | padanan_lama | DIPUTUSKAN: padanan baru | sumber keputusan | tanggal |
```

- **DIPUTUSKAN** = penutur/operator memilih satu padanan Indonesia (boleh tulis
  sendiri di luar kandidat).
- Setelah diputuskan: baris diangkat ke bank `07-terverifikasi` (kolom `Arti`) lewat
  `../laboratorium/perbarui_bank.py` atau edit langsung, **lalu catat
  keputusannya di sini** (anti-lupa, seperti pola RESOLUSI di `sumber-kata.md`).
- Yang ditandai `—` = tidak dipakai di lirik → tidak perlu diterjemahkan.

## 4. Aturan

1. **Jangan mengarang** — tidak yakin → biarkan kosong, jangan diisi.
2. Setiap keputusan punya **sumber** (penutur asli / operator / referensi).
3. Angka dampak: isi daftar Tier-1 menutup 47–96% token lirik
   (lihat [`../../hasil/bench-kamus/laporan-cakupan.md`](../../hasil/bench-kamus/laporan-cakupan.md)).

## 5. Panen SEA 2026-12-17 [PanLex CC0 + ALT CC-BY 4.0]

Kata km/lo/my/tet baru masuk lewat `07-terverifikasi/<bahasa>-02.md` [kunci
jawaban → induk 01 via `bangun_01_semua` sumber 2a], bukan lewat daftar mentah:

| Sumber | Isi | Lisensi |
|---|---|---|
| PanLex Lite (`laboratorium/sumber/panlex/`) | padanan **ind-000** tervalidasi glosa [frek-ind.json · maks 4 kata · tanpa angka/tanda] utk `khm-000`/`lao-000`/`mya-000`/`tet-000` | **CC0 1.0** |
| ALT Parallel Corpus (`laboratorium/sumber/alt/`) | frek kemunculan kata [longest-match] dari 20.106 kalimat `data_khm/lo/my.txt` | **CC BY 4.0** [NICT] |

Builder: `../../laboratorium/bangun/panen_sea_cc0.py` · rincian lisensi &
URL unduhan di [`../../laboratorium/sumber/README.md`](../../laboratorium/sumber/README.md).
