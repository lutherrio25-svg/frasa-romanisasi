# Aksara Non-Latin ASIA — Inventaris per Tipe

> **Sumber blok & kode titik**: *The Unicode Standard* — unicode.org/charts,
> indeks per aksara di unicode.org/scripts (padanan ISO/IEC 10646).
> **Kerangka tipologi**: Daniels & Bright, *The World's Writing Systems*
> (Oxford UP, 1996) — 6 jenis aksara + jenis campuran. Standar romanisasi
> disitasi **per baris**. Cakupan: Asia Timur, Tenggara, Selatan, Barat/Tengah.
> Vietnam (Quốc ngữ), Melayu, Filipina = Latin → lihat `dunia-latinal.md` (folder ini).
> File ini mencatat **KEPUTUSAN**; kode romanisasi tetap di backend
> `../../../<kode>.py`.

## 0. Kerangka tipe (dipakai di bawah)
| Tipe | Prinsip | Wakil Asia |
|---|---|---|
| **alfabet sejati** | konsonan & vokal setara, 1 huruf ≈ 1 fonem | tipis: Mongolia vertikal (U+1800–), Cyrillic (Asia Utara, sudah di README) |
| **alfabet featural** | bentuk huruf meniru organ artikulasi | Hangul (ko) |
| **abjad** | vokal **tidak** ditulis (harakat opsional) | Arab, Ibrani, Syriak |
| **abugida** | konsonan bawa vokal inheren *a*; vokal lain = tanda | Devanagari, Thai, dst. (§5) |
| **syllabary** | 1 glif = 1 suku kata penuh (KV) | Kana (ja), Yi |
| **logografis** | 1 glif = 1 morfem/kata → **butuh kamus bacaan** | Hanzi |
| **campuran** | ≥2 sistem dalam satu teks | Jepang, Urdu |

## 1. LOGOGRAFIS (+ fonetik pendamping)
| Bahasa/negara | Aksara (blok Unicode) | Contoh | Romanisasi (KEPUTUSAN) | Sitasi |
|---|---|---|---|---|
| **zh** Tionghoa | Hanzi Sederhana & Tradisional: CJK Unified Ideographs U+4E00–U+9FFF (+Ext-A U+3400–U+4DBF, Ext-B U+20000–U+2A6DF) | 水 你 | **Pinyin tanpa nada** + apostrof suku kata; 1 hanzi = 1 suku kata, bacaan dari **kamus** (pypinyin) | GB/T 16159-2010 (正词法); ISO 7098:2015 |
| **ja** Jepang — Kanji | blok CJK sama + kokuji; bacaan on/kun ganda | 水 山 | **Hepburn**, bacaan via kamus+POS (fugashi); kanji lepas **jangan** di-pinyin-kan | Hepburn (1886; Modified Hepburn); ISO 3602 (kunrei) alternatif |
| **ko** Korea — Hanja | blok CJK sama (dipakai s.d. abad 20) | 水 | teks modern = RR; Hanja → bacaan Korea (hanja-sajeon), bukan romanisasi langsung | RR NIKL 2000 |
| **zh-TW** Taiwan — Bopomofo | Bopomofo/Zhuyin U+3100–U+312F (+Ext U+31A0–U+31BF); Hanzi Tradisional | ㄅ ㄓ | Zhuyin = fonetik resmi Taiwan; keluaran Latin tetap **pinyin**/Wade-Giles legacy | Taiwan MOE《國語注音符號》 |

## 2. SYLLABARY
| Bahasa/negara | Aksara (blok Unicode) | Contoh | Romanisasi (KEPUTUSAN) | Sitasi |
|---|---|---|---|---|
| **ja** Jepang — Kana | Hiragana U+3040–U+309F, Katakana U+30A0–U+30FF; Kana Supplement U+1B000–U+1B0FF (hentaigana); Kana Ext-B U+1AFF0–U+1AFFF (kana Taiwan/Hokkien) | あ ア | **Hepburn** (し→shi, つ→tsu); kana langsung, tanpa kamus | Hepburn; ISO 3602 |
| **ii** Yi (Tiongkok barat daya) | Yi Syllables U+A000–U+A48F + Yi Radicals U+A490–U+A4CF | ꀀ ꀁ | romanisasi Yi lokal (skema Latin Tiongkok); tak ada ISO | Unicode chart Yi; 彝文规范方案 |

