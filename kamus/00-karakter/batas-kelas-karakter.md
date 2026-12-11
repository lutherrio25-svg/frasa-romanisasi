# Batas Kelas Karakter — Huruf ↔ Angka ↔ Simbol

**Masalah**: banyak karakter BERBATASAN antar kelas — huruf yang berfungsi
simbol, simbol yang bersejarah huruf, angka berbentuk huruf. Tanpa aturan
batas, normalisasi bisa salah membuang/mempertahankan karakter.

## 1. Peta7 kelas Unicode (tabel utama — sekali lihat)

| Kelas | Nama | Folder tujuan | Contoh | Perlakuan ringkas |
|---|---|---|---|---|
| **`L*`** | **Huruf** (Lu/Ll/Lm/Lo) | **`00-karakter/huruf`** | `A a` · `µ` · `水 あ 한 ก ا` | kelas inti — semua aksara dunia ada di sini (rincian §2) |
| **`M*`** | **Diakritik/tanda penempel** | *(tak perlu folder — menempel `L*`)* | `◌́` nada vi · harakat Arab `◌َ` · matra Hindi `◌ा` | "buang tanda" = buang `M*`, **bukan** `L*`/`S*`; NFC (gabung) ↔ NFD (pisah) |
| **`N*`** | **Angka** (Nd/Nl/No) | **`00-karakter/angka`** | `0–9` · `๐` · `Ⅰ` · `½` | termasuk angka romawi (Nl) & pecahan (No) |
| **`P*`** | **Tanda baca** (Po/Pd/Ps/Pe/Pf/Pc) | **`00-karakter/simbol`** | `, . ! ? " ' ( ) … –` | gaya per bahasa (CJK `「」`, Arab `،`) |
| **`S*`** | **Simbol** (Sc/Sm/Sk/So) | **`00-karakter/simbol`** | `€ ¥ ₫` · `+ × ≠` · `© ® ♪ ←` · emoji | termasuk mata uang, matematika, musikal, panah |
| **`Z*`** | **Pemisah** (Separator) | *(tak perlu folder — aturan normalisasi)* | spasi · tab · NBSP `U+00A0` · ZWSP · `U+3000` | rincian §4 — normalisasi wajib sebelum pencocokan |
| **`C*`** | **Lainnya** (Other) | *(diabaikan kecuali perlu)* | kontrol, BOM, **ZWJ/ZWNJ**, private-use | ZWJ dipertahankan hanya saat komposisi emoji |

> **3 folder kita** = `L*` → huruf · `N*` → angka · `P*`+`S*` → simbol.
> `M*`/`Z*`/`C*` = kelas teknis yang diatur di normalisasi, bukan konten kamus.

## 2. Aturan arbiter
1. **Unicode General Category = keputusan utama** — lihat tabel §1.
2. **Fungsi dicatat sebagai catatan** (bukan mengubah kelas): karakter yang
   kelassinya X tapi lazim dipakai sebagai Y → tetap X + anotasi
   "berfungsi sebagai Y" (mis. `&` = Po meski bersejarah huruf).

### Rincian huruf (`L*`) — sub-kategori
| Sub | Nama | Contoh | Catatan |
|---|---|---|---|
| **`Lu`** | Huruf besar (uppercase) | `A Z Á Đ Ẁ` | — |
| **`Ll`** | Huruf kecil (lowercase) | `a z á đ` | **`µ` termasuk di sini** (huruf, bukan simbol) |
| **`Lm`** | Huruf modifikasi | `ʰ ʲ ˣ` (superscript) | — |
| **`Lo`** | Huruf lain (tanpa case) | **`水` Hanzi · `あ` Kana · `한` Hangul · `ก` Thai · `ا` Arab** | semua aksara dunia non-Latin = `Lo` = **huruf** |

**Fakta kunci:**
- **Hanzi/Kana/Hangul/aksara Asia = `Lo` = huruf** — tipologi "logografis"
  itu klasifikasi linguistik; kelas Unicode-nya tetap huruf → wajar di
  `00-karakter/huruf/` (datar).
