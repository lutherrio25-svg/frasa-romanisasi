# Simbol Dunia — Kelas S* (mentah, tanpa terjemahan)

> **Sumber & metode (WAJIB):**
> - **The Unicode Standard — UCD 16.0.0** (unicode.org/Public/UCD/latest):
> `Blocks.txt` (nama+rentang blok), `UnicodeData.txt` (nama + General
> Category). SEMUA kode titik/nama/kategori di bawah diverifikasi programatik
> dengan `unicodedata.name()/category()` (Python 3.14, `unidata_version` 16.0.0).
> - **CLDR** (unicode.org/cldr): simbol mata uang resmi per negara — file
> `common/main/root.xml` (simbol kanonis) + `common/main/<locale>.xml`
> (en, id, vi, th, ru, tr, fil, hi, ar, ja, ko, zh, pl, he, fa) — diunduh
> 2026-12-10 dari cabang `unicode-org/cldr/main`.
> - **Unicode Charts** (unicode.org/charts) untuk peta blok per topik.
> - **ISO/IEC 10646** = padanan Unicode internasional.

**Arbiter kelas** (dari [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md)):
`S*` = Sc (mata uang) + Sm (matematika) + Sk (modifier) + So (lainnya).
P* (tanda baca) → file [`tanda-baca-dunia.md`](tanda-baca-dunia.md).
Jebakan wajib: **`₫` = Sc (SINI) vs `đ` = Ll (huruf, BUKAN sini)** ·
`µ` = Ll (bukan sini) · `& @ # %` = Po (tanda baca) · `°` = So (sini).

**Rekap seluruh kelas S* di Unicode 16 (dihitung penuh U+0000–U+10FFFF):**

| Kategori | Jumlah kode titik | Arti singkat |
|---|---:|---|
| So (Other Symbol) | 7376 | simbol umum/emoji/teknis |
| Sm (Math Symbol) | 950 | matematika + panah |
| Sk (Modifier Symbol) | 125 | aksen/modifier |
| Sc (Currency Symbol) | 63 | mata uang |
| **Total S*** | **8514** | |

---

## 1. Mata uang — kategori Sc (63 kode titik, daftar LENGKAP verified)

Blok utama: *Currency Symbols* **U+20A0–U+20CF (33 Sc)** + simbol tersebar
di blok aksara & bentuk presentasi.

### 1a. Latin/internasional (U+0024–U+00A5)
| Karakter | Kode | Nama Unicode |
|---|---|---|
| `$` | U+0024 | DOLLAR SIGN |
| `¢` | U+00A2 | CENT SIGN |
| `£` | U+00A3 | POUND SIGN |
| `¤` | U+00A4 | CURRENCY SIGN (simbol generik tanpa negara) |
| `¥` | U+00A5 | YEN SIGN |

### 1b. Blok Currency Symbols U+20A0–U+20CF (33 kode titik, urut; U+20C1–20CF unassigned)
```
₠ U+20A0 EURO-CURRENCY SIGN     ₡ U+20A1 COLON SIGN        ₢ U+20A2 CRUZEIRO SIGN
₣ U+20A3 FRENCH FRANC SIGN       ₤ U+20A4 LIRA SIGN         ₥ U+20A5 MILL SIGN
₦ U+20A6 NAIRA SIGN             ₧ U+20A7 PESETA SIGN       ₨ U+20A8 RUPEE SIGN
₩ U+20A9 WON SIGN               ₪ U+20AA NEW SHEQEL SIGN   ₫ U+20AB DONG SIGN
€ U+20AC EURO SIGN               ₭ U+20AD KIP SIGN          ₮ U+20AE TUGRIK SIGN
₯ U+20AF DRACHMA SIGN           ₰ U+20B0 GERMAN PENNY SIGN ₱ U+20B1 PESO SIGN
₲ U+20B2 GUARANI SIGN           ₳ U+20B3 AUSTRAL SIGN      ₴ U+20B4 HRYVNIA SIGN
₵ U+20B5 CEDI SIGN              ₶ U+20B6 LIVRE TOURNOIS    ₷ U+20B7 SPESMILO SIGN
₸ U+20B8 TENGE SIGN             ₹ U+20B9 INDIAN RUPEE SIGN ₺ U+20BA TURKISH LIRA SIGN
₻ U+20BB NORDIC MARK SIGN       ₼ U+20BC MANAT SIGN        ₽ U+20BD RUBLE SIGN
                                  ₾ U+20BE LARI SIGN         ₿ U+20BF BITCOIN SIGN
                                  ⃀ U+20C0 SOM SIGN
```
(33 berurutan U+20A0…U+20C0, semua **Sc**; dihitung dari UCD: assigned = 33.)

