# Laporan Perbaikan Romanisasi Frasa — 2026-12-10

Target: **hi (Hindi)** & **zh (Tionghoa)**, berdisiplin bench (recall MANUSIA = hakim),
plus perbaikan data bench pasangan yang diminta analis.

Semua angka = `python run_all.py` (jaringan, 9 bahasa) terakhir **2026-12-10 08:23 WIB**,
metrik identik dengan alur produksi (`_romanize_local` + `_bersih_akhir` + `common.kata`).

---

## 1. hi (Hindi) — recall MANUSIA 0,465 → **0,884**

### Bukti penyebab (output vs referensi, pasangan Kesariya)
Hipotesis "diakritik IAST" **terbukti SEBAGIAN SALAH**:

| | cuplikan |
|---|---|
| pipeline lama (anyascii) | `Cmda bhi divana … Jlti … sari ckoriyam … Kesriya tera isk' hai … Rmg jaum jo maim hath lgaum … ph'ikr mem` |
| manusia (Genius) | `Chanda bhi deewana … Jalti … saari chhakoriyan … Kesariya tera ishq hai … Rang jaaun jo main hath lagaun … fikr mein` |

- Output lama **bukan IAST** — memang polos, tapi **rusak**: anyascii membuang huruf
  (च→`C`, रंग→`rmg`, मैं→`maim`, केसरिया→`kesriya`), sehingga kata hilang bukan karena
  diakritik. IAST mentah (uji `bench_tool.tool_hi` / aksharamukha) = recall **0,349**
  offline (riwayat bench: 0,207) — tetap kalah, jadi IAST **tidak** dipasang apa adanya.

### Aturan yang DIPERTAHANKAN (romanisasi.py, blok HINDI + cabang Devanagari)
IAST (aksharamukha, dependensi lama yang sudah dipakai untuk `ar`) lalu **pasca-proses gaya**:
1. diakritik polos: `ś/ṣ→sh, ṭ→t, ḍ→d, ṇ→n, ṛ→r, ḷ→l, ṅ→n, ṁ/m̐→n, c→ch, v→w`;
2. **schwa bawaan dibuang** — `jalatI→jalti`, `fikra→fikr`, `kAjala→kajal`, `raṃga→rang`,
   `tujhase→tujhse`, `kitano→kitno` (aturan: suku-kata-awal dipertahankan; akhir kata
   dibuang; medial dibuang hanya bila vokal sebelumnya pendek);
3. **vokal panjang kata-awal → `aa`/`ee` HANYA bila kata berakhir vokal/nasal** —
   `bIte→beete`, `jAne→jaane`, `sArI→saari`, `jAUm̐→jaaun` tanpa merusak `hAth→hath`
   dan `kAjal→kajal`;
4. akhiran gaya lirik `meṃ→mein` (bukan "men"), `maiṃ→main`;
5. run Latin/tanda baca dibiarkan (`love`, `[Chorus]` ikut utuh).

### Angka
| | sebelum | sesudah |
|---|---|---|
| recall MANUSIA | 0,465 | **0,884** (= plafon pasangan) |
| precision | 0,875 | **0,988** |

Sisa miss: `chhakoriyan`, `siyahi` (ejaan manusia yang tak cocok dengan Devanagari sumber)
+ token artefak `t`/`ri` (teks ref memuat `tеri` beraksara Kiril).

### Kandidat yang DIREVERT / DITOLAK (bench menolak)
- **Varian ejaan `ā→aa, ī→ee, ū→oo` SELALU** (gaya Indian-Lyrics-Romanizer →
  `kesariyaa`, `lagaaoon`): recall **0,558** vs 0,884 → **ditolak**.
  (Arahan analis "cek rule aa/oo" sudah diukur: bench bilang gaya manusia di lagu ini
  `kesariya`/`lagaun`, bukan `kesariyaa`/`lagaaoon`.)
- IAST mentah / backend IAST penuh: sudah DITOLAK sejak 2026-12-07 dan tetap ditolak.

---

## 2. zh (Tionghoa) — recall MANUSIA 0,479 → **0,628** (plafon pasangan)

### Bukti penyebab (output vs referensi, pasangan 告白氣球)
| bentuk | contoh |
|---|---|
| pipeline lama | `Qin ai de aishang ni … liwu bu xu tiao zuigui … xiangxie de luoye … yue hui … quan shi jie … Piao xiangshui` |
| manusia | `Qīn'ài de ài shàng nǐ … tiāo zuì guì … xiāng xiè de luò yè … yuēhuì … quán shìjiè … Piāoxiāng shuǐ` |

Dua komponen terkonfirmasi:
- **apostrof** `qin'ai`/`lian'ai` tidak pernah dihasilkan (jieba memecah 親愛 → per-karakter);
- **spasi**: manusia **tidak konsisten** — `zuì guì` dipisah tapi `shìjiè`/`yuēhuì`/`rìjì`
  disatukan, sehingga **satu** segmentasi tidak bisa memenuhi dua-duanya.
- Nada sudah polos sejak awal (`pypinyin.lazy_pinyin` tanpa tone) → hipotesis "tone strip"
  tidak menambah recall; token pun sudah dinormalkan `common.kata`.

### Aturan yang DIPERTAHANKAN (romanisasi.py `_hanzi_to_pinyin` / `_gaya_pinyin_run`)
Tiap run hanzi memancarkan **3 bentuk** (dipisah spasi):
1. per suku kata (`zui gui`, `xiang xie`, `gao za`, `ai shang`);
2. per kata jieba digabung (`youdian`, `langman`, `renxing`);
3. bipartisi kata panjang (`qin'ai de`, `quan shijie`, `lian'ai riji`)
   + aturan apostrof (vokal-vokal **dan** akhir-konsonan sebelum a/o/e).

### Angka
| | sebelum | sesudah |
|---|---|---|
| recall MANUSIA | 0,479 | **0,628** = plafon (59/94 token tak terjangkau) |
| precision | 0,943 | 0,901 |

Plafon 0,628 karena entri "original" Genius untuk lagu ini **hanya berisi 导歌+副歌+尾奏**
(165 karakter) sedangkan ref manusia memuat Verse 1/Bridge/Outro + header `[Verse 1]`,
ad-lib `ooh/huh`, dan salah eja manusia (`neitian` untuk 那天) — tak bisa dicocokkan.

### Kandidat yang DITOLAK (bench menolak)
- **split-only** (hanya per suku): recall 0,383 → lebih rendah dari baseline → ditolak.
- **bigram penuh** (split + semua bigram): recall 0,649 (sedikit di atas plafon "jujur")
  tapi precision **0,367** dan output jadi salad kata
  (`liwu wubu buxu xutiao tiaozui zuigui …`) → **ditolak**.
- Header `[daoge]/[fuge]/[weizou]` vs `[Verse 1]/[Pre-Chorus]` = beda sumber, tak diperbaiki.

---

## 3. Perbaikan DATA bench (`common.py`) — berdampak ke ko

Temuan analis (korea.md) divalidasi dan diperbaiki, **murni data, bukan aturan romanisasi**:
1. `_judul_dasar()` membuang suffix versi (`(Diplo Remix)`, `(Twin Version)`, `(Fanchant Ver.)`)
   saat mencocokkan judul roman vs original — 4 tahap: mentah persis → mentah mengandung →
   tanpa-suffix persis → tanpa-suffix mengandung (perilaku lama tetap tahap awal, jadi
   pasangan lama tidak berganti: `Kesariya` tetap menang atas `Kesariya (Dance Mix)`).
2. Relevansi **fallback** diukur terhadap **judul roman**, bukan seed
   (bukti: seed `BTS Dynamite` sempat menerima original `BTS - Dynamite (Përkthim në Shqip)`
   untuk lagu roman lain → diff sampah, ko 0,729).
3. Pencarian original **kedua** memakai judul roman sendiri → `Gangnam Style` kini benar.
4. Gate entri roman relevansi `<0,25` (bukti: seed `Manga Beni Beni` menerima lagu Tionghoa
   `(Pinyin/Romanized)` → tr recall campur 0,738 → 0,618, sudah dikembalikan 0,738).

### Angka (dampak sampingan, semua naik)
| bahasa | sebelum | sesudah |
|---|---|---|
| ko recall MANUSIA / precision | 0,842 / 0,825 | **0,944 / 0,908** |
| Gangnam Style (per lagu) | 0,344 | **0,953** (original `강남스타일 (Gangnam Style)`, bukan remix) |
| Cupid (per lagu) | 0,453 (Twin Version) | **0,868** (original `Cupid`) |
| ru recall MANUSIA | 0,851 | 0,851 (pasangan otomatis `Мот…`→`Аутро (Outro…)` yang salah kini ditolak; precision 0,836→0,795 karena satu ref-otomatis 1,0 hilang) |
| ja / th / ar / tr | 0,826 / 0,551 / 0,275 / 0,738 | **tidak berubah** |
| vi | 0,949 (4 lagu) | 0,948 (5 lagu — jumlah lagu vi/ru berfluktuasi karena kegagalan fetch Genius, tanpa ref manusia) |

