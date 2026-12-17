# sumber/ — arsip unduhan (raw DIHAPUS 2026-12-13)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| arsip unduhan [raw dihapus 2026-12-13] + resep rebuild per sumber | 578 MB dibebaskan · runner idempoten per sumber | tutupan ekstraksi lengkap · ⚠️ `kata-english-standard.txt` perlu verifikasi |

**Sumber / bukti:** tabel URL unduh ulang + lisensi per sumber di bawah

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

Raw corpora TIDAK disimpan di repo (batas host ±100MB/file + aturan
rebuildability). Semua raw sudah **tutupan ekstraksi lengkap** saat dihapus
[audit 2026-12-13] — hasil turunannya hidup di `korpus-paralel/`, `kamus/`,
dan `mesin/`. Butuh membangun ulang? Unduh ulang lewat URL di bawah, jalankan
runner yang tercantum.

| Sumber | URL unduh ulang | Runner (idempoten) | Turunan yang dihasilkan | Lisensi |
|---|---|---|---|---|
| Tatoeba sentences+links | `https://downloads.tatoeba.org/exports/sentences.tar.bz2` · `.../links.tar.bz2` | `panen/panen_corpus_tatoeba.py` · `bangun/bangun_korpus_paralel.py` | `korpus-paralel/*.jsonl` · `02-kalimat` | CC BY 2.0 FR |
| kaikki per bahasa | `https://kaikki.org/dictionary/<Language>/kaikki.org-dictionary-<Language>.jsonl` | `bangun/bangun_bank_kurasi5.py` · `bangun/bangun_label_nama.py` · `panen/panen_kandidat_3.py` | bank · label-nama · kandidat | CC BY-SA 4.0 |
| OMW / Wordnet Bahasa | `https://github.com/wn-bahasa/omw-bahasa` · `https://omwn.org` | `bangun/promosi_wordnet.py` · `audit/ukur_wordnet_id.py` | bank zh/th/ms · kandidat reference | CC BY 4.0 |
| CEDICT | `https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz` | `panen/panen_kamus_luar.py` | `cedict-chinese-1.jsonl` | CC BY-SA 4.0 |
| Leipzig ind-news | `https://downloads.wortschatz-leipzig.de/corpora/ind_news_2024_1M.tar.gz [TERUJI 2026-12-14 unduh+ekstrak sukses; pola benar: corpora/ind_news_<tahun>_<ukuran>.tar.gz — TANPA subfolder tahun]` | `bangun/bangun_frek_ind.py` | `frek-ind.json` (350.000 kata) | CC BY 4.0 |
| Swadesh Wiktionary | `https://en.wiktionary.org/wiki/Appendix:Swadesh_lists` | `panen/ekstrak_swadesh_extra.py` · `bangun/bangun_swadesh_kurasi.py` | bank kata inti 14 bahasa | CC BY-SA 4.0 (Wiktionary) — atribusi wajib bila didistribusikan ulang |

> Aturan skill: tutupan ekstraksi dulu, hapus kemudian. Audit 2026-12-13
> memastikan SEMUA dimensi terpanen [bank · label · POS · glosa · kandidat ·
> inventaris · korpus · frekuensi · pilihan statistik] sebelum raw dihapus —
> total 578 MB dibebaskan. Runner bersifat idempoten: unduh ulang → jalankan
> runner → turunan terbarukan tanpa mengubah yang sudah ada.

## KBBI VI [ditambahkan 2026-12-14]

| | |
|---|---|
| Sumber | `https://github.com/Definisi/kbbi` — `kbbi_v6_data.json` [194.692 entri, ekstraksi APK resmi v6.1.0] |
| Lisensi | **(c) Badan Pengembangan dan Pembinaan Bahasa — DILARANG KOMERSIAL** [UU 28/2014 Hak Cipta] |
| Yang diambil | **hanya daftar kata** [kata · turunan · varian] ke 01-kata/indonesian — definisi/contoh/etimologi TIDAK disalin ke repo |
| Runner | `panen/panen_kbbi.py` [idempoten] |
| File mentah | `kbbi/kbbi_v6_data.json` [46MB, lokal saja — tidak di-push] |

## PENGANTIAN LISENSI 2026-12-15 [operator: 5 sumber restriktif → padanan terbuka]

5 file restriktif **Dihapus dari repo + DICT `bangun_01_semua.py`**, digantikan
padanan terbuka dari `D:/KAMUS Kata Lengkap SEA + RU,JA,ZH,KO,EN/daftar-kata/`:

