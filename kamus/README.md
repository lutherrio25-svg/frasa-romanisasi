# Kamus — Urutan Bangun (basic dulu, terjemahan menyusul)

> **Urutan visi operator: huruf → angka → simbol → kata → kalimat → (baru) terjemahan.**
> **Kita BELUM melakukan terjemahan apa pun** — semua fondasi dicatat MENTAH
> dulu supaya rapi; lapisan terjemahan baru dikerjakan setelah basic lengkap.

## Struktur folder (00–07)

### FASE BASIC — MENTAH (00–04) ← sedang dikerjakan
| # | Folder | Isi |
|---|---|---|
|0| `00-huruf/` ✅ | Inventaris huruf/aksara DUNIA (Latin + non-Latin per tipologi) + normalisasi + standar romanisasi + ejaan baku KBBI |
|1| `01-angka/` | Sistem angka: bentuk digit lokal, sistem bilangan, penulisan angka dalam teks |
|2| `02-simbol/` | Tanda baca, mata uang, matematika, teknis, musikal, emoji — kelas karakter ketiga |
|3| `03-kata/` | Kepala kata mentah per bidang makna (domain) — TANPA padanan arti |
|4| `04-kalimat/` | Pola kalimat + contoh kalimat ASLI — TANPA terjemahan |

### FASE TERJEMAHAN & KEDALAMAN (05–07) — MENYUSUL, BELUM DIKERJAKAN
| # | Folder | Isi |
|---|---|---|
|5| `05-arti-dan-bukti/` | Padanan arti + jejak sumber (bench silang = alat uji) |
|6| `06-tata-bahasa/` | Label POS, ragam, partikel |
|7| `07-perluasan-frekuensi/` | Ekspansi urut frekuensi + coverage test lirik |

## Peta ke aset yang sudah ada (jangan didobel)
- Data entri terjemahan hidup (hasil KERJA LAMA) → `../bank-kata/<bahasa>/bank.json`
  — tetap dihormati, jadi milik fase `05` bila kelak disatukan; FASE BASIC
  berjalan TERPISAH dulu sesuai instruksi operator.
- Engine + bench → `../kamus-terjemahan/`
- Backend aksara → `../xx.py` — `00-huruf` mencatat KEPUTUSAN standarnya.

## Aturan kontribusi
1. Fase BASIC (00–04) = **MENTAH, tanpa terjemahan** — padanan Indonesia baru di05.
2. Data masuk folder fase yang sesuai; tanpa data mentah di akar.
3. Sumber + lisensi wajib (CC BY-SA = atribusi; tanpa lisensi = jangan disalin).
4. Perubahan besar dicatat bertanggal di README lapisan.
