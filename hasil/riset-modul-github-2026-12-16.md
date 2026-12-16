# Riset Modul GitHub untuk Proyek Frasa — 2026-12-16

Sumber: 7 topik GitHub (machine-translation · dictionary · nlp · lyrics ·
transliteration · romanization · dialogue). Disaring untuk mesin **offline
TANPA LLM** — yang neural/LLM sengaja ditandai TIDAK untuk inti produk.

## 1. ROMANISASI / TRANSLITERASI (inti produk — PRIORITAS TINGGI)

| Modul | Repo | Bintang | Untuk kita |
|---|---|---|---|
| **anyascii** | anyascii/anyascii | 430 | acuan arsitektur API kita (romanize ala anyascii) — pertahankan jadi fallback |
| **iuliia-py** | nalgeon/iuliia-py | 127 | Cyrillic→Latin (29 skema) — SUDAH terpasang utk ru |
| **uroman-rs** | o24s/uroman-rs | 42 | uroman versi Rust [cepat] — pengganti pip bila perlu km/lo/my |
| **korean-romanizer** | osori/korean-romanizer | 116 | romanisasi ko resmi (Revised Romanization) |
| **jaconv** | ikegami-yukino/jaconv | 350 | konversi kana hira/kata/han/zen — bahan tokenisasi ja |
| **taibun** | andreihar/taibun | 52 | pola tokenizer+transliterer (Hokkien) — rujukan desain |
| **limax** | lovell/limax | 607 | i18n slug + pinyin/hepburn |
| **romanize-names** | muan/romanize-names | 100 | romanisasi nama zh-TW [Wade-Giles] |

## 2. KAMUS / SUMBER BANK (ekspansi cakupan 80%)

| Modul | Repo | Bintang | Untuk kita |
|---|---|---|---|
| **pyglossary** | ilius/pyglossary | 2.700 | KONVERTOR format kamus (StarDict/Babylon/dsb) -> impor ribuan kamus offline ke bank |
| **mecab-ipadic-neologd** | neologd/mecab-ipadic-neologd | 2.800 | kamus neologisme ja + NER -> ekspansi bank ja |
| **yomitan** | yomidevs/yomitan | 3.000 | format kamus ja (JMdict-based) + glosa contoh native |
| **goldendict-ng** | xiaoyifang/goldendict-ng | 3.200 | engine pembaca kamus multi-format [validasi data] |

## 3. TERJEMAHAN STATISTIK / ALAT (kelas frasa 26,4% + arti salah 27,2%)

| Modul | Repo | Untuk kita |
|---|---|---|
| **fast_align** | clab/fast_align [Moses] | aligner cepat utk korpus 113rb -> ibm1/pilihan/frasa naik mutu |
| **mgiza / GIZA++** | MosesSMT/mgiza | alignment IBM-model penuh (bukan cuma ibm1 kasar) |
| **sacrebleu** | mjpost/sacrebleu | metrik bench resmi (pengganti rumus recall/prec sendiri) |
| **sentencepiece** | google/sentencepiece | subword utk ko/ja/zh [fragmen segmentasi] |
| **nlg-eval** | Maluuba/nlg-eval | metrik NLG tambahan |

## 4. TOKENISER PER BAHASA (masalah segmentasi timur)

| Bahasa | Modul | Repo |
|---|---|---|
| ja | fugashi + mecab-ipadic-neologd | polm/fugashi |
| zh | pkuseg / jieba | lancopku/pkuseg-python |
| ko | konlpy / kiwipiepy | konlpy/konlpy · bab2min/kiwipiepy |
| th | pythainlp [SUDAH dipakai] | PyThaiNLP/pythainlp |
| km | khmernlp / khmer-segmenter | khmer-nlp |
| vi | pyvi | trungtv/pyvi |

## 5. DOMAIN LIRIK (bukti & data lirik)

| Modul | Repo | Bintang | Untuk kita |
|---|---|---|---|
| **163MusicLyrics** | jitwxs/163MusicLyrics | 4.300 | sumber lirik LRC multi-bahasa -> data uji domain lirik |
| **lrcget** | tranxuanthang/lrcget | — | pengunduh lirik batch (CLI) |
| **LyricsX** | ddddxxx/LyricsX | 5.300 | format/penyusunan lirik ber-waktu |
| **spicylyrics** | spicylyrics/mobile | 106 | lirik ter-sinkron kata + ROMANISASI [pola relevan] |

## 6. DIALOGUE (pengembangan ke depan — bukan prioritas inti)

| Modul | Repo | Bintang | Untuk kita |
|---|---|---|---|
| **AnyQ** | baidu/AnyQ | 2.600 | pencocokan semantik FAQ tanpa neural berat |
| **dstc8-schema-guided-dialogue** | google-research-datasets | 610 | dataset pola dialog |
| **YarnSpinner** | YarnSpinnerTool | 2.900 | format penulisan pola dialog [referensi struktur] |

## 7. TIDAK untuk inti produk [neural/LLM — catat saja]

transformers · LlamaFactory · OpenNMT · CTranslate2 · NeMo · espnet ·
tensor2tensor · seq2seq · argos-translate · DialoGPT · mPLUG-Owl ·
LLMUnity · FinGPT · langextract — semua neural; dipakai hanya bila
produk nanti punya mode "online/opsional", bukan inti tanpa-LLM.

## Urutan adopsi yang disarankan

1. **fast_align + mgiza** -> tabel frasa/ibm1 berkualitas [kelas 26,4% + 27,2%]
2. **pyglossary** -> impor kamus offline eksternal ke bank [kelas 43,9%]
3. **sentencepiece + fugashi/pkuseg/kiwipiepy** -> segmentasi timur
4. **sacrebleu** -> metrik bench resmi
5. **163MusicLyrics/lrcget** -> data lirik domain
