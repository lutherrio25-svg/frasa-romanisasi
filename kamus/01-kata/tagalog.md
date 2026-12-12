# Tagalog / Filipino (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Filipina?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Latin** — kolom metadata biasa. **Filipino = standar nasional** yang
berbasis Tagalog (keduanya merujuk kosakata yang sama di sumber ini).

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi | Catatan jujur |
|---|---|---|---|
| Swadesh Wiktionary (`Appendix:Tagalog_Swadesh_list` → auto-template `Module:Swadesh/data/tl`) | **207 konsep** | CC BY-SA4.0 | gloss English & label `(polite)` tidak ikut disalin; rujukan: Pottier, *Parlons tagalog* |
| `wordfreq`3.1.1 (**`fil`**) | 100 kata teratas | data frekuensi terbuka | **kode `fil` dipanggil langsung** — `tl`→`fil` itu alias sah (Filipino = standar Tagalog, **bukan** fallback asing seperti bal→Urdu) |
| ~~`bank-kata/`~~ | **dibuang operator (2026-12-10)** — lemma/frasa tetap tercatat di file ini sebagai dokumentasi | — | — |

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)

| № | Kata (mentah) | Romanisasi (mesin) |
|---|---|
| 96 | dumura | — |
| 98 | umihip | — |
| 104 | mag-isip | — |
| 105 | umamoy | — |
| 112 | mangaso | — |
| 116 | sumaksak | — |
| 117 | kamutin | — |
| 130 | pumisil | — |
| 131 | magkuskos | — |
| 133 | magpunas | — |
| 137 | magtali | — |
| 138 | magtahi | — |
| 144 | umagos | — |

## 2. Daftar kata — BANK PENUH (29.615 baris, 2 file, urut abjad, nomor lanjut)

[`tagalog-1.md`](tagalog-1.md), [`tagalog-2.md`](tagalog-2.md)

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
