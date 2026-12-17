# mesin/ — data turunan lapisan 03 (padanan & kandidat)

Dibangun oleh skrip `laboratorium/panen/` + `bangun/` — **jangan diedit tangan**.
Konsolidasi otomatis: `perawatan/rapikan_mesin_03.py` [cap 49.999 baris/file,
aturan operator; dedupe baris persis].

Isi disk (dihitung 2026-12-17): **166 file jsonl · 7.445.577 baris** —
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
