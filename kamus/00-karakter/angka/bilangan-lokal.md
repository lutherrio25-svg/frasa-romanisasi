# Angka · SISTEM BILANGAN LOKAL (kelas `Nl`/`No` + cara menyusun nilai) — mentah, tanpa terjemahan

> **Sumber & metode verifikasi** (sama ketatnya dengan [`digit-dunia.md`](digit-dunia.md)):
> - **UCD 18.0.0** — `UnicodeData.txt` (kelas), `Blocks.txt`, `Scripts.txt` dari
> `unicode.org/Public/UCD/latest/ucd/` (diunduh + diparse 2026-12-10). Setiap rentang di
> bawah adalah **keluaran parser**, bukan ingatan.
> - **CLDR** — `common/main/<locale>.xml` (pola desimal + pola ringkas), `cldr-json/cldr-numbers-full`,
> `common/supplemental/numberingSystems.xml`.
> - **PUEBI** (Pedoman Umum Ejaan Bahasa Indonesia Disempurnakan, Kemendikbud) utk aturan
> penulisan bilangan Indonesia; **สำนักงานราชบัณฑิตยสภา (Royal Society / orst.go.th)** utk
> aturan angka Thailand. Rincian aturan kedua sumber dibaca lewat ringkasan sekunder →
> ditandai **perlu verifikasi** ke naskah primer.
> - Aturan kelas: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).
>
> **Isi file ini ≠ digit.** Digit (`Nd`) = daftar di [`digit-dunia.md`](digit-dunia.md);
> di sini: **cara menyusun nilai** (posisi tempat, satuan kata, pecahan, superskrip,
> angka berlingkaran, angka kuno) — semuanya kelas `Nl`/`No` atau pola CLDR.

## 1. Rekap kelas non-digit (UCD 18.0.0)

| Kelas | Titik | Blok | Yang termasuk (ringkas) |
|---|---|---|---|
| **Nl** | **562** | 10 | romawi (39), kuneiform (434), Yunani akrofonik (53), Hangzhou (12), Bamum (10), Runic (3), Old Persian (5), Gothic (2), `〇` (1), YANGQIN (3) |
| **No** | **915** | 55 | pecahan, superskrip/subskrip, angka berlingkaran, angka kuno seluruh dunia |
| **Σ** | **1.477** | — | |

Jumlah per blok `No`/`Nl` lengkap: 10 blok `Nl`, 55 blok `No` (hasil scan).

## 2. Angka romawi (Nl — Eropa kuno)

Sumber: blok *Number Forms* (UCD 18.0.0) + CLDR `numberingSystems` (`roman`, `romanlow` = `algorithmic`).

| Rentang | Jumlah | Nama awal → akhir | Kelas |
|---|---|---|---|
| **U+2160–U+216F** | 16 | ROMAN NUMERAL ONE → ROMAN NUMERAL ONE THOUSAND | `Nl` |
| **U+2170–U+217F** | 16 | SMALL ROMAN NUMERAL ONE → SMALL ROMAN NUMERAL ONE THOUSAND | `Nl` |
| **U+2180–U+2182** | 3 | ROMAN NUMERAL ONE THOUSAND C D → TEN THOUSAND | `Nl` |
| **U+2185–U+2188** | 4 | ROMAN NUMERAL SIX LATE FORM → ONE HUNDRED THOUSAND | `Nl` |
| **Σ romawi** | **39** | | |

**Jebakan (terverifikasi)**: di dalam rentang itu ada **U+2183 = `Lu`** (ROMAN NUMERAL
REVERSED ONE HUNDRED) dan **U+2184 = `Ll`** (LATIN SMALL LETTER REVERSED C) → **huruf**,
bukan angka. Jangan mengklaim `U+2160–U+2188` penuh sebagai `Nl`.

**Fungsi vs nama** (aturan arbiter — kelas tetap, fungsi dicatat):
- `U+10341` & `U+1034A` kelas **`Nl`** tapi namanya `GOTHIC LETTER NINETY` / `GOTHIC LETTER NINE HUNDRED`.
- `U+A6E6–U+A6EF` kelas **`Nl`** tapi namanya `BAMUM LETTER MO … BAMUM LETTER KOGHOM`.

