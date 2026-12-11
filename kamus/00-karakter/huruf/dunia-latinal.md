# Dunia Huruf Latin — Inventaris per Kawasan

> Pelengkap [`huruf-universal.md`](huruf-universal.md): inventaris **huruf
> khusus** Latin (di luar A–Z polos) per kawasan. Sumber blok: **The Unicode
> Standard** (unicode.org/Public/UCD/latest) · tipologi: **Ethnologue** (ISO
> 639) · **WALS** · **CLDR**; ortografi resmi per negara di §1–§5. Non-Latin →
> folder ini (`asia.md`, `dunia-lainnya.md`).

## 0. Pengantar

**Latin = alfabet sejati**: alfabet konsonan+vokal tempat semua fonem huruf
ditulis (bukan aksara suku kata) → paling mudah diromanisasi; bench Latin kita
(ms/tl/tet/vi/tr) sudah di skor tertinggi (0,9+). Cakupan: **~130+ negara di
semua benua**; Ethnologue: >70% bahasa kini ditulis Latin. Tiga lapis varian
pemisah tradisi:

1. **Varian alfabet** — inti A–Z (U+0041–U+005A / a–z) identik di semua;
   yang berbeda hanya huruf tambahan di luarnya.
2. **Tradisi penulisan** — uppercase/lowercase, kapitalisasi, case khusus
   (tr: `I↔ı, i↔İ` — jangan `.lower()` global).
3. **Diakritik per tradisi** — tiap tradisi memetakan fonem berbeda: macron
   (vi, baltik, māori), ogonek (pl), cedilla (tr, pt), koma-bawah (ro),
   titik-bawah (yo, ig), hook (ha), caron (cs, sk, hr), double acute (hu),
   stroke (pl, lv, is), ligatur (nl, fr).

## 1. EROPA

| Negara/bahasa | Huruf khusus (di luar A–Z) | Blok Unicode |
|---|---|---|
| Denmark · Norwegia · Swedia · Faroe | å æ ø / ä ö / á í ó ú ý ð | Latin-1 |
| Islandia | ð þ æ + á é í ó ú ý | Latin-1 |
| Finlandia (+ Sami: š ž) | ä ö š ž | Latin-1 + Ext-A |
| Estonia | õ ä ö ü š ž | Latin-1 + Ext-A |
| Latvia | ā ē ī ū ļ ķ ŗ | Ext-A |
| Lithuania | ą č ė į š ų ū ž | Ext-A |
| Ceko | č ď ě ň ř š ť ů ý ž + á é í ó ú | Ext-A + Latin-1 |
| Slovakia | ä ď ľ ĺ ň ô ŕ š ť ý ž | Ext-A + Latin-1 |
| Polandia | ą ć ę ł ń ś ź ż + ó | Ext-A + Latin-1 |
| Kroasia · Bosnia · Slovenia · Serbia (Latin) | č ć đ š ž | Ext-A (đ U+0111) |
| Hungaria | á é í ó ö ú ü + ő ű | Ext-A (double acute) |
| Turki | ç ğ ı İ ö ş ü | Latin-1 (ç U+00E7) + Ext-A (ğ U+011F ı U+0131 İ U+0130 ş U+015F) |
| Rumania | ă â î ș ț | Ext-A (ă U+0103) + **Ext-B** (ș U+0219 ț U+021B) |
| Prancis (Pr, QC) | à â ç é è ê ë î ï ô ù û ü œ ÿ | Latin-1 + Ext-A (œ U+0153) |
| Jerman (DE) · Austria · Swiss | ä ö ü ß (Eszett `ß` U+00DF) | Basic Latin + Latin-1 |
| Spanyol (ES + Amerika Latin) | á é í ó ú ü ñ | Latin-1 (ñ U+00F1) |
| Portugis (PT, BR, AO, MZ, TL) | á à â ã ç é ê í ó ô õ ú ü | Latin-1 (ã U+00E3 õ U+00F5 ç U+00E7) |
| Italia | à è é ì í î ò ó ù ú | Latin-1 |
| Belanda | ij + ĳ; Frisia: â ê î ô ú û | Latin-1 + Ext-A |
| Irlandia (Gaélik) · Skotlandia | á é í ó ú (+ à è ì ò ù) | Latin-1 |
| Wales | â ê î ô ŵ ŷ | Ext-A |
| Malta | ċ ġ ħ ż | Ext-A |
| Albania | ç ë | Latin-1 |
| Esperanto | ĉ ĝ ĥ ĵ ŝ | Ext-A |

