# -*- coding: utf-8 -*-
"""SEGAR INVENTARIS 05 dari kaikki PENUH + bank 01 [union, anti-dobel]:
inventaris = sumber tier T1/T2/T3, kamus segmentasi km/lo/my, dan data Frek.
Sumber baru: headword kaikki penuh [Frek 999999 bila belum terhitung].
Keluar: 05/inventaris-<lang>.txt [urut, tulis ulang; Frek lama TIDAK hilang]."""
import io, os, re, sys, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
KJ = os.path.join(R, "laboratorium", "sumber", "kaikki-baru")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \|")

KA = {"khmer": "Khmer", "lao": "Lao", "burmese": "Burmese", "thai": "Thai",
      "japanese": "Japanese", "korean": "Korean", "chinese": "Chinese",
      "russian": "Russian", "malay": "Malay", "tagalog": "Tagalog",
      "vietnamese": "Vietnamese"}
SEMUA = ["burmese", "chinese", "english", "indonesian", "japanese", "khmer",
         "korean", "lao", "malay", "russian", "tagalog", "tetum", "thai", "vietnamese"]

for nama in SEMUA:
    frek = {}
    p = os.path.join(K5, "inventaris-%s.txt" % nama)
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                try:
                    fr = int(fr)
                except ValueError:
                    fr = 999999
                k = nkey(w)
                if k:
                    frek[k] = min(frek.get(k, 999999), fr)
    awal = len(frek)
    # bank 01 -> pastikan tercakup
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m and nkey(m.group(1)):
                    frek.setdefault(nkey(m.group(1)), 999999)
    # kaikki penuh -> headword baru
    if nama in KA:
        pj = os.path.join(KJ, KA[nama] + ".jsonl")
        if os.path.isfile(pj):
            for ln in io.open(pj, encoding="utf-8", errors="ignore"):
                try:
                    w = json_word = __import__("json").loads(ln).get("word", "")
                except Exception:
                    continue
                k = nkey(w)
                if k:
                    frek.setdefault(k, 999999)
    baru = len(frek) - awal
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        for k in sorted(frek):
            f.write("%s\t%d\n" % (k, frek[k]))
    print("%-11s %7d -> %7d (+%d)" % (nama, awal, len(frek), baru), flush=True)
print("SELESAI")
