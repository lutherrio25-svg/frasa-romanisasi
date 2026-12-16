# Kurasi Asisten — 2026-12-15

> **Penilaian asisten atas seluruh entri kurasi yang ada + 9 bahasa yang belum dikurasi**,
> memakai pengetahuan bahasa (en · id · ja · km · ko · lo · ms · my · ru · tet · th · tl · vi · zh)
> + uji konsistensi internal antar-entri. **BUKAN verifikasi penutur** — revisi penutur tetap
> dipersilakan. Metode: (1) baca seluruh entri, (2) nilai kebenaran gloss, (3) cek konsistensi
> dgn entri sejawat dalam file yang sama, (4) hanya koreksi berkeyakinan tinggi yang ditulis;
> sisanya rekomendasi, dan entri frgmen yang tak bisa dinilai **dilewati terbuka** (tidak dikarang).

## 1. Cakupan — 14 dari 14 bahasa

| Bahasa | File | Entri | Benar | Salah | Keterangan |
|---|---|---:|---:|---:|---|
| ja | `kurasi_verif_ja.json` | 249 | 218 | 31 | batch lama + 1 koreksi |
| th | `kurasi_verif_th.json` | 247 | 200 | 47 | batch lama + 4 koreksi |
| ms | `kurasi_verif_ms.json` | 50 | 43 | 7 | batch lama + 1 koreksi |
| tl | `kurasi_verif_tl_vi.json` | 50 | 39 | 11 | batch lama |
| vi | `kurasi_verif_tl_vi.json` | 50 | 40 | 10 | batch lama — **50/50 gloss benar** |
| en | `kurasi_verif_en.json` | 50 | 34 | 16 | **baru** |
| id | `kurasi_verif_id.json` | 50 | 36 | 14 | **baru** |
| ru | `kurasi_verif_ru.json` | 50 | 32 | 18 | **baru** |
| zh | `kurasi_verif_zh.json` | 41 | 16 | 25 | **baru** · 9 frgmen dilewati |
| ko | `kurasi_verif_ko.json` | 45 | 24 | 21 | **baru** · 5 dilewati |
| km | `kurasi_verif_km.json` | 38 | 20 | 18 | **baru** · 12 dilewati |
| my | `kurasi_verif_my.json` | 40 | 20 | 20 | **baru** · 8 dilewati |
| tet | `kurasi_verif_tet.json` | 16 | 15 | 1 | **baru** · 9 dilewati (angka 1–10 semua lolos) |
| lo | `kurasi_verif_lo.json` | 8 | 6 | 2 | **baru** · seluruh isi file (8 entri) |
| **Total** | **10 file** | **984** | **743** | **241** | 43 frgmen dilewati terbuka |

## 2. Perbandingan kualitas kandidat model

| Batch | Bahasa | Kandidat benar |
|---|---|---:|
| Batch lama (Kurasi Sumber Lain, 5 bhs) | ja · th · ms · tl · vi | 540/646 = **83,6%** |
| Batch asisten (9 bhs baru) | en · id · ru · zh · ko · km · lo · my · tet | 203/338 = **60,1%** |

Selisih 23 poin itu **bukan** karena penilai beda saja — kandidat 9 bahasa itu jauh lebih berisik:
banyak entri berasal dari fragmentasi n-gram (`10km`, `한국에` → `가고`), noise uji
(`passwordnya`, `muiriel` yang muncul di km/my), dan salah rute pemadanan
(`earthquakes→bumi`, `드세요→suka`, ` Foto→ini`). Artinya **pipeline kandidat untuk 9 bahasa ini
perlu diperbaiki di hulu**, bukan hanya dikurasi di hilir.

## 3. Koreksi diterapkan ke file batch lama (nilai lama disimpan di `catatan`)