**Aturan penulisan (Indonesia)** — PUEBI: pengulangan angka Romawi maksimum tiga kali
(`VIII`), `V`/`L`/`D` tidak diulang, pengurangan (`IX` = `X`−`I`) — **perlu verifikasi**
ke naskah primer PUEBI (dibaca via ringkasan sekunder).

## 3. Posisi nilai tempat & pemisah kelompok (pola CLDR)

Sumber: `cldr-json/cldr-numbers-full` + `common/main/<locale>.xml` (dikunci 2026-12-10).
Pola = `decimalFormats-numberSystem-<ns>.standard`.

| Kelompok pola | Pola (raw) | Locale (terverifikasi) |
|---|---|---|
| Kelompok 3-an (standar) | `#,##0.###` | `en id ms vi th ar ko ja zh de fr es tr km lo my` (+ sistem `latn` hi/bn/ta/te tetap pola India, lihat baris bawah) |
| Kelompok gaya India (2-3) | `#,##,##0.###` | **`hi`** (`latn` & `deva`), **`bn`** (`beng` & `latn`), **`ta`** (`latn` & `tamldec`), **`te`** (`latn`) |
| Pengecualian | `#,##0.###` utk sistem `telu` | **`te`**: `telu` = `#,##0.###`, `latn` = `#,##,##0.###` (dua sistem berbeda dalam satu locale) |

- `minimumGroupingDigits`: **`es` = 2**, locale lain yang dicek = 1 (CLDR).
- Pemisah desimal/kelompok per locale → daftar lengkap di [`angka-dalam-teks.md`](angka-dalam-teks.md) §1.

## 4. Pecahan (No)

Hasil scan: **97 titik** bernama mengandung `FRACTION` (pencarian nama UCD 18.0.0) +
beberapa run pecahan lain. Tabel = run kontigu hasil parse:

| Blok | Rentang | Jumlah | Nama awal → akhir |
|---|---|---|---|
| Latin-1 Supplement | **U+00BC–U+00BE** | 3 | VULGAR FRACTION ONE QUARTER → THREE QUARTERS |
| Number Forms | **U+2150–U+215F** | 16 | VULGAR FRACTION ONE SEVENTH → FRACTION NUMERATOR ONE |
| Number Forms | **U+2189** | 1 | VULGAR FRACTION ZERO THIRDS (`↉`) |
| Coptic | **U+2CFD** | 1 | COPTIC FRACTION ONE HALF |
| Bengali | **U+09F4–U+09F9** | 6 | BENGALI CURRENCY NUMERATOR ONE → DENOMINATOR SIXTEEN |
| Oriya | **U+0B72–U+0B77** | 6 | ORIYA FRACTION ONE QUARTER → THREE SIXTEENTHS |
| Telugu | **U+0C78–U+0C7E** | 7 | TELUGU FRACTION DIGIT ZERO FOR ODD POWERS OF FOUR → … |
| Malayalam | **U+0D58–U+0D5E** | 7 | MALAYALAM FRACTION ONE ONE-HUNDRED-AND-SIXTIETH → ONE FIFTH |
| Malayalam | **U+0D70–U+0D78** | 9 | MALAYALAM NUMBER TEN → FRACTION THREE SIXTEENTHS |
| Tibetan | **U+0F2A–U+0F33** | 10 | TIBETAN DIGIT HALF ONE → HALF ZERO |
| Khmer | **U+17F0–U+17F9** | 10 | KHMER SYMBOL LEK ATTAK SON → PRAM-BUON (**kelas `No`**, nama "SYMBOL") |
| Tamil Supplement | **U+11FC0–U+11FD4** | 21 | TAMIL FRACTION ONE THREE-HUNDRED-AND-TWENTIETH → DOWNSCALING FACTOR KIIZH |
| Common Indic Number Forms | **U+A830–U+A835** | 6 | NORTH INDIC FRACTION ONE QUARTER → THREE SIXTEENTHS |
| Ancient Greek Numbers | **U+10175–U+10178** | 4 | GREEK ONE HALF SIGN → THREE QUARTERS SIGN |
| Ancient Greek Numbers | **U+1018A–U+1018B** | 2 | GREEK ZERO SIGN / ONE QUARTER SIGN |
| Kharoshthi | **U+10A40–U+10A48** | 9 | KHAROSHTHI DIGIT ONE → KHAROSHTHI FRACTION ONE HALF |
| Old Sogdian | **U+10F1D–U+10F26** | 10 | OLD SOGDIAN NUMBER ONE → FRACTION ONE HALF |
| Meroitic Cursive | **U+109BC–U+109BD** | 2 | MEROITIC CURSIVE FRACTION ELEVEN TWELFTHS → ONE HALF |
| Rumi Numeral Symbols | **U+10E60–U+10E7E** | 31 | RUMI DIGIT ONE → RUMI FRACTION TWO THIRDS |
| Indic Siyaq Numbers | **U+1ECAD–U+1ECAF** | 3 | INDIC SIYAQ FRACTION ONE QUARTER → THREE QUARTERS |
| Ottoman Siyaq Numbers | **U+1ED2F–U+1ED3D** | 15 | OTTOMAN SIYAQ ALTERNATE NUMBER TWO → FRACTION ONE SIXTH |

