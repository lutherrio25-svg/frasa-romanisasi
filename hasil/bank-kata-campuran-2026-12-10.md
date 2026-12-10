# Laporan: perluasan bank kata utk campuran Portugis (Tetum) & Spanyol (Tagalog)

Tanggal: 2026-12-10 · Repo: `frasa/` · Commit utama: `2310b87`

## Ringkasan

- Tag **`asal`** dipasang di **semua** entri `kamus_dasar` + `frasa_umum` bank
  **tet** dan **tl** (ms/vi tidak disentuh — tag di sana opsional).
- Bagian **`kata_serap_portugis`** (16 entri) & **`kata_serap_spanyol`** (11
  entri) ditambahkan untuk teks campur / code-switching.
- Engine `terjemah_latin_id` kini memakai `kata_serap_*` **setelah**
  `kamus_dasar` dan **sebelum** memutuskan "tidak diterjemahkan".
- **`bank-kata/daftar_verifikasi.json`** (42 entri) diekspor oleh skrip baru
  `kamus-terjemahan/daftar_verifikasi.py` — siap dikirim ke penutur asli
  Timor-Leste & Filipina.

## 1. Jumlah entri bertag per bahasa

| bahasa | bagian | total | austronesia | portugis | spanyol | campuran |
|---|---|---|---|---|---|---|
| `tet` | kamus_dasar | 241 | 195 | 41 | 0 | 5 |
| `tet` | frasa_umum | 23 | 17 | 1 | 0 | 5 |
| `tl` | kamus_dasar | 377 | 310 | 0 | 53 | 14 |
| `tl` | frasa_umum | 68 | 57 | 0 | 0 | 11 |
| `ms` | (opsional, belum ditag) | 370 | — | — | — | — |
| `vi` | (opsional, belum ditag) | 272 | — | — | — | — |

Tag wajib diisi untuk tet & tl; nilai diizinkan `austronesia|portugis|campuran`
(tet) dan `austronesia|spanyol|campuran` (tl). Entri `portugis`/`spanyol` wajib
punya `arti` non-kosong dan berbeda dari kepalanya (cek struktural).

**Catatan kurasi**: pinjaman Portugis yang juga masuk Indonesia lewat Melayu
tetap ditandai `portugis` (etimologi) — padanan Indonesia tinggal dipakai
langsung (`igreja→gereja`, `eskola→sekolah`, `festa→pesta`); yang khusus
Timor diberi padanan **arti** (`governu→pemerintah`, `prezidente→presiden`).
Kata yang asalnya tidak pasti ditandai `campuran` + `catatan` diawali
`perlu verifikasi` (bukan dikarang sebagai Austronesia/Portugis/Spanyol).

## 2. Isi `kata_serap`

### `tet/bank.json` → `kata_serap_portugis` (16 entri)

| kata | arti | catatan |
|---|---|---|
| `com` | dengan | serapan PT 'com' (dengan) di teks campur |
| `de` | dari | — |
| `dokuntu` | dokumen | bentuk serapan; padanan PT 'documento' |
| `em` | di | — |
| `familia` | keluarga | bentuk sebelum ejaan INL 'família' |
| `favor` | tolong | serapan 'favór' = mohon/tolong |
| `governu` | pemerintah | khusus Timor; padanan arti, bukan bentuk |
| `igreja` | gereja | padanan langsung (gereja juga ada di Indonesia) |
| `não` | tidak | — |
| `obrigado` | terima kasih | bentuk maskulin PT; perempuan 'obrigada' |
| `obrigadu` | terima kasih | bentuk Tetum; juga ada di kamus_dasar |
| `para` | untuk | — |
| `prezidente` | presiden | — |
| `sim` | ya | — |
| `skola` | sekolah | varian ejaan; kamus_dasar memakai 'eskola' |
| `yang` | yang | perlu verifikasi - padanan kemungkinan langsung; konfirmasi penutur |

### `tl/bank.json` → `kata_serap_spanyol` (11 entri)

