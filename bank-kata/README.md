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
| `kamus_dasar` | kepala kata `{"kata", "arti", "sumber", "asal"[, "catatan"]}` — **urut alfabetis** |
| `frasa_umum` | frasa `{"frasa", "id", "sumber", "asal"[, "catatan"]}` — **urut alfabetis** |
| `kata_serap_portugis` / `kata_serap_spanyol` | (opsional) padanan kata **campur** untuk teks code-switching: `{"kata", "arti"[, "catatan"]}` — **urut alfabetis** |

## Tag `asal` — dari mana kata itu datang

Setiap entri `kamus_dasar` (dan `frasa_umum` yang relevan) di bank **tet** dan
**tl** membawa tag `"asal"` (di ms/vi tag ini opsional):

| nilai | arti | contoh |
|---|---|---|
| `austronesia` | kata inti Austronesia — **termasuk pinjaman Melayu** yang juga masuk Indonesia lewat Melayu (`dalan→jalan`, `udan→hujan`, `uma→rumah`, `barak→banyak`) | `ha'u`, `feto`, `dalan` |
| `portugis` (tet) / `spanyol` (tl) | pinjaman jelas dari bahasa kolonial | `governu→pemerintah`, `igreja→gereja`, `mesa→meja`, `trabaho→kerja` |
| `campuran` | asal campuran atau **tidak pasti** (termasuk pinjaman Inggris & kata yang diduga pinjaman tapi belum terbukti) — **wajib lewat verifikasi penutur** | `bis`, `pista`, `bag` |

Aturan jujur yang berlaku:

1. Ragu asalnya → jangan mengarang: pakai `austronesia` (default mayoritas)
   **atau** `campuran` + `catatan` yang diawali `perlu verifikasi`.
2. Entri ber-tag `portugis`/`spanyol` **wajib** punya `arti` non-kosong dan
   berbeda dari kepalanya (dicek `verifikasi_kamus.py`, cek struktural).
3. Padanan yang sama persis dengan Indonesia (pinjaman PT yang juga lewat
   Melayu: `igreja→gereja`, `eskola→sekolah`) tetap ditandai kolonial —
   yang khusus Timor/Filipina diberi padanan **arti** (`governu→pemerintah`).

## `kata_serap_*` — teks campur / code-switching

Penutur Timor-Leste & Filipino sering menyisipkan kata Portugis/Spanyol
(muda: *favor, governu, halimbawa, porbisa*). Bank menyimpan padanannya di
bagian terpisah supaya kata campur tetap bisa diterjemahkan tanpa memaksa
kata itu masuk `kamus_dasar`:

```json
"kata_serap_portugis": [
  {"kata": "governu", "arti": "pemerintah", "catatan": "khusus Timor; padanan arti, bukan bentuk"}
]
```

Urutan lookup engine (`kamus_latin_id.terjemah_latin_id`):
`frasa_umum` (longest-match) → `kamus_dasar` → `kata_serap_*` → biarkan utuh.
`kata_serap_*` **tidak pernah menimpa** `kamus_dasar`, dan padanan yang
dipakai ditandai `"sumber": "kata_serap"` pada `entri_dipakai` (transparansi).
Kata yang tidak ada di bagian mana pun tetap dibiarkan apa adanya — jangan
mengarang.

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
   `python kamus-terjemahan/bangun_kamus.py` bila datanya dari sumber
   terstruktur — builder **mempertahankan** tag `asal`, `catatan`, dan bagian
   `kata_serap_*` yang sudah ada).
2. Urutkan ulang & cek integritas:
   ```
   python kamus-terjemahan/verifikasi_kamus.py     # harus OK
   python kamus-terjemahan/daftar_verifikasi.py    # ekspor antrean (harus OK)
   python kamus-terjemahan/tests/test_kamus_latin_id.py   # harus OK
   ```
3. Commit ke repo `frasa` (folder `bank-kata/` saja, atau bank + engine bersamaan).

Bahasa baru: buat folder `<kode>/`, isi `bank.json` dengan minimal meta +
`kamus_dasar` + `frasa_umum` (lihat skema di atas), jalankan verifikasi —
engine `kamus-terjemahan` otomatis mengenalinya lewat `daftar_bahasa()`.

## Alur verifikasi penutur (Tetum & Filipino)

Entri ragu tidak disembunyikan — dikumpulkan rapi supaya bisa dikirim ke
penutur asli Timor-Leste & Filipina:

```
bank.json (flag "perlu verifikasi" + tag asal "campuran")
   └─ python kamus-terjemahan/daftar_verifikasi.py
         └─ bank-kata/daftar_verifikasi.json   ← siap kirim ke penutur
               └─ konfirmasi penutur (arti, asal, ejaan)
                     └─ koreksi bank.json + hapus flag → verifikasi ulang
```

- Skrip menolak menulis bila `verifikasi_kamus.py` menemukan masalah
  (tag asal tidak sah, tidak urut, duplikat, ...).
- Tiap baris antrean membawa konteks lengkap: `bahasa`, `bagian`, `kata`,
  `arti_saat_ini`, `asal`, `catatan`, `sumber`, `alasan`.
- File ekspor di-regenerate setiap kali; test gagal bila ekspor basi
  (isi `daftar_verifikasi.json` harus = hasil `bangun()`).
- Jawaban penutur **menang** atas isi saat ini; setelah dikoreksi, jalankan
  ulang ketiga skrip di atas sebelum commit.

## Bank yang ada sekarang

| bank | judul | sumber utama | lisensi |
|---|---|---|---|
| `ms` | Kamus Melayu-Indonesia | Wiktionary *Appendix:Malay Swadesh list* + kurasi | CC BY-SA 4.0 / bebas |
| `tl` | Kamus Tagalog (Filipino)-Indonesia | Wiktionary *Appendix:Tagalog Swadesh list* + kurasi | CC BY-SA 4.0 / bebas |
| `tet` | Kamus Tetum-Indonesia | Wiktionary *Appendix:Tetum Swadesh list*, Wikivoyage *Tetum phrasebook* + kurasi | CC BY-SA 4.0 / bebas |
| `vi` | Kamus Vietnam-Indonesia | Wiktionary *Appendix:Vietnamese Swadesh list* + kurasi | CC BY-SA 4.0 / bebas |

Konsumen saat ini: `frasa/kamus-terjemahan/` (engine lookup offline).
