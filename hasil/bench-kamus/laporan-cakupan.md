# Laporan cakupan bank 07-terverifikasi (lapisan 5)

Sampel: lirik Genius (cache bench) + kalimat 02-kalimat · dihitung 2026-12-17

| kode | token | unik | cakup | T1 | T2 | T3 | hilang unik |
|---|---|---|---|---|---|---|---|
| en | 2288 | 809 | 99.4% | 93.3% | 3.4% | 2.7% | 2 |
| id | 1481 | 451 | 100.0% | 95.5% | 2.4% | 2.1% | 0 |
| ja | 2380 | 720 | 74.7% | 49.3% | 2.4% | 23.0% | 28 |
| km | 1890 | 293 | 99.6% | 99.5% | 0.0% | 0.1% | 8 |
| ko | 1041 | 722 | 62.4% | 27.1% | 27.5% | 7.9% | 325 |
| lo | 248 | 107 | 70.2% | 69.0% | 0.0% | 1.2% | 21 |
| ms | 2069 | 873 | 100.0% | 95.0% | 3.3% | 1.6% | 1 |
| my | 4582 | 292 | 87.8% | 87.0% | 0.0% | 0.8% | 182 |
| ru | 1512 | 655 | 96.5% | 83.5% | 11.3% | 1.7% | 23 |
| tet | 212 | 70 | 96.2% | 83.0% | 0.0% | 13.2% | 3 |
| th | 2785 | 720 | 91.6% | 81.2% | 2.3% | 8.1% | 99 |
| tl | 1748 | 523 | 99.8% | 85.1% | 12.8% | 1.9% | 2 |
| vi | 1731 | 552 | 77.4% | 76.8% | 0.0% | 0.5% | 242 |
| zh | 2285 | 970 | 95.0% | 69.0% | 5.0% | 21.0% | 92 |

Kandidat perluasan per bahasa: `kamus/05/kandidat-perluasan.md` [file
gabungan; per bahasa, maks 50 = 1 batch kecil; aturan: tambah batch kecil
+ uji, jangan 500 sekaligus).
