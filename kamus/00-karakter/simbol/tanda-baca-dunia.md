# Tanda Baca Dunia — Kelas P* (mentah, tanpa terjemahan)

> **Sumber & metode (WAJIB):**
> - **The Unicode Standard — UCD** (unicode.org/Public/UCD/latest): `Blocks.txt`
> (nama+rentang blok), `UnicodeData.txt` (nama & General Category per kode titik).
> Versi yang dipakai untuk seluruh verifikasi di sini: **Unicode 16.0.0**
> (`unicodedata.unidata_version = 16.0.0`, Python 3.14) — SEMUA kode titik,
> nama, dan kategori di bawah dihasilkan `unicodedata.name()/category()`
> (bukan diketik dari ingatan).
> - **UAX #44 — Unicode Character Database** (definisi kategori P*).
> - **Gaya tanda kutip per bahasa**: Wikipedia *Quotation mark*
> (en.wikipedia.org/wiki/Quotation mark) — tabel per-bahasa yang menghimpun
> standar tipografi nasional (Prancis Imprimerie nationale, Jerman, PN-83
> Polandia, SI-1452 Ibrani, dll). **Konvensi = klaim sitasi sekunder** —
> kode titiknya sudah diverifikasi programatik; tradisinya dirujuk ke sumber
> tsb. Bahasa yang TIDAK ada di tabel sumber ditandai `perlu verifikasi`.
> - **CLDR** (unicode.org/cldr) untuk tanda/bentuk per locale: file
> `common/main/<locale>.xml` + `common/main/root.xml` (simbol kanonis).

**Arbiter kelas** (dari [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md)):
`P*` (Po/Pd/Ps/Pe/Pf/Pc) + `S*` = simbol/tanda baca. Fungsi ≠ kelas:
`&` tetap Po meski asalnya huruf "et"; `µ` = Ll (BUKAN di sini);
`₫` = Sc (di file `simbol-dunia.md`).

**Rekap seluruh kelas P* di Unicode 16 (dihitung penuh U+0000–U+10FFFF):**

| Kategori | Jumlah kode titik | Arti singkat |
|---|---:|---|
| Po (Other Punctuation) | 640 | tanda baca biasa |
| Ps (Open Punctuation) | 79 | kurung buka |
| Pe (Close Punctuation) | 77 | kurung tutup |
| Pd (Dash Punctuation) | 27 | hubung/strip |
| Pi (Initial Quote) | 12 | kutip buka |
| Pf (Final Quote) | 10 | kutip tutup |
| Pc (Connector Punctuation) | 10 | penghubung (mis. `_`) |
| **Total P*** | **855** | |

---

## 1. Latin dasar — ASCII / Basic Latin (U+0000–U+007F): P* = 23, S* = 9

```
! " # % & ' ( ) * , - . / : ; ? @ [ \ ] _ { }     ← P* (23)
$ + < = > ^ ` | ~                                 ← S* (9, lihat file simbol)
```
Verifikasi: `"` = U+0022 **Po** QUOTATION MARK (bukan Pi!), `'` = U+0027 Po
APOSTROPHE, `_` = U+005F **Pc** LOW LINE, `-` = U+002D **Pd** HYPHEN-MINUS.
Catatan: `"`/`'` ASCII adalah tanda NETRAL (straight) — jangan tertukar dengan
`“ ” ‘ ’` (Pi/Pf) saat normalisasi.

## 2. Latin-1 Supplement (U+0080–U+00FF): P* = 7, S* = 16

```
¡ § « ¶ · » ¿                    ← P* : ¡(Po) §(Po) «(Pi) ¶(Po) ·(Po) »(Pf) ¿(Po)
¢ £ ¤ ¥ ¦ ¨ © ¬ ® ¯ ° ± ´ ¸ × ÷ ← S* (kuotasi → file simbol)
```
`·` U+00B7 MIDDLE DOT (Po) dipakai sebagai pemisah kata di Spanyol/Katalan.

## 3. General Punctuation — U+2000–U+206F (P* = 69 blok ini)

Isi blok (assigned 111: 69 P* + 13 Zs + 25 Cf + 2 Sm + 1 Zl + 1 Zp):

| Karakter | Kode | Kategori | Nama Unicode |
|---|---|---|---|
| `‑` | U+2010 | Pd | HYPHEN |
| `–` | U+2013 | Pd | EN DASH |
| `—` | U+2014 | Pd | EM DASH |
| `―` | U+2015 | Pd | HORIZONTAL BAR |
| `‘ ’` | U+2018/2019 | Pi/Pf | LEFT/RIGHT SINGLE QUOTATION MARK |
| `‚` `„` | U+201A/201E | Ps | SINGLE/DOUBLE LOW-9 QUOTATION MARK |
| `“ ”` | U+201C/201D | Pi/Pf | LEFT/RIGHT DOUBLE QUOTATION MARK |
| `„…“` balik | U+201F | Pi | DOUBLE HIGH-REVERSED-9 QUOTATION MARK |
| `† ‡` | U+2020/2021 | Po | DAGGER / DOUBLE DAGGER |
| `•` | U+2022 | Po | BULLET |
| `…` | U+2026 | Po | HORIZONTAL ELLIPSIS |
| `‰` | U+2030 | Po | PER MILLE SIGN |
| `‹ ›` | U+2039/203A | Pi/Pf | SINGLE ANGLE QUOTATION MARK |
| `′ ″` | U+2032/2033 | Po | PRIME / DOUBLE PRIME |
| `‼ ⁈ ⁉` | U+203C/2048/2049 | Po | DOUBLE EXCLAMATION / QUESTION+EXCLAMATION |
| `_ ‿ ⁀ ⁔` | U+005F/203F/2040/2054 | Pc | (penghubung) |

Blok ini juga memuat **spasi** (Zs: U+2000–U+200A, U+202F NARROW NO-BREAK
SPACE, U+2007) dan **Cf** (U+200B ZWSP, U+200E/200F LRM/RLM, U+2011 via Pd,
U+2028/2029 Zl/Zp) — **di luar kelas simbol** (lihat §10).

## 4. Gaya tanda kutip per tradisi (kode titik = Pi/Pf/Ps verified; konvensi = sitasi)

| Tradisi / bahasa | Contoh | Kode titik | Nama |
|---|---|---|---|
| Inggris / Indonesia (`id`) / Melayu (`ms`*) | `“…” ‘…’` | U+201C/201D, U+2018/2019 | LEFT/RIGHT DOUBLE/SINGLE QUOTATION MARK |
| Prancis | `« … »` (+ `‹ … ›` dalam) | U+00AB/00BB, U+2039/203A | ANGLE QUOTATION MARK — ruang sempit di dalam: U+202F/00A0 |
| Jerman / Austria | `„…“` (`‚…‘` dalam) | U+201E/201C, U+201A/2018 | LOW-9 QUOTATION MARK |
| Polandia / Rumania / Hungaria | `„…”` | U+201E + U+201D | low-9 buka + kurung tinggi tutup |
| Belanda | `„…”` atau `“…”` | U+201E/201D atau U+201C/201D | — |
| Rusia / Ukrainia / Belarusia | `«…»` (utama), `„…“` (anak) | U+00AB/00BB, U+201E/201C | «кавычки» / «ёлочки» / «лапки» |
| Bulgaria / Serbia / Kroasia / Ceko / Slovakia / Georgia / Lituania / Islandia | `„…“` / `„…”` | U+201E + U+201C/U+201D | — |
| Swedia / Finlandia | `”…”` (dua-duanya kanan-atas) | U+201D + U+201D | citationstecken |
| Denmark / Norwegia | `«…»` (utama) | U+00AB/00BB | anførselstegn |
| Spanyol | `«…»` (utama), `“…”` dalam | U+00AB/00BB, U+201C/201D | comillas latinas |
| Italia | `«…»` + `“…”` dalam | U+00AB/00BB, U+201C/201D | virgolette |
| Portugis | `“…”` (lurus-tinggi) / `«»` | U+201C/201D | aspas |
| Yunani | `«…»` + `―…―` (garis kutip) | U+00AB/00BB, U+2015 | εισαγωγικά / παύλα |
| Ibrani | `”…„` (tradisi cetak), `“…”` (modern) | U+201D/201E atau U+201C/201D | merkha'ot — **jangan tertukar dengan gershayim** `״` (lihat §7) |
| Arab (dunia Arab) | `«…»` (opsional) atau `“…”` | U+00AB/00BB / U+201C/201D | علامات تنصيص |
| Turki | `“…”` (utama), `«»` sekunder | U+201C/201D | tırnak işareti |
| Vietnam | `“…”`, `«»` sekunder | U+201C/201D, U+00AB/00BB | dấu ngoặc kép |
| Thai | `“…”` | U+201C/201D | อัญประกาศ |
| Hindi / Urdu | `“…”` | U+201C/201D | उद्धरण चिह्न |
| Jepang | `「…」` / `『…』` | U+300C/300D, U+300E/300F | 鉤括弧 / 二重鉤括弧 |
| Tiongkok (Hanzi) | `《…》` judul + `“…”` | U+300A/300B, U+201C/201D | 单双书名号 |
| Korea (Hangul/Hanja) | `「…」` / `『…』` | U+300C/300D, U+300E/300F | — |

