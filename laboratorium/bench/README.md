# bench/ — kerja bench silang padanan (laboratorium)

Workspace `bench_kamus.py` per bahasa:

- `_bench_kata.txt` — sampel kata uji dari bank `07-terverifikasi` (urut `Frek`),
  **tanpa arti** — aman diberikan ke penulis referensi buta.
- `_bench_referensi.txt` — referensi BUTA (`kata = arti` per baris), ditulis
  penutur/manusia — **jangan dibaca mesin sebelum compare**.
- `_bench_hasil.json` — hasil uji per kata (ditulis `compare`).

Alur: `python laboratorium/bench_kamus.py extract --bahasa ms` →
isi referensi → `... compare --bahasa ms`.
