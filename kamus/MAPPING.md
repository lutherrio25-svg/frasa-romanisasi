# MAPPING — Peta Lengkap `frasa/kamus/`

> Disusun2026-12-10 · angka = hasil verifikasi programatik (bukan ingatan) ·
> status: **lokal, belum commit**

##1. Urutan visi operator

```
00-karakter →01-kata →02-kalimat →03-arti-dan-bukti →04-tata-bahasa →05-perluasan-frekuensi
   MENTAH ✓       MENTAH ✓      MENTAH ✓        TERISI ✓            TERISI ✓            ALAT JALAN ✓
```
Aturan lintas lapisan (**identik di README tiap lapisan**):
1. **MENTAH, tanpa terjemahan** — padanan arti baru di `03`
2. **Sumber + lisensi wajib** per kelompok
3. **Verifikasi programatik** — semua angka dihitung dari file sumber; ragu → `perlu verifikasi`
4. **Anti-dobel**: data hidup engine = bank `01-kata` + mesin `../romanisasi.py` (bank-kata lama DIBUANG)

##2. Peta folder & file

### `00-karakter/` —15 file ·134,8 KB ✅ SELESAI
| File | Isi (terverifikasi) |
|---|---|
| `README.md` | Induk kelas: tabel3 folder +4 aturan + status |
| `batas-kelas-karakter.md` | **Peta7 kelas Unicode** (L*/M*/N*/P*/S*/Z*/C*) · rincian L* (Lu/Ll/Lm/Lo) · rincian Z* (9 karakter) · **12 jebakan** (₫vsđ, &, µ, Ⅰ, Rp…) · sitasi |
| `huruf/` (5 file) | **60 aksara unik** (1 Latin +59 non-Latin per7 tipologi) · **53 kelompok** per5 kawasan · huruf-universal (22 kode U+, peta5 bahasa, normalisasi NFC/NFD) |
| `angka/` (4 file) | **2.247 titik** (Nd770/Nl562/No915) dalam **119 blok** · **77 set digit** (68 lokal+9 umum =78 CLDR−hanidec) · romawi/pecahan/berlingkaran ·19 pemisah ·10 pola tanggal (ISO8601) · UCD18.0.0 |
| `simbol/` (4 file) | **P\*=860** (Po643·Ps80·Pe78·Pd27·Pi12·Pf10·Pc10) · **S\*=8760** (So7561·Sm1005·Sk127·Sc67) ·24 gaya kutip · emoji per blok · UCD 18.0.0 (scan ulang; 16.0.0 lama = 855/8514) |

### `01-kata/` — 16 fondasi + **165 file bank** (urut abjad + `Frek`; maks 20.000/file) · **3.085.881 baris**: **Romanisasi terisi 1.773.213** (output mesin `../xx.py` — 7 bahasa non-Latin + vi/tr mode-latin) · **Arti terisi 25.850** (padanan `03-arti-dan-bukti`; sisa `—` menyusul) — bank terjemahan tanpa LLM
| Kelompok | File | Isi |
|---|---|---|
| Fondasi | `README.md` · `sumber-kata.md` · `kandidat-dan-keputusan.md` | Aturan4 · kerangka Swadesh (json ms/tl/tet/vi) · provenance bank4 bahasa · **antrean verifikasi42** (mentah) · format keputusan |
| Internasional (16) | `indonesian · malay · tagalog · vietnamese · japanese · chinese · english · english-uk · russian · korean · arabic · turkish · french · hindi · thai · german` | Swadesh206–207/bahasa + **wordfreq top1000** (14 asli, filter `L*` arbiter00-karakter)|
| Lokal ID | **0 — semua dihapus** | javanese · sundanese · buginese/makassarese/musi/betawi/osing **DIHAPUS atas permintaan operator** (2026-12-10, file lama diarsipkan) |

**Temuan resmi yang sudah terpecahkan**: `ms` json lama162→**207 penuh** (+45) · `vi`181→**206** (25+1) · gap lama `perlu verifikasi` dibatalkan.

### `02-kalimat/` —18 file ·**893 kalimat · 15 bahasa** ✅ SELESAI (743 Tatoeba + 150 disusun dari kosakata 01-kata) — kolom Romanisasi (mesin) di seluruh baris (`—` = identik/utuh bahasa Latin) · audit silang kosakata 99,02% (audit ulang 2026-12-11: 5.764/5.821 token)
| File | Isi |
|---|---|
| `README.md` · `sumber-kalimat.md` · `pola-kalimat-dunia.md` | Aturan4 · API Tatoeba (`sort=created` **wajib** — urutan default = sampah) · peta **S-P-O/S-O-V/V-S-O** 15 bahasa + partikel struktural |
|15 file bahasa | **32–50 kalimat/bahasa** — teks asli saja (kolom `translations` TIDAK disalin) · **CC BY2.0 FR** + **ID per kalimat** (`tatoeba.org/sentences/<id>`) · filter skrip (ja/zh/th tanpa spasi; Jawi/Aksara Jawa tak disalin) |
| Tak ada di Tatoeba | `bug · mak · mui · bew · osi` (jujur, bukan lupa) |

