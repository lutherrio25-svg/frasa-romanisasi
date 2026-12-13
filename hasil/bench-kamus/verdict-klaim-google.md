# Putusan klaim "1 tingkat di atas Google" — head-to-head domain LIRIK (2026-12-13)

Sumber: `laboratorium/uji/uji_domain_lirik.py --google` (rujukan manusia
LyricsTranslate, baris sejajar, token-F1; Google via endpoint gtx). Laporan
lengkap: `domain-lirik/LAPORAN.md` (lokal — berisi cuplikan lirik).

## Terjemahan lirik — mesin vs Google (bahasa LINGKUP saja)

| Bahasa | n baris | terj mesin | terj Google | Selisih | Putusan |
|---|---|---|---|---|---|
| japanese | 120 | 0,089 | 0,239 | −0,150 | Google |
| korean | 219 | 0,095 | 0,279 | −0,184 | Google |
| russian | 252 | 0,182 | 0,402 | −0,220 | Google |
| chinese | 20 | 0,173 | 0,510 | −0,337 | Google |
| thai | 0 | — | — | — | tak ada baris terj |

**PUTUSAN JUJUR: klaim "1 tingkat lebih baik dari Google Translate" TIDAK
TERBUKTI di terjemahan lirik bebas** — Google unggul 0,15–0,34 di keempat
bahasa uji. Konsisten dengan diagnosis plateau: rujukan lirik = parafraz
manusia; mesin berbasis aturan tak bisa mengejar pilihan frasa manusia.

## Di mana mesin kita MENANG / setara

1. **Romanisasi** (Google tidak menawarkan layanan ini; skor vs rujukan
   manusia): russian **0,564** · chinese (subset Latin, pasca-fix varian)
   **0,999 fairness** · japanese 0,390 · thai 0,302 · korean 0,200.
2. **Kamus bench baku (n=834)**: tren naik 0,398 → 0,415 recall · bigram
   0,094 → 0,109 (dekoder frasa).
3. **Keunggulan struktural** yang tak diukur F1: nama orang/tempat lolos
   utuh (guard), deterministik, offline penuh, tanpa API key, privasi.

## Implikasi strategi (untuk keputusan operator)

- Klaim publik yang JUJUR: bukan "mengalahkan Google Translate" umum, tapi
  "**romanisasi lirik sadar-bahasa terbaik di kelasnya + terjemahan offline
  privat**" (nama utuh, tanpa jaringan).
- Jalur ke target asli tetap terbuka: dekoder frasa tahap-2 (beam segmentasi
  penuh) + data paralel lebih besar — tapi plateau menandakan gap terbesar =
  parafraz, yang butuh data latih frasa-manusia jauh lebih banyak.
- Baris de/es/fa/it/pt/tr sudah dihapus dari dataset & lingkup (di luar 14
  bahasa); baris zh ber-rujukan-sirilik ditangani lewat subset-split di
  `laboratorium/audit/ukur_zh_fairness.py`.
