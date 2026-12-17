# FRASA — Kamus utama romanisasi lokal + terjemahan + bench per bahasa

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| mesin romanisasi & terjemahan · 11 runner bahasa · bank kamus 00–07 · laboratorium · hasil | bank 172.436 baris [142.373 berarti] 14 bahasa · label 382.951 · POS 1.636.583 | aktif · gerbang `alat/uji_tahap7.py` + `alat/uji_e2e.py` hijau |

**Sumber / bukti:** tabel **Sumber data** di bawah [lisensi per sumber] · provenans per lapisan di `kamus/`

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

## Struktur

```
run_all.py            entry utama (12 bahasa)
mesin/                inti mesin: romanisasi.py · terjemahan.py · common.py
runner/               11 runner bahasa (ja ko zh ru th vi tl km lo my tet)
alat/                 alat ukur: uji_e2e.py · uji_terjemahan.py · bench_tool.py
laboratorium/         skrip bangun data + korpus + model (ibm1/frasa/statistik) + sumber
kamus/                data kamus 00-07 (sistem catatan; HANDOFF/MAPPING lokal)
hasil/                output bench & laporan
```

Repo ini punya **tiga peran** (semua offline, tanpa LLM di runtime):

1. **`mesin/romanisasi.py` — MESIN ROMANISASI LOKAL (kamus utama).**
   Dipanggil `song-id/lirik.py` (path repo ini didahulukan di `sys.path`);
   mirror mobile memakai salinan vendor `engine/romanisasi.py` untuk APK.
   Isi: pipeline Jepang (fugashi+POS+Hepburn), Tionghoa (jieba+pypinyin
   per-kata), backend per-aksara baku (ko RR / ru ISO9 / th RTGS per-kata /
   ar ISO233+kosa dialek+ASCII) + `_romanize_local`. Offline-capable;
   **online-enhanced** (arah operator 2026-12-11: mesin online utk fungsi
   maksimal — resolver Wiktionary/MyMemory utk kata tak dikenal, hasil
   di-cache permanen ke kamus; tanpa jaringan tetap berfungsi).
2. **`mesin/terjemahan.py` — MESIN TERJEMAHAN tanpa LLM (rute bank kata).**
   Kaskade keyakinan: label jenis → frasa → POS (Kiwi utk ko) → negasi →
   kurasi POS-cocok → kandidat POS-cocok → kandidat-1 → romanisasi (tak
   pernah mengarang) + reorder S-O-V/V-S-O. Bench: 834 pasangan ber-ID 8 bahasa
   (`alat/uji_terjemahan.py`) — recall 0,496 / precision 0,483 / bigram 0,148 [2026-12-17, gelombang A2-E2 siklus-2].
3. **`kamus/` + laboratorium ukur** — bank 172.436 baris [142.373 berarti] 14 bahasa + inventaris 4.459.192 kata
   (Arti 142.373 sah + 1.914.092 kandidat terkelola; inventaris penuh di 05/) +
   label jenis 382.951 + POS 1.636.583 rekaman; bench romanisasi vs **romanisasi buatan
   manusia** (Genius Romanizations) per bahasa.

## Fitur mesin & sakelar env

| Fitur mesin | Lokasi | Sakelar env | Default |
|---|---|---|---|
| Lematisasi 15 bahasa (lemma + `prefix_id`/`suffix_id` Indonesia; library opsional + aturan murni) | `mesin/lemmatizer.py` | — (aktif di titik OOV) | ON |
| Chunk reordering ja/ko/my → id (partikel → preposisi · D-M balik · K-Waktu + S-P-O-K) | `mesin/terjemahan.py` | — | ON |
| Lookup frasa-unit 2–3 token (sumber cadangan run-lookup multi-kata) | `mesin/terjemahan.py` | — | ON |
| WSD kolokasi (jendela ±2 token, PMI) | `mesin/terjemahan.py` | `FRASA_WSD=1` | **OFF** |
| Indeks kosakata O(1) (`_kosakata_indeks` — cek OOV tanpa pindai linear) | `mesin/terjemahan.py` | — | ON |
| uroman (romanisasi seragam) | `mesin/romanisasi.py` | `FRASA_UROMAN=1` | **OFF** |
| Tokeniser fugashi/kiwipiepy (segmentasi ja/ko) | `mesin/romanisasi.py` | `FRASA_TOKENISER=0` mematikan | ON |
| Mode bench offline (tanpa resolver daring) | `mesin/terjemahan.py` | `TERJEMAH_ONLINE=0` | ON (daring) |

Uji asap lematisasi: `python mesin/lemmatizer.py` (15 kasus + 5 regresi).

## Bahasa (11 runner · 12 bahasa — 8 bahasa berbank terjemahan [termasuk ms, tanpa runner] + 4 romanisasi Asia Tenggara)

