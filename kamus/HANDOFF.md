# HANDOFF — Serah Terima Sesi (untuk sesi baru)

> Diperbarui 2026-12-10 (audit 1-per-1 + daftar lengkap karakter) ·
> repo: `C:\Users\STAR Corps\Documents\frasa` · detail per file → **`MAPPING.md`**.

## 1. STATUS PER LAPISAN (angka terverifikasi)

| Lapisan | Status | Isi |
|---|---|---|
| `00-karakter/` | ✅ SELESAI | 19 file · 60 aksara · 2.247 titik angka/119 blok · **P\* 860 / S\* 8.760 (UCD 18.0.0)** · `batas-kelas-karakter.md` (7 kelas + 12 jebakan) · **4 file `daftar-lengkap*`** (keluaran parser UCD 18.0.0: L\* 158.172 · M\* 2.580 · N\* 2.247 · P\*+S\* 9.620 · Z\* 19 · C\*) |
| `01-kata/` | ✅ SELESAI (aliran penuh) | 16 fondasi + **165 file bank** (abjad + `Frek`; maks 20.000/file) · **3.085.881 baris** — **Romanisasi 1.773.247** (mesin xx.py) + **Arti 25.850** (sumber 03) terisi; format baris: `| № | Kata | Romanisasi | Arti | Frek |`
| `02-kalimat/` | ✅ SELESAI (+romanisasi) | 18 file · **893 kalimat · 15 bahasa** = 743 Tatoeba (CC BY2.0+ID) + 150 disusun · **kolom Romanisasi (mesin) di seluruh 893 baris** (`—` = identik/utuh bahasa Latin) · cakupan kosakata vs 01-kata 99,02% (audit ulang 2026-12-11: 5.764/5.821 token; sisanya elisi+typo sumber) |
| `03-arti-dan-bukti/` | ✅ SELESAI (+alignmen) | 16 file · 3.522 padanan + 363 baris pasangan kalimat ber-ID (49 ind · 314 eng) + **339 padanan/gloss alignmen (jarak 1)** + **1.919 kandidat (jarak 2–3, perlu verifikasi penutur)** · kolom Ucapan (romanisasi mesin) · KBBI diterapkan · audit lolos |
| `04-tata-bahasa/` | ✅ (+label jenis +POS massal) | 17 dok + **15 `label-<lang>.json`** · POS Swadesh 3.105 · partikel/konjungsi 2.017 · ragam · **label jenis 283.636 token** · **mesin/pos 1.208.636 token (ja/zh/th 100% · en 62%)** + tier Frek — bank 3 jt token terklasifikasi utk terjemahan |

## 2. PERUBAHAN PENTING SESI INI — jangan dilawan

1. **`bank-kata/` SELURUH ISI DIBUANG operator (file basi, 2026-12-10)** —
   **JANGAN dipulihkan**. Referensi lama di README/MAPPING/HANDOFF sudah
   diberi catatan ~~dibuang~~; angka lemma bank = catatan sejarah.
2. **jv/su + 5 lokal (bug/mak/mus/bew/osi) DIHAPUS total** dari kamus atas
   permintaan operator — file lama diarsipkan (scratch `arsip-jv-su-20261210/`).
3. **Angka simbol diperbarui UCD 16.0.0 → 18.0.0** (P\* 855→860, S\* 8514→8760) —
   versi lama tercatat jujur di `simbol/README.md`.
4. **`ª º` = Lo/Lo** (bukan Lo/Ll) — koreksi di `batas-kelas-karakter.md`.
5. **Tugas "Thai kosa kata" SELESAI** — frekuensi Thai dari TNC
   (`pythainlp.corpus.tnc`, 106.122 kata, CC0-1.0) → `01-kata/thai.md` §2.

## 3. LANGKAH BERIKUTNYA (berurutan — LANJUT DI SINI)

1. ~~**`03-arti-dan-bukti/`**~~ ✅ SELESAI 2026-12-10 (perintah lama: "build terjemahan berdasarkan
   jumlah bahasa yang terbaru" + "jangan bawa tetum"):
   - `scratch/join_konsep.json` = 13 bahasa — **buang `jv`/`su` dulu** (kini 11:
     id en fr de ru tr th ja zh ko vi)
   - **`hi` & `ar` GAGAL fetch** (API Wiktionary balas tanpa `parse`) → coba lagi
     `redirects=1&prop=text|links`, mungkin halaman beda nama
   - tulis `README.md` + `sumber-arti.md` + file join per bahasa (english-uk =
     catatan identik-dgn-english) · di 03 kolom `arti`/`padanan` BOLEH
   - pola format = 3 file yang sudah ada (malay/tagalog/vietnamese)
2. **Audit full 03** (pola audit 01/02: hitungan=klaim · rank · tautan · H1 ·
   placeholder · kolom padanan wajib ada)
3. `04-tata-bahasa/` (label POS — belum ada isinya sama sekali)

## 4. ATURAN YANG BERLAKU (dari operator — JANGAN dilanggar)

1. Fokus lokal; **commit hanya per perintah operator**
2. **4 aturan lapisan** (identik tiap README): MENTAH tanpa arti di 00–02
   (arti BOLEH di 03) · sumber+lisensi wajib · verifikasi programatik · anti-dobel
3. **Arbiter `00-karakter/batas-kelas-karakter.md`**: daftar kata HANYA token
   `L*` (`M*` menempel sah) · M\* dibuang bila metadata pelafalan (harakat/
   tekanan), **DIPERTAHANKAN** bila fonem (matra Hindi, nada Thai) ·
   **filter bahasa**: token Latin/asing di daftar non-Latin = buang (dipakai
   saat audit 01-kata)
4. **Nama file = nama bahasa internasional** · **skrip = kolom metadata**
5. **Jangan sentuh** `song-id` & `songid-mobile` (sesi lain) ·
   **jangan sentuh `bank-kata/`** (dibuang operator — jangan dipulihkan)
6. Romanisasi = domain engine `../xx.py`. **AMANDEMEN 2026-12-10**: kolom romanisasi
   kini DIIZINKAN terbatas — `00-karakter/huruf/romanisasi-baku.md` (peta aturan),
   `01-kata` (Swadesh 207), `03-arti-dan-bukti` (kolom Ucapan). SEMUA digenerate dari
   mesin (scratch `rom_tiga_lapis.py`) — tetap dilarang untuk aliran penuh (3 jt baris).
   Catatan mesin: kata kanji murni WAJIB lewat `_ja_to_roman` (salah rute pinyin bila
   `_romanize_local` dipanggil tanpa kana).
7. Lirik: pola/frasa pendek saja — jangan salin penuh
8. **Tetum dihapus dari 03** · jv/su + 5 lokal sudah dihapus total dari kamus
9. Gaya: H1 tunggal · `## N.` · baris tabel `| N | … |`

## 5. DATA & PATH PENTING
- **Lapisan 5**: `05-perluasan-frekuensi/penilai_cakupan.py` — uji cakupan bank vs lirik
  (T1 menutup 47-96% token; ko 77% terendah) + `kandidat-<kode>.txt` (50/bahasa, batch kecil)
- **Kandidat padanan (kaikki/Wiktionary)**: `03-arti-dan-bukti/mesin/` (800.816 rekaman,
  23 file jsonl) — SEMUA "PERLU VERIFIKASI" (join v2 sejajar-sensi: recall 78% /
  kandidat tunggal 79%; th terendah 61/67). Ambang isi bank Arti: >80%. Sumber mentah: `C:/tmp/kaikki/` (hub.json+gloss).
- **Bench kamus**: `../kamus-terjemahan/bench_kamus.py` — sumber kata kini = bank
  `01-kata` (urut Frek), workspace = `../kamus-terjemahan/bench/<kode>/`
  (`extract` → referensi buta → `compare`) · `bangun_kamus.py` DILUMPUHKAN
  (guard: jangan bangkitkan bank-kata)

- `kamus/MAPPING.md` = peta struktur+lapisan · `kamus/HANDOFF.md` = berkas ini
- **scratch** = `C:\Users\STAR Corps\AppData\Local\hermes\profiles\joko\cache\scratch\`:
  - `join_konsep.json` (13 bahasa — untuk 03, BELUM terpakai; **buang jv/su**)
  - `ucd/` (UCD 18.0.0: UnicodeData/Blocks/Scripts) + `gen_daftar_lengkap.py`
    (generator 4 file `daftar-lengkap*` — bisa dipakai ulang saat UCD naik versi)
  - `fix_audit_01kata.py` (perbaikan hasil audit 1-per-1) · `arsip-jv-su-20261210/`
  - `kalimat_final.json` (825 — terpakai ✓) · `wordfreq_top1000.json` (terpakai ✓)
- `../kamus-terjemahan/sumber/swadesh_wiktionary.json` (CC BY-SA 4.0)
- `../xx.py` + `<kode>.py` (ar/hi/ja/km/ko/lo/ms/my/ru/tet/th/tl/tr/vi/zh) = backend

## 6. JEBAKAN YANG SUDAH PERNAH KENA (jangan ulang)
- **NFKC merusak SARA AM Thai** (dulu: `น้ำ`->`na`): NFKC mengurai `ำ` jadi `ํ`+`า`
  sehingga rtgs kehilangan nasal — SUDAH DIFIKS di `romanisasi.py` (2026-12-10,
  bench th 0.551->0.558). **Mirror APK perlu `run.bat sync`** setelah ini.
- **Kata kanji murni salah rute**: `_romanize_local` tanpa kana -> dianggap Tionghoa
  (`私`->`si`) — WAJIB lewat `_ja_to_roman` untuk input bahasa Jepang.

- **wordfreq fallback palsu**: `jv/su/jav/sun→id`, `bal→ur`, `plt→fr` — SELALU
  cek warning stderr · `tl→fil` alias sah · `th`/`tha` LookupError → **TNC**
  (`pythainlp.corpus.tnc`, CC0-1.0)
- **Parser Wiktionary**: template berdempetan `{{l|ja|息}}{{l|ja|を}}{{l|ja|する}}`
  = SATU kata (息をする, bukan dipisah koma) · `{{l|ja|A|B}}` = dua bentuk ·
  format aneh `term="a","b"` (vi #2) bisa lolos terbaca "kosong" →
  **audit 1-per-1 vs sumber WAJIB** untuk daftar kata (sudah dijalankan utk 01-kata)
- **Tatoeba**: `limit` diabaikan (10/halaman) → `&page=N` + **`sort=created&
  direction=asc` WAJIB** · `ms` = kode **`zsm`** · kode tak dikenal → sampah acak
- **f-string**: bagian string polos tak interpolate (pernah bocor `{n_konsep}`) —
  cek placeholder setelah tiap tulis
- **Wiktionary API**: kadang balas tanpa `parse` (redirect) → `redirects=1`
- **Audit tabel**: `\|` ter-escape jangan dihitung pemisah · `splitlines()`
  memecah pada U+2028 → cek byte mentah dulu
- **Prosa**: bold boleh multi-baris · indent lanjutan butir daftar = sah ·
  jangan "bersihkan" spasi di dalam inline-code (data)

## 7. ANGKA SNAPSHOT (cek konsistensi cepat)

```
00-karakter: 19 file · L* 158.172 · M* 2.580 · N* 2.247 (Nd 770/Nl 562/No 915)
             · P* 860 (643+80+78+27+12+10+10) · S* 8.760 (7.561+1.005+127+67)
             — UCD 18.0.0 · 60 aksara · 77 set digit
01-kata    : 16 fondasi + 165 file bank · 3.085.881 baris
             · Rom 1.773.247 · Arti 25.850 · abjad + Frek · maks 20.000/file
             · Swadesh 206/207 + daftar lengkap kata (wordfreq penuh / TNC th;
             raksasa = 50.000 teratas) · bank lemma ms370 tl386 vi272
             · en-uk 103+65=168 (glosarium; frekuensi = english.md)
02-kalimat : 18 file · 893 kalimat (743 Tatoeba + 150 disusun) · 15 bahasa
03-arti    : malay420 tagalog456 vietnamese349 (README menyusul · tetum dihapus)
bank-kata  : DIBUANG operator — bukan milik kita lagi
gap lama   : ms162→207 (+45) · vi181→207 — RESMI TERPECAHKAN
```
