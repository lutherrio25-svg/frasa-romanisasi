# Angka DALAM TEKS — penulisan angka dalam tulisan/lirik (mentah, tanpa terjemahan)

> **Sumber & metode verifikasi**
> - **CLDR** — `cldr-json/cldr-numbers-full` + `common/main/<locale>.xml`
> (`symbols-numberSystem-*`, `decimalFormats`, pola tanggal `gregorian/availableFormats`),
> diunduh & diparse 2026-12-10. Semua baris tabel = keluaran parser.
> - **UCD 18.0.0** (`UnicodeData.txt`) utk kelas karakter pemisah/angka.
> - **NFKC** — diuji langsung dengan `unicodedata` (venv = Unicode **16.0.0**) —
> hasil uji dicatat apa adanya; versi data kompatibilitas bisa berbeda di UCD 18.0.0
> (**perlu verifikasi** ulang bila dipakai untuk keputusan produksi).
> - **ISO 8601** utk format mesin (tanggal/waktu/durasi) — **edisi spesifik perlu verifikasi**
> (seri ISO 8601-1 / 8601-2).
> - **PUEBI** (Kemendikbud) utk aturan angka↔huruf dalam teks Indonesia — **perlu verifikasi**
> ke naskah primer (ringkasan dibaca lewat media sekunder).
> - **Bench internal frasa**: `../../../hasil/*.json` (cuplikan lirik mesin vs manusia).
> - Aturan kelas: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md) — termasuk
> §3 separator `Z*` (NBSP U+00A0 → spasi biasa, ZWSP → hapus) yang berlaku juga untuk
> pemisah angka di bawah.

## 1. Pemisah ribuan & desimal per kawasan (CLDR, terverifikasi)

Sumber: `symbols-numberSystem-<ns>` per locale (2026-12-10). `dec` = pemisah desimal,
`grp` = pemisah ribuan. **Pemisah bukan angka**: `,` `.` = `Po`/`Zs`, U+066B/U+066C = `Po`,
U+202F = `Zs` → jangan dibuang oleh "pembersih simbol" dan jangan dianggap `N*` (arbiter).

| Locale | Sistem | desimal | kelompok | Pola (standard) | dns | Catatan khusus |
|---|---|---|---|---|---|---|
| `en` | `latn` | `.` | `,` | `#,##0.###` | `latn` | acuan root |
| `id` | `latn` | `,` | `.` | `#,##0.###` | `latn` | — |
| `ms` | `latn` | `.` | `,` | `#,##0.###` | `latn` | — |
| `vi` | `latn` | `,` | `.` | `#,##0.###` | `latn` | — |
| `tr` | `latn` | `,` | `.` | `#,##0.###` | `latn` | — |
| `es` | `latn` | `,` | `.` | `#,##0.###` | `latn` | **`minimumGroupingDigits` = 2** |
| `de` | `latn` | `,` | `.` | `#,##0.###` | `latn` | — |
| `fr` | `latn` | `,` | **U+202F** (narrow no-break space) | `#,##0.###` | `latn` | jangan diganti spasi biasa tanpa mencatat |
| `ar` | `latn` | `.` | `,` | `#,##0.###` | `latn` | `minusSign` = U+200E + `-` |
| `ar` | `arab` | **U+066B** `٫` | **U+066C** `٬` | `#,##0.###` | — | `minusSign` = U+061C + `-` |
| `th` | `latn` & `thai` | `.` | `,` | `#,##0.###` | `latn` | kedua sistem pemisahnya sama |
| `hi` | `latn` & `deva` | `.` | `,` | **`#,##,##0.###`** | `latn` | kelompok gaya India |
| `bn` | `beng` & `latn` | `.` | `,` | **`#,##,##0.###`** | **`beng`** | default digit `beng` (U+09E6) |
| `ta` | `latn` & `tamldec` | `.` | `,` | **`#,##,##0.###`** | `latn` | — |
| `te` | `latn` | `.` | `,` | **`#,##,##0.###`** | `latn` | sistem `telu` memakai `#,##0.###` |
| `my` | `mymr` & `latn` | `.` | `,` | `#,##0.###` | **`mymr`** | default digit `mymr` (U+1040) |
| `km` | `latn` | `.` | `,` | `#,##0.###` | `latn` | sistem `khmr`: desimal **`,`** / kelompok **`.`** |
| `lo` | `latn` & `laoo` | `,` | `.` | `#,##0.###` | `latn` | — |
| `ko` `ja` `zh` `fil` | `latn` | `.` | `,` | `#,##0.###` | `latn` | `zh` punya sistem `hanidec` |

**Pola ringkas (bukti satuan kata)** → daftar mentah per locale di [`bilangan-lokal.md`](bilangan-lokal.md) §7.

## 2. Ejaan angka dalam lirik — bukti dari bench (baca mentah)

Sumber: `frasa/hasil/<kode>.json`, kunci `diff[*].cuplikan_lokal` (mesin) vs
`cuplikan_manusia` (manusia), field `lagu`/`asli_judul`/`ref`.

### 2a. Digit vs dieja — `ko` (pelajaran `3→sam`)
| | |
|---|---|
| Berkas | `hasil/ko.json` → `diff[1]` |
| Lagu | `IVE - LOVE DIVE (Romanized)` (asli: `IVE - LOVE DIVE (Fanchant Ver.)`) |
| `cuplikan_lokal` (mesin) | `3chomyeon doeneun geol` |
| `cuplikan_manusia` | `(Ooh) samchomyeon doeneun geol` |
| `ref` | `manusia` |

→ Mesin menulis **digit `3`**, manusia menulis **`sam`** pada posisi yang sama.
Aturan praktis: token angka dalam lirik bisa berupa **digit** atau **ejaan** —
kedua bentuk harus dikenali tokenisasi, jangan dipaksa jadi satu bentuk.

### 2b. Digit yang berfungsi sebagai **huruf** — `ar` (Arabizi)
| | |
|---|---|
| Berkas | `hasil/ar.json` → `diff[2]` |
| Lagu | `Hussain Al Jassmi - Boushret Kheir \| حسين الجسمي - بشرة خير (Romanized)` |
| `cuplikan_manusia` | `Ya marhab, alf khotwa 3azeeza` · `Oom nadi 3a el-Sa3eedi w-ebn akhook el-Bor Sa3eedi` · `W-ana hagi ma3 el-Sohagi wel-Qenawi wel-Sinawi` · `Wel-Isma3laweya yama kado el-3a` |

→ Digit `3` muncul **di dalam kata** sebagai lambang bunyi (pola Arabizi).
Menurut arbiter: kelasnya **tetap `Nd`**, dicatat sebagai *"berfungsi sebagai huruf"* —
**jangan** otomatis dipetakan ke huruf ataupun dibuang.

### 2c. Digit sebagai penanda struktur (bukan nilai)
Token berdigit di `cuplikan_*` lintas bahasa: `2:` `3:` `1]` `2]` — muncul di
`ar hi ja km ko lo my ru tet th tl tr zh` (hasil scan field `cuplikan*` seluruh
`hasil/*.json`). Ini **penanda segmen/baris**, bukan angka — jangan ikut diproses sbg nilai.

### 2d. Anomali — **perlu verifikasi**
- `hasil/lo.json` → `diff[0]`: token `tngkanepanthi1ainaich` (digit `1` menyatu dalam
  token romanisasi) — kemungkinan artefak sumber/transliterasi; **belum dipastikan**.

## 3. Angka sebagai token: digit vs dieja (keputusan lapisan teks)

| Pertanyaan | Jawaban berbasis data | Sumber |
|---|---|---|
| Digit mana yang dipakai mesin per locale? | `defaultNumberingSystem` CLDR (tabel di [`digit-dunia.md`](digit-dunia.md) §5) — default `latn` untuk hampir semua; **`my`→`mymr`, `bn`→`beng`** | CLDR `cldr-numbers-full` |
| Kapan teks Indonesia pakai digit vs huruf? | PUEBI: bilangan 1–2 kata ditulis **huruf**; angka dipakai utk data statistik, tahun, nomor, ukuran, nilai uang; angka tidak boleh membuka kalimat — **perlu verifikasi** ke naskah primer | PUEBI (ringkasan sekunder) |
| Apa yang terjadi bila teks dinormalisasi NFKC? | lihat §5 — beberapa kelas angka **berubah bentuk & kelas** | uji `unicodedata` |

## 4. Tahun & tanggal

### 4a. Pola tanggal per locale (CLDR `gregorian/availableFormats`, terverifikasi)

