# Audit kekurangan lapisan 01–06 (2026-12-14, angka = disk)

## Tabel celah per bahasa × lapisan

| bhs | 01 bank | 02 kalimat | 03 kandidat | 04 label | 04 pos | 05 inventaris |
|---|---|---|---|---|---|---|
| ru | 29.298 | 57 | 283.342 | 11.688 | 425.873 | 899.056 |
| id | 30.069 | 60 | 20.046 | 8.066 | 11.587 | 30.069 |
| ja | 23.496 | 59 | 281.500 | 16.588 | 248.111 | 338.251 |
| ko | 16.937 | 56 | 45.550 | 2.522 | 45.129 | 77.777 |
| vi | 13.623 | 64 | 35.151 | 6.275 | 32.802 | 56.067 |
| zh | 11.228 | 60 | 194.949 | 14.856 | 379.683 | 479.671 |
| ms | 7.817 | 64 | 217.035 | 8.741 | 43.174 | 59.360 |
| km | 1.056 | 56 | 6.523 | 722 | 8.727 | 10.247 |
| my | 1.033 | 44 | 5.720 | 581 | 7.728 | 8.822 |
| en | 882 | 64 | 14.207 | 92.603 | 295.967 | 302.759 |
| th | 804 | 60 | 98.223 | 1.170 | 105.351 | 106.738 |
| lo | 478 | 35 | 1.605 | 186 | 2.189 | 2.668 |
| tet | 272 | 34 | 477 | 64 | 209 | 312 |
| tl | 617 | 64 | 35.929 | 9.778 | 29.958 | 54.700 |

## Kekurangan terurut prioritas

1. **🔴 Romanisasi kosong 4.773 baris bank** [ms 4.184 · tl 374 · en 214 · ru 1]
   — DIPERBAIKI saat audit ini [Latin: kata itu sendiri · sisanya mesin].
2. **🔴 th: 98.223 kandidat vs 804 bank** — antrean promosi TERBESAR;
   gerbang >80% adalah jalurnya [perbarui_bank], bukan penambahan manual.
3. **🔴 tet & lo kritis di hampir semua lapisan**: bank 272/478 · pos 209/2.189
   · inventaris 312/2.668 · kalimat 34/35. Pertumbuhan sudah berjalan
   [kandidat tet 0→477 · bank 252→272 · korpus +6/179] tapi masih jauh.
   Sumber lanjutan: kaikki Tetum/Lao [sedang terunduh] · Swadesh sudah habis.
4. **🟡 02 kalimat tipis merata** (34–64/bahasa, total 777) — matriks
   8 pola × 14 bahasa belum penuh; sumber: pasangan korpus yang kini
   107.709 bisa dikonversi jadi contoh kalimat ber-ID [pola isi_02_korpus].
5. **🟡 label nama 12 bahasa non-Latin tipis** [tet 64 · lo 186 · km 722 · my 581 vs en 92.603]
   — guard nama lemah di bahasa berskala kecil; bangun_label_nama kini 14 bahasa,
   menunggu kaikki mendarat.
6. **🟡 verifikasi penutur 0 di 9 bahasa** [cuma ja 250 · th 300 · ms 100 ·
   tl 50 · vi 50 yang punya daftar] — sesuai aturan: jalur pertumbuhan yang
   tersisa = daftar verifikasi untuk penutur.
7. **🟢 06 kelancaran**: tidak ada celah struktural [target = id, model
   60k/162k/648k] — penambahan korpus id akan membesarkan LM.

## Aturan tetap
Ambang **>80%** untuk promosi bank TIDAK boleh dilanggar. Yang menunggu
verifikasi tetap di 03/mesin sebagai PERLU VERIFIKASI.
