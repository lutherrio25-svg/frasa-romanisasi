# Perbaikan bench — 2026-12-10

**STATUS: SELESAI.** Commit kode: `a5840ea` — report ini di-commit terpisah
setelahnya (hash-nya di bawah, bagian "Commit").

Bench = `bench_tool.py` (backend baru vs pipeline) + `run_all.py` (semua bahasa
→ `hasil/ringkasan.md`), dipakai disiplin *"backend hanya dipasang setelah menang
benchmark"*.

---

## 1. Jumlah lagu per bahasa berfluktuatif antar run (vi/ru/th) → CACHE FETCH

**Sebab:** tiap run `common.cari_entri()` + `lirik_dari()` memanggil Genius lagi;
urutan hasil pencarian bergeser → pasangan/lewati berubah → jumlah lagu berubah
walaupun kode tidak diubah.

**Perbaikan (`common.py`):**
- Cache mentah per bahasa di `hasil/cache/<kode>.json` berisi **hit pencarian per
  query** (`per:query` → daftar hit) dan **lirik per URL**. Menyimpan *data*, bukan
  keputusan — jadi perbaikan aturan pairing tetap terukur tiap run.
- Dibuka/ditulis oleh `mulai_bahasa()` / `selesai_bahasa()`; `jalankan()` memanggil
  keduanya (flush tetap terjadi walau exception, `finally`). Tulis atomik
  (`tmp` + `os.replace`) supaya aman saat bench lain jalan paralel.
- Tanpa `siapkan_cache` (pemakai lama: `python hi.py`, kode eksternal) fetch tetap
  jalan langsung seperti sebelumnya — **perilaku lama terpelihara**.
- `hasil/cache/` masuk `.gitignore` (isi = lirik penuh, bisa dibangun ulang dengan
  `--refresh`).

**Flag CLI (kompatibel mundur):**

```
python run_all.py                 # semua bahasa (perilaku lama)
python run_all.py ja zh ko        # argumen posisional (perilaku lama)
python run_all.py --lang hi       # 1 bahasa (iterasi cepat)
python run_all.py --lang hi --lang ko --refresh
python bench_tool.py --lang hi --refresh
```

`--lang` boleh berulang; `--refresh` = paksa fetch ulang (tulis menimpa cache).

## 2. Fetch gagal/parsial senyap → run ditandai INCOMPLETE

**Sebab:** `E._genius_search()` dan `E._genius_page_lyrics()` **menelan exception**
dan mengembalikan `[]`/`""` — jaringan putus terlihat seperti "memang tidak ada
hasil", lagu berkurang tanpa penanda.

**Perbaikan:**
- `_jaringan_ok()` — probe endpoint pencarian Genius (hasil di-cache per run:
  `False` bertahan, `True` kedaluwarsa 30 dtk). Pencarian kosong + probe gagal →
  `GagalJaringan` (dicatat sebagai `fetch_gagal` lalu dilewati seed-nya).
- `_probe_url()` — saat lirik kosong: server tak terjangkau/5xx/403/429 →
  `fetch_gagal`; `404/410` = halaman memang tak ada → bukan kegagalan fetch.
- Kegagalan tidak pernah masuk cache (tidak boleh dipakai ulang sebagai data valid).
- `jalankan()` mengembalikan `fetch_gagal[]` (terikat seed lewat `mulai_seed(q)`),
  `run_all.py` mengubahnya jadi **kolom Status** + banner + bagian detail.

**Bukti** (simulasi: 2 unduhan lirik th dibuat gagal — skrip
`simulasi_fetch_gagal.py`, cache lirik dilumpuhkan, cache asli tidak ditulis):

```
Status data: INCOMPLETE — fetch gagal untuk 1 lagu pada 1 bahasa. Angka baris
INCOMPLETE adalah **PARSIAL, bukan hasil valid** — jalankan ulang setelah
jaringan pulih (atau `python run_all.py --refresh`).

| th | Thailand | Thai | 6 | 6/0 | 0.574 (parsial) | 0.574 (parsial) | 0.593 (parsial) | INCOMPLETE — fetch gagal untuk 1 lagu | … |

## Detail fetch gagal (run tidak lengkap)
- **Thailand** (th): 1 kegagalan fetch
  - `Three Man Down เพลงรัก` — unduh lirik gagal (jaringan putus): https://genius.com/Three-man-down-love-song-lyrics
```

Lagu yang hilang (7 → 6) persis lagu yang fetch-nya gagal, dan angkanya **tidak**
disajikan sebagai hasil valid.

## 3. Ref manusia < 2 → peringatan eksplisit

Kolom baru **Status** di `hasil/ringkasan.md` (kolom lama tidak berubah):

- `⚠ n=1, risiko overfit` — **hi** (1 ref) dan **zh** (1 ref) kini terlihat;
- `⚠ n=0, risiko overfit` — bahasa tanpa ref manusia sama sekuali (Latin/Khmer/Lao/
  dst): recall campurnya self-check, bukan ukuran akurasi;
