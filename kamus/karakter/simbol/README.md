# Karakter · Simbol (mentah, tanpa terjemahan)

**Pertanyaan: karakter apa lagi yang dipakai selain huruf & angka?**

Kelas karakter ketiga: **simbol** — karakter yang BUKAN huruf dan BUKAN
angka (kategori Unicode **S\*** Symbol + **P\*** Punctuation). Mentah dulu.

## Isi (per blok/kelompok, saat dibangun)
- **Tanda baca**: `, . ! ? : ; " ' ( ) [ ] { } …` + gaya per bahasa
  (koma Arab `،` U+060C, titik Jepang `。` U+3002, koma Thailand `、`…)
- **Mata uang**: `$ € £ ¥ ₹ ₩ ₫ Rp** (rupiah = Rp huruf, catat!) **
- **Matematika**: `+ − × ÷ = ≠ < > ± √ ∞ % ‰`
- **Teknis**: `© ® ™ @ # & * / \ | ~ ^ ° § ¶`
- **Musikal**: `♩ ♪ ♫ ♬♭ ♯` (relevan utk notasi lagu)
- **Panah & mekanik**: `← ↑ → ↓ ↔ ⇒ • · …`
- **Emoji/ideograf modern**: kategori Emoticon/Simbol Pictografik — catat
  sebagai "penulisan modern", jangan campur dengan aksara bahasa.
- **Varian regional**: tanda khusus per blok (CJK: `《》「」【】`; Arab:
  `«»`; dll)

## Aturan batas (WAJIB)
Sebelum mengisi: baca [`../karakter/huruf/batas-kelas-karakter.md`](../batas-kelas-karakter.md)
— daftar jebakan huruf↔simbol (`₫`vs`đ`, `&`, `µ`, `Ⅰ`, `Rp`…). Arbiter =
Unicode General Category (`L*`=huruf, `N*`=angka, `P*/S*`=simbol) + catatan fungsi.

## Aturan
- MENTAH: daftar + blok Unicode + sitasi — TANPA padanan terjemahan
  (terjemahan simbol = bahasa05+ bila relevan; simbol umumnya universal).
- Pemisahan tegas: simbol ≠ huruf ≠ angka — jangan menyatu.
- Sumber: Unicode Charts (unicode.org/charts) + CLDR untuk simbol lokal.

## Status
- ⏳ BELUM DIISI — fondasi berikutnya setelah `karakter/huruf` & `karakter/angka`.
