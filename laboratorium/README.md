# Kamus-terjemahan — alat kelola bank & bench kamus

Toolkit **offline, tanpa LLM** untuk mengelola data kamus `../kamus/` dan
mengukur kualitasnya. Mesin produknya sendiri ada di `../mesin/`: `romanisasi.py`
(romanisasi) dan `terjemahan.py` (terjemahan rute bank kata + dekoder frasa).

> Sejarah: folder ini pernah berisi engine kamus Latin SEA era `bank-kata/`
> (`kamus_latin_id.py` dkk). **bank-kata dibuang operator 2026-12-10** dan
> alatnya ikut dihapus — datanya kini hidup di bank `../kamus/07-terverifikasi/`
> (137.590 baris, 14 bahasa). Lihat `../kamus/07-terverifikasi/sumber-kata.md`.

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

Semua angka kualitas terkini: `../hasil/bench-kamus/(dihapus — arsip git)`.
