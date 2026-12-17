# 01-kata — KATA LENGKAP 14 bahasa [INDUK LEKSIKON]

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| `| № | Kata | Frek |` — leksikon induk 14 bahasa, terurut per tier | 4.459.192 kata [dihitung dari disk] | induk leksikon · turunan 02–06 dan kunci 07 berakar di sini |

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
