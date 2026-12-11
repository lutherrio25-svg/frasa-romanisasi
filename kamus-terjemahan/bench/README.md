# bench/ — kerja bench silang padanan (kamus-terjemahan)

Workspace `bench_kamus.py` per bahasa:

- `_bench_kata.txt` — sampel kata uji dari bank `01-kata` (urut `Frek`),
  **tanpa arti** — aman diberikan ke penulis referensi buta.
- `_bench_referensi.txt` — referensi BUTA (`kata = arti` per baris), ditulis
  penutur/manusia — **jangan dibaca mesin sebelum compare**.
- `_bench_hasil.json` — hasil uji per kata (ditulis `compare`).

Alur: `python kamus-terjemahan/bench_kamus.py extract --bahasa ms` →
isi referensi → `... compare --bahasa ms`.