| Dibuang [restriktif] | Pengganti [terbuka] | Lisensi pengganti | Cakupan |
|---|---|---|---|
| `kata-thai-orst.txt` [Royal Society+NECTEC, NON-KOMERSIAL] | `kata-thai-inventaris.txt` + `kata-thai-pythainlp.txt` | kaikki CC BY-SA 4.0 · PyThaiNLP **CC0-1.0** | 117.461 + 62.109 baris |
| `kata-malay-prpm.txt` [(c) DBP, izin bertulis] | `kata-malay-inventaris.txt` | kaikki CC BY-SA 4.0 | 97.355 baris |
| `kata-tagalog-kwf.txt` [All Rights Reserved] | `kata-tagalog-inventaris.txt` | kaikki CC BY-SA 4.0 | 70.006 baris |
| `kata-russian-gramota.txt` [gramota.ru] | `kata-russian-inventaris.txt` + `kata-russian-wiktionary.txt` | kaikki CC BY-SA 4.0 · Wiktionary CC BY-SA 4.0 | 873.160 + 446.188 baris |
| `kata-kbbi.txt` / `kbbi/` [(c) BPBP, dilarang komersial] | `kata-indonesian-inventaris.txt` | kaikki CC BY-SA 4.0 | 210.906 baris |

Format file pengganti: `kata<TAB>frek` [frek DK BUKAN frek kita — kolom frek
dibuang saat dibaca, lema baru diberi 999999; lihat komentar `bangun_01_semua.py`].
File fisik pengganti = salinan byte dari DK; file restriktif sudah dihapus.

> ⚠️ **`kata-english-standard.txt` [SCOWL MIT + google-10000 + slug Cambridge
> Inggris-Indonesia] — BAGIAN CAMBRIDGE [kamus proprietary] TAK TERKONFIRMASI.**
> File TIDAK ditimpa [instruksi operator], tapi statusnya ⚠️ perlu verifikasi
> sebelum distribusi — sama seperti catatan di `D:/KAMUS .../LISENSI.md` §1 #11.

## Sumber kamus resmi per negara [dirujuk operator 2026-12-14]

| Bahasa | Sumber resmi | Situs |
|---|---|---|
| Indonesia | KBBI Kemendikdasmen | kemendikdasmen.go.id |
| Malaysia | PRPM DBP Malaysia | dbp.gov.my |
| Thailand | ORST Dictionary | orst.go.th |
| Filipina | KWF Diksiyonaryo | kwfdiksiyonaryo.ph |
| Kamboja | SEAlang Chuon Nath | sealang.net |
| Myanmar | SEAlang Burmese | sealang.net |
| Vietnam · Laos · Timor-Leste | Arsip SEAlang | sealang.net |
| Brunei | DBP Brunei | dbp.gov.bn |
| Singapura | Daftar Kamus Rujukan SEAB | seab.gov.sg |

| Rusia | Gramota.ru [norma] · OpenRussian.org [dwibahasa] | gramota.ru · openrussian.org |
| Jepang | Kotobank [Daijisen/Daijirin] · Jisho.org [dwibahasa] | kotobank.jp · jisho.org |
| Korea | NIKL Standard Korean Dictionary · NIKL Learners' | korean.go.kr |
| Inggris | Merriam-Webster / Oxford Learner's · Cambridge [Inggris-Indonesia] | merriam-webster.com · dictionary.cambridge.org |
| Mandarin | Zdic / Handian 汉典 · MDBG [dwibahasa] | zdic.net · mdbg.net |

Aturan panen yang sama seperti KBBI: **kata saja** [headword/turunan],
definisi tidak disalin, jejak sumber+lisensi dicatat, file mentah lokal +
gitignore. Hormati robots.txt & beban server masing-masing.

### Hasil panen kamus resmi [2026-12-14 — kata saja, tanpa definisi]

| Bahasa | Sumber dipakai | Kata | Lisensi |
|---|---|---|---|
| Rusia | OpenRussian dump [mirror Badestrand/russian-dictionary] | 58.433 | CC BY-SA 4.0 |
| Jepang | **JMdict/EDRDG** [basis Jisho — Kotobank/Jisho web-only tak terjangkau] | 467.066 | CC BY-SA 4.0 |
| Korea | **NIKL 표준국어대사전** [mirror XML resmi, 436.578 entri] | 365.431 | CC BY-SA 2.0 KR |
| Inggris | SCOWL hunspell + google-10000 + slug Cambridge Inggris-Indonesia | 90.504 | MIT / ragam — lihat catatan |
| Mandarin | **CC-CEDICT** [Zdic web-only tak terjangkau] | 121.813 | CC BY-SA 3.0 |

Catatan: Gramota.ru · Kotobank · Zdic/Handian = pencarian-saja, TIDAK
TERJANGKAU utk panen massal; diganti padanan terbuka setara [JMdict =
basis data yang dipakai Jisho; NIKL mirror = XML resmi; CEDICT = standar
terbuka Mandarin]. Definisi TIDAK diambil di semua sumber.

### Lanjutan panen kamus [2026-12-14 malam — kata saja]

