# Cakupan tabel frasa di BENCH terjemahan — sebelum/sesudah (2026-12-15)

**Pertanyaan: apakah tabel frasa/padanan multi-kata sudah cukup tebal untuk
re-segmentasi beam tahap-2 (commit 0bc9dbc: "DELTA NOL, bottleneck = data")?**

## Metode (identik sebelum & sesudah)

`laboratorium/audit/cakupan_frasa.py` — monkeypatch `_opsi_frasa` di
`mesin/terjemahan.py`, lalu `terjemahkan()` untuk SETIAP baris `(ind)` di
`kamus/03-arti-dan-bukti/padanan-kalimat-tatoeba.md` (834 pasangan). Tokenisasi,
filter artefak & pemilihan padanan = PERSIS pipeline dekoder (tak ada
reimplementasi). Satu kalimat = satu panggilan = satu rekaman rentang.

Ukur per kalimat: (a) ≥1 rentang frasa dilayani tabel [FRASA tutup-kelas +
`_FRASA_BELAJAR`], (b) ≥1 rentang **≥2 kata** [bahan re-segmentasi],
(c) ≥1 rentang **ber-varian** [bahan kombinasi padanan], (d) rerata rentang.

## Hasil cakupan

| Metrik | Sebelum | Sesudah | Delta | Target |
|---|---|---|---|---|
| ≥1 rentang frasa | **233/834 = 27,9%** | **341/834 = 40,9%** | **+13,0 poin** | ≥50% **TIDAK tercapai** |
| ≥1 rentang ≥2 kata | 173/834 = 20,7% | 311/834 = 37,3% | +16,6 poin | — |
| ≥1 rentang ber-varian | 28/834 = 3,4% | 154/834 = 18,5% | +15,1 poin | — |
| rerata rentang/kalimat | 0,41 | 0,74 | +0,33 | — |
| rerata rentang ≥2 kata | 0,30 | 0,63 | +0,33 | — |

> Angka "sebelum" commit 0bc9dbc (31% / 25% / 4%) memakai alat internal yang
> sedikit berbeda — pakai angka di atas untuk perbandingan sebelum/sesudah
> karena KEDUANYA diukur alat yang sama.

### Per bahasa (% kalimat ≥1 rentang · sebelum → sesudah)

| kode | n | sebelum | sesudah | ≥2 kata sesudah | ber-varian sesudah |
|---|---|---|---|---|---|
| ja | 101 | 29,7 | 58,4 | 50,5 | 40 |
| ko | 105 | 13,3 | 32,4 | 30,5 | 23 |
| ms | 109 | 0,0 | 3,7 | 3,7 | 0 |
| ru | 100 | 62,0 | 72,0 | 65,0 | 31 |
| th | 114 | 37,7 | 49,1 | 43,9 | 24 |
| tl | 102 | 18,6 | 29,4 | 29,4 | 11 |
| vi | 101 | 31,7 | 45,5 | 45,5 | 16 |
| zh | 102 | 32,4 | 39,2 | 32,4 | 9 |

## JUJUR: target ≥50% tidak tercapai — alasannya diukur, bukan ditebak

1. **Batas data.** Diukur `scratch diagnosa kunci`: **28,4% kalimat bench
   (237/834) punya n-gram yang TIDAK ADA sama sekali** di korpus paralel
   bersih — berapa pun longgarnya ambang, kalimat itu tak bisa tertutup.
   Bahasa tersulit: `ms` (korpus cuma 1.334 pasangan — 100/109 kalimat bench
   n-gramnya absen), `tl` (51), `th` (33).
2. **Guard loader.** `_FRASA_BELAJAR` membuang kunci yang `v[0]`-nya dipakai
   >2 kunci lain [anti-artefak alignment]. Diukur: ~52.000 kunci ja [dari
   76.026 layak] gugur hanya karena semua padanannya padanan umum
   ('yang', 'tidak', 'itu'). Ambang TIDAK dinaikkan — penugasan `v[0]`
   dioptimalkan supaya padanan spesifik yang dapat slotnya.
3. **KEBOCORAN — ditolak.** Versi tanpa saringan bocor tembus **54,1%**,
   tapi itu BOCOR TES: `laboratorium/korpus-paralel/*.jsonl` **masih memuat
   pasangan uji** — 7–32% baris per bahasa punya `sid`/`rid` di daftar
   `padanan-kalimat-tatoeba.md` [filter anti-bocor `bangun_korpus_paralel`
   hanya menyangkal baris BARU; baris lama lolos]. `bangun_frasa_03.py`
   menyaring ULANG ID + teks uji saat penggalian (7.182 pasangan dibuang).
   Angka 54,1% TIDAK dipakai.