- `OK` — Ref M ≥ 2 (ja, ko, ru, th, ar, my);
- `INCOMPLETE — fetch gagal untuk N lagu` / `GAGAL — …` bila ada.

## 4. Pasangan salah-pasang → normalisasi lebih kuat

Empat lapis (semua di `common.py`, semua **setelah** tier lama, supaya angka lama
tidak berubah):

1. **Gerbang relevansi KETAT utk query beraksara** (`_relevance_ketat` +
   `_potongan_aksara`): `E._relevance` memakai rasio karakter → judul acak panjang
   yang kebetulan memuat semua huruf query dapat skor 1.0. Bukti: seed ru
   *"Время и Стекло Наше Лето"* salah pasang dengan *"последняя весна демо телефон
   вер 0.1 (LSDPVer.0.1)"* (1.0) → recall campur ru berisi angka palsu.
   Kini **semua potongan kata query** (artist + judul, urutan bebas, spasi diabaikan)
   harus muncul di judul+artis kandidat. Query Latin tetap `E._relevance`
   (perilaku lama persis).
   *Pitfall yang ditemukan & diperbaiki saat implementasi:* `r"[^\w]+"` memotong
   matra Devanagari (kategori Mn) sehingga `तुम` → `त`,`म` dan seluruh potongan
   India hilang — tokenizer kini berbasis kategori Unicode (L/M/N).
2. **Buang kandidat VARIAN** (`_RE_VARIAN`: remix/parodie/mashup/live/cover/demo/
   acoustic/instrumental/karaoke/edit/speed-up/…): bench harus mempasangkan dgn
   rekaman asli. Tanpa ini skor ketat menjadikan
   `PSY - GANGNAM STYLE (강남스타일) PARODIE` kandidat[0] seed Gangnam
   (recall manusia ko 0.944 → 0.016, teruji lalu dibatalkan).
3. **Buang kandidat TERJEMAHAN/bahasa lain** (`_RE_TERJEMAH`: `Përkthim në Shqip`,
   `Auf Deutsch!`, `versione`, `versión`, …) — melengkapi `E._is_translation` yang
   tidak mengenali keduanya; keduanya pernah jadi pasangan salah (ko).
   Setelah filter ini pasangan **Gangnam kini benar** (`강남스타일 (Gangnam Style)`,
   recall 0.953) lewat blok pencarian-kedua.
4. **Tier normalisasi judul** (`_norm_judul`) — setelah tier suffix-versi ff96dd3:
   buang semua grup `()`/`[]`, marker `feat.`/`ft.`, varian (remix/remaster/live/…),
   dash, dan tanda baca dari **kedua sisi** sebelum dibandingkan.

**Bukti tier normalisasi** (`bukti_tier_normalisasi.py`, tier lama = loop ff96dd3):

```
pasangan                                            tier lama  tier baru
Song - Remastered        vs Song [Remastered]       False      True
Cinta - Live             vs Cinta [Live]            False      True
Song [Remix] (Deluxe)    vs Song - Remix            False      True
Song (feat. Artist) - Remastered vs Song            True       True
Lebih Dari Sekedar Teman ft. Raisa vs Lebih… Teman   True       True
Antau-Lau - Live Version vs Antau-Lau               True       True
Song Pt. 1               vs Song Part 1             False      False   ← batas jujur

tercocok: tier lama 3/7 -> tier normalisasi 6/7
```

Tidak ada pasangan yang TURUN; satu-satunya kegagalan bersisa = singkatan
(`Pt.`/`Part`) yang memang tidak diekspansi.

## 5. Flag `--lang` (bonus)

Ada di `run_all.py` **dan** `bench_tool.py`, boleh berulang, bisa digabung
posisional. Default tidak berubah. Teruji: `python run_all.py --lang th` (dipakai
simulasi di atas) dan `python bench_tool.py --lang hi`.

---

## Bukti A — dua run berturut-turut TANPA `--refresh`: diff KOSONG

```bash
python run_all.py   # run A
python run_all.py   # run B
diff -u ringkasan_A.md ringkasan_B.md   # -> exit=0, TIDAK ADA OUTPUT
```

```
=== diff runA runB ===
exit=0
=== diff refresh runA ===
exit=0
```

`hasil/ringkasan.md` **identik byte-per-byte** antara run A, run B, *dan* run
`--refresh` sebelumnya (data jaringan saat refresh terbukti sama). Baris
`Waktu: … · durasi … dtk` dipindah dari `.md` ke `ringkasan.json` — jam selalu
berubah tiap run dan menutupi perubahan nyata. Run hangat kini ±8 dtk (dulu ±245
dtk: seluruh jaringan dibaca dari cache).

## Bukti B — `--refresh` jalan normal

`python run_all.py --refresh` (kode final): exit 0, ±235 dtk, semua fetch sukses,
`Status data: LENGKAP`, cache15 bahasa tertulis ulang, dan hasilnya **identik**
dengan run cache (lihat diff di atas).

## Bukti C — regresi angka (hi/zh/ko/ru)

