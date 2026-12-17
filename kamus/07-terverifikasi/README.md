# 07-terverifikasi — ARTI TERVERIFIKASI [KUNCI JAWABAN]

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| `\| № \| Kata \| Romanisasi \| Arti \| Frek \|` — kunci jawaban, makna tunggal | 172.436 baris [dihitung dari disk] | bank terverifikasi · sumber tier TERVERIFIKASI di 03 |

**Sumber / bukti:** `sumber-kata.md` · impor DK 2026-12-15 · gelombang J-2/O [jejak: `../03-arti-dan-bukti/jejak-kurasi.md`]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

> **JUMLAH: 172436 baris** [dihitung dari disk 2026-12-17].

| Sifat | Keterangan |
|---|---|
| Isi | `\| № \| Kata \| Romanisasi \| Arti \| Frek \|` — Arti = padanan Indonesia, **makna tunggal** |
| Peran | kunci jawaban SEMUA pengukuran · sumber tier 'TERVERIFIKASI' di 03 · dikonsumsi `muat()` mesin |
| Aturan | duplikat disatukan [137.802 -> 135.625 · 148.598 -> 151.531 pasca-impor DK] · koreksi = OVERRIDE [jejak-kurasi] · kata Indonesia memakai Arti `—` [maknanya dirinya sendiri] |
| Relasi | **07 ⊆ 01** [tahap7 P1] · 02-06 turunan 01 [tahap7 P2] |

## Impor DK 2026-12-15

+7.480 baris dari `D:/KAMUS .../hasil-kurasi/kurasi_verif_*.json` [19.869 entri · hanya `benar=true` · makna tunggal · 6 ganda-sense dibuang · 5.035 dobel [nkey] sudah ada di 07 dibuang · 8 dobel internal dibuang] · 34 baris id `—` → arti nyata [OVERRIDE].

## Gelombang J-2 2026-12-16

+20.109 baris bersih dari pool ber-glosa [padanan-kandidat-*.jsonl kolom `glosa` · hasil/review-pengetahuan/*.txt kolom `glosa=`] untuk th/tl/km/en/ru/zh/my/vi/ms/lo. **Saringan pra-ketat** [jalan SEBELUM baris ditulis · gantikan gelombang J yang di-revert dd93851 karena junk 13-17%]: (a) glosa meta/varian/infleksi ["spelling of"/"abbreviation of"/"synonym of"/"variant of"/"past tense of"/"plural of"/"form of" dst] · (b) kata proper noun/akronim/penanda tempat ["Point Fortin","Wurtsboro","vestry clerk"] · (c) glosa > 6 kata [trivia] · (d) glosa berhuruf-kapital nama orang/tempat tanpa fungsi · (e) frek 999999 [tak berfrekensi] · (f) ragu [SALAH-JANGAN-PROMOSI + `_rej.json`] · plus makna tunggal [glosa `;` = skip]. Rom = `romanisasi_baris` · frek = inventaris 05. Builder idempoten: `laboratorium/bangun/bangun_kurasi_gelombang_j2.py`.

## Gelombang O 2026-12-17

+341 baris bersih dari pool sisa [padanan-kandidat-{english,russian,thai,tagalog,khmer,chinese,vietnamese}-*.jsonl · hasil/review-pengetahuan/*.txt [verdicts.json lo/ms/vi] · hasil/review-{japanese,russian}.json] yg belum ada di 07 [ja 303 · tl 14 · vi 7 · en 6 · th 6 · ru 3 · ms 2]. Kurasi manual: arti BENAR + makna tunggal · ragu SKIP [contoh salah: made->belatung] · meta/infleksi/proper obscure skip · nkey sudah ada = skip. Rom = `romanisasi_baris` · frek = inventaris 05. Builder idempoten: `laboratorium/bangun/bangun_kurasi_gelombang_o.py` [entri: `entri_gelombang_o.txt`].


**Gerbang** — `python alat/uji_tahap7.py`

**Builder** — `laboratorium/bangun/bangun_kurasi_gelombang_o.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `burmese-1.md` | 60,0 KB |
| `chinese-1.md` | 1,2 MB |
| `english-1.md` | 839,8 KB |
| `indonesian-1.md` | 1,2 MB |
| `japanese-1.md` | 1,4 MB |
| `khmer-1.md` | 93,6 KB |
| `korean-1.md` | 904,1 KB |
| `lao-1.md` | 39,5 KB |
| `malay-1.md` | 430,0 KB |
| `russian-1.md` | 2,5 MB |
| `tagalog-1.md` | 91,3 KB |
| `tetum-1.md` | 11,8 KB |
| `thai-1.md` | 136,8 KB |
| `vietnamese-1.md` | 760,3 KB |
