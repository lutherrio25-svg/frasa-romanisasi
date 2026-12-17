# Karakter · Simbol (mentah, tanpa terjemahan)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| kelas P\* tanda baca + S\* simbol [mentah, tanpa terjemahan] | P\* 860 · S\* 8.760 titik kode [UCD 18.0.0] | selesai · inventaris emoji per karakter belum |

**Sumber / bukti:** UCD 18.0.0 · CLDR · Wikipedia *Quotation mark* [sekunder]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

**Pertanyaan: karakter apa lagi yang dipakai selain huruf & angka?**

Kelas karakter ketiga: **simbol** — karakter yang BUKAN huruf dan BUKAN
angka (kategori Unicode **S\*** Symbol + **P\*** Punctuation). Mentah dulu.

## Isi folder (inventaris dunia — SELESAI 2026-12-10)

> **Daftar lengkap per blok** (scan UCD 18.0.0): [`daftar-lengkap-simbol.md`](daftar-lengkap-simbol.md)
> — P\* 860 + S\* 8.760 titik, keluaran parser.

| Kelompok | File | Isi ringkas |
|---|---|---|
| **P\*** — tanda baca | [`tanda-baca-dunia.md`](tanda-baca-dunia.md) | 9 tabel / **100 baris entri**: Latin ASCII, Latin-1, General Punctuation, gaya kutip per tradisi (Prancis/Jerman/Rusia/Indonesia/Jepang/…), CJK, Arab, Ibrani, Yunani, Kiril, Devanagari/Myanmar/Ethiopic/Thai, kategori Po/Pd/Ps/Pe/Pf/Pc, pengecualian fungsional, batas Z* |
| **S\*** — simbol | [`simbol-dunia.md`](simbol-dunia.md) | 11 tabel / **138 baris entri** + **10 baris daftar blok Sc**: 63 Sc (daftar lengkap + CLDR per negara), Sm matematika, Sk modifier, So teknis, musical, panah/geometri, emoji per blok, varian regional, batas kelas |
| Bersejarah | [`simbol-bersejarah.md`](simbol-bersejarah.md) | 4 tabel / **22 baris entri**: swastika (TIDAK punya kode titik — temuan scan), I Ching, Ancient Symbols, alkimia, simbol agama, huruf-simbol (Runic = Lo) |

**Rekap kategori (dihitung penuh U+0000–U+10FFFF, UCD **18.0.0** — scan ulang
2026-12-10; angka UCD 16.0.0 lama = P\* 855/S\* 8514, kini diperbarui):**
- **P\* = 860** kode titik → Po 643 · Ps 80 · Pe 78 · Pd 27 · Pi 12 · Pf 10 · Pc 10
- **S\* = 8760** kode titik → So 7561 · Sm 1005 · Sk 127 · Sc 67
- **Blok kunci**: Currency Symbols U+20A0–20CF (33 Sc) · Mathematical
  Operators U+2200–22FF (256 Sm semua) · Arrows U+2190–21FF (27 Sm + 85 So) ·
  General Punctuation U+2000–206F (69 P\*) · CJK Symbols & Punctuation
  U+3000–303F (27 P\*) · Emoticons U+1F600–1F64F (80 So) · Misc Symbols and
  Pictographs U+1F300–1F5FF (768) · Dingbats U+2700–27BF (192) ·
  Musical Symbols U+1D100–1D1FF (195 So dari 233) · Ancient Symbols
  U+10190–101CF (14) · Alchemical U+1F700–1F77F (124)

## Aturan batas (WAJIB sudah dibaca)
Arbiter + daftar jebakan huruf↔simbol↔angka (`₫` vs `đ`, `&`, `µ`, `Ⅰ`, `Rp`,
`°F`…): [`../batas-kelas-karakter.md`](../batas-kelas-karakter.md).
Ringkasannya menempel di tiap file (bagian "batas kelas").

## Aturan
- MENTAH: daftar + blok Unicode + sitasi — TANPA padanan terjemahan.
- Pemisahan tegas: simbol ≠ huruf ≠ angka — jangan menyatu.
- Semua kode titik/nama/kategori **diverifikasi programatik**
  (`unicodedata.name()/category()`, Python 3.14 / Unicode 16.0.0) —
  yang belum dicek ditandai `perlu verifikasi`.
- Sumber: Unicode Charts + UCD (unicode.org), CLDR (simbol mata uang per
  negara), Wikipedia *Quotation mark* (konvensi kutip per bahasa, sitasi
  sekunder). Rincian di bagian "Referensi" tiap file.

## Status
- ✅ `tanda-baca-dunia.md` — kelas P* (**860** kode titik terpetakan, UCD 18.0.0).
- ✅ `simbol-dunia.md` — kelas S* (**8760** kode titik, UCD 18.0.0; Sc 67 daftar lengkap).
- ✅ `simbol-bersejarah.md` — temuan scan swastika + simbol kuno.
- ⏳ belum: inventaris emoji **per karakter** (baru per blok, 1600+ titik);
  varian presentasi (NFKC) sebagai tabel khusus.


**Builder** — `(scan UCD 18.0.0 + CLDR — panen manual, tanpa skrip bangun di repo)`
**Gerbang** — `python alat/uji_tahap1.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau
