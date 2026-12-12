# Uji backend kandidat vs pipeline kini (rujukan = romanisasi manusia, korpus domain)

## fa (10 lagu · 279 baris valid)

| backend | F1 kata | F1 karakter |
|---|---|---|
| uroman | 0.262 | 0.659 |
| kini | 0.285 | 0.599 |

## ja (7 lagu · 325 baris valid)

| backend | F1 kata | F1 karakter |
|---|---|---|
| kini | 0.532 | 0.697 |
| uroman | 0.225 | 0.644 |

## ko (16 lagu · 736 baris valid)

| backend | F1 kata | F1 karakter |
|---|---|---|
| kini | 0.193 | 0.247 |
| uroman | 0.172 | 0.242 |

## ru (21 lagu · 685 baris valid)

| backend | F1 kata | F1 karakter |
|---|---|---|
| iuliia-wiki | 0.564 | 0.807 |
| kini | 0.564 | 0.804 |
| iuliia-bgn | 0.564 | 0.804 |
| iuliia-gost | 0.397 | 0.782 |

## th (1 lagu · 13 baris valid)

| backend | F1 kata | F1 karakter |
|---|---|---|
| kini | 0.325 | 0.791 |
| uroman | 0.000 | 0.756 |

## zh (3 lagu · 84 baris valid)

| backend | F1 kata | F1 karakter |
|---|---|---|
| uroman | 0.003 | 0.410 |
| kini | 0.288 | 0.284 |



## Gerbang resmi: rujukan GENIUS (bench_tool, fetch langsung 2026-12-12)

Survei topic 'romanization' + 'transliteration' (976+186 repo) — semua kandidat
diuji ulang terhadap rujukan Genius (angka resmi tiap bahasa berasal dari sini):

| Bahasa | n | pipeline | kandidat | delta | vonis |
|---|---|---|---|---|---|
| zh | 1 | 0,628 | uroman 0,000 | -0,628 | pipeline MENANG — tidak diganti |
| th | 7 | 0,558 | uroman 0,118 | -0,439 | pipeline MENANG — tidak diganti |
| my | 2 | 0,161 | uroman 0,040 · aksh-iso 0,044 | -0,12 | pipeline MENANG — tidak diganti |
| ru | 21* | 0,479* | iuliia-bgn 0,564* | +0,085 | iuliia MENANG — SUDAH DIPASANG |

\*) ru diukur di korpus domain (21 lagu ber-romanisasi manusia luar Genius).

PELAJARAN: angka my 0,720 lama = campuran ref lokal-otomatis (4/6 lagu);
terhadap 2 ref MANUSIA asli = 0,161 — bacakan angka my apa adanya. F1-karakter
di korpus domain menggoda (uroman zh 0,41) tapi rujukan domain penuh gaya
berbeda + sampah; GATE-nya tetap Genius. Slugifier/IME/riset nama di topic =
tidak relevan utk mutu romanisasi lirik. unihandecode GPL — gugur.
