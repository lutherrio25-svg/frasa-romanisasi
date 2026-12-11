# WordNet Indonesia (OMW) sebagai sumber padanan — pengukuran vs kunci 03

Kata sumber -> sinset -> **kata Indonesia sinset-mate** (Wordnet Bahasa),
dibanding padanan benar (arti bank). Ambang promosi bank SAH: **>80%**.

| Bahasa | sinset-mate ditemukan | tepat | akurasi | cakupan th-10k |
|---|---|---|---|---|
| thai | 228 | 162 | 0.711 | 275 |
| japanese | 3528 | 2032 | 0.576 | 4768 |
| malay | 348 | 291 | 0.836 | 374 |
| chinese | 437 | 336 | 0.769 | 700 |

**TOTAL: 4541 kata punya sinset-mate, 2821 tepat (0.621)**

> Kesimpulan mengikuti ambang operator: di atas 80% = layak promosi bank SAH;
> di bawah = tetap kandidat/PERLU VERIFIKASI (bahan referensi verifikator).

## Sampel tangan (validasi alat ukur)

### thai

| kata | kunci | WordNet-ID | |
|---|---|---|---|
| กด | dorong | kepatuhan/ketaatan/memampat/memerah | ✗ |
| กระดูก | tulang | rangka/tulang/tulang | ✓ |
| กลม | bulat | bulat/bundar/buntak/buntar | ✓ |

### japanese

| kata | kunci | WordNet-ID | |
|---|---|---|---|
| あばら骨 | rusuk | tulang rusuk | ✓ |
| あるいは | atau | barangkali/gerangan/jangan-jangan/konon | ✗ |
| いつも | selalu | jemah/pernah/selalu/selama-lamanya | ✓ |

### malay

| kata | kunci | WordNet-ID | |
|---|---|---|---|
| abu | abu | abu/arang kayu/bara/sinder | ✓ |
| air | air | air/akuatik/air/air | ✓ |
| ais | es | sejuk/es | ✓ |

### chinese

| kata | kunci | WordNet-ID | |
|---|---|---|---|
| 一 | satu | salah/satu | ✓ |
| 一些 | beberapa | beberapa/sebagian/beberapa/longgok | ✓ |
| 一月 | januari | jan./januari/januari | ✓ |