### 1c. Simbol mata uang di luar blok (25 kode titik — total 5 + 33 + 25 = 63 Sc)
| Karakter | Kode | Nama Unicode | Blok |
|---|---|---|---|
| `֏` | U+058F | ARMENIAN DRAM SIGN | Armenian |
| `؋` | U+060B | AFGHANI SIGN | Arabic |
| `߾` `߿` | U+07FE/07FF | NKO DOROME SIGN / NKO TAMAN SIGN | Nko |
| `৲` `৳` `৻` | U+09F2/09F3/09FB | BENGALI RUPEE MARK / RUPEE SIGN / GANDA MARK | Bengali |
| `૱` | U+0AF1 | GUJARATI RUPEE SIGN | Gujarati |
| `௹` | U+0BF9 | TAMIL RUPEE SIGN | Tamil |
| `฿` | U+0E3F | THAI CURRENCY SYMBOL BAHT | Thai |
| `៛` | U+17DB | KHMER CURRENCY SYMBOL RIEL | Khmer |
| `꠸` | U+A838 | NORTH INDIC RUPEE MARK | North Indic |
| `﷼` | U+FDFC | RIAL SIGN | Arabic Presentation Forms-A |
| `﹩` | U+FE69 | SMALL DOLLAR SIGN | Small Form Variants |
| `＄` | U+FF04 | FULLWIDTH DOLLAR SIGN | Halfwidth/Fullwidth |
| `￠` | U+FFE0 | FULLWIDTH CENT SIGN | Halfwidth/Fullwidth |
| `￡` | U+FFE1 | FULLWIDTH POUND SIGN | Halfwidth/Fullwidth |
| `￥` | U+FFE5 | FULLWIDTH YEN SIGN | Halfwidth/Fullwidth |
| `￦` | U+FFE6 | FULLWIDTH WON SIGN | Halfwidth/Fullwidth |
| `𑿝 𑿞 𑿟 𑿠` | U+11FDD–11FE0 | TAMIL SIGN KAACU/PANAM/PON/VARAAKAN | Tamil Supplement |
| `𞋿` | U+1E2FF | WANCHO NGUN SIGN | Wancho |
| `𞲰` | U+1ECB0 | INDIC SIYAQ RUPEE MARK | Indic SIYAQ |

### 1d. Simbol resmi per negara — CLDR (root.xml kanonis + locale)

