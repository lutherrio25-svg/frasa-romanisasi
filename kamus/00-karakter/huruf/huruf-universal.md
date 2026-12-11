# Huruf Latin — Inventaris Universal (standar Unicode)

> Sumber utama seluruh daftar ini: **The Unicode Standard** (unicode.org) —
> blok Unicode Latin: *Basic Latin* (U+0041–U+007E), *Latin-1 Supplement*
> (U+00C0–U+00FF), *Latin Extended-A* (U+0100–U+017F), *Latin Extended-B*
> (U+0180–U+024F), *Latin Extended Additional* (U+1E00–U+1EFF) untuk
> Vietnam. Data teknis: `UnicodeData.txt` (unicode.org/Public/UCD/latest) —
> daftar kode titik karakter, diakritik, dan kategori (Ll/Lu/Mn).
> Sejalan dengan **ISO/IEC10646** (padanan Unicode internasional).
> Ejaan baku sisi Indonesia: **KBBI** (Kamus Besar Bahasa Indonesia, Badan
> Pengembangan dan Pembinaan Bahasa, Kemdikbud) — sumber aturan `pensel→pensil`
> dll. Huruf khusus: **TDK** (Türk Dil Kurumu) utk tr, ortografi Quoc ngu
> resmi utk vi. Lisensi data Unicode = Unicode License (bebas); KBBI =
> hak cipta penerbit (sitasi saja, jangan menyalin isi kamus).

## 1. Alfabet dasar — Basic Latin (A–Z, a–z)
26 huruf besar +26 kecil (U+0041–U+005A, U+0061–U+007A) — fondasi semua
bahasa Latin kita.

## 2. Latin-1 Supplement (huruf dengan diakritik Eropa) — U+00C0–U+00FF
```
À Á Â Ã Ä Å Æ Ç È É Ê Ë Ì Í Î Ï Ð Ñ Ò Ó Ô Õ Ö Ø Ù Ú Û Ü Ý Þ ß
à á â ã ä å æ ç è é ê ë ì í î ï ð ñ ò ó ô õ ö ø ù ú û ü ý þ ÿ
```
Relevansi: `ñ` (Filipino), `ç/ã/õ` (pinjaman Portugis di Tetum), `ö/ü/ç`
(Turki), `å/æ/ø` (Nordic — cadangan).

## 3. Latin Extended-A — U+0100–U+017F (128 karakter)
```
Ā ā Ă ă Ą ą Ć ć Ĉ ĉ Ċ ċ Č č Ď ď Đ đ Ē ē Ĕ ĕ Ė ė
Ę ę Ě ě Ĝ ĝ Ğ ğ Ġ ġ Ģ ģ Ĥ ĥ Ħ ħ Ĩ ĩ Ī ī Ĭ ĭ Į į
İ ı Ĳ ĳ Ĵ ĵ Ķ ķ ĸ Ĺ ĺ Ļ ļ Ľ ľ Ŀ ŀ Ł ł Ń ń Ņ ņ Ň
ň ŉ Ŋ ŋ Ō ō Ŏ ŏ Ő ő Œ œ Ŕ ŕ Ŗ ŗ Ř ř Ś ś Ŝ ŝ Ş ş
Š š Ţ ţ Ť ť Ŧ ŧ Ũ ũ Ū ū Ŭ ŭ Ů ů Ű ű Ų ų Ŵ ŵ Ŷ ŷ
Ÿ Ź ź Ż ż Ž ž ſ
```
Relevansi: `ğ/Ş/İ/ı` (Turki — **I titik-bawah/tanpa-titik wajib**:
`I→ı, i→İ` saat case-folding), `Ł/Ń` (Polandia — cadangan).

## 4. Latin Extended-B — U+0180–U+024F (208 karakter)
Fonem tambahan (Afrika, Kurdi, dll) — untuk kamus kita jarang dipakai,
dicadangkan agar inventaris lengkap.