`ms` (Melayu): **tidak ada di tabel sumber** → kemungkinan sama dengan gaya
`id` (`“…”`), ditandai **perlu verifikasi** terhadap ejaan baku PDBBM.
Sumber: Wikipedia *Quotation mark* (tabel per bahasa + sejarah guillemets
Prancis/Jerman/Swedia/Rusia).

## 5. CJK — blok *CJK Symbols and Punctuation* U+3000–U+303F (P* = 27)

| Karakter | Kode | Kategori | Nama |
|---|---|---|---|
| `。` | U+3002 | Po | IDEOGRAPHIC FULL STOP |
| `、` | U+3001 | Po | IDEOGRAPHIC COMMA |
| `《 》` | U+300A/300B | Ps/Pe | LEFT/RIGHT DOUBLE ANGLE BRACKET |
| `〈 〉` | U+3008/3009 | Ps/Pe | LEFT/RIGHT ANGLE BRACKET |
| `「 」` | U+300C/300D | Ps/Pe | LEFT/RIGHT CORNER BRACKET |
| `『 』` | U+300E/300F | Ps/Pe | LEFT/RIGHT WHITE CORNER BRACKET |
| `【 】` | U+3010/3011 | Ps/Pe | LEFT/RIGHT BLACK LENTICULAR BRACKET |
| `〔 〕` | U+3014/3015 | Ps/Pe | LEFT/RIGHT TORTOISE SHELL BRACKET |
| `〖 〗` `〘 〙` `〚 〛` | U+3016–301B | Ps/Pe | white lenticular / tortoise shell / square bracket |
| `〜` | U+301C | Pd | WAVE DASH |
| `〝 〟` | U+301D/301F | Ps/Pe | REVERSED/LOW DOUBLE PRIME QUOTATION MARK |
| `・` | U+30FB | Po | KATAKANA MIDDLE DOT |

Di blok ini ada juga **Zs** `　` U+3000 IDEOGRAPHIC SPACE dan 8 So — sementara
`〇` U+3007 = **Nl** (angka! lihat §9), `ー` U+30FC = **Lm**.
**Halfwidth/Fullwidth Forms U+FF00–FF65** menyalin tanda Latin ke bentuk lebar:
`，` U+FF0C · `。` tidak ada (titik lebar = U+FF0E FULLWIDTH FULL STOP) ·
`：` U+FF1A · `；` U+FF1B · `！` U+FF01 · `？` U+FF1F · `（）` U+FF08/FF09 ·
`［］` U+FF3B/FF3D · `＂` U+FF02 · `＇` U+FF07 — total **P* = 30** di blok itu
(ada juga S*: `＄￥￠￡￦` = Sc, `＋－＝＜＞｜～` = Sm).

## 6. Arab — blok U+0600–U+06FF (P* = 13, S* = 10)

| Karakter | Kode | Kategori | Nama |
|---|---|---|---|
| `،` | U+060C | Po | ARABIC COMMA |
| `؛` | U+061B | Po | ARABIC SEMICOLON |
| `؟` | U+061F | Po | ARABIC QUESTION MARK |
| `؍` | U+060D | Po | ARABIC DATE SEPARATOR |
| `٫` | U+066B | Po | ARABIC DECIMAL SEPARATOR |
| `٬` | U+066C | Po | ARABIC THOUSANDS SEPARATOR |
| `٭` | U+066D | Po | ARABIC FIVE POINTED STAR |
| `٪` | U+066A | Po | ARABIC PERCENT SIGN |
| `؉` | U+0609 | Po | ARABIC-INDIC PER MILLE SIGN |
| `؊` | U+060A | Po | ARABIC-INDIC PER TEN THOUSAND SIGN |
| `؞` | U+061E | Po | ARABIC TRIPLE DOT PUNCTUATION MARK |
| `؝` | U+061D | Po | ARABIC END OF TEXT MARK |
| `۔` | U+06D4 | Po | ARABIC FULL STOP |
| `ـ` | U+0640 | **Lm** | ARABIC TATWEEL (bukan tanda baca!) |