| Mata uang | Simbol CLDR | Kode | Catatan sumber |
|---|---|---|---|
| IDR (Indonesia) | **Rp** | U+0052 U+0070 | **huruf L\*** — "simbol rupiah" bukan karakter tunggal (jebakan) |
| VND (Vietnam) | **₫** | U+20AB | **Sc** — jangan tertukar `đ` U+0111 (Ll) |
| THB (Thailand) | **฿** | U+0E3F | Sc; en.xml menampilkan "THB" (bentuk locale) |
| INR (India) | **₹** | U+20B9 | Sc (root) |
| PHP (Filipina) | **₱** | U+20B1 | Sc (root) |
| NGN (Nigeria) | **₦** | U+20A6 | Sc (root) |
| KRW (Korea Selatan) | **₩** | U+20A9 | Sc (root) |
| JPY (Jepang) | **¥** / `￥` | U+00A5 / U+FFE5 | ja.xml memakai fullwidth ￥ |
| CNY (Tiongkok) | **¥** (en: `CN¥`) | U+00A5 | zh.xml `¥` |
| USD | **$** | U+0024 | Sc |
| EUR | **€** | U+20AC | Sc |
| GBP | **£** | U+00A3 | Sc |
| ILS (Israel) | **₪** | U+20AA | Sc |
| TRY (Turki) | **₺** | U+20BA | Sc (root; tr.xml juga ₺) |
| RUB (Rusia) | **₽** | U+20BD | Sc (ru.xml) |
| PLN (Polandia) | **zł** | U+007A U+0142 | huruf L\* |
| MYR / SGD | **MYR / SGD** | huruf | CLDR en = kode huruf (bukan simbol tunggal) |
| AUD / CAD / NZD / HKD / TWD | `A$` `CA$` `NZ$` `HK$` `NT$` | `$` ASCII + huruf | campuran |
| BRL / MXN / CHF | `R$` `MX$` `CHF` | campuran | — |
| ZAR / EGP / SAR / AED / PKR / KWD… | `ZAR` `EGP`… | huruf | CLDR en = kode |
| XOF / XAF / XPF | `F CFA` `FCFA` `CFPF` | huruf + U+202F | zona Franc |
| IRR (Iran) | `ریال` | huruf Arab | fa.xml |

(Sumber: `root.xml` + `en.xml` + `id/vi/th/ru/tr/fil/hi/ar/ja/ko/zh/pl/he/fa.xml`
— CLDR, diunduh 2026-12-10. **Simbol resmi = data CLDR**, bukan tebakan;
yang berupa huruf **tidak** masuk kelas simbol.)

### 1e. Jebakan wajib (arsip dari batas kelas)
- `₫` U+20AB **Sc DONG SIGN** (sini) vs `đ` U+0111 **Ll** (huruf Vietnam) —
  bentuk mirip, kelas beda.
- `ƒ` U+0192 **Ll** (f-hook / florin) — berfungsi simbol mata uang tapi kelas
  huruf → **tidak** di sini.
- `Rp` = dua huruf (L*), bukan karakter simbol tunggal.
- `¤` U+00A4 CURRENCY SIGN (Sc generik) dan `₷` U+20B7 SPESMILO — sudah
  tercantum di §1a/§1b.

## 2. Matematika — kategori Sm (950 kode titik)

Blok inti: *Mathematical Operators* **U+2200–U+22FF = 256 assigned, SEMUA Sm**;
*Arrows* U+2190–U+21FF = 112 assigned (27 Sm + 85 So).

| Karakter | Kode | Nama Unicode |
|---|---|---|
| `+` | U+002B | PLUS SIGN |
| `-` (minus) | U+2212 | MINUS SIGN (bukan `-` U+002D Pd!) |
| `×` | U+00D7 | MULTIPLICATION SIGN |
| `÷` | U+00F7 | DIVISION SIGN |
| `=` | U+003D | EQUALS SIGN |
| `≠` | U+2260 | NOT EQUAL TO |
| `<` `>` | U+003C/003E | LESS-THAN / GREATER-THAN SIGN |
| `≤` `≥` | U+2264/2265 | LESS-THAN OR EQUAL TO / GREATER-THAN… |
| `≈` | U+2248 | ALMOST EQUAL TO |
| `≡` | U+2261 | IDENTICAL TO |
| `±` | U+00B1 | PLUS-MINUS SIGN |
| `√` | U+221A | SQUARE ROOT |
| `∞` | U+221E | INFINITY |
| `∑` | U+2211 | N-ARY SUMMATION |
| `∏` | U+220F | N-ARY PRODUCT |
| `∫` | U+222B | INTEGRAL |
| `∂` | U+2202 | PARTIAL DIFFERENTIAL |
| `∅` | U+2205 | EMPTY SET |
| `∩` `∪` | U+2229/222A | INTERSECTION / UNION |
| `⊕` `⊗` | U+2295/2297 | CIRCLED PLUS / CIRCLED TIMES |
| `∠` `∥` | U+2220/2225 | ANGLE / PARALLEL TO |
| `¬` | U+00AC | NOT SIGN |
| `\|` `~` | U+007C/007E | VERTICAL LINE / TILDE |
| `∀` | U+2200 | FOR ALL |
| `→` `←` `↑` `↓` `↔` | U+2192/2190/2191/2193/2194 | *Arrows* (Sm) |
| `⇒` `⇔` | U+21D2/21D4 | RIGHTWARDS/LEFT RIGHT DOUBLE ARROW (Sm) |
| `℃` `℉` | U+2103/2109 | DEGREE CELSIUS / FAHRENHEIT (**So**, bukan Sm) |
| `⁰` `¹` `²` `³` | U+2070 / U+00B9/00B2/00B3 | SUPERSCRIPT ZERO/ONE/TWO/THREE = **No angka** (bukan simbol); `ⁱ` U+2071 = **Lm** huruf, U+2072/2073 *unassigned* |

