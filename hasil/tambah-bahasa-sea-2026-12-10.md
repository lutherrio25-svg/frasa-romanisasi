# Laporan — Tambah Bahasa Asia Tenggara (frasa + aplikasi)

Tanggal: 2026-12-10 · operator: task "Tambah bahasa SEA end-to-end"
Scope: **Fase1** (mesin frasa + bench berdisiplin) + **Fase2** (daftar bahasa
aplikasi, terkelompok Latin/non-Latin, test LULUS, commit).
Fase3 (kamus Latin SEA→ID) **DIBATALKAN operator** — tidak dikerjakan.

---

## Fase1 — bahasa baru di frasa

### Ringkas per bahasa

| Kode | Bahasa | Ketersediaan data bench (Genius) | Backend dipilih | Angka | Lisensi referensi |
|---|---|---|---|---|---|
| `my` | Myanmar/Burma | **Ada tapi tipis**:2 lagu punya romanisasi MANUSIA (`A Lwan Tay Pann Chi`, `D Lo Pal`);4 seed lain hanya lirik asli; terkumpul29 pasang **judul** romanisasi manusia sbg rujukan tambahan | `_my_to_roman` — kamus+tata suku **tulis sendiri** (tabel konsonan/vokal/medial + pemisah batas suku) | bench lirik: anyascii **0.040 →0.161** (delta +0.121); rujukan judul: **0.000 →0.072**; run_all:6 lagu, ref manusia2/lokal4, recall MANUSIA **0.161**, precision0.714 | Ditulis sendiri (proyek Apache-2.0). Baseline anyascii = **ISC**. `unihandecode` **GPL-3 = IDE SAJA** (dan ternyata **tidak punya** XML Myanmar — hanya `Thai-Latin.xml`, diverifikasi di `D:\romanization\miurahr\unihandecode\...\transforms`) |
| `km` | Khmer/Kamboja | **TIDAK ADA** pasangan romanisasi manusia (pencarian `Khmer (Romanized)` / `ភាសាខ្មែរ (Romanized)` →0 relevan; grup "Genius Romanizations" berisi India/Jepang/Korea). Lirik Khmer **asli ada** (Sinn Sisamouth, Ros Sereysothea, Mann Doss) | **anyascii** (tetap; satu-satunya backend terpasang untuk Khmer) | bench: `jumlah=0` → **"tidak ada pasangan asli+manusia"** (TIDAK ada angka karangan). run_all:2 lagu **ref lokal-otomatis0/2** (coverage, recall1.000 = vs diri sendiri, **bukan akurasi**) | anyascii **ISC** |
| `lo` | Lao | **TIDAK ADA** pasangan romanisasi manusia (`Lao (Romanized)` → lagu Jepang/Korea). Lirik asli terbatas (Lil Thop, Thinla).1 seed (`Thinla Water`) **dibuang** karena pasangan roman = lagu lain (Keith Ape) | `_lo_to_roman` — peta huruf Lao→tulisan Thai **ditulis sendiri** + **pythainlp RTGS per kata** | bench: `jumlah=0` (menunggu data). **Uji kata rujukan** (29–31 butir: ສະບາຍດີ→sabaidi, ຂອບໃຈ→khopchai, …): **25/31 vs anyascii13/31** → menang, DIPASANG. run_all:1 lagu ref lokal0/1 | pythainlp **Apache-2.0**; peta huruf ditulis sendiri |
| `ms` | Melayu | **BAIK** — Siti Nurhaliza, Bunkface, M. Nasir (lirik Melayu asli); mode `latin` tanpa `(Romanized)` (sama dgn `vi`) | pass-through + normalisasi diakritik (anyascii), tanpa perubahan mesin | run_all:6 lagu, recall **1.000**, precision **1.000** | anyascii **ISC** |
| `tl` | Filipino/Tagalog | **BAIK** — Ben&Ben, SB19, Moira Dela Torre, juan karlos. Catatan jujur: sebagian lirik pop Pinoy berbahasa Inggris | pass-through + normalisasi diakritik | run_all:6 lagu, recall **1.000**, precision **0.979** | anyascii **ISC** |
| `tet` | Tetum (Timor-Leste) | **TERBATAS** — satu artis lirik **Tetum asli** di Genius: **Endure Crew** (`Hamosu ho maneira`, `Ha'u lakon ona iha mundu`, `Ran fakar ba nasaun` — bukan Inggris/Portugis). Seed lama (`Tetum song`, `Ego Lemos`, `Aloisio da Costa`) TIDAK menghasilkan lirik Tetum → dibuang, bukan dipaksa | pass-through + normalisasi diakritik | run_all:3 lagu, recall **1.000**, precision **1.000** | anyascii **ISC** |

### Disiplin bench (yang dijalankan)

- `python bench_tool.py hi ko ru th ar my lo km` → `hasil/bench.json` lengkap
  (data bench lama hi/ko/ru/th/ar **dipulihkan**, tak hilang).

  | kode | lagu | recall pipeline | recall tool | delta |
  |---|---|---|---|---|
  | hi |1|0.884|0.349|-0.535 (pipeline hi sudah di-upgrade agent lain) |
  | ko |6|0.944|0.946|+0.002 |
  | ru |2|0.851|0.851|+0.000 |
  | th |7|0.551|0.557|+0.006 |
  | ar |6|0.275|0.285|+0.011 |
  | **my** |2|**0.161***|**0.161**|backend sudah terpasang saat run ulang |
  | lo |0|-|-|- (tidak ada pasangan) |
  | km |0|-|-|- (tidak ada pasangan) |

  \* Sebelum terpasang (jalur anyascii) bench my = **0.040 →0.161**; angka itu
  yang dicatat di `my.py` (`pelajaran`) — run ulang menunjukkan0.000 delta
  karena backend **sudah** terpasang di `romanisasi._aksara_ke_roman`.
