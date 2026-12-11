# Daftar Lengkap · TEKNIS (kelas `Z*` + `C*)

> **Sumber**: *The Unicode Standard* — UCD **18.0.0** (`UnicodeData.txt`, `Blocks.txt`) — diunduh + diparse 2026-12-10. **Seluruh karakter di bawah keluaran parser**, bukan ditulis tangan. Aturan kelas: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).

## 1. Pemisah `Z*` — lengkap (kecil)

| Kode | Karakter | Nama | Sub |
|---|---|---|---|
| U+0020 | ` ` | SPACE | `Zs` |
| U+00A0 | ` ` | NO-BREAK SPACE | `Zs` |
| U+1680 | ` ` | OGHAM SPACE MARK | `Zs` |
| U+2000 | ` ` | EN QUAD | `Zs` |
| U+2001 | ` ` | EM QUAD | `Zs` |
| U+2002 | ` ` | EN SPACE | `Zs` |
| U+2003 | ` ` | EM SPACE | `Zs` |
| U+2004 | ` ` | THREE-PER-EM SPACE | `Zs` |
| U+2005 | ` ` | FOUR-PER-EM SPACE | `Zs` |
| U+2006 | ` ` | SIX-PER-EM SPACE | `Zs` |
| U+2007 | ` ` | FIGURE SPACE | `Zs` |
| U+2008 | ` ` | PUNCTUATION SPACE | `Zs` |
| U+2009 | ` ` | THIN SPACE | `Zs` |
| U+200A | ` ` | HAIR SPACE | `Zs` |
| U+2028 | ` ` | LINE SEPARATOR | `Zl` |
| U+2029 | ` ` | PARAGRAPH SEPARATOR | `Zp` |
| U+202F | ` ` | NARROW NO-BREAK SPACE | `Zs` |
| U+205F | ` ` | MEDIUM MATHEMATICAL SPACE | `Zs` |
| U+3000 | `　` | IDEOGRAPHIC SPACE | `Zs` |

## 2. Lainnya `C*`

| Sub | Nama | Titik | Perlakuan |
|---|---|---|---|
| `Cc` | kontrol | 65 | diabaikan |
| `Cf` | format | 170 | ZWJ/ZWNJ/BOM — lihat arbiter |
| `Cs` | surrogate | 2048 | tidak sah di teks |
| `Co` | private-use | 137468 | rentang saja |

### `Cc` (kontrol) — lengkap

| Kode | Nama |
|---|---|
| U+0000 | <control> |
| U+0001 | <control> |
| U+0002 | <control> |
| U+0003 | <control> |
| U+0004 | <control> |
| U+0005 | <control> |
| U+0006 | <control> |
| U+0007 | <control> |
| U+0008 | <control> |
| U+0009 | <control> |
| U+000A | <control> |
| U+000B | <control> |
| U+000C | <control> |
| U+000D | <control> |
| U+000E | <control> |
| U+000F | <control> |
| U+0010 | <control> |
| U+0011 | <control> |
| U+0012 | <control> |
| U+0013 | <control> |
| U+0014 | <control> |
| U+0015 | <control> |
| U+0016 | <control> |
| U+0017 | <control> |
| U+0018 | <control> |
| U+0019 | <control> |
| U+001A | <control> |
| U+001B | <control> |
| U+001C | <control> |
| U+001D | <control> |
| U+001E | <control> |
| U+001F | <control> |
| U+007F | <control> |
| U+0080 | <control> |
| U+0081 | <control> |
| U+0082 | <control> |
| U+0083 | <control> |
| U+0084 | <control> |
| U+0085 | <control> |
| U+0086 | <control> |
| U+0087 | <control> |
| U+0088 | <control> |
| U+0089 | <control> |
| U+008A | <control> |
| U+008B | <control> |
| U+008C | <control> |
| U+008D | <control> |
| U+008E | <control> |
| U+008F | <control> |
| U+0090 | <control> |
| U+0091 | <control> |
| U+0092 | <control> |
| U+0093 | <control> |
| U+0094 | <control> |
| U+0095 | <control> |
| U+0096 | <control> |
| U+0097 | <control> |
| U+0098 | <control> |
| U+0099 | <control> |
| U+009A | <control> |
| U+009B | <control> |
| U+009C | <control> |
| U+009D | <control> |
| U+009E | <control> |
| U+009F | <control> |

### `Cf` (format) — lengkap

