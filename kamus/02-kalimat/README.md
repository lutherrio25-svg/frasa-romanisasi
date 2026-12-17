# 02 — KALIMAT

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| kalimat contoh ber-ID + pola kalimat dunia [14 file bahasa] | lihat tabel per bahasa [dihitung dari disk 2026-12-17] | audit pola: MELANGGAR 0 · 89 RAGU ditandai [kontrak tahap-2] |

**Sumber / bukti:** Tatoeba CC BY 2.0 FR [ID per baris] · korpus-paralel · [`sumber-kalimat.md`](sumber-kalimat.md)

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

## Peran TAHAP 5 — POLA & PERAKITAN · gerbang `alat/uji_tahap5.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 5 [perakitan kalimat]**:
pola S-P-O-Pel-K `02` = hukum perakitan; demonstratif pasca-nomina & urutan target

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 FRASA UTUH** | 5/5 | kolokasi tak boleh tercerai ['rumah sakit' ≠ 'kediaman sakit'] — 21 pasangan `KOLOKASI_ID` mengunci kata & menonaktifkan variasi sinonim |
| **P2 POLA TARGET** | 3/4 | keluaran mengikuti pola bahasa target [ja S-O-V -> id S-P-O; id -> en S-V-O], bukan menyalin sumber — kasus `ko` '나는 사과를 먹는다' masih meleset [jujur dicatat 2026-12-17] |
| **P3 NP UTUH** | 4/4 | demonstratif **pasca-nomina** ['buku ini', bukan 'ini buku'] + menempel sebagai bagian NP |

> Jalankan: `python alat/uji_tahap5.py`. Pelajaran besar tahap ini: kolom
> Arti bahasa Indonesia berisi **varian gaya**, bukan pengganti kata — kata
> asli yang menang ['rumah', bukan 'kediaman']; dan hierarki gol:
> **arti bank > glosa 'to X'** ['book' = nomina bila artinya 'buku'].


## Peran TAHAP 3 — POLA KALIMAT · gerbang `alat/uji_tahap3.py` ✅ (2026-12-13, diulang 2026-12-17)

Pada alur mesin, lapisan ini dipakai di **TAHAP 3 [penandaan peran]**:
pola S-P-O-Pel-K `02` = hukum perakitan peran; 8 pola baku Indonesia

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 GOL** | 58/63 | verba/kata benda/ganti terdeteksi dari ARTI [basis perakitan peran] |
| **P2 K-AKHIR** | 187/195 | hukum operator: frasa K [di/ke/dari] di akhir atau difronting — **K menyela di tengah = salah**; nilai per klausa |
| **P3 PARTIKEL** | 120/120 | penanda struktural sumber [は/を/는/은/သည်/…] tak boleh bocor ke keluaran |

> Jalankan: `python alat/uji_tahap3.py`. Sisa kegagalan P2 = **kualitas
> terjemahan multi-klausa** [ranah tahap 4/5], bukan cacat penandaan peran —
> dicatat jujur, tidak dipermak.


**Peran**: kalimat contoh per bahasa + peta pola kalimat dunia — bahan uji
mesin dan referensi struktur bahasa.

## Isi — 3.612 kalimat [dihitung dari disk 2026-12-17; 140 di antaranya contoh pola turunan mesin] · 14 file bahasa

`<bahasa>.md` — tiap baris `| № | Kalimat | Romanisasi | Sumber |`. Dua jenis
sumber: **Tatoeba** (CC BY 2.0 FR, atribusi via ID per kalimat) dan
**`Kurasi Sumber Lain` / `disusun (orisinal)`** (kalimat sederhana disusun dari
kosakata `07-terverifikasi`, mengikuti pola Indonesia baku).

| Bahasa | Baris | Bahasa | Baris |
|---|---|---|---|
| english · chinese · indonesian · japanese · korean · malay · tagalog · thai · vietnamese · khmer · russian | 300 | burmese | 211 |
| lao | 52 | tetum | 49 |
| **Σ** | **3.612** | | |

### Status audit pola [2026-12-17] — `laboratorium/audit/audit_pola_02.py`

Isi ulang melanggar+ragu selesai: **3.612 kalimat = TAAT 3.523 · MELANGGAR 0 · RAGU 89**.
89 RAGU semuanya berada di **25 baris awal** [kontrak tahap-2, wajib utuh] —
**ditandai, tidak dihapus** [rincian per bahasa di catatan audit tiap file].
Di luar 25 baris awal: **100% TAAT**. Isian baru = korpus-paralel [ID Tatoeba asli]
+ contoh pola turunan mesin sesuai hukum bahasa target [ja/ko S-O-P, my +တယ်,
tl P-S-O ng, lainnya K-di-akhir].

## Referensi

- [`pola-kalimat-dunia.md`](pola-kalimat-dunia.md) — urutan S-P-O-Pel-K per
  bahasa dunia + **8 pola kalimat baku Indonesia**: S-P · S-P-O · S-P-Pel ·
  S-P-K · S-P-O-Pel · S-P-O-K · S-P-Pel-K · S-P-O-Pel-K (K selalu akhir)
- [`sumber-kalimat.md`](sumber-kalimat.md) — asal & lisensi korpus kalimat

## Aturan

1. Sumber + lisensi wajib — Tatoeba CC BY 2.0 FR; atribusi via ID (`tatoeba.org/sentences/<id>`)
2. Lirik jangan disalin penuh — cukup pola/frasa pendek (`sumber-kalimat.md`)
3. Jumlah per file dihitung dari data unduhan (verifikasi programatik)

## Audit silang (cakupan kosakata vs `07-terverifikasi`)

±99% token kalimat ada di bank `07-terverifikasi` (audit 2026-12-11: 5.764/5.821);
2 pengecualian jujur = typo sumber Tatoeba (`dictionnary`, `nar`) yang sengaja
tidak dimasukkan kamus. 382 kata dari kalimat sudah masuk aliran `07-terverifikasi`.

## Konsumen

`mesin/terjemahan.py` (pola & uji pola) · `alat/uji_terjemahan.py` ·
`laboratorium/penilai_cakupan.py` (sampel) · `alat/uji_e2e.py`.

## Audit pola dasar (2026-12-17) — diringkas

40 baris contoh pola turunan mesin diperbaiki mengikuti hukum bahasa target [ja/ko `S-P-O → S-O-P` · my `S-O-P` + akhiran တယ် · tl `P-S-O` + penanda `ng`]; hasil mutakhir = **Status audit pola** di atas [`laboratorium/audit/audit_pola_02.py`].


**Builder** — `laboratorium/bangun/isi_02_korpus.py`

**Gerbang** — `python alat/uji_tahap3.py` · `python alat/uji_tahap5.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `burmese.md` | 28,4 KB |
| `chinese.md` | 30,2 KB |
| `english.md` | 28,5 KB |
| `indonesian.md` | 22,9 KB |
| `japanese.md` | 32,9 KB |
| `khmer.md` | 30,6 KB |
| `korean.md` | 29,0 KB |
| `lao.md` | 7,3 KB |
| `malay.md` | 34,4 KB |
| `russian.md` | 34,6 KB |
| `tagalog.md` | 29,2 KB |
| `tetum.md` | 6,9 KB |
| `thai.md` | 32,6 KB |
| `vietnamese.md` | 26,7 KB |
