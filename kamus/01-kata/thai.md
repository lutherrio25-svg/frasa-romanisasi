# Thai (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa yang dipakai penutur Thailand?**

Aturan **identik dengan lapisan karakter** ([`../karakter/README.md`](../00-karakter/README.md)):
MENTAH tanpa arti · sumber+lisensi wajib · verifikasi programatik · bentuk dasar.
**Skrip: Thai (abugida)** — bukan Latin; baris biasa di lapisan kata (kolom metadata).

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi | Catatan jujur |
|---|---|---|---|
| Swadesh Wiktionary (`Appendix:Thai_Swadesh_list` — tabel manual) | 207 konsep | CC BY-SA4.0 | kolom Thai saja — kolom *Transliteration* (romanisasi) TIDAK ikut; label asal (Sanskrit) dibuang dari bentuk |
| `wordfreq`3.1.1 (`th`) | **TIDAK ADA** | — | **jujur: `LookupError`** (bukan fallback — th memang tak ada di wordfreq) — frekuensi Thailand = menyusul (korpus terpisah) |
| `pythainlp.corpus.tnc` (`tnc_freq.txt` — Thai National Corpus) | **106.122 kata unik · 33.535.658 token** | CC0-1.0 | **pengganti frekuensi** — wordfreq `th` memang tak ada; entri TNC sudah tersegmentasi kata |

> **Tanda `M*` DIPERTAHANKAN** untuk Thai (berbeda dari Arab/Rusia):
> vokal di atas/bawah (`ิ ี ุ ู`) & tanda nada (`่ ้ ๊ ๋`) = **fonem wajib**
> menempel huruf — membuangnya = merusak kata. Konsisten aturan
> [`batas-kelas-karakter.md`](../00-karakter/batas-kelas-karakter.md):
> `L*`+`M*` = huruf utuh (NFC). (Arab/Rusia beda: tanda mereka = metadata
> pelafalan opsional → boleh dibuang.)

##1. Swadesh 207 konsep (0 kosong → `perlu verifikasi`)

| № | Kata (mentah) | Romanisasi (mesin) |
|---|---|
| 1 | ฉัน, ผม, กู | chan, phom, ku |
| 2 | คุณ, เธอ, มึง | khun, thoe, mueng |
| 3 | เขา | khao |
| 4 | เรา, พวกเรา | rao, phuakrao |
| 5 | พวกคุณ | phuakkhun |
| 6 | พวกเขา | phuakkhao |
| 7 | นี้, นี่ | ni, ni |
| 8 | นั้น, นั่น | nan, nan |
| 9 | ที่นี่ | thini |
| 10 | ที่นั่น | thinan |
| 11 | ใคร, ผู้ใด | khain, phudai |
| 12 | อะไร | arai |
| 13 | ที่ไหน, ที่ใด | thinai, thidai |
| 14 | เมื่อไร | muearai |
| 15 | อย่างไร, ยังไง | yangrai, yangngai |
| 16 | ไม่, ไม่ใช่ | mai, mai chai |
| 17 | ทั้งหมด, หมด | thangmt, mot |
| 18 | หลาย | lai |
| 19 | บ้าง, บาง | bang, bang |
| 20 | สองสาม, น้อย | song sam, noi |
| 21 | อื่น | uen |
| 22 | หนึ่ง | nueng |
| 23 | สอง | song |
| 24 | สาม | sam |
| 25 | สี่ | si |
| 26 | ห้า | ha |
| 27 | ใหญ่, โต | ain, to |
| 28 | ยาว, นาน | yao, nan |
| 29 | กว้าง | kwang |
| 30 | หนา | na |
| 31 | หนัก | nak |
| 32 | เล็ก, น้อย | lek, noi |
| 33 | สั้น, เตี้ย | san, tia |
| 34 | แคบ | khaep |
| 35 | บาง, ผอม | bang, phom |
| 36 | หญิง | ying |
| 37 | ชาย | chai |
| 38 | ผู้, คน | phu, khon |
| 39 | เด็ก, ลูก | dek, luk |
| 40 | เมีย, ภรรยา | mia, phaya |
| 41 | ผัว, สามี | phua, sami |
| 42 | แม่ | mae |
| 43 | พ่อ | pho |
| 44 | สัตว์ | sat |
| 45 | ปลา | pla |
| 46 | นก | nok |
| 47 | หมา | ma |
| 48 | เหา | hao |
| 49 | งู | ngu |
| 50 | หนอน | non |
| 51 | ต้นไม้ | tanamai |
| 52 | ดง, ป่า | dong, pa |
| 53 | กิ่งไม้ | kingmai |
| 54 | ผลไม้, หมาก | phlamai, mak |
| 55 | เม็ด, เมล็ด | met, melt |
| 56 | ใบไม้ | baimai |
| 57 | รากไม้ | rak mai |
| 58 | เปลือกไม้ | peluekmai |
| 59 | ดอกไม้ | dokmai |
| 60 | หญ้า | ya |
| 61 | เชือก | chueak |
| 62 | หนัง, ผิว | nang, phio |
| 63 | เนื้อ | nuea |
| 64 | เลือด, โลหิต | lueat, lohit |
| 65 | กระดูก, ก้าง | kraduk, kang |
| 66 | มัน, ไขมัน | man, khamain |
| 67 | ไข่ | khai |
| 68 | เขา | khao |
| 69 | หาง | ang |
| 70 | ขนนก | khananok |
| 71 | ผม, ขน | phom, khon |
| 72 | หัว | hua |
| 73 | หู | hu |
| 74 | ตา | ta |
| 75 | จมูก | chamuk |
| 76 | ปาก | pak |
| 77 | ฟัน | fan |
| 78 | ลิ้น | lin |
| 79 | เล็บ, เล็บมือ | lep, lepmue |
| 80 | เท้า, ตีน | thao, tin |
| 81 | ขา | kha |
| 82 | เข่า | khao |
| 83 | มือ | mue |
| 84 | ปีก | pik |
| 85 | ท้อง, พุง | thong, phung |
| 86 | ไส้ | sai |
| 87 | คอ | kho |
| 88 | หลัง | lang |
| 89 | นม, เต้า | nom, tao |
| 90 | หัวใจ | uachai |
| 91 | ตับ | tap |
| 92 | ดื่ม | duem |
| 93 | กิน | kin |
| 94 | กัด | kat |
| 95 | ดูด | dut |
| 96 | ถุย, ถ่ม, คาย | thui, thom, khai |
| 97 | อ้วก, อาเจียน | uak, achian |
| 98 | พัด | phat |
| 99 | หายใจ | aichai |
| 100 | หัวเราะ | uaro |
| 101 | เห็น | en |
| 102 | ได้ยิน, ฟัง | dain, fang |
| 103 | รู้ | ru |
| 104 | คิด | khit |
| 105 | มีกลิ่น, ได้กลิ่น, ดม | mi klin, dakailin, dom |
| 106 | กลัว | klua |
| 107 | นอน | non |
| 108 | อยู่, อาศัย, มีชีวิต | yu, asai, michiwit |
| 109 | ตาย, วาย | tai, wai |
| 110 | ฆ่า | kha |
| 111 | สู้, รบ | su, rop |
| 112 | ล่า | la |
| 113 | ตี, ชน | ti, chon |
| 114 | ตัด, บาด, หั่น | tat, bat, an |
| 115 | ผ่า | pha |
| 116 | แทง, เสียบ | thaeng, siap |
| 117 | เกา | kao |
| 118 | ขุด | khut |
| 119 | ว่ายน้ำ | wainam |
| 120 | บิน | bin |
| 121 | เดิน | doen |
| 122 | มา | ma |
| 123 | นอน | non |
| 124 | นั่ง | nang |
| 125 | ยืน | yuen |
| 126 | หัน, พลิก | an, phlik |
| 127 | ตก, หล่น | tok, lon |
| 128 | ให้ | hai |
| 129 | อุ้ม | um |
| 130 | บีบ, คั้น | bip, khan |
| 131 | ถู, นวด | thu, nuat |
| 132 | ล้าง, ซัก | lang, sak |
| 133 | เช็ด | chet |
| 134 | ดึง, ลาก | dueng, lak |
| 135 | ผลัก, ดัน, กด | phlak, dan, kot |
| 136 | ขว้าง, ปา | khwang, pa |
| 137 | ผูก, มัด, ล่าม | phuk, mat, lam |
| 138 | เย็บ | yep |
| 139 | นับ | nap |
| 140 | พูด, บอก | phut, bok |
| 141 | ร้อง | rong |
| 142 | เล่น | len |
| 143 | ลอย | loi |
| 144 | ไหล | lai |
| 145 | แช่แข็ง | chaekhaeng |
| 146 | พอง | phong |
| 147 | ตะวัน, อาทิตย์ | tawan, athit |
| 148 | เดือน, จันทร์ | duean, chan |
| 149 | ดาว, ดารา | dao, dara |
| 150 | น้ำ | nam |
| 151 | ฝน | fon |
| 152 | แม่น้ำ | maenam |
| 153 | ทะเลสาบ | thalesap |
| 154 | ทะเล, มหาสมุทร | thale, mahatmutn |
| 155 | เกลือ | kelue |
| 156 | หิน | in |
| 157 | ทราย | thrai |
| 158 | ฝุ่น | fun |
| 159 | ดิน | din |
| 160 | เมฆ | mek |
| 161 | หมอก | mok |
| 162 | ฟ้า | fa |
| 163 | ลม | lom |
| 164 | หิมะ | ima |
| 165 | น้ำแข็ง | namkhaeng |
| 166 | ควัน | khwan |
| 167 | ไฟ | fai |
| 168 | เถ้า, ขี้เถ้า | thao, khithao |
| 169 | เผา, ไหม้ | phao, mai |
| 170 | ทาง, หน, ถนน | thang, on, thanon |
| 171 | เขา, ภูเขา, ดอย, ดอน | khao, phukhao, doi, don |
| 172 | แดง | daeng |
| 173 | เขียว | khiao |
| 174 | เหลือง | elueng |
| 175 | ขาว | khao |
| 176 | ดำ | dam |
| 177 | กลางคืน, คืน | klangkhuen, khuen |
| 178 | กลางวัน, วัน | klangwan, wan |
| 179 | ปี, ขวบ | pi, khuap |
| 180 | ร้อน, อุ่น | ron, un |
| 181 | หนาว, เย็น | nao, yen |
| 182 | เต็ม | tem |
| 183 | ใหม่ | aim |
| 184 | แก่, เก่า | kae, kao |
| 185 | ดี | di |
| 186 | ไม่ดี, เลว | mai di, leo |
| 187 | เน่า | nao |
| 188 | สกปรก | sakaprok |
| 189 | ตรง | trong |
| 190 | กลม | klom |
| 191 | คม | khom |
| 192 | ทื่อ | thue |
| 193 | เรียบ | riap |
| 194 | เปียก | piak |
| 195 | แห้ง | aeng |
| 196 | ถูก, ถูกต้อง | thuk, thuktong |
| 197 | ใกล้ | kain |
| 198 | ไกล | klai |
| 199 | ขวา | khwa |
| 200 | ซ้าย | sai |
| 201 | ที่, อยู่ | thi, yu |
| 202 | ใน | nai |
| 203 | กับ, ด้วย | kap, duai |
| 204 | และ, กับ | lae, kap |
| 205 | ถ้า, หาก | tha, ak |
| 206 | เพราะ | phera |
| 207 | ชื่อ | chue |

