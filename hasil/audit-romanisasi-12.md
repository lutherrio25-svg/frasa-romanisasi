# Audit #12 — Romanisasi 13 Skrip (romanize()) · 2026-12-19

Metode: 20 kata contoh per skrip diambil deterministik (stride) dari `kamus/07-terverifikasi/<bhs>-*.md`
(kolom Kata diuji terhadap kolom Romanisasi acuan). Fungsi: `mesin.romanize(kata, kode)` =
`romanisasi_baris()` → `mesin/romanisasi.py::_romanize_local`; `FRASA_DATA` = root repo.

Kriteria "terromanisasi benar": (a) keluaran bukan kosong, (b) bukan `?`, (c) tidak identik dengan
skrip asal — (c) hanya berlaku untuk 8 skrip non-Latin (ja ko zh ru th km lo my). vi & tet memakai
aksara Latin (vi = Latin berdiakritik), jadi keluaran identik = benar, sesuai desain
"Bahasa Latin lolos utuh [diakritik dijaga]". Kolom cocok-ref = persis kolom Romanisasi 07
(setelah normalisasi huruf kecil/spasi/diakritik).

| Skrip | % benar | lolos | cocok-ref | kosong | tanda-tanya | identik-skrip | Contoh (kata → romanize()) |
|---|---|---|---|---|---|---|---|
| ja | 100% | 20/20 | 7/20 | 0 | 0 | 0 | （生まれつきの）あざ→umaretsuki no aza; まだ→mada; オペレーティングシステム→o pe re tin gu shi sutemu |
| ko | 100% | 20/20 | 19/20 | 0 | 0 | 0 | -로도 알려진→- rodo alryeojin; 고마→goma; 극단→geukdan |
| zh | 100% | 20/20 | 14/20 | 0 | 0 | 0 | 1海里单位→1hai li dan wei; 二五→er wu; 信用→xin yong |
| ru | 100% | 20/20 | 20/20 | 0 | 0 | 0 | -граф→-graf; белоруссии→belorussii; взмолиться→vzmolit’sya |
| th | 100% | 20/20 | 20/20 | 0 | 0 | 0 | กู→ku; กองเรือ→kongruea; คืนดี→khuendi |
| vi | 0% | 20/20 | 20/20 | 0 | 0 | 20 | -pedia→-pedia; bảo hiểm sức khỏe→bảo hiểm sức khỏe; cá chim trắng→cá chim trắng |
| km | 100% | 20/20 | 20/20 | 0 | 0 | 0 | កក់→kka; កម្មន្តសាល→kmmntsal; ការជក់បារី→karchkabarei |
| lo | 100% | 20/20 | 18/20 | 0 | 0 | 0 | ກູ→ku; ການກໍ່ສ້າງ→kanoksang; ຄົນຄົວກິນ→khonkhokin |
| my | 100% | 20/20 | 20/20 | 0 | 0 | 0 | -မကြီး→-makri; ကိုးဆယ်→ko chay; ခရီးသည်→khari sany |
| tet | 100% | 20/20 | 20/20 | 0 | 0 | 0 | -aman→-aman; antipátika→antipátika; barbeiru→barbeiru |
| en | 100% | 20/20 | 20/20 | 0 | 0 | 0 | 'ooman→'ooman; articulacy→articulacy; boober→boober |
| id | 100% | 20/20 | 20/20 | 0 | 0 | 0 | aa→aa; babe→babe; bersimbah→bersimbah |
| ms | 100% | 20/20 | 20/20 | 0 | 0 | 0 | -kau→-kau; awak→awak; berkahwin→berkahwin |

Catatan vi/tet: 20/20 lolos bila kriteria (c) tidak diterapkan (skrip Latin); 0/20 bila (c)
dipaksakan (keluaran identik masukan — memang disengaja). Total 260 kata uji: 0 keluaran kosong,
0 tanda tanya, 0 kegagalan fungsi.

## Anomali
1. **vi & tet bukan skrip non-Latin.** Kriteria "tidak identik dengan skrip asal" tidak berlaku;
   `romanize()` melewatkan utuh (diakritik vi dijaga) — 20/20 cocok dengan ref 07. Angka 0% vi
   (dan tet di bawah kriteria ketat) murni akibat kriteria, bukan cacat fungsi.
2. **ja: gaya spasi berbeda dari ref 07** (cocok-ref 7/20): kanji→kana per token memberi spasi per
   kata kana (`オペレーティングシステム→o pe re tin gu shi sutemu`) vs gaya Hepburn menyatu di 07.
3. **zh: digit menempel ke pinyin** (`1海里单位→1hai li dan wei`); cocok-ref 14/20 (varian spasi).
4. **ko 19/20 & lo 18/20 cocok-ref** — selisih varian ejaan romanisasi (mis. `고마→goma`), bukan
   kegagalan fungsi.
5. **Anomali impor (di luar zona perbaikan):** `romanisasi_baris()` mengimpor `frasa.romanisasi` /
   `romanisasi`; wheel menamai paket `frasa` (top_level.txt) sedangkan repo memakai folder `mesin`.
   Impor `mesin` polos → ImportError → `except: return teks` = SEMUA romanisasi jadi identik
   (silent no-op; terdeteksi di smoke test awal). Audit dijalankan dengan alias
   `sys.modules['frasa']=mesin` (setara runtime wheel). Risiko: error impor tak pernah terlihat.
6. **ru mempertahankan kapitalisasi & apostrof tipografi** (`Привет→Privet`, `вмолиться→vzmolit’sya`)
   — konsisten dengan ref 07.

## #13 Label-shield SEA
- `laboratorium/tambal_label_sea.py` dijalankan ulang (PanLex `expr.csv` + `denotation.csv`):
  **+0** ke-4 bahasa — sumber PanLex sudah tereksploitasi penuh; run kedua +0 (idempoten).
- Tambahan sumber kamus-luar (filter entri berkapital / tag nama) diintegrasikan ke skrip
  (fungsi `tambal_dari_kamus_luar`, format `nama` sama, idempoten, tolak entri di luar skrip target):
  - km (khmer-chuon-nath-spice.txt, tag ឈ្មោះ): **+2136** label nama/toponim.
  - lo (wiktionary-stardict-lo-en.txt, tag `Proper noun`): 295 kandidat, **+0** — semuanya sudah ada
    di `label-lao.json`.
  - my (wiktionary-stardict-my-en.txt, tag `Proper noun`): 857 kandidat, **+0** — 856 sudah ada,
    1 sisanya artefak stardict (`တင်#Burmese:_put_upon`) ditolak filter skrip Myanmar ≥80%.
  - tet (kata-tetum-gnu-full.txt): **+0** — 1016 entri GNU freedict seluruhnya huruf kecil, tidak
    ada entri berkapital/tag nama; kamus-luar untuk tet tidak tersedia di repo.

## Gerbang uji
`python alat/uji_tahap7.py` → **SEMUA HIJAU** (exit 0): P1 14/14 (0 duplikat, 07⊆01), P2 14/14,
P3 14/14 (0 kata ganda), P4 angka README ✅ (01: 4.530.714 kata, 07: 215.383 arti — klaim = disk).
Tidak ada kegagalan (termasuk tidak ada temuan di zona README milik agent lain).
