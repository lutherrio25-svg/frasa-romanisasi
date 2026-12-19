# -*- coding: utf-8 -*-
"""Runner A/B dev set ja->id [zona ja: mesin/terjemahan.py]."""
import json, os, sys
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["TERJEMAH_ONLINE"] = "0"
sys.path.insert(0, BASE)
from mesin.terjemahan import terjemahkan
rows = json.load(open(os.path.join(BASE, "laboratorium", "uji", "dev_ja_struktur.json"), encoding="utf-8"))
for r in rows:
    r["sesudah"] = terjemahkan(r["ja"], "ja", "id")
for r in rows:
    print("JA  :", r["ja"])
    print("SBLM:", r["sebelum"])
    print("SSDH:", r["sesudah"])
    print("HARP:", r["harap"])
    print()
json.dump(rows, open(os.path.join(BASE, "laboratorium", "uji", "dev_ja_struktur.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("SELESAI:", len(rows), "baris")
