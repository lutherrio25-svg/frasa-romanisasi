# -*- coding: utf-8 -*-
"""SEGAR 05 utk km/lo/my/tet: Frek dihitung dari korpus NYATA yang ada
[korpus-paralel SEA · 02-kalimat · padanan-kalimat ber-ID] — bukan karangan.
Kata di luar korpus TETAP 999999 [sentinel jujur]."""
import io, os, re, json, unicodedata
from collections import Counter

R = "C:/Users/STAR Corps/Documents/frasa"
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
K2 = os.path.join(R, "kamus", "02-kalimat")
KP = os.path.join(R, "laboratorium", "korpus-paralel")
V = os.path.join(R, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
KATA = lambda s: re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)

KODE = {"khmer": "km", "lao": "lo", "burmese": "my", "tetum": "tet"}
for nama, kode in KODE.items():
    frek = Counter()
    # korpus-paralel sisi sumber
    pj = os.path.join(KP, "%s.jsonl" % kode)
    if os.path.isfile(pj):
        for ln in io.open(pj, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            for w in KATA(r.get("s", "")):
                frek[nkey(w)] += 1
            for w in KATA(r.get("r", "")):
                frek[nkey(w)] += 1
    # 02-kalimat kolom kalimat [baris tabel]
    p2 = os.path.join(K2, "%s.md" % nama)
    if os.path.isfile(p2):
        for ln in io.open(p2, encoding="utf-8", errors="ignore"):
            m = re.match(r"^\| \d+ \| ([^|]+) \|", ln)
            if m:
                for w in KATA(m.group(1)):
                    frek[nkey(w)] += 1
    # padanan-kalimat ber-ID [sisi SEA]
    if os.path.isfile(V):
        di_dalam = False
        for ln in io.open(V, encoding="utf-8", errors="ignore"):
            if ln.startswith("## Pasangan SEA"):
                di_dalam = True
                continue
            if di_dalam and ln.startswith("## "):
                di_dalam = False
            if di_dalam and ln.startswith("| ") and not ln.startswith("| Bahasa"):
                sel = [c.strip() for c in ln.strip().strip("|").split("|")]
                if len(sel) >= 5 and sel[0].lower().startswith(nama[:3]):
                    for w in KATA(sel[1]):
                        frek[nkey(w)] += 1
                    for w in KATA(sel[3]):
                        frek[nkey(w)] += 1
    # inventaris: update Frek bila ada hitungan
    p_inv = os.path.join(K5, "inventaris-%s.txt" % nama)
    rows, n_isi = [], 0
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if not ln.strip():
                continue
            w, _, fr = ln.rstrip("\n").rpartition("\t")
            k = nkey(w)
            try:
                fr = int(fr)
            except ValueError:
                fr = 999999
            if k in frek and (fr == 999999 or fr > frek[k]):
                fr = frek[k]
                n_isi += 1
            rows.append((k, fr))
    # tambah kata korpus yang belum ada
    ada = {k for k, _ in rows}
    n_baru = 0
    for k, c in frek.items():
        if k and k not in ada:
            rows.append((k, c))
            n_baru += 1
    rows.sort()
    with io.open(p_inv, "w", encoding="utf-8", newline="\n") as f:
        for k, fr in rows:
            f.write("%s\t%d\n" % (k, fr))
    print("%-8s korpus %d kata-unik · Frek terisi %d · +kata baru %d · total %d" %
          (nama, len(frek), n_isi, n_baru, len(rows)), flush=True)
print("SELESAI")
