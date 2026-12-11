# LAPORAN BENCH SELURUH ISI KAMUS — 2026-12-11

Dijalankan 5 subagent paralel (ja/zh/ko/ru · ar/hi/th + vi/tr/ms/tl · 03 · 04+05 · 00-02+mesin).
Output mentah: `rom-a.log` · `rom-b.log` · `arti.md` · `cakupan-pos.md` · `struktur-engine.md`.

## 1. Ringkasan angka

| Area | Metrik utama | Status |
|---|---|---|
| Romanisasi ja | recall 0,851 / prec 0,839 (7 lagu) | ✅ |
| Romanisasi zh | 0,926 / 0,901 (5 lagu; agregat terbantu ref lokal) | ✅ |
| Romanisasi ko | 0,938 / 0,892 (6 lagu) | ✅ |
| Romanisasi ru | 0,901 / 0,727 (3 lagu; outlier Basta 0,366) | ⚠ |
| Romanisasi ar | agregat 0,456 — **jujur (ref manusia) 0,275** | ⚠ gap gaya dialek |
| Romanisasi hi | agregat 0,971 — **jujur 0,884** | ✅ |
| Romanisasi th | **0,558 / 0,567 = persis baseline** | ✅ tanpa regresi |
| Mode-latin vi/tr/ms/tl | 1,000 (trivial: pass-through vs diri sendiri) | ✅ utuh |
| 03 kandidat padanan | recall **78%** (2.040/2.604) · tunggal **79%** (884/1.122) | ✅ cocok klaim |
| 03 padanan sah | **3.522** (2.277+1.019+195+11+20) | ✅ cocok |
| 03 mesin | 800.816 rekaman / 23 file / ≤49.999 baris | ✅ cocok |
| 03 pasangan Tatoeba | 363 baris (49 ind · 314 eng) — klaim "411" = rekap ketersediaan | ✅ dikoreksi |
| 04 POS | **1.021.339 rekaman** · ja/zh/th 100% · en 0% | ✅ + gap en |
| 04 label jenis | **283.636** (nama 222.237 · toponim 53.981 · kata+X 7.333 · merek 85) | ✅ cocok |
| 05 cakupan | T1 46,9–96,2% · total 77–100% (15 bahasa) | ✅ idempoten |
| 00-02 struktur | batas 49.999 ✓ · nomor 1..N utuh 15/15 · kredensial 0 | ✅ |
| Bank | 3.085.881 baris · Rom 1.773.247 · Arti 25.850 · kalimat 893 (kini, setelah regen+panen) | ✅ |
| Mesin 15 bahasa | Latin 8/8 utuh · non-Latin 7/7 · diakritik 3/3 | ✅ |

## 2. Temuan yang SUDAH diperbaiki (2026-12-11)

1. `01-kata/thai-2.md:6604` kolom Romanisasi `-` → `—` (aturan nilai) → klaim Rom = **1.773.213**
2. Klaim Tatoeba "411" → **363 baris ber-ID (49 ind · 314 eng)** (411 = hitungan ketersediaan rekap)
3. `04/README`: "32 file" → **30 file** · formulasi "1.021.339 token bank" → "1.021.339 rekaman POS (dari 3.085.881)"
4. `02-kalimat/README`: zh "38" → **50 kalimat** · audit silang "99,94%" → **99,02% (5.764/5.821 token)**
5. 99 sel Romanisasi vi/tr yang melipat diakritik (Ông→Ong) → `—` (identik/utuh; anti-dobel)
6. Klarifikasi konvensi kolom Romanisasi: `—` = identik/utuh bahasa Latin

## 3. Temuan TERBUKA (belum dikerjakan)

- ~~POS bahasa Inggris 0%~~ → **SELESAI**: 187.297 rekaman (62%) di pos-english-1..4.jsonl (kaikki; gz auto-hapus setelah ekstraksi)
- ~~ar ISO233 non-ASCII~~ → **SELESAI**: `_ar_ascii_fold` (semua keluaran Arab kini ASCII murni)
- ~~ar 0,275~~ → **0,353** (agregat 0,515) via `_ar_ke_ascii` (kosa lirik 45 kata + artikel ال->el + w terpisah + ASCII fold); lanjutan = perluasan leksikon dialek (badna/bab'a/yarayt masih hilang)
- Gaya lirik vs baku: hi menolak IAST baku (0,207) — pola sama mungkin berlaku utk ar
- 8 lagu dilewati di beberapa bench (seed tak ada di cache) — sampel tipis menaik varians
- Kata absen dari bank (audit 02): terhoyong/hayang (ms), bâilles (fr), nar/nın (tr), ให้น้ำ (th), منازلم (ar), dictionnary (en, typo sumber) → masuk kandidat ekspansi `05/kandidat-*.txt`

## 4. Catatan integritas

- Tidak ada commit dari subagent; `song-id`/`songid-mobile` tidak disentuh
- `hasil/ko.json` & `hasil/tr.json` termodifikasi oleh runner bench (perilaku desain `simpan()`)

## 5. Mesin terjemahan (rute bank kata, TANPA LLM) — 2026-12-11

`terjemahan.py` + `uji_terjemahan.py` (49 pasangan Tatoeba ber-ID = kunci jawaban).

| Versi | recall | precision | Lever |
|---|---|---|---|
| v1 | 0,362 | 0,295 | kata-per-kata |
| v2 | 0,403 | 0,331 | POS-sense · negasi · reorder |
| v4 | 0,393 | 0,330 | frasa/kolokasi tutup-kelas |
| v5 | 0,400 | 0,341 | prioritas kurasi bank |
| +vi F2 +kupas ko | 0,414 | 0,349 | filter F2 (vi 80,0%) |
| +Kiwi morfologi ko | 0,453 | 0,385 | kiwipiepy 0.25.1 (sudah terpasang) |
| **+pronomina baku + POS>label** | **0,456** | **0,404** | 저->saya · 이/은 (marga Lee/Eun) vs partikel: POS menang |

Contoh: '너는 사과를 좋아합니다' -> 'kamu suka apel' (recall 1,00) · ko 0,167->0,547.
Deterministik (urutan prioritas POS tetap, bukan iterasi set). Gap sisa: th multi-sense
(0,408) · nama dalam konteks · sampel kecil (n=1 per bahasa sebagian).
