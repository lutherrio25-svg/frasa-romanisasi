# FRASA — Kamus, terjemahan & romanisasi offline TANPA LLM · 14 bahasa

## Ringkas (fakta disk 2026-12-17)

| Metrik | Nilai |
|---|---|
| Kata (`01-kata`) | **4.470.199** (terurut T1>T2>T3) |
| Arti terverifikasi (`07`) | **187.666** makna tunggal (07⊆01) |
| Kalimat (`02`) | **3.612** (taat pola hukum) |
| Baris kandidat mesin (`03`) | **7.445.833** (7,45 jt · 166 file jsonl) |
| Label + POS (`04`) | **382.951** label + **1.636.583** POS |
| Inventaris frekuensi (`05`) | **4.459.192** (sinkron 01) |
| Ngram kelancaran (`06`) | **1,1 juta kalimat** + indeks |
| Hukum pola | 14 bahasa |
| Bench terjemahan (834 pasangan Tatoeba) | **0,502 / 0,483 / 0,148** — target paritas Google **0,641** |
| sacreBLEU / chrF | **3,13 / 35,88** |
| Gerbang uji | **8** (`uji_tahap1`–`7` + e2e) — **SEMUA HIJAU** |
| Bukti penutur (Tatoeba) | **57.150** |
| Lirik domain | **204** |

Mesin bekerja **TANPA LLM** — kaskade deterministik: label-shield → frasa-unit → lematisasi 15 bahasa → chunk reorder ja/ko/my → indeks O(1). WSD & uroman **gated OFF**.

## Struktur

| Path | Isi |
|---|---|
| `kamus/` | 8 lapisan data (00-karakter … 07-terverifikasi) |
| `mesin/` | inti mesin: `romanisasi.py` · `terjemahan.py` · `common.py` |
| `runner/` | 11 runner bahasa (ja ko zh ru th vi tl km lo my tet) |
| `alat/` | gerbang uji & bench: `uji_tahap1-7.py` · `uji_e2e.py` · `uji_terjemahan.py` · `bench_tool.py` |
| `laboratorium/` | bench, korpus lirik, panen kamus luar, audit |
| `run_all.py` | entry utama (12 bahasa) |

## Cara pakai

```bash
cd Documents\frasa
python run_all.py              # semua bahasa -> hasil/
python run_all.py ja zh        # sebagian
python run_all.py ja           # satu bahasa
```

```python
# impor mesin sebagai modul
from mesin import romanize, translate
romanize('プロバシ'); translate('saya makan nasi', 'id', 'ms')
```

```bash
# bench terjemahan offline (834 pasangan Tatoeba ber-ID)
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py

# 8 gerbang uji (tahap 1-7 + e2e)
python run_all.py --uji        # atau python alat/uji_tahapN.py per tahap
```

```bash
# pasang sebagai modul
pip install frasa_romanisasi-1.0.0-py3-none-any.whl   # dari wheel (Release)
pip install "git+https://github.com/lutherrio25-svg/frasa-romanisasi.git"
```

Panggilan pertama modul menarik data ke `%LOCALAPPDATA%/frasa/data` (atau `~/.cache/frasa/data`); berikutnya offline.

## Sumber & bukti

- **Tatoeba** — 57.150 bukti penutur + 834 pasangan ber-ID untuk bench (`laboratorium/sumber/tatoeba`).
- **Kamus luar** — JMDict, Zdic, NIKL, SEALang, GNU, Wiktionary, PyThaiNLP (`laboratorium/sumber/kamus-luar`).
- **UCD 18.0.0** — inventaris karakter dunia (`kamus/00-karakter`).
- **8 gerbang uji hijau** — bukti mutu sinkron disk (`alat/uji_tahap1-7.py`, `alat/uji_e2e.py`).

## Status

Aktif · semua gerbang hijau · P4 (angka README = disk) dijalankan 2026-12-17: 01 = 4.470.199, 07 = 187.666

## Deskripsi repo GitHub (disarankan)

`gh repo edit` tidak dapat dijalankan dari sesi ini (blokir approval), jadi deskripsi berikut dipasang manual di https://github.com/lutherrio25-svg/frasa-romanisasi :

> Kamus dan mesin terjemahan+romanisasi offline TANPA LLM untuk 14 bahasa — 4,47 juta kata, 188rb arti terverifikasi, 8 gerbang uji hijau, bench 0,502 vs paritas Google 0,641

## Riwayat ringkas

| Tanggal | Perubahan |
|---|---|
| 2026-12-17 | Panen SEA PanLex CC0 + ALT CC-BY [07 km/lo/my/tet +15.230]; bench 0,502 (gelombang A2–E2); README sinkron disk; 8 gerbang hijau |
| 2026-12-16 | Gelombang J-2 & O `07-terverifikasi` |
| 2026-12-15 | Impor DK ke `07-terverifikasi` |
| 2026-12-13 | Gerbang tahap 1–7 + e2e hijau |
| 2026-12-10 | Inventaris karakter dunia selesai |

## Lisensi
Lihat `LICENSE`. Kebijakan: **kode = Apache-2.0 murni**; **data = dual-tier** —
tier **Lite 100% permissive** (PanLex CC0 · ALT CC-BY 4.0 · Tatoeba CC-BY 2.0 ·
Wordnet MIT) dan tier **Full** yang menyertakan **CC BY-SA** (JMdict ·
Wiktionary · NIKL) — sah komersial dengan atribusi + ShareAlike untuk data
kamus termodifikasi. Label lisensi per berkas + profil paket lite/full ada di
`manifest_data.json` (dibuat oleh `perawatan/bangun_manifest.py`); berkas
bersumber belum terpetakan ditandai `perlu-verifikasi`.
