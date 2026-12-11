# Angka · DIGIT DUNIA (kelas `Nd`) — mentah, tanpa terjemahan

> **Sumber & metode verifikasi (wajib baca sebelum memakai daftar ini)**
> - **UCD 18.0.0** — `Blocks.txt`, `UnicodeData.txt`, `Scripts.txt` dari
> `https://www.unicode.org/Public/UCD/latest/ucd/` (diunduh + diparse 2026-12-10).
> **Semua kode titik di bawah keluaran parser** (kolom kategori `UnicodeData.txt`,
> properti `Script` dari `Scripts.txt`) — bukan ditulis dari ingatan.
> - **CLDR** — `common/supplemental/numberingSystems.xml` (78 sistem bertipe `numeric`
> + 19 `algorithmic`) dan `cldr-json/cldr-numbers-full` (repo `unicode-org/cldr-json`)
> untuk `defaultNumberingSystem` / `native` per locale.
> - **Catatan versi jujur**: `unicodedata` pada venv Python = **Unicode 16.0.0**
> →1.911 titik `N*` (Nd 760 / Nl 236 / No 915). UCD **18.0.0** = **2.247** titik
> `N*` (Nd 770 / Nl 562 / No 915). Selisih **336** titik = penambahan Unicode 17/18
> (Archaic Cuneiform Numerals 311, digit Tolong Siki 10, tanda kuneiform lain 15).
> Karena itu daftar ini disusun dari UCD 18.0.0, bukan dari `unicodedata` venv.
> - Aturan kelas: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md) →
> `N*` (`Nd`/`Nl`/`No`) = **angka**.

## 1. Rekap hasil scan (UCD 18.0.0)

| Kelas | Titik kode | Blok berisi | Isi |
|---|---|---|---|
| **Nd** digit | **770** | 69 | **77 set** × 10 digit (0–9) |
| **Nl** angka lain | **562** | 10 | romawi, kuneiform, Hangzhou, Bamum, Gothic, dsb. |
| **No** non-digit | **915** | 55 | pecahan, superskrip/subskrip, angka berlingkaran, angka kuno |
| **Σ `N*`** | **2.247** | **119 blok unik** | |

- Cross-check: CLDR punya **78 sistem `numeric`** → **77 di antaranya identik dengan set Nd
  di bawah** (dicek per titik awal, `0` tidak ada yang hilang), sisanya `hanidec`
  yang bukan `Nd` (lihat jebakan §4).
- **Eropa, Amerika, Oseania: 0 set digit lokal** — tidak ada titik `Nd` yang terpetakan
  ke kawasan itu (data: tidak ada blok `Nd` selain `latn`/`fullwide`/matematika).
  Eropa memakai `latn`; angka kuno Eropa berkelas `Nl`/`No` → [`bilangan-lokal.md`](bilangan-lokal.md).

## 2. Digit standar dunia (9 set)

Sumber: blok *Basic Latin*, *Halfwidth and Fullwidth Forms*, *Symbols for Legacy Computing*,
*Mathematical Alphanumeric Symbols* (UCD 18.0.0) + id CLDR.

| CLDR | Blok | Rentang | Nama awal (UCD) | Catatan |
|---|---|---|---|---|
| `latn` | Basic Latin | **U+0030–U+0039** | DIGIT ZERO–DIGIT NINE | dipakai mayoritas negara (termasuk seluruh bahasa Latin kita) |
| `fullwide` | Halfwidth and Fullwidth Forms | **U+FF10–U+FF19** | FULLWIDTH DIGIT ZERO–NINE | digit lebar-penuh utk teks CJK (`０１２…`) |
| `outlined` | Symbols for Legacy Computing Supplement | **U+1CCF0–U+1CCF9** | OUTLINED DIGIT ZERO–NINE | pelengkap komputasi lama |
| `segment` | Symbols for Legacy Computing | **U+1FBF0–U+1FBF9** | SEGMENTED DIGIT ZERO–NINE | pelengkap komputasi lama |
| `mathbold` | Mathematical Alphanumeric Symbols | **U+1D7CE–U+1D7D7** | MATHEMATICAL BOLD DIGIT … | notasi matematika |
| `mathdbl` | idem | **U+1D7D8–U+1D7E1** | MATHEMATICAL DOUBLE-STRUCK … | idem |
| `mathsans` | idem | **U+1D7E2–U+1D7EB** | MATHEMATICAL SANS-SERIF … | idem |
| `mathsanb` | idem | **U+1D7EC–U+1D7F5** | MATHEMATICAL SANS-SERIF BOLD … | idem |
| `mathmono` | idem | **U+1D7F6–U+1D7FF** | MATHEMATICAL MONOSPACE … | idem |

