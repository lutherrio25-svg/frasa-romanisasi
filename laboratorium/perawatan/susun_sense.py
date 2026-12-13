# -*- coding: utf-8 -*-
"""Susun pemilihan SENSE berbasis gloss ke berkas mesin 03 (field `terpilih`).
Sumber: hub2 + gloss kaikki (C:/tmp/kaikki — unduh ulang bila hilang:
https://kaikki.org/dictionary/raw-wiktextract-data.jsonl.gz + parse_kaikki2.py).
Aturan: kandidat yang 'kata Inggris di baliknya' paling banyak bertabrakan dengan
gloss kata sumber = sense yang tepat; tak ada tumpang tindih -> kandidat[0].
Uji vs kunci: 66% -> 69% (2026-12-11, fr 84 de 87 tr 72 ru 79).
Pakai: python susun_sense.py [--dry]"""
import io, os, re, sys, json, unicodedata
from collections import defaultdict

KA = "C:/tmp/kaikki"
M3 = "C:/Users/STAR Corps/Documents/frasa/kamus/03-arti-dan-bukti/mesin"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
VTOK = r"[\w\u00c0-\u024f\u0400-\u04ff\u0e00-\u0e7f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]+"
STOP = {"the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "be", "is", "are",
        "with", "as", "by", "at", "from", "that", "this", "it", "its"}
DRY = "--dry" in sys.argv

hub = json.load(io.open(KA + "/hub2.json", encoding="utf-8"))
c2en = defaultdict(set)
for ew, d in hub.items():
    for w, s in d.get("indonesian", []):
        c2en[norm(w)].add(norm(ew))

def kata_gloss(g):
    return {w for w in re.findall(VTOK, (g or "").lower()) if w not in STOP and len(w) > 2}

n_ubah = n_total = 0
for f in sorted(os.listdir(M3)):
    if not f.startswith("padanan-kandidat-") or not f.endswith(".jsonl"):
        continue
    nama = f[len("padanan-kandidat-"):].rsplit("-", 1)[0]
    gloss = {}
    p = KA + "/gloss_%s.json" % nama
    if os.path.isfile(p):
        gloss = json.load(io.open(p, encoding="utf-8"))
    out = []
    for ln in io.open(os.path.join(M3, f), encoding="utf-8").read().splitlines():
        r = json.loads(ln)
        n_total += 1
        k = r.get("kata", "")
        kand = r.get("kandidat") or []
        if len(kand) > 1:
            g = kata_gloss(gloss.get(norm(k), ""))
            skor = [len(g & c2en.get(norm(str(c).split(",")[0].strip()), set())) for c in kand]
            if max(skor) > 0:
                pilih = str(kand[skor.index(max(skor))]).split(",")[0].strip()
                if pilih != str(kand[0]).split(",")[0].strip():
                    n_ubah += 1
                r["terpilih"] = pilih
        out.append(json.dumps(r, ensure_ascii=False))
    if not DRY:
        io.open(os.path.join(M3, f), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("rekaman %d · terpilih berbeda dari kandidat[0]: %d (%.1f%%)" % (n_total, n_ubah, n_ubah*100.0/max(n_total,1)))
print("SELESAI" + (" (DRY)" if DRY else ""))
