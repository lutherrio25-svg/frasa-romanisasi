# mesin/ — data turunan lapisan 03 (padanan & kandidat)

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| turunan kandidat & padanan [jsonl, dibangun skrip — jangan diedit tangan] | 166 file · 7.445.807 baris | kandidat PERLU VERIFIKASI · konsolidasi & dedupe otomatis |

**Sumber / bukti:** kaikki v2 · OMW/WordNet · CEDICT · resolver daring [tabel prefix di bawah]

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

Dibangun oleh skrip `laboratorium/panen/` + `bangun/` — **jangan diedit tangan**.
Konsolidasi otomatis: `perawatan/rapikan_mesin_03.py` [cap 49.999 baris/file,
aturan operator; dedupe baris persis].

Isi disk (dihitung 2026-12-17): **166 file jsonl · 7.445.807 baris** —
`padanan-kandidat-*` 73 file · 1.808.591 baris · `omw-*` 530.088 baris.

## Keluarga file [prefix = cara pembaca memindai — jangan ganti nama]

| Prefix | Isi | Pembaca |
|---|---|---|
| `padanan-kandidat-<bhs>-N.jsonl` | kandidat PERLU VERIFIKASI dari glosa+padanan Wiktionary | `muat()` [tier kandidat] · gerbang >80% |
| `padanan-en-<bhs>-N.jsonl` | pasangan hub EN→bahasa [bahan peta en2id] | `panen_kandidat_3` |
| `omw-<bhs>-N.jsonl` | kandidat reference WordNet/OMW | alat ukur · promosi_wordnet |
| `kandidat-online-<bhs>-N.jsonl` | hasil resolver daring [kunci ganda] | `muat()` [pilihan] |
| `cedict-chinese-N.jsonl` | padanan CEDICT zh | panen_kamus_luar |
| `frasa-<kode>-N.jsonl` | frasa sumber 2-4 kata -> padanan Indonesia [korpus-paralel anti-bocor, kunci = tokenisasi dekoder] | `_FRASA_BELAJAR` [beam frasa tahap-2] |
| `online-cache.json` | cache resolver daring [inkremental] | `_cari_online` |

## Aturan
1. Satu baris = satu kata + kandidatnya; **baris duplikat tidak ditambah** —
   konsolidasi dedupe otomatis, tapi pembangun juga harus merge-inkremental.
2. Baris kandidat untuk kata yang SUDAH di bank 01 = **kunci kalibrasi
   gerbang >80%** — JANGAN dihapus [lihat `kamus/peta-kata-silang.md`].
3. Penomoran bagian `-N` bisa berubah saat konsolidasi; pembaca memindai
   prefix, bukan nomor — aman.


## Matriks cakupan [audit 2026-12-17]

| Keluarga | Punya data | Kosong | Kenapa |
|---|---|---|---|
| padanan-kandidat | 14 bahasa | — | id/en kini terisi; semua kandidat tetap PERLU VERIFIKASI |
| cedict | zh | selain zh | by design — kamus Mandarin |
| omw | en · ja · zh · th · ms | ko · vi · tl · ru · km · lo · my · tet | **sumber OMW memang tidak memuat bahasa itu** [fakta sumber, bukan gagal panen] |
| kandidat-online | 8 bahasa | en · id · km · lo · my · tet | cache tumbuh saat runtime; pemanasan butuh kuota MyMemory [lihat bawah] |

### Batas resolver daring [keyless]
- Wiktionary API: cakupan per bahasa tipis [kadang kosong utk kata umum].
- MyMemory: **kuota gratis harian** — saat habis semua panggilan nihil
  [pesan warning TIDAK dicache, sesuai desain]. Pemanasan cache ulang:
  `panen/panen_cache_daring.py` [idempoten, santun 0,4s/call].

> Dihitung dari disk 2026-12-17


**Builder** — `laboratorium/panen/panen_kandidat_3.py`
**Gerbang** — `python alat/uji_tahap4.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar berkas (sinkron disk 2026-12-17)

| Pola | Contoh | Ukuran total | Isi |
|---|---|---|---|
| `cedict-chinese-N.jsonl` | `cedict-chinese-1.jsonl` | 3,1 MB | padanan CEDICT zh |
| `frasa-<kode>-N.jsonl` | `frasa-en-1.jsonl` | 15,5 MB | frasa sumber 2-4 kata -> padanan Indonesia |
| `frasa-id.jsonl` | `frasa-id.jsonl` | 1,7 KB | frasa sumber id -> padanan Indonesia [tanpa nomor bagian] |
| `ibm1-<bhs>.jsonl` | `ibm1-en.jsonl` | 2,1 MB | model IBM1 per bahasa |
| `kamus-luar-<bhs>.jsonl` | `kamus-luar-burmese.jsonl` | 59,8 MB | impor kamus luar per bahasa |
| `kandidat-online-<bhs>-N.jsonl` | `kandidat-online-chinese-1.jsonl` | 131,9 KB | hasil resolver daring |
| `omw-<bhs>-N.jsonl` | `omw-chinese-1.jsonl` | 61,8 MB | kandidat reference WordNet/OMW |
| `online-cache.json` | `online-cache.json` | 36,4 KB | cache resolver daring [inkremental] |
| `padanan-en-<bhs>-N.jsonl` | `padanan-en-chinese-1.jsonl` | 37,2 MB | pasangan hub EN->bahasa |
| `padanan-kandidat-<bhs>-N.jsonl` | `padanan-kandidat-burmese-1.jsonl` | 402,1 MB | kandidat PERLU VERIFIKASI |
| `pilihan-statistik-<kode>.jsonl` | `pilihan-statistik-en.jsonl` | 941,2 KB | pilihan statistik per bahasa |
| `status-arti-<bhs>.jsonl` | `status-arti-burmese.jsonl` | 277,0 MB | status arti per bahasa |