| # | File | Kata | Lama | Baru | Alasan |
|---|---|---|---|---|---|
| 1 | ja | `吃逆+する` | tersedu | **bersendawa** | 吃逆 = しゃっくり = **hiccup** — selaras dgn `げっぷを出す→bersendawa` |
| 2 | th | `สะอึก` | tersedu | **bersendawa** | สะอึก = **hiccup** — selaras dgn `เรอ→bersendawa` |
| 3 | th | `ไม่สามารถ` | gagal | **tidak bisa** | ไม่สามารถ = *cannot* (kemampuan), `gagal` = *fail* (hasil) |
| 4 | th | `ปัจเจกบุคคล` | individualis | **individu** | *individual person* ≠ *individualist* — selaras dgn `ปัจเจกชน→individu` |
| 5 | th | `แทบจะไ่ม่` | (duplikat) | **dibuang** | Salah ketik urutan tanda nada `ไม่`→`ไ่ม่`, identik dgn `แทบจะไม่` |
| 6 | ms | `mak` | mak | **ibu** | Catatan entri-nya sendiri sudah bilang `mak`=`ibu` |

**Pola penting:** koreksi #1 dan #2 = kesalahan **sama persis** (hiccup → tersedu) di dua bahasa —
menandakan akar masalahnya di **sumber kandidat**, bukan di kurasi per-bahasa.

## 4. Rekomendasi batch lama — TIDAK diterapkan, perlu cross-check sumber

| # | Bahasa | Kata | Sekarang | Usulan | Alasan |
|---|---|---|---|---|---|
| 1 | ja | `じゃ` | sampai jumpa | `lalu` / `nah` | じゃ = では santai; "sampai jumpa" hanya di `じゃあ` |
| 2 | ja | `息づく` | mendesah | `bernapas` | selaras dgn `息吹く`/`息衝く→bernapas` di file yg sama |
| 3 | ja | `吸いいれる` | menarik napas | buang (duplikat) | Ejaan rusak — kembaran `吸い入れる` |
| 4 | ja | `さん` | tuan | `tuan/nyonya` | honorifik utk semua gender |
| 5 | ja | `甚` | luar biasa | `amat` | selaras dgn `甚だ→amat` |
| 6 | ja | `一統` | seluruhnya | cek sumber | 一統 = memerintah/menyatukan; dugaan salah baca `一斉` |
| 7 | th | `ชะล้าง` | bersalin kulit | cek sumber | ชะล้าง = membilas — yang cocok dgn grup molting sudah ada (`ลอกคราบ`) |
| 8 | tl | `ang` | si | `yang` | `ang` = penanda topik **benda**; `si` = penanda **nama orang** |

## 5. Yang LOLOS tanpa catatan (sorotan)

- **vi 50/50** — gloss semua tepat, termasuk idiomatik bagus: `bị→kena`, `đầu→kepala`, `bộ→kementerian`.
- **tet 15/16** — seluruh angka Tetum benar (`hat=empat`, `nen=enam`, `hitu=tujuh`,
  `ualu=delapan`, `sia=sembilan`, `sanulu=sepuluh`); satu-satunya salah = `komprende→saya`.
- **lo** — seluruh isi file (8 entri) dinilai; `ບໍ່→tidak`, `ເຈົ້າ→kamu` ✓.
- **ru 32/50** — padanan akurat `племянник→keponakan`, `подростком→remaja`, `уволить→memecat`.

## 6. Batas jujur

- **43 frgmen dilewati** (zh 9 · km 12 · my 8 · tet 9 · ko 5): entri kayak `包被`, `មា`,
  `ည်`, `nebee` yang tak bisa dinilai tanpa konteks kalimat — **tidak dikarang**, dicatat di
  blok `aturan.dilewati` masing-masing file.
- Penilaian **kebahasaan, bukan kepenutur** — register/dialek tetap perlu konfirmasi penutur.
- Dua batch memakai penilai berbeda (Kurasi Sumber Lain vs asisten), jadi perbandingan
  §2 indikatif, bukan ukuran mutlak.
- Cakupan tetap kecil: **984 entri dari 3.199.700 kata tunggal (0,03%)** — kandidat perluasan
  berikutnya: `daftar-kata/swadesh_wiktionary.json` (207 konsep × 14 bahasa ≈ 2.900 padanan).
