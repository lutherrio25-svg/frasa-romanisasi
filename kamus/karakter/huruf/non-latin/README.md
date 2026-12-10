# Lapisan0 · Kelompok NON-LATIN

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
| Abugida | **23** |21 Asia + Ethiopik + Limbu |
| Syllabary | **6** | Kana, Yi, Cherokee, Syllabics Kanada, Vai, Kiprok |
| Logografis | **5** | Kuneiform, Hieroglif, Maya, Aztek, Linear A/B |
| Campuran | **2** | Jepang, Urdu |
| **Σ non-Latin** | **59** | |

### Aturan anti-dobel (angka = pengelompokan)
- **Jepang1×** di `campuran` (kemunculan di logografis/syllabary = rincian).
- **Tibet1×** (kembar di `asia.md` + `dunia-lainnya.md`; primernya Asia).
- **Arab1×** di `abjad` (varian Maghreb di file luar = catatan, bukan aksara baru).
- Reklasifikasi jujur: Runic & alfabet khusus = tipologi **alfabet**; Bamum = *dahulu syllabary*.
- Angka Unicode (±154.998 karakter / ±160+ aksara) **dipisah** dari angka inventaris (dunia terdokumentasi = **60 aksara unik**; Latin =1 + non-Latin =59).


## Inventaris aksara & standar romanisasi (10 bahasa)

| Bahasa | Aksara (blok Unicode) | Contoh | Standar romanisasi (KEPUTUSAN) | Sitasi standar |
|---|---|---|---|---|
| **ja** Jepang | Hiragana/Katakana (U+3040–U+30FF) + Kanji (CJK U+4E00–) | あア 水 | **Hepburn** (bacaan lewat fugashi+POS — kanji multi-bacaan dibedakan konteks) | Hepburn; bacaan sastra vs populer dicatat di `ja.py` |
| **ko** Korea | Hangul (U+1100–U+11FF + U+AC00–U+D7AF) | 가 한 | **Revised Romanization (RR)** resmi | NIKL (National Institute of Korean Language), RR2000 |
| **zh** Tionghoa | Hanzi Sederhana & Tradisional (U+4E00–U+9FFF) | 水 你 | **Pinyin tanpa nada** + apostrof suku kata (`qin'ai`) — nada dibuang sesuai gaya manusia | GB/T16159-2010 (pinyin); ortografi pinyin |
| **hi** Hindi | Devanagari (U+0900–U+097F) | अ इ श | **IAST + pasca-proses gaya polos** (schwa, `meṃ→mein`, `c→ch`, `v→w`) — teruji bench2026-12-10 (0,465→0,884) | ISO15919 / IAST (Sanskrit); koreksi gaya = kurasi kita |
| **ar** Arab | Abjad Arab (U+0600–U+06FF) + modifier | ا ب ش | **ISO233** (aksharamukha) + gap gaya dialek dicatat (belum ada backend `el` — babak sendiri) | ISO233:1998 / ISO15919 |
| **th** Thailand | Thai (U+0E00–U+0E7F) | ก ข | **RTGS** (per-kata) | Royal Thai General System of Transcription (Royal Society Thailand) |
| **my** Birma | Myanmar (U+1000–U+109F) | က စ | Backend tulis-sendiri (menang bench0,040→0,161) — standar dipilih & dicatat di `my.py` | — (tak ada standar internasional tunggal; kandidat MLC/WHV) |
| **km** Khmer | Khmer (U+1780–U+17FF) | ក ខ | **anyascii (ISC)** sementara — pasangan romanisasi Genius =0, menunggu data | Unicode; tanpa standar romanisasi resmi |
| **lo** Lao | Lao (U+0E80–U+0EFF) | ກ ຂ | Lao→Thai lalu **RTGS/pythainlp** (menang rujukan25/31 vs anyascii13/31) | Unicode; RTGS Thailand sebagai acuan |
| **ru** Rusia | Cyrillic (U+0400–U+04FF) | А Б Я | **ISO9 / GOST** (transliterate — menang bench0,764→0,851) | ISO9:1995 / GOST7.79-2000 |

## Normalisasi non-Latin (karakter·huruf)
1. **NFC** untuk penyimpanan; **NFD** untuk analisis diakritik (mis. Hindi).
2. Hanzi: normalisasi **tradisional↔sederhana** (canggung bila campur —
   catat bentuk asli di entri).
3. Kanji/ideograf: bacaan bergantung POS → jangan pernah romanisasi
   karakter lepas tanpa konteks (pelajaran: anyascii/uroman membaca kanji
   Jepang sebagai pinyin Tionghkok — hanya unihandecode(ja) benar).
4. Tone (zh): buang tanda nada saat simpan (gaya manusia `qin'ai`).

## Sumber (sitasi)
- **Unicode Standard** (unicode.org/Public/UCD/latest) — blok aksara
- **ISO/IEC10646** — padanan internasional
- Standar romanisasi: ISO15919 (Indik/Arab), ISO233 (Arab), ISO9/GOST
  (Cyrillic), RR NIKL (Korea), RTGS Royal Society (Thailand), pinyin GB/T
  (Tionghkok), Hepburn (Jepang)
- Data backend: pustaka open (fugashi MIT, pykakasi MIT, pypinyin MIT,
  korean-romanizer, aksharamukha, anyascii ISC, transliterate) — lihat
  lisensi per pustaka di `../../README.md`

## Status
- ✅ Keputusan standar tercatat untuk10 bahasa
- ⏳ Inventaris karakter detail per blok = sumber Unicode (tautan di atas)
- ⏳ Gap gaya (`ar` dialek, `km/lo` menunggu data bench) = pekerjaan
  lapisan lanjut, dicatat di `pelajaran` masing-masing backend
