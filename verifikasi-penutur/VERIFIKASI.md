# VERIFIKASI.md — Panduan Verifikasi Penutur (200 kata inti × 14 bahasa)

> Tujuan: mengukur akurasi kamus KATAID sebelum klaim cakupan 80%. Uji ini independen dari
> `05-perluasan-frekuensi` — penutur asli memverifikasi arti per kata, lalu hasilnya jadi dasar
> klaim akurasi.

## 1. Cara pakai untuk penutur

1. Buka halaman verifikasi di GitHub Pages:
   `https://lutherrio25-svg.github.io/kataid/verifikasi/`
   (atau buka `docs/verifikasi/index.html` langsung di browser — halaman statis, tanpa login).
2. Pilih bahasa Anda lewat tab di bagian atas (14 bahasa tersedia).
3. Untuk setiap baris (200 kata) tentukan:
   - **✓ benar** — arti kini sudah tepat, atau
   - **salah** — lalu tulis arti yang tepat pada kolom *Koreksi*.
   - Romanisasi/arti bertanda `—` berarti belum ada; isi koreksinya bila Anda tahu.
4. Progres terlihat di counter (`n/200 terisi` untuk bahasa ini, total semua bahasa).
5. Bila selesai (boleh bertahap — jawaban tersimpan otomatis di browser Anda), klik **Salin hasil**.
6. Tempel hasil salinan tersebut ke email/chat yang diberikan operator. Sebutkan juga:
   dialek/register (mis. "Indonesia Jakarta lisan", "Jepang Kansai"), dan bila perlu catatan umum.

Catatan:
- Halaman ini **tidak mengirim data ke mana pun** — hanya menyalin teks ke clipboard Anda.
- Jawaban tersimpan di localStorage browser; jangan bersihkan data browser sebelum mengirim hasil.
- Bila clipboard diblokir browser, halaman menampilkan kotak teks — pilih semua lalu Ctrl+C.

## 2. Cara operator mengumpulkan hasil

1. Kirim tautan halaman ke penutur + satu bahasa yang diminta per penutur (idealnya penutur asli
   bahasa tersebut, satu penutur per bahasa; minimal 2 penutur per bahasa untuk silang-check).
2. Terima potongan teks hasil salin (format baris di bawah) lewat email/chat.
3. Simpan mentahnya apa adanya ke `verifikasi-penutur/masukan/<kode-bahasa>-<nama-penutur>.txt`
   (satu file per penutur; jangan diedit tangan sebelum diolah).
4. Cek kelengkapan: `wc -l` file masukan vs jumlah baris terverifikasi; minta penutur melengkapi
   bila ada kata yang belum diverifikasi.

## 3. Format olah hasil

Setiap baris hasil salin berformat **4 kolom dipisah `|`**:

```
bahasa|kata|benar/salah|koreksi
```

Contoh:

```
id|yang|benar|
id|tak|salah|tidak
ja|水|salah|air (minum), air (encer)
```

Aturan:
- `bahasa` = kode bahasa (`id`, `en`, `ja`, `zh`, `ko`, `ru`, `th`, `vi`, `tl`, `ms`, `km`, `lo`, `my`, `tet`).
- `kata` = kata sumber apa adanya (bisa non-Latin).
- `benar/salah` = tepat satu dari keduanya; kata yang belum diverifikasi TIDAK ikut disalin.
- `koreksi` = arti pengganti bila `salah` (boleh beberapa padanan, dipisah koma); kosong bila `benar`.

Olah dengan Python standar:

```python
import csv, collections
stat = collections.Counter()
koreksi = collections.defaultdict(list)
with open("verifikasi-penutur/masukan/id-budi.txt", encoding="utf-8") as f:
    for row in csv.reader(f, delimiter="|"):
        bahasa, kata, verdict, korek = row
        stat[(bahasa, verdict)] += 1
        if verdict == "salah":
            koreksi[bahasa].append((kata, korek))
akurasi = stat[(lang, "benar")] / (stat[(lang, "benar")] + stat[(lang, "salah")])
```

Laporkan akurasi per bahasa = `benar / (benar + salah)`; daftar `salah` jadi daftar revisi arti
di `05-perluasan-frekuensi`. Klaim cakupan 80% hanya boleh dipublikasikan setelah akurasi
per bahasa dilaporkan apa adanya.
