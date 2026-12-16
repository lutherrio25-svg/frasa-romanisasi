# 02 — KALIMAT

## Peran TAHAP 5 — POLA & PERAKITAN · gerbang `alat/uji_tahap5.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 5 [perakitan kalimat]**:
pola S-P-O-Pel-K `02` = hukum perakitan; demonstratif pasca-nomina & urutan target

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 FRASA UTUH** | 5/5 | kolokasi tak boleh tercerai ['rumah sakit' ≠ 'kediaman sakit'] — 21 pasangan `KOLOKASI_ID` mengunci kata & menonaktifkan variasi sinonim |
| **P2 POLA TARGET** | 4/4 | keluaran mengikuti pola bahasa target [ja S-O-V -> id S-P-O; id -> en S-V-O], bukan menyalin sumber |
| **P3 NP UTUH** | 4/4 | demonstratif **pasca-nomina** ['buku ini', bukan 'ini buku'] + menempel sebagai bagian NP |

> Jalankan: `python alat/uji_tahap5.py`. Pelajaran besar tahap ini: kolom
> Arti bahasa Indonesia berisi **varian gaya**, bukan pengganti kata — kata
> asli yang menang ['rumah', bukan 'kediaman']; dan hierarki gol:
> **arti bank > glosa 'to X'** ['book' = nomina bila artinya 'buku'].


## Peran TAHAP 3 — POLA KALIMAT · gerbang `alat/uji_tahap3.py` ✅ (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 3 [penandaan peran]**:
pola S-P-O-Pel-K `02` = hukum perakitan peran; 8 pola baku Indonesia

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 GOL** | 54/61 | verba/kata benda/ganti terdeteksi dari ARTI [basis perakitan peran] |
| **P2 K-AKHIR** | 187/195 | hukum operator: frasa K [di/ke/dari] di akhir atau difronting — **K menyela di tengah = salah**; nilai per klausa |
| **P3 PARTIKEL** | 120/120 | penanda struktural sumber [は/を/는/은/သည်/…] tak boleh bocor ke keluaran |

> Jalankan: `python alat/uji_tahap3.py`. Sisa kegagalan P2 = **kualitas
> terjemahan multi-klausa** [ranah tahap 4/5], bukan cacat penandaan peran —
> dicatat jujur, tidak dipermak.


**Peran**: kalimat contoh per bahasa + peta pola kalimat dunia — bahan uji
mesin dan referensi struktur bahasa.

## Isi — 3.592 kalimat [dihitung dari disk 2026-12-16; 140 di antaranya contoh pola turunan mesin] · 14 file bahasa

`<bahasa>.md` — tiap baris `| № | Kalimat | Romanisasi | Sumber |`. Dua jenis
sumber: **Tatoeba** (CC BY 2.0 FR, atribusi via ID per kalimat) dan
**`Kurasi Sumber Lain` / `disusun (orisinal)`** (kalimat sederhana disusun dari
kosakata `07-terverifikasi`, mengikuti pola Indonesia baku).

| Bahasa | Baris | Bahasa | Baris |
|---|---|---|---|
| english · chinese · indonesian · japanese · korean · malay · tagalog · thai · vietnamese · khmer · russian | 300 | burmese | 194 |
| lao | 50 | tetum | 48 |

### Status audit pola [2026-12-17] — `laboratorium/audit/audit_pola_02.py`

Isi ulang melanggar+ragu selesai: **3.592 kalimat = TAAT 3.503 · MELANGGAR 0 · RAGU 89**.
89 RAGU semuanya berada di **25 baris awal** [kontrak tahap-2, wajib utuh] —
**ditandai, tidak dihapus** [rincian per bahasa di catatan audit tiap file].
Di luar 25 baris awal: **100% TAAT**. Isian baru = korpus-paralel [ID Tatoeba asli]
+ contoh pola turunan mesin sesuai hukum bahasa target [ja/ko S-O-P, my +တယ်,
tl P-S-O ng, lainnya K-di-akhir].
| **Σ** | **3.592** | | |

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

## Audit pola dasar (2026-12-17)

`laboratorium/audit/audit_pola_02.py` menguji **3.592 kalimat** vs hukum pola
[`pola-kalimat-dunia.md`](pola-kalimat-dunia.md): id/ms/tet/th/lo/km/vi/en =
S-P-O-K [K di akhir] · ja/ko = S-K-O-P [verba WAJIB di akhir] · my =
S-K-O-P + akhiran တယ်/မယ်/ပြီ · zh = S-Waktu-Tempat-P-O · ru = S-P-O-K
[fleksibel] · tl = P-S-O-K [predikat depan + penanda ang/ng/sa].

| Hasil | Σ | Keterangan |
|---|---|---|
| TAAT | 2.559 | pola dasar terpenuhi |
| MELANGGAR | 1 | ko #46 bentuk akhir `된` anomali sumber — DITANDAI, tak diperbaiki |
| RAGU | 1.032 | tanya/imperatif/kutipan/topikalisasi/POS tak dikenal — tak dipaksa |

**Perbaikan: 40 baris · dihapus: 0.** Baris "contoh pola turunan mesin
[dari 01]" memakai pola S-P-O untuk semua bahasa — diperbaiki sesuai hukum
target (10 per bahasa): ja/ko `S-P-O → S-O-P` · my `S-P-O → S-O-P + akhiran
တယ်` · tl `S-P-O → P-S-O + penanda ng`. Romanisasi (mesin) di-regenerasi
untuk baris yang berubah. Contoh pelanggaran sebelum perbaikan:
ja `私は 食べる 水` [verba sebelum objek] · ko `나는 먹는다 물` [sama] ·
my `ကျွန်တော် စား ရေ` [verba tengah + tanpa akhiran] ·
tl `ako kumain tubig` [subjek di depan tanpa 'ay'].

> **TOTAL 3.592 kalimat [dihitung dari disk 2026-12-17]** — sumber: Tatoeba [ID per baris] + korpus-paralel [107.709 pasangan].