## 3. Digit lokal per kawasan (68 set non-universal)

Sumber tiap baris: **UCD 18.0.0** (blok + rentang + nama) · **CLDR** `numberingSystems.xml`
(id sistem) · **Scripts.txt** (nama aksara). Kolom `0` = karakter digit-nol (hasil `chr()`).

### 3a. Asia Selatan & anak benua India — 34 set

| Aksara (Script) | Blok | Rentang | CLDR | `0` |
|---|---|---|---|---|
| Devanagari | Devanagari | U+0966–U+096F | `deva` | ० |
| Bengali | Bengali | U+09E6–U+09EF | `beng` | ০ |
| Gurmukhi | Gurmukhi | U+0A66–U+0A6F | `guru` | ੦ |
| Gujarati | Gujarati | U+0AE6–U+0AEF | `gujr` | ૦ |
| Oriya | Oriya | U+0B66–U+0B6F | `orya` | ୦ |
| Tamil | Tamil | U+0BE6–U+0BEF | `tamldec` | ௦ |
| Telugu | Telugu | U+0C66–U+0C6F | `telu` | ౦ |
| Kannada | Kannada | U+0CE6–U+0CEF | `knda` | ೦ |
| Malayalam | Malayalam | U+0D66–U+0D6F | `mlym` | ൦ |
| Sinhala | Sinhala | U+0DE6–U+0DEF | `sinh` | ෦ |
| Limbu | Limbu | U+1946–U+194F | `limb` | ᥆ |
| Lepcha | Lepcha | U+1C40–U+1C49 | `lepc` | ᱀ |
| Ol Chiki | Ol Chiki | U+1C50–U+1C59 | `olck` | ᱐ |
| Meetei Mayek | Meetei Mayek | U+ABF0–U+ABF9 | `mtei` | ꯰ |
| Brahmi | Brahmi | U+11066–U+1106F | `brah` | 𑁦 |
| Sora Sompeng | Sora Sompeng | U+110F0–U+110F9 | `sora` | 𑃰 |
| Chakma | Chakma | U+11136–U+1113F | `cakm` | 𑄶 |
| Sharada | Sharada | U+111D0–U+111D9 | `shrd` | 𑇐 |
| Khudawadi | Khudawadi | U+112F0–U+112F9 | `sind` | 𑋰 |
| Newa | Newa | U+11450–U+11459 | `newa` | 𑑐 |
| Tirhuta | Tirhuta | U+114D0–U+114D9 | `tirh` | 𑓐 |
| Modi | Modi | U+11650–U+11659 | `modi` | 𑙐 |
| Takri | Takri | U+116C0–U+116C9 | `takr` | 𑛀 |
| Ahom | Ahom | U+11730–U+11739 | `ahom` | 𑜰 |
| Warang Citi | Warang Citi | U+118E0–U+118E9 | `wara` | 𑣠 |
| Dives Akuru | Dives Akuru | U+11950–U+11959 | `diak` | 𑥐 |
| Sunuwar | Sunuwar | U+11BF0–U+11BF9 | `sunu` | 𑯰 |
| Bhaiksuki | Bhaiksuki | U+11C50–U+11C59 | `bhks` | 𑱐 |
| Masaram Gondi | Masaram Gondi | U+11D50–U+11D59 | `gonm` | 𑵐 |
| Gunjala Gondi | Gunjala Gondi | U+11DA0–U+11DA9 | `gong` | 𑶠 |
| Gurung Khema | Gurung Khema | U+16130–U+16139 | `gukh` | 𖄰 |
| Kirat Rai | Kirat Rai | U+16D70–U+16D79 | `krai` | 𖵰 |
| Wancho | Wancho | U+1E2F0–U+1E2F9 | `wcho` | 𞋰 |
| Nag Mundari | Nag Mundari | U+1E4F0–U+1E4F9 | `nagm` | 𞓰 |

