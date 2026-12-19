# -*- coding: utf-8 -*-
"""SIAP KAMUS-LUAR: konversi sumber kamus-luar [kata<TAB>arti] ->
  a) laboratorium/sumber/kata-<lang>-kamus-luar.txt — kolom KATA saja,
     satu kata per baris [varian dipisah '|' jadi baris sendiri],
  b) kamus/03-arti-dan-bukti/mesin/kamus-luar-<lang>.jsonl —
     {"kata","pilihan"} [arti dibersihkan dari markup HTML] utk tier baru.
Idempoten: tulis ulang penuh tiap jalan."""
import io, os, re, html, json

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUMBER = os.path.join(R, "laboratorium", "sumber", "kamus-luar")
MESIN = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
FILE2LANG = {
    "wiktionary-stardict-th-en.txt": "thai",
    "wiktionary-stardict-tl-en.txt": "tagalog",
    "khmer-chuon-nath-spice.txt": "khmer",
    "wiktionary-stardict-lo-en.txt": "lao",
    "wiktionary-stardict-my-en.txt": "burmese",
}
TAG_RE = re.compile(r"<[^>]+>")
LI_RE = re.compile(r"<li[^>]*>(.*?)</li>", re.S | re.I)

def bersih(s):
    s = s.replace("\\n", " ").replace("\r", " ").replace("\n", " ")
    s = TAG_RE.sub(" ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()

def pilihan(arti):
    li = [bersih(x) for x in LI_RE.findall(arti)]
    li = [x for x in li if x]
    if li:
        return li
    t = bersih(arti)
    return [t] if t else []

os.makedirs(MESIN, exist_ok=True)
tot_kata = {}
for fn, lang in FILE2LANG.items():
    urut, kset, entri = [], set(), {}
    nbar = 0
    for ln in io.open(os.path.join(SUMBER, fn), encoding="utf-8", errors="ignore"):
        ln = ln.rstrip("\r\n")
        if not ln.strip() or ln.startswith("##"):
            continue
        nbar += 1
        head, _, arti = ln.partition("\t")
        pil = pilihan(arti)
        for var in head.split("|"):
            w = var.strip()
            if not w or not any(c.isalnum() for c in w):
                continue
            if "{" in w or "<" in w:
                continue  # template/markup bocor — bukan kata
            if w not in kset:
                kset.add(w)
                urut.append(w)
                entri[w] = pil
    with io.open(os.path.join(R, "laboratorium", "sumber", "kata-%s-kamus-luar.txt" % lang),
                 "w", encoding="utf-8", newline="\n") as f:
        for w in urut:
            f.write(w + "\n")
    with io.open(os.path.join(MESIN, "kamus-luar-%s.jsonl" % lang),
                 "w", encoding="utf-8", newline="\n") as f:
        for w in urut:
            f.write(json.dumps({"kata": w, "pilihan": entri[w]}, ensure_ascii=False) + "\n")
    tot_kata[lang] = len(urut)
    print("%-9s baris=%-6d kata_unik=%-6d -> kata-%s-kamus-luar.txt + kamus-luar-%s.jsonl"
          % (lang, nbar, len(urut), lang, lang))
print("TOTAL kata unik:", sum(tot_kata.values()))
