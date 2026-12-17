# Bench — terjemahan offline 834 pasangan Tatoeba

## Ringkas (fakta 2026-12-17)

| Metrik | Nilai |
|---|---|
| Bench terjemahan (8 bahasa) | **0,516 / 0,494 / 0,163** |
| Pasangan uji | **834** (Tatoeba ber-ID) |
| Target paritas Google | **0,641** |
| sacreBLEU | **6,2** |
| chrF | **38,9** |
| Bench 12 bahasa (`--semua`) | **0,421 / 0,382 / 0,123** |

## Sumber & bukti
- 834 pasangan ber-ID dari Tatoeba (`../sumber/tatoeba`) — bukti penutur 57.150.
- Hasil tersimpan `hasil/bench.json`; alat: `alat/uji_terjemahan.py`, `alat/bench_tool.py`.

## Cara pakai
```bash
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py            # 8 bahasa
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py --semua    # 12 bahasa
```

## Status
Skor terkini 0,516 (beam ja/ko + bonus `_skor_seq`, gelombang A2–E2, 2026-12-17) · masih di bawah target paritas Google 0,641.
