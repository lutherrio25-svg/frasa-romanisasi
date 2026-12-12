# 05 — Perluasan Frekuensi

**Peran**: antrian kerja & data pendukung perluasan bank `../01-kata/`.

| Isi | Keterangan |
|---|---|
| `inventaris-<bahasa>.txt` (14) | **kata + Frek** utk 14 bahasa — sumber tier T1/T2/T3 & data Frek bank |
| `kandidat-perluasan.md` | antrian kandidat per bahasa [sumber: penilai + kurasi asisten] — menunggu validasi/konfirmasi sebelum naik ke bank |

**Alat**: `../../laboratorium/penilai_cakupan.py` [pabrik] — menghitung cakupan
lirik per bahasa dari inventaris + menulis ulang bagiannya di
`kandidat-perluasan.md`; laporan cakupan -> `../../hasil/bench-kamus/laporan-cakupan.md`.

Tier: **T1** Frek ≤ 10.000 [inti lirik] · T2 ≤ 100.000 · T3 sisanya.
