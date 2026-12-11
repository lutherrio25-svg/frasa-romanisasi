# Baseline — angka sebelum/sesudah tool romanisasi terpasang

> Catatan 2026-12-11: angka di bawah = titik waktu pemilihan backend (6-Des).
> Angka terkini semua bahasa + mesin terjemahan: `hasil/bench-kamus/LAPORAN.md`.

Angka "SEBELUM" = era pipeline murni `anyascii` (tercatat dari run awal
`bench_tool.py` & `run_all.py`, 6-Des-2026; file `ringkasan_baseline_anyascii.json`
yang disebut di bawah sudah dihapus — arsip di git history). Angka "SESUDAH" = tool menang
benchmark sudah masuk `song-id/lirik.py::_aksara_ke_roman`.

| Bahasa | Backend | SEBELUM | SESUDAH | Delta | Keputusan |
|---|---|---|---|---|---|
| Thailand | pythainlp RTGS **per kata** |0.119|**0.557**|**+0.437**|✅ terpasang (kemenangan terbesar — spasi antar kata = gaya manusia)|
| Rusia | transliterate ISO9/GOST |0.764|**0.851**|+0.087|✅ terpasang (`detej ja ljudej` = persis gaya manusia)|
| Korea | korean-romanizer (RR) |0.695|**0.730**|+0.035|✅ terpasang|
| Arab | aksharamukha ISO233 |0.275|**0.285**|+0.011|✅ terpasang (kecil; recall absolut rendah = gaya vokal manusia belum tertangkap)|
| Hindi | aksharamukha IAST |0.266|0.207|**−0.058**|❌ **DITOLAK** — IAST `tuma` kalah dari gaya lirik `tum` (standar ≠ gaya lirik)|
| Jepang / Tionghoa | pipeline penuh (fugashi / jieba) |0.825 / 0.479|sama|—|baseline|

## Temuan kunci
1. **Spasi antar kata** lebih menentukan daripada tabel transliterasi
   (Thailand: RTGS polos hanya0.126 → RTGS per-kata0.557).
2. **Standar baku ≠ gaya lirik** — bukti Hindi (IAST kalah). Karena itu
   Arab/Thai hanya dipasang SETELAH terbukti menang di benchmark.
3. Pasangan (asli + romanisasi manusia) th/ar harus ditemukan lewat
   discovery (`Genius Romanizations` catalog) — seed tebakan lama =0 pasangan.

## Cara mereproduksi
```bash
python bench_tool.py        # sebelum/sesudah per backend -> hasil/bench.json
python run_all.py           # recall final per bahasa       -> hasil/ringkasan.*
```
> Catatan: `bench.json` yang terakhir berisi era POST-ship (pipeline = tool).
> Angka before/after yang historis ada di tabel di atas + `ringkasan_baseline_anyascii.json`
> (run_all era anyascii: ko0.695, ru0.764, ja0.825, ...).