| Locale | `yMd` | `yMEd` |
|---|---|---|
| `en` | `M/d/y` | `E, M/d/y` |
| `fil` | `M/d/y` | `E, M/d/y` |
| `id` `ms` `vi` `th` `hi` `es` `bn` `ta` `te` `my` `km` `lo` | `d/M/y` | `E, d/M/y` (varian pemisah `E d/M/y`, `d/M/y E`) |
| `de` `he` `tr` | `d.M.y` | `E, d.M.y` / `d.M.y E` |
| `fr` | `dd/MM/y` | `E dd/MM/y` |
| `ru` `pl` | `dd.MM.y` | `ccc, dd.MM.y` |
| `ja` | `y/M/d` | `y/M/d(E)` |
| `ko` | `y/M/d` | `y/M/d E` (pola `Md` = `M. d.`) |
| `zh` | `y/M/d` | `y/M/dE` |
| `ar` | `d‏/M‏/y` (dengan **RLM U+200F**) | `E، d‏/M‏/y` |

### 4b. Format mesin (bukan gaya manusia)
- **ISO 8601**: tanggal `YYYY-MM-DD`, waktu `HH:MM:SS`, tanggal-minggu, ordinal,
  durasi `PnYnMnDTnHnMnS` — **edisi perlu verifikasi** (seri ISO 8601-1/8601-2).
- Pemisah ISO memakai `-` (**`Pd`**, U+002D) — bukan angka, bukan tanda hubung kata.
- CLDR tidak menyediakan "pola ISO" terpisah; pemakaian ISO = keputusan lapisan pemrosesan.

## 5. Jebakan normalisasi (NFKC) — hasil uji langsung (`unicodedata`, Unicode 16.0.0)

| Input | Kelas | NFKC | Kelas hasil | Akibat |
|---|---|---|---|---|
| `０` U+FF10 | `Nd` | `0` | `Nd` | digit fullwidth → ASCII (diinginkan) |
| `𝟎` U+1D7CE | `Nd` | `0` | `Nd` | digit matematika → ASCII (diinginkan) |
| `٣` U+0663 / `๓` U+0E53 / `३` U+0969 | `Nd` | **tidak berubah** | `Nd` | digit lokal **aman** dari NFKC (tidak ada dekomposisi) |
| `½` U+00BD | `No` | `1⁄2` (U+0031 + **U+2044** + U+0032) | `Nd`+`Sm`+`Nd` | **pecahan jadi3 karakter**; kelas hilang dari `No` |
| `⅓` U+2153 | `No` | `1⁄3` | `Nd`+`Sm`+`Nd` | idem |
| `↉` U+2189 | `No` | `0⁄3` | `Nd`+`Sm`+`Nd` | idem |
| `①` U+2460 | `No` | `1` | `Nd` | angka berlingkaran jadi digit polos |
| `²` U+00B2 | `No` | `2` | `Nd` | superskrip jadi digit polos (konteks pangkat hilang) |
| `Ⅰ` U+2160 | **`Nl`** | `I` | **`Lu`** ⚠ | **romawi jadi huruf Latin** — kelas angka hilang |
| `〇` U+3007 | `Nl` | `〇` | `Nl` | aman |

**Aturan turunan**: simpan bentuk **asli** di entri; NFKC hanya untuk pencocokan.
Jangan menormalkan `½`/`⅓`/`①`/`Ⅰ` sebelum kelas karakter diputuskan —
lihat arbiter: *"jangan pernah membuang karakter `L*`/`N*` saat membersihkan simbol"*.

## 6. Sitasi

- **Unicode CLDR** — `cldr-json/cldr-numbers-full`, `common/main/<locale>.xml`,
  `common/supplemental/numberingSystems.xml` (repo `unicode-org/cldr-json`).
- **The Unicode Consortium** — UCD 18.0.0 (`UnicodeData.txt`, `Blocks.txt`) + UAX #44;
  uji NFKC dengan `unicodedata` (Unicode 16.0.0 pada venv).
- **ISO 8601** — format tanggal/waktu/durasi mesin (edisi **perlu verifikasi**).
- **PUEBI** — Pedoman Umum Ejaan Bahasa Indonesia Disempurnakan (Kemendikbud) —
  aturan angka↔huruf (**perlu verifikasi** naskah primer).
- **Bench internal**: `frasa/hasil/ko.json`, `frasa/hasil/ar.json` (+ scan seluruh
  `hasil/*.json` utk token berdigit pada field `cuplikan*`).
- Aturan arbiter internal: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).
