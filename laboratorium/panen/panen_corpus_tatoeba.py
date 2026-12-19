# -*- coding: utf-8 -*-
"""PANEN CORPUS penuh dari grafik Tatoeba [sentences.tar.bz2 + links.tar.bz2]:
SEMUA pasangan yang menyentuh 'ind' atau 'eng' x bahasa lingkup ->
korpus-paralel/<lang>.jsonl [merge anti-dobel]:
  - pasangan ind-<X>          -> jarak 1
  - pasangan eng-<X> + join en->id [kalimat eng sama persis] -> jarak 2
Bahasa lingkup: ja zh ko th ms tl vi ru km lo my tet en."""
import io, os, re, json, bz2, tarfile
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = os.path.join(R, "laboratorium", "sumber", "tatoeba")
KP = os.path.join(R, "laboratorium", "korpus-paralel")
LINGKUP = {"ind", "eng", "jpn", "cmn", "kor", "tha", "zsm", "tgl", "vie",
           "rus", "khm", "lao", "mya", "tet"}
KODE = {"jpn": "ja", "cmn": "zh", "kor": "ko", "tha": "th", "zsm": "ms",
        "tgl": "tl", "vie": "vi", "rus": "ru", "khm": "km", "lao": "lo",
        "mya": "my", "tet": "tet", "eng": "en"}

print("muat kalimat ...", flush=True)
kal = {}
with bz2.open(os.path.join(T, "sentences.tar.bz2"), "rt", encoding="utf-8", errors="ignore") as fh:
    for ln in fh:
        sel = ln.rstrip("\n").split("\t")
        if len(sel) >= 3 and sel[1] in LINGKUP:
            kal[sel[0]] = (sel[1], sel[2])
print("kalimat lingkup:", len(kal), flush=True)

# peta en -> id [teks en -> (teks id, id)] utk pivot
en2id = {}
p_en = os.path.join(KP, "en.jsonl")
if os.path.isfile(p_en):
    for ln in io.open(p_en, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
            en2id[nkey := re.sub(r"\s+", " ", r.get("s", "").strip().lower())] = (
                r.get("r", ""), r.get("rid", ""))
        except Exception:
            pass
print("peta en->id:", len(en2id), flush=True)

# kumpulkan pasangan per bahasa target
hasil = defaultdict(list)
lihat = defaultdict(set)
n = 0
with tarfile.open(os.path.join(T, "links.tar.bz2"), "r:bz2") as tf:
    for m in tf:
        if not m.isfile():
            continue
        n += 1
        fh = tf.extractfile(m)
        if fh is None:
            continue
        for raw in fh:
            try:
                a, _, b = raw.decode("utf-8", "ignore").rstrip("\n").partition("\t")
            except Exception:
                continue
            ka, kb = kal.get(a), kal.get(b)
            if not ka or not kb:
                continue
            la, ta = ka
            lb, tb = kb
            # pasangan ind-<X> langsung
            if la == "ind" and lb in KODE and lb != "eng":
                kunci = (ta, tb)
                if kunci not in lihat[lb]:
                    lihat[lb].add(kunci)
                    hasil[KODE[lb]].append({"s": tb, "sid": b, "r": ta, "rid": a, "jarak": 1})
            elif lb == "ind" and la in KODE and la != "eng":
                kunci = (tb, ta)
                if kunci not in lihat[la]:
                    lihat[la].add(kunci)
                    hasil[KODE[la]].append({"s": ta, "sid": a, "r": tb, "rid": b, "jarak": 1})
            # pasangan eng-<X> -> pivot via kalimat eng yang sama persis
            elif la == "eng" and lb in KODE and lb != "eng":
                jodoh = en2id.get(re.sub(r"\s+", " ", ta.strip().lower()))
                if jodoh:
                    kunci = (tb, jodoh[0])
                    if kunci not in lihat[lb]:
                        lihat[lb].add(kunci)
                        hasil[KODE[lb]].append({"s": tb, "sid": b, "r": jodoh[0], "rid": jodoh[1], "jarak": 2})
            elif lb == "eng" and la in KODE and la != "eng":
                jodoh = en2id.get(re.sub(r"\s+", " ", tb.strip().lower()))
                if jodoh:
                    kunci = (ta, jodoh[0])
                    if kunci not in lihat[la]:
                        lihat[la].add(kunci)
                        hasil[KODE[la]].append({"s": ta, "sid": a, "r": jodoh[0], "rid": jodoh[1], "jarak": 2})
        if n % 20 == 0:
            print("  ... %d baris links, total pasangan %d" %
                  (n, sum(len(v) for v in hasil.values())), flush=True)

# merge ke korpus-paralel [anti-dobel dgn isi lama]
for kode, rows in sorted(hasil.items()):
    p = os.path.join(KP, "%s.jsonl" % kode)
    sudah = set()
    lama = []
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
                k = (r.get("s", ""), r.get("r", ""))
                sudah.add(k)
                lama.append(r)
            except Exception:
                pass
    baru = [r for r in rows if (r["s"], r["r"]) not in sudah]
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        for r in lama + baru:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("%-4s lama %6d · baru %6d -> total %d" %
          (kode, len(lama), len(baru), len(lama) + len(baru)), flush=True)
print("SELESAI")