> Lingkup operator 2026-12-12: **semua bahasa Asia Tenggara masuk, kecuali
> Jawa & Sunda** (km/lo/my/tet dikembalikan; fr/de/hi/tr dibuang permanen).
> 2026-12-12: **bank kata km/lo/my/tet dibangun** (tet 192 Swadesh kurasi ·
> km 816 · my 915 · lo 171 dari kecocokan glosa Wiktionary + segmentasi kamus
> utk aksara tanpa spasi) — kandidat penuh PERLU VERIFIKASI di 03/mesin.

| File | Bahasa | Backend baku (terpasang) | Recall / Precision (bench romanisasi) |
|---|---|---|---|
| `runner/ja.py` | Jepang | fugashi+POS+Hepburn (patokan tertinggi) | **0.826 / 0.839** (7 lagu) |
| `runner/ko.py` | Korea (Hangul) | korean-romanizer RR (0.695→0.730) | **0.944 / 0.908** (7 lagu) |
| `runner/zh.py` | Tionghoa | jieba+pypinyin,3 bentuk/run + apostrof | **0.628 / 0.901** (5 lagu; plafon pasangan) |
| `runner/ru.py` | Rusia (Cyrillic) | iuliia BGN/PCGN (menang bench 0,564 vs 0,479) | **0.851 / 0.795** (4 lagu) |
| `runner/th.py` | Thailand | pythainlp RTGS per-kata (0.119→0.557) | **0,558 / 0,567** (7 lagu) |
| `runner/vi.py` | Vietnam (Latin) | mode `latin` — **diakritik dipertahankan utuh** | **0.948 / 0.950** (5 lagu) |
| `runner/tl.py` | Tagalog (Latin) | mode `latin` | **1.000 / 0.979** (6 lagu) |
| — (tanpa file runner — Latin pass-through) | Melayu (Latin) | mode `latin` — identik | — (Latin utuh) |
| `runner/my.py` | Myanmar/Birma | kamus+tata suku tulis-sendiri (`_my_to_roman`) | **0,720 / 0,714** (6 lagu; 2 ref manusia) |
| `runner/km.py` | Khmer/Kamboja | anyascii (ISC) | 1,000 / 1,000* (2 lagu) |
| `runner/lo.py` | Laos | peta huruf → Thai + RTGS (`_lo_to_roman`) | 1,000 / 1,000* (1 lagu) |
| `runner/tet.py` | Tetum (Timor-Leste) | mode `latin`/transliterasi | 1,000 / 1,000* (3 lagu) |

\*) km/lo/tet = ref **lokal-otomatis** (coverage, BUKAN akurasi) — bench akurasi
menunggu data romanisasi manusia. Terjemahan km/lo/my/tet belum berbank
(fallback romanisasi) — bank menyusul bila data masuk.

Backend per-aksara hanya dipasang **setelah menang benchmark vs manusia**
(`alat/bench_tool.py`) — bukan karena standarnya terdengar bagus.

## Pelajaran (`pelajaran` di tiap file bahasa)

Setiap `xx.py` memuat field `pelajaran` berisi angka bench per bahasa.
`romanisasi.py` ini murni kamus/aturan, tanpa jaringan, tanpa model.
Aturan bacaan lagu menang atas kamus juga tercatat di sini:
`_BACAAN_LIRIK` (明日 → *Ashita*, bukan *Asu*).

## Sumber & tools

**Sumber data — semua keyless (tanpa API key, tanpa layanan berbayar):**

