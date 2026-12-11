# Bench Lapisan 03 — Arti & Bukti (akurasi kandidat + verifikasi angka)

Tanggal: 2026-12-11 · Sumber: `kamus/03-arti-dan-bukti/` (READ-ONLY, tidak diubah) ·
Data pembanding: `C:/tmp/kaikki/` · Skrip: `join_padanan2.py` (scratch) + `verif_angka_03.py` (scratch).

## 1. Pengukuran akurasi kandidat padanan (join_padanan2.py)

Metode: kata X → x2en [(en, sensi)] → padanan ID via hub2[en]['indonesian'] dengan
sejajaran SENSE (fallback semua sensi), dibanding kunci jawaban kolom **Arti** di 13 file 03.
Match = token kunci ∩ kandidat (maks 6 kandidat).

| Bahasa | Kandidat | Recall | % | Tunggal | % |
|---|---|---|---|---|---|
| malay | 11.892 | 282/393 | 71% | 129/178 | 72% |
| tagalog | 9.248 | 254/350 | 72% | 131/172 | 76% |
| vietnamese | 13.519 | 251/351 | 71% | 104/136 | 76% |
| thai | 10.544 | 123/200 | 61% | 64/96 | 67% |
| japanese | 23.239 | 163/193 | 84% | 66/78 | 85% |
| chinese | 4.350 | 43/48 | 89% | 27/30 | 90% |
| russian | 28.881 | 43/47 | 91% | 17/18 | 94% |
| korean | 17.105 | 146/170 | 85% | 63/72 | 88% |
| arabic | 20.352 | 105/133 | 78% | 52/71 | 73% |
| turkish | 16.423 | 135/166 | 81% | 48/62 | 77% |
| french | 23.084 | 180/194 | 92% | 66/72 | 92% |
| hindi | 14.032 | 163/199 | 81% | 66/83 | 80% |
| german | 31.473 | 152/160 | 95% | 51/54 | 94% |
| **TOTAL** | — | **2040/2604** | **78%** | **884/1122** | **79%** |

**Verdict vs pembanding: COCOK PERSIS** — recall 2040/2604 = 78% ✓ · kandidat tunggal 884/1122 = 79% ✓
(EN→ID: 19.309 kunci (en,sensi) · 15.750 en.)

## 2. Verifikasi angka klaim dokumen (hitungan programatik)

| Klaim | Hitungan aktual | Verdict |
|---|---|---|
| Swadesh 207 × 11 bahasa = 2.277 | 207 baris bernomor di tiap thai/japanese/chinese/english/russian/korean/arabic/turkish/french/hindi/german → 2.277 | ✅ COCOK |
| Kepala ms/tl/vi = 370/377/272 | section "Kepala kata": 370/377/272 (total 1.019) | ✅ COCOK |
| Frasa ms/tl/vi = 50/68/77 | section "Frasa umum": 50/68/77 (total 195) | ✅ COCOK |
| Serap tl = 11 | section "Kata serap Spanyol" tagalog: 11 | ✅ COCOK |
| english-uk = 20 | 20 baris bernomor | ✅ COCOK |
| **Total padanan sah 3.522** | 2.277 + 1.019 + 195 + 11 + 20 = **3.522** | ✅ COCOK |
| Rekaman mesin 800.816 | `mesin/*.jsonl` (23 file): 800.816 baris | ✅ COCOK |
| Maks 49.999 baris/file | maks aktual 49.999 (russian-3, russian-4) | ✅ COCOK |
| Pasangan kalimat ber-ID 411 (49 ind + 362 eng) | baris ber-ID aktual: **363** (49 ind ✓ + **314** eng) | ⚠️ SEBAGIAN |

### Rincian selisih Tatoeba (411 vs 363)
- Baris tabel ber-ID di `padanan-kalimat-tatoeba.md`: **363** (semua punya ID sumber + ID padanan,
  tanpa baris multi-ID) — per bahasa: thai 41, ja 16, zh 29, ko 33, ar 27, hi 48, tr 21, vi 50, tl 48, ms 50.
- Penanda jarak: 1 (ind) 8 · 2 (ind) 40 · 3 (ind) 1 → **ind 49 ✓** · 1 (eng) 180 · 2 (eng) 134 → **eng 314**.
- Angka 362 eng **cocok dengan jumlah kolom "punya padanan ENG" tabel Rekap di file itu sendiri**
  (41+15+29+33+27+48+21+50+48+50 = 362), dan 411 = 49 + 362 jumlah kolom rekap.
  Kolom rekap menghitung **ketersediaan** pasangan per kalimat (IND diprioritaskan di baris),
  sehingga kalimat yang punya pasangan IND + ENG dihitung dua kali — diduga 48 kalimat
  (49 + 362 − 363 = 48), tapi jumlah itu TIDAK bisa direkonstruksi dari isi baris tabel
  (baris hanya menampilkan satu pasangan per kalimat).
- Kesimpulan: klaim **49 ind COCOK**; klaim **362 eng / 411 total TIDAK COCOK** terhadap
  hitungan baris ber-ID aktual (314 eng / 363 total) — 411 adalah jumlah kolom rekap
  (pasangan tersedia), bukan jumlah baris/kalimat berpasangan.

## 3. Rekap metrik
- Recall kandidat: 2040/2604 = 78% (cocok dengan pembanding)
- Akurasi kandidat tunggal: 884/1122 = 79% (cocok dengan pembanding)
- Padanan sah: 3.522 (cocok)
- Rekaman mesin: 800.816 baris / 23 file, maks 49.999 (cocok)
- Pasangan Tatoeba ber-ID: 363 baris (49 ind + 314 eng) vs klaim 411 (49 ind + 362 eng) — 1 dari 10 klaim tidak cocok penuh

Catatan: tidak ada file kamus yang diubah; semua keluaran hanya di `hasil/bench-kamus/`
(+ skrip verifikasi di folder scratch Hermes). Tidak ada commit, song-id/songid-mobile tidak disentuh.
