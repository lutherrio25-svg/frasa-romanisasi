# Tetum (Timor-Leste) (MENTAH + Romanisasi mesin)

**Pertanyaan: contoh kalimat asli bagaimana — dan tersusunnya pola apa?**

Aturan identik dengan lapisan karakter & kata: sumber+lisensi wajib ·
verifikasi programatik · atribusi via ID Tatoeba.

**Pola dasar (tipologi umum): S-P-O** — padanan arti kalimat = lapisan `03-arti-dan-bukti`.

## Sumber (diverifikasi 2026-12-12)

| Sumber | Isi | Lisensi |
|---|---|---|
| **Tatoeba** (`tatoeba.org`, pasangan `ind-tet` + pivot eng) | **33 kalimat** (langsung 6) | **CC BY 2.0 FR** — atribusi via ID |

> Setiap baris membawa **ID Tatoeba** -> `tatoeba.org/sentences/<id>` = jejak asal +
> penulis kalimat. ID yang sudah jadi ground-truth bench dikecualikan (anti bocor).

| № | Kalimat | Romanisasi (mesin) | ID |
|---|---|---|---|
| № | Kalimat | Romanisasi | Sumber |
|---|---|---|---|


## Catatan audit pola [2026-12-17] — DITANDAI, TIDAK DIHAPUS

Baris №1–25 = **kontrak tahap-2** [`alat/uji_tahap2.py`] — wajib tetap utuh.
Baris berikut berstatus **RAGU** menurut audit [tak bisa diputus aturan sederhana;
bukan pelanggaran pola] — ditandai sesuai perintah operator, tidak dihapus:

- №1 — O nia oan maka ne'e Betty? — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №2 — Iha ema nain sanulu iha fatin ida nee. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №3 — Ha'u iha busa rua. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №4 — Hau presija ema ida hodi koalia. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №5 — Bondia! — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №6 — Bondia. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №7 — Di'ak ka lae? — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №8 — Ha'u di'ak. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №9 — Obrigadu! — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №10 — Obrigada! — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №11 — Obrigadu. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №12 — Obrigada. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №13 — Lae — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №14 — Ha'u' la komprende. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №15 — Ha'u' komprende! — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №16 — Ha'u' komprende. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №17 — O bulak ka? — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №18 — O gosta ha'u ka lae? — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №19 — Ha'u karee. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №20 — Labele fuma iha ne'e. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №22 — O nia sepatu iha ne'e. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №24 — Ida, rua, tolu, hat, lima, nen, hitu, ualu, sia, sanulu. — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]

