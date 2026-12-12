# Sumber Kata — fondasi lapisan1 (MENTAH)

Seluruh daftar kata di lapisan ini **berasal dari sumber berlisensi** —
tak ada karangan. Setiap kelompok menyebut sumber + lisensinya.

##1. Kerangka Swadesh (daftar konsep universal)

File sumber: `../../kamus-terjemahan/sumber/swadesh_wiktionary.json`
— **lisensi CC BY-SA4.0** (Wiktionary).

| Komponen | Isi (terverifikasi) |
|---|---|
| `gloss` | **207 konsep** bernomor (kamus Swadesh standar: I, you, he/she, …) |
| `sw` | daftar bentuk kata **per bahasa** — entri bernomor berlink ke halaman Wiktionary |
| `halaman` | **4 halaman sumber**: Malay · Tagalog · Tetum · Vietnamese (Appendix Swadesh) |

**Cakupan entri per bahasa** (dihitung dari file):

| Bahasa | Entri `sw` | Dari207 | Catatan |
|---|---|---|---|
| `tet` Tetum | **207** | lengkap | — |
| `tl` Tagalog | **207** | lengkap | — |
| `vi` Vietnam | **181** | −26 | **RESOLUSI2026-12-10**: render halaman = **206 penuh** (json lama tak terisi25 +1 memang kosong di sumber) — lihat `01-kata/vietnamese.md` |
| `ms` Melayu | **162** | −45 | **RESOLUSI2026-12-10**: render halaman = **207 PENUH** (json lama kurang45) — lihat `01-kata/malay.md` |

##2. Provenance bank-kata (riwayat — DIBUANG operator 2026-12-10)

> ⚠️ **DIBUANG operator 2026-12-10 (file basi) — jangan dipulihkan** — seluruh isi `bank-kata/` dihapus dari disk atas perintah operator. Tabel di bawah = catatan provenance sejarah.

Sumber hidup kini = bank `01-kata/<lang>-N.md` (bank lama dibuang —
aturan anti-dobel). Semua kurasi **2026-12-10**:

| Bahasa | Lemma | Frasa umum | Sumber utama | Lisensi |
|---|---|---|---|---|
| `ms` Melayu | **370** | 50 | Wiktionary — Appendix:Malay Swadesh list | CC BY-SA |
| `tl` Tagalog | **377** | 68 | Wiktionary — Appendix:Tagalog Swadesh list | CC BY-SA |
| `tet` Tetum | **241** | 23 | Wiktionary — Appendix:Tetum Swadesh list (+ Wikivoyage phrasebook utk frasa) | CC BY-SA |
| `vi` Vietnam | **272** | 77 | Wiktionary — Appendix:Vietnamese Swadesh list | CC BY-SA |
| **Σ** | **1.260** | **218** | | |

##3. Antrean verifikasi penutur

~~`../../bank-kata/daftar_verifikasi.json`~~ (DIBUANG) — **42 entri** (tl26 · tet16) lestarinya di `kandidat-dan-keputusan.md`
menunggu konfirmasi penutur asli sebelum arti/asal/ejaan dipertahankan.
Isi mentahnya: [`kandidat-dan-keputusan.md`](kandidat-dan-keputusan.md).

## 4. Berkas bench (uji romanisasi & kamus) — jalur 2026-12-10

| Berkas | Isi |
|---|---|
| `kamus-terjemahan/bench/<kode>/_bench_kata.txt` | sampel kata uji (dari bank 01-kata, urut `Frek`; TANPA arti — aman untuk referensi buta) |
| `kamus-terjemahan/bench/<kode>/_bench_referensi.txt` | referensi BUTA (`kata = arti` per baris; ditulis pihak lain) |
| `kamus-terjemahan/bench/<kode>/_bench_hasil.json` | hasil uji per kata |

> ~~`bank-kata/*_bench_*`~~ **dibuang operator 2026-12-10** — sumber kata bench
> kini = bank `01-kata` (`bench_kamus.py extract`). Bench mesin (romanisasi vs
> lirik Genius) tetap di `frasa/bench_tool.py`.

##5. Frekuensi — wordfreq3.1.1 + TNC via PyThaiNLP (status terkini2026-12-10)

| Status | Bahasa | Catatan |
|---|---|---|
| ✅ **asli (16)** | `id ja zh en ru ko ar tr fr hi ms vi de` + `fil` (alias sah utk `tl`) + `en` dipakai bersama `english-uk` | dipakai di file masing-masing — **diverifikasi tanpa warning fallback** |
| ❌ **tak ada** | `th` | `LookupError` — memang tak ada (bukan fallback) — **pengganti: TNC** `pythainlp.corpus.tnc` (`tnc_freq.txt`, CC0-1.0, 106.122 kata) dipakai di `thai.md` |
| ❌ **fallback asing → DITOLAK** | `jv`→`id` · `su`→`id` (kini dihapus dari kamus) · `bal`→`ur` (Urdu) · `plt`→`fr` (Prancis) | data asing = palsu, tidak dipakai |
| ⏳ **tak ada (5 lokal)** | `min mad ace btk` + korpus panjang utk semua | kandidat: korpus terbuka/penutur — menyusul |

> Syarat "frekuensi" untuk **penambahan bank** kini sebagian bisa diuji
> (wordfreq16 bahasa + TNC utk `th`); **korpus panjang** (coverage lirik) tetap `menyusul`.

## Sitasi
- Wiktionary Appendix (Swadesh list per bahasa) — CC BY-SA4.0
- Wikivoyage Tetum Phrasebook — CC BY-SA4.0
- Swadesh_wiktionary.json (turunan terstruktur) — CC BY-SA4.0
- Thai National Corpus (frekuensi `th`, via PyThaiNLP 5.4.0 `tnc_freq.txt`) — CC0-1.0


## 3. Perapian bank (2026-12-12 — operator: "tidak ada duplikat & menumpuk sumber")

Audit semua file (`hasil/bench-kamus/audit-bank.md`) menemukan **2.458 varian
kata tumpang tindih** antara tabel sumber (Swadesh `<lang>.md`) dan bank kerja
(`<lang>-N.md`) + 3 duplikat lintas file mesin + 3 baris kandidat berulang.
Perapian:
- varian yang SUDAH ada di bank dibuang dari tabel sumber (konsep Swadesh
  1-207 TETAP utuh; varian unik tak dihilangkan — pasangan romanisasi ikut
  terpangkas selaras bila jumlahnya cocok)
- mesin: baris ganda lintas file digabung (kandidat disatukan), daftar kandidat
  internal dide-duplikasi
- hasil akhir: **audit 0 temuan** · uji_e2e SEMUA HIJAU · bank kerja
  (`<lang>-N.md`) TAK TERSENTUH (mesin membacanya langsung)