**Bukan Sm (sering keliru):** `%` U+0025 = **Po** · `‰` U+2030 = **Po** ·
`°` U+00B0 = **So** · `′ ″` U+2032/2033 = **Po** · `π` U+03C0 = **Ll huruf
Yunani** (berfungsi simbol) · `½` = **No** — semuanya tercatat di file
tanda-baca/angka/huruf sesuai kelasnya.

## 3. Modifier & simbol teknis — kategori Sk (125) + So terkait

**Sk = modifier/aksen (125 total):**
| Karakter | Kode | Nama Unicode |
|---|---|---|
| `^` | U+005E | CIRCUMFLEX ACCENT |
| `` ` `` | U+0060 | GRAVE ACCENT |
| `¨` | U+00A8 | DIAERESIS |
| `¯` | U+00AF | MACRON |
| `´` | U+00B4 | ACUTE ACCENT |
| `¸` | U+00B8 | CEDILLA |
| `˜` | U+02DC | SMALL TILDE |
| `˘` `˙` `˛` `˝` | U+02D8–02DD | BREVE / DOT ABOVE / OGONEK / DOUBLE ACUTE |
| `͵` `΄` `΅` | U+0375/0384/0385 | GREEK LOWER NUMERAL SIGN / TONOS / DIALYTIKA TONOS |

Catatan: `ˆ` U+02C6 = **Lm** (MODIFIER LETTER CIRCUMFLEX ACCENT) dan
`ˇ` U+02C7 = **Lm** — terlihat mirip Sk tapi kelasnya huruf (pemisah batas).
Sisanya Sk = MODIFIER LETTER… (mis. tone mark Cina `꜁` U+A701 MODIFIER LETTER
CHINESE TONE YANG PING — blok *Modifier Tone Letters* U+A700–U+A71F;
sisanya di *Spacing Modifier Letters* U+02B0–U+02FF).

**So teknis/hukum/label (semua verified):**
| Karakter | Kode | Nama | Blok |
|---|---|---|---|
| `©` | U+00A9 | COPYRIGHT SIGN | Latin-1 |
| `®` | U+00AE | REGISTERED SIGN | Latin-1 |
| `™` | U+2122 | TRADE MARK SIGN | Letterlike |
| `§` | U+00A7 | SECTION SIGN (Po!) | Latin-1 |
| `¶` | U+00B6 | PILCROW SIGN (Po!) | Latin-1 |
| `°` | U+00B0 | DEGREE SIGN | Latin-1 |
| `№` | U+2116 | NUMERO SIGN | Letterlike |
| `⌀` | U+2300 | DIAMETER SIGN | Misc Technical |
| `⌘` | U+2318 | PLACE OF INTEREST SIGN | Misc Technical |
| `⌫` | U+232B | ERASE TO THE LEFT | Misc Technical |
| `⏎` | U+23CE | RETURN SYMBOL | Misc Technical |
| `⇥` | U+21E5 | RIGHTWARDS ARROW TO BAR | Arrows |
| `℀` `℅` | U+2100/2105 | ACCOUNT OF / CARE OF | Letterlike |

**Peringatan jujur — Letterlike Symbols U+2100–U+214F (80 assigned):**
cuma **34 S\***, sisanya **46 huruf** (Lu 28, Ll 14, Lo 4, Sm 7). Contoh:
`ℬ` U+212C = **Lu** SCRIPT CAPITAL B (BUKAN simbol), `ℂ` U+2102 = **Lu**.
Jangan menyapu blok ini ke "simbol".

## 4. Musikal — kategori So/Sm

| Karakter | Kode | Kategori | Nama |
|---|---|---|---|
| `♩` | U+2669 | So | QUARTER NOTE |
| `♪` | U+266A | So | EIGHTH NOTE |
| `♫` | U+266B | So | BEAMED EIGHTH NOTES |
| `♬` | U+266C | So | BEAMED SIXTEENTH NOTES |
| `♭` | U+266D | So | MUSIC FLAT SIGN |
| `♯` | U+266F | **Sm** | MUSIC SHARP SIGN (bukan So!) |
| `𝄞` | U+1D11E | So | MUSICAL SYMBOL G CLEF |

Blok notasi: *Musical Symbols* U+1D100–1D1FF = 233 assigned → **195 So** + 22 Mn
+ 8 Mc + 8 Cf (garis/aksen notasi = bukan simbol). *Byzantine Musical Symbols*
U+1D000–1D0FF = 246 assigned, semua S*. *Ancient Greek Musical Notation*
U+1D200–1D24F = 70 assigned → 67 S*.

## 5. Panah, geometri & mekanik — So (sebagian Sm, lihat §2)

| Karakter | Kode | Kategori | Nama |
|---|---|---|---|
| `■` `□` | U+25A0/25A1 | So | BLACK/WHITE SQUARE |
| `▲` `▼` `◀` | U+25B2/25BC/25C0 | So | BLACK UP/DOWN/LEFT-POINTING TRIANGLE |
| `•` | U+2022 | Po | BULLET (tanda baca — lihat tanda-baca) |
| `◦` | U+25E6 | So | WHITE BULLET |
| `✓` | U+2713 | So | CHECK MARK |
| `✗` | U+2717 | So | BALLOT X |
| `⚠` | U+26A0 | So | WARNING SIGN |
| `⛔ ✅` | U+26D4/2705 | So | (emoji teknis) |
| `← ↑ → ↓ ↔` | U+2190–2194 | Sm | (lihat §2) |

Blok pendukung: *Geometric Shapes* U+25A0–U+25FF = 96 assigned (semua S*) ·
*Box Drawing* U+2500–U+257F = 128 assigned (semua S*) ·
*Enclosed Alphanumerics* U+2460–U+24FF = 160 assigned → 78 S* (sisanya No
`①`… — angka, lihat file angka) · *Miscellaneous Technical* U+2300–U+23FF =
256 assigned → 250 S* + 6 P*.

## 6. Emoji — "penulisan modern" (So/Sk; jangan campur aksara bahasa)

Jumlah per blok = **assigned (bukan Cn)**, diverifikasi dari UCD 16.0.0:

| Blok | Rentang | Assigned | Rincian kelas |
|---|---|---:|---|
| Miscellaneous Symbols | U+2600–U+26FF | 256 | 255 So + 1 Sm |
| Dingbats | U+2700–U+27BF | 192 | 148 So + 14 P* + 30 No |
| Emoticons | U+1F600–U+1F64F | 80 | 80 So |
| Misc Symbols and Pictographs | U+1F300–U+1F5FF | 768 | 763 So + 5 Sk |
| Transport and Map Symbols | U+1F680–U+1F6FF | 118 | 118 So |
| Supplemental Symbols and Pictographs | U+1F900–U+1F9FF | 256 | 256 So |
| Symbols and Pictographs Extended-A | U+1FA70–U+1FAFF | 114 | 114 So |
| Mahjong Tiles | U+1F000–U+1F02F | 44 | 44 So |
| Domino Tiles | U+1F030–U+1F09F | 100 | 100 So |
| Playing Cards | U+1F0A0–U+1F0FF | 82 | 82 So |
| Regional Indicator (bendera) | U+1F1E6–U+1F1FF | 26 | So (di blok *Enclosed Alphanumeric Supplement*) |

Contoh verified: `😀` U+1F600 GRINNING FACE · `☀` U+2600 BLACK SUN WITH RAYS ·
`🌀` U+1F300 CYCLONE · `🚀` U+1F680 ROCKET · `❤` U+2764 HEAVY BLACK HEART ·
`❓` U+2753 BLACK QUESTION MARK ORNAMENT.

Komponen penulisan emoji yang **bukan** kelas simbol (catatan batas):
`‍` U+200D **Cf** ZWJ · `️` U+FE0F **Mn** VARIATION SELECTOR-16 ·
`⃣` U+20E3 **Me** COMBINING ENCLOSING KEYCAP. Emoji = gabungan
karakter (Sk/So + Cf/Mn) — bukan "satu karakter simbol".

## 7. Varian regional (overlap dengan tanda-baca — DITANDAI)

Bagian ini **tumpang tindih** dengan [`tanda-baca-dunia.md`](tanda-baca-dunia.md)
(kelas P*) dan §1b di sini (Sc) — daftar agar inventaris satu pintu:
- CJK: `。、《》「」【】` (P* → tanda-baca §5) + `￥ ＄ ￦` fullwidth (Sc → §1c).
- Arab: `،؛؟` (P* → tanda-baca §6) + `؋ ﷼` (Sc → §1c) + `٪؉` (Po).
- Ibrani: `׳ ״` (P* → tanda-baca §7).
- Kiril: memakai tanda Latin `«» „"` (P* → tanda-baca §8; blok Kiril P* = 0).
- Yunani: `; ·` U+037E/0387 (P* → tanda-baca §8) + `΄ ΅` (Sk → §3).

