# Kalimat — Lapisan2 (MENTAH, tanpa terjemahan)

**Pertanyaan: bagaimana kalimat tersusun — dan contoh kalimat aslinya apa?**

Setelah huruf → angka → kata → **kalimat**. Aturan **identik dengan dua
lapisan sebelumnya** ([`../karakter/README.md`](../00-karakter/README.md)): MENTAH
tanpa terjemahan · sumber+lisensi wajib · verifikasi programatik.

## Isi folder

| File | Isi |
|---|---|
| [`sumber-kalimat.md`](sumber-kalimat.md) | **Fondasi**: API Tatoeba (kode/urutan/filter — jujur), status sumber lain, larangan lirik penuh |
| [`pola-kalimat-dunia.md`](pola-kalimat-dunia.md) | **Struktur**: peta urutan kata (S-P-O/S-O-V/V-S-O) 15 bahasa + partikel struktural |
| [`kalimat-dari-kosakata.md`](kalimat-dari-kosakata.md) | **Disusun (orisinal)**: 150 kalimat sederhana · 15 bahasa — kata isi 100% dari [`../01-kata/`](../01-kata/) (referensi utama), rujukan № konsep terverifikasi |
| [`indonesian.md`](indonesian.md) | **Indonesian** (id): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`malay.md`](malay.md) | **Malay** (ms): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`tagalog.md`](tagalog.md) | **Tagalog** (tl): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`vietnamese.md`](vietnamese.md) | **Vietnamese** (vi): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`japanese.md`](japanese.md) | **Japanese** (ja): 49 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`chinese.md`](chinese.md) | **Chinese** (zh): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`english.md`](english.md) | **English** (en): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`russian.md`](russian.md) | **Russian** (ru): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`korean.md`](korean.md) | **Korean** (ko): 46 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| ~~Arabic (ar)~~ | **DIHAPUS 2026-12-11** (operator: romanisasi ar terlalu rendah) — arsip di git |
| [`turkish.md`](turkish.md) | **Turkish** (tr): 49 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`french.md`](french.md) | **French** (fr): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`hindi.md`](hindi.md) | **Hindi** (hi): 49 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`thai.md`](thai.md) | **Thai** (th): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |
| [`german.md`](german.md) | **German** (de): 50 kalimat Tatoeba (CC BY2.0, ID atribusi) |

## Aturan fase ini (identik dengan `00-karakter/README.md` & `01-kata/README.md`)
1. **MENTAH, tanpa terjemahan** — hanya teks kalimat asli + ID; padanan
   Indonesia = lapisan `03-arti-dan-bukti` (✅ kini terisi: 3.522 padanan sah
   + `mesin/` 800.816 kandidat).
2. **Sumber + lisensi wajib** — Tatoeba CC BY2.0 FR; atribusi per kalimat
   via ID (`tatoeba.org/sentences/<id>`).
3. **Verifikasi programatik** — jumlah per file dihitung dari data unduhan.
4. **Lirik: JANGAN menyalin penuh** — cukup pola/frasa pendek (lihat
   `sumber-kalimat.md` §2).

> **Kolom Romanisasi (mesin)** ditambahkan ke seluruh 843 kalimat (2026-12-10) — output
> `../xx.py` per baris = data uji baca lirik untuk mesin romanisasi lokal.

## Cakupan kosakata vs `01-kata` (audit silang 2026-12-10)
- **3.202 / 3.204 kata unik kalimat (99,02% (audit ulang 2026-12-11: 5.764/5.821 token)) ada di `01-kata`** — 13 bahasa LUNAS 100%
- 2 pengecualian jujur = **typo di sumber Tatoeba** (`dictionnary` en · `nar` tr tercatat di
  kategori misspellings Wiktionary) — sengaja TIDAK dimasukkan kamus
- 382 kata dari kalimat ditambahkan ke aliran `01-kata` (penanda sumber Tatoeba, CC BY2.0+ID)
- Rujukan `kalimat-dari-kosakata.md`: **362/362 valid** vs fondasi `01-kata`

## Rekap (terverifikasi programatik2026-12-10)
- **843 kalimat total** · **14 bahasa** (ar dihapus 2026-12-11) — Tatoeba **743** (jv/su dihapus atas
  permintaan operator) + **150 disusun** dari kosakata `01-kata` (10/bahasa)
- Tidak ada: **bug · mak · mui · bew · osi** (tak ada di Tatoeba — bukan lupa)
- Sumber: **Tatoeba** (`sort=created` — urutan default membawa sampah pendek)

## Status
- ✅17 file bahasa + pola + sumber ditulis (2026-12-10)
- ~~5 bahasa lokal tanpa Tatoeba~~ **dihapus dari lingkup** (javanese/sunda/
  bugis/makassar/musi/betawi/osing — permintaan operator 2026-12-10)
- ✅ Terjemahan kalimat → `03-arti-dan-bukti` · pola rinci → `04-tata-bahasa`