### `03-arti-dan-bukti/` — 15 bahasa · **3.522 padanan sah** (Swadesh 207×11 = 2.277 · kepala ms/tl/vi 370/377/272 · frasa 50/68/77 · serap tl 11 · english-uk 20) · **363 baris pasangan ber-ID** (49 ind · 314 eng; angka rekap '411' = ketersediaan pasangan IND+ENG yang dihitung terpisah) · **mesin/ 800.816 kandidat kaikki v2 (PERLU VERIFIKASI, recall 78%/tunggal 79%)** · sumber: Swadesh Wikt + Tatoeba v3 + Wiktionary 2026
✅ SELESAI — 3.522 padanan berlisensi + mesin/ 800.816 kandidat kaikki (PERLU VERIFIKASI).

### `04-tata-bahasa/` — 17 dok + 15 `label-<lang>.json` + **mesin/pos-<lang>-N.jsonl (34 file)** ✅
POS Swadesh 207×15 (3.105) · partikel/konjungsi 2.017 · ragam · **label jenis 283.636 token** (nama/toponim/merek jangan-diterjemahkan; tier Frek T1/T2/T3) · **mesin/pos 1.208.636 rekaman** (ja/zh/th 100% · en 62% · sumber Wiktionary+tagger; golongan ID + tag mentah) — bank 3 jt token terklasifikasi utk terjemahan.

### `05-perluasan-frekuensi/` — penilai cakupan + kandidat ekspansi ✅ ALAT JALAN
| File | Isi |
|---|---|
| `penilai_cakupan.py` | cakupan bank vs lirik bench + 02-kalimat · tokenisasi per bahasa + filter skrip + normalisasi harakat |
| `laporan-cakupan.md` | cakupan 15 bahasa: T1 menutup 47–96% token; total 77–100% |
| `kandidat-<kode>.txt` | 50 kandidat ekspansi/bahasa (batch kecil) |

##3. Aset di LUAR kamus (jangan didobel)
| Aset | Pemilik fase | Isi |
|---|---|---|
| ~~`../bank-kata/<kode>/bank.json`~~ | (riwayat — DIBUANG 2026-12-10) | **1.260 lemma** (ms370·tl377·tet241·vi272) · **218 frasa** · kurasi 2026-12-10 · sumber Wiktionary CC BY-SA — lestarinya di `01-kata/<lang>.md` |
| ~~`../bank-kata/daftar_verifikasi.json`~~ | (riwayat — DIBUANG 2026-12-10) | **antrean42** penutur (tl26·tet16) — lihat `01-kata/kandidat-dan-keputusan.md` |
| `../kamus-terjemahan/` | engine | `swadesh_wiktionary.json` (CC BY-SA4.0, gloss207) |
| `../hasil/*.json` | bench | cuplikan lirik lintas bahasa (sumber pola kalimat — lirik: pola saja, jangan salin penuh) |
| `../xx.py` | backend aksara | `karakter/huruf` mencatat keputusan standarnya |

##4. Sumber utama per lapisan
- **00-karakter**: UCD (Unicode16.0.0 venv /18.0.0 unduhan) · CLDR · standar nasional (PUEBI, Royal Society) · Wikipedia CC BY-SA
- **01-kata**: Wiktionary Swadesh (CC BY-SA4.0, `Module:Swadesh/data/<kode>`) · **wordfreq3.1.1** (16 bahasa asli · `th` tak ada · `tl→fil` alias sah · fallback asing `bal→ur`,`plt→fr` DITOLAK) · KBBI (menyusul)
- **02-kalimat**: **Tatoeba** CC BY2.0 FR (15 kode: ind zsm tgl vie jpn cmn eng rus kor ara tur fra hin tha deu — jav/sun ikut dihapus)

##5. Preseden keputusan (jangan dilupakan)
1. **`M*` (Mark)**: dibuang bila metadata pelafalan (harakat Arab, tekanan Rusia) · **DIPERTAHANKAN** bila fonem wajib (matra Hindi, tanda nada Thai) — L*+M* = huruf utuh NFC
2. **Romanisasi tak disalin** (pinyin, transliterasi Rumi/`na`, Jawi) = domain engine `xx.py`
3. **Skrip = kolom metadata** di lapisan kata (TAK ada pembagian latin/non-latin — keputusan operator)
4. **Nama file = nama bahasa internasional** (english, hindi, malay… — pilihan operator)
5. **Gaya heading seragam** `## N.` · H1 tunggal · baris tabel selalu `| N | … |`

##6. Status git (belum commit)
- Struktur `00`–`05` + rename `karakter→00-karakter` + penghapusan5 file lokal + seluruh isi3 lapisan = **menunggu perintah commit**
- Lapisan berikutnya: verifikasi kandidat padanan (`03/mesin`, ambang >80%) → isi `Arti` bank bertahap (batch kecil + uji cakupan lapisan 5).
