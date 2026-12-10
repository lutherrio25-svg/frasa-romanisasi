# Bench Silang Akurasi Kamus Melayu (ms) — Referensi Buta

Tanggal: 2026-12-10
Bahasa: Melayu → Indonesia (`frasa/bank-kata/ms/bank.json`)
Alat: `frasa/kamus-terjemahan/bench_kamus.py` (subperintah `extract` / `compare`)

## Metode (BLIND)

Prinsip: referensi harus **independen** dari data pembangun bank. Bank dibangun
dari Wiktionary Swadesh (CC BY-SA 4.0) + kurasi sendiri, sehingga referensinya
adalah **pengetahuan bahasa model (data latih ≠ Wiktionary)** — dan penilaian
buta:

1. **Fase A** — `bench_kamus.py extract --bahasa ms` mengekstrak HANYA daftar
   `kata` (370 baris) ke `bank-kata/ms/_bench_kata.txt`. File ini tidak berisi
   `arti`.
2. **Fase B** — penulis referensi membaca **hanya** `_bench_kata.txt` lalu
   menulis 370 terjemahan Indonesia dari pengetahuan bahasanya sendiri ke
   `bank-kata/ms/_bench_referensi.txt` (`kata = arti`; `?` akhir = ragu).
   **`arti` bank tidak dibuka sama sekali sebelum 370/370 baris referensi
   selesai** — disiplin blind dipatuhi.
3. **Fase C** — hanya setelah referensi lengkap, `bench_kamus.py compare`
   membuka `arti` bank dan membandingkan.

Normalisasi kedua sisi: lowercase, buang tanda baca, buang spasi ganda.
Semua beda dikeluarkan untuk review manual (tidak ada klasifikasi otomatis
"sinonim" — jadi skor kasar, dan review dilakukan jujur terhadap kedua sisi).

## Cakupan

- **370 kata** (seluruh `kamus_dasar` ms) — 370 direferensikan, 0 hilang di
  kedua sisi, 0 ragu-ragu yang gugur (2 kata ditandai `?` pada referensi:
  `garu`, `ludah` — keduanya ternyata benar).
- Frasa_umum (50) tidak ikut bench (fase ini kata dasar saja).

## Skor akurasi

| | |
|---|---|
| Akurasi **sebelum** koreksi bank | **93.51%** (346/370 cocok, 24 beda) |
| Akurasi **sesudah** koreksi bank | **94.59%** (350/370 cocok, 20 beda) |
| Hilang (kata ada di satu sisi saja) | 0 |

Catatan jujur: 4 koreksi bank dilakukan **setelah** review, dan dua di antaranya
(`nipis`, `polisi`) memang terbukti salah lewat bukti eksternal (KBBI, PRPM
DBP), bukan sekadar "agar cocok dengan referensi".

## Ringkasan klasifikasi 24 beda (pra-koreksi)

| Klasifikasi | Jumlah | Kata |
|---|---|---|
| **sama-sama benar** — bentuk imbuhan Indonesia (meN-/ber-) vs kata dasar Melayu | 14 | bakar, belah, bunuh, buru, fikir, gali, garu, gigit, hisap, ludah, potong, pukul, tikam, tiup |
| **sama-sama benar** — sinonim/ragam | 5 | faham (mengerti/paham), kenapa (mengapa/kenapa), mesti (mesti/harus), motorsikal (motor/sepeda motor), percuma (gratis/percuma) |
| **referensi salah** — nuansa | 1 | katil: bank "tempat tidur" benar; referensi "kasur" lebih sempit (= mattress) |
| **bank salah** — DIPERBAIKI | 4 | polisi, nipis, pensel, nafas |

Setelah koreksi tersisa **20 beda**: 19 sama-sama benar + 1 nuansa (katil).

### 4 koreksi bank (commit terpisah)

| kata | bank (lama) | bank (baru) | bukti |
|---|---|---|---|
| `polisi` | polisi | **kebijakan** | Kata teman palsu: Melayu *polisi* = policy/dasar (PRPM DBP: "rancangan tindakan yg telah dipersetujui… asas utk membuat keputusan; ~ kerajaan = dasar kerajaan"); yang dimaksud *polisi* penegak hukum dalam Melayu adalah `polis` (sudah ada entri sendiri). KBBI Indonesia *polisi* = police → terjemahan lama salah. |
| `nipis` | nipis | **tipis** | Melayu *nipis* = adjektiva "tipis". KBBI *nipis* hanya nomina (pohon/buah jeruk nipis) → arti lama salah. |
| `pensel` | pensel | **pensil** | Bentuk baku KBBI = *pensil*; *pensel* ejaan tidak baku. |
| `nafas` | nafas | **napas** | Bentuk baku KBBI = *napas*; *nafas* ejaan tidak baku. |

Meta `catatan_koreksi_bench` ditambahkan ke `bank-kata/ms/bank.json`; tiap entri
yang diperbaiki juga diberi `catatan` alasan.

## 5 beda paling menarik

1. **`polisi` (teman palsu sejati)** — Melayu dan Indonesia sama-sama punya
   kata *polisi*, tapi Melayu *polisi* = "policy", Indonesia *polisi* = "police".
   Bank awalnya menerjemahkan kata-per-kata (salah); sekarang = *kebijakan*.
   Menarik karena menunjukkan bahwa kecocokan ejaan ≠ kecocokan makna.
2. **`nipis` vs `tipis`** — ejaan sama persis dengan ejaan Melayu, tapi KBBI
   *nipis* artinya jeruk nipis. Referensi buta menulis *tipis* tanpa melihat
   bank — dan benar.
3. **`polis` vs `polisi` di bank yang sama** — dua entri berdampingan yang
   dulu keduanya = "polisi". Setelah koreksi mereka akhirnya berbeda makna
   (*polisi* penegak hukum vs *kebijakan*), sesuai kenyataan dua bahasa.
4. **Pola imbuhan: 14 dari 24 beda** — bank konsisten memilih bentuk Indonesia
   yang mengalir (*membakar, membunuh, memotong*), referensi menulis kata dasar
   (*bakar, bunuh, potong*). Keduanya benar; ini bukan error tapi gaya, dan
   justru membuktikan bank mengikuti prinsip "terjemahan yang mengalir".
5. **`katil` = "tempat tidur" vs "kasur"** — satu-satunya beda yang menurut
   review referensi kurang tepat: *katil* = bed, *kasur* = mattress. Bank benar.

## Reproduksi

```
python kamus-terjemahan/bench_kamus.py extract --bahasa ms   # -> _bench_kata.txt
# (tulis _bench_referensi.txt secara blind dari _bench_kata.txt)
python kamus-terjemahan/bench_kamus.py compare --bahasa ms   # -> _bench_hasil.json
python kamus-terjemahan/verifikasi_kamus.py                  # OK
python kamus-terjemahan/tests/test_kamus_latin_id.py         # OK (15 tes)
```

## Hash commit

- `edda9a1` — fix(kamus-ms): koreksi 4 entri salah + meta `catatan_koreksi_bench`
  (commit terpisah, sesuai prinsip)
- `78059ae` — feat(bench): `bench_kamus.py` + `_bench_kata.txt` + `_bench_referensi.txt` + `_bench_hasil.json`
- `83f50f2` — docs(hasil): laporan ini
- `2f6bd88` — docs(kamus-ms): rapikan hitungan meta (19 + 1 nuansa + 4)
- commit penyempurnaan laporan terakhir: lihat `git log -1`
