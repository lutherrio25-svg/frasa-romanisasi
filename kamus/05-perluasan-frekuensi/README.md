# Lapisan 5 — Perluasan Frekuensi

**Pertanyaan: kata ke berapa yang ditambahkan berikutnya?** — STATUS: ✅ ALAT JALAN (2026-12-11).

## Isi
- `penilai_cakupan.py` — penilai cakupan bank `01-kata` terhadap teks nyata
  (lirik Genius cache bench + kalimat `02-kalimat`), sekalian menghasilkan
  **kandidat ekspansi** per bahasa. Tokenisasi per bahasa (pythainlp·fugashi·jieba·
  generik M*), filter skrip (ad-lib Latin di lirik ko/ja/ar dibuang), harakat Arab
  disamakan. Jalankan: `python penilai_cakupan.py [kode_bahasa]`
- `laporan-cakupan.md` — tabel cakupan 15 bahasa (token · cakup · T1/T2/T3 · hilang)
- `kandidat-<kode>.txt` — **kandidat perluasan**: kata paling sering di sampel yang
  belum ada di bank (maks 50/bahasa = **1 batch kecil**)

## Temuan cakupan (2026-12-11)
- **T1 (≤10.000 kata teratas) menutup 47–96% seluruh token lirik** — premis lapisan ini
  benar: ekspansi mengikuti frekuensi > mengejar jumlah.
- Cakupan total: ru/en 97% · ar/de 96-100% · fr/ms 96% · th 92% · vi 92% · tl 91% ·
  ja 89% · tr/hi 88-89% · zh 79% · ko 77% · (id/de 100% = sampel 02-kalimat, bias).
- Sisa kehilangan = ekor panjang + imbuhan (ko/zh terendah).

## Aturan
- Ekspansi per batch kecil + verifikasi (jangan tambah 500 kata sekaligus tanpa uji).
- Jalankan ulang `penilai_cakupan.py` setiap batch → angka cakupan jadi tolok ukur naik/turun.
