# Kamus statistik dari paralel Tatoeba — pilihan kata manusia

Ko-occurrence 36k pasangan paralel (ID uji DKECUALIKAN, anti bocor) ->
PMI -> pilihan kata Indonesia yang lazim dipakai manusia utk tiap kata sumber.

| Bahasa | pasangan | kata unik | pick cocok kunci | akurasi | kata uji |
|---|---|---|---|---|---|
| th | 56 | 16 | 5/8 | 0.625 | 275 |
| ja | 5649 | 1542 | 273/383 | 0.713 | 4768 |
| zh | 557 | 161 | 40/55 | 0.727 | 3414 |
| ko | 54 | 6 | 0/2 | 0.000 | 3266 |
| hi | 83 | 32 | 10/19 | 0.526 | 2635 |
| tr | 765 | 193 | 31/41 | 0.756 | 256 |
| vi | 25 | 14 | 5/12 | 0.417 | 1032 |
| tl | 185 | 55 | 21/26 | 0.808 | 374 |
| ms | 47 | 27 | 0/0 | - | 4184 |
| ru | 2131 | 562 | 80/116 | 0.690 | 1033 |
| fr | 3145 | 870 | 214/287 | 0.746 | 4922 |
| de | 1989 | 577 | 166/209 | 0.794 | 5915 |

> Ambang promosi bank: >80%. Di bawah itu = sinyal peringkat di _rank_kand
> (menggabung bigram LM + frekuensi + statistik paralel).