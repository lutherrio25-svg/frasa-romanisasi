# 04 — TATA BAHASA (POS · jenis · partikel · ragam)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| label jenis · POS · catatan tata bahasa per bahasa | label 382.951 entri · POS 1.636.583 rekaman [dihitung dari disk] | gerbang tahap 2/3/5 hijau · label bahasa tipis diperkaya dari sumber lokal |

**Sumber / bukti:** Wiktionary kaikki · tagger offline · [`sumber-tata-bahasa.md`](sumber-tata-bahasa.md)

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

## Peran TAHAP 5 — FRASA & KOLOKASI · gerbang `alat/uji_tahap5.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 5 [perakitan kalimat]**:
frasa/aturan `04` + `KOLOKASI_ID` = pengunci satuan makna saat perakitan

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 FRASA UTUH** | 5/5 | kolokasi tak boleh tercerai ['rumah sakit' ≠ 'kediaman sakit'] — 21 pasangan `KOLOKASI_ID` mengunci kata & menonaktifkan variasi sinonim |
| **P2 POLA TARGET** | 3/4 | keluaran mengikuti pola bahasa target [ja S-O-V -> id S-P-O; id -> en S-V-O], bukan menyalin sumber — kasus `ko` '나는 사과를 먹는다' masih meleset [jujur dicatat 2026-12-17] |
| **P3 NP UTUH** | 4/4 | demonstratif **pasca-nomina** ['buku ini', bukan 'ini buku'] + menempel sebagai bagian NP |

> Jalankan: `python alat/uji_tahap5.py`. Pelajaran besar tahap ini: kolom
> Arti bahasa Indonesia berisi **varian gaya**, bukan pengganti kata — kata
> asli yang menang ['rumah', bukan 'kediaman']; dan hierarki gol:
> **arti bank > glosa 'to X'** ['book' = nomina bila artinya 'buku'].


## Peran TAHAP 3 — POS & PERAN · gerbang `alat/uji_tahap3.py` ✅ (2026-12-13, diulang 2026-12-17)

Pada alur mesin, lapisan ini dipakai di **TAHAP 3 [penandaan peran]**:
POS `04` + turunan ARTI = gol kata utk penandaan peran

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 GOL** | 58/63 | verba/kata benda/ganti terdeteksi dari ARTI [basis perakitan peran] |
| **P2 K-AKHIR** | 187/195 | hukum operator: frasa K [di/ke/dari] di akhir atau difronting — **K menyela di tengah = salah**; nilai per klausa |
| **P3 PARTIKEL** | 120/120 | penanda struktural sumber [は/を/는/은/သည်/…] tak boleh bocor ke keluaran |

> Jalankan: `python alat/uji_tahap3.py`. Sisa kegagalan P2 = **kualitas
> terjemahan multi-klausa** [ranah tahap 4/5], bukan cacat penandaan peran —
> dicatat jujur, tidak dipermak.


## Pemerkayaan label bahasa TIPIS — 2026-12-17 · sumber lokal saja

Label nama/toponim/merek utk bahasa tipis diperkaya HANYA dari sumber yang sudah ada
di repo — builder idempoten `laboratorium/bangun/bangun_label_tambahan.py`
[format label lama TETAP, hanya daftar yang bertambah; ulang jalan = nol tambahan]:

| Bahasa | +label | Sumber |
|---|---|---|
| tetum | +1 | `korpus-paralel/tet.jsonl` · `02-kalimat/tetum.md` · `padanan-kandidat-tetum-*` |
| lao | +54 | `korpus-paralel/lo.jsonl` · `02-kalimat/lao.md` · `kamus-luar/wiktionary-stardict-lo-en` · `padanan-kandidat-lao-*` |
| burmese | +29 | `korpus-paralel/my.jsonl` · `02-kalimat/burmese.md` · `kamus-luar/wiktionary-stardict-my-en` · `padanan-kandidat-burmese-*` |
| khmer | +1 | `korpus-paralel/km.jsonl` · `02-kalimat/khmer.md` · `kamus-luar/khmer-chuon-nath-spice` · `padanan-kandidat-khmer-*` |
| thai | +313 | `korpus-paralel/th.jsonl` · `02-kalimat/thai.md` · `kamus-luar/wiktionary-stardict-th-en` · `padanan-kandidat-thai-*` |

Aturan penilaian [jujur, tanpa karangan]: kapitalisasi **awal kalimat** TIDAK dihitung
nama · marker longgar [city/person/name/place] baru diterima bila BENAR nama/tempat —
glosa kerja ['to place'] & benda umum ['person on-call', 'a place where'] ditolak ·
headword kamus-luar wajib kapital/bermulti-kata/`Proper noun` · sumber habis = berhenti
[total di bawah target 50 utk tetum/lao — memang sumbernya tipis].

Sinkron turunan: `python laboratorium/bangun/bangun_turunan_01.py`
[`status-arti-*` + `cakupan-pos-*`]. Gerbang: `python alat/uji_tahap7.py` +
`python alat/uji_e2e.py` (2026-12-17).


## Peran TAHAP 2 — TAMENG NAMA · gerbang `alat/uji_tahap2.py` ✅ 14/14 (2026-12-13, diulang pasca-panen kamus luar)

Pada alur mesin, lapisan ini dipakai di **TAHAP 2 [tokenisasi & tameng]**:
label `04` = tameng SEBELUM segmenter: kata berlabel utuh, tak disentuh pemecah [kasus สมชาย -> 'som chai', bukan 'som pria']

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 UTUH** | 361/361 | kata berlabel [nama/toponim/merek] tak boleh terpecah tokenisasi |
| **P2 BERSIH** | 350/350 | tanpa token tanda-kombinasi tercecer [fragmen suku kata] |
| **P3 AMAN** | 14/14 | tameng tak boleh menelan kata umum Latin ['Mere'ka, 'par'k] |

