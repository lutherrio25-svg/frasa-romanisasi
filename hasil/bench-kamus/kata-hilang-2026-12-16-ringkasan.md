# Ringkasan Kata Hilang Sejati — 2026-12-16

- Sumber: `hasil/bench-kamus/uji-terjemahan.log` (TERJEMAH_ONLINE=0, 834 pasangan, target=id).
- Kelas `kosakata hilang` = 323 kalimat (aturan: p>=r, cek fr_first) — total token sumber diperiksa: 1840.
- Definisi KATA HILANG SEJATI: token sumber kosong di SEMUA tier berurut: bank 07 (`kamus/07-terverifikasi/<bahasa>-1.md`), frasa (`laboratorium/mesin/frasa-<kode>*.jsonl`, kata utuh + komponen frasa), ibm1/pilihan (`laboratorium/mesin/ibm1|pilihan-statistik-<kode>.jsonl`), kandidat (`kamus/03-arti-dan-bukti/mesin/padanan-kandidat-<bahasa>-*.jsonl`).
- Kolom `tier-terakhir-yang-punya-mirip` = tier terdalam yang punya entri mirip (berbagi awalan ≥2–3 karakter ATAU saling mengandung); `-` = tidak ada mirip di tier mana pun.
- Total kata unik hilang: **109**.

## Jumlah kata unik hilang per bahasa

| bahasa | unik hilang |
|---|---:|
| ko | 46 |
| zh | 31 |
| ja | 15 |
| ms | 8 |
| th | 6 |
| tl | 2 |
| ru | 1 |

## Top-30 kata hilang paling sering

| # | kata | bahasa | frek | tier-terakhir-yang-punya-mirip |
|---:|---|---|---:|---|
| 1 | dikatakannya | ms | 10 | kandidat |
| 2 | hincut | ms | 10 | kandidat |
| 3 | kepadanya | ms | 10 | kandidat |
| 4 | petah | ms | 10 | kandidat |
| 5 | terhincut | ms | 10 | kandidat |
| 6 | terjadi | ms | 10 | kandidat |
| 7 | 다 | ko | 7 | kandidat |
| 8 | る | ja | 3 | kandidat |
| 9 | 거예요 | ko | 3 | - |
| 10 | 상들의 | ko | 2 | - |
| 11 | 있으면 | ko | 2 | ibm1/pilihan |
| 12 | 타마젝 | ko | 2 | bank07 |
| 13 | 八个 | zh | 2 | ibm1/pilihan |
| 14 | 學 | zh | 2 | kandidat |
| 15 | 这本 | zh | 2 | - |
| 16 | lgbtq | ja | 1 | kandidat |
| 17 | むくみ | ja | 1 | kandidat |
| 18 | クー | ja | 1 | kandidat |
| 19 | ナルド | ja | 1 | kandidat |
| 20 | ラー | ja | 1 | kandidat |
| 21 | ロ | ja | 1 | kandidat |
| 22 | 会える | ja | 1 | ibm1/pilihan |
| 23 | 夢見 | ja | 1 | bank07 |
| 24 | 失くし | ja | 1 | kandidat |
| 25 | 室 | ja | 1 | kandidat |
| 26 | 寝よう | ja | 1 | ibm1/pilihan |
| 27 | 引きずっ | ja | 1 | kandidat |
| 28 | 振り回さ | ja | 1 | kandidat |
| 29 | 訳し | ja | 1 | kandidat |
| 30 | 가죽으로 | ko | 1 | kandidat |
