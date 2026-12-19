# Sumber — data asal kamus & bukti

## Ringkas

| Sumber | Isi |
|---|---|
| `tatoeba/` | **57.150 bukti penutur** + 834 pasangan ber-ID (bench) |
| `kamus-luar/` | panen JMDict · Zdic · NIKL · SEALang · GNU · Wiktionary · PyThaiNLP |
| `kata-*.txt` | inventaris kata per bahasa (14+ file) |
| `swadesh-*.json` | daftar swadesh (Wiktionary & asisten) |
| `panlex/` | **PanLex Lite [CC0 1.0]** — padanan ind-000 utk km/lo/my/tet |
| `alt/` | **ALT Parallel Corpus [CC BY 4.0, NICT]** — 20.106 kalimat id/khm/lo/my |

## Sumber & bukti
Semua file di folder ini adalah data mentah sumber — bukan turunan mesin. Turunan ada di `kamus/03-arti-dan-bukti/mesin/`.

## Aturan
- Jangan ubah file sumber; koreksi lewat kurasi (`../kurasi-verif`).
- Sitasi sumber luar dicatat di `kamus-luar/README.md`.

## Lisensi sumber panen SEA (2026-12-17)
- **PanLex Lite** — CC0 1.0 Universal (PanLex / The Long Now Foundation, panlex.org).
  DB SQLite `panlex_lite.zip` [2.662.705.304 B] diunduh dari arsip Wayback utk file
  resmi `db.panlex.org/panlex_lite.zip` [snapshot 2024-06-23 — URL resmi
  `github.com/roedhaheimer/panlex-lite` 404 & `db.panlex.org`/`data.panlex.org`
  sudah mati]. Ekstrak turunan `padanan-ind-<kode>.tsv` = padanan ind-000
  tervalidasi glosa [frek-ind.json · maks 4 kata · tanpa angka/tanda].
- **ALT Parallel Corpus** — CC BY 4.0 © National Institute of Information and
  Communications Technology (NICT), Jepang. `ALT-Parallel-Corpus-20191206.zip`
  dari `www2.nict.go.jp/astrec-att/member/mutiyama/ALT/` · kutipan: Hammam Riza,
  …, Masao Utiyama, Chenchen Ding (2016) "Introduction of the Asian Language
  Treebank", Oriental COCOSDA. Dipakai utk frek kemunculan kata [longest-match]
  sisi km/lo/my.
- Unduhan zip & `db.sqlite` mentah tidak di-commit [bisa diunduh ulang]; ekstrak
  turunan TSV di-commit sebagai bahan panen.

## Sumber gelombang T1-80 tahap-5 (2026-12-19) — glosa BARU ko/zh/th
- **kaikki.org / Wiktextract** [CC BY-SA 4.0 — turunan Wiktionary] — dump JSONL
  edisi Korean/Chinese/Thai/Indonesian:
  `kaikki.org/dictionary/<Korean|Chinese|Thai|Indonesian>/kaikki.org-dictionary-<bahasa>.jsonl`.
  Dipakai utk serapan/kognate `descendants` & etimologi ber-label Indonesia.
- **dump Wikimedia idwiktionary** [CC BY-SA 4.0] —
  `dumps.wikimedia.org/idwiktionary/latest/idwiktionary-latest-pages-articles.xml.bz2`
  [43 MB]. Entri bahasa Korea/Mandarin/Thai + halaman `Indeks:…/Serapan` = glosa
  langsung bahasa Indonesia.
- **OMW 1.4 [Open Multilingual Wordnet]** [Wordnet Bahasa ind = MIT; Thai WN =
  wordnet-license; COW = wordnet-license] —
  `raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/omw-1.4.zip`.
  Pivot sinset: `tha/wn-data-tha.tab` + `cow/wn-data-cmn.tab` -> `msa/wn-data-ind.tab`
  [`ind:lemma` / `ind:def`]. OMW 1.4 TIDAK memuat wordnet Korea.
- **OPUS Dictionaries** [opus.nlpl.eu] — pasangan `ko-id`/`zh-id`/`th-id` TIDAK ada
  (404 di `download.php?f=Dictionaries/...`); API opusapi kosong utk pasangan tsb.
- Ekstrak kandidat tersaring ketat [makna tunggal ≤4 kata, tanpa angka/tanda/meta/SAMP;
  ragu = SKIP] di `ekstrak-tahap5/kandidat-<bahasa>-tahap5.jsonl`
  [format {"kata","kandidat","glosa","sumber"}] + turunan builder
  `kamus/03-arti-dan-bukti/mesin/kandidat-online-<bahasa>-2.jsonl`.
- Unduhan mentah [kaikki *.jsonl 1,5 GB · omw-1.4.zip 26 MB · idwiktionary *.bz2
  43 MB] TIDAK di-commit — bisa diunduh ulang dari URL di atas; hanya ekstrak
  turunan yang di-commit.

## Status
Lengkap · 57.150 bukti penutur · 834 pasangan bench ber-ID · panen SEA
[PanLex CC0 + ALT CC BY 4.0] masuk `kamus/07-terverifikasi/<bahasa>-02.md` ·
tahap-5: sumber glosa BARU ko/zh/th masuk `ekstrak-tahap5/`.
