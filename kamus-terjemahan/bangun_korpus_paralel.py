# -*- coding: utf-8 -*-
"""BANGUN KORPUS PARALEL dari unduhan massal Tatoeba (CC BY 2.0 FR, atribusi via ID):
- pasangan langsung ind-<bhs> (jarak 1)
- pasangan pivot eng: <bhs>-eng ∩ ind-eng via kalimat eng yang sama (jarak 2)
EKSKLUSI ID uji bench (anti bocor). Keluar: korpus-paralel/<kode>.jsonl (gabung
dgn pasangan API yang sudah ada, dedupe sid)."""
import io, os, json, re, bz2
from collections import defaultdict

R = "C:/Users/STAR Corps/Documents/frasa"
TAT = R + "/kamus-terjemahan/sumber/tatoeba"
PAR = R + "/kamus-terjemahan/korpus-paralel"
os.makedirs(PAR, exist_ok=True)
BHS = {"tha": "th", "jpn": "ja", "cmn": "zh", "kor": "ko", "hin": "hi", "tur": "tr",
       "vie": "vi", "tgl": "tl", "zsm": "ms", "rus": "ru", "fra": "fr", "deu": "de"}

# ID uji (anti bocor)
id_uji = set()
for ln in io.open(R + "/kamus/03-arti-dan-bukti/padanan-kalimat-tatoeba.md", encoding="utf-8").read().splitlines():
    for m in re.findall(r"`(\d+)`", ln):
        id_uji.add(m)
print("ID uji dikecualikan:", len(id_uji), flush=True)

def baca_links(nama):
    p = os.path.join(TAT, nama)
    if not os.path.isfile(p):
        return []
    return [tuple(l.split("\t")) for l in
            bz2.decompress(open(p, "rb").read()).decode("utf-8", "ignore").splitlines() if "\t" in l]

# himpun semua ID kalimat yang dibutuhkan + pasangan
perlu_id = set()
pasangan = {}       # kode -> set((lid, indid))
for t3, kode in BHS.items():
    pas = set()
    for a, b in baca_links("ind-%s-links.tsv.bz2" % t3):
        # kolom: ind_id \t lang_id (atau sebaliknya — dinormalisasi belakangan)
        pas.add((a, b))
        perlu_id.update((a, b))
    pasangan[kode] = pas

pivot_eng = {}      # eng_id -> set(ind_id)
for a, b in baca_links("ind-eng-links.tsv.bz2"):
    # satu sisi eng, satu sisi ind
    pivot_eng.setdefault(a, set()).add(b)
    pivot_eng.setdefault(b, set()).add(a)
    perlu_id.update((a, b))
lang_eng = {}       # kode -> eng_id -> set(lang_id)
for t3, kode in BHS.items():
    if not os.path.isfile(os.path.join(TAT, "%s-eng-links.tsv.bz2" % t3)):
        continue
    d = defaultdict(set)
    for a, b in baca_links("%s-eng-links.tsv.bz2" % t3):
        d[a].add(b)
        d[b].add(a)
        perlu_id.update((a, b))
    lang_eng[kode] = d

# baca sentences sekali jalan (filter perlu_id)
teks, bahasa_id = {}, {}
n = 0
import tarfile
with tarfile.open(os.path.join(TAT, "sentences.tar.bz2"), "r:bz2") as tf:
    for ang in tf:
        if not ang.isfile():
            continue
        f = tf.extractfile(ang)
        for ln in io.TextIOWrapper(f, encoding="utf-8", errors="ignore"):
            sel = ln.rstrip("\n").split("\t")
            if len(sel) >= 3 and sel[0] in perlu_id:
                teks[sel[0]] = sel[2]
                bahasa_id[sel[0]] = sel[1]
                n += 1
print("kalimat terpakai:", n, flush=True)

def tentukan_sisi(a, b):
    """(sumber, indonesia) berdasarkan bahasa kalimat."""
    la, lb = bahasa_id.get(a), bahasa_id.get(b)
    if la == "ind" and lb != "ind":
        return b, a
    if lb == "ind" and la != "ind":
        return a, b
    return None

for t3, kode in BHS.items():
    pasangan[kode] = set(pasangan[kode])
    # pivot via eng
    for eid, inds in pivot_eng.items():
        for lid in lang_eng.get(kode, {}).get(eid, ()):
            for indid in inds:
                pasangan[kode].add((lid, indid))
    kel = []
    for a, b in sorted(pasangan[kode]):
        sisi = tentukan_sisi(a, b)
        if not sisi:
            continue
        s, r = sisi
        if s in id_uji or r in id_uji:        # anti bocor
            continue
        if s not in teks or r not in teks:
            continue
        kel.append({"s": teks[s], "sid": s, "r": teks[r], "rid": r, "jarak": 2 if (a, b) not in pasangan.get("asli_" + kode, set()) else 1})
    # gabung dgn API lama (dedupe)
    p = os.path.join(PAR, "%s.jsonl" % kode)
    sudah = {}
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8"):
            r = json.loads(ln)
            sudah[r["sid"]] = r
    for x in kel:
        sudah[x["sid"]] = x
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        for x in sorted(sudah.values(), key=lambda z: z["sid"]):
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print("%-3s pasangan latih: %d" % (kode, len(sudah)), flush=True)
print("SELESAI ->", PAR)
