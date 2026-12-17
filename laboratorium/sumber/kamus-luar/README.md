# kamus-luar — impor kamus offline berlisensi terbuka

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| impor kamus offline berlisensi terbuka → 01 + `03/mesin/` | 82.915 entri · 65.218 kata baru vs bank 07 | sudah diserap ke lapisan 01 [2026-12-16] · gerbang hijau |

**Sumber / bukti:** URL + lisensi per kamus di tabel **URL sumber & lisensi** di bawah

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

Zona kerja `laboratorium/sumber/kamus-luar/` (impor data saja).
**Status: SUDAH diserap ke lapisan 01 [2026-12-16].** `laboratorium/bangun/siap_kamus_luar.py` ->
`kata-<bhs>-kamus-luar.txt` [kolom kata, varian `|` dipecah] + `kamus/03-arti-dan-bukti/mesin/kamus-luar-<bhs>.jsonl`
{"kata","pilihan"} [markup HTML dibuang]; rantai dedupe_07 -> bangun_01 -> bangun_05 -> bangun_turunan_01 dijalankan,
gerbang uji_tahap7 + uji_e2e hijau.

Format hasil konversi: `kata<TAB>arti` — satu entri per baris, UTF-8, arti dinormalisasi spasinya.
Konversi memakai **pyglossary** (ilius/pyglossary): StarDict (.ifo/.idx/.dict.dz) → Tabfile,
dan CSV (kolom `word,definition`) → Tabfile. Baris metadata `##…` keluaran Tabfile sudah dibuang.

## Daftar kamus

| Berkas | Bhs | Kamus / sumber | Entri | Kata unik | Cocok dgn bank 07 | Kata baru vs bank 07 |
|---|---|---|---|---|---|---|
| `wiktionary-stardict-th-en.txt` | th | Thai→Inggris (Wiktionary StarDict) | 19,524 | 17,726 | 3,518 | 14,208 (80.2%) |
| `wiktionary-stardict-tl-en.txt` | tl | Tagalog→Inggris (Wiktionary StarDict) | 32,859 | 30,008 | 2,789 | 27,219 (90.7%) |
| `wiktionary-stardict-lo-en.txt` | lo | Lao→Inggris (Wiktionary StarDict) | 2,664 | 2,481 | 931 | 1,550 (62.5%) |
| `wiktionary-stardict-my-en.txt` | my | Burma→Inggris (Wiktionary StarDict) | 10,540 | 8,650 | 1,759 | 6,891 (79.7%) |
| `khmer-chuon-nath-spice.txt` | km | Khmer monolingual — Kamus Chuon Nath (Open Institute/SPICE) | 17,328 | 17,262 | 1,912 | 15,350 (88.9%) |

Total entri: 82,915 · Total kata baru vs bank 07: 65,218

## URL sumber & lisensi (verifikasi per kamus)

| Berkas | URL sumber | Lisensi | Status |
|---|---|---|---|
| `wiktionary-stardict-th-en.txt` | https://github.com/xxyzz/wiktionary_stardict (unduhan: https://huggingface.co/buckets/xxyzz/wiktionary_stardict/resolve/20261215/en/th-en.tar.zst) | GPL-3.0-or-later (pernyataan di README repo); konten turunan en.wiktionary.org → CC BY-SA 4.0 | DITERIMA |
| `wiktionary-stardict-tl-en.txt` | https://github.com/xxyzz/wiktionary_stardict (…/en/tl-en.tar.zst) | GPL-3.0-or-later; turunan en.wiktionary.org → CC BY-SA 4.0 | DITERIMA |
| `wiktionary-stardict-lo-en.txt` | https://github.com/xxyzz/wiktionary_stardict (…/en/lo-en.tar.zst) | GPL-3.0-or-later; turunan en.wiktionary.org → CC BY-SA 4.0 | DITERIMA |
| `wiktionary-stardict-my-en.txt` | https://github.com/xxyzz/wiktionary_stardict (…/en/my-en.tar.zst) | GPL-3.0-or-later; turunan en.wiktionary.org → CC BY-SA 4.0 | DITERIMA |
| `khmer-chuon-nath-spice.txt` | https://github.com/interscript/khmer-dict-spice (berkas `kh_dictionary.csv`; Kamus Chuon Nath, digitalisasi Open Institute / program SPICE USAID) | LGPL-2.1 | DITERIMA |

Kewajiban lisensi: semua wajib atribusi; GPL/LGPL juga mewajibkan lisensi setara untuk karya
turunan, CC BY-SA untuk konten Wiktionary juga berbagi-serupa. Simpan baris atribusi ini
saat data dipakai produk. Semua boleh didistribusikan offline — tidak ada yang restriktif.

## Kandidat DITOLAK (verifikasi lisensi/kelayakan)

| Sumber | Alasan ditolak |
|---|---|
| Freelang (freelang.com, kamus th/tl/km/lo/my) | Bukan lisensi terbuka — freeware pemakaian pribadi, redistribusi dilarang |
| LEXiTRON (NECTEC) | Non-komersial saja, redistribusi dibatasi |
| WikDict (wikdict.com, CC BY-SA 4.0) | Lisensi bagus, tapi tak punya pasangan th/tl/km/lo/my (hanya bahasa Eropa + id/ja/zh/ku/la=Latin/tr) |
| veer66/lao-dictionary (BSD-3) | Lisensi bagus, tapi wordlist polos tanpa arti — tak memenuhi format kata+arti |
| SBBICkm_KH.txt (khmer-dict-spice) | Wordlist tanpa arti; dipakai `kh_dictionary.csv` (berisi definisi) sebagai gantinya |

## Metode & catatan teknis

- Konversi pyglossary 5.x: `Glossary.read()` + `.write(format='Tabfile')`.
- Workaround lingkungan: wheel PyPI tidak menyertakan `share/pyglossary/plugins-meta/index.json`
  (deteksi `dataDir` gagal di Windows) — diatasi dengan memuat plugin langsung dari direktori
  `pyglossary/plugins` (`PluginLoader.loadPlugins`), tanpa memodifikasi package.
- CSV Chuon Nath dibersihkan dulu (buang kolom `_id`, hapus penanda antrian `<"...">`),
  lalu dikonversi via pyglossary format `Csv` → `Tabfile`.
- Headword Wiktionary StarDict berupa daftar varian dipisah `|` (mis. `'dî ba|'di ba|diba|…`,
  termasuk aksara Baybayin untuk Tagalog) — pencocokan bank 07 dilakukan per varian.
- Definisi Wiktionary masih mengandung markup HTML/wikitext (ukuran berkas besar, th 76 MB /
  tl 63 MB) — sengaja tidak di-stripping agar arti tidak rusak; pembersihan markup bisa
  dilakukan di tahap kurasi rantai utama.
- Perbandingan "kata baru": headword unik kamus luar vs kolom `Kata` pada
  `kamus/07-terverifikasi/<bahasa>-1.md` (tabel `| № | Kata | Romanisasi | Arti | Frek |`),
  kecocokan longgar (casefold + tanpa diakritik). % baru = kata baru / kata unik kamus luar.

## Cara pakai nanti (oleh rantai utama)

Muat `kamus-luar/*.txt` sebagai sumber tambahan bank; jangan langsung overwrite bank 07.


**Builder** — `laboratorium/bangun/siap_kamus_luar.py`

**Gerbang** — `python alat/uji_tahap7.py` + `python alat/uji_e2e.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau
