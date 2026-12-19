# -*- coding: utf-8 -*-
"""BANGUN KAMUS STATISTIK pilihan kata dari korpus paralel (tatoeba latihan,
ID uji sudah dikecualikan saat penarikan). Alignment: posisi (bobot 3 bila
jumlah token sama) + ko-occurrence (bobot 1). Peringkat p(r|s), ambang >=3.
Keluar: laboratorium/mesin/pilihan-statistik-<kode>.jsonl
Pakai: python bangun_kamus_statistik.py [--bahasa ms,th]"""
import io, os, sys, json, re, unicodedata
from collections import Counter, defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import tokenisasi
PAR = R + "/laboratorium/korpus-paralel"
OUT = R + "/laboratorium/mesin"
os.makedirs(OUT, exist_ok=True)
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
a = sys.argv
PILIH = a[a.index("--bahasa") + 1].split(",") if "--bahasa" in a else None

def tok_id(s):
    return [norm(w) for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE) if len(w) >= 2]

for fn in sorted(os.listdir(PAR)) if os.path.isdir(PAR) else []:
    if not fn.endswith(".jsonl"):
        continue
    kode = fn[:-6]
    if PILIH and kode not in PILIH:
        continue
    pas = [json.loads(ln) for ln in io.open(os.path.join(PAR, fn), encoding="utf-8")]
    hitung = defaultdict(Counter)
    for p in pas:
        try:
            s_toks = [norm(x) for x in tokenisasi(kode, p["s"])]
        except Exception:
            s_toks = [norm(w) for w in p["s"].split()]
        r_toks = tok_id(p["r"])
        if not s_toks or not r_toks:
            continue
        for s in s_toks:
            for r in r_toks:
                hitung[s][r] += 1                      # ko-occurrence
        if len(s_toks) == len(r_toks):
            for s, r in zip(s_toks, r_toks):
                hitung[s][r] += 2                      # posisi: bobot ekstra
    kel = []
    for s, cnt in hitung.items():
        if len(s) < 2 or s.isdigit():
            continue
        tot = sum(cnt.values())
        top = [(r, n) for r, n in cnt.most_common(6) if n >= 3 and n / tot >= 0.12]
        if top:
            kel.append({"kata": s, "pilihan": [r for r, n in top]})
    kel.sort(key=lambda x: x["kata"])
    p2 = os.path.join(OUT, "pilihan-statistik-%s.jsonl" % kode)
    with io.open(p2, "w", encoding="utf-8", newline="\n") as f:
        for x in kel:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print("%-4s pasangan latih %d -> kata statistik %d" % (kode, len(pas), len(kel)), flush=True)
print("SELESAI")
