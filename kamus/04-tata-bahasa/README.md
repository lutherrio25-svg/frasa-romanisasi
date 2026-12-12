# 04 — TATA BAHASA (POS · jenis · partikel · ragam)

**Peran**: data gramatikal untuk mesin **terjemahan tanpa LLM** — label POS =
penata urutan kata · label jenis (kata/nama/merek) = pelindung nama pribadi ·
partikel = pembuang penanda · ragam = register.

## Isi

| Jenis | File | Keterangan |
|---|---|---|
| **POS mesin** | `mesin/pos-<bahasa>-N.jsonl` (24 file) | rekaman `{kata, pos, golongan, sumber}` dari Wiktionary (kaikki) + tagger offline (unidic·jieba·PyThaiNLP). Coverage: ja/zh/th 100% · en 62% · ko 46% · vi 43% · id 39% · ru 33% · tl 29% · ms 20% |
| **Label jenis** | `label-<bahasa>.json` (14 file) | peta `nama`/`toponim`/`merek` = **jangan diterjemahkan** (cukup romanisasi) · `kata+<jenis>` = homograf dilindungi · ±150.000 entri terlabel |
| **Catatan tata bahasa** | `<bahasa>.md` (14 file) | pola kalimat, partikel/konjungsi/adposisi, negasi, ragam per bahasa |
| **Data Indonesia** | `normalisasi-indonesian.json` · `sinonim-indonesian.json` · `frasa-umum.json` | normalisasi lisan→baku · sinonim & register · frasa lazim id↔en |
| Fondasi | `sumber-tata-bahasa.md` | sumber + lisensi |

## Aturan

1. Setiap label berbukti (Wiktionary / pengelompokan standar / tagger offline)
2. Verifikasi programatik — angka = isi file
3. POS = **peta mesin**, bukan tugas tata bahasa untuk manusia
4. Romanisasi tetap domain `mesin/romanisasi.py` (anti-dobel)
5. Sinonim hanya yang benar-benar bebas makna (pelajaran: `saya`≠`kami`)

## Status jujur

- POS km/lo/my/tet belum ada — menunggu tagger yang layak, tidak dipaksakan
- Frasa berperan komposisi (klausa verba) sengaja tidak dibuat entri frasa
