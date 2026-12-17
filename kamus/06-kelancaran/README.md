# 06 — KELANCARAN (model bahasa Indonesia, adaptif)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| model bahasa Indonesia [ngram backoff trigram→bigram→unigram] | unigram 60.000 · bigram 167.905 · trigram 692.156 | validasi kocok 73,6% · korpus rebuild 2026-12-14 |

**Sumber / bukti:** Tatoeba CC BY 2.0 FR · sisi IND korpus-paralel · Leipzig news [URL di `../../laboratorium/sumber/`]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

## Peran TAHAP 6 — MODEL BAHASA · gerbang `alat/uji_tahap6.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 6 [peringkat & pilih]**:
`06` = pemilih kelancaran akhir: backoff trigram→bigram→unigram + kunci ganda

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 FREK MENANG** | 5/5 | antar kandidat sinonim, kata paling lazim yang dipilih ['anak' > 'bocah'] |
| **P2 KUNCI GANDA** | 27/27 | pilihan statistik + arti bank = **terkunci**; beam tak boleh menggeser ke sinonim lain [diuji pada kaskade OFFLINE] |
| **P3 LM BACKOFF** | 5/5 | kalimat alami > kocokan — trigram→bigram→unigram bekerja |

> Jalankan: `python alat/uji_tahap6.py`. Catatan jujur: **jalur daring**
> [resolver online, diizinkan operator] berada di luar cakupan kunci ganda —
> mutunya milik sumber eksternal, di-cache permanen bila berhasil.


**Peran**: model bahasa target statistik (tanpa LLM) — menilai susunan kata
mana yang "terdengar benar" dalam bahasa Indonesia. Semakin banyak korpus →
semakin pintar mesin.

## Isi

- `ngram-indonesian.json` (22,6 MB) — **unigram 60.000 · bigram 167.905 · trigram 692.156**
  tersimpan [cap top-N per tingkat · dihitung dari isi JSON 2026-12-15].
- Sumber korpus (**1.137.084 kalimat**, rebuild 2026-12-14): **Tatoeba** Indonesia
  (CC BY 2.0 FR) + sisi IND pasangan ber-ID `03` + `korpus/*.txt` (leipzig
  news) — korpus mentah di `../../laboratorium/` (di-gitignore)

## Cara pakai (mesin memakai otomatis)

- `terjemahan._rank_kand()` — memilih kandidat padanan paling lancar menurut
  **trigram [konteks 2 kata] > bigram** (adaptif: model tumbuh → membaik)
- `terjemahan.skor_kelancaran(kata)` — skor log-prob dengan backoff
  **trigram→bigram→unigram**; dipakai utk peringkat kandidat maupun
  validasi kalimat (daftar token)

## Validasi (2026-12-11)

- Uji kocok: kalimat asli > kocokan acak pada **73,6%** dari 1.000 kalimat
- Peringkat versi: output mentah terdeteksi paling rendah (-16,2) vs 4 versi
  lancar (-14,2 … -14,5)

## Aturan

- Korpus wajib berlisensi (atribusi Tatoeba di `03`)
- Model dibangun offline; runtime mesin tetap tanpa jaringan
- `laboratorium/bangun/bangun_lm.py` idempoten — aman dijalankan ulang


> **Rebuild korpus 2026-12-14** — 1.137.084 kalimat, bigram 162.357 → 167.905; URL Leipzig di `../../laboratorium/sumber/` diperbaiki [pola `corpora/ind_news_<tahun>_<ukuran>.tar.gz`].

## Artefak turunan 01

- `kosakata-01-<bahasa>.txt` — batas kosakata LM dari leksikon induk [4,3jt kata].


**Builder** — `laboratorium/bangun/bangun_lm.py`

**Gerbang** — `python alat/uji_tahap6.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `kosakata-01-burmese.txt` | 237,9 KB |
| `kosakata-01-chinese.txt` | 7,8 MB |
| `kosakata-01-english.txt` | 22,4 MB |
| `kosakata-01-indonesian.txt` | 3,7 MB |
| `kosakata-01-japanese.txt` | 13,3 MB |
| `kosakata-01-khmer.txt` | 742,2 KB |
| `kosakata-01-korean.txt` | 7,9 MB |
| `kosakata-01-lao.txt` | 528,9 KB |
| `kosakata-01-malay.txt` | 1,5 MB |
| `kosakata-01-russian.txt` | 22,2 MB |
| `kosakata-01-tagalog.txt` | 3,4 MB |
| `kosakata-01-tetum.txt` | 19,8 KB |
| `kosakata-01-thai.txt` | 5,2 MB |
| `kosakata-01-vietnamese.txt` | 1,7 MB |
