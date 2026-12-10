# FRASA — Kamus utama romanisasi lokal + bench per bahasa

Repo ini punya **dua peran**:

1. **`romanisasi.py` — MESIN ROMANISASI LOKAL (kamus utama).**
   Dipanggil `song-id/lirik.py` (path repo ini didahulukan di `sys.path`);
   mirror mobile memakai salinan vendor `engine/romanisasi.py` untuk APK.
   Isi: pipeline Jepang (fugashi+POS+Hepburn), Tionghoa (jieba+pypinyin
   per-kata), backend per-aksara baku (ko RR / ru ISO9 / th RTGS per-kata /
   ar ISO233) + `_romanize_local`. Tanpa jaringan — LLM hanya pembantu di
   lapisan `poles_llm` milik song-id.
2. **Laboratorium ukur** — mengukur seberapa dekat romanisasi lokal kita
   terhadap **romanisasi buatan manusia** (Genius Romanizations), per bahasa.

Catatan: Malay/Filipino/Portugis dll sudah alfabet Latin murni → tidak butuh romanisasi.

## Bahasa (9 — persis aksara yang dideteksi pipeline)

| File | Bahasa | Backend baku (terpasang) | Recall / Precision (bench 2026-12-10) |
|---|---|---|---|
| `ja.py` | Jepang | fugashi+POS+Hepburn (patokan tertinggi) | **0.826 / 0.839** (7 lagu) |
| `ko.py` | Korea (Hangul) | korean-romanizer RR (0.695→0.730) | **0.944 / 0.908** (7 lagu) |
| `zh.py` | Tionghoa | jieba+pypinyin,3 bentuk/run + apostrof | **0.628 / 0.901** (5 lagu; plafon pasangan) |
| `ru.py` | Rusia (Cyrillic) | transliterate ISO9/GOST (0.764→0.851) | **0.851 / 0.795** (4 lagu) |
| `ar.py` | Arab | aksharamukha ISO233 (0.275→0.285) | **0.275 / 0.383** (7 lagu) — terendah (gap gaya) |
| `hi.py` | Hindi (Devanagari) | aksharamukha IAST + pasca-proses gaya (0.465→0.884) | **0.884 / 0.988** (4 lagu) |
| `th.py` | Thailand | pythainlp RTGS per-kata (0.119→0.557) | **0.551 / 0.559** (7 lagu) |
| `vi.py` | Vietnam (Latin) | mode `latin` (pass-through tanpa diakritik) | **0.948 / 0.950** (5 lagu) |
| `tr.py` | Turki (Latin) | mode `latin` | **0.738 / 0.850** (6 lagu) |

Backend per-aksara hanya dipasang **setelah menang benchmark vs manusia**
(`bench_tool.py`) — bukan karena standarnya terdengar bagus.

## Pelajaran (`pelajaran` di tiap file bahasa)

Setiap `xx.py` memuat field `pelajaran` berisi angka bench + hasil **LLM
poles** per bahasa. Temuan besar2026-12-07: LLM keyless (pollinations)
**cenderung memangkas isi** — dari9 uji,4 `aktif` (lolos guardrail, poles
murni spasi/tanda baca) dan4 **`ditolak_guardrail`** (kata259→180 dst) —
guardrail (kata ≤10%, baris sama) menolak dan kamus lokal tetap dipakai.

> **Update2026-12-09 — LLM keyless DIBUANG** dari song-id & APK (keputusan
> operator): tak ada lagi panggilan LLM remote. Poles kini **on-device**
> (llama.cpp) atau **mati** (aturan lokal saja). Temuan guardrail di atas
> tetap berlaku sebagai arsip perilaku — modul `romanisasi.py` ini murni
> kamus/aturan, tanpa jaringan.
Aturan bacaan lagu menang atas kamus juga tercatat di sini:
`_BACAAN_LIRIK` (明日 → *Ashita*, bukan *Asu*).

## Sumber & tools

**Sumber data — semua keyless (tanpa API key, tanpa layanan berbayar):**

| Sumber | Dipakai untuk |
|---|---|
| **Genius** — `genius.com/api/search` (tanpa token) + halaman lagu publik | mengambil pasangan **lirik asli** + **romanisasi manusia** `(Romanized)` sebagai patokan ukur; filter terjemahan/cover/varian ikut berlaku |

**Tools (skrip di repo ini):**

| File | Peran |
|---|---|
| `romanisasi.py` | **kamus utama** — mesin romanisasi lokal (dipanggil `song-id/lirik.py`) |
| `common.py` | harness ukur: cari entri Genius → ambil lirik → metrik recall/precision (lewat `_bersih_akhir` supaya paritas alur produksi) |
| `bench_tool.py` | benchmark backend per-aksara baru vs pipeline sekarang (ko/ru/th/ar/hi) |
| `run_all.py` | jalankan bench semua/sebagian bahasa → `hasil/` |
| `ja.py … tr.py` | seed lagu + catatan + field `pelajaran` per bahasa |
| `hasil/` | keluaran ukur (`ringkasan.json/md`, `<kode>.json`) — **tertimpa tiap run** |

**Library Python (sewa dari venv song-id):** `fugashi`+Unidic, `pykakasi`,
`pypinyin`, `jieba`, `anyascii`, `korean-romanizer`, `transliterate`,
`pythainlp`, `aksharamukha`.

**Terkait:** `Documents/song-id` (pipeline produksi + `run.bat bench`) ·
mirror `songid-mobile/engine/romanisasi.py` (salinan vendor untuk APK).

## Cara pakai

```bash
cd Documents\frasa
python run_all.py              # semua bahasa -> hasil/
python run_all.py ja zh        # sebagian
python ja.py                   # satu bahasa saja
```

Dari song-id (hub): `run.bat bench` (ukur ulang) dan `run.bat pelajari`
(analisis gaya romanisasi manusia — jaringan).

Butuh `Documents\song-id` (dipakai `common.py` untuk menarik lirik pasangan
asli + romanisasi manusia) + library di song-id (fugashi, pypinyin, jieba,
anyascii, pykakasi).

## Metrik

- **Pasangan ketat (2026-12-09)**: original benchmark wajib nyambung
  (>=1 kata judul / relevansi>=0.75) — sebelumnya fallback >=0.5 pernah
  memasangkan lagu salah dan merusak recall (hi sempat0.266 ->0.465).

- **Pasangan tanpa suffix versi (2026-12-10)**: judul roman vs original
  dicocokkan juga dalam bentuk **tanpa `(Diplo Remix)`/`(Twin Version)`/
  `(Fanchant Ver.)`**, relevansi fallback diukur terhadap **judul roman**
  (bukan seed), ada pencarian original KEDUA memakai judul roman, dan entri
  roman dengan relevansi <0.25 diabaikan. Bukti: Gangnam Style 0.344→0.953
  (dulu salah ambil lirik remix), Cupid 0.453→0.868; ko 0.842→0.944.
  Ini murni perbaikan **data bench**, bukan aturan romanisasi.

- **recall** = kata romanisasi MANUSIA yang berhasil ditulis ulang oleh kita
- **precision** = kata kita yang juga ada di teks manusia
- **Ref otomatis (2026-12-07)**: kalau entri romanisasi manusia TIDAK ADA,
  bench **generate ref sendiri** dari lirik aksara asli memakai romanisasi
  lokal produksi (`_romanize_local` + `_bersih_akhir`) — berlabel
  `lokal-otomatis` dan **dihitung terpisah**. Ref buatan = parity/coverage,
  bukan ukuran akurasi (vs diri sendiri ≈1.0): **angka akurasi asli =
  kolom "Recall MANUSIA"**, kolom "Recall (campur)" mengandung ref buatan.
- Token dinormalkan (diakritik dibuang) — pinyin bertanda nada tetap terukur
- Hasil per bahasa: `hasil/<kode>.json` · gabungan: `hasil/ringkasan.json`
  + `hasil/ringkasan.md` (keluaran — **tertimpa tiap run**; pelajaran yang
  bertahan hidup ditulis di field `pelajaran` pada file bahasa)

## Strategi

1. `ja`/`ko` = patokan (aturan penuh / backend menang) — recall tinggi.
2. Bahasa dengan recall rendah (`ar`, `hi`) = **bukti** backend perlu
   diganti — daftar kata hilang (`top_hilang`) jadi bahan desain aturan.
3. Setiap aturan/backend baru diuji ulang lewat `run_all.py` + regresi
   song-id (`run.bat test`) — dan **tidak pernah inline balik** ke
   `lirik.py`; sinkron ke mirror hanya lewat `run.bat sync`.

## Pakai sebagai modul (pip)

Wheel siap pakai — tanpa `sys.path` hack:

```bash
# dari wheel (lampiran GitHub Release)
pip install frasa_romanisasi-1.0.0-py3-none-any.whl

# atau langsung dari GitHub
pip install "git+https://github.com/lutherrio25-svg/frasa-romanisasi.git"
```

```python
import romanisasi            # mesin utama (romanisasi lokal, tanpa jaringan)
from common import jalankan  # helper benchmark per bahasa
import ja, ko, zh, hi, ar, ru, th, tr, vi
```

Dependensi: **nol** (stdlib saja) — pustaka opsional (`fugashi`, `jieba`,
`pykakasi`, …) di-import lazy oleh konsumen (song-id / APK).
Build sendiri: `pip wheel . -w dist --no-deps`.

## Lisensi

**Apache License2.0** — lihat [`LICENSE`](LICENSE). ©2026 STAR Corps Bks.
