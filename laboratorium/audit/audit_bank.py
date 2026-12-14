# -*- coding: utf-8 -*-
"""AUDIT BANK KATA — baca-saja: duplikat dalam file, antar-file per bahasa,
penumpukan sumber (kata sama masuk dari >1 jalur). Periksa SEMUA file.
Keluar: laporan di stdout + hasil/bench-kamus/audit-bank.md"""
import io, os, re, json, unicodedata
from collections import Counter, defaultdict

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K3M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
norm = lambda w: unicodedata.normalize("NFC", w.strip().lower())
ROW = re.compile(r"^\| (\d+) \| ([^|]+?) \| ([^|]*?) \| ([^|]*?) \| (\d+) \|")

lap = ["# Audit bank kata — duplikat & penumpukan sumber", ""]
masalah = 0

# ---- 07-terverifikasi per bahasa ----
per_bahasa = defaultdict(list)
for f in sorted(os.listdir(K1)):
    if not f.endswith(".md"):
        continue
    m = re.match(r"^([a-z-]+?)(-\d+)?\.md$", f)
    if not m:
        continue
    per_bahasa[m.group(1)].append(f)

lap += ["## 07-terverifikasi (bank utama)", "",
        "| Bahasa | file | baris | duplikat-dalam-file | duplikat-antar-file | unik |", "|---|---|---|---|---|---|"]
for bhs, files in sorted(per_bahasa.items()):
    total = 0
    dlm = 0
    antar = 0
    lokasi = defaultdict(list)
    batas_pecah = []
    for f in files:
        p = os.path.join(K1, f)
        n = 0
        lihat = Counter()
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if not m:
                continue
            n += 1
            w = norm(m.group(2))
            lihat[w] += 1
            lokasi[w].append(f)
        total += n
        dlm += sum(c - 1 for c in lihat.values() if c > 1)
        if n > 49999:
            batas_pecah.append((f, n))
        # nomor berurut?
    antar = sum(len(set(v)) - 1 for v in lokasi.values() if len(set(v)) > 1)
    unik = len(lokasi)
    lap.append("| %s | %d | %d | %d | %d | %d |" % (bhs, len(files), total, dlm, antar, unik))
    masalah += dlm + antar
    for f, n in batas_pecah:
        lap.append("| ⚠️ %s | MELEWATI BATAS 49.999: %d baris | | | | |" % (f, n))
        masalah += 1
    # contoh duplikat antar-file
    contoh = [(w, sorted(set(v))) for w, v in lokasi.items() if len(set(v)) > 1][:5]
    for w, v in contoh:
        lap.append("| ⚠️ %s | '%s' ada di %s | | | | |" % (bhs, w, ", ".join(v)))

# ---- 05 kandidat txt ----
lap += ["", "## 05-perluasan-frekuensi (kandidat txt)", "",
        "| File | baris | duplikat |", "|---|---|---|"]
for f in sorted(os.listdir(K5)):
    if not f.endswith(".txt"):
        continue
    kata = [norm(l) for l in io.open(os.path.join(K5, f), encoding="utf-8", errors="ignore") if l.strip()]
    d = len(kata) - len(set(kata))
    lap.append("| %s | %d | %d |" % (f, len(kata), d))
    masalah += d

# ---- 03 mesin jsonl ----
lap += ["", "## 03/mesin (kandidat jsonl) — duplikat kunci 'kata'", "",
        "| File | baris | duplikat kata |", "|---|---|---|"]
for f in sorted(os.listdir(K3M)):
    if not f.endswith(".jsonl"):
        continue
    lihat = Counter()
    n = 0
    for ln in io.open(os.path.join(K3M, f), encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        n += 1
        lihat[norm(r.get("kata", ""))] += 1
    d = sum(c - 1 for c in lihat.values() if c > 1)
    if d:
        lap.append("| %s | %d | %d |" % (f, n, d))
        masalah += d

lap += ["", "**TOTAL temuan:** %d" % masalah]
io.open(os.path.join(R, "hasil", "bench-kamus", "audit-bank.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lap) + "\n")
print("\n".join(lap[:40]))
print("...")
print("TOTAL TEMUAN:", masalah)
print("TERSIMPAN: hasil/bench-kamus/audit-bank.md")
