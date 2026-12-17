# bench/ — kerja bench silang padanan (laboratorium)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| workspace bench silang padanan per bahasa [referensi buta] | 3 berkas per bahasa [_bench_kata · _bench_referensi · _bench_hasil] | referensi buta menunggu penutur |

**Sumber / bukti:** bank `../../kamus/07-terverifikasi/` [sampel urut Frek]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

Workspace `laboratorium/uji/bench_kamus.py` per bahasa:

- `_bench_kata.txt` — sampel kata uji dari bank `07-terverifikasi` (urut `Frek`),
  **tanpa arti** — aman diberikan ke penulis referensi buta.
- `_bench_referensi.txt` — referensi BUTA (`kata = arti` per baris), ditulis
  penutur/manusia — **jangan dibaca mesin sebelum compare**.
- `_bench_hasil.json` — hasil uji per kata (ditulis `compare`).

Alur: `python laboratorium/uji/bench_kamus.py extract --bahasa ms` →
isi referensi → `python laboratorium/uji/bench_kamus.py compare --bahasa ms`.


**Builder** — `laboratorium/uji/bench_kamus.py`
**Gerbang** — `python alat/uji_terjemahan.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau
