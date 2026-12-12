# Tata Bahasa — Lapisan 4 (POS · partikel · ragam)

**Pertanyaan: kata ini golongan apa, partikelnya apa, ragamnya bagaimana?**

Fase gramatikal — 00–03 tuntas. Fungsi lapisan ini untuk mesin **terjemahan tanpa LLM**:
label POS = penata urutan kata · tabel partikel = pembuang penanda · ragam = register.
Selain itu: **klasifikasi jenis kata** (kata/nama/merek) = tugas lapisan ini.

## Isi
- **`mesin/pos-<lang>-N.jsonl` (33 file)** — **850.124 rekaman POS** (yang tercakup dari 3.085.881 token bank)
  (2026-12-11): Wiktionary (kaikki) + fallback tagger offline (unidic·jieba·PyThaiNLP).
  Format: `{"kata", "pos": [mentah], "golongan": [kata benda/kerja/sifat/dst], "sumber"}`.
  Coverage: **ja/zh/th 100%** · en 62% (187.297) · hi 51% · ~~ar 10%~~ (ar dihapus dari lingkup) · ko 46% · vi 43% · fr 40% · id 39% · ru 33% ·
  tl 29% · de/tr 24% · ms 20% · ar 10% (tanpa tagger offline untuk bahasa ini).
  Jenis (nama/toponim/merek) terpisah di `label-<lang>.json`.
- **`label-<lang>.json` (15 file)** — peta mesin **jenis** untuk seluruh bank `01-kata`
  (3.085.881 token): `nama` / `toponim` / `merek` = **jangan diterjemahkan** (cukup
  romanisasi) · `kata+<jenis>` = homograf dilindungi (terjemahkan sbg kata umum) ·
  tanpa label = kata umum. Tier frekuensi dari kolom `Frek`: T1 ≤10.000 (inti lirik)
  · T2 ≤100.000 · T3 sisanya. **283.636 token terlabel** (2026-12-10).
- 15 file per bahasa: POS Swadesh 207 (pengelompokan standar, 100% terlabel) +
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
