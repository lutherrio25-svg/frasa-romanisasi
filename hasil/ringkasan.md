# Hasil Belajar Frasa — romanisasi lokal vs manusia

Waktu: 2026-12-06 17:10:17 · durasi 123.0 dtk

| Kode | Bahasa | Aksara | Lagu | Recall | Precision | Catatan pipeline |
|---|---|---|---|---|---|---|
| vi | Vietnam | Latin (Quốc ngữ, berdiakritik) | 5 | 0.954 | 0.954 | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| ja | Jepang | Hiragana/Katakana/Kanji | 6 | 0.825 | 0.811 | pipeline penuh (fugashi+POS+Hepburn) — patokan kualitas tertinggi |
| ru | Rusia | Cyrillic | 2 | 0.764 | 0.587 | pipeline: anyascii (bukan GOST/ISO9 fonetik baku) |
| tr | Turki | Latin (berdiakritik: ş ğ ı ö ü ç) | 7 | 0.717 | 0.833 | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| ko | Korea | Hangul | 7 | 0.695 | 0.648 | pipeline: anyascii saja (belum ada aturan Romanisasi Korea) |
| zh | Tionghoa (Mandarin) | Hanzi (Sederhana & Tradisional) | 1 | 0.479 | 0.714 | pipeline penuh (jieba+pypinyin per-kata + apostrof) |
| hi | Hindi (Devanagari) | Devanagari | 2 | 0.266 | 0.332 | pipeline: anyascii (bukan IAST baku) |
| ar | Arab | Abjad Arab | 0 | - | - | pipeline: anyascii (bukan ALA-LC/ISO fonetik baku) |
| th | Thailand | Thai | 0 | - | - | pipeline: anyascii (bukan RTGS baku) |

## Kata paling sering hilang (kandidat aturan berikutnya)

- **Jepang**: `kara`×8, `you`×7, `demo`×4, `da`×4, `futari`×4, `zenbu`×3, `let's`×3, `hey`×3
- **Tionghoa (Mandarin)**: `qin'ai`×4, `zui`×2, `ooh`×2, `xie`×2, `shui`×2, `huh`×2, `chorus`×2, `shang`×2
- **Korea**: `the`×15, `oh`×12, `on`×10, `ah`×10, `seutail`×9, `nae`×8, `oppan`×7, `you`×6
- **Rusia**: `detej`×10, `menja`×5, `ja`×5, `pet`×5, `moih`×5, `ih`×5, `menjajut`×5, `ljudej`×5
- **Hindi (Devanagari)**: `ishq`×27, `da`×8, `rang`×7, `chan`×6, `jatti`×5, `husan`×5, `that`×5, `thing`×5
- **Vietnam**: `i`×37, `au`×13, `ung`×11, `ot`×10, `e`×9, `ieu`×7, `u`×7, `ua`×7
- **Turki**: `na`×24, `y`×14, `f`×12, `nd`×12, `kk`×12, `ran`×12, `lan`×12, `c`×12
