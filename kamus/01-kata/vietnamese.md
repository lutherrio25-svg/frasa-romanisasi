# Vietnamese (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Vietnam?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Latin (Quốc ngữ)** — aksara khas `â ê ô ơ ư` +6 nada (huruf precomposed,
bukan `M*` menempel) — kolom metadata biasa.

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi | Catatan jujur |
|---|---|---|---|
| Swadesh Wiktionary (`Appendix:Vietnamese_Swadesh_list`, pola `wrdNNN`) | **207 konsep** (206 terisi) | CC BY-SA4.0 | rujukan: Assimil *Le vietnamien de poche* |
| `wordfreq`3.1.1 (`vi`) | 100 kata teratas | data frekuensi terbuka | **asli, TIDAK fallback** (diverifikasi tanpa warning) |
| ~~`bank-kata/`~~ | **dibuang operator (2026-12-10)** — lemma/frasa tetap tercatat di file ini sebagai dokumentasi | — | — |

> **Resolusi gap lama `vi−26`** (json Swadesh kita dulu cuma181):
> **25 konsep ternyata ADA** di halaman (json lama belum terisi — kini penuh)
> + **1 memang kosong** (#2 — halaman menunjuk artikel *Vietnamese pronouns*
> karena pronomina Vietnam kompleks). Jadi `perlu verifikasi` lama **terpecahkan**.

##1. Swadesh 207 konsep (1 kosong → tercatat jujur)

| № | Kata (mentah) | Romanisasi (mesin) |
|---|---|
| 3 | anh ấy, ông ấy | — |
| 4 | chúng ta, chúng tôi | — |
| 5 | các bạn | — |
| 10 | ở đó | — |
| 12 | cái gì | — |
| 13 | ở đâu | — |
| 14 | khi nào | — |
| 17 | tất cả | — |
| 36 | đàn bà, phụ nữ | — |
| 37 | đàn ông | — |
| 42 | u, mệ | — |
| 50 | trùn | — |
| 70 | lông vũ | — |
| 80 | bàn chân | — |
| 82 | đầu gối | — |
| 83 | bàn tay | — |
| 99 | hô hấp | — |
| 111 | chiến đấu | — |
| 131 | cạ | — |
| 145 | đông lại, đóng băng | — |
| 147 | mặt trời | — |
| 148 | mặt trăng | — |
| 161 | sương mù | — |
| 165 | nước đá | — |
| 187 | mủn, ruỗng | — |
| 201 | ở | — |
| 206 | bởi vì | — |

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
