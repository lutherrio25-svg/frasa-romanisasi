# -*- coding: utf-8 -*-
"""Susun padanan EN per kata dari hub2 (Wiktionary terjemahan langsung X<->EN).
Sumber: C:/tmp/kaikki/hub2.json + gloss (untuk pemilihan sense).
Keluaran: 03/mesin/padanan-en-<lang>-N.jsonl (kata -> kandidat EN + terpilih EN).
Pakai: python susun_padanan_en.py [--dry]"""
import io, os, re, sys, json, unicodedata
from collections import defaultdict

KA = "C:/tmp/kaikki"
M3 = "C:/Users/STAR Corps/Documents/frasa/kamus/03-arti-dan-bukti/mesin"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
VTOK = r"[\w\u00c0-\u024f\u0400-\u04ff\u0e00-\u0e7f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]+"
STOP = {"the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "be", "is", "are",
        "with", "as", "by", "at", "from", "that", "this", "it", "its"}
DRY = "--dry" in sys.argv
LANGS = ["malay","tagalog","vietnamese","thai","japanese","chinese","russian",
         "korean","arabic","turkish","french","hindi","german","indonesian"]

hub = json.load(io.open(KA + "/hub2.json", encoding="utf-8"))
x2en = {l: defaultdict(list) for l in LANGS}     # {lang: {x_word: [(en, sense)]}}
for ew, d in hub.items():
    for l in LANGS:
        for w, s in d.get(l, []):
            k = norm(w)
            if ew not in x2en[l][k] and len(x2en[l][k]) < 8:
                x2en[l][k].append((norm(ew), str(s or "")[:40]))
print("kata bersumber EN per bahasa:", {l: len(x2en[l]) for l in LANGS})

def kata_g(g):
    return {w for w in re.findall(VTOK, (g or "").lower()) if w not in STOP and len(w) > 2}

total = 0
for nama in LANGS:
    gloss = {}
    p = KA + "/gloss_%s.json" % nama
    if os.path.isfile(p):
        gloss = json.load(io.open(p, encoding="utf-8"))
    # kandidat EN dari padanan-kandidat utk kata yang sama (union dgn hub2)
    pad = {}
    for f in sorted(os.listdir(M3)):
        if f.startswith("padanan-kandidat-%s-" % nama):
            for ln in io.open(os.path.join(M3, f), encoding="utf-8").read().splitlines():
                r = json.loads(ln)
                if r.get("kata"):
                    pad[norm(r["kata"])] = r
    kata2 = sorted(set(x2en[nama]) | set(pad))
    recs = []
    for k in kata2:
        pas = x2en[nama].get(k, [])
        kand = [e for e, s in pas]
        if not kand:
            continue
        g = kata_g(gloss.get(k, ""))
        terpilih = None
        if len(kand) > 1:
            skor = []
            for e in kand:
                ew = set(re.findall(VTOK, e))
                skor.append(len(g & ew) + (1 if e in g else 0))
            terpilih = kand[skor.index(max(skor))] if max(skor) > 0 else kand[0]
        else:
            terpilih = kand[0]
        recs.append(json.dumps({"kata": k, "kandidat_en": kand[:6], "terpilih_en": terpilih,
                                "sumber": "wiktionary hub (kaikki)"}, ensure_ascii=False))
        total += 1
    nfile = 0
    for i in range(0, len(recs), 49999):
        nfile += 1
        fn = "%s/padanan-en-%s-%d.jsonl" % (M3, nama, nfile)
        if not DRY:
            io.open(fn, "w", encoding="utf-8", newline="\n").write("\n".join(recs[i:i+49999]) + "\n")
    print("%-10s %6d kata EN -> %d file" % (nama, len(recs), nfile), flush=True)
print("TOTAL %d rekaman EN" % total)
