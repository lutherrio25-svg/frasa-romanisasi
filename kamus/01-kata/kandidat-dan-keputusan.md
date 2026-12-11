# Kandidat & Keputusan — antrean verifikasi penutur + format keputusan

> File ini pernah hilang dari disk (tak pernah ter-commit) — **dibangun ulang
> 2026-12-11** dari rujukan 6 dokumen. Isinya = pintu masuk tunggal semua
> "yang menunggu keputusan manusia".

## 1. Antrean verifikasi penutur (riwayat bank-kata, 2026-12-10)

**42 entri** menunggu konfirmasi penutur asli (tl/Filipina 26 · tet/Timor-Leste 16) —
warisan kurasi bank lama (`~~bank-kata/~~` dibuang operator; provenance di
[`sumber-kata.md`](sumber-kata.md)). Entri aslinya berformat `kata = arti usulan`
— sebagian sudah tercakup oleh padanan sah `../03-arti-dan-bukti/`.

## 2. Antrean AKTIF (2026-12-11) — 6 daftar multi-sense

Dihasilkan `../kamus-terjemahan/perbarui_bank.py` untuk bahasa yang **ditahan
di bawah ambang >80%** — isi kolom kanan masing-masing:

| Daftar | Kandidat ambigu | File |
|---|---|---|
| Thai | 1.882 | [`../03-arti-dan-bukti/verifikasi-th-multi-sense.md`](../03-arti-dan-bukti/verifikasi-th-multi-sense.md) |
| Turki | 1.636 | [`../03-arti-dan-bukti/verifikasi-tr-multi-sense.md`](../03-arti-dan-bukti/verifikasi-tr-multi-sense.md) |
| Melayu | 1.512 | [`../03-arti-dan-bukti/verifikasi-ms-multi-sense.md`](../03-arti-dan-bukti/verifikasi-ms-multi-sense.md) |
| Vietnam | 1.007 | [`../03-arti-dan-bukti/verifikasi-vi-multi-sense.md`](../03-arti-dan-bukti/verifikasi-vi-multi-sense.md) |
| Tagalog | 955 | [`../03-arti-dan-bukti/verifikasi-tl-multi-sense.md`](../03-arti-dan-bukti/verifikasi-tl-multi-sense.md) |
| Arab | 505 | [`../03-arti-dan-bukti/verifikasi-ar-multi-sense.md`](../03-arti-dan-bukti/verifikasi-ar-multi-sense.md) |

Plus **100 kata multi-sense Thai Tier-1** terkurasi:
[`../03-arti-dan-bukti/verifikasi-th-multi-sense.md`](../03-arti-dan-bukti/verifikasi-th-multi-sense.md).

## 3. Format keputusan (satu baris per kata)

```
| kata | padanan_lama | DIPUTUSKAN: padanan baru | sumber keputusan | tanggal |
```

- **DIPUTUSKAN** = penutur/operator memilih satu padanan Indonesia (boleh tulis
  sendiri di luar kandidat).
- Setelah diputuskan: baris diangkat ke bank `01-kata` (kolom `Arti`) lewat
  `../kamus-terjemahan/perbarui_bank.py` atau edit langsung, **lalu catat
  keputusannya di sini** (anti-lupa, seperti pola RESOLUSI di `sumber-kata.md`).
- Yang ditandai `—` = tidak dipakai di lirik → tidak perlu diterjemahkan.

## 4. Aturan

1. **Jangan mengarang** — tidak yakin → biarkan kosong, jangan diisi.
2. Setiap keputusan punya **sumber** (penutur asli / operator / referensi).
3. Angka dampak: isi daftar Tier-1 menutup 47–96% token lirik
   (lihat [`../05-perluasan-frekuensi/laporan-cakupan.md`](../05-perluasan-frekuensi/laporan-cakupan.md)).
