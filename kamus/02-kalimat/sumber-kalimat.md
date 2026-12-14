# Sumber Kalimat — fondasi lapisan2 (MENTAH)

Kalimat Tatoeba di file per bahasa **berasal dari sumber berlisensi**.
File [`file bahasa masing-masing [kalimat disusun digabung 2026-12-13]`](file bahasa masing-masing [kalimat disusun digabung 2026-12-13]) = **DISUSUN (orisinal)**
dari kosakata [`../07-terverifikasi/`](../07-terverifikasi/) — bukan karangan tanpa dasar, bukan
kutipan; provenance tercatat di file itu. Setiap file menyebut sumber + lisensi.

##1. Tatoeba (sumber utama — 825 kalimat)

| Komponen | Isi (terverifikasi2026-12-10) |
|---|---|
| API | `tatoeba.org/en/api_v0/search?from=<kode>&sort=created&direction=asc&page=N` — **10 kalaman/halaman** (`limit` diabaikan — paginasi `page`) |
| Kode bahasa | **17 kode Tatoeba** dipakai: ind zsm tgl vie jpn cmn eng rus kor ara tur fra hin tha deu jav sun — `ms` = **`zsm`** (bukan `msa` — kode `msa/bug/mak` diabaikan API → sampah acak) |
| **Urutan** | `sort=created&direction=asc` — **wajib**: urutan default = sampah pendek (`'Nurse!'`, `'Dw.'`) |
| **Filter (mentah)** | multi-kata + panjang12–220 · skrip **tanpa spasi** (`jpn/cmn/tha`) = panjang saja · **kolom `translations` TIDAK disalin** (aturan MENTAH) |
| Lisensi | **CC BY2.0 FR** (+CC0 utk sebagian) — atribusi per kalimat via **ID** (`tatoeba.org/sentences/<id>` = jejak penulis) |

##2. Kalimat disusun dari kosakata 07-terverifikasi (orisinal — 150 kalimat)

| Komponen | Isi (terverifikasi2026-12-10) |
|---|---|
| Bahan | **kosakata `07-terverifikasi`** (Swadesh 207 + frekuensi) = referensi UTAMA — kata isi wajib dari sana |
| Verifikasi | **362 rujukan kata** dicek programatik ke `07-terverifikasi/<bahasa>.md` — SEMUA lulus |
| Isi | 150 kalimat sederhana · 12 bahasa lingkup saat datanya masuk · 10/bahasa · pola = [`pola-kalimat-dunia.md`](pola-kalimat-dunia.md) |
| Lisensi | penyusunan orisinal 2026-12-10 — Apache-2.0 (ikuti repo); kata = lisensi sumber aslinya |
| Batas | kata perekat (partikel/artikel/kopula) boleh di luar daftar · bentuk terinfleksi = turunan lemma |

##3. Sumber lain — status jujur

| Sumber | Status |
|---|---|
| UDHR (unicode.org) | indeks tak terbaca otomatis (0 link mentah) — `menyusul` bila perlu |
| ~~`../../bank-kata/*/frasa_umum`~~ (218 frasa, DIBUANG) | riwayat — tak disalin ke sini |
| ~~`../../bank-kata/*/_bench_referensi.txt`~~ (DIBUANG) | **material proyek** — ditulis model saat bench (bukan sumber eksternal); jujur dicatat, bukan klaim "sumber" |
| Lirik lagu | **LARANGAN**: jangan menyalin lirik penuh — cukup pola/frasa pendek sebagai contoh (aturan di README lapisan) |

##3. Yang BELUM ada (menyusul)
- Bahasa lokal tanpa dukungan Tatoeba: **bug · mak · mui · bew · osi** (kode
  tak ada di API → tak ada kalimat, bukan kebetulan)
- Terjemahan kalimat → lapisan `03-arti-dan-bukti`

## Sitasi
- Tatoeba — sentences CC BY2.0 FR · `tatoeba.org`
- ID per kalimat tercatat di tiap file bahasa (jejak atribusi)