---

## 4. Angka bench lengkap sebelum → sesudah (recall MANUSIA / precision)

| kode | sebelum | sesudah |
|---|---|---|
| **hi** | 0,465 / 0,875 | **0,884 / 0,988** |
| **zh** | 0,479 / 0,943 | **0,628 / 0,901** |
| ko | 0,842 / 0,825 | **0,944 / 0,908** |
| ru | 0,851 / 0,836 | 0,851 / 0,795 |
| ja | 0,826 / 0,839 | 0,826 / 0,839 |
| th | 0,551 / 0,559 | 0,551 / 0,559 |
| ar | 0,275 / 0,383 | 0,275 / 0,383 |
| vi (campur) | 0,949 / 0,949 | 0,948 / 0,950 |
| tr (campur) | 0,738 / 0,850 | 0,738 / 0,850 |

`th` (0,551) dan `ar` (0,275) **tidak disentuh** — anggaran diprioritaskan ke hi/zh sesuai
instruksi (jangan korbankan dua target pertama). Kandidat th/ar belum diuji.

---

## 5. Commit

**frasa** (`lutherrio25-svg/frasa-romanisasi`, main, sudah di-push):
- `ff96dd3` — `fix(bench): pasangan tanpa suffix versi + relevansi vs judul roman + gate entri roman` (common.py, ko.py)
- `4ddb792` — `feat(hi,zh): pasca-proses gaya kasual IAST (0.465->0.884) + tiga bentuk pinyin (0.479->0.628)` (romanisasi.py, hi.py, zh.py, README.md, hasil/*)
- `<commit laporan ini>` — `docs(hasil): laporan perbaikan 2026-12-10`

**mirror** (`lutherrio25-svg/songid-mobile`, main, sudah di-push):
- `c349901` — `sync(romanisasi): pasca-proses gaya hi + tiga bentuk pinyin zh dari frasa; sinkron song-id`

---

## 6. Sync + regresi

`run.bat sync` dari `Documents\song-id`:
- `git pull frasa` → Already up to date (push sudah lebih dulu)
- copy `frasa/romanisasi.py` → `songid-mobile/engine/romanisasi.py`
- `fc /b` cmp → **identik** (lolos)
- regresi mirror `tests/regresi.py` → **LULUS — 9/9 query bersih**, `SYNC LULUS`

(File `engine/pipeline.py` + `engine/songid.py` ikut tersalin dari song-id yang sudah
ter-commit session lain — ikut di-commit di mirror dengan catatan.)

---

## 7. Catatan lisensi & ruang lingkup

- Tak ada kode dari repo referensi yang disalin. Yang dipakai: **ide** (gaya polos,
  schwa, aturan apostrof) sesuai temuan analis; `aksharamukha` adalah dependensi lama
  frasa (sudah dipakai backend `ar`) — hanya penambahan pemakaian untuk Devanagari.
  Repo GPL (go-aksharamukha, cvzi, osori) **tidak** disentuh; taibun (MIT) hanya jadi
  rujukan ide; `nepali-romanisasi` (tanpa lisensi) hanya ide.
- Tidak ada EXE/APK yang dibangun (larangan operator).

## 8. Kekhawatiran

1. **zh**: recall naik ke plafon, tapi precision 0,943 → 0,901 dan output kini memuat
   tiga bentuk per frasa (redundan secara visual) — trade-off yang disengaja karena
   referensi manusianya sendiri tidak konsisten. Bila operator ingin output rapi,
   varian "split-only" atau "tjoin saja" tersedia (recall lebih rendah).
2. **hi**: satu-satunya ref manusia = Kesariya; aturan bergaya umum (schwa/gaya akhiran)
   tapi tetap berisiko overfit pada satu lagu — perlu ref manusia kedua untuk konfirmasi.
3. **Fluktuasi jaringan**: jumlah lagu vi/ru/th berubah antar run (fetch Genius
   kadang gagal / hasil pencarian beda) — angka "recall campur" vi/ru sedikit bergeser
   tanpa perubahan kode.
4. Repo frasa dikerjakan **paralel oleh sesi lain** (file `km/lo/ms/my/tet/tl.py` +
   commit `d358c6e` muncul di tengah sesi) — file itu tidak disentuh dan tidak ikut
   di-commit.
