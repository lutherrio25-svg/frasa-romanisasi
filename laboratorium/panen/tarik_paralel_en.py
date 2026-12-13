# -*- coding: utf-8 -*-
"""TARIK pasangan EN<->ID [pivot!] ke korpus-paralel/en.jsonl dari Tatoeba
[ind-eng links, jarak 1] — bahasa pivot selama ini TIDAK punya korpus
paralel sendiri [hanya dipakai sbg jembatan]."""
import io, os, json, bz2
from collections import Counter

R = "C:/Users/STAR Corps/Documents/frasa"
T = os.path.join(R, "laboratorium", "sumber", "tatoeba")
KP = os.path.join(R, "laboratorium", "korpus-paralel")

kal = {}
with bz2.open(os.path.join(T, "sentences.tar.bz2"), "rt", encoding="utf-8", errors="ignore") as fh:
    for ln in fh:
        sel = ln.rstrip("\n").split("\t")
        if len(sel) >= 3 and sel[1] in ("ind", "eng"):
            kal[sel[0]] = (sel[1], sel[2])

baris, lihat = [], set()
with bz2.open(os.path.join(T, "ind-eng-links.tsv.bz2"), "rt", encoding="utf-8", errors="ignore") as fh:
    for ln in fh:
        a, _, b = ln.rstrip("\n").partition("\t")
        if a not in kal or b not in kal:
            continue
        sa, sb = kal[a], kal[b]
        if sa[0] == "eng":
            s, sid, r, rid = sa[1], a, sb[1], b
        elif sb[0] == "eng":
            s, sid, r, rid = sb[1], b, sa[1], a
        else:
            continue
        kunci = (s, r)
        if kunci in lihat:
            continue
        lihat.add(kunci)
        baris.append({"s": s, "sid": sid, "r": r, "rid": rid, "jarak": 1})

with io.open(os.path.join(KP, "en.jsonl"), "w", encoding="utf-8", newline="\n") as f:
    for b in baris:
        f.write(json.dumps(b, ensure_ascii=False) + "\n")
print("en: %d pasangan [dedupe dari %d link]" % (len(baris), len(lihat)))
