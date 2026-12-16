# Audit Noise `padanan-terjemah` — 2026-12-15

> Objek: 42 file di `padanan-terjemah/{frasa,ibm1,pilihan}/` — **65.480 entri**.
> Audit dijalankan **setelah** format file ditulis ulang (lihat §1). Deteksi **programatik**,
> bukan penilaian makna — beda dengan kurasi (yang menilai kebenaran terjemahan).

## 1. Format baru (ditulis ulang dulu, sesuai kebutuhan)

Sebelumnya **3 schema berbeda** memaksa konsumen menulis 3 jalur baca:

| Schema lama | Jumlah | Sumber |
|---|---:|---|
| `{"kata","pilihan","skor"}` | 26.267 | ibm1 |
| `{"frasa","padanan"}` | 20.021 | frasa |
| `{"kata","pilihan"}` | 19.192 | pilihan-statistik |

Kini **satu schema seragam, self-describing** di semua 42 file:

```json
{"kata":"makan","bahasa":"id","jenis":"kata","padanan":["makan"],"skor":null,"sumber":"pilihan-statistik","mutu":"?","flag":[]}
```

| Field | Arti |
|---|---|
| `kata` | kunci sumber (nama seragam — dulu `frasa`/`kata`) |
| `bahasa` | kode bahasa kunci (dulu harus ditebak dari nama file) |
| `jenis` | `kata` bila tanpa spasi, `frasa` bila ada spasi (dihitung dari isinya, bukan nama file) |
| `padanan` | padanan Indonesia (nama seragam — dulu `pilihan`/`padanan`) |
| `skor` | skor sejajar dgn `padanan`, `null` bila sumber tak punya skor |
| `sumber` | `ibm1` · `pilihan-statistik` · `frasa` |
| `mutu` | `bersih` · `identik` · `dicurigai` (diisi audit ini) |
| `flag` | daftar kecurigaan (`[]` bila bersih) |

**Verifikasi penulisan ulang:** 65.480 baris dibaca ulang · **0 selisih** pada `kata` /
`padanan` / `skor` · 26.267 baris skor utuh · 42 file · 2 file tetap kosong
(`frasa-lo`, `frasa-tet` — penanda sumber belum ada).

## 2. Hasil audit

| mutu | Jumlah | Persen | Arti |
|---|---:|---:|---|
| `bersih` | **63.439** | **96,88%** | tak ada kecurigaan struktural |
| `identik` | 1.568 | 2,39% | `padanan == [kata]` — tak memberi padanan baru |
| `dicurigai` | **473** | **0,72%** | struktur rusak / string uji |

**Kelas kecurigaan** (sebuah entri bisa kena >1):

| Flag | Jumlah | Persen | Definisi |
|---|---:|---:|---|
| `identik` | 1.569 | 2,40% | padanan = kunci persis (bukan utk `bahasa:id` yang memang self-translation) |
| `pinggir` | 255 | 0,39% | tanda baca di awal/akhir kunci (`、 ２人`, `« ម`) |
| `digit` | 163 | 0,25% | kunci mengandung angka (`19 years`, `20 2013`, `10월`) |
| `uji` | 69 | 0,11% | string uji proyek nyasar: `muiriel`, `passwordnya` |
| `simbol` | 7 | 0,01% | kunci tanpa huruf sama sekali (`〜 〜`, `» ។`) |

## 3. Distribusi — noise-nya terkonsentrasi, bukan merata

**Per sumber:**

| Sumber | digit | pinggir | uji | simbol | identik |
|---|---:|---:|---:|---:|---:|
| frasa | 90 | **251** | 25 | 3 | 42 |
| ibm1 | 41 | 2 | 28 | 3 | 637 |
| pilihan-statistik | 32 | 2 | 16 | 1 | **890** |

**Per bahasa (yang flag-nya terbesar):**

| Bahasa | Total flag | Rinci |
|---|---:|---|
| en | 797 | identik 757 (nama diri: `bill gates`, `burj khalifa`, `christopher columbus`) |
| ms | 696 | identik 690 |
| ja | 184 | **pinggir 123** + digit 47 (frgmen n-gram CJK) |
| zh | 131 | **pinggir 108** |
| ko | 58 | **digit 53** (`10월`, `1000엔으로`) |
| km | 53 | **uji 30** (`passwordnya`, `muiriel`) |

**Kesimpulan:** `pinggir` hampir seluruhnya frasa Jepang/Tionghoa (hasil fragmentasi n-gram),
`digit` didominasi Korea, `uji` menumpuk di Khmer. Artinya perbaikan harus di **generator per
bahasa**, bukan sekadar filter global.

