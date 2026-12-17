# Kamus — 7 lapisan data mesin romanisasi & terjemahan

## Ringkas

| Isi | Jumlah | Status |
|---|---|---|
| 7 lapisan data mesin [00-karakter … 07-terverifikasi] | 14 bahasa · 7 lapisan [angka per lapisan di tabel di bawah] | aktif · urutan folder 00–07 stabil, urutan fungsi = peta di bawah |

**Sumber / bukti:** `00-karakter/` · `07-terverifikasi/sumber-kata.md` · `02-kalimat/sumber-kalimat.md` · `03-arti-dan-bukti/` · `04-tata-bahasa/sumber-tata-bahasa.md`

**Catatan aturan:** maks **49.999 baris/file** · **07 ⊆ 01** [dan 02–06 turunan 01] · **angka = dihitung dari disk** [verifikasi programatik; ragu → `perlu verifikasi`].

> **Disusun ulang 2026-12-13 menurut URUTAN FUNGSIONAL** — urutan cara mesin
> (`../mesin/terjemahan.py`) benar-benar memakai datanya, bukan urutan
> abjad/visi. Angka = verifikasi programatik 2026-12-15.
> **14 bahasa** · bank **172.357 baris** [142.373 berarti] · kalimat **3.612** ·
> label **382.951** · POS **1.636.583** · inventaris **4.459.192** ·
> bench **0,415/0,387** [bigram 0,109] vs Google 0,641/0,635 [n=834, offline].

## Peta lapisan

`07-terverifikasi` [kunci jawaban] → `01-kata` [induk leksikon] → `05-perluasan-frekuensi` [inventaris/Frek] → `02-kalimat` [pola] · `03-arti-dan-bukti` [bukti] · `04-tata-bahasa` [label/POS] · `06-kelancaran` [LM] → **mesin** [`../mesin/romanisasi.py` · `../mesin/terjemahan.py`]

## Peta fungsional — alur kerja mesin per tahap

```
MASUKAN (teks sumber)
  │
  ├─ TAHAP 1 · NORMALISASI KARAKTER ────────────────► [00-karakter]
  │    deteksi aksara · NFC/NFD · kelas Unicode · romanisasi dasar
  │
  ├─ TAHAP 2 · TOKENISASI & TAMENG ─────────────────► [04 label] + [05 inventaris]
  │    segmentasi kamus utk km/lo/my · tameng nama [jangan terjemahkan]
  │    + [07-terverifikasi] sbg leksikon segmentasi
  │
  ├─ TAHAP 3 · PENANDAAN PERAN ─────────────────────► [04 POS] + [02 pola]
  │    gol kata [POS Wiktionary + turunan ARTI] · peran kalimat S-P-O-Pel-K
  │
  ├─ TAHAP 4 · LOOKUP KASKADE BUKTI ────────────────► [07-terverifikasi] + [03-arti-dan-bukti]
  │    arti kurasi ≥ glosa-persis ≥ kandidat-POS ≥ kandidat ≥ romanisasi
  │
  ├─ TAHAP 5 · PERAKITAN KALIMAT ───────────────────► [02 pola-kalimat] + [04 frasa/aturan]
  │    8 pola baku Indonesia · urutan per bahasa · frasa kolokasi
  │
  ├─ TAHAP 6 · PERINGKAT & PILIH ───────────────────► [05 Frek T1-T3] + [06-kelancaran]
  │    dekoder frasa [tabel frasa 13 bhs] · N-best · kunci ganda · LM backoff
  │
  └─► KELUARAN (romanisasi + terjemahan)
```

## Lapisan menurut urutan fungsional

