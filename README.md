# FRASA — Kamus, terjemahan & romanisasi offline TANPA LLM · 14 bahasa

## Ringkas (fakta disk 2026-12-18)

| Metrik | Nilai |
|---|---|
| Kata (`01-kata`) | **4.530.714** (terurut T1 **100.210** > T2 **247.018** > T3 **4.183.486**) |
| Arti terverifikasi (`07`) | **212.289** makna tunggal (07⊆01) |
| Kalimat (`02`) | **96.748** (taat pola hukum) |
| Baris kandidat mesin (`03`) | **7.518.555** jsonl + **307.794** baris kandidat md (glosa·WSD·frasa) |
| Label + POS (`04`) | **1.008.594** label + **1.636.583** POS (ja label **641.232**) |
| Inventaris frekuensi (`05`) | **4.530.714** (sinkron 01) |
| Ngram kelancaran (`06`) | unigram **60.000** + bigram **167.905** + trigram **1.022.398** · kosakata-01 **4.530.714** (sinkron 01) |
| Hukum pola | 14 bahasa |
| Bench terjemahan (834 pasangan Tatoeba) | **0,541 / 0,518 / 0,169** (8 bahasa, BLEU 6,3 · chrF 39,5) · 12 bahasa `--semua` **0,465 / 0,423 / 0,141** — target paritas Google **0,641** |
| sacreBLEU / chrF | **6,3 / 39,5** |
| Gerbang uji | **8** (`uji_tahap1`–`7` + e2e) — **SEMUA HIJAU** |
| Bukti penutur (Tatoeba) | **57.150** |
| Lirik domain | **204** |

Mesin bekerja **TANPA LLM** — kaskade deterministik: label-shield → frasa-unit → lematisasi 15 bahasa → chunk reorder ja/ko/my → indeks O(1). Beam ja/ko aktif · bonus `_skor_seq` · bench `--semua` (12 bahasa). WSD **ON** [PMI 3,2, `FRASA_WSD=0` mematikan] · uroman gated OFF.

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
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py            # 8 bahasa
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py --semua    # 12 bahasa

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

Aktif · semua gerbang hijau · P4 (angka README = disk) dijalankan 2026-12-18: 01 = 4.530.714 (T1 100.210 · T2 247.018 · T3 4.183.486) · 02 = 96.748 · 07 = 212.289 · 03 = 7.518.555+307.794 · 04 label = 1.008.594 · 05 = 06 kosakata = 01 · manifest lite 20,08 MB / full 1.724 MB

## Deskripsi repo GitHub (disarankan)

`gh repo edit` tidak dapat dijalankan dari sesi ini (blokir approval), jadi deskripsi berikut dipasang manual di https://github.com/lutherrio25-svg/frasa-romanisasi :

> Kamus dan mesin terjemahan+romanisasi offline TANPA LLM untuk 14 bahasa — 4,47 juta kata, 212rb arti terverifikasi, 8 gerbang uji hijau, bench 0,541 vs paritas Google 0,641

## Riwayat ringkas

| Tanggal | Perubahan |
|---|---|
| 2026-12-18 | **Gelombang T1-80 tahap-2**: glosa tersaring ketat + sumber diperluas [padanan-kandidat · omw · kandidat-online] via `bangun_kurasi_t1_80.py --bahasa` — 07 +15.910 [th +1.047 · zh +4.297 · en +6.167 · ko +1.366 · ru +3.033]; cakupan T1 th 59,8→70,3% · zh 19,6→62,6% · en 33,8→95,5% · ko 41,7→55,4% · ru 57,0→87,3% · ja 63,9% [≥60% tak diserang]; gap tanpa glosa: th 2.971 · zh 3.740 · en 450 · ko 4.460 · ru 1.272; rantai `dedupe_07` → `bangun_01` → `bangun_05` → `bangun_turunan_01` sinkron; bench 8 bhs 0,541/0,518/0,169; gerbang tahap7 & e2e hijau |
| 2026-12-18 | **Tahap B**: 3 skrip perawatan baru [`tambal_label_sea` · `promosi_kandidat_80` · `sinkron_audit_lapisan`] — label-shield SEA +7.289 (km 3.066 · lo 3.334 · my 2.613 · tet 318); promosi kandidat lolos gerbang >80% **+0** (th tertahan 72,1% · tl 70,8% — semua < ambang); irisan 05∩01 175.820 · 04∩01 27.697 · 03∩01 46.599; rantai `dedupe_07` → `bangun_01` → `bangun_05` → `bangun_turunan_01` sinkron; README = disk; gerbang tahap7 & e2e hijau |
| 2026-12-17 | Sinkron penuh rantai 01→07 [`dedupe_07` → `bangun_01_semua` → `bangun_05_dari_01` → `bangun_turunan_01`] pasca-panen kering +943rb: 01 = 4.530.714 (T1 100.210 · T2 247.018 · T3 4.122.971) · 02 = 90.559 · 03 = 7.456.840 jsonl + 306.283 kandidat · 04 label 1.001.359 (ja 641.236, ikut naik dgn 618rb nama baru) + POS 1.636.583 · 05 & kosakata-06 = 01 · 07 = 196.379 · cakupan-pos ja 632.937 = 01 ja · 8 gerbang uji hijau |
| 2026-12-18 | LM re-weight percakapan x3 + Tatoeba-penuh 28.532 kalimat ind + WSD ON [PMI 3,2] + data-en frasa/kolokasi — bench 8 bhs 0,542/0,519/0,169 [BLEU 6,4] · 12 bhs 0,465/0,423/0,141 |
| 2026-12-17 | Panen kering sumber [`panen_kering.py`, idempoten]: JMdict staging -> 02 ja +26.665 · 03 kandidat WSD +26.673 · 04 label ja +618.354; ALT -> korpus-paralel+02 km/lo/my +60.282; kamus-luar -> 03 kandidat glosa +211.338; panlex sisa +0 bersih (varian nkey sudah masuk); rantai turunan + gerbang tahap7 & e2e hijau |
| 2026-12-17 | Panen SEA PanLex CC0 + ALT CC-BY [07 km 5.023 · lo 3.979 · my 3.967 · tet 5.916 = +16.885]; bench 0,542 (beam ja/ko + `_skor_seq`, gelombang A2–E2); README sinkron disk; 8 gerbang hijau |
| 2026-12-16 | Gelombang J-2 & O `07-terverifikasi` |
| 2026-12-15 | Impor DK ke `07-terverifikasi` |
| 2026-12-13 | Gerbang tahap 1–7 + e2e hijau |
| 2026-12-10 | Inventaris karakter dunia selesai |

## Lisensi
Lihat `LICENSE`. Kebijakan: **kode = Apache-2.0 murni**; **data = dual-tier** —
tier **Lite 100% permissive** (PanLex CC0 · ALT CC-BY 4.0 · Tatoeba CC-BY 2.0 ·
Wordnet MIT) dan tier **Full** yang menyertakan **CC BY-SA** (JMdict ·
Wiktionary · NIKL) — sah komersial dengan atribusi + ShareAlike untuk data
kamus termodifikasi. Label lisensi per berkas + profil paket lite (30,60 MB) / full (1.853 MB) ada di
`manifest_data.json` (dibuat oleh `perawatan/bangun_manifest.py`); berkas
bersumber belum terpetakan ditandai `perlu-verifikasi` (lihat peta sumber di bawah).

**Peta sumber → lisensi** (jejak nama berkas · header berkas · `kamus/MAPPING.md` · `kamus/03-arti-dan-bukti/sumber-arti.md` · `kamus/02-kalimat/sumber-kalimat.md`), dicatat di `manifest_data.json` sebagai `sumber_lisensi`:

| Pola berkas | Sumber asal | Lisensi |
|---|---|---|
| `padanan-kandidat-*` | kaikki/Wiktionary | CC BY-SA 4.0 |
| `kamus-luar-*` | Wiktionary StarDict / kamus Chuon Nath | CC BY-SA 4.0 |
| `ibm1-*` · `pilihan-*` | turunan korpus Tatoeba | CC BY 2.0 |
| `frasa-*` | turunan korpus | CC BY 2.0 |
| `status-arti-*` · `cakupan-pos-*` | turunan buatan sendiri | Apache-2.0 |
| tabel `00-karakter/` | CLDR + UCD 18.0.0 | Unicode License v3 |
| `01-kata/` · `inventaris-*` · `kosakata-01-*` | turunan campuran: korpus + kamus luar + kandidat kaikki | CC BY-SA 4.0 (syarat terkuat) |
| `04-tata-bahasa/*.md` · `07-terverifikasi/` | Wiktionary Swadesh + bukti Tatoeba/PanLex/ALT | CC BY-SA 4.0 |
| `README*` · `normalisasi-*` · `kandidat-perluasan` | penyusunan orisinal repo | Apache-2.0 |

Berkas yang sumbernya **benar-benar tak tercatat** tetap ditandai `perlu-verifikasi` (jujur, tidak dikarang) — saat ini hanya ngram korpus internal di lapis 06 beserta turunannya, karena asal korpusnya belum punya rujukan/lisensi.