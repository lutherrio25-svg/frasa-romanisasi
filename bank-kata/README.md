# Bank Kata — satu titik setor kosakata per bahasa

`bank-kata/` adalah **arsip permanen bersama** untuk semua kosakata & frasa
bahasa Asia Tenggara di repo `frasa/`. Konsepnya sederhana:

> **Semua data kata masuk ke bank, bukan ke dalam proyek.**
> Satu bahasa = satu bank = satu folder. Proyek (engine kamus, bench, lirik, …)
> tinggal **membaca** bank — tidak ada data dobel di dua tempat.

## Struktur

```
frasa/bank-kata/
├── README.md              ← file ini
├── ms/bank.json           ← bank Melayu
├── tl/bank.json           ← bank Filipino/Tagalog
├── tet/bank.json          ← bank Tetum
├── vi/bank.json           ← bank Vietnam
└── <kode>/bank.json       ← bahasa berikutnya (ja, ko, zh, …) saat datang datanya
```

Satu file per bahasa (`bank.json`) supaya mudah diaudit, di-commit, dan
dibandingkan. Bila suatu saat satu bank jadi terlalu besar, boleh dipecah
menjadi `kata.json` + `frasa.json` di folder yang sama — engine tinggal
menyesuaikan pembacaannya.

## Isi `bank.json`

| kunci | isi |
|---|---|
| `bahasa`, `nama` | kode ISO + nama bahasa |
| `judul_kamus` | judul gaya buku, mis. `Kamus Melayu-Indonesia` |
| `sumber_dan_lisensi` | **daftar per sumber**: `sumber`, `lisensi`, `tautan`, `catatan` |
| `catatan_cakupan` | cakupan **jujur** (apa yang sudah/ belum ada; "bukan kamus lengkap") |
| `tanggal_kurasi` | tanggal kurasi terakhir (`YYYY-MM-DD`) |
| `kamus_dasar` | kepala kata `{"kata", "arti", "sumber"[, "catatan"]}` — **urut alfabetis** |
| `frasa_umum` | frasa `{"frasa", "id", "sumber"[, "catatan"]}` — **urut alfabetis** |

## Aturan kurasi (WAJIB — berlaku untuk semua setoran)

1. **Akurasi di atas jumlah.** Ragu arti suatu kata → **jangan masukkan**,
   atau tandai `"catatan": "perlu verifikasi"`. Lebih sedikit tapi benar.
2. **Sumber harus sah.** Contoh yang boleh: Wiktionary (**CC BY-SA 4.0** —
   wajib atribusi + catat lisensinya per sumber dan per entri), Wikivoyage
   (CC BY-SA), daftar Swadesh (domain publik), kurasi sendiri (bebas).
   **Dilarang** menyalin dari sumber tanpa lisensi atau mengarang entri.
3. **Setiap entri wajib punya `sumber`.** Format sumber yang dikenal:
   `kurasi`, `wiktionary:<tabel> (CC BY-SA 4.0)`, `wikivoyage:<halaman> (CC BY-SA 4.0)`.
4. **Urut alfabetis** memakai aturan `kunci_urut()` di `kamus_latin_id.py`
   (huruf dasar; diakritik diabaikan) — biar terbaca seperti buku kamus.
5. **Kata ambigu** (satu kata, banyak arti) → ambil arti yang paling umum +
   `"catatan"` yang menyebut arti lain.
6. **Meta jujur**: `catatan_cakupan` harus mengatakan apa yang belum ada.

## Cara menyetor

1. Edit `bank-kata/<kode>/bank.json` (atau jalankan builder engine:
   `python kamus-terjemahan/bangun_kamus.py` bila datanya dari sumber terstruktur).
2. Urutkan ulang & cek integritas:
   ```
   python kamus-terjemahan/verifikasi_kamus.py     # harus OK
   python kamus-terjemahan/tests/test_kamus_latin_id.py   # harus OK
   ```
3. Commit ke repo `frasa` (folder `bank-kata/` saja, atau bank + engine bersamaan).

Bahasa baru: buat folder `<kode>/`, isi `bank.json` dengan minimal meta +
`kamus_dasar` + `frasa_umum` (lihat skema di atas), jalankan verifikasi —
engine `kamus-terjemahan` otomatis mengenalinya lewat `daftar_bahasa()`.

## Bank yang ada sekarang

| bank | judul | sumber utama | lisensi |
|---|---|---|---|
| `ms` | Kamus Melayu-Indonesia | Wiktionary *Appendix:Malay Swadesh list* + kurasi | CC BY-SA 4.0 / bebas |
| `tl` | Kamus Tagalog (Filipino)-Indonesia | Wiktionary *Appendix:Tagalog Swadesh list* + kurasi | CC BY-SA 4.0 / bebas |
| `tet` | Kamus Tetum-Indonesia | Wiktionary *Appendix:Tetum Swadesh list*, Wikivoyage *Tetum phrasebook* + kurasi | CC BY-SA 4.0 / bebas |
| `vi` | Kamus Vietnam-Indonesia | Wiktionary *Appendix:Vietnamese Swadesh list* + kurasi | CC BY-SA 4.0 / bebas |

Konsumen saat ini: `frasa/kamus-terjemahan/` (engine lookup offline).
