# -*- coding: utf-8 -*-
"""CEK ISI SEMUA LAPISAN — checklist kamus-audit.md: angka dari DISK.
Setiap penemuan dicetak; perbaikan dijalankan setelah audit [satu lintasan]."""
import io, os, re, json, sys

R = "C:/Users/STAR Corps/Documents/frasa"
K = os.path.join(R, "kamus")
NAMA2KODE = {"burmese": "my", "chinese": "zh", "english": "en", "indonesian": "id",
             "japanese": "ja", "khmer": "km", "korean": "ko", "lao": "lo",
             "malay": "ms", "russian": "ru", "tagalog": "tl", "tetum": "tet",
             "thai": "th", "vietnamese": "vi"}
temuan = []

def row01(t):
    return sum(1 for l in t.splitlines() if re.match(r"^\| \d+ \|", l))
def row02(t):
    return sum(1 for l in t.splitlines() if re.match(r"^\| \d+ \|", l))

# ---------- 01 ----------
print("== 07-terverifikasi ==")
tot01 = 0
for nama in sorted(NAMA2KODE):
    n, kata = 0, set()
    for f in sorted(os.listdir(os.path.join(K, "07-terverifikasi"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            t = io.open(os.path.join(K, "07-terverifikasi", f), encoding="utf-8", errors="ignore").read()
            n += row01(t)
            for l in t.splitlines():
                m = re.match(r"^\| \d+ \| ([^|]+) \|", l)
                if m:
                    kata.add(m.group(1).strip().lower())
    tot01 += n
    if n != len(kata):
        temuan.append("01 %s: duplikat %d" % (nama, n - len(kata)))
print("  total baris:", tot01)
readme01 = io.open(os.path.join(K, "07-terverifikasi", "README.md"), encoding="utf-8").read()
m = re.search(r"## Isi — ([\d.]+) baris", readme01)
if m and int(m.group(1).replace(".", "")) != tot01:
    temuan.append("01 README: klaim %s vs disk %d" % (m.group(1), tot01))

# ---------- 02 ----------
print("== 02-kalimat ==")
tot02 = 0
for nama in sorted(NAMA2KODE):
    p = os.path.join(K, "02-kalimat", "%s.md" % nama)
    if os.path.isfile(p):
        tot02 += row02(io.open(p, encoding="utf-8", errors="ignore").read())
print("  total kalimat:", tot02)
readme02 = io.open(os.path.join(K, "02-kalimat", "README.md"), encoding="utf-8").read()
m = re.search(r"## Isi — (\d+) kalimat", readme02)
if m and int(m.group(1)) != tot02:
    temuan.append("02 README: klaim %s vs disk %d" % (m.group(1), tot02))

# ---------- 03: link internal ----------
print("== 03-arti-dan-bukti [link checker] ==")
n_link, n_rusak = 0, 0
for root, dirs, files in os.walk(K):
    for f in files:
        if not f.endswith(".md"):
            continue
        p = os.path.join(root, f)
        t = io.open(p, encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", t):
            tujuan = m.group(1)
            if tujuan.startswith(("http", "mailto", "C:", "data:")):
                continue
            n_link += 1
            pp = os.path.normpath(os.path.join(root, tujuan))
            if not os.path.exists(pp):
                n_rusak += 1
                temuan.append("LINK RUSAK %s -> %s" % (os.path.relpath(p, K), tujuan))
print("  link lokal %d · rusak %d" % (n_link, n_rusak))

# ---------- 04: label [counter self-reported] ----------
print("== 04-tata-bahasa [label] ==")
tot04 = 0
for nama in sorted(NAMA2KODE):
    p = os.path.join(K, "04-tata-bahasa", "label-%s.json" % nama)
    if not os.path.isfile(p):
        temuan.append("04: label %s HILANG" % nama)
        continue
    d = json.load(io.open(p, encoding="utf-8"))
    n = sum(len(v) for v in d.values() if isinstance(v, list))
    tot04 += n
    # counter 'jumlah' di tiap sub-dict harus = len(list)-nya
    for k, v in d.items():
        if isinstance(v, dict) and "jumlah" in v:
            jml = len(v.get("entri") or v.get("daftar") or [])
            if v["jumlah"] != jml:
                temuan.append("04 %s['%s'].jumlah=%s vs isi %d" % (nama, k, v["jumlah"], jml))
print("  total entri label:", tot04)
readme04 = io.open(os.path.join(K, "04-tata-bahasa", "README.md"), encoding="utf-8").read()
m = re.search(r"\*\*([\d.]+) entri terlabel\*\*", readme04)
if m and int(m.group(1).replace(".", "")) != tot04:
    temuan.append("04 README: klaim %s vs disk %d" % (m.group(1), tot04))

# ---------- 05 ----------
print("== 05-perluasan-frekuensi ==")
tot05 = 0
for nama in sorted(NAMA2KODE):
    p = os.path.join(K, "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    if os.path.isfile(p):
        n = sum(1 for l in io.open(p, encoding="utf-8", errors="ignore") if l.strip() and "\t" in l)
        tot05 += n
print("  total baris inventaris:", tot05)
readme05 = io.open(os.path.join(K, "05-perluasan-frekuensi", "README.md"), encoding="utf-8").read()
for m in re.finditer(r"inventaris:\s*([\d.]+)", readme05):
    if int(m.group(1).replace(".", "")) != tot05:
        temuan.append("05 README: klaim inventaris %s vs disk %d" % (m.group(1), tot05))

# ---------- 06 ----------
print("== 06-kelancaran ==")
d = json.load(io.open(os.path.join(K, "06-kelancaran", "ngram-indonesian.json"), encoding="utf-8"))
u, b, t_ = len(d["unigram"]), len(d["bigram"]), len(d.get("trigram", {}))
print("  model: uni %d · bi %d · tri %d" % (u, b, t_))
readme06 = io.open(os.path.join(K, "06-kelancaran", "README.md"), encoding="utf-8").read()
for pat, val in ((r"unigram[\s\S]{0,40}?([\d.]+)", u), (r"bigram[\s\S]{0,40}?([\d.]+)", b)):
    m = re.search(pat, readme06)
    if m and int(m.group(1).replace(".", "")) != val:
        temuan.append("06 README %s: klaim %s vs model %d" % (pat[:6], m.group(1), val))

# ---------- silang: bahasa terhapus ----------
print("== silang: residu bahasa terhapus ==")
for f in sorted(os.listdir(os.path.join(K, "03-arti-dan-bukti"))):
    if f.endswith(".md"):
        t = io.open(os.path.join(K, "03-arti-dan-bukti", f), encoding="utf-8", errors="ignore").read()
        for h in ("arabic", "french", "german", "hindi", "turkish"):
            for l in t.splitlines():
                if re.match(r"^\| \d+ \|", l):
                    continue  # baris kosakata: 'hindi' = kata Tagalog 'tidak' dkk
                if re.search(r"\b%s\b" % h, l, re.I) and "terhapus" not in l and "dibuang" not in l:
                    temuan.append("residu '%s' di 03/%s: %s" % (h, f, l.strip()[:60]))
                    break

print("\n===== TEMUAN: %d =====" % len(temuan))
for x in temuan[:30]:
    print(" •", x)
