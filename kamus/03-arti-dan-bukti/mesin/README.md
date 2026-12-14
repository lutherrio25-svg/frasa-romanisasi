# mesin/ — data turunan lapisan 03 (padanan & kandidat)

Dibangun oleh skrip `laboratorium/panen/` + `bangun/` — **jangan diedit tangan**.
Konsolidasi otomatis: `perawatan/rapikan_mesin_03.py` [cap 49.999 baris/file,
aturan operator; dedupe baris persis].

## Keluarga file [prefix = cara pembaca memindai — jangan ganti nama]

| Prefix | Isi | Pembaca |
|---|---|---|
| `padanan-kandidat-<bhs>-N.jsonl` | kandidat PERLU VERIFIKASI dari glosa+padanan Wiktionary | `muat()` [tier kandidat] · gerbang >80% |
| `padanan-en-<bhs>-N.jsonl` | pasangan hub EN→bahasa [bahan peta en2id] | `panen_kandidat_3` |
| `omw-<bhs>-N.jsonl` | kandidat reference WordNet/OMW | alat ukur · promosi_wordnet |
| `kandidat-online-<bhs>-N.jsonl` | hasil resolver daring [kunci ganda] | `muat()` [pilihan] |
| `cedict-chinese-N.jsonl` | padanan CEDICT zh | panen_kamus_luar |
| `online-cache.json` | cache resolver daring [inkremental] | `_cari_online` |

## Aturan
1. Satu baris = satu kata + kandidatnya; **baris duplikat tidak ditambah** —
   konsolidasi dedupe otomatis, tapi pembangun juga harus merge-inkremental.
2. Baris kandidat untuk kata yang SUDAH di bank 01 = **kunci kalibrasi
   gerbang >80%** — JANGAN dihapus [lihat `kamus/peta-kata-silang.md`].
3. Penomoran bagian `-N` bisa berubah saat konsolidasi; pembaca memindai
   prefix, bukan nomor — aman.
