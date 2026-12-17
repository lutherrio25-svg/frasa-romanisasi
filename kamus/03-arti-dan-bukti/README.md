# 03 — ARTI & BUKTI

## Ringkas (fakta disk 2026-12-17)

| Aspek | Nilai |
|---|---|
| Baris kandidat mesin | **7.445.833** (7,45 jt · 166 file jsonl) |
| Bukti penutur (Tatoeba) | **57.150** |
| Status kandidat | perlu VERIFIKASI (masuk `07-terverifikasi` hanya setelah lolos) |

## Sumber & bukti
- Padanan per bahasa + kandidat mesin (`mesin/`, 166 file jsonl).
- Bukti penutur Tatoeba (57.150) sebagai hierarki bukti tertinggi.
- Gerbang: `alat/uji_tahap4.py` ✅ (hierarki bukti, 2026-12-17).

## Aturan
- Kandidat ≠ fakta: hanya arti dengan bukti kuat yang naik ke `07-terverifikasi`.
- Hierarki bukti: penutur (Tatoeba) > kamus luar > kandidat mesin.

## Status
7,45 juta baris kandidat · hierarki bukti berlaku · gerbang tahap 4 hijau.