## 8. Batas kelas — yang TERLIHAT simbol tapi BUKAN S*

| Karakter | Kelas ARBITER | Nama Unicode | Fungsi |
|---|---|---|---|
| `µ` U+00B5 / `μ` U+03BC | **Ll** | MICRO SIGN / GREEK SMALL LETTER MU | berfungsi simbol satuan |
| `đ` U+0111 | **Ll** | LATIN SMALL LETTER D WITH STROKE | huruf Vietnam (bukan ₫!) |
| `ƒ` U+0192 | **Ll** | LATIN SMALL LETTER F WITH HOOK | berfungsi florin |
| `ª º` | **Lo/Ll** | FEMININE/MASCULINE ORDINAL INDICATOR | berfungsi simbol ordinal |
| `Ⅰ Ⅱ Ⅲ` U+2160+ | **Nl** | ROMAN NUMERAL ONE… | angka |
| `½ ⅓` | **No** | VULGAR FRACTION… | angka |
| `Rp` | **huruf (2 karakter)** | R + p | "simbol" rupiah non-standar |
| `& @ # %` | **Po** | AMPERSAND/…/PERCENT SIGN | tanda baca → file tanda-baca |
| `ℬ ℂ Ⅎ` | **Lu** | SCRIPT CAPITAL B… | huruf Letterlike |
| `° ℃` | **So** | DEGREE… | simbol → §2/§3 (ini memang S*) |

Aturan normalisasi: **jangan buang `L*`/`N*` saat "membersihkan simbol"** —
uji selalu dengan daftar jebakan [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).

## Referensi (sitasi)
- The Unicode Consortium — *The Unicode Standard* UCD 16.0.0
  (unicode.org/Public/UCD/latest/`:Blocks.txt`, `UnicodeData.txt`); kategori
  dijelaskan **UAX #44** (unicode.org/reports/tr44); peta blok: *Unicode Charts*
  (unicode.org/charts).
- Unicode CLDR — `common/main/root.xml` + `common/main/{en,id,vi,th,ru,tr,fil,hi,ar,ja,ko,zh,pl,he,fa}.xml`
  (unicode.org/cldr), diunduh 2026-12-10: simbol mata uang resmi per negara.
- ISO/IEC 10646 — padanan Unicode internasional.
- Batas kelas internal: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md)
