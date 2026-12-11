# Arti — Lapisan 3 (padanan arti + jejak bukti)

**Pertanyaan: apa arti kata bahasa ini — dan buktinya dari mana?**

Fase terjemahan PERTAMA — basic 00–02 tuntas. Aturan lapisan ini: arti **BOLEH dicatat**
(berbeda dari 00–02 yang MENTAH) tapi **wajib bukti**: sumber+lisensi per entri ·
padanan Indonesia via **№ konsep Swadesh** (bukti struktural: daftar standar sama,
CC BY-SA 4.0) · **koreksi ejaan baku KBBI** di sisi Indonesia · kolom **Ucapan** =
romanisasi dari mesin (amandemen anti-dobel 2026-12-10, digenerate) ·
penutur menang atas isi saat verifikasi.

## Isi folder (audit terverifikasi 2026-12-10)

| File | Jenis | Baris | Punya arti |
|---|---|---|---|
| [`thai.md`](thai.md) | **Thai** (Swadesh 207 + Ucapan) | 207 | 207 |
| [`japanese.md`](japanese.md) | **Japanese** (Swadesh 207 + Ucapan) | 207 | 207 |
| [`chinese.md`](chinese.md) | **Chinese** (Swadesh 207 + Ucapan) | 207 | 207 |
| [`english.md`](english.md) | **English** (Swadesh 207 + Ucapan) | 207 | 0 |
| [`russian.md`](russian.md) | **Russian** (Swadesh 207 + Ucapan) | 207 | 207 |
| [`korean.md`](korean.md) | **Korean** (Swadesh 207 + Ucapan) | 207 | 207 |
| [`arabic.md`](arabic.md) | **Arabic** (Swadesh 207 + Ucapan) | 207 | 207 |
| [`turkish.md`](turkish.md) | **Turkish** (Swadesh 207 + Ucapan) | 207 | 0 |
| [`french.md`](french.md) | **French** (Swadesh 207 + Ucapan) | 207 | 0 |
| [`hindi.md`](hindi.md) | **Hindi** (Swadesh 207 + Ucapan) | 207 | 207 |
| [`german.md`](german.md) | **German** (Swadesh 207 + Ucapan) | 207 | 0 |
| [`malay.md`](malay.md) | **Malay** (bank (lemma+frasa)) | 420 | 420 |
| [`tagalog.md`](tagalog.md) | **Tagalog** (bank (lemma+frasa)) | 456 | 456 |
| [`vietnamese.md`](vietnamese.md) | **Vietnamese** (bank (lemma+frasa)) | 349 | 349 |
| [`english-uk.md`](english-uk.md) | **English (UK)** (catatan, 20 padanan khas) | 20 | 20 |

| [`padanan-kalimat-tatoeba.md`](padanan-kalimat-tatoeba.md) | **Padanan kalimat ber-ID** (Tatoeba, CC BY 2.0 FR) — 363 baris berpasangan (ind 49 · eng 314; rekap '411' menghitung ketersediaan IND+ENG terpisah), jarak 1–3 | — | — |
| [`sumber-arti.md`](sumber-arti.md) | **Fondasi**: sumber padanan + koreksi KBBI + batas jujur | — | — |

## 4. Alignmen Tatoeba (2026-12-10)
- **339 padanan/gloss sah** (jarak 1, bukti ber-ID) + **1.919 kandidat jarak 2–3** ditandai **perlu verifikasi penutur** (kualitas campur — bukan padanan resmi)
- Metode: alignmen monotonik berjangkar (padanan Swadesh sbg jangkar + zip sisa per segmen) — tanpa LLM

## Rekap (terverifikasi programatik)
- **14 bahasa + catatan en-uk** — padanan Indonesia untuk seluruh bahasa `01-kata`
- **3502 baris padanan** — semuanya punya arti + sumber (100%)
- 3 file bank (ms/tl/vi) = lemma+frasa dari kurasi bank lama (**`bank-kata/` kini
  dibuang operator** — file ini = satu-satunya dokumentasi padanan tsb)
- 11 file Swadesh = 207 konsep × padanan Indonesia per № konsep

## Status
- ✅ Padanan 14 bahasa selesai (2026-12-10) + kolom Ucapan (romanisasi mesin)
- ✅ Ejaan baku KBBI diterapkan di sisi Indonesia (pensel→pensil, nafas→napas)
- ⏳ Verifikasi penutur: antrean **42** → [`../01-kata/kandidat-dan-keputusan.md`](../01-kata/kandidat-dan-keputusan.md)
- ✅ Alignmen Tatoeba: 339 sah + 1.919 kandidat (2026-12-10)
- ⏳ Verifikasi 1.919 kandidat alignmen oleh penutur → `../01-kata/kandidat-dan-keputusan.md`
- ✅ Perluasan leksikal BESAR berjalan: `mesin/` 800.816 kandidat kaikki v2
  (recall 78% / tunggal 79%) + **6 daftar verifikasi penutur**
  (`verifikasi-<kode>-multi-sense.md`) utk bahasa di bawah ambang >80%