- **Bentuk pecahan bertanda (superskrip)** juga dipakai PUEBI: `²∕₁₀` — pemisahnya
  **U+2044 FRACTION SLASH = `Sm`** (bukan angka!).
- Jebakan arbiter: **`⅓` (U+00BD, `No`) vs `1/3` (digit + tanda)** — normalisasi wajib tahu mana yang asli.

## 5. Superskrip & subskrip (No)

| Rentang | Jumlah | Isi |
|---|---|---|
| U+00B2, U+00B3 | 2 | SUPERSCRIPT TWO, THREE |
| U+00B9 | 1 | SUPERSCRIPT ONE |
| **U+2070** | 1 | SUPERSCRIPT ZERO |
| **U+2074–U+2079** | 6 | SUPERSCRIPT FOUR → NINE |
| **U+2080–U+2089** | 10 | SUBSCRIPT ZERO → NINE |

**Jebakan**: `U+2071` & `U+207F` = **`Lm`** (superscript i / n — huruf!);
`U+2072`–`U+2073` = `Cn` (tak berawak). Jangan mengklaim `U+2070–U+2079` penuh.

**Pemakaian**: PUEBI memperbolehkan bilangan tingkat berbentuk `Abad XX`, `Abad ke-20`,
`Perang Dunia II`/`Ke-2`/`Kedua` — **perlu verifikasi** ke naskah primer.

## 6. Angka berlingkaran, bersudut, berpetak (No) — 235 titik

| Blok | Rentang | Jumlah | Nama awal → akhir |
|---|---|---|---|
| Enclosed Alphanumerics | **U+2460–U+249B** | 60 | CIRCLED DIGIT ONE → NUMBER TWENTY FULL STOP |
| Enclosed Alphanumerics | **U+24EA–U+24FF** | 22 | CIRCLED DIGIT ZERO → NEGATIVE CIRCLED DIGIT ZERO |
| Dingbats | **U+2776–U+2793** | 30 | DINGBAT NEGATIVE CIRCLED DIGIT ONE → SANS-SERIF NUMBER TEN |
| Kanbun | **U+3192–U+3195** | 4 | IDEOGRAPHIC ANNOTATION ONE → FOUR MARK |
| Enclosed CJK Letters and Months | **U+3220–U+3229** | 10 | PARENTHESIZED IDEOGRAPH ONE → TEN |
| Enclosed CJK Letters and Months | **U+3248–U+324F** | 8 | CIRCLED NUMBER TEN ON BLACK SQUARE → EIGHTY |
| Enclosed CJK Letters and Months | **U+3251–U+325F** | 15 | CIRCLED NUMBER TWENTY ONE → THIRTY FIVE |
| Enclosed CJK Letters and Months | **U+3280–U+3289** | 10 | CIRCLED IDEOGRAPH ONE → TEN |
| Enclosed CJK Letters and Months | **U+32B1–U+32BF** | 15 | CIRCLED NUMBER THIRTY SIX → FIFTY |
| Enclosed Alphanumeric Supplement | **U+1F100–U+1F10C** | 13 | DIGIT ZERO FULL STOP → DINGBAT NEGATIVE CIRCLED SANS-SERIF DIGIT ZERO |
| Counting Rod Numerals | **U+1D360–U+1D378** | 25 | COUNTING ROD UNIT DIGIT ONE → **TALLY MARK FIVE** |
| Medefaidrin | **U+16E80–U+16E96** | 23 | MEDEFAIDRIN DIGIT ZERO → THREE ALTERNATE FORM |

