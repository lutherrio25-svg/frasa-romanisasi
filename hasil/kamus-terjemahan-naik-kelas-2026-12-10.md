# Laporan: Kamus Terjemahan Naik Kelas jadi Kamus Bahasa + Bank Kata

**Tanggal:** 2026-12-10 · **Status: SELESAI** (tests lulus, verifikasi OK, ruff bersih)
**Repo:** `frasa` · **Commit:** `ad1df54` (fitur) + `adaccaa` (catatan lanjutan)

## 1. Struktur final — BANK KATA (restruktur dari operator)

```
frasa/
├── bank-kata/                       ← SATU TITIK SETOR per bahasa (arsip permanen)
│   ├── README.md                    # konsep bank + aturan kurasi + cara menyetor
│   ├── ms/bank.json                 ← Kamus Melayu-Indonesia
│   ├── tl/bank.json                 ← Kamus Tagalog (Filipino)-Indonesia
│   ├── tet/bank.json                ← Kamus Tetum-Indonesia
│   └── vi/bank.json                 ← Kamus Vietnam-Indonesia
│       (folder <kode>/ siap utk bahasa berikutnya: ja, ko, zh, …)
└── kamus-terjemahan/                ← ENGINE SAJA (modul + builder + test + README)
    ├── kamus_latin_id.py            # lookup offline; baca dari frasa/bank-kata/<b>/bank.json
    ├── bangun_kamus.py              # builder/urutkan bank dari sumber terstruktur
    ├── verifikasi_kamus.py          # skrip verifikasi integritas bank
    ├── sumber/swadesh_wiktionary.json  # mentahan parse Swadesh (provenans)
    ├── tests/test_kamus_latin_id.py
    └── README.md
```

Tidak ada data dobel: folder `kamus-terjemahan/data/` sudah **dihapus** (dipindah
ke bank), engine hanya membaca bank.

Isi tiap `bank.json` (gaya buku kamus): `judul_kamus`, `sumber_dan_lisensi`
(per sumber: `sumber`/`lisensi`/`tautan`/`catatan`), `catatan_cakupan` (jujur),
`tanggal_kurasi`, **`kamus_dasar`** (`{"kata","arti","sumber"[,"catatan"]}`,
urut alfabetis) dan **`frasa_umum`** (`{"frasa","id","sumber"[,"catatan"]}`,
urut alfabetis).

## 2. Jumlah entri per bahasa per bagian

| bahasa | judul_kamus | kamus_dasar | frasa_umum | total |
|---|---|---:|---:|---:|
| ms | Kamus Melayu-Indonesia | **370** | 50 | 420 |
| tl | Kamus Tagalog (Filipino)-Indonesia | **377** | 68 | 445 |
| tet | Kamus Tetum-Indonesia | **241** | 23 | 264 |
| vi | Kamus Vietnam-Indonesia | **272** | 77 | 349 |
| | | **1260** | **218** | **1478** |

Target terpenuhi: `kamus_dasar ≥ 200` utk ms/tl/tet (vi 272, melebihi
syarat "boleh lebih kecil"). Rincian sumber per bagian:

| bahasa | kamus_dasar (Wiktionary CC BY-SA / Wikivoyage / kurasi) | frasa_umum (Wiktionary / Wikivoyage / kurasi) |
|---|---|---|
| ms | 133 / – / 237 | 2 / – / 48 |
| tl | 170 / – / 207 | – / – / 68 |
| tet | 178 / 36 / 27 | 6 / 17 / – |
| vi | 141 / – / 131 | 13 / – / 64 |

## 3. Sumber + lisensi (atribusi wajib terpenuhi)

| bank | sumber | lisensi |
|---|---|---|
| ms | Wiktionary `Appendix:Malay Swadesh list` (162 nomor terisi) + kurasi sendiri | **CC BY-SA 4.0** / bebas |
| tl | Wiktionary `Appendix:Tagalog Swadesh list` (207 nomor) + kurasi sendiri | **CC BY-SA 4.0** / bebas |
| tet | Wiktionary `Appendix:Tetum Swadesh list` + Wikivoyage `Tetum phrasebook`/Wikitravel + kurasi sendiri | **CC BY-SA 4.0** / bebas |
| vi | Wiktionary `Appendix:Vietnamese Swadesh list` (181 nomor) + kurasi sendiri | **CC BY-SA 4.0** / bebas |

- Setiap entri CC BY-SA menyebut `wiktionary:… (CC BY-SA 4.0)` /
  `wikivoyage:… (CC BY-SA 4.0)` di field `sumber`, **dan** tercantum di meta
  `sumber_dan_lisensi` (nama sumber + lisensi + tautan + catatan).
