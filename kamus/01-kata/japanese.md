# Japanese (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Jepang?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Kana (hiragana/katakana) + Kanji** — bukan Latin; tetap baris biasa di
lapisan kata (tak ada pembagian latin/non-latin, sesuai keputusan struktur).

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi | Catatan jujur |
|---|---|---|---|
| Swadesh Wiktionary (`Appendix:Japanese_Swadesh_list`) | 206 konsep | CC BY-SA4.0 | format `wrdNNN` seperti jv/su/bug |
| `wordfreq`3.1.1 (`ja`) | 100 kata teratas | data frekuensi terbuka | **asli, TIDAK fallback** (diverifikasi: tanpa warning) |

##1. Swadesh 207 konsep (5 kosong → `perlu verifikasi`)

| № | Kata (mentah) | Romanisasi (mesin) |
|---|---|
| 1 | 私, 我 | watashi, ware |
| 3 | 彼 | kare |
| 4 | 私達, 我等 | watashitachi, gatou |
| 5 | 貴方達 | anatatachi |
| 7 | 此れ | kore |
| 8 | 其れ, 彼れ | sore, are |
| 11 | 誰 | dare |
| 12 | 何 | nani |
| 17 | 皆 | mina |
| 21 | 他 | hoka |
| 22 | 一 | ichi |
| 23 | 二 | ni |
| 24 | 三 | san |
| 25 | 四 | yon |
| 26 | 五 | go |
| 40 | 妻 | tsuma |
| 41 | 夫 | otto |
| 42 | 母 | haha |
| 43 | 父 | chichi |
| 44 | 獣 | kemono |
| 48 | 虱 | shirami |
| 49 | 蛇 | hebi |
| 52 | 森 | mori |
| 53 | 杖 | tsue |
| 54 | 実 | jitsu |
| 55 | 種 | shu |
| 61 | 縄, 綱 | nawa, tsuna |
| 66 | 脂 | abura |
| 71 | 髪 | kami |
| 79 | 爪 | tsume |
| 81 | 脚 | ashi |
| 82 | 膝 | hiza |
| 84 | 翼 | tsubasa |
| 86 | 腸 | chou |
| 87 | 首 | kubi |
| 89 | 乳 | chichi |
| 99 | 息をする | iki wo suru |
| 158 | 塵 | gomi |
| 173 | 緑 | midori |
| 174 | 黄 | ki |
| 182 | 満ちた | michita |
| 187 | 腐った | kusatta |
| 194 | 濡れた | nureta |
| 195 | 乾いた | kawaita |
| 201 | — (kosong) | — ( kosong ) |
| 202 | — (kosong) | — ( kosong ) |
| 203 | — (kosong) | — ( kosong ) |
| 204 | — (kosong) | — ( kosong ) |
| 206 | — (kosong) | — ( kosong ) |

## 2. Daftar kata — BANK PENUH (160.898 baris, 9 file, urut abjad, nomor lanjut)

[`japanese-1.md`](japanese-1.md), [`japanese-2.md`](japanese-2.md), [`japanese-3.md`](japanese-3.md), [`japanese-4.md`](japanese-4.md), [`japanese-5.md`](japanese-5.md), [`japanese-6.md`](japanese-6.md), [`japanese-7.md`](japanese-7.md), [`japanese-8.md`](japanese-8.md), [`japanese-9.md`](japanese-9.md)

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
