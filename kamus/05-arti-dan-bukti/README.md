# Lapisan5 — Arti + Bukti — MENYUSUL (fase terjemahan, belum dikerjakan)

**Pertanyaan: artinya apa, dan bagaimana kita tahu?**

## Isi
- Padanan arti per kepala kata + jejak sumber (KBBI, PRPM DBP, Wiktionary
  CC BY-SA, kurasi sendiri) — format ada di `../bank-kata/<kode>/bank.json`
  (field `arti`, `sumber`, `catatan`).
- Bukti tambahan: PRPM/KBBI untuk kata ambigu (contoh penemuan bench:
  Melayu `polisi` = kebijakan, bukti PRPM — bukan polisi penegak hukum).

## Aturan
- Setiap entri PUNYA sumber (atau label `kurasi sendiri`).
- Ragu → jangan masuk ATAU tandai `perlu verifikasi`.
- Bench silang (`../kamus-terjemahan/bench_kamus.py`) = alat uji lapisan ini.
