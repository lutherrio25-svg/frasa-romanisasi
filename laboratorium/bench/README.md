# Bench — terjemahan offline 834 pasangan Tatoeba

## Ringkas (fakta 2026-12-17)

| Metrik | Nilai |
|---|---|
| Bench terjemahan | **0,496 / 0,483 / 0,148** |
| Pasangan uji | **834** (Tatoeba ber-ID) |
| Target paritas Google | **0,641** |
| sacreBLEU | **3,13** |
| chrF | **35,88** |

## Sumber & bukti
- 834 pasangan ber-ID dari Tatoeba (`../sumber/tatoeba`) — bukti penutur 57.150.
- Hasil tersimpan `hasil/bench.json`; alat: `alat/uji_terjemahan.py`, `alat/bench_tool.py`.

## Cara pakai
```bash
TERJEMAH_ONLINE=0 python alat/uji_terjemahan.py
```

## Status
Skor terkini 0,496 (gelombang A2–E2, 2026-12-17) · masih di bawah target paritas Google 0,641.