**Jebakan**: pada blok *Enclosed CJK Letters and Months* hanya **U+3220–U+3229** yang `No`;
**U+322A–U+3247 = `So`** (bukan angka). Pencampuran ini terverifikasi dari parser.

## 7. Sistem bilangan berbasis kata (bukti pola ringkas CLDR — raw, tanpa padanan)

Sumber: `common/main/<locale>.xml` — pola ringkas (`0 …`, `00 …`, `000 …`) yang mengandung
kata satuan. Kata **tidak diterjemahkan** di sini (lapisan arti = berikutnya).

| Locale | Satuan yang muncul di pola ringkas CLDR (raw) |
|---|---|
| `en` | `0 thousand` `0 million` `0 billion` `0 trillion` (+ `0K` `0M` `0B` `0T`) |
| `id` | `0 ribu` `0 juta` `0 miliar` `0 triliun` (+ `0 rb` `0 jt` `0 M` `0 T`) |
| `ms` | `0 ribu` `0 juta` `0 bilion` `0 trilion` (+ `0J` `0B`) |
| `vi` | `0 nghìn` `0 triệu` `0 tỷ` (+ `0 N` `0 T` `0 Tr`) |
| `tr` | `0 bin` `0 milyon` `0 milyar` `0 trilyon` (+ `0 Mn` `0 Mr` `0 Tn`) |
| `de` | `0 Tausend` `0 Million(en)` `0 Milliarde(n)` `0 Billion(en)` (+ `0 Mio.` `0 Mrd.` `0 Bio.`) |
| `fr` | `0 mille` `0 million(s)` `0 milliard(s)` `0 billion(s)` (+ `0 k` `0 M` `0 Bn` `0 Md`) |
| `es` | `0 mil` `0 millón(es)` `0 billón(es)` (+ `0 M` `0 B`) |
| `ar` | `0 ألف` `0 آلاف` `0 مليون` `0 ملايين` `0 مليار` `0 ترليون` |
| `th` | `0 พัน` `0 หมื่น` `0 แสน` `0 ล้าน` `0 หมื่นล้าน` `0 แสนล้าน` `0 ล้านล้าน` |
| `hi` | `0 हज़ार` `0 लाख` `0 करोड़` `0 अरब` `0 खरब` `0 नील` (+ singkat `0 क॰` `0 अ॰` `0 ख॰`) |
| `bn` | `0 হাজার` `0 লাখ` `0 কোটি` (+ `0 কো` `0 লা` `0 হা`) |
| `ja` | `0 万` `0 億` `0 兆` `0 京` |
| `zh` | `0 万` `0 亿` `0 万亿` |
| `ko` | `0 천` `0 만` `0 억` `0 조` |
| `my` | `0 သောင်း` `0 သိန်း` `0 သန်း` `0 ကုဋေ` `0 ကောဋိ` `0 ထောင်` (+ `000 ဋေ`) |
| `lo` | `0 ຕື້` `0 ພັນ` `0 ແສນ` `0 ລ້ານ` `0 ລ້ານລ້ານ` (+ `00 ລລ`) |
| `km` | `0 ពាន់` `0 លាន` `0 ប៊ីលាន` `0 ទ្រីលាន` |
| `ta` | `0 ஆயிரம்` `0 மில்லியன்` `0 பில்லியன்` `0 டிரில்லியன்` (+ `0B` `0K` `0M` `0T`) |
| `te` | `0 వేయి` `0 వేలు` `0 మిలియన్` `0 బిలియన్` `0 ట్రిలియన్` (+ `0 వే` `0 మి` `0 బి` `0 ట్రి`) |

**Catatan jujur**
- `th` memakai satuan pada **tiga magnitudo berbeda** (pola `0 พัน`, `0 หมื่น`, `0 แสน`, `0 ล้าน`)
  — bukti struktur penyusunan nilai, **tanpa** padanan di file ini.
