# Kamus —5 Lapisan Urut (fondasi → perluasan)

Kerangka pembangunan kamus bahasa yang baik, urut dari fondasi. Semua kerja
kamus (bank kata, engine, bench) mengacu ke urutan ini.

> Prinsip: **jangan melompat ke lapisan atas sebelum lapisan bawah siap** —
> kepala kata yang salah membuat arti salah, arti tanpa bukti membuat kamus
> tak dipercaya, dst.

## Urutan & isinya

| # | Folder | Lapisan | Isi |
|---|---|---|---|
|1| `01-kepala-kata/` | **Fondasi** — kata apa saja yang layak masuk | Daftar lemma/kepala kata: Swadesh, daftar frekuensi, kandidat per bahasa |
|2| `02-arti-dan-bukti/` | Makna + bukti per entri | Padanan arti + jejak sumber (KBBI/PRPM/korpus) — kamus dipercaya karena kutipan |
|3| `03-ejaan-baku/` | Konsistensi tulis | Normalisasi ejaan baku KBBI (pensil, napas…), aturan konversi bentuk sumber→baku |
|4| `04-tata-bahasa/` | Kedalaman entri | Label POS (benda/kerja/sifat), ragam (formal/kolokial), contoh kalimat |
|5| `05-perluasan-frekuensi/` | Pertumbuhan bertahap | Ekspansi mengikuti urutan frekuensi (kata1001 > kata9001) |

## Peta ke aset yang sudah ada (jangan didobel)

- **Data entri hidup** → `../bank-kata/<bahasa>/bank.json` (kamus_dasar + frasa_umum + meta)
  → masuk lapisan **1** (kepala kata) & **2** (arti+bukti, lewat `sumber_dan_lisensi`)
- **Engine lookup** → `../kamus-terjemahan/` (terjemah_latin_id, tests, bench_kamus)
- **Bench silang akurasi** → `../kamus-terjemahan/bench_kamus.py` + laporan di `../hasil/`
- **Ejaan baku** → koreksi dari bench sudah di bank (pensil/napas) — aturan sistematisnya nanti di `03-ejaan-baku/`
- **Lapisan4 &5 BELUM ADA** — folder ini jadi tempatnya berkembang

## Aturan kontribusi
1. Data masuk lewat folder lapisan yang sesuai; jangan menaruh data mentah di akar.
2. Sumber + lisensi wajib tercatat (CC BY-SA = atribusi; tanpa lisensi = jangan disalin).
3. Setiap perubahan besar dicatat di `pelajaran`/README lapisan (format tanggal).
