# Kamus — 7 lapisan data (00–06) untuk mesin romanisasi & terjemahan

> **Status 2026-12-11: SEMUA lapisan terisi.** Bank 3.085.881 kata 15 bahasa
> (Romanisasi 1.773.247 · Arti 25.850 sah + 800rb kandidat terkelola),
> mesin terjemahan tanpa LLM sudah berjalan (`../terjemahan.py`, bench
> 0,471/0,416 vs terjemahan manusia), pipeline mutu `../kamus-terjemahan/perbarui_bank.py`
> menjaga ambang >80% tiap batch.

## Struktur folder

> Lapisan **06-kelancaran** (model bahasa Indonesia adaptif) = pemilih
> susunan/kata paling alami — lihat `06-kelancaran/README.md`.

### FASE BASIC — MENTAH ✅ (selesai)
| # | Folder | Isi |
|---|---|---|
|0| **`00-karakter/`** ← induk kelas karakter | `huruf/` ✅ (60 aksara) · `angka/` ✅ (2.247 titik/119 blok) · `simbol/` ✅ (P*860·S*8760 (UCD 18.0.0)) + `batas-kelas-karakter.md` (peta7 kelas &12 jebakan) |
|1| `01-kata/` ✅ | **16 bahasa** (semua internasional; lokal 0 — jv/su + 5 lain DIHAPUS operator) — Swadesh mentah + frekuensi wordfreq — TANPA padanan arti |
|2| `02-kalimat/` ✅ | **893 kalimat · 15 bahasa** (Tatoeba CC BY2.0 + ID) + peta pola S-P-O/S-O-V/V-S-O — TANPA terjemahan |

### FASE TERJEMAHAN & KEDALAMAN (✅ TERISI — lihat 03/04/05)
| # | Folder | Isi |
|---|---|---|
|3| `03-arti-dan-bukti/` | Padanan arti + jejak sumber (3.522 padanan + `mesin/` 800.816 kandidat perlu verifikasi) |
|4| `04-tata-bahasa/` | Label POS, ragam, partikel |
|5| `05-perluasan-frekuensi/` | Ekspansi urut frekuensi + coverage test lirik |

## Peta ke aset yang sudah ada (jangan didobel)
- ~~`../bank-kata/`~~ **DIBUANG operator 2026-12-10** — data hidup kini = bank `01-kata` (lihat `01-kata/README.md`).
- Engine + bench → `../kamus-terjemahan/`
- Backend aksara → `../xx.py` — `00-karakter/huruf` mencatat KEPUTUSAN standarnya.

## Aturan kontribusi
1. Fase BASIC = **MENTAH, tanpa terjemahan** — padanan Indonesia baru di03.
2. Data masuk folder fase yang sesuai; tanpa data mentah di akar.
3. Sumber + lisensi wajib (CC BY-SA = atribusi; tanpa lisensi = jangan disalin).
4. Kelas karakter: arbiter = Unicode (`L*` huruf, `N*` angka, `P*/S*` simbol,
   `M*` = diakritik menempel huruf) — lihat `00-karakter/batas-kelas-karakter.md`.
