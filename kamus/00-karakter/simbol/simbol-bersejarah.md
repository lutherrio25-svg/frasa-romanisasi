# Simbol Bersejarah (mentah, tanpa terjemahan)

> **Sumber & metode**: UCD 16.0.0 — pemindaian **seluruh** U+0000–U+10FFFF
> dengan `unicodedata.name()` (Python 3.14, `unidata_version` 16.0.0) untuk
> kata kunci (`SWASTIKA`, `YIN`, `YANG`, `TRIGRAM`, `RUNIC`, `HISTORIC`),
> plus `Blocks.txt` untuk rentang blok. Semua yang ditulis di sini = hasil
> scan/verifikasi, bukan ingatan. Sumber sekunder untuk konteks sejarah
> ditandai eksplisit.

File ini pelengkap: simbol/huruf-simbol **bersejarah** yang kelasnya perlu
diputuskan jujur — sebagian BUKAN kelas S*/P*, sebagian memang So.

## 1. Swastika — TIDAK punya kode titik simbol di Unicode 16 (temuan verified)

- **Scan seluruh Unicode 16.0.0: TIDAK ADA kode titik yang namanya mengandung
  "SWASTIKA".** (Hasil scan: `NONE`.)
- Yang paling mirip di task = **U+20F0**, ternyata **`⃰` Mn COMBINING
  ASTERISK ABOVE** — gabungan (kombinasi), **bukan** simbol swastika.
- **U+268A** = **`⚊` So MONOGRAM FOR YANG** (I Ching), juga **bukan** swastika.
- Bentuk 卐/卐 memang ada di Unicode sebagai **ideograf CJK**:
  | Karakter | Kode | Kelas | Nama |
  |---|---|---|---|
  | `卐` | U+5350 | **Lo** | CJK UNIFIED IDEOGRAPH-5350 |
  | `卍` | U+535D | **Lo** | CJK UNIFIED IDEOGRAPH-535D |
  → kelasnya **huruf/ideograf**, jadi menurut arbiter **tidak masuk**
  `00-karakter/simbol` (dicatat di sini sebagai penanda batas).
- **Konteks sejarah (netral, fakta)**: lambang panah-silang kuno yang
  dipakai lintas budaya — dalam tradisi Hindu/Buddha/Jain tetap simbol
  keberuntungan/sakral; pada 1920-an partai Nazi (NSDAP) di Jerman
  mengadopsinya, sehingga di banyak masyarakat Barat modern lambang itu
  diasosiasikan dengan rezim tersebut. Pemakaian dua makna ini perlu
  diperhatikan saat kamus menampilkan karakternya.
- Alasan Unicode tidak menyediakan titik simbol tersendiri: **perlu
  verifikasi** (ada proposal/keputusan Consortium — tidak dikutip di sini
  karena belum dicek langsung).

## 2. Simbol I Ching / trigram (So, blok Miscellaneous Symbols)

| Karakter | Kode | Nama Unicode |
|---|---|---|
| `☯` | U+262F | YIN YANG |
| `⚊ ⚋` | U+268A/268B | MONOGRAM FOR YANG / MONOGRAM FOR YIN |
| `⚌ ⚍ ⚎ ⚏` | U+268C/268D/268E/268F | DIGRAM FOR GREATER YANG / LESSER YIN / LESSER YANG / GREATER YIN |
| `☰ ☱ ☲ ☳ ☴ ☵ ☶ ☷` | U+2630–2637 | TRIGRAM FOR HEAVEN/LAKE/FIRE/THUNDER/WIND/WATER/MOUNTAIN/EARTH |

Semua **So** (verified). Relevansi: simbol kosmologi/klasik, bukan tanda baca.

## 3. Simbol kuno/kolektor — blok Ancient Symbols U+10190–U+101CF (14 assigned, semua S*)

