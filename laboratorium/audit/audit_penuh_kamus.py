# -*- coding: utf-8 -*-
"""AUDIT PENUH kamus 00-06: angka dokumen vs disk · tautan mati · referensi
bahasa terbuang · hitungan file. Keluar: tabel temuan per lapisan."""
import io, os, re, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa/kamus"
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))

# ---- FAKTA DISK ----
fakta = {}
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|")
bank = rom = arti = 0
per_bhs = {}
for f in sorted(os.listdir(R + "/07-terverifikasi")):
    m = re.fullmatch(r"([a-z-]+?)-\d+\.md", f)
    if not m:
        continue
    b = per_bhs.setdefault(m.group(1), [0, 0, 0])
    for ln in io.open(R + "/07-terverifikasi/" + f, encoding="utf-8", errors="ignore"):
        r = ROW.match(ln)
        if not r:
            continue
        bank += 1
        b[0] += 1
        if r.group(2).strip() not in ("", "\u2014"):
            rom += 1; b[1] += 1
        if r.group(3).strip() not in ("", "\u2014"):
            arti += 1; b[2] += 1
fakta["bank"] = (bank, rom, arti)
inv = {}
for f in sorted(os.listdir(R + "/05-perluasan-frekuensi")):
    if f.startswith("inventaris-") and f.endswith(".txt"):
        inv[f[11:-4]] = sum(1 for _ in io.open(R + "/05-perluasan-frekuensi/" + f, encoding="utf-8", errors="ignore"))
fakta["inventaris"] = (sum(inv.values()), len(inv))
pos_f = [f for f in os.listdir(R + "/04-tata-bahasa/mesin") if f.startswith("pos-")]
fakta["pos"] = (len(pos_f), sum(sum(1 for _ in io.open(R + "/04-tata-bahasa/mesin/" + f, encoding="utf-8", errors="ignore")) for f in pos_f))
lab = [f for f in os.listdir(R + "/04-tata-bahasa") if f.startswith("label-") and f.endswith(".json")]
terlabel = 0
for f in lab:
    d = json.load(io.open(R + "/04-tata-bahasa/" + f, encoding="utf-8"))
    terlabel += sum(len(d.get(k, [])) for k in ("nama", "toponim", "kata+nama", "kata+toponim"))
fakta["label"] = (len(lab), terlabel)
kal = {}
for f in sorted(os.listdir(R + "/02-kalimat")):
    if re.fullmatch(r"[a-z-]+\.md", f) and f not in ("pola-kalimat-dunia.md", "kandidat-perluasan.md", "sumber-kalimat.md"):
        kal[f[:-3]] = sum(1 for ln in io.open(R + "/02-kalimat/" + f, encoding="utf-8", errors="ignore") if re.match(r"^\| \d+ \|", ln))
fakta["kalimat"] = (sum(kal.values()), len(kal))
# tatoeba: seksi aktual + jumlah baris
tatoeba = {}
kode = None
for ln in io.open(R + "/03-arti-dan-bukti/padanan-kalimat-tatoeba.md", encoding="utf-8", errors="ignore"):
    if ln.startswith("## ") or ln.startswith("### "):
        nm = re.sub(r"^#{2,3} \d*\.?\s*", "", ln.strip().lstrip("#").strip()).split(" (")[0].strip()
        kode = nm
    elif kode and ln.startswith("|"):
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if sel and sel[0].isdigit():
            tatoeba[kode] = tatoeba.get(kode, 0) + 1
fakta["tatoeba"] = tatoeba
d = json.load(io.open(R + "/06-kelancaran/ngram-indonesian.json", encoding="utf-8"))
fakta["ngram"] = (len(d["unigram"]), len(d["bigram"]))

print("=== FAKTA DISK ===")
for k, v in fakta.items():
    print(" ", k, "=", v)
print("  bank per bahasa:", {k: v[0] for k, v in sorted(per_bhs.items())})

# ---- PINDAI DOKUMEN ----
BUANG = re.compile(r"\b(hindi|turkish|french|german|arabic|javanese|sundanese)\b", re.I)
ANGKA = ["3.085.881", "2.502.308", "1.492.783", "1.773.247", "1.189.674", "25.850", "25.764",
         "278.542", "283.636", "1.147.883", "850.124", "1.021.339", "843", "15 bahasa", "15 file",
         "33 file", "11.323", "59.705", "29.880", "893", "1.390", "12 bahasa"]
print("\n=== TEMUAN DOKUMEN ===")
temuan = {}
for akar, _, files in os.walk(R):
    if "__pycache__" in akar:
        continue
    for f in sorted(files):
        if not f.endswith(".md"):
            continue
        p = os.path.join(akar, f)
        rel = os.path.relpath(p, R)
        t = io.open(p, encoding="utf-8", errors="ignore").read()
        masalah = []
        for a in ANGKA:
            if a in t:
                masalah.append("angka:'%s'" % a)
        # bahasa terbuang sbg cakupan (bukan catatan arsip)
        for ln in t.splitlines():
            if BUANG.search(ln) and "DIHAPUS" not in ln and "dihapus" not in ln and "arsip" not in ln and "dibuang" not in ln and "tidak" not in ln:
                masalah.append("bhs:'%s'" % BUANG.search(ln).group(1))
                break
        # tautan mati (link .md relatif yang tak ada)
        for m in re.finditer(r"\]\((?!http)([^)#]+\.md)[^)]*\)", t):
            target = os.path.normpath(os.path.join(akar, m.group(1)))
            if not os.path.isfile(target):
                masalah.append("tautan-mati:'%s'" % m.group(1))
        if masalah:
            temuan[rel] = masalah[:6]
for rel, m in sorted(temuan.items()):
    print("  %-42s %s" % (rel, " · ".join(m)))
print("\nTOTAL dokumen bermasalah:", len(temuan))
