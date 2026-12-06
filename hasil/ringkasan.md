# Hasil Belajar Frasa — romanisasi lokal vs manusia

Waktu: 2026-12-06 18:19:05 · durasi 136.3 dtk

| Kode | Bahasa | Aksara | Lagu | Recall | Precision | Catatan pipeline |
|---|---|---|---|---|---|---|
| vi | Vietnam | Latin (Quốc ngữ, berdiakritik) | 5 | 0.954 | 0.954 | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| ru | Rusia | Cyrillic | 2 | 0.851 | 0.59 | TERPASANG: transliterate ISO9/GOST — menang benchmark0.764 -> 0.851 |
| ko | Korea | Hangul | 6 | 0.845 | 0.796 | TERPASANG: korean-romanizer (RR) — menang benchmark0.695 -> 0.730 |
| ja | Jepang | Hiragana/Katakana/Kanji | 6 | 0.825 | 0.811 | pipeline penuh (fugashi+POS+Hepburn) — patokan kualitas tertinggi |
| tr | Turki | Latin (berdiakritik: ş ğ ı ö ü ç) | 7 | 0.717 | 0.833 | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| th | Thailand | Thai | 7 | 0.551 | 0.559 | TERPASANG: pythainlp RTGS PER KATA — menang besar0.119 -> 0.557 |
| zh | Tionghoa (Mandarin) | Hanzi (Sederhana & Tradisional) | 1 | 0.479 | 0.714 | pipeline penuh (jieba+pypinyin per-kata + apostrof) |
| ar | Arab | Abjad Arab | 6 | 0.278 | 0.281 | TERPASANG: aksharamukha ISO233 — menang kecil0.275 -> 0.285 |
| hi | Hindi (Devanagari) | Devanagari | 2 | 0.266 | 0.332 | anyascii (IAST DITOLAK benchmark:0.266 -> 0.207 kalah) |

## Kata paling sering hilang (kandidat aturan berikutnya)

- **Jepang**: `kara`×8, `you`×7, `demo`×4, `da`×4, `futari`×4, `zenbu`×3, `let's`×3, `hey`×3
- **Tionghoa (Mandarin)**: `qin'ai`×4, `zui`×2, `ooh`×2, `xie`×2, `shui`×2, `huh`×2, `chorus`×2, `shang`×2
- **Korea**: `oh`×12, `ah`×10, `seutail`×9, `oppan`×7, `bap`×6, `nom`×6, `naneun`×5, `sanai`×5
- **Rusia**: `pet`×5, `chorus`×2, `verse`×1, `laif`×1, `kaif`×1, `khochetsya`×1, `lish`×1, `povtoryat'`×1
- **Arab**: `el`×44, `ana`×21, `wel`×20, `la`×15, `badna`×14, `bab'a`×9, `al`×9, `malik`×9
- **Hindi (Devanagari)**: `ishq`×27, `da`×8, `rang`×7, `chan`×6, `jatti`×5, `husan`×5, `that`×5, `thing`×5
- **Thailand**: `ter`×23, `plao`×20, `ko`×18, `bpai`×14, `laew`×11, `ngii`×11, `roo`×9, `choop`×9
- **Vietnam**: `i`×37, `au`×13, `ung`×11, `ot`×10, `e`×9, `ieu`×7, `u`×7, `ua`×7
- **Turki**: `na`×24, `y`×14, `f`×12, `nd`×12, `kk`×12, `ran`×12, `lan`×12, `c`×12