*Catatan jumlah (anti-dobel):* set yang penempatan kawasannya belum pasti
(Saurashtra, Ol Onal, Tolong Siki, Garay, Mro, Tangsa, Hanifi Rohingya) dipisah ke §3f.
Total tetap **77 set** = 34 (§3a) + 19 (§3b) + 2 (§3c) + 4 (§3d) + 2 (§3e) + 7 (§3f) + 9 (§2).

### 3b. Asia Tenggara — 19 set

| Aksara (Script) | Blok | Rentang | CLDR | `0` |
|---|---|---|---|---|
| Thai | Thai | **U+0E50–U+0E59** | `thai` | ๐ |
| Lao | Lao | U+0ED0–U+0ED9 | `laoo` | ໐ |
| Myanmar | Myanmar | U+1040–U+1049 | `mymr` | ၀ |
| Myanmar (Shan) | Myanmar | U+1090–U+1099 | `mymrshan` | ႐ |
| Myanmar (Tai Laing) | Myanmar Extended-B | U+A9F0–U+A9F9 | `mymrtlng` | ꧰ |
| Myanmar (Pao) | Myanmar Extended-C | U+116D0–U+116D9 | `mymrpao` | 𑛐 |
| Myanmar (Eastern Pwo Karen) | Myanmar Extended-C | U+116DA–U+116E3 | `mymrepka` | 𑛚 |
| Khmer | Khmer | U+17E0–U+17E9 | `khmr` | ០ |
| Tai Tham (Hora) | Tai Tham | U+1A80–U+1A89 | `lana` | ᪀ |
| Tai Tham (Tham) | Tai Tham | U+1A90–U+1A99 | `lanatham` | ᪐ |
| New Tai Lue | New Tai Lue | U+19D0–U+19D9 | `talu` | ᧐ |
| Balinese | Balinese | U+1B50–U+1B59 | `bali` | ᭐ |
| Sundanese | Sundanese | U+1BB0–U+1BB9 | `sund` | ᮰ |
| Javanese | Javanese | U+A9D0–U+A9D9 | `java` | ꧐ |
| Kayah Li | Kayah Li | U+A900–U+A909 | `kali` | ꤀ |
| Cham | Cham | U+AA50–U+AA59 | `cham` | ꩐ |
| Kawi | Kawi | U+11F50–U+11F59 | `kawi` | 𑽐 |
| Pahawh Hmong | Pahawh Hmong | U+16B50–U+16B59 | `hmng` | 𖭐 |
| Nyiakeng Puachue Hmong | Nyiakeng Puachue Hmong | U+1E140–U+1E149 | `hmnp` | 𞅀 |

### 3c. Dunia Arab — 2 set

| Aksara | Blok | Rentang | CLDR | `0` |
|---|---|---|---|---|
| Arabic (Arabic-Indic) | Arabic | **U+0660–U+0669** | `arab` | ٠ |
| Arabic (Extended) | Arabic | **U+06F0–U+06F9** | `arabext` | ۰ |

### 3d. Afrika — 4 set

| Aksara | Blok | Rentang | CLDR | `0` |
|---|---|---|---|---|
| NKo | NKo | U+07C0–U+07C9 | `nkoo` | ߀ |
| Vai | Vai | U+A620–U+A629 | `vaii` | ꘠ |
| Osmanya | Osmanya | U+104A0–U+104A9 | `osma` | 𐒠 |
| Adlam | Adlam | U+1E950–U+1E959 | `adlm` | 𞥐 |

### 3e. Asia Tengah & Dataran Tinggi — 2 set

| Aksara | Blok | Rentang | CLDR | `0` |
|---|---|---|---|---|
| Tibetan | Tibetan | U+0F20–U+0F29 | `tibt` | ༠ |
| Mongolian | Mongolian | U+1810–U+1819 | `mong` | ᠐ |

### 3f. Perbatasan / penempatan kawasan **perlu verifikasi** — 7 set