| Urut fungsi | Lapisan | Peran di mesin | Isi terverifikasi |
|---|---|---|---|
| **1** | [`00-karakter/`](00-karakter/) | normalisasi & identifikasi skrip masukan | 60 aksara · 2.247 titik angka/119 blok · P\*860 + S\*8.760 (UCD 18.0.0) · peta 7 kelas + 12 jebakan |
| **2** | [`04-tata-bahasa/`](04-tata-bahasa/) **(label)** | tameng nama saat tokenisasi | label 14 bahasa **382.951** entri [nama/toponim/merek = jangan diterjemahkan] |
| **2** | [`05-perluasan-frekuensi/`](05-perluasan-frekuensi/) **(inventaris)** | kamus segmentasi km/lo/my + tier T1-T3 | inventaris **4.459.192** baris [kata+Frek] · kandidat-perluasan [antrian terukur] |
| **1–2** | [`01-kata/`](01-kata/) **(induk leksikon)** | sumber kata seluruh lapisan turunan [kunci 07 berakar di sini] | **4.459.192 kata** [`№ · Kata · Frek`] |
| **2–3** | [`07-terverifikasi/`](07-terverifikasi/) | leksikon utama + kunci jawaban verifikasi | **172.357 baris** 14 bahasa · `Kata · Romanisasi · Arti · Frek` · makna tunggal |
| **3** | [`04-tata-bahasa/`](04-tata-bahasa/) **(POS)** | penandaan gol/penata urutan | POS **1.636.583** rekaman [tag Wiktionary + tagger offline] · tabel pronomina/negasi/partikel/angka per bahasa |
| **3–4** | [`03-arti-dan-bukti/`](03-arti-dan-bukti/) | hierarki bukti lookup | padanan per bahasa + bukti [Swadesh № · kaikki · Tatoeba ID · kurasi] · `mesin/` **1.914.092** rekaman kandidat PERLU VERIFIKASI · jejak promosi terukur |
| **4–5** | [`02-kalimat/`](02-kalimat/) | pola kalimat & contoh berbukti | **3.612 kalimat** [Tatoeba ber-ID + disusun] · 8 pola baku S-P-O-Pel-K · peta urutan bahasa dunia |
| **5–6** | [`05/`](05-perluasan-frekuensi/) **(Frek)** | peringkat kandidat | tier T1 ≤10.000 · T2 ≤100.000 · T3 sisanya |
| **6** | [`06-kelancaran/`](06-kelancaran/) | model bahasa target [pemilih akhir] | ngram-id: unigram 60.000 · bigram 167.905 · **trigram 692.156** [backoff penuh] |

> Penomoran folder **sengaja stabil** [00–06 = urutan visi linguistik:
> karakter→kata→kalimat→arti→tata bahasa→frekuensi→kelancaran] — dipakai
> 60+ skrip & bench; **urutan fungsional** di atas adalah cara membaca
> fungsinya. Jangan menukar nomor folder; baca tabel ini sebagai peta jalannya data.

## Aturan lintas lapisan (identik di README tiap lapisan)

1. **Baris bermakna saja** yang hidup di `07-terverifikasi` — sisanya `05/inventaris`
2. **Sumber + lisensi wajib** per baris/berkas; Kurasi Sumber Lain ditandai jujur
3. **Ambang >80%** untuk promosi kandidat → bank [sub-grup diukur dulu]
4. **Maks 49.999 baris/file** bank; tanpa kata terpotong; pecah per 20.000
5. **Verifikasi programatik** — angka dihitung dari file, ragu → `perlu verifikasi`

## Peta ke aset lain (jangan didobel)

- Mesin & pabrik → `../mesin/` + `../laboratorium/` · bench & laporan → `../hasil/`
- Romanisasi backend → `../mesin/romanisasi.py` [keputusan aksara dicatat di `00`]
- Keputusan & riwayat → `07-terverifikasi/sumber-kata.md` · `03/jejak-kurasi.md` · `../hasil/bench-kamus/`

> Dihitung dari disk 2026-12-17


**Builder** — `laboratorium/bangun/bangun_01_semua.py -> turunan bangun_05_dari_01.py & bangun_turunan_01.py`
**Gerbang** — `python alat/uji_tahap7.py`

---

> Status terakhir: 2026-12-17 · gerbang tahap7+e2e hijau

## Daftar file (sinkron disk 2026-12-17)

| File | Ukuran |
|---|---|
| `HANDOFF.md` | 10,0 KB |
| `MAPPING.md` | 7,0 KB |
| `celah-lapisan.md` | 2,5 KB |
| `peta-kata-silang.md` | 3,2 KB |