## 4. Contoh per kelas

- **digit** — `19 years → [berusia tahun]` · `20 2013 → [tanggal oktober]` · `10월 → [oktober]`
- **pinggir** — `、 ２人 → [dua orang]` · `« ម → [passwordnya …]`
- **simbol** — `〜 〜 → [selamat tahun]` · `» ។ → [passwordnya …]`
- **uji** — `muiriel s → [ulang]` · `« មុ → [passwordnya …]`
- **identik** — `bill gates → [bill gates]` · `burj khalifa → [burj khalifa]`

## 5. Yang TIDAK dilakukan

- **Tidak ada entri yang dibuang.** 473 entri dicurigai **ditandai**, bukan dihapus —
  pembuangan adalah keputusan operator, dan sebagian (`identik`) justru benar (nama diri/loanword).
- **Tidak ada padanan yang diubah/dikarang** — audit murni membaca + menandai.
- Angka ini **bukan** "akurasi terjemahan". Audit struktural ≠ penilaian makna
  (penilaian makna ada di `kurasi-asisten-2026-12-15.md`: 75,5% kandidat benar).

## 6. Batas jujur

- Deteksi berbasis aturan (digit/tanda baca/string uji) — frgmen CJK **tanpa** tanda baca
  (mis. `你現`, `한국에`) tidak ketahuan oleh aturan ini; kelas itu baru tertangkap bila
  memakai kamus sebagai jaring (tahap 2/3), bukan aturan bentuk.
- Daftar string uji (`muiriel`, `passwordnya`) berasal dari pengamatan data proyek ini —
  bisa ada string uji lain yang belum terdaftar.
- `identik` ditandai `mutu:"identik"`, bukan `dicurigai` — karena sering benar
  (nama diri, loanword), hanya kurang informatif untuk terjemahan.


## 7. Putaran 2 — jaring kamus (2026-12-15)

Aturan bentuk tadi **tidak bisa** menangkap frgmen CJK yang bersih secara struktur
(`\u4f60\u73fe`). Putaran ini menambah jaring: kunci dicek thd **daftar resmi 14 bahasa
(1.550.808 entri)** + **bank entri per bahasa (2,73 juta)**.

**Khusus `jenis:"kata"` (45.445 entri)** — frasa tidak dicek karena 96,3% frasa memang absen
dari daftar kata (sinyalnya noise, bukan temuan).

| mutu | Jumlah | Persen |
|---|---:|---:|
| `bersih` | 56.475 | 86,25% |
| **`takada` (baru)** | **7.301** | **11,15%** |
| `identik` | 1.231 | 1,88% |
| `dicurigai` | 473 | 0,72% |

Flag: `takada` 7.366 · `identik` 1.569 · `pinggir` 255 · `digit` 163 · `uji` 69 · `simbol` 7.

### Uji tertarget

| Kunci | Sebelum | Sesudah | Penilaian |
|---|---|---|---|
| `\u4f60\u73fe` (zh) | `bersih`, flag `[]` | `takada` | **frgmen ketangkap** ✓ |
| `\u5305\u88ab` (zh) | `bersih` | tak kena `takada` | **bukan frgmen** — ada di kamus Tionghoa ✓ |
| `\ud55c\uad6d` (ko) | `bersih` | tak kena | benar (nama negara) ✓ |
| `makan` (id) | `bersih` | tak kena | benar (ada di KBBI) ✓ |
| `muiriel` (ru/en) | `dicurigai` | + `takada` | konsisten ✓ |

### Distribusi `takada` per bahasa

ko 1.334 (**63% entri**) · ru 1.951 · zh 1.053 · tl 777 · ms 748 · ja 743 · th 220 ·
en 182 (0,9% — daftar EN paling lengkap) · id 89 · km 65 · vi 96 · my 11 · tet 26 · lo 6.

### Kesimpulan jujur — jaring ini TIDAK selektif spt aturan bentuk

- **ru**: mayoritas **loanword/nama merek yang sah** tapi tak ada di daftar Rusia
  (`chrome`, `google`, `linux`, `mastercard`, `covid`) — bukan sampah.
- **ko**: 63% `takada` karena kunci berbentuk **infleksi** (`\ub3c4\uc694\uc774`), padahal
  bank entri menyimpan bentuk dasar — sinyal **format**, bukan noise.
- **zh/ko**: frgmen n-gram asli (`\u4f60\u73fe`) ikut tertangkap di sini.
- Karena itu `takada` dibuat **mutu terpisah**, bukan digabung `dicurigai`:
  `dicurigai` = struktur rusak · `takada` = tak ada di kamus bahasa ini (perlu tinjau).