## 3. FEATURAL
| Bahasa/negara | Aksara (blok Unicode) | Contoh | Romanisasi (KEPUTUSAN) | Sitasi |
|---|---|---|---|---|
| **ko** Korea | Hangul: Jamo U+1100–U+11FF, Syllables U+AC00–U+D7AF, Compatibility Jamo U+3130–U+318F | 가 한 | **Revised Romanization (RR)**; McCune-Reischauer = alternatif akademik | RR NIKL 2000 (국어의 로마자 표기법); MR 1939 |

## 4. ABJAD (vokal tak ditulis)
> Catatan: di Asia **tidak ada abjad lain** di luar keluarga Arab (Arab + turunan
> Aram/Syriak) dan Ibrani. Asia Barat/Tengah memakai Arab; Asia Selatan memakai
> Arab hanya untuk ur/ps/ku — sisanya abugida (§5). Kurdish juga ditulis Latin
> (Kurmanji, Turki) — sisi Latin.

| Bahasa/negara | Aksara (blok Unicode) | Contoh | Romanisasi (KEPUTUSAN) | Sitasi |
|---|---|---|---|---|
| **ar** Arab | Arab U+0600–U+06FF (+Sup U+0750–U+077F, Ext-A U+08A0–U+08FF; Pres. Forms U+FB50–U+FDFF, U+FE70–U+FEFF) | ا ب ش | **ISO 233**; harakat dibuang | ISO 233:1998; ISO 15919 |
| **fa** Persia (Iran) | Arab + پ چ ژ گ (U+067E, U+0686, U+0698, U+06AF) | پ گ | ALA-LC Persia (turunan ISO 233) | ISO 233-3 (Persia); ALA-LC |
| **ur** Urdu (Pakistan) | Arab + ٹ ڈ ڑ ں ے ھ (U+0679…U+06D2), gaya **Nastaliq** | ٹ ے | ALA-LC Urdu | ALA-LC Romanization Tables: Urdu |
| **ps** Pashto (Afghanistan) | Arab + ځ څ ښ ږ (U+0681, U+0685, U+069A, U+0696) | ښ ږ | ALA-LC Pashto | ALA-LC |
| **he** Ibrani (Israel) | Hebrew U+0590–U+05FF (+Pres. Forms U+FB1D–U+FB4F) | א ב ש | **ISO 259** (niqqud opsional → dibuang) | ISO 259:1984; ALA-LC Hebrew |
| **syr** Syriak (Irak/Suriah/Lebanon; Malankara, India) | Syriac U+0700–U+074F (+Supplement U+0860–U+086F) | ܐ ܒ | transliterasi akademik (tak ada ISO) | ALA-LC Syriac |

