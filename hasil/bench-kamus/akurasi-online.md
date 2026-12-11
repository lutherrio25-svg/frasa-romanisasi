# Akurasi resolver ONLINE pada kunci jawaban — HASIL PARSIAL (2026-12-11)

Ukuran: kata kunci jawaban 03 dijawab resolver online (Wiktionary + MyMemory),
dibandingkan padanan benar (kecocokan token). Dihentikan di tengah jalan
(penghapusan arab + sebagian fetch kena rate-limit) — angka di bawah adalah
BATAS BAWAH yang jujur.

| Bahasa | diuji | tepat | akurasi |
|---|---|---|---|
| malay | 12 | 3 | 25% |
| chinese | 13 | 1 | 8% |
| thai | 15 | 1 | 7% |
| tagalog | 6 | 0 | 0% |
| japanese | 1 | 0 | 0% |
| korean | 1 | 0 | 0% |

**Kesimpulan: sumber online BERADA JAUH DI BAWAH ambang 80% — TIDAK layak
promosi ke bank SAH.** Keputusan arsitektur yang berlaku: hasil online hanya
kandidat/cached (PERLU VERIFIKASI). Namun efeknya nyata di bench kalimat
(0,323 -> 0,431) karena kata 'agak benar' lebih baik dari romanisasi mentah
untuk recall — berguna utk PENGGUNA, tidak untuk KEBENARAN bank.

Implikasi roadmap: 'lever promosi konsensus' TIDAK menghasilkan ribuan kata
seperti diperkirakan — pertumbuhan bank SAH tetap butuh jalur verifikasi
manusia (7.532 kata multi-sense di 03/verifikasi-*) atau sumber berkualitas
lebih tinggi.
