# Thai (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Thailand?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Thai (abugida)** — bukan Latin; baris biasa di lapisan kata (kolom metadata).

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi | Catatan jujur |
|---|---|---|---|
| Swadesh Wiktionary (`Appendix:Thai_Swadesh_list` — tabel manual) | 207 konsep | CC BY-SA4.0 | kolom Thai saja — kolom *Transliteration* (romanisasi) TIDAK ikut; label asal (Sanskrit) dibuang dari bentuk |
| `wordfreq`3.1.1 (`th`) | **TIDAK ADA** | — | **jujur: `LookupError`** (bukan fallback — th memang tak ada di wordfreq) — frekuensi Thailand = menyusul (korpus terpisah) |
| `pythainlp.corpus.tnc` (`tnc_freq.txt` — Thai National Corpus) | **106.122 kata unik · 33.535.658 token** | CC0-1.0 | **pengganti frekuensi** — wordfreq `th` memang tak ada; entri TNC sudah tersegmentasi kata |

> **Tanda `M*` DIPERTAHANKAN** untuk Thai (berbeda dari Arab/Rusia):
> vokal di atas/bawah (`ิ ี ุ ู`) & tanda nada (`่ ้ ๊ ๋`) = **fonem wajib**
> menempel huruf — membuangnya = merusak kata. Konsisten aturan
> [`batas-kelas-karakter.md`](../00-karakter/batas-kelas-karakter.md):
> `L*`+`M*` = huruf utuh (NFC). (Arab/Rusia beda: tanda mereka = metadata
> pelafalan opsional → boleh dibuang.)

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)

| № | Kata (mentah) | Romanisasi (mesin) |
|---|---|
| 5 | พวกคุณ | phuakkhun |
| 9 | ที่นี่ | thini |
| 10 | ที่นั่น | thinan |
| 11 | ผู้ใด | phudai |
| 13 | ที่ใด | thidai |
| 16 | ไม่ใช่ | mai chai |
| 20 | สองสาม | song sam |
| 57 | รากไม้ | rak mai |
| 58 | เปลือกไม้ | peluekmai |
| 70 | ขนนก | khananok |
| 79 | เล็บมือ | lepmue |
| 105 | มีกลิ่น, ได้กลิ่น | mi klin, dakailin |
| 108 | มีชีวิต | michiwit |
| 145 | แช่แข็ง | chaekhaeng |
| 186 | ไม่ดี | mai di |

## 2. Daftar kata — BANK PENUH (26.592 baris, 2 file, urut abjad, nomor lanjut)

[`thai-1.md`](thai-1.md), [`thai-2.md`](thai-2.md)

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