| Karakter | Kode | Nama Unicode |
|---|---|---|
| `𐆐` `𐆑` `𐆒` `𐆓` `𐆔` `𐆕` | U+10190–10195 | ROMAN SEXTANS/UNCIA/SEMUNCIA/SEXTULA/DIMIDIA SEXTULA/SILIQUA SIGN |
| `𐆖` `𐆗` `𐆘` `𐆙` `𐆚` `𐆛` | U+10196–1019B | ROMAN DENARIUS/QUINARIUS/SESTERTIUS/DUPONDIUS/AS/CENTURIAL SIGN |
| `𐆜` | U+1019C | ASCIA SYMBOL |
| `𐆠` | U+101A0 | GREEK SYMBOL TAU RHO |

→ simbol **mata uang kuno Romawi** (kelas So, bukan Sc — sudah punya
kategori sendiri).

## 4. Simbol alkimia — blok Alchemical Symbols U+1F700–U+1F77F (124 assigned, semua S*)

Contoh: `🜀` U+1F700 **ALCHEMICAL SYMBOL FOR QUINTESSENCE** (So).
Blok besar untuk naskah alkimia/okultisme — semua So, tidak ada P*.

## 5. Simbol agama & tanda bahaya (So, blok Misc Symbols / Dingbats)

| Karakter | Kode | Nama Unicode |
|---|---|---|
| `☥` | U+2625 | ANKH |
| `☦` | U+2626 | ORTHODOX CROSS |
| `☨` | U+2628 | CROSS OF LORRAINE |
| `☩` | U+2629 | CROSS OF JERUSALEM |
| `☪` | U+262A | STAR AND CRESCENT |
| `☸` | U+2638 | WHEEL OF DHARMA |
| `✝` | U+271D | LATIN CROSS |
| `✞` `✟` | U+271E/271F | SHADOWED/OUTLINED WHITE LATIN CROSS |
| `✡` | U+2721 | STAR OF DAVID |
| `🛐` | U+1F6D0 | PLACE OF WORSHIP |
| `☢` `☣` | U+2622/2623 | RADIOACTIVE SIGN / BIOHAZARD SIGN |
| `⛬` | U+26EC | HISTORIC SITE |

Yang **bukan** simbol: `ॐ` U+0950 = **Lo** DEVANAGARI OM (huruf/aksara).

## 6. Huruf-simbol bersejarah yang KELASNYA huruf (di luar file ini)

- **Runic** — blok Runic (U+16A0–…) = **Lo** (`ᚠ` RUNIC LETTER FEHU FEOH FE F,
  dst). Semua huruf → inventarisnya ada di [`../huruf/`](../huruf/), bukan di sini.
- **Swastika 卐/卐** = Lo CJK (§1).
- `µ`, `ƒ`, `ª º`, `Ⅰ Ⅱ Ⅲ`, `½ ⅓` = Ll/Lo/Nl/No → daftar jebakan
  [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).

## 7. Mata uang historis/lebur (kelas Sc — lengkap di simbol-dunia §1)

`₷` SPESMILO (U+20B7) · `₤` LIRA (U+20A4) · `₥` MILL (U+20A5) ·
`₧` PESETA (U+20A7) · `₣` FRENCH FRANC (U+20A3) ·
`₯` DRACHMA (U+20AF) · `₰` GERMAN PENNY (U+20B0) ·
`₳` AUSTRAL (U+20B3) ·
`₢` CRUZEIRO (U+20A2) — sebagian besar sudah tidak berlaku (mata uang
tergantikan); tetap Sc karena kelasnya tidak berubah.

## Referensi (sitasi)
- The Unicode Consortium — UCD 16.0.0 (`UnicodeData.txt`, `Blocks.txt`),
  unicode.org/Public/UCD/latest; *Unicode Charts* unicode.org/charts.
- Konteks historis swastika: ringkasan umum sejarah lambang (klaim sekunder —
  bila dipakai formal, kutip sumber akademik; status keputusan Unicode
  per kode titik: **perlu verifikasi**).
- Batas kelas internal: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md)
