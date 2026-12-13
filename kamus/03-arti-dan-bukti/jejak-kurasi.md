# Jejak kurasi & pengisian bank (digabung 2026-12-13)

> Arsip proses pengisian bank dari berbagai jalur [glosa, kandidat tunggal,
> WordNet, kurasi asisten]. Sumber & ambang terukur tercatat di tiap bagian.

---
## kurasi-asisten-2026-12-13

# Jejak kurasi asisten (LLM) — 2026-12-13

> **Sumber: pengetahuan model asisten.** Makna kata = faktual [bukan
> karangan]; namun gaya/pilihan bisa jadi tidak cocok dgn preferensi
> penutur — **revisi penutur dipersilakan**. Aturan mutu: hanya kata
> berarti tunggal yang dipastikan; yang ambigu sengaja tidak dimasukkan.

| Bahasa | kata masuk |
|---|---|
| japanese | 23 |
| thai | 32 |
| korean | 42 |
| chinese | 29 |
| russian | 29 |
| **TOTAL** | **155** |

Frasa natural id<->en: 66 pasang [04/frasa-umum.json]

---
## kurasi-asisten-lengkap-2026-12-13

# Jejak kurasi asisten — ISI SEMUA LAPISAN [2026-12-13]

> Sumber: pengetahuan model asisten. Makna kata = faktual; revisi
> penutur dipersilakan. Hanya entri berkeyakinan tinggi yang dimasukkan.

- **01/vietnamese**: +20 kata
- **01/malay**: +9 kata
- **01/tagalog**: +16 kata
- **01/khmer**: +42 kata
- **01/lao**: +40 kata
- **01/burmese**: +35 kata
- **01/tetum**: +17 kata
- **01/english**: +136 kata
- **02/vietnamese.md**: +5 kalimat disusun
- **02/malay.md**: +5 kalimat disusun
- **02/tagalog.md**: +5 kalimat disusun
- **02/khmer.md**: +5 kalimat disusun
- **02/lao.md**: +5 kalimat disusun
- **02/burmese.md**: +5 kalimat disusun
- **02/tetum.md**: +5 kalimat disusun
- **02/english.md**: +5 kalimat disusun
- **04/frasa-umum.json**: +21 pasang frasa
- **05/kandidat-perluasan.md**: +16 kandidat perluasan
- **05/kandidat-perluasan.md**: +15 kandidat perluasan
- **05/kandidat-perluasan.md**: +15 kandidat perluasan
- **05/kandidat-perluasan.md**: +15 kandidat perluasan

**TOTAL kata 01: +315**

---
## kurasi-kosakata-2026-12-13

# Jejak kurasi kosakata (2026-12-13)

Pemicu: tes operator + sampel bench. Bukti: glosa Wiktionary per entri
[mis. ไป = 'to go; to depart' -> pergi; 工作 = 'to work' -> bekerja].
Kolom `terpilih` (gloss-sense) dikunci agar kandidat sampah tidak menang.

| Bahasa | Kata | Terpilih |
|---|---|---|
| chinese | 工作 | bekerja |
| japanese | 働く | bekerja |
| japanese | 図書館 | perpustakaan |
| japanese | 炊く | memasak |
| korean | 도서관 | perpustakaan |
| korean | 일하다 | bekerja |
| thai | ทำงาน | bekerja |
| thai | ที่ทำงาน | tempat kerja |
| thai | ไป | pergi |

---
## jejak-pengisian-glosa

# Jejak pengisian arti — GLOSA PERSIS (tier gloss-sense)

Bukti: glosa Wiktionary persis makna inti [sama dgn jalur bank SEA,
diuji 87-88%].

| Bahasa | kata baru |
|---|---|
| japanese | 1 |
| malay | 3 |
| vietnamese | 1 |

---
## wordnet-id-promosi

# Jejak promosi WordNet-ID ke bank (2026-12-11)

Sub-grup terukur >80% vs kunci (lihat hasil/bench-kamus/wordnet-id.md):
- malay: sinset dgn kata-ID tunggal — 87,6% (n=193)
- chinese: 1-sinset & 1-kata-ID — 88,5% (n=78)

| Bahasa | kata diisi | contoh |
|---|---|---|
| malay | 3810 | aaron → aaron; abad → abad; abang → abang; abdomen → abdomen |
| chinese | 2714 | 一千 → ribu; 一千年 → milenium; 一周 → minggu; 一大堆 → banyak |

---
## wordnet-pivot-ja-th

# Pivot sinset WordNet [ja/th] — ukur lalu promosi

| Bahasa | sub-grup | ditemukan | tepat | akurasi |
|---|---|---|---|---|
| japanese | satu-sinset-satu-ID | 501 | 374 | 0.747 |
| japanese | ada-ID-tunggal | 1728 | 1092 | 0.632 |

**japanese: 0 baris dipromosikan [kelas lolos: tidak ada]** — total kini 4774
| thai | satu-sinset-satu-ID | 8 | 7 | 0.875 |
| thai | ada-ID-tunggal | 99 | 75 | 0.758 |

**thai: 0 baris dipromosikan [kelas lolos: tidak ada]** — total kini 275

## Panen Swadesh SEA [2026-12-13]

Sumber: Appendix Swadesh Wiktionary [Austroasiatic/Kra-Dai/Sino-Tibetan,
CC BY-SA 4.0] dipasangkan per nomor konsep dgn Swadesh Indonesia [git
5970e73] + kurasi asisten. POS = kelas konsep. 06 tidak tersentuh [id].

- **01/khmer**: +122 baris Swadesh [199 konsep] · 04 pos +122 · 05 inventaris 9574
- **01/lao**: +0 baris Swadesh [0 konsep] · 04 pos +0 · 05 inventaris 2439
- **01/burmese**: +0 baris Swadesh [0 konsep] · 04 pos +0 · 05 inventaris 8560
