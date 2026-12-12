# Pola Kalimat Dunia (struktur mentah, tanpa terjemahan)

**Pertanyaan: urutan kata kalimat tiap bahasa bagaimana?**

Dicatat sebagai **struktur** (bukan terjemahan) — padanan arti = `03-arti-dan-bukti`.
Rujukan tipologi: klasifikasi urutan kata standar (S-P-O / S-O-V / V-S-O — peta
tipologi umum linguistik; verifikasi lanjut = WALS, menyusul).

##1. Urutan kata utama (dari15 bahasa lapisan ini)

| Urutan | Bahasa (kode) | Catatan struktural |
|---|---|---|
| **S-P-O** | `id` Indonesian · `ms` Malay · `tl` Tagalog · `vi` Vietnamese · `en` English · `fr` French · `de` German · `th` Thai · `zh` Mandarin | Mandarin/ZH tanpa infleksi; `tl` bisa memakai fokus V-S |
| **S-O-V** | `ja` Japanese · `ko` Korean · `tr` Turkish · `hi` Hindi | `tr` aglutinatif (sufiks); `hi` bervariasi (SOV fleksibel) |
| **V-S-O** | `ar` Arabic | bervariasi (S-V-O juga mungkin dgn kata benda kasus) |
| **S-P-O + kasus** | `ru` Russian | urutan bebas karena kata benda berkasus (preposisi tetap P) |


##2. Klausa kedua & penegas (struktur, bukan padanan)

| Bahasa | Penanda | Fungsi struktural (catatan, bukan arti) |
|---|---|---|
| `de` German | klausa V-akhir | verba klausa kedua menempel di akhir (`…, weil … kommt`) |
| `ja` Japanese | partikel akhir kalimat | penegas/sapaan (よ/ね/さ) — penanda register, posisi akhir |
| `ko` Korean | akhiran kalimat | penanda hormat/tutur (‑요/‑지) — menempel di ujung predikat |
| `th` Thai | partikel akhir | penanda tutur (ครับ/คะ/สิ) — TANPA spasi sebelumnya |

##3. Partikel & penanda struktural (kumpulan mentah — fungsi saja)

- `ja`: は が を に で と (penanda peran kata) — urutan kalimat tetap S-O-V dgn partikel ini
- `ko`: 은/는 이/가 을/를 (penanda peran) + honorifik akhiran
- `th`: ที่/ของ/ใน (penanda relasi) — tanpa infleksi kata benda
- `id/ms`: `yang, di, ke, dari, untuk` (preposisi tetap — S-P-O polos)

## Status
- ✅ Peta urutan kata 15 bahasa + partikel struktural (2026-12-10; jv/su dihapus)
- ⏳ Verifikasi WALS (World Atlas of Language Structures) = menyusul
- ⏳ Contoh per pola (kalimat terklasifikasi per pola) → `04-tata-bahasa`


## HUKUM POLA KALIMAT (ditetapkan operator 2026-12-12)

**Prinsip: pola kalimat = milik bahasa TARGET-nya.** Input diparsing menurut pola
bahasa SUMBER; output wajib memakai pola bahasa TARGET — bukan mencetak pola
Indonesia ke semua bahasa.

### A. Pola baku Indonesia (8 variasi S-P-O-Pel-K) — rujukan wajib output `id`

| Pola | Contoh |
|---|---|
| S-P | Adik tidur. |
| S-P-O | Ibu memasak nasi. |
| S-P-Pel | Indonesia berlandaskan Pancasila. |
| S-P-K | Ayah pergi ke kantor. |
| S-P-O-Pel | Kakak membelikan adik baju baru. |
| S-P-O-K | Saya membaca buku di perpustakaan. |
| S-P-Pel-K | Dia belajar bahasa Inggris setiap malam. |
| S-P-O-Pel-K | Ayah membelikan ibu kalung emas kemarin. |

- **Pel (pelengkap)** = unsur yang tidak bisa dijadikan subjek kalimat pasif
  (mis. "Pancasila" pada "berlandaskan Pancasila")
- **K (keterangan)** = selalu urutan terakhir (tempat/waktu/cara)
- Frasa nomina utuh tak boleh terpecah ("kalung emas" tetap bersama)

### B. Pola per bahasa target (implementasi: `POLA_TARGET` di `mesin/terjemahan.py`)

| Target | Pola | Catatan |
|---|---|---|
| id · en · ms · vi · ru · th · km · lo · my · tet | S-P-O-Pel-K | K terakhir |
| ja · ko | S-K-O-P | verba di akhir (S-O-V) |
| zh | S-K-P-O | frasa keterangan sebelum verba ("我在图书馆看书") |
| tl | P-S-O-K | V-S-O |

Aturan turunan yang berlaku di mesin: partikel kasus yang bermakna (ja `で/に`,
ko `에서/에`…) menjadi preposisi target (di/ke/dari) · postposisi keterangannya
di depan partikel · aturan tata bahasa MENANG atas statistik korpus (kasus
'saya air minum' vs 'saya minum air').
