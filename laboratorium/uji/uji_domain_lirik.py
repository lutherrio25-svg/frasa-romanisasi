# -*- coding: utf-8 -*-
"""UJI DOMAIN LIRIK: mesin kita (romanisasi + terjemahan) vs rujukan manusia
dari sumber luar (LyricsTranslate, sejajar baris ll-X-Y). Opsi --google untuk
head-to-head Google gtx (keyless) di arah terjemahan.
Keluar: hasil/bench-kamus/domain-lirik/LAPORAN.md (angka; cuplikan minimal).
Pakai: python uji_domain_lirik.py [--google] [--bahasa ja,ko]"""
import io, os, re, sys, json, time, urllib.request, urllib.parse
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import terjemahkan, romanisasi_baris
D = R + "/hasil/bench-kamus/domain-lirik"
a = sys.argv
PAKAI_GOOGLE = "--google" in a
PILIH = a[a.index("--bahasa") + 1].split(",") if "--bahasa" in a else None

tok = lambda s: [w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]

def skor(kandidat, rujukan):
    kc, rc = Counter(tok(kandidat)), Counter(tok(rujukan))
    sama = sum((kc & rc).values())
    p = sama / max(sum(kc.values()), 1)
    r = sama / max(sum(rc.values()), 1)
    f = 2 * p * r / max(p + r, 1e-9)
    return r, p, f

def google(teks, src):
    q = urllib.parse.urlencode({"client": "gtx", "sl": src, "tl": "id", "dt": "t", "q": teks})
    try:
        with urllib.request.urlopen("https://translate.googleapis.com/translate_a/single?" + q, timeout=30) as r:
            d = json.load(r)
            return "".join(x[0] for x in d[0] if x[0])
    except Exception:
        return ""

BHS3 = {"ja": "ja", "ko": "ko", "zh": "zh-CN", "th": "th", "ru": "ru",
        "ms": "ms", "vi": "vi", "tl": "tl"}  # es/it/fa/pt DIBUANG 2026-12-13 [di luar lingkup]
lap = ["# Uji domain LIRIK — mesin vs rujukan manusia luar (LyricsTranslate)",
       "", "Baris sejajar (ll-X-Y) · token-F1 · sumber luar != Genius.", ""]
hasil_semua = {}
for f in sorted(os.listdir(D)):
    if not f.endswith(".jsonl") or f in ("mentah.jsonl", "kandidat.json"):
        continue
    kode = f[:-6]
    if PILIH and kode not in PILIH:
        continue
    rows = [json.loads(l) for l in io.open(os.path.join(D, f), encoding="utf-8")]
    rom_h = {"r": 0, "p": 0, "f": 0, "n": 0}
    tr_h = {"r": 0, "p": 0, "f": 0, "n": 0}
    gg_h = {"r": 0, "p": 0, "f": 0, "n": 0}
    for rec in rows:
        asli = {(v, l): x for v, l, x in rec["asli"]}
        rom = {(v, l): x for v, l, x in rec["romanisasi"]}
        tid = {(v, l): x for v, l, x in rec["terjemahan"]}
        for kunci, teks_asli in asli.items():
            if kunci in rom:
                r, p, f1 = skor(romanisasi_baris(teks_asli, kode), rom[kunci])
                rom_h["r"] += r; rom_h["p"] += p; rom_h["f"] += f1; rom_h["n"] += 1
            if kunci in tid:
                hasil = terjemahkan(teks_asli, kode, "id")
                r, p, f1 = skor(hasil, tid[kunci])
                tr_h["r"] += r; tr_h["p"] += p; tr_h["f"] += f1; tr_h["n"] += 1
                if PAKAI_GOOGLE:
                    g = google(teks_asli, BHS3.get(kode, kode))
                    if g:
                        r, p, f1 = skor(g, tid[kunci])
                        gg_h["r"] += r; gg_h["p"] += p; gg_h["f"] += f1; gg_h["n"] += 1
                    time.sleep(0.25)
    def baris(h, nama):
        if not h["n"]:
            return "| %s | — | — | — | 0 |" % nama
        return "| %s | %.3f | %.3f | %.3f | %d |" % (nama, h["r"] / h["n"], h["p"] / h["n"], h["f"] / h["n"], h["n"])
    lap += ["## %s (%d lagu)" % (kode, len(rows)), "",
            "| Uji | recall | prec | F1 | n baris |", "|---|---|---|---|---|",
            baris(rom_h, "ROMANISASI mesin"), baris(tr_h, "TERJEMAHAN mesin")]
    if PAKAI_GOOGLE:
        lap.append(baris(gg_h, "Google gtx"))
    lap.append("")
    hasil_semua[kode] = (rom_h, tr_h, gg_h)
    print("%-3s rom n=%d F1=%.3f | terj n=%d F1=%.3f | google n=%d F1=%.3f" %
          (kode, rom_h["n"], rom_h["f"] / max(rom_h["n"], 1),
           tr_h["n"], tr_h["f"] / max(tr_h["n"], 1),
           gg_h["n"], gg_h["f"] / max(gg_h["n"], 1)), flush=True)
# total
tot = lambda i, k: sum(h[i][k] for h in hasil_semua.values())
lap += ["## TOTAL", "", "| Uji | recall | prec | F1 | n baris |", "|---|---|---|---|---|",
        "| ROMANISASI mesin | %.3f | %.3f | %.3f | %d |" % (tot(0, "r") / max(tot(0, "n"), 1), tot(0, "p") / max(tot(0, "n"), 1), tot(0, "f") / max(tot(0, "n"), 1), tot(0, "n")),
        "| TERJEMAHAN mesin | %.3f | %.3f | %.3f | %d |" % (tot(1, "r") / max(tot(1, "n"), 1), tot(1, "p") / max(tot(1, "n"), 1), tot(1, "f") / max(tot(1, "n"), 1), tot(1, "n"))]
if PAKAI_GOOGLE:
    lap.append("| Google gtx | %.3f | %.3f | %.3f | %d |" % (tot(2, "r") / max(tot(2, "n"), 1), tot(2, "p") / max(tot(2, "n"), 1), tot(2, "f") / max(tot(2, "n"), 1), tot(2, "n")))
io.open(os.path.join(D, "LAPORAN.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lap) + "\n")
print("TERSIMPAN:", os.path.join(D, "LAPORAN.md"))
