# Korpus Lirik (data uji internal)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| lirik LRC ber-waktu multibahasa untuk uji domain lirik [internal] | 204 berkas · ±8.765 baris ber-waktu | uji 2026-12-16: 99,99% baris terromanisasi utuh |

**Sumber / bukti:** lrclib.net API [id rekaman di `sumber.tsv`] — hak cipta milik pencipta masing-masing

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

Kumpulan ±200 lirik LRC (ber-waktu) multibahasa untuk **uji domain lirik**
pada mesin romanisasi Frasa. **Bukan produk, bukan rilis publik.**

## Sumber

- **lrclib.net API publik** (tanpa kunci) — `https://lrclib.net/api/search?q=<artis>`
  lalu ambil `syncedLyrics`. Per-id rekaman tercatat di `sumber.tsv`.
- Skrip pengunduh: `unduh_lirik_lrclib.py` (dapat dijalankan ulang; idempoten
  per berkas `lrc/<kode>-<nnn>.lrc`).
- Catatan teknis: parameter `artist_name` lrclib mengembalikan kosong;
  dipakai `q=` lalu hasil disaring per nama artis.

## Status hak cipta — PENTING

- Lirik lagu adalah **karya berhak cipta milik pencipta/penerbit masing-masing**.
- Berkas di folder ini **TIDAK dilisensikan** oleh kami. Tidak ada klaim lisensi
  apa pun (bukan CC, bukan domain publik). Repo ini tidak menyertakan file
  lirik dalam lisensi repo; data ini hanya untuk **uji internal** pipeline
  romanisasi (apakah baris terromanisasi utuh).
- lrclib.net adalah basis data komunitas; kontribusi lirik di sana mengikuti
  ketentuan masing-masing sumber. Kami hanya mengutip id + URL sebagai provenance.
- **Jangan didistribusikan ulang, jangan dipakai untuk produk komersial,
  jangan dirilis bersama build apa pun.** Bila korpus ini akan dipublikasikan,
  hapus folder `lrc/` dan rujuk hanya `sumber.tsv` sebagai daftar sumber.

## Isi

Format `lrc/<kode>-<nnn>.lrc` (kode bahasa ISO 639-1, urut pengunduhan),
header `[ti]/[ar]/[al]/[by:]` ditambahkan untuk provenance, lalu badan LRC
asli dari lrclib.

| Bahasa | Berkas | Artis (contoh) |
|---|---|---|
| en | 30 | The Beatles, Queen, Adele, Ed Sheeran, Taylor Swift, Coldplay, Bruno Mars, Oasis |
| zh | 30 | 周杰伦, 陈奕迅, 邓丽君, 林俊杰, 王菲, 五月天, 蔡依林, 李宗盛 |
| ja | 30 | 宇多田ヒカル, 米津玄師, あいみょん, YOASOBI, 中島みゆき, Official髭男dism, King Gnu, back number |
| ko | 30 | 아이유, 방탄소년단, 악동뮤지션, TWICE, EXO, 태연, 임영웅 |
| th | 28 | Bodyslam, Potato, Slot Machine, Getsunova, Cocktail, ดา เอ็นโดรฟิน |
| vi | 28 | Sơn Tùng M-TP, Mỹ Tâm, Hà Anh Tuấn, Bích Phương, Đen Vâu, Hồ Ngọc Hà, Phan Mạnh Quỳnh, Hoàng Thùy Linh |
| ms | 28 | Siti Nurhaliza, Faizal Tahir, Hafiz Suip, Elizabeth Tan, Nabila Razali, Dayang Nurfaizah, Khai Bahar, Aiman Tino |

Total 204 berkas / ±8.765 baris ber-waktu (hasil uji 2026-12-16:
**8.764/8.765 baris = 99,99% terromanisasi utuh**; 1 baris ko menyisakan
karakter non-Latin — lihat `sumber.tsv`).

## Uji

```
python laboratorium/korpus-lirik/uji_romanisasi_lirik.py
```

Membaca tiap `lrc/*.lrc` → romanisasi tiap baris via `mesin.romanize` →
menghitung % baris yang keluarannya murni Latin (terromanisasi utuh),
dipecah per bahasa.


**Builder** — `laboratorium/korpus-lirik/unduh_lirik_lrclib.py`
**Gerbang** — `python laboratorium/korpus-lirik/uji_romanisasi_lirik.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau
