# 01-kata — KATA LENGKAP 14 bahasa [INDUK LEKSIKON]

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| `\| № \| Kata \| Frek \|` — leksikon induk 14 bahasa, terurut per tier | 4.459.192 kata [dihitung dari disk] | induk leksikon · turunan 02–06 dan kunci 07 berakar di sini |

**Sumber / bukti:** kamus resmi terbuka [kaikki · JMdict · NIKL · CEDICT · SEAlang · Viet74K · GNU Tetum · PyThaiNLP] — lihat `../laboratorium/sumber/README.md`

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

> **JUMLAH: 4459192 kata** [dihitung dari disk 2026-12-15].

| Sifat | Keterangan |
|---|---|
| Isi | `\| № \| Kata \| Frek \|` — kata + rangking frekuensi korpus |
| Sumber | inventaris korpus · kamus resmi **terbuka** [kaikki-inventaris id/ms/tl/ru/th · PyThaiNLP CC0 · JMdict · NIKL · CEDICT · SEAlang · Viet74K · GNU Tetum] · aliran kandidat · teks korpus-paralel · **kunci jawaban 07** — 5 sumber restriktif [KBBI · PRPM/DBP · KWF · ORST · Gramota] diganti padanan terbuka 2026-12-15 [lihat `laboratorium/sumber/README.md`] |
| Builder | `bangun_01_semua.py` -> turunan `bangun_05_dari_01.py` & `bangun_turunan_01.py` [idempoten] |
| Cap | 49.999 baris/bagian |
| Urutan | **kini terurut per tier** [2026-12-16]: TIER 1 [frek ≤10.000] → TIER 2 [≤50.000] → TIER 3 [>50.000 / 999999 belum terhitung = paling akhir]; dalam tiap tier frek **TURUN** — format baris `\| № \| Kata \| Frek \|` tidak berubah |

Per bahasa [dihitung dari disk 2026-12-17]: english 1.267.357 · russian 873.166 · japanese 632.937 · chinese 503.938 · korean 419.890 · indonesian 210.906 · thai 134.204 · malay 97.454 · vietnamese 91.617 · tagalog 173.106 · khmer 26.481 · lao 18.748 · burmese 7.862 · tetum 1.526


**Gerbang** — `python alat/uji_tahap7.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

| File | Ukuran |
|---|---|
| `burmese-1.md` | 336,9 KB |
| `chinese-1.md` | 1,3 MB |
| `chinese-10.md` | 1,4 MB |
| `chinese-11.md` | 115,4 KB |
| `chinese-2.md` | 1,5 MB |
| `chinese-3.md` | 1,5 MB |
| `chinese-4.md` | 1,5 MB |
| `chinese-5.md` | 1,5 MB |
| `chinese-6.md` | 1,5 MB |
| `chinese-7.md` | 1,5 MB |
| `chinese-8.md` | 1,5 MB |
| `chinese-9.md` | 1,5 MB |
| `english-1.md` | 1,3 MB |
| `english-10.md` | 1,6 MB |
| `english-11.md` | 1,6 MB |
| `english-12.md` | 1,6 MB |
| `english-13.md` | 1,7 MB |
| `english-14.md` | 1,7 MB |
| `english-15.md` | 1,7 MB |
| `english-16.md` | 1,6 MB |
| `english-17.md` | 1,6 MB |
| `english-18.md` | 1,7 MB |
| `english-19.md` | 1,7 MB |
| `english-2.md` | 1,6 MB |
| `english-20.md` | 1,6 MB |
| `english-21.md` | 1,6 MB |
| `english-22.md` | 1,5 MB |
| `english-23.md` | 1,5 MB |
| `english-24.md` | 1,5 MB |
| `english-25.md` | 1,5 MB |
| `english-26.md` | 516,8 KB |
| `english-3.md` | 1,6 MB |
| `english-4.md` | 1,6 MB |
| `english-5.md` | 1,7 MB |
| `english-6.md` | 1,7 MB |
| `english-7.md` | 1,6 MB |
| `english-8.md` | 1,7 MB |
| `english-9.md` | 1,7 MB |
| `indonesian-1.md` | 1,4 MB |
| `indonesian-2.md` | 1,6 MB |
| `indonesian-3.md` | 1,6 MB |
| `indonesian-4.md` | 1,7 MB |
| `indonesian-5.md` | 358,0 KB |
| `japanese-1.md` | 1,4 MB |
| `japanese-10.md` | 1,6 MB |
| `japanese-11.md` | 1,7 MB |
| `japanese-12.md` | 1,7 MB |
| `japanese-13.md` | 1,0 MB |
| `japanese-2.md` | 1,6 MB |
| `japanese-3.md` | 2,0 MB |
| `japanese-4.md` | 2,0 MB |
| `japanese-5.md` | 2,0 MB |
| `japanese-6.md` | 2,2 MB |
| `japanese-7.md` | 1,8 MB |
| `japanese-8.md` | 1,6 MB |
| `japanese-9.md` | 1,6 MB |
| `khmer-1.md` | 1,1 MB |
| `korean-1.md` | 1,3 MB |
| `korean-2.md` | 1,6 MB |
| `korean-3.md` | 1,7 MB |
| `korean-4.md` | 1,7 MB |
| `korean-5.md` | 1,7 MB |
| `korean-6.md` | 1,7 MB |
| `korean-7.md` | 1,7 MB |
| `korean-8.md` | 1,7 MB |
| `korean-9.md` | 674,2 KB |
| `lao-1.md` | 774,6 KB |
| `malay-1.md` | 1,4 MB |
| `malay-2.md` | 1,4 MB |
| `russian-1.md` | 1,7 MB |
| `russian-10.md` | 2,0 MB |
| `russian-11.md` | 2,0 MB |
| `russian-12.md` | 2,0 MB |
| `russian-13.md` | 2,0 MB |
| `russian-14.md` | 2,0 MB |
| `russian-15.md` | 2,0 MB |
| `russian-16.md` | 2,0 MB |
| `russian-17.md` | 1,9 MB |
| `russian-18.md` | 886,3 KB |
| `russian-2.md` | 2,1 MB |
| `russian-3.md` | 2,1 MB |
| `russian-4.md` | 2,1 MB |
| `russian-5.md` | 2,1 MB |
| `russian-6.md` | 2,0 MB |
| `russian-7.md` | 2,0 MB |
| `russian-8.md` | 2,0 MB |
| `russian-9.md` | 2,0 MB |
| `tagalog-1.md` | 1,4 MB |
| `tagalog-2.md` | 1,6 MB |
| `tagalog-3.md` | 1,7 MB |
| `tagalog-4.md` | 1,1 MB |
| `tetum-1.md` | 38,4 KB |
| `thai-1.md` | 2,4 MB |
| `thai-2.md` | 2,7 MB |
| `thai-3.md` | 1,9 MB |
| `vietnamese-1.md` | 1,6 MB |
| `vietnamese-2.md` | 1,3 MB |
