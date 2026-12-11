# HANDOFF — FRASA (2026-12-10)

> Pintu masuk sesi berikutnya. Angka = terverifikasi dari file/repo, bukan ingatan.
> Detail kamus → `kamus/MAPPING.md` · detail mesin → `README.md` + docstring `romanisasi.py`

## 1. Repo ini apa (dua peran)

1. **`romanisasi.py` (737 baris) — MESIN ROMANISASI LOKAL, kamus utama output romanisasi.**
   Dipanggil `song-id/lirik.py` (path frasa didahulukan di `sys.path`); mirror vendor
   `songid-mobile/engine/romanisasi.py` untuk APK. Offline, stdlib-only; pustaka
   opsional (fugashi/jieba/pypinyin/…) lazy-import oleh konsumen.
2. **Laboratorium ukur** — bench recall/precision vs romanisasi MANUSIA (Genius Romanizations),
   keyless (genius.com/api/search tanpa token).

## 2. State mesin per bahasa (recall/precision, bench 2026-12-10)

| Backend di `romanisasi.py` | Metrik | Catatan |
|---|---|---|
| ja: fugashi+POS+Hepburn (tabel sendiri, `_kana_to_hb`) | 0.826 / 0.839 | patokan tertinggi; `_BACAAN_LIRIK` (明日→Ashita) |
| ko: korean-romanizer RR | 0.944 / 0.908 | naik dari 0.842 (perbaikan pasangan bench) |
| zh: jieba+pypinyin, 3 bentuk/run + apostrof | 0.628 / 0.901 | plafon pasangan |
| ru: transliterate ISO9/GOST | 0.851 / 0.795 | |
| hi: aksharamukha IAST + pasca-proses kasual (`_hi_kasual_kata`) | 0.884 / 0.988 | IAST baku DITOLAK (0.207) |
| th: pythainlp RTGS per-kata | 0.551 / 0.559 | segmentasi = kunci |
| my: kamus+tata suku TULIS SENDIRI (`_my_to_roman`) | recall 0.149 vs anyascii 0.040 | kunci: pemisah batas suku · **runner my.py DIHAPUS 2026-12-11** (di luar 15 bahasa kamus; fungsi mesin tetap) |
| lo: peta Lao→Thai + RTGS (`_lo_to_roman`) | 25/31 uji rujukan | bench Genius menunggu data · **runner lo.py DIHAPUS 2026-12-11** (di luar 15 bahasa kamus; fungsi mesin tetap) |
| ar: kosa lirik + ISO233 + ASCII fold (`_ar_ke_ascii`) | 0,353 / 0,526 (naik dari 0,275/0,383) | artikel ال->el · w terpisah · leksikon dialek; sisa gap = vokal restorasi |
| vi/tr: mode `latin` pass-through | 0.948/0.950 · 0.738/0.850 | |

Keputusan mengikat:
- Backend baku hanya dipasang **setelah menang bench** (`bench_tool.py`), bukan karena standar terdengar bagus.
- **LLM keyless DIBUANG** (operator, 2026-12-09) — tak ada panggilan LLM remote; poles on-device (llama.cpp) atau mati.
- Jangan pernah inline balik ke `song-id/lirik.py`; sinkron mirror APK hanya `run.bat sync`.
- `hasil/` tertimpa tiap run — pelajaran hidup di field `pelajaran` tiap file bahasa (`ja.py` dst).

## 3. State kamus (`kamus/` — 3 lapisan selesai, 3 menyusul)

| Lapisan | Status | Isi inti |
|---|---|---|
| `00-karakter/` | ✅ | 60 aksara · 2.247 titik angka/119 blok · P*=855 + S*=8514 · 7 kelas Unicode + 12 jebakan |
| `01-kata/` | ✅ | 21 file · 18.493 baris · Swadesh 206–207 + wordfreq top1000 (16 internasional + jav/sun) |
| `02-kalimat/` | ✅ | 20 file · 825 kalimat · 17 bahasa Tatoeba (CC BY2.0 FR + ID) |
| `03-arti-dan-bukti/` | ⏳ | fase terjemahan pertama — ~~aset utama `bank-kata/`~~ **DIBUANG operator 2026-12-10 (file basi) — jangan dipulihkan** |
| `04-tata-bahasa/` · `05-perluasan-frekuensi/` | ⏳ | skeleton |

Aturan lapisan (identik di README tiap lapisan): MENTAH tanpa terjemahan · sumber+lisensi wajib ·
verifikasi programatik · anti-dobel (data hidup engine tetap di `bank-kata/` & `xx.py`).

## 4. Git state (BELUM commit — menunggu perintah operator)

- `kamus/`: restruktur penuh `00`–`05` + rename `karakter/ → 00-karakter/` + hapus 5 file lokal
  (bug/mak/mui/bew/osi — permintaan operator) + seluruh isi 00/01/02 + `MAPPING.md`
- `hasil/*.json` (9 file) termodifikasi + `bank-kata/vi/_bench_*` untracked (jejak bench)
- Commit terakhir: `e25a2ba feat(kamus): folder induk KARAKTER …`
- Perintah yang dinanti: `git add kamus/ && git commit` (atau suruh asisten)

## 5. Langkah berikutnya (urut)

1. **Commit paket restruktur kamus** (butuh perintah operator).
2. **Buka `03-arti-dan-bukti/`** — padanan arti + jejak sumber; aset: `bank-kata/<kode>/bank.json`
   (1.260 lemma ms370·tl377·tet241·vi272 + 218 frasa) + `daftar_verifikasi.json` (antrean 42 penutur).
3. Baru `04-tata-bahasa/` → `05-perluasan-frekuensi/`.
4. Kandidat perbaikan mesin: **ar** (0.275) & **th** (0.551) — bahan desain: `top_hilang` di `hasil/<kode>.json`.

## 6. Pitfall yang sudah dibayar mahal (jangan diulang)

- Tatoeba API: **`sort=created` wajib** — urutan default = sampah.
- Pasangan bench wajib nyambung (>=1 kata judul / relevansi>=0.75) + match tanpa suffix versi —
  fallback longgar dulu memasangkan lagu salah (hi 0.266→0.465, Gangnam Style 0.344→0.953).
- Ref otomatis `lokal-otomatis` = parity/coverage, BUKAN akurasi — angka akurasi asli = kolom "Recall MANUSIA".
- wordfreq: `th` tak ada → **frekuensi th kini dari TNC** (`pythainlp.corpus.tnc/tnc_freq.txt`, CC0-1.0, 106.122 kata) · `tl→fil` alias sah · fallback asing (`bal→ur`, `plt→fr`) DITOLAK.
- Romanisasi tidak disalin ke kamus (pinyin/Rumi/Jawi = domain `xx.py`); M* hanya dipertahankan bila fonem wajib.

## 7. Peta aset luar (jangan didobel)

| Aset | Peran |
|---|---|
| `Documents/song-id` | pipeline produksi + `run.bat bench/pelajari/test/sync` |
| `songid-mobile/engine/romanisasi.py` | mirror vendor APK (hanya via `run.bat sync`) |
| ~~`bank-kata/`~~ | **DIBUANG operator 2026-12-10 (file basi) — jangan dipulihkan** (dulu: 1.260 lemma + 218 frasa) |
| `kamus-terjemahan/` | engine + `swadesh_wiktionary.json` (CC BY-SA 4.0) |
| `common.py` `bench_tool.py` `run_all.py` | harness ukur (butuh venv song-id) |

Wheel pip: `frasa_romanisasi-1.0.0` (runtime modules saja; bench tidak ikut). Lisensi Apache-2.0.
