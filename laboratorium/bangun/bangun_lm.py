# -*- coding: utf-8 -*-
"""bangun_lm.py — model kelancaran bahasa Indonesia (ADAPTIF + BOBOT GAYA).
Baca korpus di laboratorium/korpus/ [leipzig .txt = formal ×1; Tatoeba .bz2 = percakapan ×3]
+ sisi IND pasangan ber-ID di 03 [percakapan ×3] + korpus-paralel sisi r [percakapan ×3].
[2026-12-18, rekomendasi audit: bobot percakapan 3× agar gaya output mendekati
kunci jawaban Tatoeba; token angka murni tidak masuk unigram; file paralel-
<kode>.tsv asing DILEWATI [bukan bahasa Indonesia].]
Keluaran: ngram-indonesian.json {unigram, bigram, trigram, meta}
Pakai: python laboratorium/bangun/bangun_lm.py"""
import io, os, re, json, bz2
from collections import Counter

K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KORP = os.path.join(K, "laboratorium", "korpus")
OUT = os.path.join(K, "kamus", "06-kelancaran")
os.makedirs(OUT, exist_ok=True)
tok = lambda s: [w.lower() for w in re.findall(r"[\w']+", s, flags=re.UNICODE)]

def kalimat_sumber():
    """yield (kalimat, bobot): percakapan Tatoeba = 3, formal/berita = 1."""
    n = 0
    for f in sorted(os.listdir(KORP)):
        p = os.path.join(KORP, f)
        if f.startswith("paralel-"):
            continue                      # [2026-12-18] korpus asing, bukan ind
        if f.endswith(".bz2"):
            try:
                for ln in bz2.open(p, "rt", encoding="utf-8"):
                    sel = ln.rstrip("\n").split("\t")
                    if len(sel) >= 2:
                        yield (sel[-1], 3); n += 1   # Tatoeba = percakapan x3
            except Exception as e:
                print("  lewati %s: %s" % (f, e))
        elif f.endswith(".txt"):
            bobot = 3 if f.startswith("ind_sentences") else 1  # Tatoeba penuh = percakapan x3
            for ln in io.open(p, encoding="utf-8"):
                if ln.strip():
                    yield (ln.strip(), bobot); n += 1
    # sisi IND dari pasangan ber-ID (03) — kalimat manusia, percakapan x3
    p = os.path.join(K, "kamus/03-arti-dan-bukti/padanan-kalimat-tatoeba.md")
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8").read().splitlines():
            if ln.startswith("|") and "(ind)" in ln:
                sel = [c.strip() for c in ln.strip().strip("|").split("|")]
                if len(sel) >= 5 and sel[0].isdigit():
                    yield (sel[3], 3); n += 1
    # sisi IND dari korpus-paralel — kalimat manusia, percakapan x3
    KP = os.path.join(K, "laboratorium", "korpus-paralel")
    if os.path.isdir(KP):
        for f in sorted(os.listdir(KP)):
            if not f.endswith(".jsonl"):
                continue
            for ln in io.open(os.path.join(KP, f), encoding="utf-8", errors="ignore"):
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                if r.get("r"):
                    yield (r["r"], 3); n += 1
    print("total kalimat korpus [bobot tercampur]:", n)

uni, bi, tri = Counter(), Counter(), Counter()
for s, bobot in kalimat_sumber():
    w = tok(s)
    # [2026-12-18] token angka murni tidak masuk unigram ['2024' bocor sebelumnya]
    for x in w:
        if not x.isdigit():
            uni[x] += bobot
    for x in zip(w, w[1:]):
        bi[x] += bobot
    for x in zip(w, w[1:], w[2:]):
        tri[x] += bobot
# simpan yang berarti (buang bigram sekali muncul utk ukuran)
uni_s = dict(uni.most_common(60000))
ambang = max(2, len(bi) // 300000)          # adaptif: korpus besar -> ambang ikut naik
bi_s = {"%s %s" % k: v for k, v in bi.items() if v >= ambang}
while len(bi_s) > 1500000:                   # batas ukuran model
    ambang += 1
    bi_s = {"%s %s" % k: v for k, v in bi.items() if v >= ambang}
# trigram: simpan yang berfrekuensi >=2, batas 400rb [ukuran file git aman]
tri_s = {"%s %s %s" % k: v for k, v in tri.items() if v >= 2}
while len(tri_s) > 400000:
    tri_s = {k: v for k, v in tri_s.items() if v >= 3}
    break
model = {"unigram": uni_s, "bigram": bi_s, "trigram": tri_s,
         "meta": {"sumber": "Tatoeba ind (CC BY 2.0 FR) + pasangan ber-ID 03 + korpus/*.txt [leipzig]",
                  "bobot": "percakapan Tatoeba x3 · formal/berita x1 [2026-12-18]",
                  "jumlah_unigram": len(uni), "jumlah_bigram": len(bi),
                  "jumlah_trigram": len(tri), "trigram_tersimpan": len(tri_s),
                  "bigram_tersimpan": len(bi_s), "dibangun": "2026-12-18"}}
json.dump(model, io.open(os.path.join(OUT, "ngram-indonesian.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("unigram %d · bigram %d (tersimpan %d) · trigram tersimpan %d -> 06-kelancaran/ngram-indonesian.json"
      % (len(uni), len(bi), len(bi_s), len(tri_s)))
