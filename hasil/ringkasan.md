# Hasil Belajar Frasa — romanisasi lokal vs manusia

Status data: LENGKAP — semua fetch sukses (sumber: cache/ fetch Genius di `hasil/cache/`)

| Kode | Bahasa | Aksara | Lagu | Ref M/L | Recall (campur) | Recall MANUSIA | Precision | Status | Catatan pipeline |
|---|---|---|---|---|---|---|---|---|---|
| km | Khmer (Kamboja) | Khmer | 2 | 0/2 | 1.0 | - | 1.0 | ⚠ n=0, risiko overfit | aksara Khmer — BENCH MENUNGGU DATA: belum ada entri '(Romanized)' utk Khmer di Genius; backend = anyascii (ISC) |
| lo | Lao | Lao | 1 | 0/1 | 1.0 | - | 1.0 | ⚠ n=0, risiko overfit | aksara Lao — BENCH MENUNGGU DATA: belum ada entri '(Romanized)' utk Lao; backend: Lao->Thai + pythainlp RTGS |
| ms | Melayu (Malaysia/Brunei) | Latin (Melayu) | 6 | 0/6 | 1.0 | - | 1.0 | ⚠ n=0, risiko overfit | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through pipeline (anyascii) vs teks asli |
| tl | Filipino (Tagalog) | Latin (Tagalog) | 6 | 0/6 | 1.0 | - | 0.979 | ⚠ n=0, risiko overfit | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through pipeline (anyascii) vs teks asli |
| tet | Tetum (Timor-Leste) | Latin (Tetum) | 3 | 0/3 | 1.0 | - | 1.0 | ⚠ n=0, risiko overfit | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through pipeline (anyascii) vs teks asli |
| hi | Hindi (Devanagari) | Devanagari | 4 | 1/3 | 0.971 | 0.884 | 0.988 | ⚠ n=1, risiko overfit | TERPASANG: aksharamukha IAST + PASCA-PROSES gaya kasual lirik — menang besar 0.465 -> 0.884 |
| vi | Vietnam | Latin (Quốc ngữ, berdiakritik) | 3 | 0/3 | 0.964 | - | 0.964 | ⚠ n=0, risiko overfit | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| ko | Korea | Hangul | 6 | 6/0 | 0.944 | 0.944 | 0.893 | OK | TERPASANG: korean-romanizer (RR) — menang benchmark0.695 -> 0.730 |
| zh | Tionghoa (Mandarin) | Hanzi (Sederhana & Tradisional) | 5 | 1/4 | 0.926 | 0.628 | 0.901 | ⚠ n=1, risiko overfit | pipeline penuh (jieba+pypinyin:3 bentuk per run — per suku, per kata, bipartisi + apostrof) |
| ru | Rusia | Cyrillic | 3 | 2/1 | 0.901 | 0.851 | 0.727 | OK | TERPASANG: transliterate ISO9/GOST — menang benchmark0.764 -> 0.851 |
| ja | Jepang | Hiragana/Katakana/Kanji | 7 | 6/1 | 0.851 | 0.826 | 0.839 | OK | pipeline penuh (fugashi+POS+Hepburn) — patokan kualitas tertinggi |
| tr | Turki | Latin (berdiakritik: ş ğ ı ö ü ç) | 6 | 0/6 | 0.738 | - | 0.85 | ⚠ n=0, risiko overfit | alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik |
| my | Myanmar (Birma) | Myanmar | 6 | 2/4 | 0.72 | 0.161 | 0.714 | OK | aksara Myanmar — pasangan romanisasi manusia LANGKA (2 dari seed); backend: kamus tulis-sendiri (bukti menang bench) atau anyascii |
| th | Thailand | Thai | 7 | 7/0 | 0.551 | 0.551 | 0.559 | OK | TERPASANG: pythainlp RTGS PER KATA — menang besar0.119 -> 0.557 |
| ar | Arab | Abjad Arab | 8 | 6/2 | 0.456 | 0.275 | 0.46 | OK | TERPASANG: aksharamukha ISO233 — menang kecil0.275 -> 0.285 |

## Kata paling sering hilang (kandidat aturan berikutnya)

- **Jepang**: `kara`×8, `you`×7, `demo`×4, `da`×4, `futari`×4, `zenbu`×3, `let's`×3, `hey`×3
- **Tionghoa (Mandarin)**: `ooh`×2, `huh`×2, `chorus`×2, `verse`×1, `1`×1, `saina`×1, `hepan`×1, `zuo'an`×1
- **Korea**: `op`×24, `oh`×12, `ah`×10, `bap`×6, `yes`×4, `jang`×3, `an`×3, `dashi`×2
- **Rusia**: `pet`×5, `chorus`×2, `verse`×1, `laif`×1, `kaif`×1, `khochetsya`×1, `lish`×1, `povtoryat'`×1
- **Arab**: `el`×44, `ana`×21, `wel`×20, `la`×15, `badna`×14, `bab'a`×9, `al`×9, `malik`×9
- **Hindi (Devanagari)**: `t`×2, `chhakoriyan`×1, `siyahi`×1, `ri`×1, `ra`×1
- **Thailand**: `ter`×23, `plao`×20, `ko`×18, `bpai`×14, `laew`×11, `ngii`×11, `roo`×9, `choop`×9
- **Vietnam**: `i`×20, `ot`×10, `ieu`×7, `au`×7, `on`×6, `oi`×6, `ang`×6, `ung`×5
- **Turki**: `na`×12, `m`×10, `y`×8, `n`×7, `f`×6, `nd`×6, `kk`×6, `ran`×6
- **Myanmar (Birma)**: `thu`×9, `nya`×9, `daw`×7, `hma`×6, `daung`×6, `mazhi`×6, `koya`×6, `de`×5