- `python run_all.py` (15 bahasa) → `hasil/ringkasan.json` + `hasil/ringkasan.md`.
- **Tidak ada angka yang dikarang**: untuk `km`/`lo` (dan seed `my` tanpa
  entri roman) laporan memakai ref **lokal-otomatis** yang ditandai terpisah
  (`Ref M/L`, `recall MANUSIA`) — itu ukuran *coverage*, bukan akurasi.
- `pelajaran` bertanggal2026-12-10 ditulis di keenam file baru.

---

## Fase2 — sambung ke aplikasi (TANPA build)

Pemisahan **eksplisit** sesuai instruksi operator:

- **Non-Latin (butuh romanisasi),10**: `jepang, tionghoa, korea, rusia, arab,
  hindi, thailand,` **`birma, khmer, lao`**
- **Latin (pass-through + normalisasi diakritik),5**: `vietnam, turki,`
  **`melayu, filipino, tetum`**
- Daftar lama **tidak ada yang dibuang** — hanya ditambah + dikelompokkan;
  API/kamus tetap menerima kode apa pun (nilai tak dikenal → `otomatis`).

### Tiga tempat

1. **`song-id/lirik.py`**
   - `_KAMUS_BAHASA = ("otomatis",) + _KAMUS_NON_LATIN + _KAMUS_LATIN`
     (tuple baru `_KAMUS_NON_LATIN`, `_KAMUS_LATIN` — sumber kebenaran UI).
   - Prompt arah A ditambah: Birma/Khmer/Lao + catatan Latin utk
     Vietnam/Turki/Melayu/Filipino/Tetum.
   - `NONLATIN_RE` +blok Myanmar (`U+1000-109F`), Khmer (`U+1780-17FF`),
     Lao (`U+0E80-0EFF`) → lirik beraksara SEA ikut jalur romanisasi otomatis.
2. **`song-id/gui_tk.py`** (dropdown desktop MODE1 & MODE2)
   - `OptionMenu(*nl, *lt)` dari `lirik._KAMUS_NON_LATIN/_KAMUS_LATIN`
     (fallback salinan bila engine belum siap saat jendela dibangun).
   - Helper `_kelompok_menu()` menyisipkan **label pemisah non-selectable**:
     `── non-Latin (butuh romanisasi) ──` dan `── Latin (pass-through + diakritik) ──`.
3. **`songid-mobile`**
   - `MainActivity.kt`: spinner kamus7 → **15** bahasa, urutan terkelompok
     (10 non-Latin dulu →5 Latin) + `bahasaKelompok` (caption11f di bawah
     spinner) supaya pengguna paham mana yang butuh romanisasi.
   - `EngineBridge.kt`: `bahasaDikenal` perintah `!kamus` →15 kode.
   - `engine/` ikut ter-sync: `lirik.py` + `romanisasi.py` disalin oleh
     `run.bat sync` dan **fc identik** dgn sumber.

### Output test (semua LULUS)

```
song-id  ./run.bat test      → ruff: All checks passed!
                              → regresi9: LULUS — 9/9 query bersih
                              → test agent: OK   → TEST LULUS
song-id  ./run.bat sync      → cmp identik + regresi mirror9/9 → SYNC LULUS
mobile   tests/test_paritas.py    → OK:10 berkas byte-identik dgn song-id HEAD
mobile   tests/test_chat_prompt.py → OK:8 kelompok asser lulus
frasa    run_all.py (15)     → exit0, ringkasan terisi
frasa    bench_tool.py (8)   → exit0, hasil/bench.json lengkap
```

### Hash commit

| Repo | Hash | Pesan |
|---|---|---|
| frasa | `970d815` | feat(langs): tambah6 bahasa SEA + run_all15 |
| frasa | `0391022` | feat(romanisasi): backend Birma per-suku + Lao→Thai RTGS |
| frasa | `f371d3b` | chore(bench): hasil run_all15 (ringkasan) |
| frasa | (commit laporan ini) | docs(bench): laporan tambah-bahasa-sea |
| song-id | `9b12c1f` | feat(kamus): daftar bahasa SEA + kelompok Latin/non-Latin |
| songid-mobile | `8bcaab0` | feat(kamus): spinner terkelompok + engine sync |

---

## Keterbatasan jujur

- **`km` dan `lo` (dan sebagian `my`) menunggu data**: belum ada entri
  romanisasi manusia untuk Khmer/Lao di Genius. Angka recall "1.000" untuk
  mereka = ref lokal-otomatis (ukuran coverage), **bukan** akurasi.
- **Recall `my` absolut masih rendah (0.161)**: gaya romanisasi manusia
  sangat longgar (`ta-kal-so-yin`, `D Lo Pal`, `Ayinlubarbe`) dan aksara
  Myanmar tidak punya segmentasi kata — backend baru hanya4x lebih baik dari
  anyascii, bukan "baik" dalam arti absolut.
- **Seed salah-pasang pernah muncul** (`Lay Phyu Yone Kyi Yar`,
  `Thinla Water`) — sudah dibuang/dicatat; fluktuasi urutan hasil Genius
  membuat angka bisa berubah antar run (butuh jaringan).
- **Tidak ada build** (EXE/APK dilarang operator); perubahan Kotlin/Kamus
  diverifikasi lewat test paritas/chat + kompilasi tidak dijalankan di sini.
- Fase3 (kamus frasa Latin SEA→ID) **tidak dikerjakan** — dibatalkan operator.