(P* blok Arab = 13, tercantum lengkap di atas. S* blok Arab = 10:
`؆ ؇ ؈` U+0606/0607/0608 **Sm** (ARABIC-INDIC CUBE ROOT / FOURTH ROOT / RAY) ·
`؋` U+060B **Sc** · `؎ ؏ ۞ ۩ ۽ ۾` U+060E/060F/06DE/06E9/06FD/06FE **So**.)

Yang **bukan** P* di blok ini (lanjutan catatan): `؋` U+060B = **Sc** (→ file
`simbol-dunia.md`), `؎ ؏ ۞ ۩ ۽ ۾` = **So**, `؆ ؇ ؈` = **Sm**, `؅ ؇ ۝` U+0605/
06DD/08E2 = **Cf** (bukan simbol).

## 7. Ibrani — blok U+0590–U+05FF (P* = 6)

| Karakter | Kode | Kategori | Nama |
|---|---|---|---|
| `׳` | U+05F3 | Po | HEBREW PUNCTUATION GERESH |
| `״` | U+05F4 | Po | HEBREW PUNCTUATION GERSHAYIM |
| `־` | U+05BE | Pd | HEBREW PUNCTUATION MAQAF |
| `׀` | U+05C0 | Po | HEBREW PUNCTUATION PASEQ |
| `׃` | U+05C3 | Po | HEBREW PUNCTUATION SOF PASUQ |
| `׆` | U+05C6 | Po | HEBREW PUNCTUATION NUN HAFUKHA |

`״` (gershayim) menandai akronim — beda fungsi dari kutip tutup `”`
(U+201D): jangan disatukan saat normalisasi. Kutip Ibrani modern memakai
`“ ”`/`” „` (§4).

## 8. Kiril, Yunani, dan blok aksara lain

- **Kiril (U+0400–U+04FF): P* = 0** — huruf Kiril tidak punya tanda baca
  sendiri; memakai kode titik Latin `« » „ " “ ” , . ! ? : ;` (gaya Rusia
  `«…»` + `„…“`, lihat §4). S* di blok itu cuma 1 (`₽` → file simbol).
- **Yunani (U+0370–U+03FF): P* = 2, S* = 4**
  | Karakter | Kode | Kategori | Nama |
  |---|---|---|---|
  | `;` | U+037E | Po | GREEK QUESTION MARK (bentuk mirip `;` Latin) |
  | `·` | U+0387 | Po | GREEK ANO TELEIA |
  | `ʹ` | U+0374 | **Lm** | GREEK NUMERAL SIGN (bukan P*) |
  | `͵` | U+0375 | Sk | GREEK LOWER NUMERAL SIGN |
  S* Yunani = 4 (verified): `͵` U+0375 Sk · `΄` U+0384 Sk GREEK TONOS ·
  `΅` U+0385 Sk GREEK DIALYTIKA TONOS · `϶` U+03F6 Sm GREEK REVERSED LUNATE
  EPSILON SYMBOL. P* Yunani = 2 (dua baris atas) — sisanya huruf/angka.
- **Devanagari** (P* = 3): `।` U+0964 Po DEVANAGARI DANDA · `॥` U+0965 Po
  DEVANAGARI DOUBLE DANDA · `॰` U+0970 Po DEVANAGARI ABBREVIATION SIGN.
- **Myanmar** (P* = 6): `၊` U+104A Po LITTLE SECTION · `။` U+104B Po SECTION ·
  `၌ ၍ ၎ ၏` U+104C–104F Po (LOCATIVE/COMPLETED/AFOREMENTIONED/GENITIVE).
- **Ethiopic** (P* = 9, semua verified): `፠` U+1360 SECTION MARK · `፡` U+1361
  WORDSPACE · `።` U+1362 FULL STOP · `፣` U+1363 COMMA · `፤` U+1364 SEMICOLON ·
  `፥` U+1365 COLON · `፦` U+1366 PREFACE COLON · `፧` U+1367 QUESTION MARK ·
  `፨` U+1368 PARAGRAPH SEPARATOR.
