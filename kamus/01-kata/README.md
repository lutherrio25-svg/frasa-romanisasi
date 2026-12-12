# Kata — Lapisan1 (MENTAH, tanpa padanan arti)

**Pertanyaan: kata apa saja yang layak masuk kamus?**

Fase basic mengikuti **aturan yang sama dengan lapisan karakter** — lihat
[`../karakter/README.md`](../00-karakter/README.md): murni menulis, membaca,
mengelompokkan — **tanpa terjemahan** (arti baru di lapisan berikutnya).

## Isi folder

> **Struktur data (2026-12-10, SUSUN ULANG)**: tiap bahasa = 1 file fondasi (`<lang>.md`, Swadesh 207)
> + **bank kata** `<lang>-1.md` … `<lang>-N.md` — **urut ABJAD** (susun kamus) · kolom `Frek` =
> peringkat frekuensi korpus asli · **maks 20.000 baris/file** · nomor lanjut, **tanpa potong**.
> Format baris bank: `| № | Kata | Romanisasi | Arti | Frek |` — **Romanisasi** = output mesin
> `../xx.py` (1.773.247 baris terisi; bahasa Latin murni = `—`/mode-latin) · **Arti** = padanan
> Indonesia dari `../03-arti-dan-bukti/` (**26.036 terisi**: 3.532 padanan sah + **22.318 hasil pengisian terukur 2026-12-11**
> (Tier-1 10.730 + Tier-2 11.588 filter-F2 ketat; ambang >80%; alat `../laboratorium/perbarui_bank.py`) dari kandidat TUNGGAL kaikki — hanya bahasa ber-akurasi
> kandidat-tunggal ≥80% (ru/de/zh/fr/ko/ja/hi), Frek ≤10.000; th/tl/vi/tr/ms/ar DITAHAN
> (di bawah ambang; alat: `../laboratorium/isi_arti.py`), sisa `—` menyusul). Isi bank = kata + nama
> + merek + toponim **tanpa pemisahan jenis** — label jenis kini tersedia di [`../04-tata-bahasa/label-<lang>.json`](../04-tata-bahasa/) (283.636 token berlabel).

| File | Isi |
|---|---|
| [`sumber-kata.md`](sumber-kata.md) | **Fondasi**: kerangka Swadesh (`swadesh_wiktionary.json` — ms/tl/tet/vi), provenance bank4 bahasa (sumber+lisensi), antrean verifikasi penutur, status wordfreq/korpus |
| [`english-uk.md`](english-uk.md) | **English (UK)** (`en`): glosarium 168 (103 entri + pasangan vs AS) — aliran = `english-*` |
| [`indonesian.md`](indonesian.md) | **Indonesian** (`id`): Swadesh 207 + bank kata **30.053 baris** (2 file abjad; Romanisasi + Arti + Frek) |
| [`malay.md`](malay.md) | **Malay** (`ms`): Swadesh 207 + bank kata **27.824 baris** (2 file abjad; Romanisasi + Arti + Frek) |
| [`tagalog.md`](tagalog.md) | **Tagalog** (`tl`): Swadesh 207 + bank kata **29.615 baris** (2 file abjad; Romanisasi + Arti + Frek) |
| [`vietnamese.md`](vietnamese.md) | **Vietnamese** (`vi`): Swadesh 207 + bank kata **9.987 baris** (1 file abjad; Romanisasi + Arti + Frek) |
| [`thai.md`](thai.md) | **Thai** (`th`): Swadesh 207 + bank kata **26.592 baris** (2 file abjad; Romanisasi + Arti + Frek) |
| [`japanese.md`](japanese.md) | **Japanese** (`ja`): Swadesh 207 + bank kata **160.898 baris** (9 file abjad; Romanisasi + Arti + Frek) |
| [`chinese.md`](chinese.md) | **Chinese** (`zh`): Swadesh 207 + bank kata **213.210 baris** (11 file abjad; Romanisasi + Arti + Frek) |
| [`english.md`](english.md) | **English** (`en`): Swadesh 207 + bank kata **301.917 baris** (16 file abjad; Romanisasi + Arti + Frek) |
| [`russian.md`](russian.md) | **Russian** (`ru`): Swadesh 207 + bank kata **665.719 baris** (34 file abjad; Romanisasi + Arti + Frek) |
| [`korean.md`](korean.md) | **Korean** (`ko`): Swadesh 207 + bank kata **26.968 baris** (2 file abjad; Romanisasi + Arti + Frek) |
| ~~Arabic (ar)~~ | **DIHAPUS dari lingkup 2026-12-11** (operator: romanisasi ar 0,353 terlalu rendah) — arsip di git history |

