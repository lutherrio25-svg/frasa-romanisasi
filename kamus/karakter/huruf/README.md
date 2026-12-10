# Karakter · Huruf (fondasi paling dasar)

**Pertanyaan: huruf/aksara apa yang dipakai, dan bagaimana bentuk tulis yang benar?**

Urutan kamus dimulai DI SINI — tidak ada kata tanpa huruf.

## Isi
- **Inventaris huruf/aksara per bahasa**: Latin (A–Z + diakritik), Hanzi,
  Kana/Kanji, Hangul, Cyrillic, Devanagari, Arab, Thai, Myanmar, Khmer, Lao.
- **Normalisasi bentuk tulis**: NFKC, tradisional↔sederhana (zh), diakritik
  vietnam, ligatur — rapikan SEBELUM masuk lapisan1 (kata).
- **Standar romanisasi sebagai "ejaan baku" aksara** (dipindah dari lapisan
  ejaan-baku lama): Hepburn (ja), Revised Romanization (ko), pinyin tanpa
  nada (zh), ISO233/ALA-LC (ar, hi), RTGS (th).
- **Ejaan baku sisi Indonesia (KBBI)**: `pensel→pensil`, `nafas→napas` —
  diterapkan di lapisan3 saat menyimpan arti (menyusul) (contoh koreksi bench
  2026-12-10 di `../bank-kata/ms/bank.json`).

## Aturan
- Setiap bahasa yang masuk wajib punya keputusan "huruf + normalisasi +
  standar romanisasi" dulu, baru boleh kumpul kata (lapisan1).
- Romanisasi aksara = urusan backend di `../xx.py` (frasa); lapisan ini
  mencatat KEPUTUSAN standarnya (yang dipakai + mengapa), bukan mengulang kode.

## Isi folder (inventaris dunia — selesai2026-12-10)
| Kelompok | File |
|---|---|
| Latin (universal + per bahasa kita) | [`latin/huruf-universal.md`](latin/huruf-universal.md) · [`latin/dunia-latinal.md`](latin/dunia-latinal.md) |
| Non-Latin | [`non-latin/asia.md`](non-latin/asia.md) · [`non-latin/dunia-lainnya.md`](non-latin/dunia-lainnya.md) · rekap+indeks di [`non-latin/README.md`](non-latin/README.md) |

**Rekap dunia (angka = isi file, anti-dobel)**: Latin = **53 kelompok** bahasa/negara per5 kawasan · non-Latin = **59 aksara unik** per7 tipologi → **total60 aksara unik terdokumentasi** (dari ±160+ aksara Unicode — inventaris mencakup yang utama; aturan hitung: Jepang/Tibet/Arab dihitung1×, reklasifikasi tipologis dicatat).

## Batas kelas (WAJIB dibaca sebelum isikarakter/simbol)
Banyak karakter berbatasan huruf↔simbol↔angka (`₫` vs `đ`, `&`, `µ`, `Ⅰ`, `Rp`…) —
aturan arbiter + daftar jebakan: [`batas-kelas-karakter.md`](../batas-kelas-karakter.md).

## Status
- Latin (ms/tl/tet/vi/tr): beres — alfabet Latin + normalisasi KBBI.
- Non-Latin (ja/ko/zh/hi/ar/th/my/km/lo/ru): standar sudah terpasang di
  backend frasa masing-masing (Hepburn/RR/pinyin/ISO233/RTGS/…) — dicatat
  di sini saat babak non-Latin dimulai.