- **`L*` + `M*` = "huruf utuh"** saat NFC (huruf + pendempel disatukan);
  NFD (memisah) hanya untuk analisis.
- **Tanda panjang/tanpa-panjang Thai BUKAN `M*`** — itu fonem bagian huruf
  (`L*`). Jangan diperlakukan seperti harakat Arab.

## 3. Rincian separator (`Z*`) — wajib ditangani normalisasi

| Karakter | Kode | Muncul di | Perlakuan normalisasi |
|---|---|---|---|
| Spasi | U+0020 | semua bahasa Latin | standar; spasi ganda → satu |
| Tab | U+0009 | teks mentah | → satu spasi |
| **No-break space** | U+00A0 | salinan web/kutipan | **→ spasi biasa** (tak terlihat, memecah pencocokan frasa!) |
| **Zero-width space** | U+200B | teks disalin web | **→ HAPUS** (merusak padanan kata) |
| **ZWJ / ZWNJ** | U+200D / U+200C | emoji, Arab-Persia | **HAPUS** di teks biasa; **PERTAHANKAN** saat komposisi emoji |
| Spasi ideografik | U+3000 | CJK/Jepang | → spasi biasa |
| Spasi tipis/en/em | U+2002/2003/2005 | tipografi | → spasi biasa |
| Line/para separator | U+2028/U+2029 | teks baris | → newline |

**Aturan praktis** sebelum mencocokkan frasa/kata: (1) normalisasi spasi
(NBSP/ideografik/tipis → spasi, ZWSP → hapus), (2) spasi runtun → satu,
(3) trim. Dikerjakan di lapisan normalisasi `00-karakter/huruf`.

> Contoh bug nyata: `"Like a\u00a0Prayer"` (NBSP) gagal cocok dengan
> `"Like a Prayer"` — padahal lagu yang sama.

## 4. Daftar jebakan (batas kelas) — wajib diperiksa saat mengisi `00-karakter/simbol`

| Karakter | Jebakan | Kelas Unicode (ARBITER) | Catatan fungsi |
|---|---|---|---|
| `₫` (U+20AB) vs `đ` (U+0111) | mirip bentuk — **jangan tertukar** (vi!) | `₫`=**Sc** · `đ`=**Ll** | `₫` mata uang Dong |
| `&` (U+0026) | asal = huruf "et" | **Po** | historis ligatura huruf |
| `@` `#` `$` `%` | asal huruf/ligatura (`@`=at, `#`=℔, `$`=S, `%`=per/100) | **Sc/Po** | — |
| `°` (U+00B0) | asal = huruf "o" | **So** | `℃` `℉` = U+2103/2109 |
| `µ` (U+00B5) vs `μ` (U+03BC) | mikro vs mu Yunani | **Ll** (dua-duanya!) | `µ` berfungsi simbol satuan |
| `ª` `º` (U+00AA/U+00BA) | ordinal, berfungsi simbol | **Lo/Lo** | (bukan Ll — terverifikasi UCD 18.0.0) |
| `Ⅰ Ⅱ Ⅲ` (U+2160–) | huruf romawi tapi angka | **Nl** | angka berbentuk huruf |
| `½ ⅓ ¾` (U+00BD–) | pecahan | **No** | — |
| `ƒ` (U+0192) | huruf f-hook / florin | **Ll** | dipakai sbg simbol mata uang |
| `Rp` | "simbol rupiah" | **huruf** (R+p) | teks biasa, bukan1 karakter |
| `⅓` vs `1/3` | — | **No** vs digit+tanda | normalisasi pecahan |
| `«» “ ” ‘ ’` | kutip | **Pi/Pf** | gaya per bahasa |

## 5. Sitasi
- **Unicode Standard** — DerivedGeneralCategory (unicode.org/Public/UCD/latest)
- **UAX #44** — Unicode Character Database (definisi kategori)
