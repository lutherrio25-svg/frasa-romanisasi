# Baseline sacreBLEU / chrF — bench terjemahan frasa

- sumber: `hasil/bench-kamus/uji-terjemahan.log` (834 pasangan, output mesin tanpa LLM)
- referensi: terjemahan manusia Tatoeba (kolom `manusia`)
- skrip: `alat/bench_sacrebleu.py` · sacrebleu 2.6.0

## TOTAL

- **sacreBLEU: 3.13** (nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.6.0)
- **chrF: 35.88** (nrefs:1|case:mixed|eff:yes|nc:6|nw:0|space:no|version:2.6.0)

## Per bahasa sumber

| kode | n | sacreBLEU | chrF |
|---|---|---|---|
| ja | 101 | 2.39 | 33.53 |
| ko | 105 | 2.14 | 33.14 |
| ms | 109 | 1.60 | 37.67 |
| ru | 100 | 5.18 | 40.08 |
| th | 114 | 2.33 | 33.94 |
| tl | 102 | 5.03 | 37.58 |
| vi | 101 | 2.32 | 35.02 |
| zh | 102 | 3.66 | 35.89 |
