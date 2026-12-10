# Lapisan4 — Perluasan Frekuensi

**Pertanyaan: kata ke berapa yang ditambahkan berikutnya?** — STATUS: BELUM DIKERJAKAN.

## Rencana isi
- Urutan ekspansi mengikuti FREKUENSI pemakaian (Zipf): cakupan teks
  tumbuh paling cepat di1000 kata teratas — bukan mengejar jumlah.
- Skrip penilaian: berapa % teks lirik tercakup oleh bank sekarang
  (coverage test) → daftar kandidat kata berikutnya yang paling sering muncul
  di korpus lirik tapi belum ada di bank.

## Aturan
- Ekspansi per batch kecil + verifikasi (jangan tambah500 kata sekaligus
  tanpa uji).