**Sumber Eropa**: Unicode (blok di atas) + otoritas ortografi nasional per
negara: Dansk Sprognævn · Norsk språkråd · Svenska språknämnden · Íslensk
málnefnd · Eesti Keele Instituut · Latvijas Valodas padome · Lietuvių kalbos
komisija · MŠMT *Pravidla* (cs) · Rada Języka Polskiego · IHJJ (hr) · MTA
helyesírás (hu) · **TDK** (tr) · Academia Română · RAE/ASALE · Acordo
Ortográfico 1990 · Accademia della Crusca · Nederlandse Taalunie · Foras na
Gaeilge · Welsh Language Commission · Kunsill Nazzjonali tal-Malti · Akademio
de Esperanto.

## 2. AMERIKA

| Negara/bahasa | Huruf khusus | Blok |
|---|---|---|
| AS · Kanada · Karibia Inggris | polos A–Z (diakritik hanya pinjaman: café, naïve) | Basic Latin |
| Meksiko + Amerika Latin (es) | ñ á é í ó ú ü ¡ ¿ | Latin-1 |
| Brasil + Lusophone (pt) | ã õ ç á à â é ê í ó ô ú ü | Latin-1 |
| Kanada Prancis (qc) | accents sama dengan pr | Latin-1 |
| Haiti — Kreyòl | à á â è é ê ë î ï ô ù û ü ç | Latin-1 |
| Quechua (PE, BO, EC, GT) | ñ | Latin-1 |
| Guaraní (PY) | ñ ã ï á é í ó ú | Latin-1 |
| Nahuatl (MX) | vokal panjang ā ē ī ō | Ext-A (macron) |

**Sumber Amerika**: RAE/ASALE *Ortografía* (2010) · Acordo Ortográfico 1990 ·
Academia Mexicana de la Lengua · *Gramática ortográfica quechua* — Min.
Pendidikan Perú (2014) · Academia de la Lengua Guaraní (2010) · Ortigrafi
Kreyòl Ayisyen (dekrit 1979).

## 3. AFRIKA

| Negara/bahasa | Huruf khusus | Blok |
|---|---|---|
| Swahili (KE, TZ, UG, CD) | **polos A–Z** | Basic Latin |
| Hausa (NG, NE) — ortografi Boko | **ɓ ɗ ƙ ƴ** (besar Ɓ Ɗ Ƙ) | **IPA Ext**: ɓ U+0253 ɗ U+0257 · **Ext-B**: ƙ U+0199 ƴ U+01B4 |
| Yoruba (NG) | **ẹ ọ ṣ** + à á è é ì í ò ó | **Ext-Additional**: ẹ U+1EB9 ọ U+1ECD ṣ U+1E63 |
| Igbo (NG) | **ị ọ** + à á è é ì í ò ó | Ext-Additional: ị U+1ECB ọ U+1ECD |
| Afrikaans (ZA, NA) | polos + pinjaman ä ö ê | Basic + Latin-1 |
| Somali (SO, DJ) | polos A–Z (tanda ʼ) | Basic Latin |
| Zulu · Xhosa · Shona · Lingala · Krio | polos A–Z (huruf klik c q x) | Basic Latin |

**Sumber Afrika**: Unicode + Bakita/Baraza la Kiswahili · Hausa Standard
Orthography Boko (NG) · Yoruba Orthography Committee (1974) · Igbo Orthography
Committee (1961/1982) · WAT + Taalkommissie (af) · KBBI/TBK (id) · Dewan Bahasa
dan Pustaka (ms).

## 4. OSEANIA

| Negara/bahasa | Huruf khusus | Blok |
|---|---|---|
| Māori (NZ) | ā ē ī ō ū (macron) | Ext-A |
| Hawaiʻi | ā ē ī ō ū + **ʻokina ʻ** | Ext-A + Modifier (ʻ U+02BB) |
| Samoan | ā ē ō | Ext-A |
| Tahiti · Cook Islands Māori | ā ē ī ō ū | Ext-A |
| Tok Pisin (PG) · Bislama (VU) · Fijian · Tongan · Nauruan | **polos A–Z** | Basic Latin |

**Sumber Oseania**: Te Taura Whiri i te Reo Māori · Pūnana Leo / kumuʻōlelo
Hawaiʻi · Pule o le Gagana Sāmoa · Tryon & Charpentier *Bislama Dictionary* ·
tok pisin orthography (PNG).

## 5. ASIA (bahasa berhuruf Latin)

