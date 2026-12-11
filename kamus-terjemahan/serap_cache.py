# -*- coding: utf-8 -*-
"""Serap online-cache.json (hasil belajar saat online) -> data offline permanen:
1) 03/mesin/kandidat-online-<lang>-N.jsonl (status PERLU VERIFIKASI, sumber dicatat)
2) arahkan cache dibaca mesin walau mode offline
Pakai: python serap_cache.py"""
import io, os, re, json, unicodedata

K = "C:/Users/STAR Corps/Documents/frasa"
CACHE = os.path.join(K, "kamus/03-arti-dan-bukti/mesin/online-cache.json")
M3 = os.path.join(K, "kamus/03-arti-dan-bukti/mesin")
KODE_FILE = {"id": "indonesian", "ms": "malay", "tl": "tagalog", "vi": "vietnamese",
             "th": "thai", "ja": "japanese", "zh": "chinese", "en": "english",
             "ru": "russian", "ko": "korean", "ar": "arabic", "tr": "turkish",
             "fr": "french", "hi": "hindi", "de": "german"}

d = json.load(io.open(CACHE, encoding="utf-8"))
per = {}
for kunci, v in d.items():
    if not v:
        continue
    kode, kata = kunci.split(":", 1)
    per.setdefault(kode, []).append((kata, v))
total = 0
for kode, item in per.items():
    nama = KODE_FILE.get(kode, kode)
    recs = [json.dumps({"kata": k, "kandidat": [v], "terpilih": v,
                        "sumber": "online-cache (wiktionary/mymemory) 2026-12-11",
                        "status": "PERLU VERIFIKASI"}, ensure_ascii=False)
            for k, v in sorted(item)]
    nfile = 0
    for i in range(0, len(recs), 49999):
        nfile += 1
        io.open("%s/kandidat-online-%s-%d.jsonl" % (M3, nama, nfile), "w",
                encoding="utf-8", newline="\n").write("\n".join(recs[i:i+49999]) + "\n")
    total += len(recs)
    print("%-4s %5d kata -> kandidat-online-%s" % (kode, len(recs), nama))
print("TOTAL %d kata diserap dari cache -> data offline" % total)

# perbaiki: cache dibaca meski offline
p = os.path.join(K, "terjemahan.py")
t = io.open(p, encoding="utf-8").read()
lama = '    if os.environ.get("TERJEMAH_ONLINE", "1") == "0":\n        return None'
baru = '''    _daring = os.environ.get("TERJEMAH_ONLINE", "1") != "0"
    # cache = DATA OFFLINE (hasil belajar) — tetap dipakai walau jaringan mati'''
if lama in t:
    t = t.replace(lama, baru)
    # pemanggilan jaringan dibungkus _daring
    t = t.replace('    # 1) Wiktionary {{t|id|...}}\n    try:',
                  '    # 1) Wiktionary {{t|id|...}}\n    try:\n        if not _daring:\n            raise RuntimeError("offline")')
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("OK: cache tetap hidup saat offline")