| Aksara | Blok | Rentang | CLDR | `0` | Catatan |
|---|---|---|---|---|---|
| Hanifi Rohingya | Hanifi Rohingya | U+10D30–U+10D39 | `rohg` | 𐴰 | Rohingya (Myanmar/Bangladesh) — kawasan **perlu verifikasi** |
| Garay | Garay | U+10D40–U+10D49 | `gara` | 𐵀 | bahasa/kawasan **perlu verifikasi** |
| Mro | Mro | U+16A60–U+16A69 | `mroo` | 𖩠 | Bangladesh/Myanmar — **perlu verifikasi** |
| Tangsa | Tangsa | U+16AC0–U+16AC9 | `tnsa` | 𖫀 | India/Myanmar — **perlu verifikasi** |
| Tolong Siki | Tolong Siki | U+11DE0–U+11DE9 | `tols` | 𑷠 | digit **baru Unicode 17/18** — **perlu verifikasi** |
| Saurashtra | Saurashtra | U+A8D0–U+A8D9 | `saur` | ꣐ | India — kawasan **perlu verifikasi** |
| Ol Onal | Ol Onal | U+1E5F1–U+1E5FA | `onao` | 𞗱 | **perlu verifikasi** |

> Jujur: pengelompokan kawasan pada §3a–§3e adalah **taksiran penulis** atas nama aksara;
> properti `Script`-nya sendiri sudah diverifikasi dari `Scripts.txt`. Yang menandai
> "perlu verifikasi" jangan dipakai sebagai fakta sampai dicek ke sumber aksara masing-masing.

## 4. Jebakan batas kelas & rentang (hasil cek programatik — WAJIB sebelum mengutip)

| Klaim yang sering keliru | Fakta hasil parse UCD 18.0.0 |
|---|---|
| "digit Thai U+0E50–U+0E5F" | digit = **U+0E50–U+0E59**; U+0E5A–U+0E5B ANGKHANKHU/KHOMUT = **`Po`**; U+0E5C–U+0E5F = **`Cn`** (tak berawak) |
| "superskrip U+2070–U+2079" | `No` hanya **U+2070, U+2074–U+2079**; U+2071 & U+207F = **`Lm`** (huruf!); U+2072–U+2073 = `Cn`; ditambah **U+00B2, U+00B3, U+00B9** di Latin-1 |
| "subskrip U+2080–U+2089" | **benar** — 10 titik `No` penuh |
| "romawi U+2160–U+2188" | `Nl` hanya **U+2160–U+2182** (35) + **U+2185–U+2188** (4) = **39**; **U+2183 = `Lu`**, **U+2184 = `Ll`** (huruf!) |
| "pecahan U+00BC–U+00BF" | `No` hanya **U+00BC–U+00BE**; U+00BF `¿` = **`Po`** |
| `⁄` U+2044 FRACTION SLASH | kelasnya **`Sm`** — bukan angka, bukan `Po` |
| `−` U+2212 MINUS SIGN / `-` U+002D | **`Sm`** / **`Pd`** — bukan angka (jangan ikut "dibersihkan" sbg angka, dan jangan dianggap angka) |
| `٫` U+066B / `٬` U+066C | **`Po`** (pemisah desimal/ribuan Arab) — bukan angka |
| `hanidec` CLDR `〇一二三四五六七八九` | hanya **U+3007 `〇` = `Nl`**; `一二三…` = **`Lo`** (huruf) → aturan arbiter: kelas tetap huruf + anotasi "berfungsi sebagai angka" |
| Blok Myanmar cuma 1 set digit | ada **5 set**: `mymr` 1040, `mymrshan` 1090, `mymrtlng` A9F0, `mymrpao` 116D0, `mymrepka` 116DA |
| Digit di U+A4F0–U+A4F9 (Lisu) | **bukan digit** — huruf Lisu (`Lo`/`Lm`). Jangan diklaim sebagai angka |
| "digit Osage U+104A0" | bloknya **Osmanya** — nama UCD: `OSMANYA DIGIT ZERO` |
| "digit New Tai Lue U+1946" | U+1946 = **LIMBU** digit (blok Limbu); New Tai Lue = **U+19D0–U+19D9** |
| `½` vs `1/3` (dari arbiter) | `½` = **`No` tunggal** (U+00BD) vs `1/3` = digit + tanda — normalisasi pecahan harus tahu mana yang dipakai |

