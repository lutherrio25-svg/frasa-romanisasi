# Hasil Belajar Frasa — romanisasi lokal vs manusia

Waktu: 2026-12-08 19:31:56 · durasi 154.9 dtk

| Kode | Bahasa | Aksara | Lagu | Ref M/L | Recall (campur) | Recall MANUSIA | Precision | Catatan pipeline |
|---|---|---|---|---|---|---|---|---|
| vi | Vietnam | Latin (Quốc ngữ, berdiakritik) | 4 | 0/4 | 0.949 | - | 0.949 | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| ru | Rusia | Cyrillic | 5 | 2/3 | 0.94 | 0.851 | 0.836 | TERPASANG: transliterate ISO9/GOST — menang benchmark0.764 -> 0.851 |
| zh | Tionghoa (Mandarin) | Hanzi (Sederhana & Tradisional) | 7 | 1/6 | 0.926 | 0.479 | 0.959 | pipeline penuh (jieba+pypinyin per-kata + apostrof) |
| ko | Korea | Hangul | 7 | 6/1 | 0.865 | 0.842 | 0.825 | TERPASANG: korean-romanizer (RR) — menang benchmark0.695 -> 0.730 |
| ja | Jepang | Hiragana/Katakana/Kanji | 7 | 6/1 | 0.851 | 0.826 | 0.839 | pipeline penuh (fugashi+POS+Hepburn) — patokan kualitas tertinggi |
| tr | Turki | Latin (berdiakritik: ş ğ ı ö ü ç) | 7 | 0/7 | 0.717 | - | 0.833 | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| hi | Hindi (Devanagari) | Devanagari | 5 | 2/3 | 0.706 | 0.266 | 0.733 | anyascii (IAST DITOLAK benchmark:0.266 -> 0.207 kalah) |
| th | Thailand | Thai | 7 | 7/0 | 0.551 | 0.551 | 0.559 | TERPASANG: pythainlp RTGS PER KATA — menang besar0.119 -> 0.557 |
| ar | Arab | Abjad Arab | 7 | 6/1 | 0.378 | 0.275 | 0.383 | TERPASANG: aksharamukha ISO233 — menang kecil0.275 -> 0.285 |

## Kata paling sering hilang (kandidat aturan berikutnya)

- **Jepang**: `kara`×8, `you`×7, `demo`×4, `da`×4, `futari`×4, `zenbu`×3, `let's`×3, `hey`×3
- **Tionghoa (Mandarin)**: `qin'ai`×4, `zui`×2, `ooh`×2, `xie`×2, `shui`×2, `huh`×2, `chorus`×2, `shang`×2
- **Korea**: `oh`×12, `ah`×10, `seutail`×9, `oppan`×7, `bap`×6, `nom`×6, `naneun`×5, `sanai`×5
- **Rusia**: `pet`×5, `chorus`×2, `verse`×1, `laif`×1, `kaif`×1, `khochetsya`×1, `lish`×1, `povtoryat'`×1
- **Arab**: `el`×44, `ana`×21, `wel`×20, `la`×15, `badna`×14, `bab'a`×9, `al`×9, `malik`×9
- **Hindi (Devanagari)**: `ishq`×27, `da`×8, `rang`×7, `chan`×6, `jatti`×5, `husan`×5, `that`×5, `thing`×5
- **Thailand**: `ter`×23, `plao`×20, `ko`×18, `bpai`×14, `laew`×11, `ngii`×11, `roo`×9, `choop`×9
- **Vietnam**: `i`×25, `au`×16, `ot`×11, `ung`×10, `ieu`×8, `am`×6, `on`×5, `en`×5
- **Turki**: `na`×24, `y`×14, `f`×12, `nd`×12, `kk`×12, `ran`×12, `lan`×12, `c`×12