- Padanan gloss Inggris → Indonesia disusun kurasi sendiri (bukan salinan).
- Tidak ada entri dari sumber tanpa lisensi; kosakata ragu **tidak dimasukkan**
  atau ditandai `catatan: "perlu verifikasi"` (4 entri Tetum: `dada`, `dudu`,
  `toos`, `tu'ur` — padanan Swadesh yang artinya mirip kata lain).
- Entri ambigu diberi `catatan` (mis. vi `năm` = lima/tahun, vi `phải` =
  kanan/harus, tl `araw` = hari/matahari, tet `fuan` = hati/buah, tl `sa` =
  preposisi serbaguna).

## 4. Hasil verifikasi (dijalankan, bukan rencana)

```
python kamus-terjemahan/verifikasi_kamus.py            → OK (exit 0)
python kamus-terjemahan/tests/test_kamus_latin_id.py   → OK (exit 0)   # 15 tes
ruff check --select F,E9 kamus-terjemahan/             → All checks passed!
```

`verifikasi_kamus.py` memeriksa: meta lengkap (judul/lisensi/cakupan/tanggal),
arti & sumber tidak kosong, kunci tidak duplikat (dalam & antar bagian),
urutan alfabetis sungguhan (`kunci_urut`), jumlah minimum per bahasa, dan
daftar sumber yang dikenal — **semua bersih**.

Yang ditinjau manual saat kurasi: seluruh kepala kata 4 bahasa dibaca baris
per baris; konflik arti antar-sumber dicatat builder (yang pertama menang);
kata Swadesh yang tidak punya padanan di sumber tidak diisi; ejaan Tetum
diperbaiki setelah cek silang (`neen/hitu/ualu/sia/sanulu`, `eskola`,
`kareta` — bukan `nenem/fitu/escola/karro`).

## 5. Contoh terjemahan (5 per bahasa)

| # | bahasa | masukan | keluaran | status |
|---|---|---|---|---|
| 1 | ms | `apa khabar` | `apa kabar` | aktif |
| 2 | ms | `jom makan di kedai` | `ayo makan di toko` | aktif |
| 3 | ms | `kereta di bandar` | `mobil di kota` | aktif |
| 4 | ms | `hujan turun` | `hujan turun` | aktif |
| 5 | ms | `saya tidak faham zzz` | `saya tidak mengerti zzz` | sebagian |
| 1 | tl | `maraming salamat` | `terima kasih banyak` | aktif |
| 2 | tl | `magandang umaga` | `selamat pagi` | aktif |
| 3 | tl | `tubig` | `air` | aktif |
| 4 | tl | `gutom ako sa bukas` | `aku lapar di besok` | aktif |
| 5 | tl | `kumusta ka zzz` | `apa kabar zzz` | sebagian |
| 1 | tet | `Bondia` | `selamat pagi` | aktif |
| 2 | tet | `Obrigadu barak` | `terima kasih banyak` | aktif |
| 3 | tet | `neen hitu ualu` | `enam tujuh delapan` | aktif |
| 4 | tet | `ita nia naran saida?` | `siapa namamu?` | aktif |
| 5 | tet | `kadeira zzz` | `kursi zzz` | sebagian |
| 1 | vi | `xin chào` | `halo` | aktif |
| 2 | vi | `cảm ơn nhiều` | `terima kasih banyak` | aktif |
| 3 | vi | `tôi muốn ăn cơm` | `saya mau makan nasi` | aktif |
| 4 | vi | `nước` | `air` | aktif |
| 5 | vi | `xin chào zzz` | `halo zzz` | sebagian |

Hasil memakai kunci transparansi `entri_dipakai` (entri bank yang benar-benar
dipakai) supaya tiap terjemahan bisa diaudit. Yang tidak ketemu **dibiarkan
utuh** (tidak dikarang).

## 6. Hash commit

- `ad1df54` — `feat(kamus): naik kelas jadi kamus bahasa + bank-kata per bahasa`
- `adaccaa` — `docs(kamus): catatan makna 'sa' (Tagalog preposisi serbaguna)`

## 7. Sisa / kekhawatiran

- Cakupan tetap **bukan kamus lengkap**: kosakata modern, ragam gaya lirik,
  dan varian Filipina lain (Cebuano/Ilocano) belum ada; vi masih tahap awal.
- 4 entri Tetum bertanda `perlu verifikasi` (sumber Swadesh, arti meragukan) —
  kandidat perbaikan pada iterasi berikutnya.
- `tu'ur` (Tetum) belum berhasil diverifikasi silang dari sumber kedua.
- Preposisi Tagalog `sa` diterjemahkan default `di` (makna luas) — kalimat
  tertentu bisa terasa kaku; kandidat: tambah frasa bertema.
- Wiring ke UI/desktop/APK **belum** dilakukan (menunggu perintah operator).
