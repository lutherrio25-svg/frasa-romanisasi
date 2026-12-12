# mesin/ — berkas kandidat padanan (format mesin)

Kandidat **padanan Indonesia** hasil join Wiktionary (kaikki), sense-aligned.
Semua berstatus **PERLU VERIFIKASI** (recall terukur 78% · kandidat tunggal 79%).

- Format: `padanan-kandidat-<lang>-N.jsonl` — satu baris per kata:
  `{"kata", "kandidat": [...], "gloss_en", "sumber", "status"}`
- Aturan: maks 49.999 baris/file, nomor lanjut antar file.
- Dipakai `terjemahan.py` (prioritas 3 dalam kaskade) + `perbarui_bank.py`
  (yang lolos ambang >80% diangkat ke bank `01-kata`).
- Sumber & lisensi: Wiktionary CC BY-SA 4.0 — lihat `../sumber-(dihapus — arsip git)`.
- Angka kualitas: `../../hasil/bench-kamus/(dihapus — arsip git)`.
