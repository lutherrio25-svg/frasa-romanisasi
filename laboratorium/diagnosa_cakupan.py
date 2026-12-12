# -*- coding: utf-8 -*-
"""DIAGNOSA CAKUPAN: token rujukan bench yang tak punya padanan di bank/kandidat,
diperingkat frekuensi — target kurasi tertutup. Segmentasi = milik mesin sendiri
(supaya setara jalur lookup). Keluar: hasil/bench-kamus/diagnosa-cakupan.md"""
import io, re, os, json, unicodedata
from collections import Counter

R = "C:/Users/STAR Corps/Documents/frasa"
sys_path = R
import sys
sys.path.insert(0, sys_path)
from terjemahan import tokenisasi as _tok_mesin
K1 = R + "/kamus/01-kata"
M3 = R + "/kamus/03-arti-dan-bukti/mesin"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()

# daftar kata bank + kandidat per bahasa (jangkauan lookup kasar)
def cakupan(nama):
    s = set()
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8").read().splitlines():
                m = re.match(r"^\| \d+ \| ([^|]+?) \|", ln)
                if m:
                    s.add(norm(m.group(1)))
                    for v in re.split(r"[\s|]+", m.group(1)):
                        if v:
                            s.add(norm(v))
    for f in sorted(os.listdir(M3)):
        if f.startswith("padanan-kandidat-%s-" % nama):
            for ln in io.open(os.path.join(M3, f), encoding="utf-8").read().splitlines():
                try:
                    r = json.loads(ln)
                    s.add(norm(r["kata"]))
                    for c in r.get("kandidat", [])[:2]:
                        for x in str(c).split(","):
                            s.add(norm(x))
                except Exception:
                    pass
    return s

def tokenisasi(kode, teks):
    try:
        hasil = _tok_mesin(kode, teks)
        return [w if isinstance(w, str) else w[0] for w in hasil]
    except Exception:
        return re.findall(r"\S+", teks)

# rujukan: tatoeba (mentah — benar2 jalur mesin)
BAR = {}
kode = None
for ln in io.open(R + "/kamus/03-arti-dan-bukti/padanan-kalimat-tatoeba.md", encoding="utf-8").read().splitlines():
    if ln.startswith("## "):
        kode = {"Hindi": "hi", "Thai": "th", "Japanese": "ja", "Malay": "ms", "Korean": "ko",
                "Russian": "ru"}.get(re.sub(r"^\d+\.\s*", "", ln[3:].strip()))
    elif kode and ln.startswith("|"):
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(sel) >= 6 and sel[0].isdigit():
            BAR.setdefault(kode, []).append((sel[1], sel[3]))

NAMA = {"hi": "hindi", "th": "thai", "ja": "japanese", "ms": "malay", "ko": "korean", "ru": "russian"}
kel = ["# Diagnosa cakupan — token rujukan tanpa padanan (peringkat frekuensi)",
       "", "Sumber: 1.290 kalimat tatoeba (jalur mesin) · cakupan = bank 01 + kandidat 03.", ""]
for k, nama in NAMA.items():
    if k not in BAR:
        continue
    cov = cakupan(nama)
    miss = Counter()
    for teks, _ in BAR[k]:
        for t in tokenisasi(k, teks):
            t = norm(t)
            if not t or t.isdigit() or not re.search(r"\w", t, re.UNICODE):
                continue
            if t not in cov and not any(t.startswith(c) or c.startswith(t) for c in list(cov)[:0]):
                miss[t] += 1
    atas = miss.most_common(20)
    kel += ["## %s — %d token unik tanpa cakupan" % (k, len(miss)), "",
            "| token | frek |", "|---|---|"] + ["| %s | %d |" % x for x in atas] + [""]
    print(k, "miss unik:", len(miss), "| atas:", [x for x, n in atas[:8]])
io.open(R + "/hasil/bench-kamus/diagnosa-cakupan.md", "w", encoding="utf-8", newline="\n").write("\n".join(kel))
print("tersimpan: hasil/bench-kamus/diagnosa-cakupan.md")