| kata | arti | catatan |
|---|---|---|
| `din` | juga | varian 'rin' |
| `halimbawa` | misalnya | — |
| `kompyuter` | komputer | juga ada di kamus_dasar |
| `lang` | saja | partikel; sering muncul di teks campur |
| `muna` | dulu | — |
| `pero` | tetapi | serapan Spanyol yang lazim di Tagalog campur |
| `porbisa` | mungkin | perlu verifikasi - bentuk lisan; ejaan dikonfirmasi penutur |
| `salamat` | terima kasih | juga ada di kamus_dasar |
| `sana` | semoga | — |
| `sige` | silakan | dari Sp. sigue = 'ya, lanjut' |
| `talaga` | memang | — |

Urutan lookup engine: `frasa_umum` (longest-match) → `kamus_dasar` →
`kata_serap_*` → biarkan utuh. `kata_serap_*` tidak pernah menimpa
`kamus_dasar`, dan pemakaiannya ditandai `"sumber": "kata_serap"` pada
`entri_dipakai` (transparansi).

## 3. Isi `bank-kata/daftar_verifikasi.json`

Total **42 entri** — per bahasa: `tet` 16, `tl` 26.
Sumber antrean: entri ber-catatan `perlu verifikasi` (10 di tet + 14 di tl,
termasuk 4 entri lama dada/dudu/toos/tu'ur) + entri `asal: campuran`
(10 di tet, 25 di tl) + 2 entri `kata_serap_*` ber-flag. Kategori menumpuk
(ada entri ber-flag sekaligus `asal: campuran`), jadi setelah dedup totalnya
42 entri.
Tiap baris membawa `bahasa`, `nama_bahasa`, `bagian`, `kata`/`frasa`,
`arti_saat_ini`, `asal`, `catatan`, `sumber`, `alasan`.

### Antrean `tet` (16 entri)

| kata | arti saat ini | asal | bagian | alasan | catatan |
|---|---|---|---|---|---|
| `Favór ida` | tolong | campuran | frasa_umum | asal campuran |  |
| `Ha'u la komprende` | saya tidak mengerti | campuran | frasa_umum | asal campuran |  |
| `Ita bele ko'alia Inglés?` | apakah kamu bisa berbahasa Inggris? | campuran | frasa_umum | asal campuran |  |
| `Nia presu hira?` | berapa harganya? | campuran | frasa_umum | asal campuran |  |
| `Obrigadu barak` | terima kasih banyak | campuran | frasa_umum | asal campuran |  |
| `bis` | bus | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal Eropa tidak pasti (bus/ônis/Inggris) |
| `dada` | tarik | austronesia | kamus_dasar | perlu verifikasi | perlu verifikasi - padanan Swadesh 'tarik' |
| `dudu` | dorong | austronesia | kamus_dasar | perlu verifikasi | perlu verifikasi - padanan Swadesh 'dorong' |
| `fase` | cuci | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (bukan padanan langsung PT) |
| `jelu` | es | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (diduga Portugis 'gelo') |
| `kose` | jahit | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (diduga Portugis 'coser') |
| `lafaek` | kutu | austronesia | kamus_dasar | perlu verifikasi | perlu verifikasi - padanan Swadesh 'kutu'; sumber lain menyebut 'buaya |
| `sente` | mencium | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (arti 'mencium' juga diragukan) |
| `toos` | membeku | austronesia | kamus_dasar | perlu verifikasi | perlu verifikasi - padanan Swadesh 'membeku' |
| `tu'ur` | duduk | austronesia | kamus_dasar | perlu verifikasi | perlu verifikasi - padanan Swadesh 'duduk' |
| `yang` | yang | — | kata_serap_portugis | perlu verifikasi | perlu verifikasi - padanan kemungkinan langsung; konfirmasi penutur |

### Antrean `tl` (26 entri)

| kata | arti saat ini | asal | bagian | alasan | catatan |
|---|---|---|---|---|---|
| `gusto kita` | aku suka kamu | campuran | frasa_umum | asal campuran |  |
| `gusto ko` | aku mau | campuran | frasa_umum | asal campuran |  |
| `hindi pwede` | tidak boleh | campuran | frasa_umum | asal campuran |  |
| `kumakanta ako` | aku menyanyi | campuran | frasa_umum | asal campuran |  |
| `maligayang Pasko` | selamat Natal | campuran | frasa_umum | asal campuran |  |
| `miss kita` | aku rindu kamu | campuran | frasa_umum | asal campuran |  |
| `nagtratrabaho ako` | aku bekerja | campuran | frasa_umum | asal campuran |  |
| `nakaraang linggo` | minggu lalu | campuran | frasa_umum | asal campuran |  |
| `pasensya na` | maaf | campuran | frasa_umum | asal campuran |  |
| `pwede ba` | bolehkah | campuran | frasa_umum | asal campuran |  |
| `sunod na linggo` | minggu depan | campuran | frasa_umum | asal campuran |  |
| `bag` | tas | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - pinjaman Inggris 'bag', di luar spanyol |
| `guro` | guru | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (bukan padanan Spanyol 'maestro/do |
| `linggo` | minggu | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (diduga Spanyol 'domingo') |
| `lola` | nenek | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (diduga Spanyol) |
| `lolo` | kakek | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (diduga Spanyol) |
| `payong` | payung | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (diduga Spanyol 'paraguas') |
| `pinto` | pintu | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (bukan padanan langsung 'puerta') |
| `pista` | pesta | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (diduga Spanyol 'fiesta') |
| `pulis` | polisi | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti (Spanyol 'policía' atau Inggris 'p |
| `salamin` | cermin | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti |
| `salapi` | uang | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti |
| `simbahan` | gereja | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti |
| `tinapay` | roti | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti |
| `watawat` | bendera | campuran | kamus_dasar | perlu verifikasi + asal campuran | perlu verifikasi - asal tidak pasti |
| `porbisa` | mungkin | — | kata_serap_spanyol | perlu verifikasi | perlu verifikasi - bentuk lisan; ejaan dikonfirmasi penutur |

## 4. Hasil pemeriksaan

```
python kamus-terjemahan/verifikasi_kamus.py            -> OK (tag asal, urut, nol duplikat, kata_serap sah)
python kamus-terjemahan/daftar_verifikasi.py           -> OK (42 entri ditulis)
python kamus-terjemahan/tests/test_kamus_latin_id.py   -> OK (18 tes, termasuk 3 tes baru)
ruff check kamus-terjemahan/                           -> All checks passed!
ruff check --select F,E9 kamus-terjemahan/             -> All checks passed!
```

Tes baru: `test_asal_tertag_valid`, `test_kata_serap_dipakai_engine`,
`test_daftar_verifikasi_berisi_entri_ragu` (gagal bila ekspor basi).
`bangun_kamus.py` juga diperbaiki agar rebuild **mempertahankan** `asal`,
`catatan`, dan `kata_serap_*` (diuji pada salinan bank: 241/377 entri tetap
bertag, verifikasi copy tetap 0 masalah).

## 5. Commit

- `2310b87` — feat(bank-kata): tag asal, kata_serap (teks campur), antrean
  verifikasi penutur (10 file: 4 bank-kata + 6 kamus-terjemahan).

## 6. Kekhawatiran / sisa pekerjaan

1. **Tag `asal` = penilaian linguistik awal**, bukan hasil kamus etimologi.
   Yang masuk antrean sudah ditandai `campuran`/`perlu verifikasi`, tapi
   entri `portugis`/`spanyol` tetap perlu spot-check penutur (khususnya
   `oda`, `kanta`, `kareta`, `tempu` di tet dan `kanta`, `mantika`, `pista`
   yang tidak masuk daftar ragu).
2. **`lafaek = kutu`** bertentangan dengan sumber lain (Tetum *lafaek* =
   buaya) — sudah ditandai `perlu verifikasi` untuk penutur.
3. **ms/vi belum ditag** `asal` (opsional); bila diperlukan, penilaian harus
   memisahkan pinjaman Arab/Inggris/Portugis dari inti Austronesia.
4. **Antrean belum diverifikasi penutur asli** — 42 entri menunggu konfirmasi
   Timor-Leste/Filipina sebelum status `perlu verifikasi` boleh dihapus.
5. Ruff repo-wide (`ruff check .`) masih punya ~69 temuan lama di file
   di luar cakupan tugas ini (`romanisasi.py`, `common.py`, `bench_tool.py`,
   `hi.py`/`zh.py`/dst.); folder `kamus-terjemahan/` bersih.
