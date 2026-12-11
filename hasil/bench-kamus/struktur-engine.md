# Bench Struktur Kamus (00–02) + Uji Fungsional Mesin Romanisasi 15 Bahasa

**Tanggal**: 2026-12-11 · **Proyek**: `frasa` · **Auditur**: subagent bench (skrip independen di
`%LOCALAPPDATA%/hermes/profiles/joko/cache/scratch/` — `audit_kamus.py`, `uji_romanisasi.py`,
`verifikasi_klaim.py`, `cakupan_final.py`) · **Keluaran hanya** di `hasil/bench-kamus/` ·
file kamus TIDAK disentuh (READ-ONLY) · TIDAK ada commit.

---

## 1. Audit struktur (`audit_kamus.py`)

| Pemeriksaan | Hasil | Status |
|---|---|---|
| Inventaris | 349 entri: 00-karakter 6 · 01-kata 184 · 02-kalimat 19 · 03-arti-dan-bukti 19 · 04-tata-bahasa 33 · 05-perluasan-frekuensi 18 | ✅ |
| Batas 49.999 baris/file | **TIDAK ADA pelanggaran** (ketat 100%) | ✅ |
| Kesinambungan nomor bank 01-kata | **15 bahasa, sambung 1..N tanpa putus** | ✅ |
| Kredensial (wajib nol) | **NOL** | ✅ |
| Jejak basi `bank-kata` | 26 kemunculan — semuanya catatan riwayat disengaja ("DIBUANG operator 2026-12-10 — jangan dipulihkan"), bukan file hidup | ✅ (informatif) |

Rentang nomor bank per bahasa (1..N ✓ semua):
arabic 1..583.573 (30 file) · chinese 1..213.210 (11) · english 1..301.917 (16) ·
french 1..301.183 (16) · german 1..622.039 (32) · hindi 1..23.856 (2) · indonesian 1..30.053 (2) ·
japanese 1..160.898 (9) · korean 1..26.968 (2) · malay 1..27.824 (2) · russian 1..665.719 (34) ·
tagalog 1..29.615 (2) · thai 1..26.592 (2) · turkish 1..62.447 (4) · vietnamese 1..9.987 (1) = **165 file bank**.

## 2. Verifikasi klaim angka (skrip independen, parse penuh 3 juta baris)

| Klaim (HANDOFF/MAPPING) | Terukur | Status |
|---|---|---|
| 165 file bank | 165 | ✅ |
| **3.085.881 baris bank** | **3.085.881** | ✅ persis |
| **Romanisasi terisi 1.773.214** | **1.773.213** | ⚠️ selisih **1** (lihat §5.1) |
| **Arti terisi 3.532** | **3.532** | ✅ persis |
| **893 kalimat** (743 Tatoeba + 150 disusun) | **893** (743 + 150) | ✅ persis |
| "kolom Romanisasi (mesin) di seluruh 893 baris" | kolom ADA di 893/893 baris; nilai non-`—` **443** baris | ⚠️ lihat §5.2 |

Detail 443 baris terisi = 344 non-Latin (ar 50 · zh 50 · hi 49 · ja 49 · ko 46 · ru 50 · th 50) +
99 vi/tr (vi 50 · tr 49 — versi Latin tanpa diakritik). 450 baris sisanya (id·ms·tl·en·fr·de) memakai
`—` = romanisasi identik dengan teks asli (sesuai desain mesin: Latin tidak disentuh).

## 3. Uji fungsional mesin `romanisasi._romanize_local` (15 bahasa + diakritik)

| # | Bahasa | Sampel | Output | Status |
|---|---|---|---|---|
| 1 | id | `saya mencintaimu` | `saya mencintaimu` | Latin utuh ✅ |
| 2 | ms | `saya sayang kamu` | `saya sayang kamu` | Latin utuh ✅ |
| 3 | tl | `mahal kita` | `mahal kita` | Latin utuh ✅ |
| 4 | vi | `anh yêu em` | `anh yêu em` | Latin utuh (diakritik utuh) ✅ |
| 5 | th | `ฉันรักเธอ` | `chan rak thoe` | terromanisasi (RTGS) ✅ |
| 6 | ja | `愛してる` | `aishiteru` | terromanisasi (Hepburn) ✅ |
| 7 | zh | `我爱你` | `wo ai ni wo'aini wo aini wo'ai ni` | terromanisasi (pinyin; pancaran varian by-design) ✅ |
| 8 | en | `I love you` | `I love you` | Latin utuh ✅ |
| 9 | ru | `я тебя люблю` | `ja tebja ljublju` | terromanisasi (ISO9) ✅ |
| 10 | ko | `사랑해` | `saranghae` | terromanisasi (RR) ✅ |
| 11 | ar | `أحبك` | `ˈʾḥbk` | terromanisasi (ISO233) ✅ (lihat §5.3) |
| 12 | tr | `seni seviyorum` | `seni seviyorum` | Latin utuh ✅ |
| 13 | fr | `je t'aime` | `je t'aime` | Latin utuh ✅ |
| 14 | hi | `मैं तुमसे प्यार करता हूँ` | `main tumse pyar karta hun` | terromanisasi (gaya Hinglish) ✅ |
| 15 | de | `ich liebe dich` | `ich liebe dich` | Latin utuh ✅ |

**Sampel diakritik (wajib utuh identik)** — 3/3 ✅:
`cà phê sữa đá` → identik · `über schön` → identik · `Işık güzel` → identik.

Kesimpulan: **8/8 bahasa Latin utuh identik, 7/7 non-Latin terromanisasi tanpa sisa aksara asli,
3/3 diakritik utuh** — mesin 15 bahasa berfungsi sesuai klaim desain.
Catatan zh: output `我爱你` memancarkan 4 varian ("wo ai ni" / "wo'aini" / "woaini" / "wo'ai ni") —
ini **by-design** (`_gaya_pinyin_run`: "ketiganya DIPANCARKAN … recall diukur per kata"), bukan bug.

## 4. Audit silang 02-kalimat vs bank 01-kata

**Metode** (skrip independen, adaptasi `05-perluasan-frekuensi/penilai_cakupan.py`):
tokenisasi pythainlp (th) / fugashi (ja) / jieba (zh) / regex Unicode (lainnya) · kata dinormalkan
(NFC + lowercase; harakat Arab disamakan) · kosa kata = seluruh `01-kata` (165 file bank + 16
fondasi, sel dipotong koma) · sampel = seluruh kalimat `02-kalimat` (743 Tatoeba + 150 disusun) ·
token non-huruf (angka/tanda baca) dikeluarkan dari penyebut.

| kode | token | cakup | unik | cakup unik | hilang unik (contoh) |
|---|---|---|---|---|---|
| ar | 265 | 99,6% | 200 | 199 | منازلم |
| de | 491 | 100,0% | 265 | 265 | — |
| en | 579 | 97,4% | 305 | 300 | dictionnary, ll, m, s, t |
| fr | 511 | 95,7% | 276 | 267 | bâilles, c, d, j, l, m, n, s, t |
| hi | 273 | 99,3% | 166 | 165 | हूँ। (tanda baca menempel) |
| id | 286 | 100,0% | 180 | 180 | — |
| ja | 554 | 100,0% | 252 | 252 | — |
| ko | 262 | 95,4% | 240 | 229 | 먹는다, 물을, 어머니가, … (partikel menempel) |
| ms | 367 | 99,5% | 237 | 235 | hayang, terhoyong |
| ru | 369 | 100,0% | 151 | 151 | — |
| th | 295 | 99,7% | 166 | 165 | ให้น้ำ |
| tl | 294 | 100,0% | 145 | 145 | — |
| tr | 487 | 99,6% | 387 | 385 | nar, nın |
| vi | 430 | 100,0% | 237 | 237 | — |
| zh | 358 | 100,0% | 237 | 237 | — |
| **TOTAL** | **5.821** | **99,02%** | **3.444** | **99,07%** | 32 unik hilang |

**Perbandingan klaim**: dokumen mengklaim **99,94% (3.202/3.204)**. Angka itu **tidak dapat
direproduksi persis** dengan skrip independen mana pun dari 16 varian metode yang diuji
(bank saja vs bank+fondasi × ±file disusun × ±filter non-huruf × exact vs fold diakritik:
rentang 97,47%–99,43%, penyebut 3.176–3.479 unik). Hasil terdekat di bawah definisi paling
wajar ("kata" = token berhuruf, bank = seluruh `01-kata`) = **99,07% unik / 99,02% token**.
Dari 32 unik hilang: ~13 = elisi fr/en (l/d/j/s/t/c/m/n/ll) + partikel ko menempel (11) + tanda
baca menempel (hi) — artefak tokenisasi, bukan kosakata hilang; sisanya benar-benar tidak ada
di bank: **`dictionnary` (en — typo sumber), `terhoyong`/`hayang` (ms), `bâilles` (fr), `nar`/`nın` (tr),
`ให้น้ำ` (th), `منازلم` (ar)**. Pernyataan klaim "2 sisanya typo sumber" tidak berlaku di bawah
metode ini (typo asli hanya `dictionnary`; 6 lainnya bentuk nyata yang absen dari bank).

## 5. Temuan / masalah

1. **Romanisasi bank 1.773.213 vs klaim 1.773.214 (selisih 1)** — akar pasti: `01-kata/thai-2.md:6604`
   (`| 26592 | ๆ | - | — | 16 |`) memakai `-` (hphen) di kolom Romanisasi, bukan `—`. Penghitung
   klaim tampaknya hanya menganggap `—` sebagai kosong sehingga baris ini terhitung "terisi".
   Tidak ada baris lain dengan `-`/kosong (1.312.667 `—` + 1 `-`). **Perbaikan data opsional**:
   samakan ke `—`, atau amandemen klaim jadi 1.773.213 (file kamus READ-ONLY — tidak diubah di sini).
2. **Klaim "kolom Romanisasi di seluruh 893 baris" ambigu** — kolomnya memang ada di 893/893 baris,
   tetapi 450 baris (id/ms/tl/en/fr/de) berisi `—`. Bila "terisi" berarti non-`—`, angkanya 443.
3. **Klaim cakupan 99,94% (3.202/3.204) tak tereproduksi** — terukur 99,07% unik (3.412/3.444)
   dengan metode terdokumentasi di §4; selisih wajar akibat tokenisasi historis yang tidak
   tercatat. Disarankan klaim dirinci metodenya di `MAPPING.md`/`HANDOFF.md`.
4. **Output ISO233 Arab memakai huruf modifier** (`ˈ`, `ʾ` — Spacing Modifier Letters, standar
   ISO233) dan memangkas vokal pendek (`أحبك`→`ˈʾḥbk`). Bukan ASCII murni, tapi sah sebagai
   romanisasi baku; tidak ada sisa aksara Arab. Bila downstream butuh ASCII murni, perlu lapisan
   pemetaan modifier.
5. **Romanisasi tersimpan vi/tr di 02-kalimat melipat diakritik** (`Ông`→`Ong`, `yanardönerdi`→
   `yanardonerdi`) sementara mesin kini mempertahankan Latin+diakritik utuh — konsistensi catatan
   lama vs perilaku mesin sekarang layak diselaraskan (bukan kesalahan fungsional mesin).
6. **Tabel `02-kalimat/README.md` basi untuk zh**: tertulis "38 kalimat" sedangkan isi aktual
   **50** (total 743 Tatoeba tetap cocok dengan klaim). Koreksi tabel README disarankan.

## 6. Status akhir

- ✅ Batas 49.999 baris/file: bersih · ✅ Nomor bank 15 bahasa 1..N sambung · ✅ Kredensial NOL
- ✅ Klaim 3.085.881 baris bank · ✅ Arti 3.532 · ✅ 893 kalimat (743+150)
- ⚠️ Romanisasi terisi 1.773.213 (klaim 1.773.214, selisih 1 baris placeholder `-`)
- ✅ Mesin romanisasi 15 bahasa: 8 Latin utuh · 7 non-Latin terromanisasi · 3/3 diakritik utuh
- ⚠️ Audit silang: 99,02% token / 99,07% unik (klaim 99,94% tak tereproduksi persis)
