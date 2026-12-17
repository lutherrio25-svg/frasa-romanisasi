# mesin/ — berkas POS (format mesin)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| berkas POS mesin `pos-<lang>-N.jsonl` | 1.636.583 rekaman | format mesin · dikonsumsi `terjemahan.py` |

**Sumber / bukti:** Wiktionary · Unidic · jieba/PyThaiNLP — lihat `../sumber-tata-bahasa.md`

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

Golongan kata (POS) hasil **Wiktionary + tagger offline** (unidic·jieba·pythainlp):
**1.636.583 rekaman** — ja/zh/th 100% · en 62% · sisanya 10–51%.

- Format: `pos-<lang>-N.jsonl` — satu baris per kata:
  `{"kata", "pos": [tag mentah], "golongan": [kata benda/kerja/sifat/dst], "sumber"}`
- Aturan: maks 49.999 baris/file, nomor lanjut.
- Dipakai `terjemahan.py` (seleksi sense ber-POS + buang partikel/klasifikasi).
- Sumber & lisensi: Wiktionary CC BY-SA 4.0 · Unidic BSD-2/CC BY-SA 3.0 ·
  jieba/PyThaiNLP Apache-2.0 — lihat `../sumber-tata-bahasa.md`.


**Builder** — `laboratorium/bangun/bangun_turunan_01.py`
**Gerbang** — `python alat/uji_tahap3.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar berkas (sinkron disk 2026-12-17)

| Pola | Contoh | Ukuran total | Isi |
|---|---|---|---|
| `cakupan-pos-<bhs>.jsonl` | `cakupan-pos-burmese.jsonl` | 305,8 MB | cakupan POS per bahasa |
| `pos-<lang>-N.jsonl` | `pos-burmese-1.jsonl` | 174,5 MB | berkas POS mesin |
