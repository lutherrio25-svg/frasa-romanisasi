# 03 — ARTI & BUKTI

**Peran**: padanan arti per bahasa + jejak buktinya. Aturan lapisan ini: arti
**boleh dicatat** tapi **wajib bukti** — sumber+lisensi per entri · padanan
Indonesia via konsep Swadesh/WordNet/glosa Wiktionary · ejaan baku KBBI di
sisi Indonesia · penutur menang atas isi saat verifikasi.

## Isi — padanan per bahasa

| File | Isi |
|---|---|
| `thai.md` · `japanese.md` · `chinese.md` · `russian.md` · `korean.md` | Swadesh 207 + Ucapan (romanisasi mesin) |
| `english.md` | Swadesh 207 + bagian **English (UK)** (20 padanan khas) |
| `malay.md` · `tagalog.md` · `vietnamese.md` | padanan lemma+frasa (420 · 456 · 349) |
| `khmer.md` · `burmese.md` · `lao.md` · `tetum.md` | glosa-persis/Swadesh Wiktionary (858 · 950 · 211 · 209) |
| `padanan-kalimat-tatoeba.md` | 363 baris padanan kalimat ber-ID (alignmen monotonik: 339 sah jarak 1 + 1.919 kandidat jarak 2–3 **perlu verifikasi penutur**) |
| `jejak-kurasi.md` | arsip jejak pengisian bank (glosa, kandidat, WordNet, kurasi asisten) |
| `sumber-arti.md` | fondasi: sumber padanan + koreksi KBBI + batas jujur |
| `verifikasi-th/ms/ja/tl/vi.md` | **daftar verifikasi penutur** — isi kolom ✍, setiap konfirmasi = satu baris naik ke bank |

## `mesin/` (37 file) — kandidat PERLU VERIFIKASI

`padanan-kandidat-*` (kaikki v2, ±800 rb kandidat, recall 78%) + daftar
kandidat per bahasa. Kandidat **bukan padanan resmi** — hanya boleh naik ke
`01-kata` lewat ambang >80% atau konfirmasi penutur.

## Verifikasi otomatis (2026-12-13)

`../../hasil/bench-kamus/verifikasi-otomatis.md` — 750 baris daftar penutur
dicek terhadap **glosa kaikki penuh** [anotasi Wiktionary]: **142 ✓ terkonfirmasi
sumber luar** [tier gloss-sense, jalur promosi terukur] · 355 `?` glosa beda ·
253 `-` tanpa glosa [tetap menunggu penutur]. WordNet ja/th: silang glosa
mengonfirmasi 7% cocok persis → **tetap di bawah ambang 80%, ditahan jujur**.

## Aturan

1. Setiap entri berbukti & berlisensi · klaim diukur dengan alat
2. Hierarki bukti: arti kurasi ≥ glosa-persis > kandidat-POS > kandidat-1
3. Ambang promosi **>80%** — di bawah itu tetap di `mesin/`, jangan diklaim benar

## Konsumen

`mesin/terjemahan.py` (kaskade bukti) · `laboratorium/isi_arti.py` /
`perbarui_bank.py` · `alat/uji_terjemahan.py` · `alat/uji_e2e.py`.