| Bahasa | Recall MANUSIA sebelum | sesudah | target |
|---|---|---|---|
| hi | 0.884 | **0.884** | 0.884 ✅ |
| zh | 0.628 | **0.628** | 0.628 ✅ |
| ko | 0.944 | **0.944** | 0.944 ✅ |
| ru | 0.851 | **0.851** | 0.851 ✅ |

---

## Angka sebelum → sesudah perubahan pasangan

Data di-cache **sama** di kedua sisi (yang berubah hanya aturan pairing).
`before` = `common.py` tanpa perbaikan pasangan; `after` = kode final.

| Kode | Lagu | Recall campur | Recall MANUSIA | Precision |
|---|---|---|---|---|
| km | 2→2 | 1.0→1.0 | -→- | 1.0→1.0 |
| lo | 1→1 | 1.0→1.0 | -→- | 1.0→1.0 |
| ms | 6→6 | 1.0→1.0 | -→- | 1.0→1.0 |
| tet | 3→3 | 1.0→1.0 | -→- | 1.0→1.0 |
| tl | 6→6 | 1.0→1.0 | -→- | 0.979→0.979 |
| **hi** | 4→4 | 0.971→0.971 | **0.884→0.884** | 0.988→0.988 |
| vi | 4→3 | 0.949→0.964 | -→- | 0.949→0.964 |
| **ko** | 7→6 | 0.952→0.944 | **0.944→0.944** | 0.908→0.893 |
| **zh** | 5→5 | 0.926→0.926 | **0.628→0.628** | 0.901→0.901 |
| **ru** | 4→3 | 0.925→0.901 | **0.851→0.851** | 0.795→0.727 |
| ja | 7→7 | 0.851→0.851 | 0.826→0.826 | 0.839→0.839 |
| tr | 6→6 | 0.738→0.738 | -→- | 0.85→0.85 |
| my | 6→6 | 0.72→0.72 | 0.161→0.161 | 0.714→0.714 |
| th | 7→7 | 0.551→0.551 | 0.551→0.551 | 0.559→0.559 |
| ar | 7→8 | 0.378→0.456 | 0.275→0.275 | 0.383→0.46 |

**Empat angka regresi (hi/zh/ko/ru Recall MANUSIA) TIDAK BERUBAH — tidak ada yang
diturunkan, tidak ada bagian yang di-revert.** Yang berubah hanya:

- **ru 4→3 lagu** — pasangan palsu `Время и Стекло Наше Лето` ↔
  `последняя весна демо телефон вер 0.1` dibuang (itu persis masalah yang dilaporkan);
  seed-nya kini jujur `lewati`. Recall campur turun 0.925→0.901 karena angka 1.0
  palsu itu hilang; precision 0.795→0.727 (rata-rata sisa 3 pasangan benar).
- **ko 7→6 lagu** — pasangan `BTS Dynamite` ↔ `BTS - Dynamite (Përkthim në Shqip)`
  (lirik terjemahan Albania, ref-otomatis 1.0 palsu) dibuang; seed kini `lewati`.
  Recall campur 0.952→0.944 = hilangnya 1.0 palsu itu (0.944 = rata-rata 6 ref
  manusia murni). Pasangan **Gangnam justru membaik**: 0.344/0.016 (varian) →
  **0.953** (`강남스타일 (Gangnam Style)`).
- **vi 4→3 lagu** — dua pasangan salah dibuang/diganti:
  `Sơn Tùng M-TP Lạc Trôi` ↔ `Remember Me` → kini **`Lạc Trôi`** (benar);
  `Mỹ Linh Tóc Nâu` ↔ `Tóc Ngắn Ngắn` (remake "Tóc Ngắn", bukan "Tóc Nâu") →
  kini `lewati`. Recall campur justru naik 0.949→0.964.
- **ar 7→8 lagu** — `ماهر زين إن شاء الله` ↔ `Insha Allah - إن شاء الله` kini
  terpasang (sebelumnya `lewati`); recall manusia ar tetap 0.275.

---

## Kompatibilitas (agent lain sedang jalan paralel)

- `python run_all.py [kode…]` dan `python bench_tool.py [kode…]` **tidak berubah**;
  `--lang`/`--refresh` bersifat tambahan.
- Tidak ada file `xx.py` (bahasa) yang disentuh; tidak ada `song-id`, EXE/APK, atau
  build yang disentuh.
- Cache ditulis atomik per bahasa; bench paralel tidak saling menimpa isi.
- `hasil/cache/` di-gitignore — lirik penuh tidak ikut ter-commit.
- `ruff check` = **16 temuan, sama persis dengan baseline HEAD** (tidak menambah
  utang lint); `py_compile` bersih.

## Commit

- Kode + `hasil/ringkasan.md` + `hasil/ringkasan.json`: **`a5840ea`**
  `fix(bench): cache fetch reproduktif + INCOMPLETE jujur + pasangan lebih ketat`
- Report ini: commit terpisah (lihat `git log` setelahnya).

File yang disentuh: `common.py`, `run_all.py`, `bench_tool.py`, `.gitignore`,
`hasil/ringkasan.md`, `hasil/ringkasan.json`, `hasil/perbaikan-bench-2026-12-10.md`.