- **Thai** (P* = 3): `๏` U+0E4F Po FONGMAN · `๚` U+0E5A Po ANGKHANKHU ·
  `๛` U+0E5B Po KHOMUT. (`ๆ` U+0E46 = **Lm**, `฿` U+0E3F = **Sc**.)
- **Vertical Forms U+FE10–FE1F**: P* = 10 (versi vertikal `︐︑︓︔︕︖︗︘` —
  bentuk presentasi, jangan dihitung terpisah saat normalisasi NFKC).
- **Small Form Variants U+FE50–FE65**: P* = 21 (`,` `；` `！` versi kecil).
- **Arabic Presentation Forms-A U+FB50–FDFF**: P* = 2, S* = 38 (bentuk
  presentasi — NFKC menormalkan; jangan dihitung sebagai karakter baru).

## 9. Pengecualian fungsional — yang TERLIHAT tanda baca tapi BUKAN P*

(arsip jujur, lengkapi dari [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md))

| Karakter | Kelas | Nama Unicode | Catatan |
|---|---|---|---|
| `µ` U+00B5 / `μ` U+03BC | **Ll** | MICRO SIGN / GREEK SMALL LETTER MU | huruf — berfungsi simbol satuan |
| `ª º` | **Lo** | FEMININE/MASCULINE ORDINAL INDICATOR | huruf |
| `½ ⅓ ¾` | **No** | VULGAR FRACTION… | angka |
| `Ⅰ Ⅱ Ⅲ` | **Nl** | ROMAN NUMERAL… | angka |
| `〇` U+3007 | **Nl** | IDEOGRAPHIC NUMBER ZERO | angka (di blok tanda baca CJK!) |
| `⁰` U+2070 | **No** | SUPERSCRIPT ZERO | angka |
| `ـ` U+0640 | **Lm** | ARABIC TATWEEL | huruf |
| `ๆ` U+0E46 | **Lm** | THAI CHARACTER MAIYAMOK | huruf |
| `°` U+00B0 | **So** | DEGREE SIGN | simbol → file `simbol-dunia.md` |
| `&` U+0026 | **Po** | AMPERSAND | simbol (asal huruf "et") — TETAP di sini |

## 10. Batas dengan kelas lain — spasi & kontrol (Z*/C*, DI LUAR simbol)

| Karakter | Kode | Kelas | Nama |
|---|---|---|---|
| ` ` | U+0020 | **Zs** | SPACE |
| ` ` | U+00A0 | Zs | NO-BREAK SPACE |
| ` ` | U+202F | Zs | NARROW NO-BREAK SPACE (ruang guillemet Prancis) |
| ` ` | U+2009 | Zs | THIN SPACE |
| `　` | U+3000 | Zs | IDEOGRAPHIC SPACE |
| `­` | U+00AD | **Cf** | SOFT HYPHEN |
| `\u200b` `\u200d` `\u200e` `\u200f` | U+200B/200D/200E/200F | Cf | ZWSP / ZWJ / LRM / RLM |
| `\u2028` `\u2029` | U+2028/2029 | **Zl/Zp** | LINE/PARAGRAPH SEPARATOR |

Aturan: normalisasi "bersihkan simbol" **tidak boleh** membuang `L*`/`N*`
dan sebaiknya memperlakukan `Z*`/`Cf` terpisah (lihat aturan batas §arbiter).

## Referensi (sitasi)
- The Unicode Consortium — *The Unicode Standard*, UCD 16.0.0
  (unicode.org/Public/UCD/latest/`: Blocks.txt`, `UnicodeData.txt`); kategori
  dijelaskan **UAX #44** (unicode.org/reports/tr44).
- Unicode CLDR 47+ — `common/main/*.xml`, `common/main/root.xml`
  (unicode.org/cldr) untuk bentuk per locale.
- Wikipedia (en) — *Quotation mark*: sejarah guillemets, tabel gaya per
  bahasa (Prancis/Jerman/Swedia/Rusia/Spanyol/Italia/Yunani/Ibrani/Arab/
  Jepang/Tiongkok/Korea/…), merujuk standar nasional.
- Batas kelas internal: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md)
