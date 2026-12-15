# 05 — PERLUASAN FREKUENSI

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
| `inventaris-<bahasa>.txt` (14) | **kata + Frek** untuk 14 bahasa (**4.337.897 baris**, turunan penuh dari `01` — dihitung dari disk 2026-12-15) — sumber tier T1/T2/T3, data Frek bank, & kamus segmentasi km/lo/my |
| `kandidat-perluasan.md` | antrian kandidat per bahasa [penilai + Kurasi Sumber Lain] — menunggu validasi/konfirmasi sebelum naik ke bank |

**Alat**: `../../laboratorium/penilai_cakupan.py` — menghitung cakupan lirik
per bahasa dari inventaris + menulis ulang bagiannya di `kandidat-perluasan.md`;
laporan cakupan → `../../hasil/bench-kamus/laporan-cakupan.md`.

**Tier**: T1 Frek ≤ 10.000 (inti lirik) · T2 ≤ 100.000 · T3 sisanya.

**Aturan**: antrian = kerja kecil (maks 50/bahasa per batch + uji), jangan
dinaikkan massal; kenaikan bank hanya lewat ambang terukur / konfirmasi penutur.
