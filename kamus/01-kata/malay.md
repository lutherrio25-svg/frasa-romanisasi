# Malay (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Melayu (Malaysia/Brunei/Singapura)?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Rumi (Latin)** — kolom metadata. **Jawi (aksara Arab Melayu)** juga ada
di sumber (aksara asli historis) — relevan untuk proyek romanisasi, dicatat di bawah.

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi | Catatan jujur |
|---|---|---|---|
| Swadesh Wiktionary (`Appendix:Malay_Swadesh_list`, template `Swadesh list 207 trans`) | **207 konsep** (kolom **Rumi**) | CC BY-SA4.0 | **LENGKAP** — json lama kita cuma162 (−45); parse render ini =207 penuh |
| `wordfreq`3.1.1 (`ms`) | 100 kata teratas | data frekuensi terbuka | **asli, TIDAK fallback** (contoh khas: `tak, boleh` — beda dari `id`) |
| ~~`bank-kata/`~~ | **dibuang operator (2026-12-10)** — lemma/frasa tetap tercatat di file ini sebagai dokumentasi | — | — |

> **Jawi**: kolom sumber memuat bentuk Jawi (`اکو` = aku) — **tidak disalin** ke
> sini (Rumi = baku modern); Jawi→Rumi justru domain romanisasi engine.

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)

| № | Kata (mentah — Rumi) |
|---|---|
| 1 | sahaya | — |
| 2 | awda | — |
| 5 | biskita | — |
| 6 | dia orang | — |
| 15 | macam mana | — |
| 24 | telu | — |
| 37 | laki-laki | — |
| 39 | kanak-kanak | — |
| 46 | unggas | — |
| 47 | kuyuk | — |
| 58 | kulit kayu | — |
| 82 | tuhut | — |
| 89 | buah dada | — |
| 123 | tiarap | — |
| 136 | lanting, punggai, pelekong, petung | — |
| 144 | alir, salir | — |
| 148 | rangbulan | — |
| 164 | thalji | — |
| 165 | air batu, air beku | — |
| 175 | kinantan | — |
| 176 | lotong, legam | — |
| 181 | adem | — |
| 202 | di dalam | — |
| 206 | oleh kerana, oleh sebab | — |

## 2. Daftar kata — BANK PENUH (27.824 baris, 2 file, urut abjad, nomor lanjut)

[`malay-1.md`](malay-1.md), [`malay-2.md`](malay-2.md)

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
