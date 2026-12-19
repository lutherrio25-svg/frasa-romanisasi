# Jepang — Kandidat Glosa Sastra/Lirik (panen 2026-12-19)

Kosakata sastra/puitis Jepang dari **Aozora Bunko** (korpus sastra domain
publik) + entri Wiktionary ber-tag sastra/puitis — sasaran: lirik/sastra ja
yang tadinya 'ngawur' di kosakata puitis [こなごな, 寝込む, しじま, かいでんぱ, 最低].

## Sumber + lisensi

| Sumber | Lisensi | Tautan | Pakai |
|---|---|---|---|
| Aozora Bunko [青空文庫] | domain publik (karya di luar hak cipta; atribusi 青空文庫 diminta situs) | https://www.aozora.gr.jp/ | 1.233 karya / 21.796.242 karakter — `laboratorium/sumber/aozora-bunko/` |
| Wiktionary (en) — kategori Japanese poetic/literary terms | CC BY-SA 4.0 | https://en.wiktionary.org/wiki/Category:Japanese_poetic_terms · .../Category:Japanese_literary_terms | 112 + 500 entri ber-tag sastra/puitis — `laboratorium/sumber/wiktionary-sastra-ja/kategori-sastra.json` |
| kaikki.org / Wiktextract [turunan Wiktionary] | CC BY-SA 4.0 | https://kaikki.org/dictionary/Japanese/kaikki.org-dictionary-Japanese.jsonl | URL dump tercatat; glosa en per kata diverifikasi via API parse Wiktionary (2026-12-19) |
| OMW 1.4 × Wordnet Bahasa | MIT | lihat `laboratorium/sumber/README.md` | glosa id berbukti sinset |
| JMdict [contoh + headword] | CC BY-SA 4.0 (EDRDG) | `kamus/03-arti-dan-bukti/kandidat-wsd-ja.md` | bukti pemakaian per kata (ID `sequence-idx`) |
| Tatoeba (ja) | CC BY 2.0 FR | https://tatoeba.org/ | tag 'literary' via API tidak mengembalikan entri ja (2026-12-19) — tidak tersedia |

## Aturan saringan glosa (KETAT — sama dengan `bangun_kurasi_t1_80.py`)

makna tunggal tanpa `;` · <= 4 kata · huruf+spasi+`-` saja · tanpa angka/meta · ragu = SKIP.
Glosa en di kolom sumber = glosa NYATA yang diverifikasi per halaman Wiktionary
[API parse, 2026-12-19] — bukan karangan. Frek = kemunculan substring berbatas
bukan-kanji di korpus Aozora (1.233 karya); kata masalah lirik
[こなごな/寝込む/しじま/かでんぱ] tetap ditambal walau frek korpus < 2.

## Kandidat lolos saringan — 21 entri (masuk 07 via `bangun_kurasi_t1_80.py`)

