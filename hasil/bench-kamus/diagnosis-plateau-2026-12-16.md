# Diagnosis Plateau Bench Kamus — 2026-12-16

- Bench: `TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py` (target=id, 834 pasangan)
- TOTAL bench: recall 0.403 · prec 0.395 · bigram 0.109 · cocok-persis 14
- Target paritas Google: ≥0,641 recall / 0,635 prec → selisih **+0,238 / +0,240**
- Catatan pelaksanaan: bench dijalankan 1× pada sesi ini tetapi melewati batas timeout 600 detik sebelum menulis log; klasifikasi di bawah dibaca sepenuhnya dari output bench sendiri (`hasil/bench-kamus/uji-terjemahan.log`, TOTAL identik dengan angka bench di konteks). Tidak ada kode/data yang diubah.

## (a) Kelas kegagalan

Klasifikasi eksklusif per kalimat (pohon keputusan dari output bench, tokenisasi identik dengan bench):

1. **tokenisasi** — gabungan karakter mesin == manusia tapi jumlah token berbeda (spasi/segmentasi salah).
2. **urutan** — multiset kata identik (recall=prec=1) tapi bigram berbeda.
3. **frasa** — recall ≥0,5 DAN prec ≥0,5 tapi bigram <0,5 (kata benar, penataan/kolokasi salah).
4. **kosakata hilang** — ada kata rujukan yang hilang di mesin dan mesin tidak mengeluarkan kata asing (prec ≥ recall / extra=0).
5. **arti salah** — sisa: substitusi kata (extra > 0) → makna meleset.

| Kelas kegagalan | Jumlah | % kontribusi |
|---|---:|---:|
| kosakata hilang | 366 | 43.9% |
| arti salah | 227 | 27.2% |
| frasa | 220 | 26.4% |
| tokenisasi | 12 | 1.4% |
| urutan | 9 | 1.1% |
| **Total** | **834** | **100%** |

Distribusi per bahasa (kelas dominan): th, zh, ja, ko, ms, ru → kosakata hilang; vi → arti salah (54); tl → frasa (49).

## (b) Top-3 prioritas perbaikan

1. **Kosakata hilang (43,9% / 366 kalimat)** — tutup lubang recall: kata sumber yang lolos tak terjemah + entri bank kata yang tak ketemu saat lookup; ini penyumbang tunggal terbesar ke selisih 0,238 menuju target 0,641.
2. **Arti salah (27,2% / 227 kalimat)** — perbaiki pemilihan arti/konteks kata multi-arti (terutama vi 54, th 43, zh 37) supaya precision naik ke 0,635.
3. **Frasa (26,4% / 220 kalimat)** — padanan frasa & kolokasi: kata benar tapi bigram 0,109; perkuas frasa 78.728 untuk menaikkan urutan/kolokasi sekaligus mendorong bigram.

(Urutan 1,1% dan tokenisasi 1,4% menyumbang <3% — bukan prioritas.)

## (c) 3 bahasa dengan skor terendah (recall)

| # | Bahasa | n | recall | prec | bigram | cocok-persis |
|---|---|---:|---:|---:|---:|---:|
| 1 | ms | 109 | 0.190 | 0.180 | 0.060 | 0 |
| 2 | ko | 105 | 0.396 | 0.436 | 0.134 | 0 |
| 3 | zh | 102 | 0.405 | 0.360 | 0.101 | 0 |

Referensi: 10 contoh skor terendah di log semuanya bahasa th (recall 0,00), mis. `นี่คือเพื่อนของดิฉัน` → mesin `ni adalah teman saya` vs manusia `Ini temanku.` — pola kosakata hilang (kata kerja/copula & kata ganti tak ter-lookup) plus pengulangan output.
