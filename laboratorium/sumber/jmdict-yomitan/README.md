# Staging: JMdict + JMnedict (Yomitan)

## Sumber
- https://github.com/yomidevs/jmdict-yomitan (rilis `JMdict_english_with_examples.zip` dan `JMnedict.zip`)
- Tanggal panen: 2026-12-17
- Format asal: kamus Yomitan (`term_bank_*.json`, entri berbentuk array `[term, reading, definition_tags, rules, score, glossary, sequence, term_tags]`; contoh kalimat berada di dalam `glossary` sebagai structured-content bertag `data.content == "examples"` — baris pertama kalimat ja, baris berikutnya terjemahan en).

## Lisensi & Atribusi
Data di folder ini diturunkan dari JMdict dan JMnedict, dilisensikan **CC BY-SA 4.0**.
Atribusi: kamus JMdict/JMnedict milik **Electronic Dictionary Research and Development Group (EDRDG)**, disampaikan melalui proyek jmdict-yomitan (yomidevs). Penggunaan wajib mencantumkan atribusi EDRDG dan mempertahankan lisensi CC BY-SA 4.0 (share-alike).

## Isi (hasil panen)
| File | Jumlah | Format | Keterangan |
|---|---|---|---|
| `contoh-ja.jsonl` | **26.673** contoh unik | `{"s","r","sid"}` | `s` = kalimat ja, `r` = terjemahan en (arti), `sid` = id sumber `sequence-idx`. Dari 50.564 grup contoh pada 50.564 entri JMdict; duplikat kalimat Tatoeba antar-entri dibuang (semua contoh punya terjemahan en). |
| `nama-ja.jsonl` | **668.050** nama | `{"kata","jenis","arti","bacaan"}` | `kata` = headword nama, `jenis` = tipe nama JMnedict (place 214.098, unclass 118.793, surname 105.296, fem 87.535, person 53.597, given 51.033, masc 18.706, station 8.270, organization 5.129, work 1.469, company 1.394, product 822, sisanya campuran), `arti` = arti en, `bacaan` = kana. |

## Cara pakai
Baca sebagai JSON Lines (satu objek JSON per baris), encoding UTF-8:

```python
import json
with open("contoh-ja.jsonl", encoding="utf-8") as f:
    for line in f:
        rec = json.loads(line)   # {"s": "...", "r": "...", "sid": "..."}
```

## Catatan
- File zip dan hasil ekstraksi besar (`jmdict/`, `jmnedict/`) sudah dihapus setelah panen untuk hemat disk; panen ulang dengan mengunduh ulang rilis di atas.
- Belum ada integrasi ke kamus/02, 03, 04 — staging ini murni data mentah siap integrasi.