| Sumber | Dipakai untuk | Lisensi |
|---|---|---|
| **Genius** — `genius.com/api/search` (tanpa token) + halaman lagu publik | pasangan **lirik asli** + **romanisasi manusia** `(Romanized)` = patokan bench; filter terjemahan/cover/varian ikut berlaku | konten publik (dikutip sebagai rujukan ukur) |
| **Wiktionary** via [kaikki.org](https://kaikki.org) raw-wiktextract | kandidat padanan Indonesia (hub EN→X, sense-aligned) · gloss EN · **POS** 1,2jt rekaman · daftar **Swadesh** 207 konsep | CC BY-SA 4.0 |
| **Tatoeba** bulk export | kalimat ber-ID (padanan-kalimat-tatoeba.md) + **kunci jawaban bench terjemahan** (834 pasangan IND) | CC BY 2.0 FR |
| **wordfreq 3.1.1** | frekuensi 8 bahasa → urutan bank `Frek` (Tier 1/2/3) | Apache-2.0 |
| **TNC** (Thai National Corpus, via PyThaiNLP) | frekuensi Thai (wordfreq tak punya `th`) — 106.122 kata | CC0-1.0 |
| **UCD 18.0.0** (Unicode) | `kamus/00-karakter/`: 7 kelas karakter, 2.247 titik angka, P\*/S\*, 12 jebakan | Unicode License |
| **CLDR** | 77 set digit lokal + pemformatan angka lokal | Unicode License |
| **Sensus AS 2010** (publik) | 162.254 marga → label `nama` | domain publik |
| **GeoNames** | 352.290 kota + wilayah + negara → label `toponim` | CC BY 4.0 |
| **KBBI** (Daring) | koreksi ejaan Indonesia (mis. `pensel→pensil`) — rujukan manual | — |
| **korpus nama PyThaiNLP** | label `nama` bahasa Thai | Apache-2.0 |

Provenans per lapisan (lebih rinci + tautan): `kamus/00-karakter/`, `kamus/07-terverifikasi/sumber-kata.md`,
`kamus/02-kalimat/sumber-kalimat.md`, `kamus/03-arti-dan-bukti/sumber-arti.md`,
`kamus/04-tata-bahasa/sumber-tata-bahasa.md`.

**Sumber daring saat runtime** (keyless): Wiktionary API (padanan + definisi) ·
MyMemory MT (fallback) — semuanya di-cache otomatis; daftar sumber tetap
mengikuti tabel lisensi di atas.

**Lisensi proyek: Apache License 2.0** (`LICENSE`) — data pihak lain tetap tunduk
pada lisensi masing-masing (CC BY-SA 4.0 Wiktionary, CC BY 2.0 FR Tatoeba,
CC BY 4.0 GeoNames, dst. pada tabel di atas); atribusi wajib saat redistribusi.

**Tools (skrip di repo ini):**

| File | Peran |
|---|---|
| `romanisasi.py` | **kamus utama** — mesin romanisasi lokal (dipanggil `song-id/lirik.py`) |
| `terjemahan.py` | **mesin terjemahan** tanpa LLM — rute bank kata (label/frasa/POS/kaskade) |
| `alat/uji_terjemahan.py` | bench terjemahan vs 834 pasangan Tatoeba ber-ID |
| `common.py` | harness ukur: cari entri Genius → ambil lirik → metrik recall/precision (lewat `_bersih_akhir` supaya paritas alur produksi) |
| `bench_tool.py` | benchmark backend per-aksara baru vs pipeline sekarang (ko/ru/th/ar/hi) |
| `run_all.py` | jalankan bench semua/sebagian bahasa → `hasil/` |
| `runner/ja.py … runner/tet.py` | seed lagu + catatan + field `pelajaran` per bahasa (11 runner) |
| `uji_e2e.py` | **uji menyeluruh repo** (kompilasi · mesin · integritas bank · alat · kredensial) — satu perintah |
| `kamus/` | bank kata + label + POS + dokumen lapisan 00–07 |
| `laboratorium/` | alat kelola bank: `perawatan/perbarui_bank.py` (pipeline mutu ambang >80%), `bangun/regen_rom.py`, `bangun/isi_arti.py`, `uji/bench_kamus.py` |
| `hasil/` | keluaran ukur (`ringkasan.json`, `<kode>.json`, `bench-kamus/`) — **tertimpa tiap run** |

**Library Python:** `fugashi`+Unidic, `pykakasi`, `pypinyin`, `jieba`,
`anyascii`, `korean-romanizer`, `kiwipiepy` (Korea), `pymorphy3` (Rusia),
`transliterate`, `pythainlp`, `aksharamukha` — semuanya lokal/offline saat runtime.

**Terkait:** `Documents/song-id` (pipeline produksi + `run.bat bench`) ·
mirror `songid-mobile/engine/romanisasi.py` (salinan vendor untuk APK).

## Cara pakai

```bash
cd Documents\frasa
python run_all.py              # semua bahasa -> hasil/
python run_all.py ja zh        # sebagian
python run_all.py ja           # satu bahasa saja
```

**Perintah inti:**

```bash
# 1) impor mesin sebagai modul
python -c "from mesin import romanize, translate; print(romanize('プロバシ')); print(translate('saya makan nasi', 'id', 'ms'))"

# 2) bench terjemahan offline (834 pasangan Tatoeba ber-ID)
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py

# 3) semua gerbang uji (tahap 1-7 + konsistensi turunan)
python alat/uji_semua_tahap.py
```

Dari song-id (hub): `run.bat bench` (ukur ulang) dan `run.bat pelajari`
(analisis gaya romanisasi manusia — jaringan).

Butuh `Documents\song-id` (dipakai `common.py` untuk menarik lirik pasangan
asli + romanisasi manusia) + library di song-id (fugashi, pypinyin, jieba,
anyascii, pykakasi).

## Metrik

- **Pasangan ketat (2026-12-09)**: original benchmark wajib nyambung (>=1 kata judul / relevansi>=0.75) — fallback >=0.5 dulu memasangkan lagu salah [hi 0.266→0.465 setelah diperbaiki].

- **Pasangan tanpa suffix versi (2026-12-10)**: judul dicocokkan juga tanpa `(Diplo Remix)`/`(Twin Version)` dst, ada pencarian original KEDUA memakai judul roman; bukti Gangnam Style 0.344→0.953 · Cupid 0.453→0.868 · ko 0.842→0.944 — perbaikan **data bench**, bukan aturan romanisasi.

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
  (keluaran — **tertimpa tiap run**; pelajaran yang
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
from frasa import romanize, translate   # mesin utama (romanisasi lokal, tanpa jaringan)
from frasa.common import jalankan       # helper benchmark per bahasa
# runner per bahasa (runner/ja.py …) hanya di repo — tidak ikut wheel
```

Dependensi wajib: `iuliia` + `anyascii` (fallback semua aksara); pustaka lain (`fugashi`, `jieba`,
`pykakasi`, …) di-import lazy oleh konsumen (song-id / APK).
Build sendiri: `pip wheel . -w dist --no-deps`.

## Lisensi

**Apache License 2.0** — lihat [`LICENSE`](LICENSE). ©2026 STAR Corps Bks.


## Pemakaian sebagai modul (API ala anyascii)

```bash
pip install -e .            # dari clone repo ini
pip install -e ".[ja,zh]"  # + pustaka backend per bahasa (opsional, lazy)
```

```python
from frasa import romanize, translate

romanize("프라이버시", "ko")        # → "peuraibeosi"   [sadar bahasa, bukan per-karakter]
romanize("привет", "ru")           # → "privet"
romanize("プロバシ")               # → "pu ro bashi"  [deteksi skrip otomatis; moda mirip anyascii]
translate("saya makan nasi", "ms") # → "aku makan nasi"  [butuh data kamus]
```

Bedanya dengan [anyascii](https://github.com/anyascii/anyascii): anyascii =
transliterasi **per-karakter** (tabel Unicode, tanpa bahasa, semua skrip);
frasa = pembacaan **sadar-bahasa** (kanji→kana, pinyin, RTGS, iuliia) +
terjemahan rute bank kata. Romanisasi berdiri sendiri tanpa data (tabel
tertanam + pustaka opsional di-import lazy).

**Data tidak ikut wheel — dan tidak perlu disiapkan manual.** Urutan resolusi:
`FRASA_DATA` (folder checkout) → repo lokal → **cache + tarik malas dari
GitHub**. Cukup:

```python
from frasa import translate
translate("saya makan nasi", "ms")   # → "aku makan nasi"
# panggilan pertama menarik file bahasa 'ms' + data bersama dari GitHub
# ke %LOCALAPPDATA%/frasa/data [atau ~/.cache/frasa/data]; berikutnya offline
```

File yang ditarik = hanya yang dibutuhkan bahasa itu (manifest:
`mesin/manifest_data.json`, dibangun `perawatan/bangun_manifest_data.py`).
Repo tetap sumber kebenaran data di GitHub; modul di mana pun tinggal
`pip install` + import. Override: `FRASA_DATA_CACHE` menentukan lokasi cache.

> Dihitung dari disk 2026-12-17


**Builder** — `laboratorium/bangun/bangun_01_semua.py [bank] · perawatan/perbarui_bank.py [mutu]`

**Gerbang** — `python alat/uji_tahap7.py` + `python alat/uji_e2e.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Riwayat pembaruan dokumen 2026-12-17 [tahap 1-7]
> Siklus gelombang A-E dihentikan sementara atas permintaan operator [bench terakhir 0,496/0,483/0,148].
- **Tahap 1** — sinkronisasi angka README dengan disk (bank 172.436 · label 382.951 · POS 1.636.583 · inventaris 4.459.192).
- **Tahap 2** — rapikan struktur & narasi 20 README, tautan silang antar file dibenarkan.
- **Tahap 3** — verifikasi silang antar README: 5 inkonsisten klaim ditemukan & diperbaiki.
- **Tahap 4** — dokumentasi kemampuan mesin & cara pakai di 20 README (fitur, sakelar env, perintah inti).
- **Tahap 5** — daftar file README akurat vs disk [+234 entri · -0 entri].
- **Tahap 6** — contoh & perintah README diuji nyata [7 contoh diperbaiki].
- **Tahap 7** — verifikasi final: 41 perbaikan minor (tabel pecah, klaim gelombang O "+172422"→"+341", ambang T2 ≤50.000, hasil gerbang basi 4/4→3/4 & 24/24→27/27, kata terpotong), tautan 0 mati, `blocks_tmp.json` dibersihkan, matriks `uji_tahap1..7` + `uji_e2e` **GAGAL: 0**.

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `.gitignore` | 1,0 KB |
| `HANDOFF.md` | 1,6 KB |
| `LICENSE` | 11,1 KB |
| `pyproject.toml` | 1,6 KB |
