# -*- coding: utf-8 -*-
"""BENCH CEPAT backend kandidat (uroman · iuliia) vs pipeline kini — diukur
terhadap romanisasi MANUSIA di korpus domain lirik (baris sejajar, luar Genius).
Keluar: tabel stdout + hasil/bench-kamus/uji-backend-baru.md"""
import io, os, re, sys, json
from collections import Counter

R = "C:/Users/STAR Corps/Documents/frasa"
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
D = os.path.join(R, "hasil", "bench-kamus", "domain-lirik")

from uroman import Uroman
_u = Uroman()
import iuliia

import unicodedata
def _norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower()
tok = lambda s: [w for w in re.findall(r"[^\W\d_]+", _norm(s), flags=re.UNICODE)]
def ruj_valid(s):
    """buang rujukan junk: terlalu pendek, berakhir ':', atau >30% bukan huruf"""
    s = s.strip()
    huruf = sum(c.isalpha() for c in s)
    return len(s) >= 4 and not s.endswith(":") and huruf >= 0.7 * max(len(s), 1)

def skor_char(kandidat, rujukan):
    """F1 karakter tanpa spasi — adil utk gaya tanpa-spasi (uroman)."""
    kc = Counter(c for c in _norm(kandidat) if c.isalpha())
    rc = Counter(c for c in _norm(rujukan) if c.isalpha())
    sama = sum((kc & rc).values())
    p = sama / max(sum(kc.values()), 1)
    r = sama / max(sum(rc.values()), 1)
    return 2 * p * r / max(p + r, 1e-9)


def skor(kandidat, rujukan):
    kc, rc = Counter(tok(kandidat)), Counter(tok(rujukan))
    sama = sum((kc & rc).values())
    p = sama / max(sum(kc.values()), 1)
    r = sama / max(sum(rc.values()), 1)
    return 2 * p * r / max(p + r, 1e-9)

KANDIDAT = {
    "kini": lambda t, k: romanisasi_baris(t, k),
    "uroman": lambda t, k: _u.romanize_string(t),
    "iuliia-bgn": lambda t, k: iuliia.translate(t, schema=iuliia.BGN_PCGN),
    "iuliia-wiki": lambda t, k: iuliia.translate(t, schema=iuliia.WIKIPEDIA),
    "iuliia-gost": lambda t, k: iuliia.translate(t, schema=iuliia.GOST_779),
}
LAYAK = {"ru": ["kini", "iuliia-bgn", "iuliia-wiki", "iuliia-gost"],
         "th": ["kini", "uroman"], "ja": ["kini", "uroman"], "ko": ["kini", "uroman"],
         "zh": ["kini", "uroman"], "fa": ["kini", "uroman"]}
lap = ["# Uji backend kandidat vs pipeline kini (rujukan = romanisasi manusia, korpus domain)", ""]
for f in sorted(os.listdir(D)):
    if not f.endswith(".jsonl"):
        continue
    kode = f[:-6]
    if kode not in LAYAK:
        continue
    rows = [json.loads(l) for l in io.open(os.path.join(D, f), encoding="utf-8")]
    hasil = {n: [0.0, 0, 0.0] for n in LAYAK[kode]}
    for rec in rows:
        asli = {(v, l): x for v, l, x in rec["asli"]}
        rom = {(v, l): x for v, l, x in rec["romanisasi"]}
        for kunci, teks in asli.items():
            if kunci not in rom or not ruj_valid(rom[kunci]):
                continue
            for nama in LAYAK[kode]:
                try:
                    keluaran = KANDIDAT[nama](teks, kode)
                    f1 = skor(keluaran, rom[kunci])
                    f1c = skor_char(keluaran, rom[kunci])
                except Exception:
                    f1 = f1c = 0.0
                hasil[nama][0] += f1
                hasil[nama][1] += 1
                hasil[nama][2] += f1c
    lap += ["## %s (%d lagu · %d baris valid)" % (kode, len(rows), max(v[1] for v in hasil.values())), "",
            "| backend | F1 kata | F1 karakter |", "|---|---|---|"]
    for nama, (t, n, tc) in sorted(hasil.items(), key=lambda x: -x[1][2] / max(x[1][1], 1)):
        lap.append("| %s | %.3f | %.3f |" % (nama, t / max(n, 1), tc / max(n, 1)))
    lap.append("")
    print("%-3s " % kode + " | ".join("%s kata=%.2f char=%.2f" % (n, t / max(nn, 1), tc / max(nn, 1)) for n, (t, nn, tc) in sorted(hasil.items(), key=lambda x: -x[1][2] / max(x[1][1], 1))), flush=True)
io.open(os.path.join(R, "hasil", "bench-kamus", "uji-backend-baru.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lap) + "\n")
print("TERSIMPAN: hasil/bench-kamus/uji-backend-baru.md")
