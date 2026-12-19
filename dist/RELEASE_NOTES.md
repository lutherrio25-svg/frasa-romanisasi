# Rilis kataid v1.1.0 [data v1.0.0]

Dibangun otomatis oleh `perawatan/kemas_rilis.py`.

## Ringkasan KATAID v1.0.0

**217.147** arti terverifikasi · **ja 81,5%** T1 · **8.421** frasa guru · **3** register gaya · **offline tanpa LLM** · bench **0,540**

## Usulan teks update GitHub Release (v1.0.0)

> **KATAID v1.0.0 — kamus, terjemahan & romanisasi offline TANPA LLM · 14 bahasa**
>
> Mesin terjemahan deterministik yang berjalan sepenuhnya offline — kaskade lookup kamus berlapis, aturan tata bahasa, dan model ngram kelancaran; tanpa LLM dan tanpa jaringan.
>
> - **217.147 arti terverifikasi** (lapisan `07-terverifikasi`, makna tunggal terkurasi)
> - **Cakupan T1 ja 81,5%** (tembus target 80%; en 95,5% · ru 87,3%)
> - **8.421 frasa guru** hasil distilasi OPUS-MT (CC-BY 4.0) — ja +3.048 · tl +1.774 · ru +1.858 · ko +1.741
> - **3 register gaya**: `baku` / `santai` / `gaul`
> - **Offline tanpa LLM** — `TERJEMAH_ONLINE` default OFF
> - **Bench Tatoeba 8 bahasa: 0,540** (BLEU 6,0 · chrF 39,3) — patokan paritas Google 0,641
>
> Aset rilis: wheel `kataid`, arsip data Lite/Full, `SHA256SUMS.txt`. Pasang: `pip install kataid-1.0.0-py3-none-any.whl` atau `python run_all.py` langsung dari repo.

## Aset

| Aset | Isi |
| --- | --- |
| `kataid-1.1.0-py3-none-any.whl` | paket `frasa` (mesin/) — kode Apache-2.0 |
| `kataid-1.1.0.tar.gz` | sdist |
| `frasa-data-lite-v1.0.0.zip` | data lite + manifest_data.json + LICENSE |
| `frasa-data-full-v1.0.0.zip` | data full + manifest_data.json + LICENSE |
| `SHA256SUMS.txt` | checksum seluruh aset |

## Statistik data [dari manifest_data.json, 495 berkas]

| Tier | Berkas | Ukuran | Dir. teratas |
| --- | --- | --- | --- |
| lite | 33 | 35.0 MB | 2 |
| full [seluruh] | 495 | 2.1 GB | 3 |

## Lisensi dual-tier

- KODE (mesin/runner/alat) = Apache-2.0 murni.
- DATA LITE = 100% permissive: 100% permissive: PanLex CC0 · ALT CC-BY 4.0 · Tatoeba CC-BY 2.0 · Wordnet MIT
- DATA FULL = menyertakan CC BY-SA (JMdict · Wiktionary · NIKL): sah komersial dengan atribusi + ShareAlike untuk data kamus termodifikasi

Sebaran lisensi berkas data:

  - cc-by-sa : 336 berkas
  - cc-by : 69 berkas
  - apache-2.0 : 61 berkas
  - unicode-3.0 : 15 berkas
  - mit : 14 berkas

Syarat pemakaian: ikuti LICENSE + label lisensi per berkas di manifest_data.json.
Arsip FULL memuat turunan CC BY-SA — sah komersial dengan atribusi + ShareAlike
untuk data kamus termodifikasi.
