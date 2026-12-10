# Kamus —5 Lapisan Urut (fondasi → perluasan)

> Urutan: **00-huruf →01-kepala-kata →02-arti-dan-bukti →03-tata-bahasa
> →04-perluasan-frekuensi**. (Ejaan baku menyatu di lapisan00.)
>
> Prinsip: jangan melompat ke lapisan atas sebelum lapisan bawah siap.

| # | Folder | Lapisan | Isi |
|---|---|---|---|
|0| `00-huruf/` | **Fondasi paling dasar** | Inventaris huruf/aksara + normalisasi + standar romanisasi + ejaan baku KBBI — terbagi `latin/` & `non-latin/` |
|1| `01-kepala-kata/` | Kata apa yang layak masuk | Daftar lemma (kata mentah dulu, tanpa translasi) |
|2| `02-arti-dan-bukti/` | Makna + bukti | Padanan arti + jejak sumber (bench silang = alat uji) |
|3| `03-tata-bahasa/` | Kedalaman entri | Label POS, ragam, contoh kalimat |
|4| `04-perluasan-frekuensi/` | Pertumbuhan bertahap | Ekspansi urut frekuensi + coverage test lirik |

## Peta ke aset yang sudah ada (jangan didobel)
- Data entri hidup → `../bank-kata/<bahasa>/bank.json` (lapisan1+2)
- Engine + bench → `../kamus-terjemahan/` (terjemah_latin_id, bench_kamus.py)
- Backend aksara (romanisasi) → `../xx.py` per bahasa — lapisan0 mencatat
  KEPUTUSAN standarnya, bukan mengulang kode
- Lapisan3 &4 (tata bahasa, frekuensi) BELUM ADA — tempatnya berkembang

## Aturan kontribusi
1. Data masuk di folder lapisan yang sesuai; tanpa data mentah di akar.
2. Sumber + lisensi wajib (CC BY-SA = atribusi; tanpa lisensi = jangan disalin).
3. Perubahan besar dicatat bertanggal di README lapisan.
