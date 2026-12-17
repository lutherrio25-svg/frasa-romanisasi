# Karakter · Huruf (fondasi paling dasar)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| inventaris huruf/aksara + keputusan standar romanisasi per bahasa | L\* 158.172 + M\* 2.580 titik · 60 aksara unik · 53 kelompok Latin | inventaris & keputusan standar selesai · kode tetap di backend `mesin/` |

**Sumber / bukti:** Unicode UCD · ISO/IEC 10646 · standar romanisasi per bahasa [tabel di bawah]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

**Pertanyaan: huruf/aksara apa yang dipakai, dan bagaimana bentuk tulis yang benar?**

Urutan kamus dimulai DI SINI — tidak ada kata tanpa huruf.

## Isi
- **Inventaris huruf/aksara per bahasa**: Latin (A–Z + diakritik), Hanzi,
  Kana/Kanji, Hangul, Cyrillic, Devanagari, Arab, Thai, Myanmar, Khmer, Lao.
- **Normalisasi bentuk tulis**: NFKC, tradisional↔sederhana (zh), diakritik
  vietnam, ligatur — rapikan SEBELUM masuk lapisan1 (kata).
- **Standar romanisasi sebagai "ejaan baku" aksara** (dipindah dari lapisan
  ejaan-baku lama): Hepburn (ja), Revised Romanization (ko), pinyin tanpa
  nada (zh), ISO233/ALA-LC (ar, hi), RTGS (th).
- **Ejaan baku sisi Indonesia (KBBI)**: `pensel→pensil`, `nafas→napas` —
  diterapkan di lapisan3 saat menyimpan arti (menyusul) (contoh koreksi bench
  2026-12-10; bank lama sudah dibuang).

## Aturan
- Setiap bahasa yang masuk wajib punya keputusan "huruf + normalisasi +
  standar romanisasi" dulu, baru boleh kumpul kata (lapisan1).
- Romanisasi aksara = urusan backend di `../xx.py` (frasa); lapisan ini
  mencatat KEPUTUSAN standarnya (yang dipakai + mengapa), bukan mengulang kode.

## Isi folder (inventaris dunia — selesai 2026-12-10)

> **Daftar lengkap per blok** (scan UCD 18.0.0): [`daftar-lengkap-huruf.md`](daftar-lengkap-huruf.md)
> — L\* 158.172 + M\* 2.580 titik, keluaran parser.

**Rekap dunia (angka = isi file, anti-dobel)**: Latin = **53 kelompok** bahasa/negara per 5 kawasan · non-Latin = **59 aksara unik** per 7 tipologi → **total 60 aksara unik terdokumentasi** (dari ±160+ aksara Unicode — inventaris mencakup yang utama; aturan hitung: Jepang/Tibet/Arab dihitung 1×, reklasifikasi tipologis dicatat).

## Batas kelas (WAJIB dibaca sebelum isi `00-karakter/simbol`)
Banyak karakter berbatasan huruf↔simbol↔angka (`₫` vs `đ`, `&`, `µ`, `Ⅰ`, `Rp`…) —
aturan arbiter + daftar jebakan: [`batas-kelas-karakter.md`](../batas-kelas-karakter.md).

## Status
- Latin (ms/tl/tet/vi/tr): beres — alfabet Latin + normalisasi KBBI.
- Non-Latin (ja/ko/zh/hi/ar/th/my/km/lo/ru): standar sudah terpasang di
  backend frasa masing-masing (Hepburn/RR/pinyin/ISO233/RTGS/…) — dicatat
  di sini saat babak non-Latin dimulai.

---

## File inventaris (DATAR — tanpa subfolder)

| File | Kelompok | Isi |
|---|---|---|
| [`huruf-universal.md`](huruf-universal.md) | Latin | Inventaris blok Unicode + peta 5 bahasa kita + aturan normalisasi + **sitasi** |
| [`dunia-latinal.md`](dunia-latinal.md) | Latin | Huruf Latin **seluruh dunia** per kawasan (53 kelompok: Eropa 23·Amerika 8·Afrika 8·Oseania 5·Asia 9) + ortografi resmi per negara |
| [`asia.md`](asia.md) | Non-Latin | Asia per **tipologi**: logografis · syllabary · featural · abjad · **abugida (21)** · campuran |
| [`dunia-lainnya.md`](dunia-lainnya.md) | Non-Latin | Luar Asia per tipologi: Kiril/Yunani/Georgia/Armenia · Ibrani/Syriak/Thaana · Ethiopik · Cherokee/Syllabics · kuneiform/hieroglif · Afrika modern · alfabet khusus |

> Catatan: folder `latin/` & `non-latin/` **dihapus atas permintaan operator**
> (2026-12-10) — semua file kini datar di folder ini.

---

## Sumber (ringkas)
- **The Unicode Standard** (unicode.org/Public/UCD/latest) — daftar huruf & kode
- **ISO/IEC10646** — padanan internasional
- **KBBI** — ejaan baku sisi Indonesia (`pensel→pensil`)
- **TDK** (tr) · **Quoc ngu** (vi) — otoritas ortografi nasional
- Lisensi: Unicode = bebas; KBBI/TDK = sitasi, jangan salin isi kamus

## Status
- ✅ Inventaris + aturan normalisasi: selesai (2026-12-10)
- ✅ Pemakaian nyata per bahasa hidup di bank `../../07-terverifikasi/` (lapisan 1)

---

## Kelompok NON-LATIN — rekap, standar, normalisasi

Inventaris aksara + **keputusan standar romanisasi** per bahasa. Lapisan ini
mencatat *keputusan* (aksara apa, standar apa, normalisasi apa) — KODE
romanisasinya tetap di backend `../../<kode>.py` (frasa), jangan didobel.

## File inventaris dunia (2026-12-10)
| File | Cakupan |
|---|---|
| [`asia.md`](asia.md) | Asia per TIPE: logografis · syllabary · featural · abjad · **abugida (21)** · campuran |
| [`dunia-lainnya.md`](dunia-lainnya.md) | Luar Asia per TIPE: Kiril/Yunani/Georgia/Armenia · Ibrani/Syriak/Thaana · Ethiopik/Limbu · Cherokee/Syllabics · kuneiform/hieroglif · Afrika modern · alfabet khusus |

## Rekap per tipologi — aksara UNIK (anti-dobel; angka = isi file)

| Tipologi | Jumlah | Isi ringkas |
|---|---|---|
| Alfabet sejati | **17** | Kiril, Yunani, Georgia, Armenia +8 Afrika modern + Runic +4 alfabet khusus (Pahawh/Deseret/Osage/Shavian) |
| Alfabet featural | **1** | Hangul — *Pahawh dikeluarkan (ScriptSource: alfabet)* |
| Abjad | **5** | Arab, Ibrani, Syriak, Thaana, Samaritan |
| Abugida | **23** | 21 Asia + Ethiopik + Limbu |
| Syllabary | **6** | Kana, Yi, Cherokee, Syllabics Kanada, Vai, Kiprok |
| Logografis | **5** | Kuneiform, Hieroglif, Maya, Aztek, Linear A/B |
| Campuran | **2** | Jepang, Urdu |
| **Σ non-Latin** | **59** | |

### Aturan anti-dobel (angka = pengelompokan)
- **Jepang 1×** di `campuran` (kemunculan di logografis/syllabary = rincian).
- **Tibet 1×** (kembar di `asia.md` + `dunia-lainnya.md`; primernya Asia).
- **Arab 1×** di `abjad` (varian Maghreb di file luar = catatan, bukan aksara baru).
- Reklasifikasi jujur: Runic & alfabet khusus = tipologi **alfabet**; Bamum = *dahulu syllabary*.
- Angka Unicode (±154.998 karakter / ±160+ aksara) **dipisah** dari angka inventaris (dunia terdokumentasi = **60 aksara unik**; Latin = 1 + non-Latin = 59).


## Inventaris aksara & standar romanisasi (10 bahasa)

