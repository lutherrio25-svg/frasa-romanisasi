# -*- coding: utf-8 -*-
"""Bangun tabel frekuensi kata INDONESIA dari korpus 1jt kalimat — prior pilihan
sinonim: di antara kandidat sepadan, pilih yang paling lazim dipakai manusia.
Keluar: laboratorium/mesin/frek-ind.json (50rb teratas)."""
import io, os, re, json
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KORPUS = R + "/laboratorium/korpus"
OUT = R + "/laboratorium/mesin/frek-ind.json"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

frek = Counter()
n_kal = 0
for f in sorted(os.listdir(KORPUS)):
    if not f.endswith(".txt"):
        continue
    for ln in io.open(os.path.join(KORPUS, f), encoding="utf-8", errors="ignore"):
        ln = ln.strip()
        if not ln or ln.startswith("<!--"):
            continue
        n_kal += 1
        for w in ln.lower().split():
            w = re.sub(r"^[^\w\u00c0-\u024f]+|[^\w\u00c0-\u024f]+$", "", w)
            if len(w) >= 2:
                frek[w] += 1
print("kalimat:", n_kal, "| kata unik:", len(frek))
atas = dict(frek.most_common(50000))
io.open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(atas, ensure_ascii=False))
print("tersimpan:", OUT, "| entri:", len(atas))
print("top 10:", frek.most_common(10))
