# Kamus Terjemahan Latin SEA → Indonesia (ENGINE)

Engine kamus bahasa untuk bahasa Latin SEA — **Melayu (ms)**, **Filipino/Tagalog
(tl)**, **Tetum (tet)**, **Vietnam (vi)** — diterjemahkan ke Bahasa Indonesia
**tanpa LLM, tanpa jaringan, tanpa dependensi eksternal**. Isi kamusnya berupa
**kamus bahasa gaya buku**: kepala kata (`kamus_dasar`) + frasa umum
(`frasa_umum`), terurut alfabetis, dengan meta sumber+lisensi per entri.

> **Data bukan milik engine.** Semua kosakata & frasa hidup di **BANK KATA
> bersama** `frasa/bank-kata/<bahasa>/bank.json` (satu titik setor per bahasa).
> Folder ini hanya berisi modul lookup, builder, verifikasi, dan test —
> tidak ada duplikasi data. Lihat `frasa/bank-kata/README.md`.

Proyek mandiri di subfolder `frasa/kamus-terjemahan/`. **Belum** di-wire ke
UI/desktop/APK (fase terpisah, menunggu perintah).

## Struktur

```
frasa/
├── bank-kata/                    ← BANK KATA (data, satu titik setor)
│   ├── README.md                 # konsep bank + cara menyetor
│   └── {ms,tl,tet,vi}/bank.json  # per bahasa: meta + kamus_dasar + frasa_umum
└── kamus-terjemahan/             ← ENGINE (folder ini)
    ├── kamus_latin_id.py         # modul lookup (offline)
    ├── bangun_kamus.py           # (opsional) rebuild/urutkan bank dari sumber
    ├── verifikasi_kamus.py       # skrip verifikasi integritas bank
    ├── daftar_verifikasi.py      # ekspor antrean verifikasi penutur
    ├── sumber/swadesh_wiktionary.json  # mentahan parse Swadesh (provenans)
    ├── tests/test_kamus_latin_id.py
    └── README.md
```

## Cara pakai

```python
import sys
sys.path.insert(0, r"C:\Users\STAR Corps\Documents\frasa\kamus-terjemahan")
from kamus_latin_id import terjemah_latin_id

terjemah_latin_id("apa khabar", "ms")
# {'status': 'aktif', 'teks': 'apa kabar', 'alasan': '', 'entri_dipakai': [...]}
terjemah_latin_id("maraming salamat", "tl")
# {'status': 'aktif', 'teks': 'terima kasih banyak', ...}
terjemah_latin_id("tubig", "tl")          # kata dasar dari Swadesh
# {'status': 'aktif', 'teks': 'air', 'entri_dipakai': [{'kata': 'tubig', 'arti': 'air'}]}
```

Bentuk hasil konsisten dgn `lirik.terjemah_id()` — kunci `status` / `teks` /
`alasan` (+ `entri_dipakai` transparansi):

| status | arti |
|---|---|
| `aktif` | seluruh terjemahan ketemu |
| `sebagian` | sebagian cocok; sisanya dibiarkan utuh + ditandai di `belum` |
| `tidak_ada` | tak ada satupun cocok — `alasan`: "kata/frasa tidak ada di kamus" |
| `bahasa_tidak_didukung` | `alasan` berisi daftar bahasa tersedia |
| `kosong` | input kosong/putih |

Kunci `entri_dipakai` = daftar `{"kata", "arti"[, "sumber"]}` dari bank yang
benar-benar dipakai, berurutan — supaya hasil terjemahan bisa diaudit
(`"sumber": "kata_serap"` hanya untuk padanan kata campur).

## Mekanisme lookup

1. **Normalisasi**: huruf kecil, spasi dirapatkan, tanda baca di tepi kata
   dipisahkan — `Apa khabar?` ≡ `apa khabar`.
2. **Longest-match dulu**: frasa terpanjang (≥2 kata) pada sebuah posisi menang
   atas frasa lebih pendek — `maraming salamat` → `terima kasih banyak`,
   bukan `maraming terima kasih`.
3. **Fallback kata-per-kata**: kata sisa dicoba ke `kamus_dasar` (kepala kata).
4. **Kata campur (code-switching)**: bila tetap tidak ketemu, kata dicoba ke
   bagian `kata_serap_*` (mis. `governu→pemerintah`, `halimbawa→misalnya`)
   **sebelum** menyatakan tidak ada. Bagian ini tidak pernah menimpa
   `kamus_dasar`.
5. **Sisanya dibiarkan utuh** (tidak dikarang) dan ditandai pada kunci `belum`
   saat status `sebagian`.
6. **Transparansi**: `entri_dipakai` mencantumkan entri bank yang dipakai;
   padanan dari `kata_serap_*` bertanda `"sumber": "kata_serap"`.

Urutan alfabetis memakai `kunci_urut()` (huruf dasar, diakritik diabaikan) —
sama persis dengan yang dipakai menulis dan memverifikasi bank.

## Struktur entri bank (`bank.json`)