| Negara/bahasa | Huruf khusus | Blok |
|---|---|---|
| Filipina (tl/fil, Pilipino) | ñ + takik á é í ó ú | Latin-1 (ñ U+00F1) |
| Indonesia (id) · Malaysia/Brunei (ms) · Jawa/Sunda/Toraja/Makassar (ID, Latin) | polos A–Z — polos A–Z (ejaan lama `ē` dihentikan) | Basic Latin |
| Vietnam (vi) | **seluruh Latin Extended Additional** + đ/Đ + ơ/ư + 6 nada | U+1E00–U+1EFF |
| Uzbekistan (uz) | **oʻ gʻ** (ʻ = U+02BB, sering diganti apostrof ASCII) + ch sh ng | Modifier U+02B0–U+02FF |
| Azeri (az) — Latin resmi | **ə** + ç ğ ı ö ş ü | **IPA Ext ə U+0259** + Latin-1 + Ext-A |
| Turkmen (tk) | ä ö ü ž ň | Ext-A (ž U+017E ň U+0148) + Latin-1 |
| Kazakh (kz) — rencana Latinisasi (draft 2020) | belum resmi dipakai | — |
| Mongolia (mn) | **bukan Latin** — Cyrillic resmi; Latin hanya transliterasi informal | — |
| Maldivi (dv) | Dhivehi = Thaana; Latin hanya romanisasi informal | — |

**Sumber Asia**: Komisyon sa Wikang Filipino · KBBI/EBBI (id) · Dewan Bahasa
dan Pustaka (ms) · quy tắc chính tả **Quoc ngu** · *Oʻzbek tilida imlo
qoidalari* · *Azərbaycan dilində imla qaydaları* (NMA/MEK) · Türkmen dili
standarty.

## 6. Tabel ringkas blok Unicode yang dipakai

| Blok | Rentang | Pemakai utama (contoh) |
|---|---|---|
| Basic Latin | U+0041–U+007E | semua bahasa (A–Z a–z 0–9) |
| Latin-1 Supplement | U+00C0–U+00FF | Romance, Nordik, Baltik: ñ ç å æ ø ö ã õ |
| Latin Extended-A | U+0100–U+017F | Ceko/PL/HR/HU/TR/LV/LT + macron Oseania: č ř ł ą đő ű ı ā |
| Latin Extended-B | U+0180–U+024F | ș U+0219 ț U+021B (ro) · ƙ U+0199 ƴ U+01B4 (ha) |
| IPA Extensions | U+0250–U+02AF | ə U+0259 (az) · ɓ U+0253 ɗ U+0257 (ha) · ɔ U+0254 |
| Latin Extended Additional | U+1E00–U+1EFF | vi + yo/ig: ơ ư ạ ẹ U+1EB9 ọ U+1ECD ị U+1ECB ṣ U+1E63 |
| Modifier Letters | U+02B0–U+02FF | ʻ U+02BB (haw, uz) · ʼ U+02BC |

**Sitasi**: The Unicode Consortium — *The Unicode Standard*, UCD · ISO/IEC
10646 · Ethnologue (ISO 639) · WALS · CLDR · + otoritas ortografi §1–§5.
Lisensi Unicode = bebas; KBBI/TDK/RAE = sitasi saja, jangan salin isi kamus.

## 7. Catatan proyek (relevansi bank Latin kita)

- **Sudah dibench**: `ms` (A–Z polos) · `tl` (ñ) · `tet` (ç/ã pinjaman —
  verifikasi per entri) · `vi` (Ext-Additional penuh) · `tr` (ç ğ ı İ ö ş ü +
  case khusus) — peta di [`huruf-universal.md`](huruf-universal.md) §6.
- **Kandidat Latin lanjut**: **pt** & **es** (pinjaman massif ke ms/tet:
  ã õ ç ñ) → **id** (ms-varian, beda ejaan KBBI) → **fr** (œ ü), **af**,
  **haw/māori** (macron).
- **Peringatan teknis**: (1) Rumania wajib **ș U+0219 / ț U+021B** (koma-
  bawah), bukan varian legacy ş/ţ U+015F/U+0163; (2) `ɓ` U+0253 & `ɗ` U+0257
  di **IPA Extensions**, bukan Ext-B (huruf besar Ɗ/Ƙ di Ext-B); (3) `ʻ` (uz,
  haw) U+02BB ≠ apostrof ASCII `'`; (4) simpan **NFC**, NFD hanya untuk
  pencarian (vi sensitif), case-folding `tr` jangan `.lower()` global.
- **Di luar kelompok ini**: Kiril (ru, bg, sr…) & Yunani (el — alfabet
  sendiri) → `asia.md`/`dunia-lainnya.md`.
