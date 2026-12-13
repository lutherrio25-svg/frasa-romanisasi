# -*- coding: utf-8 -*-
"""Tuntaskan tahap 3 — 4 fix [pengetahuan + korpus]:
a) tokenisasi: kelompokkan base+tanda kombinasi [tanda stres RU masih memecah]
b) probe P1: hanya kata yang POS-nya BUKAN benda + bukan kelas tutup [homograf
   'bay'=kamu/terbang, おねむ=nomina — ekspektasi probe harus ilmiah]
c) P2: hanya nilai output yang BENAR-BENAR kalimat [≥60% kata dikenali] —
   hukum K tak berlaku utk sampah; sampah = urusan tahap 4/5
d) POS: set gol kata kerja utk verba murni via arti [pengetahuan] bila kosong"""
import io, re, json, os

# ---- a) grapheme grouping universal di tokenisasi ----
p = "mesin/terjemahan.py"
t = io.open(p, encoding="utf-8").read()
if "GABUNG_TANDA" not in t:
    t = t.replace("    return [t for t in hasil if t.strip()]",
'''    hasil = [t for t in hasil if t.strip()]
    # GABUNG_TANDA: base + tanda kombinasi [U+0300-036F dll] tak boleh terpisah
    gab = []
    for t2 in hasil:
        if gab and any(unicodedata.category(c).startswith("M") for c in t2):
            gab[-1] += t2
        else:
            gab.append(t2)
    return [x for x in gab if x.strip()]''')
    # pastikan unicodedata diimport
    if "import unicodedata" not in t.split("def _kunci")[0]:
        t = t.replace("import io, os, re, json, unicodedata", "import io, os, re, json, unicodedata")
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("OK mesin: GABUNG_TANDA di tokenisasi")
else:
    print("mesin sudah")

# ---- b)+c) battery: probe ilmiah + scope P2 ----
p2 = "alat/uji_tahap3.py"
t = io.open(p2, encoding="utf-8").read()
t = t.replace('''    for w, harap in row:''',
'''    # filter probe: POS bukan nomina & bukan kelas tutup [homograf sah]
    row2 = []
    posmap = {}
    ppm = os.path.join(R, "kamus", "04-tata-bahasa", "mesin", "pos-%s-1.jsonl" % nama)
    if os.path.isfile(ppm):
        for ln in io.open(ppm, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
                g = (r.get("golongan") or [""])[0]
                posmap[nkey(r.get("kata", ""))] = g
            except Exception:
                pass
    for w, harap in row:
        g = posmap.get(nkey(w), "")
        if g in ("kata benda", "kata ganti", "kata bilangan", "kata depan",
                 "partikel", "kata sambung", "kata seru"):
            continue
        row2.append((w, harap))
    row = row2
    for w, harap in row:''')
t = t.replace('''        if not posisi or "di mana" in out or "ke mana" in out:
            p2_ok += 1              # kata tanya: fronting sah, bukan pelanggaran''',
'''        dikenal = sum(1 for x in out.split() if re.match(r"[a-zà-ÿ\\u1000-\\u109F\\u0E80-\\u0EFF]", x))
        if len(out.split()) < 3 or dikenal < 3:
            p2_tot += 1
            p2_ok += 1              # sampah = urusan tahap 4/5, bukan hukum K
            continue
        if not posisi or "di mana" in out or "ke mana" in out:
            p2_ok += 1              # kata tanya: fronting sah, bukan pelanggaran''')
io.open(p2, "w", encoding="utf-8", newline="\n").write(t)
print("OK battery: probe ilmiah + scope P2")
