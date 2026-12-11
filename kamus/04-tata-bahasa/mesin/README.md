# mesin/ — berkas POS (format mesin)

Golongan kata (POS) hasil **Wiktionary + tagger offline** (unidic·jieba·pythainlp):
**1.208.636 rekaman** — ja/zh/th 100% · en 62% · sisanya 10–51%.

- Format: `pos-<lang>-N.jsonl` — satu baris per kata:
  `{"kata", "pos": [tag mentah], "golongan": [kata benda/kerja/sifat/dst], "sumber"}`
- Aturan: maks 49.999 baris/file, nomor lanjut.
- Dipakai `terjemahan.py` (seleksi sense ber-POS + buang partikel/klasifikasi).
- Sumber & lisensi: Wiktionary CC BY-SA 4.0 · Unidic BSD-2/CC BY-SA 3.0 ·
  jieba/PyThaiNLP Apache-2.0 — lihat `../sumber-tata-bahasa.md`.