| [`kandidat-dan-keputusan.md`](kandidat-dan-keputusan.md) | **Antrean verifikasi42** (mentah, tanpa arti) · pola kandidat dari gap bench · format keputusan penambahan |

## Aturan fase ini (identik dengan `00-karakter/README.md`)
1. **MENTAH, tanpa padanan arti** — hanya bentuk kata/frasa + metadata;
   padanan arti di `../03-arti-dan-bukti/` (sudah tersedia).
2. **Sumber + lisensi wajib** per kelompok (Wiktionary Swadesh CC BY-SA,
   Wikivoyage phrasebook, korpus frekuensi).
3. **Verifikasi programatik** sebelum menyebut angka — semua jumlah di bawah
   dihitung langsung dari file sumber; ragu → tandai `perlu verifikasi`.
4. **Batas bentuk**: kepala kata = **bentuk dasar** (bukan terinfleksi);
   penambahan ke bank wajib beralasan (frekuensi/kebutuhan lirik), bukan
   selera — dan **anti-dobel**: daftar hidup dulu di `../../bank-kata/` (kini dibuang operator),
   folder ini = dokumentasi/kandidat/keputusan.

## Rekap angka (terverifikasi programatik2026-12-10)
- **Lapisan kata: 16 bahasa** — semua internasional · lokal Indonesia **0** (jv/su ikut dihapus atas permintaan operator, 2026-12-10)
- **Bank lama (aset fase03)**: **1.260 lemma** — ms370 · tl377 · tet241 · vi272 · ~~`bank-kata/`~~ **DIBUANG operator 2026-12-10 (file basi) — jangan dipulihkan**; angka di bawah = catatan sejarah
  · **218 frasa umum** (ms50 · tl68 · tet23 · vi77) · kurasi2026-12-10
- **Gap Swadesh lama RESMI TERPECAHKAN**: `ms` **162→207 penuh** (+45) ·
  `vi` **181→206** (25 ada +1 memang kosong di sumber) — klaim "perlu verifikasi
  ms−45/vi−26" lama **dibatalkan**
- **wordfreq**:16 bahasa **asli** · `th` **tak ada** (bukan fallback) → **pengganti: TNC** (`tnc_freq.txt`, CC0-1.0, 995 baris) · `tl`→`fil` alias sah ·
  jv/su/bal/plt = fallback asing → **TIDAK dipakai** (jv/su kini dihapus dari kamus)
- **Antrean verifikasi penutur:42** — tl26 · tet16

## Status
- ✅ Sumber + lisensi terdokumentasi (`sumber-kata.md`) — semua angka diverifikasi
- ⏳ Antrean **42** menunggu konfirmasi penutur (tl/filipino · tet/timor-leste)
- ⏳ **Frekuensi untuk penambahan bank**: wordfreq kini jadi sumber frekuensi
  (16 bahasa asli) — uji cakupan lirik kini ada di [`../05-perluasan-frekuensi/penilai_cakupan.py`](../05-perluasan-frekuensi/) (T1 menutup 47–96% token lirik)
