# sumber/ — arsip unduhan (raw DIHAPUS 2026-12-13)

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
