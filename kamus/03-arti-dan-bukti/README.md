# 03 — ARTI & BUKTI

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| padanan arti per bahasa + jejak bukti + kandidat `mesin/` | padanan 14 bahasa + `mesin/` 166 file · 7.445.807 baris kandidat | hierarki bukti aktif · ambang promosi >80% |

**Sumber / bukti:** Swadesh/kaikki · Tatoeba ber-ID · KBBI · `sumber-arti.md` · `jejak-kurasi.md`

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

## Peran TAHAP 4 — HIERARKI BUKTI · gerbang `alat/uji_tahap4.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 4 [lookup kaskade bukti]**:
`03` menentukan tingkat bukti per kata: jejak Swadesh/kaikki/Tatoeba/kurasi + kandidat `mesin/` berstatus jujur

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 BANK MENANG** | 5/5 | arti bank [terpercaya] mengalahkan kandidat/lemma sampah — kasus nyata: `абсолютно`->'mutlak' bukan kandidat 'meninggal'; `건설하다`->'membangun' bukan lemma 'pembangunan' |
| **P2 TANPA FABRIKASI** | 6/6 | kata tak dikenal jatuh ke romanisasi / sub-kata sah — **tak pernah menerjemahkan karangan** |
| **P3 HOMOGRAF** | 3/3 | label + arti bank -> diterjemahkan ['เขา'->dia] · label tanpa arti -> romanisasi ['สมชาย'->som chai] · bukan label -> lookup biasa |

> Jalankan: `python alat/uji_tahap4.py`. Hierarki bukti penuh:
> **arti kurasi > glosa-persis > kandidat-POS > kandidat > romanisasi** —
> bank selalu menang atas kandidat; kandidat hanya utk kata tanpa arti bank
> [115.403 baris tumpang-tindih sudah dibersihkan atas dasar ini].


**Peran**: padanan arti per bahasa + jejak buktinya. Aturan lapisan ini: arti
**boleh dicatat** tapi **wajib bukti** — sumber+lisensi per entri · padanan
Indonesia via konsep Swadesh/WordNet/glosa Wiktionary · ejaan baku KBBI di
sisi Indonesia · penutur menang atas isi saat verifikasi.

## Isi — padanan per bahasa

| File | Isi |
|---|---|
| `thai.md` · `japanese.md` · `chinese.md` · `russian.md` · `korean.md` | Swadesh 207 + Ucapan (romanisasi mesin) |
| `english.md` | Swadesh 207 + bagian **English (UK)** (20 padanan khas) |
| `malay.md` · `tagalog.md` · `vietnamese.md` | padanan lemma+frasa (612 · 829 · 589) |
| `khmer.md` · `burmese.md` · `lao.md` · `tetum.md` | glosa-persis/Swadesh Wiktionary + turunan arti Indonesia (**1.056 · 1.033 · 478 · 252 baris**, dihitung dari disk 2026-12-15) |
| `padanan-kalimat-tatoeba.md` | **1.783 baris** padanan kalimat ber-ID [rekap di file: 267 seksi awal + 890 seksi tambahan + 626 pasangan korpus-paralel · dihitung dari disk 2026-12-17] (alignmen monotonik: 339 sah jarak 1 + 1.919 kandidat jarak 2–3 **perlu verifikasi penutur**) |
| `padanan-frasa.md` | frasa sumber **≥2 kata** → padanan Indonesia [dari korpus-paralel anti-bocor; mesin: `mesin/frasa-<kode>-N.jsonl` → `_FRASA_BELAJAR`] |
| `jejak-kurasi.md` | arsip jejak pengisian bank (glosa, kandidat, WordNet, Kurasi Sumber Lain) |
| `sumber-arti.md` | fondasi: sumber padanan + koreksi KBBI + batas jujur |
| `verifikasi-thai/malay/japanese/tagalog/vietnamese.md` | **daftar verifikasi penutur** — isi kolom ✍, setiap konfirmasi = satu baris naik ke bank |

## `mesin/` (166 file jsonl · 7.445.807 baris) — kandidat PERLU VERIFIKASI

`padanan-kandidat-*` (kaikki v2, 1.808.591 baris dlm 73 file + omw 530.088 baris, recall 83,5%) + daftar
kandidat per bahasa. Kandidat **bukan padanan resmi** — hanya boleh naik ke
`07-terverifikasi` lewat ambang >80% atau konfirmasi penutur.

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

`mesin/terjemahan.py` (kaskade bukti) · `laboratorium/bangun/isi_arti.py` /
`perawatan/perbarui_bank.py` · `alat/uji_terjemahan.py` · `alat/uji_e2e.py`.


## Artefak turunan 01 [2026-12-15]

- `mesin/status-arti-<bahasa>.jsonl` — SETIAP kata 01 punya status arti
  [TERVERIFIKASI / ada-kandidat / kosong] = peta celah mesin yang bisa
  dikueri. Dibangun `bangun_turunan_01.py` dari 01 + 07 + aliran kandidat.

> Dihitung dari disk 2026-12-17


**Builder** — `laboratorium/bangun/isi_arti.py`

**Gerbang** — `python alat/uji_tahap4.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `indonesian.md` | 1,6 KB |
| `kurasi-lirik-2026-12-11.md` | 12,0 KB |
| `verifikasi-en-multi-sense.md` | 1,3 KB |
| `verifikasi-id-multi-sense.md` | 308 B |
| `verifikasi-ja-multi-sense.md` | 306 B |
| `verifikasi-japanese.md` | 26,6 KB |
| `verifikasi-km-multi-sense.md` | 303 B |
| `verifikasi-ko-multi-sense.md` | 304 B |
| `verifikasi-lo-multi-sense.md` | 301 B |
| `verifikasi-malay.md` | 18,1 KB |
| `verifikasi-ms-multi-sense.md` | 340 B |
| `verifikasi-my-multi-sense.md` | 305 B |
| `verifikasi-ru-multi-sense.md` | 305 B |
| `verifikasi-tagalog.md` | 3,4 KB |
| `verifikasi-tet-multi-sense.md` | 303 B |
| `verifikasi-th-multi-sense.md` | 1,7 KB |
| `verifikasi-thai.md` | 34,3 KB |
| `verifikasi-tl-multi-sense.md` | 714 B |
| `verifikasi-vi-multi-sense.md` | 373 B |
| `verifikasi-vietnamese.md` | 3,6 KB |
| `verifikasi-zh-multi-sense.md` | 305 B |
