# Karakter · Angka (mentah, tanpa terjemahan)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| inventaris angka dunia: digit · bilangan lokal · penulisan dalam teks | N\* 2.247 titik [Nd 770 · Nl 562 · No 915] · 119 blok · 77 set digit | inventaris selesai · lapisan arti/terjemahan angka menyusul |

**Sumber / bukti:** UCD 18.0.0 · CLDR · ISO 8601 — sitasi lengkap di **Sitasi utama**

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

**Pertanyaan: bagaimana bahasa ini menulis bilangan?**

Setelah huruf (karakter·huruf) → **angka**. Semuanya dicatat MENTAH dulu — belum
diterjemahkan — supaya fondasi rapi sebelum lapisan terjemahan.
Kelas mengikuti arbiter [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md):
`N*` = angka = **`Nd` (digit) + `Nl` (angka lain/romawi) + `No` (pecahan dll.)**.

## Isi folder (inventaris dunia — selesai 2026-12-10)

> **Daftar lengkap per blok** (scan UCD 18.0.0): [`daftar-lengkap-angka.md`](daftar-lengkap-angka.md)
> — N\* 2.247 titik terenumerasi penuh (Nd 770 · Nl 562 · No 915).

| File | Cakupan |
|---|---|
| [`digit-dunia.md`](digit-dunia.md) | **DIGIT (`Nd`)**: standar dunia (0-9, fullwidth, matematika) + **77 set digit** (**68 lokal** +9 umum/standar: latn, fullwidth, matematika) per kawasan (Asia Selatan 34 · Asia Tenggara 19 · Afrika 4 · Dunia Arab 2 · Asia Tengah/Dataran Tinggi 2 · perbatasan 7 · umum/digital 9) + peta digit default vs native per bahasa kita (CLDR) + jebakan rentang |
| [`bilangan-lokal.md`](bilangan-lokal.md) | **SISTEM BILANGAN (bukan digit)**: posisi nilai tempat & pola kelompok CLDR · angka romawi (`Nl`, 39 titik) · pecahan (21 run) · superskrip/subskrip · angka berlingkaran (12 run/235 titik) · satuan kata per locale (pola ringkas CLDR, mentah) · angka kuno/naskah per wilayah (49 baris) |
| [`angka-dalam-teks.md`](angka-dalam-teks.md) | **PENULISAN DALAM TEKS**: pemisah ribuan/desimal per locale (CLDR, kode titik pemisah) · ejaan angka dalam lirik (bukti bench: ko `3chomyeon` vs `samchomyeon`; ar digit sbg huruf `3azeeza`) · token digit vs dieja · tahun/tanggal (pola CLDR + ISO 8601) · jebakan NFKC |

## Rekap angka (hasil scan UCD 18.0.0 — anti-dobel, angka = isi file)

| Kelas | Titik kode | Blok |
|---|---|---|
| `Nd` digit | **770** (77 set × 10) | 69 |
| `Nl` angka lain | **562** | 10 |
| `No` non-digit | **915** | 55 |
| **Σ `N*`** | **2.247** | **119 blok unik** |

- **77 set digit** = **78 sistem `numeric` CLDR − `hanidec`** (dicek per titik awal — tidak ada yang hilang).
- Digit di **Eropa/Amerika/Oseania: 0 set** (jujur: `latn` saja; angka kuno Eropa = `Nl`/`No`).
- Selisih vs `unicodedata` venv (Unicode **16.0.0** = 1.911 titik): **336 titik** penambahan
  Unicode 17/18 (Archaic Cuneiform 311, Tolong Siki 10, tanda kuneiform 15) → daftar disusun dari UCD 18.0.0.

## Aturan
- MENTAH dulu: daftar digit + pola bilangan per bahasa, **TANPA padanan terjemahan**
  (terjemahan angka = lapisan `03-arti-dan-bukti`, menyusul).
- Setiap kelompok wajib menyebut **sumbernya** (UCD / CLDR / ISO 8601 / PUEBI / Royal Society / bench).
- **Verifikasi programatik sebelum menyebut kode titik**: parse `UnicodeData.txt` +
  `Scripts.txt` (bukan ingatan); yang belum dicek ditandai **perlu verifikasi**.
- Untuk bahasa Latin (ms/tl/tet/vi/tr): angka = standar Arab (0-9) — dicatat sebagai
  "standar" + pengecualian (mis. Vietnam: pemisah `,` desimal / `.` ribuan).

## Sitasi utama
- **Unicode UCD 18.0.0** — `Blocks.txt`, `UnicodeData.txt`, `Scripts.txt`
  (`unicode.org/Public/UCD/latest/ucd/`); UAX #44 (kategori `N*`).
- **Unicode CLDR** — `numberingSystems.xml` (78 `numeric` + 19 `algorithmic`),
  `cldr-json/cldr-numbers-full`, `common/main/<locale>.xml` (pemisah, pola, pola ringkas, tanggal).
- **ISO 8601** (tanggal/waktu mesin) · **PUEBI** (angka↔huruf, id) · **ราชบัณฑิตยสภา / Royal Society**
  (angka th) — detail aturan kedua yang terakhir **perlu verifikasi** naskah primer.
- **Bench internal** `../../../hasil/*.json` (ko, ar, + scan `cuplikan*` seluruh bahasa).

## Batas kelas (WAJIB dibaca sebelum isi karakter/simbol)
Banyak karakter berbatasan huruf↔simbol↔angka (`₫` vs `đ`, `&`, `µ`, `Ⅰ`, `Rp`…) —
aturan arbiter + daftar jebakan: [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).
Trap khusus angka (sudah diverifikasi): `U+2183/2184` (romawi = huruf), `U+2071/207F`
(superskrip = `Lm`), `U+0E5A–0E5F` (bukan digit Thai), `½` vs `1/3`, `Ⅰ`→NFKC→`I`.

## Status
- ✅ `digit-dunia.md` — 77 set digit + peta CLDR per bahasa kita + jebakan rentang.
- ✅ `bilangan-lokal.md` — romawi/pecahan/superskrip/berlingkaran/satuan kata/angka kuno.
- ✅ `angka-dalam-teks.md` — pemisah CLDR + bukti bench lirik + token + tanggal + NFKC.
- ⏳ Lapisan arti/terjemahan angka (03-arti-dan-bukti) — menyusul; file ini sengaja mentah.
- ⏳ Yang ditandai **perlu verifikasi**: atribusi kawasan7 set digit jarang (§3f digit-dunia),
  naskah primer PUEBI & Royal Society, edisi ISO 8601, anomali token `hasil/lo.json`.


**Builder** — `(scan UCD 18.0.0 + CLDR — panen manual, tanpa skrip bangun di repo)`
**Gerbang** — `python alat/uji_tahap1.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau
