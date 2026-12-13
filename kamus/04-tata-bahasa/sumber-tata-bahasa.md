# Sumber Tata Bahasa — fondasi lapisan 04

| Sumber | Isi | Lisensi |
|---|---|---|
| Wiktionary kategori (particles/conjunctions/adpositions per bahasa) | partikel & kata fungsi | CC BY-SA 4.0 |
| Pengelompokan standar Swadesh (№ konsep) | POS 207 konsep (pronomina…konjungsi) | CC BY-SA 4.0 |
| [`../02-kalimat/pola-kalimat-dunia.md`](../02-kalimat/pola-kalimat-dunia.md) | pola urutan kata & partikel struktural | keputusan internal |
| Unidic (ja) · jieba dict (zh) · PyThaiNLP (th) | tagger POS offline utk perluasan | Apache-2.0 |

## Pemetaan POS Swadesh (pengelompokan standar — verifikasional)

| Rentang № | POS | Jumlah |
|---|---|---|
| 1–6 | pronomina | 6 |
| 7–10 | demonstrativa | 4 |
| 11–15 | interogativa | 5 |
| 16–21 | determinativa | 6 |
| 22–25 | numeralia | 4 |
| 26–35, 172–176, 180–200 | adjektiva | 36 |
| 36–91, 147–171, 177–179, 207 | nomina | 85 |
| 92–146 | verba | 55 |
| 201–203 | adposisi | 3 |
| 204–206 | konjungsi | 3 |
| **Σ** | | **207** |

## Sumber label jenis (peta `label-<lang>.json`)

| Label | Sumber | Lisensi |
|---|---|---|
| nama (orang) | Wiktionary kategori nama diberi/tengah/marga + sensus AS 2010 (162.254 marga) + korpus nama PyThaiNLP | CC BY-SA 4.0 / CC-BY (data publik AS) |
| toponim (tempat) | GeoNames (kota 352.290 · wilayah 3.865 · negara 302) | CC BY 4.0 |
| merek | Wiktionary kategori trademark | CC BY-SA 4.0 |
| Proteksi homograf | kata yang kebetulan juga nama → tetap `kata` bila zipf ≥ 4,5 (th: TNC ≥ 50) | aturan internal |

## Sumber POS massal (mesin/pos-<lang>-N.jsonl — 850.113 token)

| Sumber | Cakupan | Lisensi |
|---|---|---|
| Wiktionary (kaikki raw-wiktextract, kolom `pos`) | 750rb+ kata bank (12 bahasa lingkup (POS 8 bahasa)) | CC BY-SA 4.0 |
| fugashi/Unidic | fallback ja (→ 100%) | Apache-2.0 (Unidic: BSD-2/CC BY-SA 3.0) |
| jieba (posseg) | fallback zh (→ 100%) | Apache-2.0 |
| PyThaiNLP (pos_tag) | fallback th (→ 100%) | Apache-2.0 |
| Pemetaan golongan Indonesia | noun→kata benda, verb→kata kerja, dst. | aturan internal |

## Panen label kaikki (2026-12-13)
Sumber: kaikki.org (Wiktionary dump, CC BY-SA) — `laboratorium/sumber/kaikki-baru/`.
Panen: `laboratorium/bangun/bangun_label_nama.py` -> label-<lang>.json +11.011 entri
[ja +6.872 · tl +2.397 · ko +713 · th +543 · vi +255 · ms +143 · ru +84 · zh +4].
Polа: pos "proper noun" / gloss given name-surname-patronymic -> nama;
place name-city-country-river -> toponim.
