# 02 — KALIMAT

**Peran**: kalimat contoh per bahasa + peta pola kalimat dunia — bahan uji
mesin dan referensi struktur bahasa.

## Isi — 798 kalimat · 14 file bahasa

`<bahasa>.md` — tiap baris `| № | Kalimat | Romanisasi | Sumber |`. Dua jenis
sumber: **Tatoeba** (CC BY 2.0 FR, atribusi via ID per kalimat) dan
**`kurasi-asisten` / `disusun (orisinal)`** (kalimat sederhana disusun dari
kosakata `01-kata`, mengikuti pola Indonesia baku).

| Bahasa | Baris | Bahasa | Baris |
|---|---|---|---|
| english · malay · tagalog · vietnamese | 65 | chinese · indonesian · russian · thai | 60 |
| japanese | 59 | korean | 56 |
| burmese · khmer | 55 | tetum | 38 |
| lao | 35 | | |

## Referensi

- [`pola-kalimat-dunia.md`](pola-kalimat-dunia.md) — urutan S-P-O-Pel-K per
  bahasa dunia + **8 pola kalimat baku Indonesia**: S-P · S-P-O · S-P-Pel ·
  S-P-K · S-P-O-Pel · S-P-O-K · S-P-Pel-K · S-P-O-Pel-K (K selalu akhir)
- [`sumber-kalimat.md`](sumber-kalimat.md) — asal & lisensi korpus kalimat

## Aturan

1. Sumber + lisensi wajib — Tatoeba CC BY 2.0 FR; atribusi via ID (`tatoeba.org/sentences/<id>`)
2. Lirik jangan disalin penuh — cukup pola/frasa pendek (`sumber-kalimat.md`)
3. Jumlah per file dihitung dari data unduhan (verifikasi programatik)

## Audit silang (cakupan kosakata vs `01-kata`)

±99% token kalimat ada di bank `01-kata` (audit 2026-12-11: 5.764/5.821);
2 pengecualian jujur = typo sumber Tatoeba (`dictionnary`, `nar`) yang sengaja
tidak dimasukkan kamus. 382 kata dari kalimat sudah masuk aliran `01-kata`.

## Konsumen

`mesin/terjemahan.py` (pola & uji pola) · `alat/uji_terjemahan.py` ·
`laboratorium/penilai_cakupan.py` (sampel) · `alat/uji_e2e.py`.