```jsonc
{
  "bahasa": "ms",
  "nama": "Melayu (Malaysia/Brunei)",
  "judul_kamus": "Kamus Melayu-Indonesia",
  "sumber_dan_lisensi": [            // per sumber, WAJIB lisensi
    {"sumber": "Wiktionary - Appendix:Malay Swadesh list (en.wiktionary.org)",
     "lisensi": "CC BY-SA 4.0", "tautan": "https://...",
     "catatan": "Kata dari daftar Swadesh 207; gloss EN -> ID kurasi sendiri."},
    {"sumber": "Kurasi sendiri (...)", "lisensi": "bebas dipakai - kurasi sendiri",
     "tautan": "", "catatan": "..."}
  ],
  "catatan_cakupan": "jujur: ini bukan kamus lengkap, isi ...",
  "tanggal_kurasi": "2026-12-10",
  "kamus_dasar": [                   // kepala kata, urut alfabetis
    {"kata": "anjing", "arti": "anjing", "sumber": "kurasi",
     "asal": "austronesia"}          // tet: austronesia|portugis|campuran
    // ,"catatan": "perlu verifikasi - ..."   // hanya bila memang ragu
  ],
  "frasa_umum": [                    // frasa/ungkapan, urut alfabetis
    {"frasa": "apa khabar", "id": "apa kabar", "sumber": "kurasi",
     "asal": "austronesia"}
  ],
  // bagian OPSIONAL utk teks campur (cuma di tet & tl):
  "kata_serap_portugis": [           // tl memakai "kata_serap_spanyol"
    {"kata": "governu", "arti": "pemerintah"}
  ]
}
```

## Sumber + lisensi

| bank | sumber | lisensi |
|---|---|---|
| `bank-kata/ms` | Wiktionary *Appendix:Malay Swadesh list* + kurasi sendiri | **CC BY-SA 4.0** (bagian Swadesh) / bebas (kurasi) |
| `bank-kata/tl` | Wiktionary *Appendix:Tagalog Swadesh list* + kurasi sendiri | **CC BY-SA 4.0** / bebas |
| `bank-kata/tet` | Wiktionary *Appendix:Tetum Swadesh list*, Wikivoyage *Tetum phrasebook* + kurasi sendiri | **CC BY-SA 4.0** / bebas |
| `bank-kata/vi` | Wiktionary *Appendix:Vietnamese Swadesh list* + kurasi sendiri | **CC BY-SA 4.0** / bebas |

Tidak ada entri yang disalin dari sumber tanpa lisensi. Setiap entri punya
field `sumber`; meta bank punya `sumber_dan_lisensi` per sumber +
`catatan_cakupan` + `tanggal_kurasi` (divalidasi test & `verifikasi_kamus.py`
— anti-karang). Kosakata yang ragu **tidak dimasukkan** atau ditandai
`"catatan": "perlu verifikasi"`.

## Cakupan (jujur — bukan kamus lengkap)

| bahasa | kamus_dasar | frasa_umum | catatan |
|---|---|---|---|
| ms (Melayu) | 370 | 50 | Swadesh 207 (bagian yang terisi) + kosakata umum kurasi; frasa sapaan/ungkapan/lirik. |
| tl (Filipino/Tagalog) | 377 | 68 | Swadesh 207 hampir lengkap + kosakata umum kurasi; varian Filipina lain belum ada. |
| tet (Tetum) | 241 | 23 | Swadesh 207 (sebagian nomor tidak ada padanan di sumber) + phrasebook + kosakata umum. |
| vi (Vietnam) | 272 | 77 | **Tahap awal** — Swadesh yang terisi + kosakata umum; perluasan menyusul. |

tet & tl juga punya tag `asal` per entri + bagian `kata_serap_*` (16 entri
Portugis campur di tet, 11 entri campur di tl) untuk teks code-switching.

## Test & verifikasi

```
python kamus-terjemahan/tests/test_kamus_latin_id.py   # → OK (exit 0)
python kamus-terjemahan/verifikasi_kamus.py            # → OK (exit 0)
python kamus-terjemahan/daftar_verifikasi.py           # → OK (exit 0)
ruff check kamus-terjemahan/                           # → All checks passed
```

Test mencakup: longest-match menang, fallback kata dasar, status
`tidak_ada`/`sebagian`/`bahasa_tidak_didukung`, normalisasi case+spasi,
bank terbaca dari `frasa/bank-kata/`, entri valid + terurut alfabetis,
meta lengkap + atribusi CC BY-SA, jumlah minimum per bahasa, transparansi
`entri_dipakai`, bentuk hasil konsisten, modul bebas dependensi/jaringan,
tag `asal` wajib & sah di tet/tl, `kata_serap_*` terbaca engine, dan
`daftar_verifikasi.json` memuat semua entri ber-flag.

`verifikasi_kamus.py` memeriksa: meta lengkap, arti/sumber tidak kosong,
duplikat (dalam & antar bagian), urutan alfabetis, jumlah minimum, daftar
sumber yang dikenal, tag `asal` (wajib di tet/tl; `portugis`/`spanyol` wajib
punya arti berbeda dari kepalanya), dan struktur bagian `kata_serap_*`.

`daftar_verifikasi.py` mengumpulkan entri ber-catatan `perlu verifikasi`
+ entri `asal: campuran` ke `bank-kata/daftar_verifikasi.json` (konteks
lengkap, siap dikirim ke penutur asli Timor-Leste/Filipina); menulis hanya
bila `verifikasi_kamus.py` OK.

## Menambah bahasa / menyetor data

Semua pemasukan data (hasil kurasi, panen korpus, temuan bench) **setor ke
bank bahasa terkait** — lihat `frasa/bank-kata/README.md`. Setelah bank baru
ada, engine otomatis membacanya (`daftar_bahasa()` membaca folder bank).