## 2. Daftar kata — BANK PENUH (26.592 baris, 2 file, urut abjad, nomor lanjut)

[`thai-1.md`](thai-1.md), [`thai-2.md`](thai-2.md)

> **Susun kamus**: urut **abjad** per bahasa · kolom `Frek` = peringkat frekuensi
> korpus asli (1 = tersering — dipakai analisis top-N lirik). Format bank: `| № | Kata | Romanisasi | Arti | Frek |` — Romanisasi + Arti kini **sudah terisi** (output mesin + padanan `03`) · **maks 20.000 baris/file** · tanpa potong.
> (klasifikasi = `04-tata-bahasa`) · **tanpa potong**.
> Sapu: kelas/aksara · web · typo · akronim/fragmen · tak-kamus (zh/th).

## Rekap (terverifikasi programatik)
- Swadesh: **207** konsep (№ = nomor konsep standar)
- Bank kata: **26.592 baris** — urut abjad, 2 file (nomor lanjut, tanpa potong) · **kolom Romanisasi terisi 26.592** (mesin `../xx.py`) · **kolom Arti terisi 267** (padanan dari `../03-arti-dan-bukti/`, sisa `—` menyusul bertahap) · `Frek` = peringkat frekuensi asli
- Baris di file ini: **207** (Swadesh saja — aliran di file terpisah)
- Sapu aliran: kelas 55.481 · typo 51 · tak-kamus 24.032

## Status
- ✅ Selesai (2026-12-10): Swadesh + aliran penuh · audit 1-per-1 + sapu nama/URL/typo
- ✅ Frekuensi `th` = TNC (`tnc_freq.txt`, CC0-1.0) — wordfreq `th` memang tak ada (LookupError)
- ⏳ Klasifikasi kata (POS · ragam · partikel) → `04-tata-bahasa` (menyusul)