| № | Kata | Frek korpus | Glosa id | Sumber + lisensi | Status |
|---|---|---|---|---|---|
| 1 | かいでんぱ | 999999 | gelombang elektromagnetik | TANPA entri kamus [en.wiktionary.org/wiki/かいでんぱ kosong · JMdict absen] · KURASI 2026-12-19 dari turunan でんぱ [電波] — perlu verifikasi penutur | lolos-saringan [KURASI] |
| 2 | こなごな | 11 | serpihan kecil | Wiktionary CC BY-SA 4.0 [こなごな = {{ja-see|粉々}} 'smashed, in small pieces, in fragments'] + contoh JMdict `1408630-0` [CC BY-SA 4.0, EDRDG] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 3 | 初雪 | 4 | salju pertama | Wiktionary CC BY-SA 4.0 [first snow] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 4 | 夜空 | 37 | langit malam | Wiktionary CC BY-SA 4.0 [night sky] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 5 | 宵 | 117 | petang | Wiktionary CC BY-SA 4.0 [night; evening (literary)] + contoh JMdict `1587670-0` · kurasi padanan id 2026-12-19 | lolos-saringan |
| 6 | 寝込む | 2 | mengurung diri | Wiktionary CC BY-SA 4.0 [senses: to sleep soundly / to be laid up, bedridden] · padanan id konteks lirik · kurasi 2026-12-19 | lolos-saringan |
| 7 | 慟哭 | 73 | ratapan | Wiktionary CC BY-SA 4.0 [wail, weep, cry; to weep bitterly] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 8 | 旅路 | 38 | perjalanan | Wiktionary CC BY-SA 4.0 [a journey; travel route] [TAG: poetic] + contoh JMdict `1553280-0` · kurasi padanan id 2026-12-19 | lolos-saringan |
| 9 | 星屑 | 4 | debu bintang | Wiktionary CC BY-SA 4.0 [the innumerable scattered stars in the night sky; syn スターダスト] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 10 | 星空 | 9813 | langit berbintang | Wiktionary CC BY-SA 4.0 [starry sky] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 11 | 月影 | 14 | cahaya bulan | Wiktionary CC BY-SA 4.0 [moonlight] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 12 | 残照 | 2 | sisa cahaya | Wiktionary CC BY-SA 4.0 [afterglow; afterlight] · kurasi padanan id 2026-12-19 | lolos-saringan |
| 13 | 落葉 | 165 | daun gugur | Wiktionary CC BY-SA 4.0 [fallen leaves] + contoh JMdict `1585070-0` · kurasi padanan id 2026-12-19 | lolos-saringan |
| 14 | しじま | 12 | keheningan | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 04982478-n · arti 'keheningan' | lolos-saringan |
| 15 | 啜り泣き | 8 | tersedu-sedu | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 00868669-n · arti 'tersedu-sedu' | lolos-saringan |
| 16 | 幻 | 273 | khayalan | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 05939636-n · arti 'khayalan' | lolos-saringan |
| 17 | 影法師 | 30 | bayang-bayang | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 13984944-n · arti 'bayang-bayang' | lolos-saringan |
| 18 | 明星 | 37 | bintang | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 09762509-n · arti 'bintang' | lolos-saringan |
| 19 | 朝ぼらけ | 3 | fajar | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 15168790-n · arti 'fajar' | lolos-saringan |
| 20 | 灯火 | 31 | lampu | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 03636248-n · arti 'lampu' | lolos-saringan |
| 21 | 黎明 | 39 | fajar | OMW 1.4 x Wordnet Bahasa [MIT] · sinset 07326108-n · arti 'fajar' | lolos-saringan |

## Kandidat lain (tidak masuk 07)

| № | Kata | Frek korpus | Glosa id | Sumber + lisensi | Status |
|---|---|---|---|---|---|
| 22 | 最低 | 1542 | paling buruk | Wiktionary CC BY-SA 4.0 [the worst] · 07 sudah berisi 'terendah' -> kandidat-saja | PERLU VERIFIKASI |
| 23 | 月夜 | 0 | — | ragu padanan [moonlit night] -> SKIP | SKIP |
| 24 | 木漏れ日 | 0 | — | ragu padanan -> SKIP | SKIP |
| 25 | 面影 | 0 | — | OMW kandidat 'bayang-bayang' tak mantap utk sense 'vestige' -> SKIP | SKIP |
| 26 | 空蝉 | 0 | — | OMW peta 'cengkerik' salah sense -> SKIP | SKIP |
| 27 | 残り香 | 0 | — | tanpa sumber glosa id -> SKIP | SKIP |

## Rekap

| Metrik | Nilai |
|---|---|
| Karya Aozora terunduh | 1.233 |
| Karakter teks | 21.796.242 |
| Baris lolos saringan -> 07 | 21 |
| — glosa OMW berbukti sinset | 8 |
| — kurasi padanan id dari glosa en Wiktionary terverifikasi | 12 |
| — kurasi tanpa entri kamus [ditandai] | 1 [かいでんぱ] |
| Kata masalah lirik ikut ditambal | 4 [こなごな, 寝込む, しじま, かいでんぱ] |
| SKIP (ragu / tanpa sumber) | 6 |

Aliran: `mesin/padanan-kandidat-japanese-3.jsonl` [kandidat utk bank mesin + bakal 01;
7 baris lama file ini dipertahankan] + `mesin/padanan-sastra-japanese-1.jsonl`
[glosa lolos utk gap 07 via `bangun_kurasi_t1_80.py`, idempoten]. Tidak ada arti
karangan; setiap entri membawa sumber+lisensi.