- `ja`/`zh`/`ko`: pola ringkas CLDR hanya memuat satuan **10⁴ ke atas** (`万/億/兆/京`,
  `万/亿/万亿`, `천/만/억/조`) — kata `十`/`百`/`千`/`一二三…` **tidak muncul di pola ringkas**
  (muncul di sistem `hanidec`/RBNF, lihat §8) — jangan mengarang keberadaannya di CLDR.
- `hi`/`bn`/`ta`/`te`: satuan + **pola kelompok `#,##,##0.###`** (§3) = dua mekanisme berbeda
  yang dipakai bersamaan.
- Aturan pengucapan/susunan kata angka (mis. Thailand: `สิบ`, `ยี่สิบ`, `เอ็ด`, `ถ้วน`) —
  aturan **ราชบัณฑิตยสภา** (orst.go.th): **perlu verifikasi** ke naskah primer;
  contoh struktur mentah: `10 → สิบ`, `20 → ยี่สิบ`, `21 → ยี่สิบเอ็ด`, `2501 → สองพันห้าร้อยเอ็ด`
  (hanya bentuk, tanpa padanan).

## 8. Angka kuno/naskah (No & Nl) — inventaris mentah per wilayah

Sumber: seluruh baris = run kontigu hasil parse `UnicodeData.txt` UCD 18.0.0.

### Eropa & Mediterania kuno
| Blok | Rentang | Jumlah | Nama awal → akhir |
|---|---|---|---|
| Ancient Greek Numbers | U+10140–U+10174 | 53 (`Nl`) | GREEK ACROPHONIC ATTIC ONE QUARTER → STRATIAN FIFTY MNAS |
| Ancient Greek Numbers | U+10175–U+10178, U+1018A–U+1018B | 6 (`No`) | pecahan + GREEK ZERO SIGN |
| Coptic Epact Numbers | U+102E1–U+102FB | 27 (`No`) | COPTIC EPACT DIGIT ONE → NUMBER NINE HUNDRED |
| Old Italic | U+10320–U+10323 | 4 (`No`) | OLD ITALIC NUMERAL ONE → FIFTY |
| Gothic | U+10341, U+1034A | 2 (`Nl`) | GOTHIC LETTER NINETY / NINE HUNDRED |
| Old Hungarian | U+10CFA–U+10CFF | 6 (`No`) | OLD HUNGARIAN NUMBER ONE → ONE THOUSAND |
| Runic | U+16EE–U+16F0 | 3 (`Nl`) | RUNIC ARLAUG SYMBOL → BELGTHOR SYMBOL |
| Aegean Numbers | U+10107–U+10133 | 45 (`No`) | AEGEAN NUMBER ONE → NINETY THOUSAND |

