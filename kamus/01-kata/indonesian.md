# Indonesian — Bahasa Indonesia (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Bahasa Indonesia?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Latin** — kolom metadata biasa.

> **Bahasa lokal Indonesia**: **tidak ada lagi** di lapisan ini —
> javanese · sundanese · buginese · makassarese · musi · betawi · osing
> **dihapus** atas permintaan operator (2026-12-10) — tak ada di lapisan mana pun.

## Sumber (diverifikasi2026-12-10)

| Sumber | Untuk | Lisensi | Catatan jujur |
|---|---|---|---|
| Swadesh Wiktionary (`Module:Swadesh/data/id`) | **207 konsep** | CC BY-SA4.0 | gloss English & label gramatikal tidak ikut |
| `wordfreq`3.1.1 (`id`) | **100** kata teratas | data frekuensi terbuka | **asli, TIDAK fallback** |
| KBBI (Kemendikbud) | rujukan ejaan id | Kemendikbud | belum di-scrape — menyusul |
| Kategori/Indeks Swadesh Wiktionary (434 halaman) | cakupan bahasa lokal | CC BY-SA4.0 | tak ada: Madurese · Acehnese · Balinese · Batak · Minangkabau → lihat §3 |

##1. Swadesh 207 konsep

| № | Kata (mentah) | Romanisasi (mesin) |
|---|---|
| 4 | kami ( exclusive ), kita ( inclusive ) | — |
| 9 | di sini | — |
| 10 | di sana , di situ | — |
| 13 | di mana | — |
| 37 | laki-laki | — |
| 58 | pepagan | — |
| 105 | membau | — |
| 111 | kelahi | — |
| 117 | mengaruk | — |
| 123 | baring | — |
| 124 | duduk ( action, state ) | — |
| 125 | berdiri ( action, state ) | — |
| 144 | alir | — |

## 2. Daftar kata — BANK PENUH (30.053 baris, 2 file, urut abjad, nomor lanjut)

[`indonesian-1.md`](indonesian-1.md), [`indonesian-2.md`](indonesian-2.md)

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
