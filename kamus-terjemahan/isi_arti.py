# -*- coding: utf-8 -*-
"""Isi kolom Arti bank 01-kata utk kata TIER-1 (Frek <= 10.000) dari kandidat TUNGGAL.

Aturan ambang (keputusan operator 2026-12-11: >80%):
  - hanya bahasa dengan akurasi kandidat-tunggal TERUKUR >= 80%:
    ru 94 · de 94 · zh 90 · fr 92 · ko 88 · ja 85 · hi 80
  - th 67 / tl 76 / vi 76 / tr 77 / ms 72 / ar 73 -> DITAHAN (di bawah ambang)
  - hanya kandidat TUNGGAL (multi = ambigu, biarkan '—')
  - baris yang Arti-nya sudah terisi TIDAK disentuh
Provenance per kata tetap ada di 03/mesin/padanan-kandidat-<lang>-N.jsonl.
Pakai: python isi_arti.py [--dry]"""
import io, os, re, sys, json, unicodedata

K1 = "C:/Users/STAR Corps/Documents/frasa/kamus/01-kata"
M3 = "C:/Users/STAR Corps/Documents/frasa/kamus/03-arti-dan-bukti/mesin"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
LAYAK = {"russian": "ru", "german": "de", "chinese": "zh", "french": "fr",
         "korean": "ko", "japanese": "ja", "hindi": "hi",
         "vietnamese": "vi"}   # vi: filter F2 (kandidat = kata Indonesia nyata) = 80,0%
# ditahan: tl 79,9 · ms/tr 78,7 · ar 75 · th 70 (di bawah ambang >80%)
DRY = "--dry" in sys.argv

for nama in LAYAK:
    kandidat = {}
    for f in sorted(os.listdir(M3)):
        if f.startswith("padanan-kandidat-%s-" % nama) and f.endswith(".jsonl"):
            for ln in io.open(os.path.join(M3, f), encoding="utf-8").read().splitlines():
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                k = r.get("kandidat") or []
                if len(k) == 1:
                    kandidat[norm(r["kata"])] = str(k[0]).split(",")[0].strip()
    # filter F2 utk bahasa baru: kandidat harus kata Indonesia nyata (bank id)
    if nama == "vietnamese":
        idb = set()
        import re as _re
        for f2 in sorted(os.listdir(K1)):
            if _re.fullmatch(r"indonesian-\d+\.md", f2):
                for ln2 in io.open(os.path.join(K1, f2), encoding="utf-8").read().splitlines():
                    m2 = _re.match(r"^\| \d+ \| ([^|]+?) \|", ln2)
                    if m2: idb.add(norm(m2.group(1)))
        kandidat = {k: v for k, v in kandidat.items() if norm(v) in idb}
    n_isi = n_baris = 0
    for f in sorted(os.listdir(K1)):
        if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            continue
        p = os.path.join(K1, f)
        out = []
        for ln in io.open(p, encoding="utf-8").read().splitlines():
            m = re.match(r"^\| (\d+) \| ([^|]+?) \| ([^|]*?) \| ([^|]*?) \| (\d+) \|$", ln)
            if m and m.group(4).strip() == "\u2014" and int(m.group(5)) <= 10000:
                k = norm(m.group(2))
                if k in kandidat:
                    ln = "| %s | %s | %s | %s | %s |" % (m.group(1), m.group(2), m.group(3), kandidat[k], m.group(5))
                    n_isi += 1
            if m:
                n_baris += 1
            out.append(ln)
        if not DRY:
            io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("%-12s tier-1 kosong -> terisi %d (dari %d baris bank)" % (nama, n_isi, n_baris), flush=True)
print("SELESAI" + (" (DRY-RUN, tidak ada file ditulis)" if DRY else ""))