| Bahasa | Sumber dipakai | Kata | Lisensi |
|---|---|---|---|
| Thailand | **Royal Institute Dictionary 2554** [mirror chameleonTK/thai-dictionary] | 39.184 | milik Royal Society of Thailand — mirror tak berlisensi eksplisit, NON-KOMERSIAL |
| Malaysia | **Kamus Dewan Edisi Keempat** [mirror malaysia-ai/DBP, HuggingFace] | 58.691 | (c) Dewan Bahasa dan Pustaka — DBP tak membuka akses data, robots PRPM melarang crawl |
| Tagalog | **KWF Diksiyonaryo ng Wikang Filipino** [situs resmi, crawl browse huruf, robots dihormati] | 28.425 | (c) Komisyon sa Wikang Filipino |
| Kamboja | SEAlang Chuon Nath | 27.363 | arsip SEAlang |
| Laos | SEAlang Lao | 8.035 | arsip SEAlang |
| Timor-Leste | SEAlang Tetum | 1.017 | arsip SEAlang |

Catatan jujur: Burma & Vietnam [SEAlang] BELUM tuntas [subagent gagal
dikarenakan error provider dua kali; sisa antrean dicatat]. Definisi TIDAK
diambil di semua sumber — hanya headword.

### Penyelesaian SEAlang [2026-12-15 dini hari]

| Bahasa | Sumber | Kata | Lisensi |
|---|---|---|---|
| Kamboja | SEAlang Khmer [Headley 1977/1997 + Chuon Nath 1966] — cakupan 99,96% | 27.363 | materi sumber (c) penerbit — hanya headword |
| Laos | SEAlang Lao [Kerr 1972 + Patterson 1995] | 20.905 | (c) penerbit — hanya headword |
| Burma | Wiktionary kategori lema Burmese [SEAlang terlalu lambat: 20 dtk/permintaan] | 8.646 | CC BY-SA 4.0 |
| Vietnam | **Viet74K** [Ho Ngoc Duc, vietnamese-wordlist] | 73.901 | GPL-2.0 |
| Timor-Leste | GNU Tetum Project [Cliff Morris, Traveller's Dictionary 1992] | 1.017 | GNU GPL — distribusi gratis |

Catatan: SEAlang Tetum TIDAK ADA [404] — diganti GNU Tetum Project.
Vietnam dan Burma memakai sumber terbuka setara sesuai instruksi operator
ke subagent [jujur dicatat]. Definisi tetap tidak diambil.

> Catatan 2026-12-15: file `kata-tetum-gnu.txt` [dulu salah dinamai sealang] = GNU Tetum Project, 1.017 kata, GNU GPL.

> **Backup raw kaikki [2026-12-16]:** dump asli 14 bahasa [byte-identik] masih ada di
> `D:\KAMUS Kata Lengkap SEA + RU,JA,ZH,KO,EN\bank-entri\` [110 file chunk, 6,6 GB].
> `kaikki-baru/` kita sudah dihapus [hemat 6,2 GB] — bila perlu menjalankan ulang
> `bangun_label_nama.py`, salin dari sana [atau unduh ulang: URL di tabel atas].

> **Koreksi ja [2026-12-16]:** `kata-japanese-kotobank.txt` TIDAK PERNAH ada — URL
> Kotobank mati sejak awal; file yang beredar [467.066 baris] = isi JMdict yang
> salah nama [identik dgn `kata-japanese-jmdict.txt`]. Dihapus; sumber ja resmi =
> **JMdict** [CC BY-SA 4.0, EDRDG].

## kamus-luar [2026-12-16]
Impor kamus offline dari `kamus-luar/` [pyglossary; lihat `kamus-luar/README.md` utk URL & lisensi].
Konversi `laboratorium/bangun/siap_kamus_luar.py` -> `kata-<bhs>-kamus-luar.txt` [kolom kata,
varian `|` dipecah, satu kata per baris] utk DICT bangun_01_semua [thai/tagalog/khmer/lao/burmese],
arti [markup HTML dibuang] -> `kamus/03-arti-dan-bukti/mesin/kamus-luar-<bhs>.jsonl` {"kata","pilihan"}.


**Builder** — `laboratorium/panen/panen_semua.py`
**Gerbang** — `python alat/uji_e2e.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `kata-burmese-kamus-luar.txt` | 198,9 KB |
| `kata-burmese-sealang.txt` | 204,7 KB |
| `kata-chinese-zdic.txt` | 1,1 MB |
| `kata-khmer-kamus-luar.txt` | 320,6 KB |
| `kata-khmer-sealang.txt` | 586,7 KB |
| `kata-korean-nikl.txt` | 5,0 MB |
| `kata-lao-kamus-luar.txt` | 60,9 KB |
| `kata-lao-sealang.txt` | 433,9 KB |
| `kata-tagalog-kamus-luar.txt` | 2,4 MB |
| `kata-tetum-gnu-full.txt` | 8,0 KB |
| `kata-thai-kamus-luar.txt` | 531,4 KB |
| `kata-vietnamese-sealang.txt` | 1,0 MB |
| `swadesh-asisten.json` | 52,3 KB |
| `swadesh_wiktionary.json` | 57,4 KB |
