# 01 — KATA (bank kata bermakna)

## Peran TAHAP 4 — LEKSIKON BANK · gerbang `alat/uji_tahap4.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 4 [lookup kaskade bukti]**:
baris Arti `01` = sumber kebenaran lookup; `mesin/` kandidat hanya utk kata TANPA arti bank

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 BANK MENANG** | 5/5 | arti bank [terpercaya] mengalahkan kandidat/lemma sampah — kasus nyata: `абсолютно`->'mutlak' bukan kandidat 'meninggal'; `건설하다`->'membangun' bukan lemma 'pembangunan' |
| **P2 TANPA FABRIKASI** | 6/6 | kata tak dikenal jatuh ke romanisasi / sub-kata sah — **tak pernah menerjemahkan karangan** |
| **P3 HOMOGRAF** | 3/3 | label + arti bank -> diterjemahkan ['เขา'->dia] · label tanpa arti -> romanisasi ['สมชาย'->som chai] · bukan label -> lookup biasa |

> Jalankan: `python alat/uji_tahap4.py`. Hierarki bukti penuh:
> **arti kurasi > glosa-persis > kandidat-POS > kandidat > romanisasi** —
> bank selalu menang atas kandidat; kandidat hanya utk kata tanpa arti bank
> [115.403 baris tumpang-tindih sudah dibersihkan atas dasar ini].


## Peran TAHAP 2 — LEKSIKON · gerbang `alat/uji_tahap2.py` ✅ 14/14 (2026-12-13, diulang pasca-panen kamus luar)

Pada alur mesin, lapisan ini dipakai di **TAHAP 2 [tokenisasi & tameng]**:
kata bank `01` + inventaris `05` menjadi kamus segmentasi greedy utk km/lo/my [tanpa spasi]

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 UTUH** | 361/361 | kata berlabel [nama/toponim/merek] tak boleh terpecah tokenisasi |
| **P2 BERSIH** | 350/350 | tanpa token tanda-kombinasi tercecer [fragmen suku kata] |
| **P3 AMAN** | 14/14 | tameng tak boleh menelan kata umum Latin ['Mere'ka, 'par'k] |

> Jalankan: `python alat/uji_tahap2.py` — kasus dibangun dari data label &
> kalimat 02 sendiri. Pelajaran kunci: batas longest-match tameng **64**
> karakter [nama panjang Thai/Khmer/Burma & nama ber-tanda-hubung Rusia].


**Peran**: bank kata utama — **hanya baris BERMakna** (punya Arti). Mesin
terjemahan membaca kolom Arti untuk semua pasangan bahasa (langsung + arah
terbalik). Kata + Frek penuh (1.513.692 baris) ada di `../05-perluasan-frekuensi/`.

## Format baris

`| № | Kata | Romanisasi | Arti | Frek |` — urut abjad · nomor lanjut antar
file · **maks 20.000 baris/file · tanpa kata terpotong** (aturan operator:
1 file jangan sampai penuh 50.000; kata yang tidak muat dipindah ke file baru).
- **Romanisasi** = output mesin (cache tampilan; buat ulang `../laboratorium/bangun/regen_rom.py`)
- **Arti** = padanan **Indonesia** terkurasi, satu makna tunggal — tier bukti
  tertinggi mesin; jejak bukti di `../03-arti-dan-bukti/`
- **Frek** = peringkat frekuensi korpus (999999 = belum terhitung)

## Isi — 137.610 baris bermakna · 14 bahasa [rapikan 2026-12-13: rom kosong 19.774 diisi · 0 duplikat]

| Bahasa | Baris | Bahasa | Baris |
|---|---|---|---|
| [`indonesian`](indonesian-1.md) (`id`) | 30.069 | [`burmese`](burmese-1.md) (`my`) | 1.033 |
| [`japanese`](japanese-1.md) (`ja`) | 23.496 | [`khmer`](khmer-1.md) (`km`) | 1.056 |
| [`malay`](malay-1.md) (`ms`) | 4.296 | [`tagalog`](tagalog-1.md) (`tl`) | 496 |
| [`chinese`](chinese-1.md) (`zh`) | 11.228 | [`thai`](thai-1.md) (`th`) | 804 |
| [`korean`](korean-1.md) (`ko`) | 16.937 | [`english`](english-1.md) (`en`) | 882 |
| [`vietnamese`](vietnamese-1.md) (`vi`) | 1.183 | [`lao`](lao-1.md) (`lo`) | 211 |
| [`russian`](russian-1.md) (`ru`) | 1.276 | [`tetum`](tetum-1.md) (`tet`) | 209 |

Indonesia = bahasa sasaran (Kata+Frek; Arti dirinya sendiri).

## Alur pertumbuhan (ambang operator: mutu >80%, bukan kuantitas)

1. Kandidat masuk `../03-arti-dan-bukti/mesin/` sebagai **PERLU VERIFIKASI**
2. Lolos ambang terukur / konfirmasi penutur → `../laboratorium/bangun/isi_arti.py` membuat baris baru
3. Ambig → daftar verifikasi (`../laboratorium/perawatan/perbarui_bank.py`) → ulangi langkah 2
4. Baris kosong arti **tidak disimpan** — bank 100% bermakna

## Lain

`sumber-kata.md` — sumber per kata, alur pemasukan, riwayat penggabungan
multi-sumber, dan bagian 5 = antrean & arsip keputusan kandidat.

## Konsumen

`mesin/terjemahan.py` · `alat/uji_terjemahan.py` · `alat/uji_e2e.py` · `alat/deteksi_bocor.py`.
