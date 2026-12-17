# Kamus-terjemahan — alat kelola bank & bench kamus

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| alat kelola bank offline: pipeline mutu · regenerasi · bench silang padanan | pipeline ambang >80% · bench extract/compare per bahasa | aktif · seluruh skrip idempoten |

**Sumber / bukti:** Wiktionary kaikki · Swadesh · Tatoeba · wordfreq/TNC [tabel di bawah]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

Toolkit **offline, tanpa LLM** untuk mengelola data kamus `../kamus/` dan
mengukur kualitasnya. Mesin produknya sendiri ada di `../mesin/`: `romanisasi.py`
(romanisasi) dan `terjemahan.py` (terjemahan rute bank kata + dekoder frasa).

> **Riwayat ringkas** — engine kamus Latin SEA era `bank-kata/` dibuang operator 2026-12-10; datanya kini di bank `../kamus/07-terverifikasi/` [jejak: `../kamus/07-terverifikasi/sumber-kata.md`].

## Struktur

```
laboratorium/
├── uji/bench_kamus.py     # bench silang padanan: extract (bank) -> referensi buta -> compare
├── bangun/isi_arti.py        # pengisi kolom Arti bank dari kandidat tunggal (mode --dry)
├── perawatan/perbarui_bank.py   # PIPELINE MUTU: ukur akurasi -> isi yang lolos ambang >80%
│                      #   -> daftar verifikasi penutur utk yang ditahan -> laporan
├── bangun/regen_rom.py       # regenerasi kolom Romanisasi bank dari engine terkini
├── bench/<kode>/      # kerja bench: _bench_kata.txt (aman utk referensi buta),
│                      #   _bench_referensi.txt (ditulis penutur), _bench_hasil.json
├── sumber/swadesh_wiktionary.json   # mentahan parse Swadesh (provenans, CC BY-SA 4.0)
└── README.md
```

## Alur mutu bank (perintah utama)

```
python laboratorium/perawatan/perbarui_bank.py            # ukur + isi + laporan
python laboratorium/perawatan/perbarui_bank.py --dry      # ukur & laporkan saja
python laboratorium/bangun/regen_rom.py [--dry]        # sinkronkan kolom Romanisasi
python laboratorium/bangun/isi_arti.py [--dry]         # isi batch terarah
```

Aturan yang dijalankan pipeline (keputusan operator):
- **Ambang >80%** — akurasi kandidat diukur vs kunci jawaban `../kamus/03-arti-dan-bukti/`
  (padanan berlisensi) sebelum bank boleh menerima isian.
- **Hanya kandidat tunggal** (multi = ambigu → daftar verifikasi penutur).
- **Tier-1** (Frek ≤ 10.000) pakai filter terpilih; **Tier-2** wajib filter ketat
  (kandidat = kata Indonesia nyata).
- Bahasa yang gagal ambang **ditahan** — daftar verifikasi `../kamus/03-arti-dan-bukti/verifikasi-<kode>-multi-sense.md`
  dikeluarkan untuk diisi penutur, bukan diisi mesin.

## Bench silang padanan

```
python laboratorium/uji/bench_kamus.py extract --bahasa ms   # -> bench/ms/_bench_kata.txt
# (penutur menulis bench/ms/_bench_referensi.txt: "kata = arti" per baris)
python laboratorium/uji/bench_kamus.py compare --bahasa ms   # -> bench/ms/_bench_hasil.json
```

`extract` hanya mengeluarkan **kata tanpa arti** (aman untuk blind reference);
kunci bahasa (`--bahasa ms`) dipetakan otomatis ke file bank (`malay-*.md`).

## Sumber + lisensi

| Sumber | Dipakai utk | Lisensi |
|---|---|---|
| Wiktionary (kaikki raw-wiktextract) | kandidat padanan + gloss + POS | CC BY-SA 4.0 |
| Wiktionary *Swadesh lists* | padanan sah awal | CC BY-SA 4.0 |
| Tatoeba bulk export | kunci jawaban kalimat | CC BY 2.0 FR |
| wordfreq 3.1.1 + TNC (PyThaiNLP) | frekuensi bank | Apache-2.0 / CC0-1.0 |

Semua angka kualitas: `../hasil/bench-kamus/` [laporan terakhir dihapus dari git — arsip riwayat].


**Builder** — `laboratorium/bangun/regen_rom.py · laboratorium/bangun/isi_arti.py`
**Gerbang** — `python alat/uji_terjemahan.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau
