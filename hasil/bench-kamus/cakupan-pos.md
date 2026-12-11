# Bench lapisan 04 (tata bahasa) + 05 (perluasan frekuensi) — cakupan, POS, label

Dihitung ulang dari file, 2026-12-11. Sumber: `kamus/04-tata-bahasa/mesin/*.jsonl`,
`kamus/04-tata-bahasa/label-<lang>.json`, `kamus/05-perluasan-frekuensi/penilai_cakupan.py`
(dijalankan penuh dari direktori `frasa`).

## 1. Cakupan bank kata (lapisan 05) — hasil penilai_cakupan.py

Hasil konsisten **identik** dengan `laporan-cakupan.md` lama (idempoten):

| kode | token | unik | cakup | T1 | T2 | T3 | hilang unik |
|---|---|---|---|---|---|---|---|
| ar | 1019 | 395 | 95.5% | 59.2% | 18.1% | 18.3% | 25 |
| de | 456 | 251 | 100.0% | 88.8% | 9.4% | 1.8% | 0 |
| en | 542 | 293 | 97.2% | 90.2% | 5.4% | 1.7% | 5 |
| fr | 471 | 260 | 96.2% | 85.4% | 8.9% | 1.9% | 9 |
| hi | 780 | 271 | 88.1% | 79.4% | 8.7% | 0.0% | 22 |
| id | 261 | 168 | 100.0% | 96.2% | 3.8% | 0.0% | 0 |
| ja | 2379 | 806 | 88.9% | 46.9% | 6.0% | 36.0% | 133 |
| ko | 731 | 475 | 77.0% | 49.0% | 28.0% | 0.0% | 142 |
| ms | 777 | 392 | 95.9% | 86.1% | 9.8% | 0.0% | 21 |
| ru | 778 | 292 | 97.2% | 80.7% | 12.9% | 3.6% | 6 |
| th | 1683 | 412 | 91.8% | 88.1% | 3.7% | 0.0% | 63 |
| tl | 1360 | 454 | 90.5% | 81.2% | 9.3% | 0.0% | 42 |
| tr | 984 | 535 | 89.2% | 62.4% | 26.8% | 0.0% | 36 |
| vi | 3220 | 926 | 92.5% | 92.5% | 0.0% | 0.0% | 96 |
| zh | 1113 | 486 | 79.2% | 68.3% | 7.3% | 3.6% | 124 |

**Verifikasi klaim lama:** ✅ semua cocok.
- T1 menutup 46,9% (ja) – 96,2% (id) → klaim "47–96%" valid.
- Total cakupan: de/id 100% ✓ · en 97,2% ✓ · ru 97,2% ✓ · fr 96,2% ✓ · ms 95,9% ✓ ·
  ar 95,5% ✓ · vi 92,5% ✓ · th 91,8% ✓ · tl 90,5% ✓ · tr 89,2% ✓ · ja 88,9% ✓ ·
  hi 88,1% ✓ · zh 79,2% ✓ · ko 77,0% ✓.

## 2. Rekaman POS di `04-tata-bahasa/mesin/`

**Total: 1.021.339 rekaman** — ✅ cocok persis dengan klaim (dan dengan README lapisan 4).
30 file `pos-<lang>-N.jsonl`, format `{kata, pos[], golongan[], sumber}`.
Jumlah per bahasa + cakupan terhadap `jumlah_token_bank` di `label-<lang>.json`:

| bahasa | rekaman POS | bank | cakupan POS | sumber utama |
|---|---|---|---|---|
| ja | 160.898 | 160.898 | **100,0%** ✅ | wiktionary + unidic |
| zh | 213.210 | 213.210 | **100,0%** ✅ | wiktionary + jieba |
| th | 26.592 | 26.592 | **100,0%** ✅ | wiktionary + pythainlp |
| hi | 12.249 | 23.856 | 51,3% | wiktionary |
| ko | 12.295 | 26.968 | 45,6% | wiktionary |
| vi | 4.292 | 9.987 | 43,0% | wiktionary |
| fr | 120.723 | 301.183 | 40,1% | wiktionary |
| id | 11.587 | 30.053 | 38,6% | wiktionary |
| ru | 219.909 | 665.719 | 33,0% | wiktionary |
| tl | 8.605 | 29.615 | 29,1% | wiktionary |
| de | 149.536 | 622.039 | 24,0% | wiktionary |
| tr | 15.251 | 62.447 | 24,4% | wiktionary |
| ms | 5.428 | 27.824 | 19,5% | wiktionary |
| ar | 60.764 | 583.573 | 10,4% | wiktionary |
| **en** | **0** | 301.917 | **0%** ⚠️ | — (tidak ada file `pos-english-*`) |

