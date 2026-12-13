# -*- coding: utf-8 -*-
"""TARIK PASANGAN SEA [km/lo/my/tet] ke korpus-paralel dari Tatoeba
[masih di sumber/tatoeba/]: langsung ind-<bhs> [jarak 1] + pivot eng
[jarak 2] -> korpus-paralel/<kode>.jsonl [format sama dgn file lain].
Kelengkapan 4 bahasa baru yang selama ini TIDAK masuk daftar alat."""
import io, os, re, json, bz2
from collections import defaultdict

R = "C:/Users/STAR Corps/Documents/frasa"
T = os.path.join(R, "laboratorium", "sumber", "tatoeba")
KP = os.path.join(R, "laboratorium", "korpus-paralel")
NAMA = {"khm": "km", "lao": "lo", "mya": "my", "tet": "tet"}

# muat kalimat yang diperlukan saja
perlu = {"ind", "eng"} | set(NAMA)
kal = {}
p = os.path.join(T, "sentences.tar.bz2")
with bz2.open(p, "rt", encoding="utf-8", errors="ignore") as fh:
    for ln in fh:
        sel = ln.rstrip("\n").split("\t")
        if len(sel) >= 3 and sel[1] in perlu:
            kal[sel[0]] = (sel[1], sel[2])
print("kalimat termuat:", len(kal), flush=True)

def muat_link(nama):
    p = os.path.join(T, "%s-links.tsv.bz2" % nama)
    pas = []
    if not os.path.isfile(p):
        return pas
    try:
        with bz2.open(p, "rt", encoding="utf-8", errors="ignore") as fh:
            for ln in fh:
                a, _, b = ln.rstrip("\n").partition("\t")
                if a in kal and b in kal:
                    pas.append((a, b))
    except OSError:
        print("  [peringatan] %s terpotong -> %d baris sejauh ini dipakai" % (nama, len(pas)), flush=True)
    return pas

ind = defaultdict(dict)      # lang -> {id_ind: teks}
for kode3 in NAMA:
    for a, b in muat_link("ind-%s" % kode3):
        sa, sb = kal[a], kal[b]
        if sa[0] == "ind":
            ind[kode3][a] = (b, sb[1])
        else:
            ind[kode3][b] = (a, sa[1])

# pivot eng: xxx-eng + ind-eng -> pasangan jarak 2
ind_eng = {}
for a, b in muat_link("ind-eng"):
    sa, sb = kal[a], kal[b]
    if sa[0] == "ind":
        ind_eng[b] = (a, sa[1])      # key = id ENG, nilai = (id ind, teks ind)
    else:
        ind_eng[a] = (b, sb[1])

for kode3, kode in NAMA.items():
    baris = []
    lihat = set()
    for id_ind, (id_x, teks_x) in ind[kode3].items():
        r = kal[id_ind][1]
        kunci = (teks_x, r)
        if kunci in lihat:
            continue
        lihat.add(kunci)
        baris.append({"s": teks_x, "sid": id_x, "r": r, "rid": id_ind, "jarak": 1})
    # pivot
    eng_ind = {}
    for a, b in muat_link("%s-eng" % kode3):
        sa, sb = kal[a], kal[b]
        if sa[0] == "eng":
            eng_ind.setdefault(a, []).append((b, sb[1]))
        else:
            eng_ind.setdefault(b, []).append((a, sa[1]))
    for id_eng, (id_ind, r) in ind_eng.items():
        for id_x, teks_x in eng_ind.get(id_eng, []):
            kunci = (teks_x, r)
            if kunci in lihat:
                continue
            lihat.add(kunci)
            baris.append({"s": teks_x, "sid": id_x, "r": r, "rid": id_ind, "jarak": 2})
    with io.open(os.path.join(KP, "%s.jsonl" % kode), "w", encoding="utf-8", newline="\n") as f:
        for b in baris:
            f.write(json.dumps(b, ensure_ascii=False) + "\n")
    langsung = sum(1 for b in baris if b["jarak"] == 1)
    print("%-4s %d pasangan [langsung %d]" % (kode, len(baris), langsung), flush=True)
print("SELESAI")
