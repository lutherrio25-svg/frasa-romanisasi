# -*- coding: utf-8 -*-
"""TARIK PARALEL LATIHAN (kamus statistik) — TERPISAH dari bench!
Pasangan Tatoeba to=ind utk statistik pilihan kata, dengan EKSKLUSI ID yang
sudah jadi ground-truth bench (anti bocor). Tatoeba CC BY 2.0 FR · atribusi via ID.
Keluar: kamus-terjemahan/korpus-paralel/<kode>.jsonl (tidak di-commit).
Pakai: python tarik_paralel.py [--jumlah 5000] [--bahasa ms]"""
import io, os, sys, json, time, re, urllib.request, urllib.parse

R = "C:/Users/STAR Corps/Documents/frasa"
OUT = R + "/kamus-terjemahan/korpus-paralel"
os.makedirs(OUT, exist_ok=True)
KODE = {"th": "tha", "ja": "jpn", "zh": "cmn", "ko": "kor", "hi": "hin",
        "tr": "tur", "vi": "vie", "tl": "tgl", "ms": "msa", "ru": "rus",
        "fr": "fra", "de": "deu"}
JUMLAH, PILIH_BHS = 5000, None
a = sys.argv
if "--jumlah" in a:
    JUMLAH = int(a[a.index("--jumlah") + 1])
if "--bahasa" in a:
    PILIH_BHS = a[a.index("--bahasa") + 1].split(",")

# ID uji = jangan dilatih (anti bocor!)
id_uji = set()
for ln in io.open(R + "/kamus/03-arti-dan-bukti/padanan-kalimat-tatoeba.md", encoding="utf-8").read().splitlines():
    for m in re.findall(r"`(\d+)`", ln):
        id_uji.add(m)
print("ID uji (dikecualikan):", len(id_uji), flush=True)

def tarik(t3, batas):
    keluar, skip = [], 0
    while len(keluar) < batas:
        q = urllib.parse.urlencode({"from": t3, "to": "ind", "sort": "relevance",
                                    "limit": 100, "page": 1 + skip // 100})
        try:
            with urllib.request.urlopen("https://tatoeba.org/en/api_v0/search?" + q, timeout=30) as r:
                d = json.load(r)
        except Exception as e:
            print("   galat %s: %s" % (t3, e))
            break
        hasil = d.get("results") or []
        if not hasil:
            break
        for row in hasil:
            if str(row.get("id")) in id_uji:
                continue
            tr = row.get("translations") or [[], []]
            langsung = tr[0] if len(tr) > 0 else []
            tak = tr[1] if len(tr) > 1 else []
            kand = ([(t, 1) for t in langsung if t.get("lang") == "ind"] +
                    [(t, 2) for t in tak if t.get("lang") == "ind"])
            if kand:
                t, j = kand[0]
                if j == 1 and str(t.get("id")) in id_uji:
                    continue
                keluar.append({"s": row["text"], "sid": str(row["id"]),
                               "r": t["text"], "rid": str(t.get("id")), "jarak": j})
            if len(keluar) >= batas:
                break
        skip += 100
        if skip > 8000:
            break
        time.sleep(0.25)
    return keluar

for kode, t3 in KODE.items():
    if PILIH_BHS and kode not in PILIH_BHS:
        continue
    p = os.path.join(OUT, "%s.jsonl" % kode)
    sudah = set()
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8"):
            sudah.add(json.loads(ln)["sid"])
    pas = tarik(t3, JUMLAH)
    baru = [x for x in pas if x["sid"] not in sudah]
    if baru:
        with io.open(p, "a", encoding="utf-8", newline="\n") as f:
            for x in baru:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print("%-4s total latih: %d (baru %d)" % (kode, len(sudah) + len(baru), len(baru)), flush=True)
    time.sleep(0.5)
print("SELESAI ->", OUT)
