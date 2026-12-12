# Tata Bahasa — Lapisan 4 (POS · partikel · ragam)

**Pertanyaan: kata ini golongan apa, partikelnya apa, ragamnya bagaimana?**

Fase gramatikal — 00–03 tuntas. Fungsi lapisan ini untuk mesin **terjemahan tanpa LLM**:
label POS = penata urutan kata · tabel partikel = pembuang penanda · ragam = register.
Selain itu: **klasifikasi jenis kata** (kata/nama/merek) = tugas lapisan ini.

## Isi
- **`mesin/pos-<lang>-N.jsonl` (24 file)** — **850.113 rekaman POS** (tercakup dari bank pra-ramping; POS km/lo/my/tet belum ada)
  (2026-12-11): Wiktionary (kaikki) + fallback tagger offline (unidic·jieba·PyThaiNLP).
  Format: `{"kata", "pos": [mentah], "golongan": [kata benda/kerja/sifat/dst], "sumber"}`.
  Coverage: **ja/zh/th 100%** · en 62% · ko 46% · vi 43% · id 39% · ru 33% · (hi/fr/ar keluar lingkup 2026-12-12) ·
  tl 29% · de/tr 24% · ms 20% · ar 10% (tanpa tagger offline untuk bahasa ini).
  Jenis (nama/toponim/merek) terpisah di `label-<lang>.json`.
- **`label-<lang>.json` (13 file)** — peta mesin **jenis** untuk seluruh bank `01-kata`
  (20.654 baris berarti + inventaris 1.405.156): `nama` / `toponim` / `merek` = **jangan diterjemahkan** (cukup
  romanisasi) · `kata+<jenis>` = homograf dilindungi (terjemahkan sbg kata umum) ·
  tanpa label = kata umum. Tier frekuensi dari kolom `Frek`: T1 ≤10.000 (inti lirik)
  · T2 ≤100.000 · T3 sisanya. **150.377 entri terlabel** (2026-12-12, +7.594 dari gloss/pos Wiktionary).
- per bahasa: POS Swadesh 207 (pengelompokan standar, 100% terlabel) +
  tabel partikel/konjungsi/adposisi (Wiktionary kategori, CC BY-SA 4.0) + catatan ragam
- [`sumber-tata-bahasa.md`](sumber-tata-bahasa.md) — fondasi sumber + lisensi

## Aturan
1. Setiap label berbukti (Wiktionary / pengelompokan standar / tagger offline)
2. Verifikasi programatik — angka = isi file
3. Romanisasi tetap domain `../xx.py` (anti-dobel)

## Status
- ✅ POS Swadesh + partikel + ragam selesai (2026-12-10)
- ✅ Perluasan POS ke bank kata **SELESAI** — 1.208.636 rekaman (`mesin/`,
  Wiktionary + Unidic/jieba/PyThaiNLP; ja/zh/th 100% · en 62%)

> **Status 2026-12-12**: label nama/toponim km/lo/my/tet SUDAH ada (diperluas
> +7.594 entri dari gloss/pos Wiktionary); **POS mesin 4 bahasa SEA belum ada**
> (tagger terpasang: Kiwi ko · fugashi ja · sisa = heuristik) — menunggu
> tagger km/lo/my/tet yang layak, bukan dipaksakan.

> **Ditambah 2026-12-13** [bisa direvisi penutur]: `normalisasi-indonesian.json`
> [bahasa Indonesia sehari-hari -> baku: lo/gue/nggak/aja — supaya input tak kaku]
> + `sinonim-indonesian.json` [sinonim & register: santai/lirik — supaya output
> tak kaku]. Keduanya dibaca mesin; kunci Indonesia di bank 01 mengisi kolom
> Arti dengan alternatif gaya dari sini.
