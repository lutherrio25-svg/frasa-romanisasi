# 04 — TATA BAHASA (POS · jenis · partikel · ragam)

## Ringkas (fakta disk 2026-12-17)

| Aspek | Nilai |
|---|---|
| Label | **382.951** |
| POS | **1.636.583** |
| Peran di mesin | label-shield (tahap 2), POS & peran (tahap 3), frasa & kolokasi (tahap 5) |

## Sumber & bukti
- Pemerkayaan label bahasa TIPIS 2026-12-17 — sumber lokal saja.
- Penegakan label di `mesin/terjemahan.py` (aturan label-shield).
- Gerbang: `alat/uji_tahap2.py` ✅ (14/14 tameng nama) · `alat/uji_tahap3.py` ✅ · `alat/uji_tahap5.py` ✅.

## Aturan penegakan label (di `mesin/terjemahan.py`)
- Label tidak valid → ditolak/di-shield sebelum tahap frasa.
- POS format mesin ada di `mesin/` (subfolder).

## Status
382.951 label + 1.636.583 POS · sinkron disk 2026-12-17 · gerbang tahap 2/3/5 hijau.