| Bahasa | Aksara (blok Unicode) | Contoh | Standar romanisasi (KEPUTUSAN) | Sitasi standar |
|---|---|---|---|---|
| **ja** Jepang | Hiragana/Katakana (U+3040–U+30FF) + Kanji (CJK U+4E00–) | あア 水 | **Hepburn** (bacaan lewat fugashi+POS — kanji multi-bacaan dibedakan konteks) | Hepburn; bacaan sastra vs populer dicatat di `ja.py` |
| **ko** Korea | Hangul (U+1100–U+11FF + U+AC00–U+D7AF) | 가 한 | **Revised Romanization (RR)** resmi | NIKL (National Institute of Korean Language), RR2000 |
| **zh** Tionghoa | Hanzi Sederhana & Tradisional (U+4E00–U+9FFF) | 水 你 | **Pinyin tanpa nada** + apostrof suku kata (`qin'ai`) — nada dibuang sesuai gaya manusia | GB/T16159-2010 (pinyin); ortografi pinyin |
| **hi** Hindi | Devanagari (U+0900–U+097F) | अ इ श | **IAST + pasca-proses gaya polos** (schwa, `meṃ→mein`, `c→ch`, `v→w`) — teruji bench 2026-12-10 (0,465→0,884) | ISO15919 / IAST (Sanskrit); koreksi gaya = kurasi kita |
| **ar** Arab | Abjad Arab (U+0600–U+06FF) + modifier | ا ب ش | **ISO233** (aksharamukha) + gap gaya dialek dicatat (belum ada backend `el` — babak sendiri) | ISO233:1998 / ISO15919 |
| **th** Thailand | Thai (U+0E00–U+0E7F) | ก ข | **RTGS** (per-kata) | Royal Thai General System of Transcription (Royal Society Thailand) |
| **my** Birma | Myanmar (U+1000–U+109F) | က စ | Backend tulis-sendiri (menang bench 0,040→0,161) — standar dipilih & dicatat di `my.py` | — (tak ada standar internasional tunggal; kandidat MLC/WHV) |
| **km** Khmer | Khmer (U+1780–U+17FF) | ក ខ | **anyascii (ISC)** sementara — pasangan romanisasi Genius =0, menunggu data | Unicode; tanpa standar romanisasi resmi |
| **lo** Lao | Lao (U+0E80–U+0EFF) | ກ ຂ | Lao→Thai lalu **RTGS/pythainlp** (menang rujukan 25/31 vs anyascii 13/31) | Unicode; RTGS Thailand sebagai acuan |
| **ru** Rusia | Cyrillic (U+0400–U+04FF) | А Б Я | **ISO9 / GOST** (transliterate — menang bench 0,764→0,851) | ISO9:1995 / GOST7.79-2000 |

## Normalisasi non-Latin (karakter·huruf)
1. **NFC** untuk penyimpanan; **NFD** untuk analisis diakritik (mis. Hindi).
2. Hanzi: normalisasi **tradisional↔sederhana** (canggung bila campur —
   catat bentuk asli di entri).
3. Kanji/ideograf: bacaan bergantung POS → jangan pernah romanisasi
   karakter lepas tanpa konteks (pelajaran: anyascii/uroman membaca kanji
   Jepang sebagai pinyin Tiongkok — hanya unihandecode(ja) benar).
4. Tone (zh): buang tanda nada saat simpan (gaya manusia `qin'ai`).

## Sumber (sitasi)
- **Unicode Standard** (unicode.org/Public/UCD/latest) — blok aksara
- **ISO/IEC10646** — padanan internasional
- Standar romanisasi: ISO15919 (Indik/Arab), ISO233 (Arab), ISO9/GOST
  (Cyrillic), RR NIKL (Korea), RTGS Royal Society (Thailand), pinyin GB/T
  (Tiongkok), Hepburn (Jepang)
- Data backend: pustaka open (fugashi MIT, pykakasi MIT, pypinyin MIT,
  korean-romanizer, aksharamukha, anyascii ISC, transliterate) — lihat
  lisensi per pustaka di `../../README.md`

## Status
- ✅ Keputusan standar tercatat untuk 10 bahasa
- ⏳ Inventaris karakter detail per blok = sumber Unicode (tautan di atas)
- ⏳ Gap gaya (`ar` dialek, `km/lo` menunggu data bench) = pekerjaan
  lapisan lanjut, dicatat di `pelajaran` masing-masing backend


**Builder** — `(scan UCD 18.0.0 + CLDR — panen manual, tanpa skrip bangun di repo)`
**Gerbang** — `python alat/uji_tahap1.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `romanisasi-baku.md` | 4,3 KB |