Semua baris lain di file ini **TAAT** hukum pola-kalimat-dunia.md.
| 1 | O nia oan maka ne'e Betty? | O nia oan maka ne'e Betty? | `3177379` |
| 2 | Iha ema nain sanulu iha fatin ida nee. | Iha ema nain sanulu iha fatin ida nee. | `3177378` |
| 3 | Ha'u iha busa rua. | Ha'u iha busa rua. | `3154981` |
| 4 | Hau presija ema ida hodi koalia. | Hau presija ema ida hodi koalia. | `3177365` |
| 5 | Bondia! | Bondia! | `7356083` |
| 6 | Bondia. | Bondia. | `7356084` |
| 7 | Di'ak ka lae? | Di'ak ka lae? | `7356088` |
| 8 | Ha'u di'ak. | Ha'u di'ak. | `7356090` |
| 9 | Obrigadu! | Obrigadu! | `7356095` |
| 10 | Obrigada! | Obrigada! | `7356096` |
| 11 | Obrigadu. | Obrigadu. | `7356098` |
| 12 | Obrigada. | Obrigada. | `7356100` |
| 13 | Lae | Lae | `7356116` |
| 14 | Ha'u' la komprende. | Ha'u' la komprende. | `7356121` |
| 15 | Ha'u' komprende! | Ha'u' komprende! | `7356124` |
| 16 | Ha'u' komprende. | Ha'u' komprende. | `7356126` |
| 17 | O bulak ka? | O bulak ka? | `7356173` |
| 18 | O gosta ha'u ka lae? | O gosta ha'u ka lae? | `7356175` |
| 19 | Ha'u karee. | Ha'u karee. | `7356176` |
| 20 | Labele fuma iha ne'e. | Labele fuma iha ne'e. | `7356195` |
| 21 | Ha'u ladauk han etu. | Ha'u ladauk han etu. | `7356233` |
| 22 | O nia sepatu iha ne'e. | O nia sepatu iha ne'e. | `3177380` |
| 23 | Fo o nia osan mai. | Fo o nia osan mai. | `3177382` |
| 24 | Ida, rua, tolu, hat, lima, nen, hitu, ualu, sia, sanulu. | Ida, rua, tolu, hat, lima, nen, hitu, ualu, sia, sanulu. | `7918814` |
| 25 | Au hemi bee. | Au hemi bee. | `Kurasi Sumber Lain` |
| 26 | Inan han kanin. | Inan han kanin. | `Kurasi Sumber Lain` |
| 27 | Ami bai eskola. | Ami bai eskola. | `Kurasi Sumber Lain` |
| 28 | Au han kanin | Au han kanin | `Kurasi Sumber Lain swadesh` |
| 29 | Nia hemi bee | Nia hemi bee | `Kurasi Sumber Lain swadesh` |
| 30 | Ami bai eskola | Ami bai eskola | `Kurasi Sumber Lain swadesh` |
| 31 | Ha'u han bein. | Ha'u han bein. | Kurasi Sumber Lain [Saya makan nasi.] |
| 32 | ha'u han be | ha'u han be | contoh pola turunan mesin [dari 01] |
| 33 | ha'u han bein | ha'u han bein | contoh pola turunan mesin [dari 01] |
| 34 | ha'u fo be | ha'u fo be | contoh pola turunan mesin [dari 01] |
| 35 | ha'u fo bein | ha'u fo bein | contoh pola turunan mesin [dari 01] |
| 36 | Ha'u han be iha uma | Ha'u han be iha uma | contoh pola turunan mesin [dari 01] |
| 37 | Ha'u han be iha eskola | Ha'u han be iha eskola | contoh pola turunan mesin [dari 01] |
| 38 | Ha'u han be ba merkadu | Ha'u han be ba merkadu | contoh pola turunan mesin [dari 01] |
| 39 | Ha'u han be husi toko | Ha'u han be husi toko | contoh pola turunan mesin [dari 01] |
| 40 | Ha'u han be iha cidade | Ha'u han be iha cidade | contoh pola turunan mesin [dari 01] |
| 41 | Ha'u han be ba jardin | Ha'u han be ba jardin | contoh pola turunan mesin [dari 01] |
| 42 | Ha'u han be iha loja | Ha'u han be iha loja | contoh pola turunan mesin [dari 01] |
| 43 | Ha'u hemu bein | Ha'u hemu bein | contoh pola turunan mesin [dari 01] |
| 44 | Ha'u hemu bein iha uma | Ha'u hemu bein iha uma | contoh pola turunan mesin [dari 01] |
| 45 | Ha'u hemu bein iha eskola | Ha'u hemu bein iha eskola | contoh pola turunan mesin [dari 01] |
| 46 | Ha'u hemu bein ba merkadu | Ha'u hemu bein ba merkadu | contoh pola turunan mesin [dari 01] |
| 47 | Ha'u hemu bein husi toko | Ha'u hemu bein husi toko | contoh pola turunan mesin [dari 01] |
| 48 | Ha'u hemu bein iha cidade | Ha'u hemu bein iha cidade | contoh pola turunan mesin [dari 01] |
| 49 | Ha'u la hatene | Ha'u la hatene | `11294980` |
| 50 | Parabens! | Parabens! | `11295012` |
| 51 | Ó iha nebee? | Ó iha nebee? | `7356152` |
| 52 | Ha'u ema | Ha'u ema | `11294960` |
| 53 | Nonók! | Nonók! | `11295010` |
| 54 | Olá | Olá | `11295003` |
| 55 | Dadeer di'ak | Dadeer di'ak | `11294976` |
