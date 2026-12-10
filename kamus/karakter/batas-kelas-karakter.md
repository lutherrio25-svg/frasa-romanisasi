# Batas Kelas Karakter — Huruf ↔ Angka ↔ Simbol

**Masalah**: banyak karakter BERBATASAN antar kelas — huruf yang berfungsi
simbol, simbol yang bersejarah huruf, angka berbentuk huruf. Tanpa aturan
batas, normalisasi bisa salah membuang/mempertahankan karakter.

## Aturan arbiter
1. **Unicode General Category = keputusan utama**:
   `L*` (Lu/Ll/Lm/Lo) → **huruf** · `N*` (Nd/Nl/No) → **angka** ·
   `P*` (Po/Pd/…) + `S*` (Sc/Sm/Sk/So) → **simbol/tanda baca**.
2. **Fungsi dicatat sebagai catatan** (bukan mengubah kelas):
   karakter yang kelassinya X tapi lazim dipakai sebagai Y → tetap X
   dengan anotasi "berfungsi sebagai Y".

## Daftar jebakan (batas kelas) — wajib diperiksa sebelum mengisikarakter/simbol

| Karakter | Jebakan | Kelas Unicode (ARBITER) | Catatan fungsi |
|---|---|---|---|
| `₫` (U+20AB) vs `đ` (U+0111) | mirip bentuk — **jangan tertukar** (vi!) | `₫`=**Sc** simbol · `đ`=**Ll** huruf | `₫` mata uang Dong |
| `&` (U+0026) | asal = huruf "et" | **Po** simbol/tanda baca | historis ligatura huruf |
| `@` `#` `$` `%` | asal huruf/ligatura (`@`=a-dari-"at", `#`=℔, `$`=S, `%`=per/100) | **Sc/Po** simbol | — |
| `°` (U+00B0) | asal = huruf "o" (derajat) | **So** simbol | `℃` `℉` = simbol lain (U+2103/2109) |
| `µ` (U+00B5) vs `μ` (U+03BC) | mikro vs mu Yunani | **Ll** (dua-duanya huruf!) | `µ` berfungsi simbol satuan |
| `ª` `º` (U+00AA/U+00BA) | ordinal, berfungsi simbol | **Lo/Ll** huruf | — |
| `Ⅰ Ⅱ Ⅲ` (U+2160–) | huruf romawi tapi angka | **Nl** angka | angka berbentuk huruf |
| `½ ⅓ ¾` (U+00BD–) | pecahan | **No** angka | — |
| `ƒ` (U+0192) | huruf f-hook / florin | **Ll** huruf | dipakai sbg simbol mata uang |
| `Rp` | "simbol rupiah" | **huruf** (R+p) | teks biasa, bukan karakter tunggal |
| `⅓` vs `1/3` | — | **No** vs digit+tanda | normalisasi pecahan |
| `«» “ ” ‘ ’` | kutip | **Pi/Pf** (punctuation) | gaya per bahasa |

## Pemakaian di lapisan
- **karakter/huruf**: hanya karakter kelas `L*` — daftar ini jadi penanda batas.
- **karakter/angka**: kelas `N*` (termasuk Nl/No — pecahan, angka romawi).
- **karakter/simbol**: kelas `P*` + `S*` — kecuali yang tercatat sebagai
  pengecualian fungsional (mis. `µ` tetap dihuruf karena kelasnya Ll).
- **Normalisasi**: jangan pernah membuang karakter `L*`/`N*` saat
  "membersihkan simbol" — uji dengan daftar jebakan di atas.

## Sitasi
- Unicode Standard — DerivedGeneralCategory (unicode.org/Public/UCD/latest)
- UAX #44 — Unicode Character Database (kategori huruf/angka/simbol)
