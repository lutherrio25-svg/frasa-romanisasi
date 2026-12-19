# Jejak kurasi & pengisian bank (digabung 2026-12-13)

> Arsip proses pengisian bank dari berbagai jalur [glosa, kandidat tunggal,
> WordNet, Kurasi Sumber Lain]. Sumber & ambang terukur tercatat di tiap bagian.

---
## Kurasi Sumber Lain-2026-12-13

# Jejak Kurasi Sumber Lain — 2026-12-13

> **Sumber: pengetahuan kurasi internal.** Makna kata = faktual [bukan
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
## Kurasi Sumber Lain-lengkap-2026-12-13

# Jejak Kurasi Sumber Lain — ISI SEMUA LAPISAN [2026-12-13]

> Sumber: pengetahuan kurasi internal. Makna kata = faktual; revisi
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

Bukti: glosa Wiktionary persis makna inti [sama dgn jalur bank 12 bahasa non-Latin,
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

## Panen Swadesh 12 bahasa non-Latin [2026-12-13]

Sumber: Appendix Swadesh Wiktionary [Austroasiatic/Kra-Dai/Sino-Tibetan,
CC BY-SA 4.0] dipasangkan per nomor konsep dgn Swadesh Indonesia [git
5970e73] + Kurasi Sumber Lain. POS = kelas konsep. 06 tidak tersentuh [id].

- **01/khmer**: +122 baris Swadesh [199 konsep] · 04 pos +122 · 05 inventaris 9574
- **01/lao**: +0 baris Swadesh [0 konsep] · 04 pos +0 · 05 inventaris 2439
- **01/burmese**: +0 baris Swadesh [0 konsep] · 04 pos +0 · 05 inventaris 8560

## Panen kamus luar -> 5 lapisan [2026-12-13]

Sumber luar: OMW 1.4 [CC BY 4.0] · English WordNet · CC-CEDICT [CC BY-SA 4.0].
Promosi 01 = subset 1-sinset x 1-arti Indonesia, DIUKUR vs bank [ambang >80%].
02 tidak tersentuh [sumber kamus tak memuat kalimat ber-ID — jujur].

- **japanese** [OMW 1.4 + hub ind]: pasangan 200415 · subset-1x1 12002 [akurasi overlap 65.7%] · promosi +0 · inventaris 338251
  - POS gap-fill japanese: +0 rekaman OMW
- **chinese** [OMW 1.4 + hub ind]: pasangan 57253 · subset-1x1 7286 [akurasi overlap 99.6%] · promosi +4492 · inventaris 479777
  - POS gap-fill chinese: +0 rekaman OMW
- **thai** [OMW 1.4 + hub ind]: pasangan 68608 · subset-1x1 11561 [akurasi overlap 53.3%] · promosi +0 · inventaris 106739
  - POS gap-fill thai: +72458 rekaman OMW
- **malay** [OMW 1.4 + hub ind]: pasangan 189605 · subset-1x1 4294 [akurasi overlap 99.5%] · promosi +3475 · inventaris 59361
  - POS gap-fill malay: +0 rekaman OMW
- **english** [WordNet]: POS +108657; pasangan 0 [format sinset hub tak cocok — dicatat]
  - POS gap-fill english: +108657 rekaman WordNet
- **chinese + CEDICT**: +0 kandidat [cedict x peta EN->ID]

### Cakupan sumber luar per bahasa [jujur]

Tercakup langsung: ja · zh · th · ms · en [OMW/WordNet/CEDICT].
TIDAK tersentuh sumber luar: ko · ru · vi · tl · km · lo · my · tet · id —
data mereka tetap dari Wiktionary/kaikki · Swadesh · Tatoeba · Kurasi Sumber Lain
[sudah terpanen; OMW tak memuat bahasa ini].

## Panen kamus luar -> 5 lapisan [2026-12-13]

Sumber luar: OMW 1.4 [CC BY 4.0] · English WordNet · CC-CEDICT [CC BY-SA 4.0].
Promosi 01 = subset 1-sinset x 1-arti Indonesia, DIUKUR vs bank [ambang >80%].
02 tidak tersentuh [sumber kamus tak memuat kalimat ber-ID — jujur].

- **japanese** [OMW 1.4 + hub ind]: pasangan 200415 · subset-1x1 12002 [akurasi overlap 65.7%] · promosi +0 · inventaris 338251
  - POS gap-fill japanese: +0 rekaman OMW
- **chinese** [OMW 1.4 + hub ind]: pasangan 57253 · subset-1x1 7286 [akurasi overlap 99.8%] · promosi +0 · inventaris 479777
  - POS gap-fill chinese: +0 rekaman OMW
- **thai** [OMW 1.4 + hub ind]: pasangan 68608 · subset-1x1 11561 [akurasi overlap 53.3%] · promosi +0 · inventaris 106739
  - POS gap-fill thai: +0 rekaman OMW
- **malay** [OMW 1.4 + hub ind]: pasangan 189605 · subset-1x1 4294 [akurasi overlap 99.9%] · promosi +0 · inventaris 59361
  - POS gap-fill malay: +0 rekaman OMW
- **english** [WordNet 3.0 + hub ind]: pasangan 14207 · subset-1x1 1165 [akurasi overlap 63.0%] · promosi +0 · inventaris 302759
  - POS gap-fill english: +0 rekaman WordNet
- **chinese + CEDICT**: +0 kandidat [cedict x peta EN->ID]

### Cakupan sumber luar per bahasa [jujur]

Tercakup langsung: ja · zh · th · ms · en [OMW/WordNet/CEDICT].
TIDAK tersentuh sumber luar: ko · ru · vi · tl · km · lo · my · tet · id —
data mereka tetap dari Wiktionary/kaikki · Swadesh · Tatoeba · Kurasi Sumber Lain
[sudah terpanen; OMW tak memuat bahasa ini].

## Panen kamus luar -> 5 lapisan [2026-12-13]

Sumber luar: OMW 1.4 [CC BY 4.0] · English WordNet · CC-CEDICT [CC BY-SA 4.0].
Promosi 01 = subset 1-sinset x 1-arti Indonesia, DIUKUR vs bank [ambang >80%].
02 tidak tersentuh [sumber kamus tak memuat kalimat ber-ID — jujur].

- **japanese** [OMW 1.4 + hub ind]: pasangan 200415 · subset-1x1 12002 [akurasi overlap 65.7%] · promosi +0 · inventaris 338251
  - POS gap-fill japanese: +0 rekaman OMW
- **chinese** [OMW 1.4 + hub ind]: pasangan 57253 · subset-1x1 7286 [akurasi overlap 99.8%] · promosi +0 · inventaris 479777
  - POS gap-fill chinese: +0 rekaman OMW
- **thai** [OMW 1.4 + hub ind]: pasangan 68608 · subset-1x1 11561 [akurasi overlap 53.3%] · promosi +0 · inventaris 106739
  - POS gap-fill thai: +0 rekaman OMW
- **malay** [OMW 1.4 + hub ind]: pasangan 189605 · subset-1x1 4294 [akurasi overlap 99.9%] · promosi +0 · inventaris 59361
  - POS gap-fill malay: +0 rekaman OMW
- **english** [WordNet 3.0 + hub ind]: pasangan 14207 · subset-1x1 1165 [akurasi overlap 63.0%] · promosi +0 · inventaris 302759
  - POS gap-fill english: +0 rekaman WordNet
- **chinese + CEDICT**: +0 kandidat [cedict x peta EN->ID]

### Cakupan sumber luar per bahasa [jujur]

Tercakup langsung: ja · zh · th · ms · en [OMW/WordNet/CEDICT].
TIDAK tersentuh sumber luar: ko · ru · vi · tl · km · lo · my · tet · id —
data mereka tetap dari Wiktionary/kaikki · Swadesh · Tatoeba · Kurasi Sumber Lain
[sudah terpanen; OMW tak memuat bahasa ini].

## Panen kamus luar -> 5 lapisan [2026-12-13]

Sumber luar: OMW 1.4 [CC BY 4.0] · English WordNet · CC-CEDICT [CC BY-SA 4.0].
Promosi 01 = subset 1-sinset x 1-arti Indonesia, DIUKUR vs bank [ambang >80%].
02 tidak tersentuh [sumber kamus tak memuat kalimat ber-ID — jujur].

- **japanese** [OMW 1.4 + hub ind]: pasangan 200415 · subset-1x1 12002 [akurasi overlap 65.7%] · promosi +0 · inventaris 338251
  - POS gap-fill japanese: +0 rekaman OMW
- **chinese** [OMW 1.4 + hub ind]: pasangan 57253 · subset-1x1 7286 [akurasi overlap 99.8%] · promosi +0 · inventaris 479777
  - POS gap-fill chinese: +0 rekaman OMW
- **thai** [OMW 1.4 + hub ind]: pasangan 68608 · subset-1x1 11561 [akurasi overlap 53.3%] · promosi +0 · inventaris 106739
  - POS gap-fill thai: +0 rekaman OMW
- **malay** [OMW 1.4 + hub ind]: pasangan 189605 · subset-1x1 4294 [akurasi overlap 99.9%] · promosi +0 · inventaris 59361
  - POS gap-fill malay: +0 rekaman OMW
- **english** [WordNet 3.0 + hub ind]: pasangan 14207 · subset-1x1 1165 [akurasi overlap 63.0%] · promosi +0 · inventaris 302759
  - POS gap-fill english: +0 rekaman WordNet
- **chinese + CEDICT**: +29529 kandidat [cedict x peta EN->ID]

### Cakupan sumber luar per bahasa [jujur]

Tercakup langsung: ja · zh · th · ms · en [OMW/WordNet/CEDICT].
TIDAK tersentuh sumber luar: ko · ru · vi · tl · km · lo · my · tet · id —
data mereka tetap dari Wiktionary/kaikki · Swadesh · Tatoeba · Kurasi Sumber Lain
[sudah terpanen; OMW tak memuat bahasa ini].


## Kurasi Sumber Lain — bahasa berskala kecil [2026-12-14]

Sumber: **Kurasi Sumber Lain** [bukan verifikasi penutur; revisi penutur
dipersilakan]. Sasaran: kata frekuen tet/lo/my/km yang belum berarti bank
[audit `kamus/celah-lapisan.md`]. Aturan intake: HANYA makna tunggal +
yakin tinggi — ambiguitas digugurkan. 39 baris masuk [tet +20 · lo +6 ·
my +10 · km +3]; 170 kandidat lain DILEWATI karena sudah ada [idempoten].

Contoh: tet `loron`=hari · `fó`=memberi · lo `ນ້ຳ`=air · `ໄຟ`=api ·
my `ရေ`=air · `ကြောင်`=kucing · km `ភ្លើង`=api · `ផ្ទះ`=rumah.
Builder: `laboratorium/bangun/bangun_kurasi_lanjut.py` [idempoten,
rom mesin, Frek = peringkat inventaris atau sentinel 999999].


## Kurasi Sumber Lain — gelombang 2 [semua bahasa × semua lapis, 2026-12-14]

01 kata: +34 baris netto [th/tl/en/vi/ms/ja/zh/ko/ru/tet — makna tunggal
yakin; sebagian besar kandidat dilewati sudah-ada] · 02 kalimat: +20 baris
[2/bahasa utama + 1 utk my/km/lo — S-P-O sederhana benar, kolom sumber
memuat arti Indonesia] · 04 label: +8 nama/toponim [sebagian besar sudah
ada dari panen kaikki]. Builder: bangun_kurasi_gelombang2.py [idempoten].


## Verifikasi Kurasi Sumber Lain — sampel tier-1 [2026-12-14]

Sampel kandidat TUNGGAL frekuen-tertinggi per bahasa [15/bahasa] dinilai
dari pengetahuan: 68 TERVERIFIKASI [diberi koreksi arti] · 13 KARANTINA
['SALAH-JANGAN-PROMOSI'].

**Temuan besar: kandidat TUNGGAL sering keliru** [en hampir separuh sampel
salah: 'made'->'belatung' dkk; tl/vi juga parah] — kandidat tunggal terlihat
pasti padahal bisa beracun. Inilah bukti empiris kenapa gerbang >80% wajib
dan mengapa 'kandidat' tidak boleh naik hanya karena satu-satunya.

Kualitas per bahasa: tet/th/lo/ms bagus · my/km lumayan [pinjaman tepat] ·
zh/ko campur · en/tl/vi banyak salah · id/ru didominasi entri afiks [sah
tapi bernilai rendah]. Builder: bangun_verifikasi_kurasi.py [idempoten].


## Kurasi tier-1 gelombang 1 [tl · th · en · km — 2026-12-14]

Menyasar kata FREKUEN bolong [cakupan tier-1 tl 5% · th 6% · en 8% · km 8%]:
+60 baris [tl +12 · th +25 · en +15 · km +8; 27 dilewati sudah-ada —
pengetahuan ternyata banyak tumpang-tindih dgn isi lama].

Isi: kata fungsi & umum yang paling sering dibutuhkan penerjemah
[tl: 'lang'=hanya · 'kapag'=ketika · 'bakit'=kenapa · 'sino'=siapa]
[th: 'จะ'=akan · 'เพราะ' · 'จึง'=maka · 'ปัญหา'=masalah]
[en: 'or'=atau · 'can'=bisa · 'from'=dari · 'there'=sana]
[km: ស្រី=perempuan · ប្រុស=laki-laki · លឿន=cepat · វេជ្ជបណ្ឌិត=dokter].

Temuan pelengkap: gap km tercemar kata Indonesia [artefak inventaris korpus]
— hanya kata aksara Khmer yang dikurasi; antrean kandidat tier-1 banyak
salah ['the'->'dahulu'] sehingga tak dipakai sbg sumber arti.
Builder: bangun_kurasi_tier1.py [idempoten].


## Kurasi tier-1 gelombang 2 [vi · my · zh · en — 2026-12-14]

+45 baris [zh +22 · en +15 · vi +4 · my +4; 35 dilewati sudah-ada].
Isi: zh kata fungsi inti [从=dari · 能=bisa · 没有=tidak ada · 问题=masalah ·
时候=waktu] · en [of=dari · now=sekarang · than=daripada · never=tidak
pernah · posessif my/your/our/their] · vi kata mandiri [nhiệt=panas ·
huyện=kecamatan · cầu=jembatan] · my aksara Burma [အခု=sekarang ·
မနက်ဖြန်=besok · ဆံပင်=rambut].

Temuan gap per bahasa: vi didominasi SUKU KATA TERPISAH [morfen terikat
hasil tokenisasi korpus] — bukan sasaran kurasi; my & km gap tercemar
kata Indonesia [artefak inventaris]; zh/en gap = kata fungsi inti yang
justru paling dibutuhkan. Builder: bangun_kurasi_tier1b.py.


## Kurasi tier-1 gelombang C [tl · th · km · vi · zh · en — 2026-12-14]

+73 baris [th +29 · tl +22 · km +14 · zh +7 · en +1 · vi +0; 53 dilewati
sudah-ada — konvergensi pengetahuan vs bank makin tinggi, sisa gap makin
teknis]. Isi: th kata fungsi+umum tier-2 [สำหรับ=untuk · กฎหมาย=hukum ·
พัฒนา=mengembangkan] · tl [upang=untuk · pagkatapos=setelah · sarili=
sendiri] · km kata kerja inti [រៀន=belajar · ជួយ=membantu · បើក=membuka] ·
zh kata kerja [说/听/读/写/买/卖] · en [tell/ask/help/use] · vi ternyata
SUDAH PENUH di area mandiri [0 baru — sisa gap = morfen terikat].

bank 138.225 -> 138.298. Builder: bangun_kurasi_tier1c.py [idempoten].


## Kurasi tier-1 gelombang D [ko · ms — 2026-12-14, permintaan khusus]

+38 baris [ms +37 kognat Melayu-Indonesia [nak=mau · dah=sudah · nampak=
tampak] · ko +1; 32 ko dilewati sudah-ada — bank ko sudah kaya di area
pengetahuanku]. Gap ko ternyata = morfen korpus [는/을/하 hasil tokenisasi]
seperti vi/km — bukan sasaran kurasi kata. bank 138.298 -> 138.336.
Builder: bangun_kurasi_tier1d.py.

---
## Kurasi gelombang F [ja · ru · th · tl · km · en — 2026-12-15]

+1.248 baris ke 07 [ja +442 · ru +341 · en +127 · km +116 · tl +114 · th +108;
0 dilewati-sudah-ada di builder, idempoten: run kedua = 0 baris].

Sumber & ambang [semua diverifikasi satu per satu, >80% keyakinan]:
- **ja/ru** = antrian `hasil/miss07-*.json` + `review-*.json` yang belum ada
  di 07, diurut frekuen tertinggi; glosa wiktionary = bukti makna, kolom
  `kand` mesin sering keliru [made->belatung, kay->markus] jadi tidak jadi
  satu-satunya dasar. Bentuk infleksi Rusia diambil hanya bila lemma & artinya
  tunggal dan jelas [читал=membaca · году=tahun]; yang multi-sense
  [пор · курса · судов] DILEWATI.
- **th/tl/km/en** = `03-arti-dan-bukti/mesin/padanan-kandidat-*` top-10k yang
  punya glosa & bukan SALAH-JANGAN-PROMOSI; kandidat tunggal tanpa glosa tidak
  dipakai [the->dahulu contoh yang digugurkan].

Cakupan top-10k [ukur identik sebelum/sesudah, `inventaris 05` urut file ∩ 07]:
ja 53,5% -> 57,9% · ru 41,3% -> 44,7% · en 8,7% -> 10,0% · th 5,9% -> 7,0% ·
km 5,5% -> 6,7% · tl 5,2% -> 6,3% [bahasa lain tidak berubah].

bank 07: 137.991 -> 139.239 baris. Builder: `bangun_kurasi_gelombang_f.py`
[idempoten, rom = romanisasi_baris, frek = inventaris 05].
Gerbang: `dedupe_07 -> bangun_01_semua -> bangun_05_dari_01 ->
bangun_turunan_01` · `alat/uji_tahap7.py` SEMUA HIJAU · `alat/uji_e2e.py` exit 0.

---
## Kurasi gelombang G [ja · ru · th · tl · km · en — 2026-12-15]

+1.037 baris ke 07 [ja +153 · ru +145 · km +222 · tl +180 · th +158 · en +179;
0 dilewati-sudah-ada di builder, idempoten: run kedua = 0 baris].

Sumber & ambang [semua diverifikasi satu per satu, >80% keyakinan, MAKNA TUNGGAL]:
- **ja/ru** = `hasil/review-japanese.json` + `hasil/review-russian.json` entri
  BERGLOSA yang belum ada di 07, diurut frekuen tertinggi; glosa wiktionary =
  bukti makna, kolom `kand` mesin tidak dipakai sendirian. Bentuk infleksi
  [genitive plural of · comparative degree of · short feminine of] dan
  patronimik/proper-plural DILEWATI; entri multi-sense [semicolon] dilewati.
- **th/tl/km/en** = `hasil/g-kandidat-*.tsv` top-10k yang punya glosa,
  glosa tunggal tanpa `;` [yang multi-sense · dated spelling · abstract noun of
  · alternative spelling of DILEWATI]. Kandidat mesin `kand` sering keliru
  [th ดังกล่าว->tersebut benar, tapi km ម្ហូប->makanan pun dipakai glosa,
  bukan kand] — arti selalu diturunkan dari glosa.

Cakupan top-10k [inventaris 05 urut file ∩ 07, ukur identik sesudah]:
ja 59,5% · ru 46,1% · en 10,0% · th 7,0% · km 7,6% · tl 6,3%.
[Delta vs laporan gelombang F: ja 57,9->59,5 · ru 44,7->46,1 · km 6,7->7,6;
th/tl/en naik di bawah 0,1 poin [enti baru mayoritas di luar top-10k —
th 7,0 · tl 6,3 · en 10,0 pada pembulatan 1 desimal].]

bank 07: 139.239 -> 140.276 baris. Builder: `bangun_kurasi_gelombang_g.py`
[idempoten, rom = romanisasi_baris, frek = inventaris 05, pola gelombang_f].
Gerbang: `dedupe_07 -> bangun_01_semua -> bangun_05_dari_01 ->
bangun_turunan_01` · `alat/uji_tahap7.py` SEMUA HIJAU · `alat/uji_e2e.py` exit 0.

---
## Kurasi gelombang H [ru · en · th · tl · km — 2026-12-15]

+808 baris ke 07 [ru +151 · en +143 · th +180 · tl +127 · km +207; 12
dilewati-sudah-ada di builder, idempoten: run kedua = 0 baris].

Sumber & ambang [semua diverifikasi satu per satu, >80% keyakinan, MAKNA TUNGGAL]:
- **ru/en/th/tl/km** = gabungan `hasil/g-kandidat-{english,khmer,russian,
  tagalog,thai}.tsv` + `hasil/review-{japanese,russian}.json` + `kamus/
  03-arti-dan-bukti/mesin/padanan-kandidat-{russian,english,thai,tagalog,
  khmer}-*.jsonl` — kandidat BERGLOSA, top-10k frekuensi, yang belum ada di 07.
  Glosa = bukti makna; kolom `kand` mesin TIDAK dipakai untuk menurunkan arti.
- DILEWATI: glosa multi-sense [pakai ";"], infleksi [inflection of · plural of ·
  comparative/superlative degree of · aspect of · past indicative], patronimik
  & bentuk afiks [-ерство, -ский], bentuk ejaan/varian [nonstandard spelling ·
  ellipsis of · short for], nama huruf & kode morse, entri ragu.
- Contoh: ru забастовка=mogok kerja · себестоимость=harga pokok ·
  генпрокуратура=kejaksaan agung; en periodic table=tabel periodik ·
  stem cell=sel punca · Greece=Yunani; th สาธารณสุข=kesehatan masyarakat ·
  ศาลฎีกา=Mahkamah Agung · นักเตะ=pemain sepak bola; tl talambuhay=biografi ·
  amihan=angin timur laut; km ទូទឹកកក=kulkas · សណ្ដែកបណ្ដុះ=toge ·
  អន្ទង់=belut.

Cakupan top-10k [inventaris 05 urut file ∩ 07, nkey, ukur sesudah]:
ru 46,1% · ja 59,5% · en 10,9% · th 8,8% · tl 7,5% · km 8,6%.
[Delta vs laporan gelombang G: th 7,0->8,8 · tl 6,3->7,5 · km 7,6->8,6 ·
en 10,0->10,9 · ru 46,1 tidak berubah · ja 59,5 tidak berubah.]

bank 07: 140.276 -> 141.084 baris. Builder: `bangun_kurasi_gelombang_h.py`
[idempoten, rom = romanisasi_baris, frek = inventaris 05, pola gelombang_g].
Gerbang: `dedupe_07 -> bangun_01_semua -> bangun_05_dari_01 ->
bangun_turunan_01` · `alat/uji_tahap7.py` SEMUA HIJAU · `alat/uji_e2e.py` exit 0.
