# -*- coding: utf-8 -*-
"""Uji head-to-head: MESIN kita vs GOOGLE TRANSLATE pada bench 1.339 pasangan
(rujukan = terjemahan manusia Tatoeba). Google via endpoint web gtx (keyless).
Keluaran: hasil/bench-kamus/head-to-head.md
Pakai: python uji_head_to_head.py"""
import io, os, re, json, time, urllib.request, urllib.parse
from collections import Counter

K3 = "C:/Users/STAR Corps/Documents/frasa/kamus/03-arti-dan-bukti"
KODE = {"Thai": "th", "Japanese": "ja", "Chinese": "zh", "Korean": "ko", "Arabic": "ar",
        "Hindi": "hi", "Turkish": "tr", "Vietnamese": "vi", "Tagalog": "tl",
        "Malay": "ms", "Russian": "ru", "French": "fr", "German": "de"}
GCODE = {"th": "th", "ja": "ja", "zh": "zh-CN", "ko": "ko", "ar": "ar", "hi": "hi",
         "tr": "tr", "vi": "vi", "tl": "tl", "ms": "ms", "ru": "ru", "fr": "fr", "de": "de"}
tok = lambda s: Counter(w.lower() for w in re.findall(r"[\w']+", s, flags=re.UNICODE))

# kumpulkan pasangan
pasangan = []
kode = None
for ln in io.open(K3 + "/padanan-kalimat-tatoeba.md", encoding="utf-8").read().splitlines():
    m = re.match(r"^#{2,3} (\w+)", ln)
    if m and not ln.startswith("## 99"):
        kode = KODE.get(m.group(1)) or KODE.get(m.group(1).capitalize())
        continue
    if ln.startswith("|") and "(ind)" in ln:
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(sel) >= 5 and sel[0].isdigit() and kode:
            pasangan.append((kode, sel[1], sel[3]))
print("pasangan:", len(pasangan), flush=True)

# terjemahan Google (cache lokal utk ulang jalan)
CACHEF = "hasil/bench-kamus/_gtx-cache.json"
try:
    cache = json.load(io.open(CACHEF, encoding="utf-8"))
except Exception:
    cache = {}

def gtx(kode, teks):
    k = "%s:%s" % (kode, teks)
    if k in cache:
        return cache[k]
    try:
        q = urllib.parse.urlencode({"client": "gtx", "sl": GCODE[kode], "tl": "id",
                                    "dt": "t", "q": teks})
        with urllib.request.urlopen("https://translate.googleapis.com/translate_a/single?" + q, timeout=10) as r:
            d = json.load(r)
        hasil = "".join(x[0] for x in d[0] if x and x[0])
    except Exception:
        hasil = ""
    if hasil:
        cache[k] = hasil
    return hasil

def skor(daftar):
    r = p = 0.0
    for _, s, ref in daftar:
        b = tok(ref)
        if not b: continue
        a = tok(s)
        irs = sum((a & b).values())
        r += irs / max(sum(b.values()), 1)
        p += irs / max(sum(a.values()), 1)
    return r / max(len(daftar), 1), p / max(len(daftar), 1)

# jalankan google utk semua
per = {}
for i, (kode, s, ref) in enumerate(pasangan):
    g = gtx(kode, s)
    per.setdefault(kode, []).append((kode, g, ref))
    if i % 100 == 0:
        print("... %d/%d" % (i, len(pasangan)), flush=True)
        io.open(CACHEF, "w", encoding="utf-8").write(json.dumps(cache, ensure_ascii=False))

out = ["# HEAD-TO-HEAD: MESIN vs GOOGLE TRANSLATE (rujukan: terjemahan manusia)", "",
       "Google via endpoint web gtx (keyless) · ukuran identik dengan bench mesin", "",
       "| Bahasa | n | GOOGLE recall/prec |", "|---|---|---|"]
gr = gp = 0; n = 0
for kode in sorted(per):
    r, p = skor(per[kode])
    out.append("| %s | %d | %.3f / %.3f |" % (kode, len(per[kode]), r, p))
    gr += r * len(per[kode]); gp += p * len(per[kode]); n += len(per[kode])
out.append("")
out.append("**GOOGLE TOTAL: recall %.3f / prec %.3f** (n=%d)" % (gr / n, gp / n, n))
io.open("hasil/bench-kamus/head-to-head.md", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
io.open(CACHEF, "w", encoding="utf-8").write(json.dumps(cache, ensure_ascii=False))
print("GOOGLE TOTAL: %.3f / %.3f" % (gr / n, gp / n))
