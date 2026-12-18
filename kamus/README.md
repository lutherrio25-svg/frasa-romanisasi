# Kamus — 8 lapisan data mesin romanisasi & terjemahan

## Ringkas (fakta disk 2026-12-18)

| Lapisan | Isi | Ukuran |
|---|---|---|
| `00-karakter` | huruf · angka · simbol (UCD 18.0.0) | inventaris dunia |
| `01-kata` | **INDUK LEKSIKON** 14 bahasa | **4.530.714 kata** (T1>T2>T3) |
| `02-kalimat` | kalimat taat pola hukum | **96.748 kalimat** |
| `03-arti-dan-bukti` | padanan & kandidat + bukti | **7.518.555 baris jsonl + 307.794 baris md** (167 jsonl) |
| `04-tata-bahasa` | label · POS · partikel | **1.008.594 label + 1.636.583 POS** |
| `05-perluasan-frekuensi` | inventaris frekuensi | **4.530.714** (sinkron 01) |
| `06-kelancaran` | ngram + indeks | **1,1 juta kalimat** |
| `07-terverifikasi` | kunci jawaban makna tunggal | **196.379 arti** (07⊆01) |

## Alur mesin (kaskade deterministik, TANPA LLM)

```
MASUKAN → [00] normalisasi karakter → [04]+[05] tokenisasi & label-shield
        → [01]+[07] frasa-unit & makna tunggal → [02] pola kalimat (14 bahasa)
        → [06] peringkat kelancaran (indeks O(1)) → KELUARAN
```

## Aturan lintas lapisan

- 07 ⊆ 01 (setiap arti terverifikasi punya kata di 01).
- 05 = inventaris 01 (dibuktikan gerbang P2: kosakata per bahasa identik).
- Angka di README = isi file disk (dijaga gerbang P4 `alat/uji_tahap7.py`).
- Jangan dobel aset antar lapisan — lihat `MAPPING.md`, `celah-lapisan.md`, `peta-kata-silang.md`.

## Sumber & bukti
Tatoeba (57.150 bukti penutur), kamus luar (JMDict/Zdic/NIKL/SEALang/GNU/Wiktionary/PyThaiNLP), UCD 18.0.0.

## Status
Semua lapisan sinkron disk 2026-12-18 · 8 gerbang uji SEMUA HIJAU.