## 5. Latin Extended Additional — U+1E00–U+1EFF (256 karakter) ← **VIETNAM**
Gabungan vokal + penanda nada (Unicode tak menyediakan satu titik untuk
"vowel+nada" selain blok ini):
```
Ḁ ḁ Ḃ ḃ Ḅ ḅ Ḇ ḇ Ḉ ḉ Ḋ ḋ Ḍ ḍ Ḏ ḏ Ḑ ḑ Ḓ ḓ Ḕ ḕ Ḗ ḗ
Ḙ ḙ Ḛ ḛ Ḝ ḝ Ḟ ḟ Ḡ ḡ Ḣ ḣ Ḥ ḥ Ḧ ḧ Ḩ ḩ Ḫ ḫ Ḭ ḭ Ḯ ḯ
Ḱ ḱ Ḳ ḳ Ḵ ḵ Ḷ ḷ Ḹ ḹ Ḻ ḻ Ḽ ḽ Ḿ ḿ Ṁ ṁ Ṃ ṃ Ṅ ṅ Ṇ ṇ
Ṉ ṉ Ṋ ṋ Ṍ ṍ Ṏ ṏ Ṑ ṑ Ṓ ṓ Ṕ ṕ Ṗ ṗ Ṙ ṙ Ṛ ṛ Ṝ ṝ Ṟ ṟ
Ṡ ṡ Ṣ ṣ Ṥ ṥ Ṧ ṧ Ṩ ṩ Ṫ ṫ Ṭ ṭ Ṯ ṯ Ṱ ṱ Ṳ ṳ Ṵ ṵ Ṷ ṷ
Ṹ ṹ Ṻ ṻ Ṽ ṽ Ṿ ṿ Ẁ ẁ Ẃ ẃ Ẅ ẅ Ẇ ẇ Ẉ ẉ Ẋ ẋ Ẍ ẍ Ẏ ẏ
Ẑ ẑ Ẓ ẓ Ẕ ẕ ẖ ẗ ẘ ẙ ẚ ẛ ẜ ẝ ẞ ẟ Ạ ạ Ả ả Ấ ấ Ầ ầ
Ẩ ẩ Ẫ ẫ Ậ ậ Ắ ắ Ằ ằ Ẳ ẳ Ẵ ẵ Ặ ặ Ẹ ẹ Ẻ ẻ Ẽ ẽ Ế ế
Ề ề Ể ể Ễ ễ Ệ ệ Ỉ ỉ Ị ị Ọ ọ Ỏ ỏ Ố ố Ồ ồ Ổ ổ Ỗ ỗ
Ộ ộ Ớ ớ Ờ ờ Ở ở Ỡ ỡ Ợ ợ Ụ ụ Ủ ủ Ứ ứ Ừ ừ Ử ử Ữ ữ
Ự ự Ỳ ỳ Ỵ ỵ Ỷ ỷ Ỹ ỹ Ỻ ỻ Ỽ ỽ Ỿ ỿ
```
(Polisistem nada Vietnam =6 nada: ngang, huyền, sắc, hỏi, ngã, nặng.)
Sumber ortografi: **Quoc ngu** resmi (Bộ Giáo dục / quy tắc chính tả).

## 6. Peta pemakaian per bahasa kita
| Bahasa | Huruf khusus yang dipakai | Catatan |
|---|---|---|
| **ms** Melayu | murni A–Z (ejaan lama pakai `ē` — sudah dihentikan) | ASCII saja |
| **tl** Filipina | **ñ** (pinjaman Spanyol) | hampir ASCII |
| **tet** Timor | hampir murni A–Z | pinjaman Portugis kadang `ç/ã` — diverifikasi per entri |
| **vi** Vietnam | **seluruh Latin Extended Additional** + đ/Đ + ơ/ư +6 nada | paling kompleks — NFD/NFC wajib |
| **tr** Turki | **ç ğ ı İ ö ş ü** + aturan khusus `I↔ı, i↔İ` | case-folding tak boleh asal `.lower()` |

## 7. Aturan normalisasi (karakter·huruf, diterapkan sebelum lapisan1)
1. **NFC** (komposisi kanonik) untuk penyimpanan; **NFD** hanya untuk
   pencarian/pemisahan diakritik.
2. Trim spasi ganda + buang tanda baca pemisah saat pencocokan.
3. Ejaan baku KBBI untuk sisi Indonesia (koreksi terkumpul dari bench:
   `pensel→pensil`, `nafas→napas` — riwayat bank lama).
4. Bahasa berkode-case khusus (tr): jangan terapkan `.lower()` global.

## Referensi lengkap (sitasi)
- The Unicode Consortium — *The Unicode Standard* (unicode.org/Public/UCD/latest)
- ISO/IEC10646 — *Information technology — Universal multiple-octet coded character set*
- KBBI Daring — kbbi.kemdikbud.go.id (Badan Pengembangan dan Pembinaan Bahasa)
- TDK (Türk Dil Kurumu) — orhanTürkçe imla kılavuzu (turkce.org.tr)
- Quoc ngu — quy tắc chính tả tiếng Việt (Bộ Giáo dục và Đào tạo)