## 5. ABUGIDA — terbesar di Asia Selatan + Tenggara (rumpun Brahmi)
| Bahasa/negara | Aksara (blok Unicode) | Contoh | Romanisasi (KEPUTUSAN) | Sitasi |
|---|---|---|---|---|
| **hi/ne/mr** India, Nepal | Devanagari U+0900–U+097F (+Ext U+A8E0–) | अ क श | **IAST + pasca-proses gaya polos** (schwa, c→ch, v→w) — bench 0,465→0,884 | ISO 15919:2001 / IAST |
| **bn/as** Bangladesh, India | Bengali U+0980–U+09FF | অ ক | ISO 15919 (diakritik dipertahankan) | ISO 15919 |
| **pa** Punjab (India) | Gurmukhi U+0A00–U+0A7F | ਅ ਕ | ISO 15919 | ISO 15919 |
| **gu** Gujarat | Gujarati U+0A80–U+0AFF | અ ક | ISO 15919 | ISO 15919 |
| **or** Odisha | Oriya/Odia U+0B00–U+0B7F | ଅ କ | ISO 15919 | ISO 15919 |
| **ta** Tamil | Tamil U+0B80–U+0BFF | அ ஃ க | acuan ISO 15919; **KEPUTUSAN: simpan polos tanpa diakritik vokal** (ā→a, ī→i, ṇ→n) — diakritik hanya untuk analisis | ISO 15919:2001 |
| **te** Telugu | Telugu U+0C00–U+0C7F | అ క | ISO 15919 | ISO 15919 |
| **kn** Kannada | Kannada U+0C80–U+0CFF | ಅ ಕ | ISO 15919 | ISO 15919 |
| **ml** Malayalam | Malayalam U+0D00–U+0D7F | അ ക | ISO 15919 | ISO 15919 |
| **si** Sri Lanka | Sinhala U+0D80–U+0DFF | අ ක | ISO 15919 | ISO 15919 |
| **dv** Maladewa | Thaana U+0780–U+07BF (kanan→kiri) | ހ ށ | transliterasi Dhivehi Latin (tak ada ISO) | Unicode chart Thaana |
| **th** Thailand | Thai U+0E00–U+0E7F | ก ข | **RTGS** (transkripsi, per-kata) | RTGS Royal Society of Thailand; ISO 11940-1/-2 (transliterasi teknis) |
| **lo** Laos | Lao U+0E80–U+0EFF | ກ ຂ | Lao→Thai lalu **RTGS/pythainlp** (menang 25/31 vs anyascii 13/31) | Unicode; RTGS sebagai acuan |
| **my** Myanmar | Myanmar U+1000–U+109F (+Ext-A U+A9E0–) | က စ | backend tulis-sendiri (bench 0,040→0,161); kandidat MLC | MLC (Myanmar Language Commission); tanpa ISO tunggal |
| **km** Kamboja | Khmer U+1780–U+17FF (+Simbol U+19E0–U+19FF) | ក ខ | **anyascii (ISC) sementara**; Genius = 0, menunggu data | Unicode; tanpa standar resmi |
| **bo** Tibet (Tiongkok, Bhutan, Nepal, India) | Tibetan U+0F00–U+0FFF | ཀ ཁ | **Wylie** (akademik) | Wylie, HJAS 22 (1959); THL |
| **nod** Thai Utara/Laos/Myanmar | Tai Tham (Lanna/Dhamma) U+1A20–U+1AAF | ᨠ | transliterasi Tai Tham; tak ada ISO | Unicode chart Tai Tham |
| **jv** Jawa (Indonesia) | Javanese U+A980–U+A9DF | ꦲꦤꦕꦫꦏ | transliterasi sastra konvensional; tak ada ISO | Unicode chart Javanese |
| **ban** Bali | Balinese U+1B00–U+1B7F | ᬅᬓ | idem (konvensi sastra) | Unicode chart Balinese |
| **su** Sunda | Sundanese U+1B80–U+1BBF | ᮃᮊ | idem; tak ada ISO | Unicode chart Sundanese |
| **bug** Bugis/Makassar | Lontara U+1A00–U+1A1F; Rejang U+A930–U+A95F, Batak U+1BC0–U+1BFF | ᨀ | idem | Unicode (Nusantara) |

## 6. CAMPURAN
| Bahasa/negara | Aksara (blok Unicode) | Contoh | Romanisasi (KEPUTUSAN) | Sitasi |
|---|---|---|---|---|
| **ja** Jepang | Kanji (CJK) + Hiragana + Katakana + angka/Latin — 3 sistem dalam 1 kalimat | 私は水を飲む | **Hepburn** untuk seluruh teks: kanji lewat kamus bacaan (multi-baca → konteks wajib), kana langsung | Hepburn; ISO 3602 |
| **ur** Urdu (Pakistan) | Arab-**Nastaliq**: abjad Arab + tambahan Persia/Urdu + ligatur (Pres. Forms U+FB50–) | ٹھیک ہے | ALA-LC Urdu (Nastaliq = gaya tulis, bukan blok terpisah) | ALA-LC Urdu |

## 7. Ringkasan
- **Abugida** = mayoritas mutlak (21 aksara di §5; hampir semua turunan Brahmi). **Abjad** = 6 (Arab+4 turunan, Ibrani, Syriak). **Syllabary** = 2. **Logografis** = 2 (Hanzi, Kanji/Hanja sebagai pemakaian blok sama). **Featural** = 1 (Hangul). **Campuran** = 2 (ja, ur).
- Tipe menentukan kebutuhan data: logografis **wajib kamus bacaan** (zh/ja/ko); abugida **wajib aturan vokal inheren + virama/pulli**; abjad **wajib aturan vokal tak tertulis**; syllabary **hanya pemetaan tabel**.
- Normalisasi: NFC simpan; NFD analisis; zh tradisional↔sederhana dicatat per entri; nada (zh) & harakat/niqqud dibuang saat simpan.

**Sitasi**: Unicode Standard (unicode.org/Public/UCD/latest) · ISO/IEC 10646 · Daniels & Bright 1996 · ISO 15919:2001 · ISO 233:1998 (+233-3 Persia) · ISO 259:1984 · ISO 7098:2015 · GB/T 16159-2010 · ISO 3602:1989 (kunrei) · Hepburn 1886/Modified Hepburn · RR NIKL 2000 · MR 1939 · RTGS Royal Society of Thailand · ISO 11940-1/-2 · Wylie HJAS 22 (1959) · ALA-LC Romanization Tables (Urdu, Pashto, Persian, Hebrew, Syriac, Mongolian) · Taiwan MOE 注音符號 · MLC Myanmar.
