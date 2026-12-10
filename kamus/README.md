# Kamus — Urutan Bangun (basic dulu, terjemahan menyusul)

> **Urutan visi operator: KARAKTER (huruf → angka → simbol) → kata → kalimat
> → (baru) terjemahan.** Kita **BELUM menerjemahkan apa pun** — fondasi
> dicatat MENTAH dulu; fase terjemahan baru setelah basic lengkap.

## Struktur folder

### FASE BASIC — MENTAH (sedang dikerjakan)
| # | Folder | Isi |
|---|---|---|
|0| **`karakter/`** ← induk kelas karakter | `huruf/` ✅ (inventaris dunia60 aksara) · `angka/` (digit lokal, sistem bilangan) · `simbol/` (tanda baca, mata uang, matematika, emoji) + `batas-kelas-karakter.md` (aturan batas &12 jebakan) |
|1| `01-kata/` | Kepala kata mentah per bidang makna — TANPA padanan arti |
|2| `02-kalimat/` | Pola + contoh kalimat ASLI — TANPA terjemahan |

### FASE TERJEMAHAN & KEDALAMAN (MENYUSUL, BELUM DIKERJAKAN)
| # | Folder | Isi |
|---|---|---|
|3| `03-arti-dan-bukti/` | Padanan arti + jejak sumber (bank lama `../bank-kata` = aset fase ini) |
|4| `04-tata-bahasa/` | Label POS, ragam, partikel |
|5| `05-perluasan-frekuensi/` | Ekspansi urut frekuensi + coverage test lirik |

## Peta ke aset yang sudah ada (jangan didobel)
- Data entri terjemahan hidup (KERJA LAMA) → `../bank-kata/<bahasa>/bank.json` — milik fase03.
- Engine + bench → `../kamus-terjemahan/`
- Backend aksara → `../xx.py` — `karakter/huruf` mencatat KEPUTUSAN standarnya.

## Aturan kontribusi
1. Fase BASIC = **MENTAH, tanpa terjemahan** — padanan Indonesia baru di03.
2. Data masuk folder fase yang sesuai; tanpa data mentah di akar.
3. Sumber + lisensi wajib (CC BY-SA = atribusi; tanpa lisensi = jangan disalin).
4. Kelas karakter: arbiter = Unicode (`L*` huruf, `N*` angka, `P*/S*` simbol,
   `M*` = diakritik menempel huruf) — lihat `karakter/batas-kelas-karakter.md`.
