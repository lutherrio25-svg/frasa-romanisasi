# 05 — PERLUASAN FREKUENSI

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| inventaris kata+Frek · antrian kandidat perluasan bank | 4.459.192 baris inventaris [turunan penuh dari 01] | tier T1–T3 aktif · antrian menunggu validasi/konfirmasi penutur |

**Sumber / bukti:** turunan `../01-kata/` · frekuensi wordfreq/TNC [lisensi di `../../laboratorium/sumber/`]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

## Peran TAHAP 6 — PERINGKAT FREKUENSI · gerbang `alat/uji_tahap6.py` ✅ 3/3 (2026-12-13)

Pada alur mesin, lapisan ini dipakai di **TAHAP 6 [peringkat & pilih]**:
tier T1-T3 `05` = prioritas pemilihan kandidat saat peringkat

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 FREK MENANG** | 5/5 | antar kandidat sinonim, kata paling lazim yang dipilih ['anak' > 'bocah'] |
| **P2 KUNCI GANDA** | 24/24 | pilihan statistik + arti bank = **terkunci**; beam tak boleh menggeser ke sinonim lain [diuji pada kaskade OFFLINE] |
| **P3 LM BACKOFF** | 5/5 | kalimat alami > kocokan — trigram→bigram→unigram bekerja |

> Jalankan: `python alat/uji_tahap6.py`. Catatan jujur: **jalur daring**
> [resolver online, diizinkan operator] berada di luar cakupan kunci ganda —
> mutunya milik sumber eksternal, di-cache permanen bila berhasil.


## Peran TAHAP 2 — KAMUS SEGMENTASI · gerbang `alat/uji_tahap2.py` ✅ 14/14 (2026-12-13, diulang pasca-panen kamus luar)

Pada alur mesin, lapisan ini dipakai di **TAHAP 2 [tokenisasi & tameng]**:
inventaris `05` = bahan kamus segmentasi km/lo/my + sumber tier T1-T3 saat tokenisasi

| Properti gerbang | Hasil | Yang dijaga |
|---|---|---|
| **P1 UTUH** | 361/361 | kata berlabel [nama/toponim/merek] tak boleh terpecah tokenisasi |
| **P2 BERSIH** | 350/350 | tanpa token tanda-kombinasi tercecer [fragmen suku kata] |
| **P3 AMAN** | 14/14 | tameng tak boleh menelan kata umum Latin ['Mere'ka, 'par'k] |

> Jalankan: `python alat/uji_tahap2.py` — kasus dibangun dari data label &
> kalimat 02 sendiri. Pelajaran kunci: batas longest-match tameng **64**
> karakter [nama panjang Thai/Khmer/Burma & nama ber-tanda-hubung Rusia].


**Peran**: data pendukung & antrian kerja perluasan bank `../07-terverifikasi/`.

| Isi | Keterangan |
|---|---|
| `inventaris-<bahasa>.txt` (14) | **kata + Frek** untuk 14 bahasa (**4.459.192 baris**, turunan penuh dari `01` — dihitung dari disk 2026-12-17) — sumber tier T1/T2/T3, data Frek bank, & kamus segmentasi km/lo/my |
| `kandidat-perluasan.md` | antrian kandidat per bahasa [penilai + Kurasi Sumber Lain] — menunggu validasi/konfirmasi sebelum naik ke bank |

**Alat**: `../../laboratorium/penilai_cakupan.py` — menghitung cakupan lirik
per bahasa dari inventaris + menulis ulang bagiannya di `kandidat-perluasan.md`;
laporan cakupan → `../../hasil/bench-kamus/laporan-cakupan.md`.

**Tier**: T1 Frek ≤ 10.000 (inti lirik) · T2 ≤ 100.000 · T3 sisanya.

**Aturan**: antrian = kerja kecil (maks 50/bahasa per batch + uji), jangan
dinaikkan massal; kenaikan bank hanya lewat ambang terukur / konfirmasi penutur.

> Dihitung dari disk 2026-12-17


**Builder** — `laboratorium/bangun/bangun_05_dari_01.py`

**Gerbang** — `python alat/uji_tahap6.py` · `python alat/uji_tahap2.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

Melengkapi daftar di atas — file yang belum tercantum:

| File | Ukuran |
|---|---|
| `inventaris-burmese.txt` | 237,9 KB |
| `inventaris-chinese.txt` | 7,8 MB |
| `inventaris-english.txt` | 22,4 MB |
| `inventaris-indonesian.txt` | 3,7 MB |
| `inventaris-japanese.txt` | 13,3 MB |
| `inventaris-khmer.txt` | 742,2 KB |
| `inventaris-korean.txt` | 7,9 MB |
| `inventaris-lao.txt` | 528,9 KB |
| `inventaris-malay.txt` | 1,5 MB |
| `inventaris-russian.txt` | 22,2 MB |
| `inventaris-tagalog.txt` | 3,4 MB |
| `inventaris-tetum.txt` | 19,8 KB |
| `inventaris-thai.txt` | 5,2 MB |
| `inventaris-vietnamese.txt` | 1,7 MB |