**Verifikasi klaim:** ✅ ja/zh/th 100% persis (rekaman = jumlah_token_bank); angka
coverage README lain (hi 51 · ko 46 · vi 43 · fr 40 · id 39 · ru 33 · tl 29 · de/tr 24 ·
ms 20 · ar 10) semua valid (pembulatan).

Sumber label: wiktionary 768.108 · jieba 126.814 · unidic 110.256 · pythainlp 16.161.

## 3. Label jenis di `label-<lang>.json`

**Total: 283.636 token terlabel** — ✅ cocok persis dengan klaim.
Jenis: `nama` 222.237 · `toponim` 53.981 · `kata+nama` 6.330 (homograf dilindungi) ·
`kata+toponim` 1.003 · `merek` 85. Aturan: nama/toponim/merek = jangan diterjemahkan
(cukup romanisasi); `kata+<jenis>` = homograf → terjemahkan sbg kata umum.

Terbesar per bahasa: en 92.603 · de 68.839 · fr 58.213 · ru 8.691 · id 8.066 ·
ms 8.410 · tl 7.133 · tr 7.451 · ja 8.277 · zh 4.284 · ar 5.094 · vi 4.467 ·
th 254 · hi 1.178 · ko 676.

Total bank `01-kata` yang dicakup label: Σ `jumlah_token_bank` = **3.085.881** — ✅ cocok
dengan klaim README.

## 4. Distribusi golongan POS (1.101.542 tag pada 1.021.339 rekaman)

| golongan | jumlah | % dari rekaman |
|---|---|---|
| kata benda | 531.177 | 52,0% |
| kata kerja | 269.624 | 26,4% |
| lainnya | 129.849 | 12,7% |
| kata sifat | 107.452 | 10,5% |
| frasa | 14.872 | 1,5% |
| kata keterangan | 13.866 | 1,4% |
| kata bilangan | 8.117 | 0,8% |
| imbuhan | 6.270 | 0,6% |
| simbol | 5.490 | 0,5% |
| partikel | 3.598 | 0,4% |
| kata seru | 3.484 | 0,3% |
| kata ganti | 2.603 | 0,3% |
| kata bantu | 1.618 | 0,2% |
| kata sambung | 1.052 | 0,1% |
| kata depan | 903 | 0,1% |
| bentuk singkat | 813 | 0,1% |
| kata bantu hitung | 419 | <0,1% |
| kata dasar | 160 | <0,1% |
| kata penunjuk | 81 | <0,1% |
| onomatope | 59 | <0,1% |
| peribahasa | 33 | <0,1% |
| huruf | 2 | <0,1% |

Catatan: sebagian rekaman punya >1 golongan (multi-POS), jadi Σ tag 1.101.542 >
1.021.339 rekaman. Empat besar (benda/kerja/sifat/lainnya) = 94,2% tag.

## 5. Ringkasan validasi klaim

| klaim | nilai hitung ulang | status |
|---|---|---|
| Total rekaman POS = 1.021.339 | 1.021.339 | ✅ |
| ja/zh/th POS 100% | 100,0% ketiganya | ✅ |
| Total label jenis = 283.636 | 283.636 | ✅ |
| Bank label = 3.085.881 token | 3.085.881 | ✅ |
| T1 cakupan 47–96% | 46,9–96,2% | ✅ |
| Total cakupan per bahasa (15 nilai) | semua identik | ✅ |
| `laporan-cakupan.md` regenerasi identik | ya (idempoten) | ✅ |

## 6. Masalah / catatan

1. **en tidak punya file POS** — `mesin/pos-english-*` tidak ada (0 rekaman vs bank
   301.917); README lapisan 4 juga tidak mencantumkan en di daftar coverage. Klaim
   "32 file" di README salah hitung: aktual **30 file**.
2. README lapisan 4 merinci "POS untuk 1.021.339 token bank" — 1.021.339 adalah jumlah
   *rekaman POS* (token tercakup), bukan ukuran bank (3.085.881); formulasi membingungkan.
3. cakupan ko (77,0%) dan zh (79,2%) adalah terendah; kandidat perluasan tersedia di
   `kamus/05-perluasan-frekuensi/kandidat-ko.txt` / `kandidat-zh.txt`.