> **Temuan sampingan yang perlu operator tahu:** kebocoran itu sudah ada di
> data LAMA — tabel `laboratorium/mesin/frasa-*`, `ibm1-*`, `pilihan-statistik-*`
> dibangun dari korpus yang sama, sehingga **baseline 0,397 juga bukan murni
> bebas-tes**. Membersihkannya = mengubah baseline di luar lingkup tugas ini.

## Dampak ke bench terjemahan (`TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py`, 834 pasangan)

| | recall | prec | bigram | cocok-persis |
|---|---|---|---|---|
| sebelum (2x, log identik md5) | 0,397 | 0,384 | 0,108 | 14 |
| sesudah run A | 0,403 | 0,395 | 0,109 | 14 |
| sesudah run B | 0,403 | 0,395 | 0,109 | 14 |
| **delta** | **+0,006** | **+0,011** | **+0,001** | 0 |

- **Determinisme: 2x run sesudah IDENTIK byte-per-byte** (cmp exit 0).
- Angka operator [0,390/0,377/0,106] = snapshot data lama; yang di atas
  diukur berdampingan pada snapshot yang sama [sebelum = 2 run identik].
- Per bahasa naik terbesar: ja (0,402→0,420 recall · 0,487→0,499 prec),
  vi (0,384→0,411 · 0,299→0,330), ru (0,442→0,453 · 0,453→0,480).
  Yang turun tipis: tl recall 0,564→0,559, zh recall 0,409→0,405.

## Apa yang ditambahkan

| Sumber | Jumlah |
|---|---|
| frasa lama `laboratorium/mesin/frasa-<kode>*` [8 bahasa bench] | 10.380 |
| **frasa BARU `kamus/03-arti-dan-bukti/mesin/frasa-<kode>-1.jsonl`** | **58.835** |
| total tersedia untuk bench | 69.215 |

Dibangun `laboratorium/bangun/bangun_frasa_03.py` dari:
- `laboratorium/korpus-paralel/<kode>.jsonl` [64.807 pasangan, disaring ulang
  anti-bocor: 7.182 pasangan uji dibuang],
- `laboratorium/korpus-paralel/dump-<kode>.jsonl` [5.908 pasangan baru dari
  dump resmi Tatoeba `sumber/tatoeba/` — dihasilkan
  `bangun_paralel_dump.py`, **sumber ini ternyata belum pernah dipakai**
  [berkas per-bahasa yang dibaca `bangun_korpus_paralel` tidak ada]],
- `laboratorium/korpus/paralel-<kode>.tsv` [unduhan kecil, disaring sama].

Ambang akhir: `--min-hit 1 --dominasi 0.4 --frek-min 1` + saring artefak
identik `_FRASA_BELAJAR` (klaster ganti/negasi, polaritas berlawanan,
padanan non-Latin, padanan = kata Indonesia ada di frek-ind).

### Tiga perbaikan mutu (diukur, bukan tebak)

1. **Kunci = tokenisasi persis jalur dekoder** (`tokenisasi` +
   `_ja_baca/_ko_baca/_ru_baca` + `_gabung_bank/_gabung_berpasangan` +
   `_gabung_kata` + `_kunci`) — tabel lama memakai tokenisasi mentah sehingga
   banyak kunci tak pernah tercapai `_opsi_frasa`.
2. **Bug warisan indeks** di `bangun_tabel_frasa.py`: `lo/hi` dihitung dari
   indeks SUMBER lalu dipakai memotong daftar TARGET (`t[lo:hi+1]`) — padanan
   jadi salah sasaran. Versi baru memakai indeks TARGET + aturan **celah
   anti-pengganda**: semua kata target dalam rentang wajib align-nya ke
   sumber di dalam span. Bukti nyata: `'너는 사과를 좋아합니다.'` sempat
   menjadi `'kamu suka apel suka .'` [pengganda] sebelum aturan celah
   dipasang — sekarang kembali `'kamu suka apel .'`.
3. **Crash-guard 1 baris di `mesin/terjemahan.py`** [diperbolehkan sbg wiring
   kecil]: padanan sebelumnya bisa `''` [frasa tutup-kelas th `'หน่อย'`->`''`],
   lalu `kata[-1][1].split()[-1]` IndexError begitu frasa belajar cocok
   tepat setelahnya — bench CRASH di 1 kalimat th tanpa guard ini.

## Gerbang & rantai

- `python alat/uji_tahap7.py` → **SEMUA HIJAU** (exit 0)
- `python alat/uji_e2e.py` → **SEMUA HIJAU ✅** (exit 0)
- Rantai `dedupe_07 → bangun_01_semua → bangun_05_dari_01 → bangun_turunan_01`
  dijalankan 2x — **idempoten, nol perubahan file ter-track**
  [07 137.991 baris · 01 4.337.889 kata · README P4 cocok].
