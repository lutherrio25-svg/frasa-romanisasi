# Kata — Lapisan 1 (bank kata bermakna)

> **Aturan bank (2026-12-12): hanya baris BERMakna.** 'Bermakna' = punya **Arti**
> (bahasa sumber) ATAU merupakan **bahasa sasaran** (Indonesia: Kata+Frek = isi
> berarti, kolom Arti memang `—` karena maknanya dirinya sendiri). Mesin terjemahan
> membaca kolom Arti; baris lain tanpa nilai tidak disimpan di sini. Kata + Frek penuh (**1.405.156 baris, 14 bahasa**) ada di
> [`../05-perluasan-frekuensi/inventaris-<lang>.txt`](../05-perluasan-frekuensi/) —
> itulah antrean kerja & tier (T1 ≤ 10.000 · T2 ≤ 100.000 · T3 sisanya).

Format baris: `| № | Kata | Romanisasi | Arti | Frek |` — urut abjad · nomor lanjut
antar file · **maks 20.000 baris/file** · **tanpa potong**.
- **Romanisasi** = output mesin (cache tampilan; buat ulang `../laboratorium/regen_rom.py`)
- **Arti** = padanan Indonesia terkurasi — **tier bukti tertinggi** mesin; sumber bukti
  di [`../03-arti-dan-bukti/`](../03-arti-dan-bukti/)
- **Frek** = peringkat frekuensi korpus

## Isi per bahasa (20.654 baris bermakna — verifikasi disk 2026-12-12)

| File | Bahasa | Baris berarti | Sumber arti |
|---|---|---|---|
| [`japanese-1.md`](japanese-1.md) | Jepang (`ja`) | 4.768 | kurasi + kandidat POS |
| [`malay-1.md`](malay-1.md) | Melayu (`ms`) | 4.184 | kurasi + WordNet-ID (87,6%) |
| [`chinese-1.md`](chinese-1.md) | Tionghoa (`zh`) | 3.414 | kurasi + WordNet-ID (88,5%) |
| [`korean-1.md`](korean-1.md) | Korea (`ko`) | 3.266 | kurasi + kandidat POS |
| [`russian-1.md`](russian-1.md) | Rusia (`ru`) | 1.033 | kurasi + kandidat |
| [`vietnamese-1.md`](vietnamese-1.md) | Vietnam (`vi`) | 1.032 | kurasi + kandidat |
| [`burmese-1.md`](burmese-1.md) | Burma (`my`) | 915 | glosa-persis Wiktionary |
| [`khmer-1.md`](khmer-1.md) | Khmer (`km`) | 816 | glosa-persis Wiktionary |
| [`thai-1.md`](thai-1.md) | Thailand (`th`) | 275 | kurasi + kandidat |
| [`english-1.md`](english-1.md) | Inggris (`en`) | 214 | padanan EN→ID |
| [`tetum-1.md`](tetum-1.md) | Tetum (`tet`) | 192 | Swadesh Wiktionary × Swadesh Indonesia |
| [`lao-1.md`](lao-1.md) | Laos (`lo`) | 171 | glosa-persis Wiktionary |
| [`tagalog-1.md`](tagalog-1.md) | Tagalog (`tl`) | 374 | kurasi + kandidat |
| [`indonesian-1.md`](indonesian-1.md) | Indonesia (`id`) | 0 — bahasa sasaran | maknanya dirinya sendiri |

## Alur pertumbuhan (mutu > kuantitas — ambang operator >80%)

1. Kandidat masuk [`../03-arti-dan-bukti/mesin/`](../03-arti-dan-bukti/mesin/) sebagai **PERLU VERIFIKASI**
2. Lolos ambang terukur / kurasi penutur → `../laboratorium/isi_arti.py` **membuat
   baris baru** dari antrean tier-1 di inventaris
3. Ambig → daftar verifikasi (`../laboratorium/perbarui_bank.py`) → ulangi langkah 2

Sumber + lisensi + riwayat penggabungan multi-sumber: [`sumber-kata.md`](sumber-kata.md) ·
keputusan lama: [`kandidat-dan-keputusan.md`](kandidat-dan-keputusan.md) (arsip).