| Kode | Karakter | Nama |
|---|---|---|
| U+00AD | `­` | SOFT HYPHEN |
| U+0600 | `؀` | ARABIC NUMBER SIGN |
| U+0601 | `؁` | ARABIC SIGN SANAH |
| U+0602 | `؂` | ARABIC FOOTNOTE MARKER |
| U+0603 | `؃` | ARABIC SIGN SAFHA |
| U+0604 | `؄` | ARABIC SIGN SAMVAT |
| U+0605 | `؅` | ARABIC NUMBER MARK ABOVE |
| U+061C | `؜` | ARABIC LETTER MARK |
| U+06DD | `۝` | ARABIC END OF AYAH |
| U+070F | `܏` | SYRIAC ABBREVIATION MARK |
| U+0890 | `࢐` | ARABIC POUND MARK ABOVE |
| U+0891 | `࢑` | ARABIC PIASTRE MARK ABOVE |
| U+08E2 | `࣢` | ARABIC DISPUTED END OF AYAH |
| U+180E | `᠎` | MONGOLIAN VOWEL SEPARATOR |
| U+200B | `​` | ZERO WIDTH SPACE |
| U+200C | `‌` | ZERO WIDTH NON-JOINER |
| U+200D | `‍` | ZERO WIDTH JOINER |
| U+200E | `‎` | LEFT-TO-RIGHT MARK |
| U+200F | `‏` | RIGHT-TO-LEFT MARK |
| U+202A | `‪` | LEFT-TO-RIGHT EMBEDDING |
| U+202B | `‫` | RIGHT-TO-LEFT EMBEDDING |
| U+202C | `‬` | POP DIRECTIONAL FORMATTING |
| U+202D | `‭` | LEFT-TO-RIGHT OVERRIDE |
| U+202E | `‮` | RIGHT-TO-LEFT OVERRIDE |
| U+2060 | `⁠` | WORD JOINER |
| U+2061 | `⁡` | FUNCTION APPLICATION |
| U+2062 | `⁢` | INVISIBLE TIMES |
| U+2063 | `⁣` | INVISIBLE SEPARATOR |
| U+2064 | `⁤` | INVISIBLE PLUS |
| U+2066 | `⁦` | LEFT-TO-RIGHT ISOLATE |
| U+2067 | `⁧` | RIGHT-TO-LEFT ISOLATE |
| U+2068 | `⁨` | FIRST STRONG ISOLATE |
| U+2069 | `⁩` | POP DIRECTIONAL ISOLATE |
| U+206A | `⁪` | INHIBIT SYMMETRIC SWAPPING |
| U+206B | `⁫` | ACTIVATE SYMMETRIC SWAPPING |
| U+206C | `⁬` | INHIBIT ARABIC FORM SHAPING |
| U+206D | `⁭` | ACTIVATE ARABIC FORM SHAPING |
| U+206E | `⁮` | NATIONAL DIGIT SHAPES |
| U+206F | `⁯` | NOMINAL DIGIT SHAPES |
| U+FEFF | `﻿` | ZERO WIDTH NO-BREAK SPACE |
| U+FFF9 | `￹` | INTERLINEAR ANNOTATION ANCHOR |
| U+FFFA | `￺` | INTERLINEAR ANNOTATION SEPARATOR |
| U+FFFB | `￻` | INTERLINEAR ANNOTATION TERMINATOR |
| U+110BD | `𑂽` | KAITHI NUMBER SIGN |
| U+110CD | `𑃍` | KAITHI NUMBER SIGN ABOVE |
| U+13430 | `𓐰` | EGYPTIAN HIEROGLYPH VERTICAL JOINER |
| U+13431 | `𓐱` | EGYPTIAN HIEROGLYPH HORIZONTAL JOINER |
| U+13432 | `𓐲` | EGYPTIAN HIEROGLYPH INSERT AT TOP START |
| U+13433 | `𓐳` | EGYPTIAN HIEROGLYPH INSERT AT BOTTOM START |
| U+13434 | `𓐴` | EGYPTIAN HIEROGLYPH INSERT AT TOP END |
| U+13435 | `𓐵` | EGYPTIAN HIEROGLYPH INSERT AT BOTTOM END |
| U+13436 | `𓐶` | EGYPTIAN HIEROGLYPH OVERLAY MIDDLE |
| U+13437 | `𓐷` | EGYPTIAN HIEROGLYPH BEGIN SEGMENT |
| U+13438 | `𓐸` | EGYPTIAN HIEROGLYPH END SEGMENT |
| U+13439 | `𓐹` | EGYPTIAN HIEROGLYPH INSERT AT MIDDLE |
| U+1343A | `𓐺` | EGYPTIAN HIEROGLYPH INSERT AT TOP |
| U+1343B | `𓐻` | EGYPTIAN HIEROGLYPH INSERT AT BOTTOM |
| U+1343C | `𓐼` | EGYPTIAN HIEROGLYPH BEGIN ENCLOSURE |
| U+1343D | `𓐽` | EGYPTIAN HIEROGLYPH END ENCLOSURE |
| U+1343E | `𓐾` | EGYPTIAN HIEROGLYPH BEGIN WALLED ENCLOSURE |
| U+1343F | `𓐿` | EGYPTIAN HIEROGLYPH END WALLED ENCLOSURE |
| U+1BCA0 | `𛲠` | SHORTHAND FORMAT LETTER OVERLAP |
| U+1BCA1 | `𛲡` | SHORTHAND FORMAT CONTINUING OVERLAP |
| U+1BCA2 | `𛲢` | SHORTHAND FORMAT DOWN STEP |
| U+1BCA3 | `𛲣` | SHORTHAND FORMAT UP STEP |
| U+1D173 | `𝅳` | MUSICAL SYMBOL BEGIN BEAM |
| U+1D174 | `𝅴` | MUSICAL SYMBOL END BEAM |
| U+1D175 | `𝅵` | MUSICAL SYMBOL BEGIN TIE |
| U+1D176 | `𝅶` | MUSICAL SYMBOL END TIE |
| U+1D177 | `𝅷` | MUSICAL SYMBOL BEGIN SLUR |
| U+1D178 | `𝅸` | MUSICAL SYMBOL END SLUR |
| U+1D179 | `𝅹` | MUSICAL SYMBOL BEGIN PHRASE |
| U+1D17A | `𝅺` | MUSICAL SYMBOL END PHRASE |
| U+E0001 | `󠀁` | LANGUAGE TAG |
| U+E0020 | `󠀠` | TAG SPACE |
| U+E0021 | `󠀡` | TAG EXCLAMATION MARK |
| U+E0022 | `󠀢` | TAG QUOTATION MARK |
| U+E0023 | `󠀣` | TAG NUMBER SIGN |
| U+E0024 | `󠀤` | TAG DOLLAR SIGN |
| U+E0025 | `󠀥` | TAG PERCENT SIGN |
| U+E0026 | `󠀦` | TAG AMPERSAND |
| U+E0027 | `󠀧` | TAG APOSTROPHE |
| U+E0028 | `󠀨` | TAG LEFT PARENTHESIS |
| U+E0029 | `󠀩` | TAG RIGHT PARENTHESIS |
| U+E002A | `󠀪` | TAG ASTERISK |
| U+E002B | `󠀫` | TAG PLUS SIGN |
| U+E002C | `󠀬` | TAG COMMA |
| U+E002D | `󠀭` | TAG HYPHEN-MINUS |
| U+E002E | `󠀮` | TAG FULL STOP |
| U+E002F | `󠀯` | TAG SOLIDUS |
| U+E0030 | `󠀰` | TAG DIGIT ZERO |
| U+E0031 | `󠀱` | TAG DIGIT ONE |
| U+E0032 | `󠀲` | TAG DIGIT TWO |
| U+E0033 | `󠀳` | TAG DIGIT THREE |
| U+E0034 | `󠀴` | TAG DIGIT FOUR |
| U+E0035 | `󠀵` | TAG DIGIT FIVE |
| U+E0036 | `󠀶` | TAG DIGIT SIX |
| U+E0037 | `󠀷` | TAG DIGIT SEVEN |
| U+E0038 | `󠀸` | TAG DIGIT EIGHT |
| U+E0039 | `󠀹` | TAG DIGIT NINE |
| U+E003A | `󠀺` | TAG COLON |
| U+E003B | `󠀻` | TAG SEMICOLON |
| U+E003C | `󠀼` | TAG LESS-THAN SIGN |
| U+E003D | `󠀽` | TAG EQUALS SIGN |
| U+E003E | `󠀾` | TAG GREATER-THAN SIGN |
| U+E003F | `󠀿` | TAG QUESTION MARK |
| U+E0040 | `󠁀` | TAG COMMERCIAL AT |
| U+E0041 | `󠁁` | TAG LATIN CAPITAL LETTER A |
| U+E0042 | `󠁂` | TAG LATIN CAPITAL LETTER B |
| U+E0043 | `󠁃` | TAG LATIN CAPITAL LETTER C |
| U+E0044 | `󠁄` | TAG LATIN CAPITAL LETTER D |
| U+E0045 | `󠁅` | TAG LATIN CAPITAL LETTER E |
| U+E0046 | `󠁆` | TAG LATIN CAPITAL LETTER F |
| U+E0047 | `󠁇` | TAG LATIN CAPITAL LETTER G |
| U+E0048 | `󠁈` | TAG LATIN CAPITAL LETTER H |
| U+E0049 | `󠁉` | TAG LATIN CAPITAL LETTER I |
| U+E004A | `󠁊` | TAG LATIN CAPITAL LETTER J |
| U+E004B | `󠁋` | TAG LATIN CAPITAL LETTER K |
| U+E004C | `󠁌` | TAG LATIN CAPITAL LETTER L |
| U+E004D | `󠁍` | TAG LATIN CAPITAL LETTER M |
| U+E004E | `󠁎` | TAG LATIN CAPITAL LETTER N |
| U+E004F | `󠁏` | TAG LATIN CAPITAL LETTER O |
| U+E0050 | `󠁐` | TAG LATIN CAPITAL LETTER P |
| U+E0051 | `󠁑` | TAG LATIN CAPITAL LETTER Q |
| U+E0052 | `󠁒` | TAG LATIN CAPITAL LETTER R |
| U+E0053 | `󠁓` | TAG LATIN CAPITAL LETTER S |
| U+E0054 | `󠁔` | TAG LATIN CAPITAL LETTER T |
| U+E0055 | `󠁕` | TAG LATIN CAPITAL LETTER U |
| U+E0056 | `󠁖` | TAG LATIN CAPITAL LETTER V |
| U+E0057 | `󠁗` | TAG LATIN CAPITAL LETTER W |
| U+E0058 | `󠁘` | TAG LATIN CAPITAL LETTER X |
| U+E0059 | `󠁙` | TAG LATIN CAPITAL LETTER Y |
| U+E005A | `󠁚` | TAG LATIN CAPITAL LETTER Z |
| U+E005B | `󠁛` | TAG LEFT SQUARE BRACKET |
| U+E005C | `󠁜` | TAG REVERSE SOLIDUS |
| U+E005D | `󠁝` | TAG RIGHT SQUARE BRACKET |
| U+E005E | `󠁞` | TAG CIRCUMFLEX ACCENT |
| U+E005F | `󠁟` | TAG LOW LINE |
| U+E0060 | `󠁠` | TAG GRAVE ACCENT |
| U+E0061 | `󠁡` | TAG LATIN SMALL LETTER A |
| U+E0062 | `󠁢` | TAG LATIN SMALL LETTER B |
| U+E0063 | `󠁣` | TAG LATIN SMALL LETTER C |
| U+E0064 | `󠁤` | TAG LATIN SMALL LETTER D |
| U+E0065 | `󠁥` | TAG LATIN SMALL LETTER E |
| U+E0066 | `󠁦` | TAG LATIN SMALL LETTER F |
| U+E0067 | `󠁧` | TAG LATIN SMALL LETTER G |
| U+E0068 | `󠁨` | TAG LATIN SMALL LETTER H |
| U+E0069 | `󠁩` | TAG LATIN SMALL LETTER I |
| U+E006A | `󠁪` | TAG LATIN SMALL LETTER J |
| U+E006B | `󠁫` | TAG LATIN SMALL LETTER K |
| U+E006C | `󠁬` | TAG LATIN SMALL LETTER L |
| U+E006D | `󠁭` | TAG LATIN SMALL LETTER M |
| U+E006E | `󠁮` | TAG LATIN SMALL LETTER N |
| U+E006F | `󠁯` | TAG LATIN SMALL LETTER O |
| U+E0070 | `󠁰` | TAG LATIN SMALL LETTER P |
| U+E0071 | `󠁱` | TAG LATIN SMALL LETTER Q |
| U+E0072 | `󠁲` | TAG LATIN SMALL LETTER R |
| U+E0073 | `󠁳` | TAG LATIN SMALL LETTER S |
| U+E0074 | `󠁴` | TAG LATIN SMALL LETTER T |
| U+E0075 | `󠁵` | TAG LATIN SMALL LETTER U |
| U+E0076 | `󠁶` | TAG LATIN SMALL LETTER V |
| U+E0077 | `󠁷` | TAG LATIN SMALL LETTER W |
| U+E0078 | `󠁸` | TAG LATIN SMALL LETTER X |
| U+E0079 | `󠁹` | TAG LATIN SMALL LETTER Y |
| U+E007A | `󠁺` | TAG LATIN SMALL LETTER Z |
| U+E007B | `󠁻` | TAG LEFT CURLY BRACKET |
| U+E007C | `󠁼` | TAG VERTICAL LINE |
| U+E007D | `󠁽` | TAG RIGHT CURLY BRACKET |
| U+E007E | `󠁾` | TAG TILDE |
| U+E007F | `󠁿` | CANCEL TAG |

### `Co` (private-use) — rentang

- U+E000–U+F8FF (6400)
- U+F0000–U+FFFFD (65534)
- U+100000–U+10FFFD (65534)