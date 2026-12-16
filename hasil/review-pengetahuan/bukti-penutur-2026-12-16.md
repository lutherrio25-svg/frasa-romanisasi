# Bukti Penutur Asli Berlisensi Terbuka — 2026-12-16

Konteks: bench frasa 0,454 (target paritas Google ≥0,641). Riset ini mencari sumber
bukti "penutur asli" yang **lisensinya terbuka** untuk th/km/tl/en/zh/my/vi/ms/lo.

Prinsip label (jujur): seluruh baris di bawah berlabel **"bukti penutur asli via X"**
— artinya bukti berasal dari kontribusi/atribusi penutur asli pada sumber X, **bukan
verifikasi penutur**. Tidak ada klaim bahwa kalimat diverifikasi kepenuturannya.

## Tabel sumber

| Sumber | Lisensi | Jumlah bukti per bahasa | Label jujur |
|---|---|---|---|
| **Tatoeba sentences** (koleksi lokal `laboratorium/korpus-paralel/*.jsonl`, pasangan kalimat dengan `sid` = ID kalimat Tatoeba) | **CC BY 2.0 FR** (aman untuk dikombinasikan; wajib atribusi) | th 1.123 · km 589 · tl 2.542 · en 41.789 · zh 7.273 · my 207 · vi 2.368 · ms 1.424 · lo 35 (total 57.150 pasangan). Tambahan dump Tatoeba: th +132 · tl +188 · vi +174 · ms +81 · zh +594 | bukti penutur asli via kalimat Tatoeba (ditulis kontributor penutur asli) — **bukan verifikasi penutur** |
| **Wiktionary** usage examples / kutipan (via API MediaWiki: `action=parse` wikitext entri, atau Wikimedia Enterprise Wiktionary API) | **CC BY-SA 4.0 + GFDL** (dual-license; ShareAlike — pisahkan dari kode, atribusi wajib) | Belum diekstrak ke korpus lokal; API tersedia. Ketersediaan entri+contoh penggunaan: kuat untuk en/zh/th/vi/ms; kutipan/usage-example untuk km/lo/my/tl sebagian besar ada di en.wiktionary (edisi Wiktionary lokal untuk tl/km/lo kecil) | bukti penutur asli via contoh penggunaan/kutipan Wiktionary (dikurasi komunitas) — **bukan verifikasi penutur** |
| **SEAlang Library** (dict+corpus Thai, Lao, Khmer, Malay, Vietnamese, Tagalog, dll.) | **Tidak jelas / belum terverifikasi sebagai terbuka** — pendanaan US-DoE TICFIA, beberapa daftar pihak ketiga mencatat "check terms"/"SIL (verify)". Jangan dimasukkan ke pipeline sebelum teks lisensi dikonfirmasi | Th/Lao/Khmer/Malay/Viet/Tagalog corpus ada (jumlah belum diekstrak) | **HOLD** — bukti penutur asli via korpus SEAlang hanya jika lisensi terbuka terkonfirmasi |
| **Từ điển Lạc Việt** (Lạc Việt Informatics / mtdict) | **Restriktif (komersial, proprietary)** — tidak ditemukan lisensi terbuka; hanya muncul sebagai bundel konversi pihak ketiga tanpa lisensi sumber terbuka | — | **JANGAN dipakai** — lisensi tidak terbuka |
| **DICT-PNTL** (dicari sebagai kamus editorial Tagalog/Filipino berlisensi terbuka) | **Tidak ditemukan** — pencarian tidak menemukan repositori/proyek "DICT-PNTL" dengan lisensi terbuka yang dapat diverifikasi | 0 (tidak terverifikasi) | **tidak dapat diklaim** — sumber tidak terverifikasi |
| Kamus editorial native lain (rujukan positif vi: Hồ Ngọc Đức "Free Vietnamese Dictionary Project" = GNU GPL; vntk/dictionary = MIT; minhqnd dictionary = CC BY-SA 4.0, tapi sebagian contoh kalimat dihasilkan AI) | Terbuka (GPL/MIT/CC BY-SA) | vi (definisi; contoh kalimat sebagian AI-generated → **bukan bukti penutur asli**) | bukti leksikal editorial native via kamus GPL/MIT — contoh kalimatnya **bukan bukti penutur asli** |
| ORST (Thai) · DBP (Malay) · KWF (Filipino) | **Restriktif (dikecualikan sesuai aturan)** | — | **JANGAN dipakai** |

## Ringkasan temuan

1. **Tatoeba = satu-satunya sumber bukti penutur asli berlisensi terbuka yang sudah
   tersedia lokal**, dengan cakupan penuh 9 bahasa (57.150 pasangan kalimat; lo hanya 35 —
   celah terbesar, disusul my 207 dan km 589). Lisensi CC BY → aman digabung.
2. **Wiktionary** adalah kandidat ekspansi berikutnya (CC BY-SA 4.0 + GFDL, contoh
   penggunaan/kutipan nyata, akses API tanpa login). Konsekuensi: ShareAlike — data
   turunan harus tetap CC BY-SA dan dipisah dari kode berlisensi lain.
3. **SEAlang ditahan** (lisensi belum terverifikasi terbuka); **Lạc Việt dan
   ORST/DBP/KWF dikecualikan** (restriktif); **DICT-PNTL tidak terverifikasi** — tidak
   boleh diklaim sebagai bukti.
4. Semua label memakai frasa "bukti penutur asli via X" dan tidak ada satu pun yang
   mengklaim "verifikasi penutur".

Sumber rujukan lisensi: Wiktionary:Copyrights (CC BY-SA 4.0 + GFDL); Wikimedia
Enterprise Wiktionary API docs; catatan lisensi SEAlang pihak ketiga (khmer-tokenizer
RESEARCH.md: "check terms"); README/ATTRIBUTION minhqnd & viet-yomitan (untuk status
Lạc Việt dan kamus vi).

_Dibuat tanpa commit; tidak ada perubahan pada `kamus/`._
