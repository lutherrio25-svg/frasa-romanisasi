# 05 — PERLUASAN FREKUENSI

**Peran**: data pendukung & antrian kerja perluasan bank `../01-kata/`.

| Isi | Keterangan |
|---|---|
| `inventaris-<bahasa>.txt` (14) | **kata + Frek** untuk 14 bahasa (**2.150.554 baris**, disegar dari kaikki penuh 2026-12-13) — sumber tier T1/T2/T3, data Frek bank, & kamus segmentasi km/lo/my |
| `kandidat-perluasan.md` | antrian kandidat per bahasa [penilai + kurasi asisten] — menunggu validasi/konfirmasi sebelum naik ke bank |

**Alat**: `../../laboratorium/penilai_cakupan.py` — menghitung cakupan lirik
per bahasa dari inventaris + menulis ulang bagiannya di `kandidat-perluasan.md`;
laporan cakupan → `../../hasil/bench-kamus/laporan-cakupan.md`.

**Tier**: T1 Frek ≤ 10.000 (inti lirik) · T2 ≤ 100.000 · T3 sisanya.

**Aturan**: antrian = kerja kecil (maks 50/bahasa per batch + uji), jangan
dinaikkan massal; kenaikan bank hanya lewat ambang terukur / konfirmasi penutur.
