# Kamus Terjemahan Latin SEA → Indonesia

Kamus frasa untuk bahasa Latin SEA — **Melayu (ms)**, **Filipino/Tagalog (tl)**,
**Tetum (tet)**, **Vietnam (vi)** — diterjemahkan ke Bahasa Indonesia **tanpa LLM,
tanpa jaringan, tanpa dependensi eksternal**. Prinsip operator: *semua frasa dalam
bahasa manusia* — isi kamus berupa frasa alami sehari-hari dengan terjemahan
Indonesia yang mengalir, **bukan** kata-per-kata kaku.

Proyek mandiri di subfolder `frasa/kamus-terjemahan/`. **Belum** di-wire ke
UI/desktop/APK (fase terpisah, menunggu perintah).

## Struktur

```
kamus-terjemahan/
├── kamus_latin_id.py            # modul lookup
├── data/{ms,tl,tet,vi}.json     # data frasa per bahasa
├── tests/test_kamus_latin_id.py # test mandiri
└── README.md
```

## Cara pakai

```python
import sys
sys.path.insert(0, r"C:\Users\STAR Corps\Documents\frasa\kamus-terjemahan")
from kamus_latin_id import terjemah_latin_id

terjemah_latin_id("apa khabar", "ms")
# {'status': 'aktif', 'teks': 'apa kabar', 'alasan': '', ...}
terjemah_latin_id("maraming salamat", "tl")
# {'status': 'aktif', 'teks': 'terima kasih banyak', ...}
```

Bentuk hasil konsisten dgn `lirik.terjemah_id()` — kunci `status` / `teks` / `alasan`:

| status | arti |
|---|---|
| `aktif` | seluruh terjemahan ketemu |
| `sebagian` | sebagian frasa ketemu; sisanya dibiarkan utuh + ditandai di `belum` |
| `tidak_ada` | tak ada satupun cocok — `alasan`: "frasa tidak ada di kamus" |
| `bahasa_tidak_didukung` | `alasan` berisi daftar bahasa tersedia |
| `kosong` | input kosong/putih |

## Mekanisme lookup

1. **Normalisasi**: huruf kecil, spasi dirapatkan, tanda baca di tepi kata
   dipisahkan — `Apa khabar?` ≡ `apa khabar`.
2. **Longest-match dulu**: frasa terpanjang (≥2 kata) pada sebuah posisi menang
   atas frasa lebih pendek — `maraming salamat` → `terima kasih banyak`,
   bukan `maraming terima kasih`.
3. **Fallback kata-per-kata**: kata sisa dicoba terhadap entri satu kata.
4. **Sisanya dibiarkan utuh** (tidak dikarang) dan ditandai pada kunci `belum`
   saat status `sebagian`.

## Sumber + lisensi

| file | sumber | lisensi |
|---|---|---|
| `data/ms.json` | kurasi asli (pengetahuan umum penutur Melayu) | bebas dipakai — kurasi sendiri |
| `data/tl.json` | kurasi asli (pengetahuan umum penutur Tagalog) | bebas dipakai — kurasi sendiri |
| `data/vi.json` | kurasi asli (pengetahuan umum bahasa Vietnam) | bebas dipakai — kurasi sendiri |
| `data/tet.json` | frasa/angka/kendaraan: **Wikivoyage "Tetum phrasebook"** + Wikitravel; kosakata: **Wiktionary "Appendix:Tetum Swadesh list"** — terjemahan gloss EN→ID disusun kurasi sendiri | **CC BY-SA 4.0** (bagian data mengikuti lisensi sumbernya, terpisah dari lisensi kode repo) |

Tidak ada entri yang disalin dari sumber tanpa lisensi. Setiap entri punya field
`{"frasa", "id", "sumber"}`; meta file punya `sumber_dan_lisensi` +
`catatan_cakupan` (divalidasi test — anti-karang).

## Cakupan (jujur — bukan kamus lengkap)

| bahasa | entri | catatan |
|---|---|---|
| ms (Melayu) | 179 | sapaan, ungkapan sehari-hari, kosakata dasar berbeda-dari-Indonesia, frasa umum lirik + kata fungsi frekuensi tinggi. Angka 1–10 identik dgn Indonesia → tidak dimasukkan. |
| tl (Filipino/Tagalog) | 226 | sapaan, percakapan, angka, hari, tempat/benda, sifat, abstrak. Varian Filipina lain (Cebuano, Ilocano, …) belum ada. |
| tet (Tetum) | 194 | frasa perjalanan + kosakata inti Swadesh 207 pilihan. Kosakata modern & gaya lirik kontemporer belum lengkap. |
| vi (Vietnam) | 99 | **TAHAP AWAL** — frasa umum + kosakata dasar + angka + hari; perluasan menyusul. |

Frasa yang diragukan sengaja **tidak** dimasukkan (lebih sedikit tapi benar).

## Test

```
python kamus-terjemahan/tests/test_kamus_latin_id.py
```

Output `OK` (exit 0). Mencakup: longest-match menang, fallback kata, status
`tidak_ada` / `sebagian` / `bahasa_tidak_didukung`, normalisasi case+spasi,
meta `sumber` di semua entri (anti-karang), seed ≥100 utk ms/tl/tet, bentuk
konsisten, dan modul bebas dependensi/jaringan. Lint: `ruff check --select F,E9`.