### Asia Barat / Timur Tengah kuno
| Blok | Rentang | Jumlah | Nama awal → akhir |
|---|---|---|---|
| Cuneiform Numbers and Punctuation | U+12400–U+1246F | 112 (`Nl`) | CUNEIFORM NUMERIC SIGN TWO ASH → SEVEN ASH TENU |
| Cuneiform Numbers and Punctuation | U+12475–U+1247F | 11 (`Nl`) | … EIGHT ASH TENU → ASH TIMES NINE DISH TENU |
| Archaic Cuneiform Numerals | **U+12550–U+12686** | **311** (`Nl`) | CUNEIFORM NUMERIC SIGN ONE N01 → FIVE N54 |
| Old Persian | U+103D1–U+103D5 | 5 (`Nl`) | OLD PERSIAN NUMBER ONE → HUNDRED |
| Imperial Aramaic | U+10858–U+1085F | 8 (`No`) | IMPERIAL ARAMAIC NUMBER ONE → TEN THOUSAND |
| Palmyrene | U+10879–U+1087F | 7 (`No`) | PALMYRENE NUMBER ONE → TWENTY |
| Nabataean | U+108A7–U+108AF | 9 (`No`) | NABATAEAN NUMBER ONE → ONE HUNDRED |
| Hatran | U+108FB–U+108FF | 5 (`No`) | HATRAN NUMBER ONE → ONE HUNDRED |
| Phoenician | U+10916–U+1091B | 6 (`No`) | PHOENICIAN NUMBER ONE → THREE |
| Old South Arabian | U+10A7D–U+10A7E | 2 (`No`) | OLD SOUTH ARABIAN NUMBER ONE → FIFTY |
| Old North Arabian | U+10A9D–U+10A9F | 3 (`No`) | OLD NORTH ARABIAN NUMBER ONE → TWENTY |
| Manichaean | U+10AEB–U+10AEF | 5 (`No`) | MANICHAEAN NUMBER ONE → ONE HUNDRED |
| Inscriptional Parthian | U+10B58–U+10B5F | 8 (`No`) | NUMBER ONE → ONE THOUSAND |
| Inscriptional Pahlavi | U+10B78–U+10B7F | 8 (`No`) | NUMBER ONE → ONE THOUSAND |
| Psalter Pahlavi | U+10BA9–U+10BAF | 7 (`No`) | NUMBER ONE → ONE HUNDRED |
| Old Sogdian / Sogdian | U+10F1D–U+10F26 / U+10F51–U+10F54 | 10 / 4 (`No`) | NUMBER ONE → FRACTION ONE HALF / ONE HUNDRED |
| Chorasmian | U+10FC5–U+10FCB | 7 (`No`) | CHORASMIAN NUMBER ONE → ONE HUNDRED |
| Rumi Numeral Symbols | U+10E60–U+10E7E | 31 (`No`) | RUMI DIGIT ONE → FRACTION TWO THIRDS |
| Indic Siyaq Numbers | U+1EC71–U+1ECAB, U+1ECB1–U+1ECB4 | 63 (`No`) | NUMBER ONE → PREFIXED NINE; ALTERNATE ONE → LAKH MARK |
| Ottoman Siyaq Numbers | U+1ED01–U+1ED2D | 45 (`No`) | NUMBER ONE → NINETY THOUSAND |

### Asia Selatan kuno (angka India)
| Blok | Rentang | Jumlah | Nama awal → akhir |
|---|---|---|---|
| Brahmi | U+11052–U+11065 | 20 (`No`) | BRAHMI NUMBER ONE → ONE THOUSAND |
| Brahmi | U+11066–U+1106F | 10 (`Nd`) | BRAHMI DIGIT ZERO → NINE |
| Sinhala Archaic Numbers | U+111E1–U+111F4 | 20 (`No`) | SINHALA ARCHAIC DIGIT ONE → NUMBER ONE THOUSAND |
| Tamil | U+0BF0–U+0BF2 | 3 (`No`) | TAMIL NUMBER TEN / ONE HUNDRED / ONE THOUSAND |
| Tamil Supplement | U+11FC0–U+11FD4 | 21 (`No`) | TAMIL FRACTION … |
| Malayalam | U+0D58–U+0D5E, U+0D70–U+0D78 | 16 (`No`) | MALAYALAM FRACTION/NUMBER … |
| Ahom | U+1173A–U+1173B | 2 (`No`) | AHOM NUMBER TEN → TWENTY |
| Warang Citi | U+118EA–U+118F2 | 9 (`No`) | WARANG CITI NUMBER TEN → NINETY |
| Bhaiksuki | U+11C5A–U+11C6C | 19 (`No`) | BHAIKSUKI NUMBER ONE → HUNDREDS UNIT MARK |
| Common Indic Number Forms | U+A830–U+A835 | 6 (`No`) | NORTH INDIC FRACTION … |

### Afrika
| Blok | Rentang | Jumlah | Nama awal → akhir |
|---|---|---|---|
| Ethiopic | **U+1369–U+137C** | 20 (`No`) | ETHIOPIC **DIGIT ONE** → ETHIOPIC NUMBER TEN THOUSAND |
| Mende Kikakui | U+1E8C7–U+1E8CF | 9 (`No`) | MENDE KIKAKUI DIGIT ONE → NINE |
| Medefaidrin | U+16E80–U+16E96 | 23 (`No`) | MEDEFAIDRIN DIGIT ZERO → THREE ALTERNATE FORM |
| Bamum | U+A6E6–U+A6EF | 10 (`Nl`) | BAMUM LETTER MO → KOGHOM (**kelas `Nl`**) |

