# Peta kelola kata silang antar lapisan (2026-12-14)

Kata yang sama **memang** muncul di banyak folder — tiap lapisan punya tipe
data berbeda (arti · frek · label · kandidat). Dokumen ini memetakan kelas
irisan mana yang **disebabkan desain** [jangan dihapus] dan mana yang bug.

## Klasifikasi irisan [angka dihitung 2026-12-14]

| Kelas | Jumlah | Status | Aturan |
|---|---|---|---|
| **inventaris ∩ bank** (05 ∩ 01) | 137.555 | ✅ desain | inventaris = daftar kosakata penuh untuk cakupan & segmentasi; bank adalah subset terkurasi. Frek di inventaris = otoritas tier |
| **label ∩ bank** (04 ∩ 01) | 13.213 | ✅ desain | homograf: label TANPA arti bank = nama → romanisasi; label DENGAN arti bank = kata biasa → lookup normal. Aturan kapitalisasi menjaga kata umum Latin ('Swim'/'boy') |
| **kandidat ∩ bank** (03/mesin ∩ 01) | 109.710 | ⚠️ **JANGAN dihapus** | ini **kunci kalibrasi gerbang >80%**: akurasi sub-grup diukur dgn membandingkan `kandidat[0]` vs Arti bank pada kata yang ada di KEDUA sisi. Menghapusnya = buta ukur untuk semua panen berikutnya |
| ↳ di antaranya bawa `terpilih` | ±40 | 🔴 data hidup | terlibat kunci ganda P2 [bank + statistik sepakat] — dilindungi |
| **bentuk beda kapitalisasi/NFD** | 18.243 | ✅ fungsional aman | mesin menormalkan via `_kunci` (NFC + huruf kecil + kolaps spasi) di SEMUA jalur lookup |

## Aturan operasional

1. **Satu kata, satu rumah arti**: makna tunggal diatur HANYA di `07-terverifikasi`;
   lapisan lain menyimpan TURUNANNYA (frek, label, kandidat) — jangan
   "menyelaraskan" Arti ke lapisan lain; arahnya selalu 01 → lainnya.
2. **Kandidat = antrean NON-bank + set kalibrasi**: baris kandidat untuk
   kata bank dipertahankan sebagai kunci ukur; baris kata non-bank = yang
   boleh dipromosikan lewat gerbang >80%.
3. **Label boleh tumpang-tindih bank** [homograf], tapi label huruf kecil
   untuk kata umum Latin dilindungi aturan kapitalisasi — jangan hapus
   aturannya saat merapikan datanya.
4. **Inventaris selalu ⊇ bank** — kalau suatu hari inventaris TIDAK memuat
   kata bank, itu bug regresi alat pemindai (bukan data).

## Lubang yang terlihat saat audit

- `tetum`: kandidat 0 baris [tak ada stream kandidat sama sekali — bank
  252 kata bertumpu pada Swadesh + kurasi langsung].
- `lao` 29 · `tet` 26 pasangan korpus — bahasa berskala kecil; sasaran panen
  multi-pivot [lihat `laboratorium/panen/panen_corpus_multi_pivot.py`].
