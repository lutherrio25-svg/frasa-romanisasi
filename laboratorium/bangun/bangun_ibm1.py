# -*- coding: utf-8 -*-
"""IBM MODEL 1 (EM) + ekstraksi frasa dari korpus paralel Tatoeba.
Iterasi EM menghasilkan t(r|s) bersih (pengganti ko-occurrence berisik),
lalu alignment Viterbi -> tabel frasa 2-3 kata (penawar parafraz).
Keluar: mesin/ibm1-<kode>.jsonl (t kata) + mesin/frasa-<kode>.jsonl (tabel frasa)
Pakai: python bangun_ibm1.py [--iter 8] [--bahasa ms,th]"""
import io, os, sys, json, re, unicodedata
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import tokenisasi
PAR = R + "/laboratorium/korpus-paralel"
OUT = R + "/laboratorium/mesin"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
a = sys.argv
ITER = int(a[a.index("--iter") + 1]) if "--iter" in a else 8
PILIH = a[a.index("--bahasa") + 1].split(",") if "--bahasa" in a else None

def tok_id(s):
    return [norm(w) for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]

for fn in sorted(os.listdir(PAR)) if os.path.isdir(PAR) else []:
    if not fn.endswith(".jsonl"):
        continue
    kode = fn[:-6]
    if PILIH and kode not in PILIH:
        continue
    pas = []
    for ln in io.open(os.path.join(PAR, fn), encoding="utf-8"):
        r = json.loads(ln)
        try:
            s = [norm(x) for x in tokenisasi(kode, r["s"])]
        except Exception:
            s = [norm(w) for w in r["s"].split()]
        t = tok_id(r["r"])
        if s and t and len(s) <= 40 and len(t) <= 40:
            pas.append((s, t))
    # ---- IBM Model 1 EM ----
    t_rs = defaultdict(lambda: defaultdict(float))     # t[r][s]
    for s, t in pas:
        for r in t:
            for x in s:
                t_rs[r][x] += 1.0                       # inisialisasi (dinormalisasi EM)
    for it in range(ITER):
        hitung = defaultdict(lambda: defaultdict(float))
        total_s = defaultdict(float)
        for s, t in pas:
            for r in t:
                z = sum(t_rs[r].get(x, 0.0) for x in s) or 1e-9
                for x in s:
                    c = t_rs[r].get(x, 0.0) / z
                    hitung[r][x] += c
                    total_s[r] += c
        t_rs = defaultdict(lambda: defaultdict(float))
        for r in hitung:
            for x in hitung[r]:
                t_rs[r][x] = hitung[r][x] / (total_s[r] or 1.0)
        print("   %s iterasi %d: %d kata-ID" % (kode, it + 1, len(t_rs)), flush=True)
    # simpan t(s|r) terbaik per kata sumber (balik arah utk lookup sumber)
    pilih_s = defaultdict(list)
    for r in t_rs:
        for s in t_rs[r]:
            pilih_s[s].append((t_rs[r][s], r))
    kel = []
    for s, daftar in pilih_s.items():
        if len(s) < 2 or s.isdigit():
            continue
        daftar.sort(reverse=True)
        atas = [(sk, r) for sk, r in daftar[:4] if sk >= 0.05]
        if atas:
            kel.append({"kata": s, "pilihan": [r for sk, r in atas], "skor": [round(sk, 3) for sk, r in atas]})
    kel.sort(key=lambda x: x["kata"])
    p1 = os.path.join(OUT, "ibm1-%s.jsonl" % kode)
    with io.open(p1, "w", encoding="utf-8", newline="\n") as f:
        for x in kel:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    # ---- ekstraksi frasa: pasangan frasa 2-3 kata dengan saling-terbaik ----
    frasa = defaultdict(lambda: defaultdict(float))
    for s, t in pas:
        # alignment kasar: setiap s -> r dengan t(r|s) tertinggi yang ada
        for i in range(len(s)):
            terbaik, br = -1, None
            for j in range(len(t)):
                sk = t_rs.get(t[j], {}).get(s[i], 0.0)
                if sk > terbaik:
                    terbaik, br = sk, j
            if br is None:
                continue
            for Ls in (2, 3):
                for Lt in (2, 3):
                    if i + Ls <= len(s) and br + Lt <= len(t):
                        fs = " ".join(s[i:i + Ls])
                        ft = " ".join(t[br:br + Lt])
                        frasa[fs][ft] += 1
    kel2 = []
    for fs, cnt in frasa.items():
        tot = sum(cnt.values())
        atas = [(n, ft) for ft, n in sorted(cnt.items(), key=lambda x: -x[1])[:3] if n >= 3 and n / tot >= 0.5]
        if atas:
            kel2.append({"frasa": fs, "padanan": [ft for n, ft in atas]})
    kel2.sort(key=lambda x: x["frasa"])
    p2 = os.path.join(OUT, "frasa-%s.jsonl" % kode)
    with io.open(p2, "w", encoding="utf-8", newline="\n") as f:
        for x in kel2:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print("%-3s pasangan %d -> t-kata %d · frasa %d" % (kode, len(pas), len(kel), len(kel2)), flush=True)
print("SELESAI")