## 5. Peta pemakaian per bahasa kita — digit **default** vs **native** (CLDR)

Sumber: `cldr-json/cldr-numbers-full` (`defaultNumberingSystem` + `otherNumberingSystems.native`),
dicek 2026-12-10. **`latn` = U+0030–U+0039.**

| Kode | Bahasa | Digit DEFAULT (CLDR) | Sistem `native` | Blok native | Catatan |
|---|---|---|---|---|---|
| **ms** | Melayu | `latn` | `latn` | U+0030–0039 | — |
| **tl** | Filipina | `latn` (berkas CLDR = `fil`) | `latn` | U+0030–0039 | `tl` tidak ada di CLDR → pakai `fil` (**perlu verifikasi** pemakaian `tl`) |
| **tet** | Tetum | `latn` (akar root) | `latn` | U+0030–0039 | **tidak ada berkas CLDR `tet`** → **perlu verifikasi** |
| **vi** | Vietnam | `latn` | `latn` | U+0030–0039 | — |
| **tr** | Turki | `latn` | `latn` | U+0030–0039 | — |
| **ru** | Rusia | `latn` | `latn` | U+0030–0039 | — |
| **ja** | Jepang | `latn` | `latn` | U+0030–0039 | — |
| **ko** | Korea | `latn` | `latn` | U+0030–0039 | — |
| **zh** | Tionghoa | `latn` | **`hanidec`** | U+3007 (Nl) + CJK (Lo) | sistem `hanidec` mayoritas berkelas `Lo` — lihat §4 |
| **hi** | Hindi | `latn` | **`deva`** | U+0966–U+096F | pola kelompok `#,##,##0.###` |
| **ar** | Arab | `latn` | **`arab`** | U+0660–U+0669 | `arabext` U+06F0 utk fa/ur; default `latn` utk `ar` = fakta CLDR (lihat sitasi CLDR-17553) |
| **th** | Thailand | `latn` | **`thai`** | U+0E50–U+0E59 | pemisah sama (`.` `,`) untuk kedua sistem |
| **my** | Burma | **`mymr`** ⚠ | `mymr` | U+1040–U+1049 | **satu-satunya bahasa kita yang digit default-nya bukan `latn`** |
| **km** | Khmer | `latn` | **`khmr`** | U+17E0–U+17E9 | sistem `khmr`: desimal `,` / kelompok `.` — **berbeda** dari `latn` (`.` / `,`); terverifikasi langsung di `km.xml` |
| **lo** | Lao | `latn` | **`laoo`** | U+0ED0–U+0ED9 | kedua sistem memakai desimal `,` / kelompok `.` |
| **bn** | Bengali | **`beng`** ⚠ | `beng` | U+09E6–U+09EF | pola `#,##,##0.###` |

⚠ = default CLDR bukan `latn` → normalisasi wajib memutuskan digit mana yang dipakai backend.

## 6. Sitasi

- **The Unicode Consortium** — *Unicode Standard* UCD 18.0.0: `Blocks.txt`, `UnicodeData.txt`,
  `Scripts.txt` (`unicode.org/Public/UCD/latest/ucd/`) · Data Files & Charts ReadMe (versi 18.0.0).
- **ISO/IEC 10646** — padanan internasional Unicode (rujukan silang kelas karakter).
- **Unicode CLDR** — `common/supplemental/numberingSystems.xml` (78 sistem `numeric`,
  19 `algorithmic`), `cldr-json/cldr-numbers-full` (`defaultNumberingSystem`,
  `otherNumberingSystems.native`, `symbols`, pola desimal) — repo `unicode-org/cldr-json`.
- **CLDR-17553** (Unicode Jira) & **CLDR charts** `…/charts/48/summary/ar.html` —
  default `ar` = `latn`, `native` = `arab` (dipakai sebagai dasar §5).
- **Aturan kelas** internal: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md) (arbiter `N*`).
