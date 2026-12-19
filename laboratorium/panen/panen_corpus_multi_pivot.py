# -*- coding: utf-8 -*-
"""PANEN CORPUS MULTI-PIVOT — perluasan panen_corpus_tatoeba.py:
selain pasangan ind-<X> langsung + pivot Inggris, kini pivot antar bahasa
sasaran: <X>-<P> digabung lewat teks P yang sudah punya padanan Indonesia
[di korpus-paralel]. Target: bahasa kering [lo 29 · tet 26 · my 165 · km 410]
+ penguat frasa ja/zh/ko/th.

Sumber: sumber/tatoeba/sentences.tar.bz2 + links.tar.bz2 [unduh otomatis
bila tiada — URL di sumber/README]. Idempoten: merge anti-dobel dengan
korpus-paralel yang ada. Aman dijalankan ulang kapan saja."""
import io, os, re, json, bz2, tarfile, subprocess
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = os.path.join(R, "laboratorium", "sumber", "tatoeba")
KP = os.path.join(R, "laboratorium", "korpus-paralel")
os.makedirs(T, exist_ok=True)
UNDUH = {
 "sentences.tar.bz2": "https://downloads.tatoeba.org/exports/sentences.tar.bz2",
 "links.tar.bz2": "https://downloads.tatoeba.org/exports/links.tar.bz2",
}
for f, u in UNDUH.items():
    p = os.path.join(T, f)
    if not os.path.isfile(p):
        print("unduh", f, flush=True)
        subprocess.call(["curl", "-sL", "--max-time", "2400", "-o", p, u])

LINGKUP = {"ind", "eng", "jpn", "cmn", "kor", "tha", "zsm", "tgl", "vie",
           "rus", "khm", "lao", "mya", "tet"}
KODE = {"jpn": "ja", "cmn": "zh", "kor": "ko", "tha": "th", "zsm": "ms",
        "tgl": "tl", "vie": "vi", "rus": "ru", "khm": "km", "lao": "lo",
        "mya": "my", "tet": "tet", "eng": "en", "ind": "id"}
PIVOT = ["ja", "ru", "zh", "ko", "th", "tl", "vi", "ms"]   # yang kaya pasangan id
nk = lambda s: re.sub(r"\s+", " ", s.strip().lower())

# peta pivot: teks P -> (teks id, id baris) dari korpus-paralel yang ada
peta = {}
for P in PIVOT:
    h = {}
    p = os.path.join(KP, "%s.jsonl" % P)
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
                h.setdefault(nk(r["s"]), (r["r"], r.get("rid", "")))
            except Exception:
                pass
    peta[P] = h
    print("peta pivot %-3s: %d teks" % (P, len(h)), flush=True)

print("muat kalimat ...", flush=True)
kal = {}
with bz2.open(os.path.join(T, "sentences.tar.bz2"), "rt", encoding="utf-8", errors="ignore") as fh:
    for ln in fh:
        sel = ln.rstrip("\n").split("\t")
        if len(sel) >= 3 and sel[1] in LINGKUP:
            kal[sel[0]] = (sel[1], sel[2])
print("kalimat lingkup:", len(kal), flush=True)

hasil = defaultdict(list)
lihat = defaultdict(set)
n = 0
with tarfile.open(os.path.join(T, "links.tar.bz2"), "r:bz2") as tf:
    for m in tf:
        if not m.isfile():
            continue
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
            # langsung ind-<X>
            if la == "ind" and lb in KODE and lb != "eng":
                if (tb, ta) not in lihat[lb]:
                    lihat[lb].add((tb, ta))
                    hasil[KODE[lb]].append({"s": tb, "sid": b, "r": ta, "rid": a, "jarak": 1})
            elif lb == "ind" and la in KODE and la != "eng":
                if (ta, tb) not in lihat[la]:
                    lihat[la].add((ta, tb))
                    hasil[KODE[la]].append({"s": ta, "sid": a, "r": tb, "rid": b, "jarak": 1})
            else:
                # pivot antar bahasa sasaran: <X>-<P> lewat teks P -> id
                for (lx, tx, ix), (lp, tp, ip) in (((la, ta, a), (lb, tb, b)),
                                                   ((lb, tb, b), (la, ta, a))):
                    PX = KODE.get(lx)
                    PP = KODE.get(lp)
                    if PX and PP and PX != PP and PP in peta:
                        jodoh = peta[PP].get(nk(tp))
                        if jodoh and PX != "id":
                            kunci = (tx, jodoh[0])
                            if kunci not in lihat[PX]:
                                lihat[PX].add(kunci)
                                hasil[PX].append({"s": tx, "sid": ix, "r": jodoh[0],
                                                  "rid": jodoh[1], "jarak": 2})
        n += 1
        if n % 20 == 0:
            print("  ... %d baris links · total baru %d" %
                  (n, sum(len(v) for v in hasil.values())), flush=True)

for kode, rows in sorted(hasil.items()):
    p = os.path.join(KP, "%s.jsonl" % kode)
    sudah, lama = set(), []
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
                sudah.add((r.get("s", ""), r.get("r", "")))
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