- ✅ Lapisan `02-kalimat` selesai (lihat `../02-kalimat/` — 743 kalimat · 15 bahasa; jv/su ikut dihapus)
- ✅ `indonesian.md` (2026-12-10): id saja — bahasa lokal DIPISAH lalu **DIHAPUS** atas permintaan operator (jv/su 2026-12-10)
- ✅ `japanese.md` (2026-12-10): Swadesh206 + wordfreq ja100 (asli) — non-Latin pertama di lapisan kata
- ✅ `chinese.md` (2026-12-10): Swadesh Mandarin + wordfreq zh100 (asli)
- ✅ `english.md` (2026-12-10): English — Swadesh207 + wordfreq en100 (asli)
- ✅ `russian.md` (2026-12-10): Russian — Swadesh207 + wordfreq ru100 (asli)
- ✅ `english-uk.md` (2026-12-10): British glossary103 + pasangan vs AS (Wikipedia CC BY-SA)
- ✅ `korean.md` (2026-12-10): Korean — Swadesh207 + wordfreq ko100 (asli)
- ✅ `arabic.md` (2026-12-10): Arabic — Swadesh207 (Classical) + wordfreq ar100 (asli) · harakat dibuang
- ✅ `turkish.md` (2026-12-10): Turkish — Swadesh207 + wordfreq tr100 (asli)
- ✅ `thai.md` (2026-12-10): Thai — Swadesh + **frekuensi 995** (TNC `tnc_freq.txt` CC0-1.0 via PyThaiNLP; wordfreq th memang tak ada)
- ✅ `french.md` (2026-12-10): French — Swadesh207 + wordfreq fr100 (asli)
- ✅ `hindi.md` (2026-12-10): Hindi — Swadesh207 + wordfreq hi100 (asli) · matra `M*` dipertahankan
- ✅ `malay.md` (2026-12-10): Malay — Swadesh207 (Rumi, LENGKAP — json lama162) + wordfreq ms100 (asli)
- ✅ `tagalog.md` (2026-12-10): Tagalog/Filipino — Swadesh207 + wordfreq fil100 (alias sah, bukan fallback asing)
- ✅ `german.md` (2026-12-10): German — Swadesh207 + wordfreq de100 (asli)
- ✅ `vietnamese.md` (2026-12-10): Vietnamese — Swadesh206 (vi−26 lama terpecahkan:25 ada +1 sumber kosong) + wordfreq vi100 (asli)
- ✅ Lokal di lapisan ini: **tidak ada** — buginese/makassarese/musi/betawi/osing **dihapus** · javanese/sundanese **juga dihapus** atas permintaan operator (2026-12-10)
- ✅ **Kelengkapan kata (2026-12-10, FINAL)**: aliran penuh per bahasa di `<lang>-1..N.md`
  (3.085.881 baris bank + 3.105 Swadesh, tanpa potong, tanpa jenis — klasifikasi = `04-tata-bahasa`) +
  bank lemma ms370/tl386/vi272 · en-uk = glosarium (aliran = `english-*`)
- ✅ **Arbiter `00-karakter` diterapkan di semua daftar** (hanya `L*`)


## Bank bahasa Asia Tenggara (ditambahkan 2026-12-12)

| File | Bahasa | Sumber arti | Baris bermakna |
|---|---|---|---|
| [`tetum-1.md`](tetum-1.md) | Tetum (Timor-Leste) | Swadesh Wiktionary x Swadesh Indonesia | 192 |
| [`khmer-1.md`](khmer-1.md) | Khmer (Kamboja) | kecocokan glosa-persis Wiktionary | 816 |
| [`burmese-1.md`](burmese-1.md) | Burma/Myanmar | kecocokan glosa-persis Wiktionary | 915 |
| [`lao-1.md`](lao-1.md) | Laos | kecocokan glosa-persis Wiktionary | 171 |

Format sama dengan bank lain · kandidat penuh PERLU VERIFIKASI di `03/mesin` ·
inventaris kata di `05/inventaris-<lang>.txt`.