> Jalankan: `python alat/uji_tahap2.py` — kasus dibangun dari data label &
> kalimat 02 sendiri. Pelajaran kunci: batas longest-match tameng **64**
> karakter [nama panjang Thai/Khmer/Burma & nama ber-tanda-hubung Rusia].


**Peran**: data gramatikal untuk mesin **terjemahan tanpa LLM** — label POS =
penata urutan kata · label jenis (kata/nama/merek) = pelindung nama pribadi ·
partikel = pembuang penanda · ragam = register.

## Isi

| Jenis | File | Keterangan |
|---|---|---|
| **POS mesin** | `mesin/pos-<bahasa>-N.jsonl` (20 file) | **1.636.583 rekaman** `{kata, pos, golongan, sumber}` [TAG Wiktionary + tagger offline · dihitung ulang dari disk 2026-12-15: russian 425.873 · chinese 379.683 · english 295.967 · japanese 248.111 · thai 105.351 · korean 45.129 · malay 43.174 · vietnamese 32.802 · tagalog 29.958 · indonesian 11.587 · khmer 8.727 · burmese 7.728 · lao 2.187 · tetum 306] |
| **Label jenis** | `label-<bahasa>.json` (14 file) | **382.951 entri terlabel** [378.283 nama/toponim/merek + 4.668 kata_* · dihitung ulang dari disk] (2026-12-17): `nama`/`toponim`/`merek` = **jangan diterjemahkan** (cukup romanisasi) · `kata+<jenis>` = homograf dilindungi · tanpa label = kata umum |
| **Catatan tata bahasa** | `<bahasa>.md` (14 file) | pola kalimat, partikel/konjungsi/adposisi, negasi, ragam per bahasa |
| **Data Indonesia** | `normalisasi-indonesian.json` · `sinonim-indonesian.json` · `frasa-umum.json` | normalisasi lisan→baku · sinonim & register · frasa lazim id↔en |
| Fondasi | `sumber-tata-bahasa.md` | sumber + lisensi |

### Label per bahasa (dihitung dari disk 2026-12-17)

| en | ja | ru | tl | ms | id | vi | zh | ko | th | my | km | lo | tet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 257.987 | 22.878 | 15.339 | 12.284 | 9.505 | 10.332 | 9.553 | 32.662 | 6.048 | 3.045 | 1.348 | 1.420 | 478 | 72 |

## Aturan penegakan label (di `mesin/terjemahan.py`)

1. **Tameng segmentasi** — kata bernama utuh, **tidak dipecah segmenter**
   (kasus `สมชาย` → dulu `som pria` karena jadi สม+ชาย; kini `som chai`).
   Latin/Kiril: hanya berawalan kapital + wajib di batas kata (`Mereka` tidak
   boleh ditelan `Mere`).
2. **Homograf: arti bank menang** — kata berlabel yang PUNYA arti bank =
   homograf sah, diterjemahkan sebagai kata umum (`เขา` = dia, bukan 'khao');
   tanpa arti bank = nama murni → romanisasi.
3. Setiap label berbukti (Wiktionary kaikki / pengelompokan standar / tagger offline)
4. POS = **peta mesin**, bukan tugas tata bahasa untuk manusia
5. Romanisasi tetap domain `mesin/romanisasi.py` (anti-dobel)
6. Sinonim hanya yang benar-benar bebas makna (pelajaran: `saya`≠`kami`)

## Status jujur

- POS SEMUA 14 bahasa kini terisi dari tag pos Wiktionary [anotasi manusia,
  tanpa tagger lokal] — sumber kaikki dinyatakan HABIS terpanen [label ·
  glosa-persis · kandidat · inventaris · POS] · tetum turunan arti Indonesia
  [revisi penutur dipersilakan]
- Frasa berperan komposisi (klausa verba) sengaja tidak dibuat entri frasa
- `eats` (infleksi -s Inggris) belum lemmatisasi — celah lama, bukan regresi

## Artefak turunan 01

- `mesin/cakupan-pos-<bahasa>.jsonl` — cakupan POS & label per kata 01.

> Dihitung dari disk 2026-12-17


**Builder** — `laboratorium/bangun/bangun_label_tambahan.py`

**Gerbang** — `python alat/uji_tahap2.py` · `python alat/uji_tahap3.py` · `python alat/uji_tahap5.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `chinese.md` | 25,8 KB |
| `english.md` | 24,1 KB |
| `indonesian.md` | 22,6 KB |
| `japanese.md` | 25,5 KB |
| `korean.md` | 20,9 KB |
| `label-burmese.json` | 41,0 KB |
| `label-chinese.json` | 450,3 KB |
| `label-english.json` | 3,5 MB |
| `label-indonesian.json` | 118,8 KB |
| `label-japanese.json` | 350,7 KB |
| `label-khmer.json` | 40,7 KB |
| `label-korean.json` | 90,9 KB |
| `label-lao.json` | 13,4 KB |
| `label-malay.json` | 106,7 KB |
| `label-russian.json` | 309,4 KB |
| `label-tagalog.json` | 154,1 KB |
| `label-tetum.json` | 1,6 KB |
| `label-thai.json` | 87,8 KB |
| `label-vietnamese.json` | 130,6 KB |
| `malay.md` | 24,2 KB |
| `russian.md` | 28,5 KB |
| `tagalog.md` | 24,8 KB |
| `vietnamese.md` | 25,6 KB |