> **Ethiopic**: nama pertamanya `ETHIOPIC DIGIT ONE` — **tidak ada `ETHIOPIC DIGIT ZERO`**
> di blok itu (klaim "digit 0–9 Ethiopia" akan keliru). Sistemnya aditif
> (`NUMBER TEN`, `TWENTY` … `TEN THOUSAND`).

### Asia Timur
| Blok | Rentang | Jumlah | Nama |
|---|---|---|---|
| CJK Symbols and Punctuation | **U+3007** | 1 (`Nl`) | IDEOGRAPHIC NUMBER ZERO `〇` |
| CJK Symbols and Punctuation | U+3021–U+3029 | 9 (`Nl`) | HANGZHOU NUMERAL ONE → NINE |
| CJK Symbols and Punctuation | U+3038–U+303A | 3 (`Nl`) | HANGZHOU NUMERAL TEN → THIRTY |
| Ideographic Symbols and Punctuation | U+16FF4–U+16FF6 | 3 (`Nl`) | YANGQIN SIGN SLOW ONE BEAT → SLOW TWO BEATS (penanda hitungan **musik**) |
| Kanbun | U+3192–U+3195 | 4 (`No`) | IDEOGRAPHIC ANNOTATION ONE → FOUR MARK |

> **`hanidec` (CLDR) `〇一二三四五六七八九`**: hanya **`U+3007` = `Nl`**; `一二三…` = **`Lo`**
> → menurut arbiter kelasnya **huruf** dengan anotasi "berfungsi sebagai angka".
> Jangan memasukkan `一二三` ke daftar angka hanya karena dipakai CLDR sbg digit.

### Amerika & Eurasia utara
| Blok | Rentang | Jumlah | Nama |
|---|---|---|---|
| Kaktovik Numerals | U+1D2C0–U+1D2D3 | 20 (`No`) | KAKTOVIK NUMERAL **ZERO → NINETEEN** (basis-20) |
| Mayan Numerals | U+1D2E0–U+1D2F3 | 20 (`No`) | MAYAN NUMERAL **ZERO → NINETEEN** (basis-20) |
| Counting Rod Numerals | U+1D360–U+1D378 | 25 (`No`) | COUNTING ROD UNIT DIGIT ONE → TALLY MARK FIVE |

## 9. Jebakan batas kelas khusus file ini (ringkas)

1. `〇` = `Nl`, `一二三…` = `Lo` — kelas beda meski sama-sama "angka" fungsional.
2. `GOTHIC LETTER …`, `BAMUM LETTER …` = **`Nl`** — nama huruf, kelas angka.
3. `KHMER SYMBOL LEK ATTAK …` = **`No`** — nama simbol, kelas angka.
4. `U+2183`/`U+2184` di dalam rentang romawi = `Lu`/`Ll`.
5. `U+2071`, `U+207F` = `Lm`; `U+2072`, `U+2073` = `Cn`.
6. `U+2044` FRACTION SLASH = `Sm`; `U+2212` = `Sm`; `U+002D` = `Pd`.
7. Blok *Enclosed CJK*: hanya `U+3220–U+3229` `No`, sisanya `So`.
8. Pencarian nama `FRACTION` = 97 titik — **beberapa di antaranya bukan `No` tunggal**
   (rinciannya per blok di §4; selalu cek kategori sebelum memakai).

## 10. Sitasi

- **The Unicode Consortium** — UCD 18.0.0: `UnicodeData.txt`, `Blocks.txt`, `Scripts.txt`
  (`unicode.org/Public/UCD/latest/ucd/`); *Unicode Standard* (kategori `N*`, UAX #44 UCD).
- **Unicode CLDR** — `common/main/<locale>.xml` (pola desimal & pola ringkas),
  `cldr-json/cldr-numbers-full`, `common/supplemental/numberingSystems.xml` (19 sistem
  `algorithmic` termasuk `roman`, `romanlow`, `hanidec`…).
- **PUEBI** — Pedoman Umum Ejaan Bahasa Indonesia Disempurnakan (Kemendikbud):
  aturan bilangan/pecahan/bilangan tingkat — **perlu verifikasi** ke naskah primer.
- **สำนักงานราชบัณฑิตยสภา** (Royal Society of Thailand, `orst.go.th`) — หลักเกณฑ์การใช้ตัวเลข:
  **perlu verifikasi** ke naskah primer.
- Aturan arbiter internal: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).
