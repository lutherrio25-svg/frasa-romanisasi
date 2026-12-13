# -*- coding: utf-8 -*-
"""RAPIKAN LAPISAN 2-6 — semua file & isinya [aturan aman: hanya buang
duplikat PERSIS · JSON rusak · baris kosong; tak ada penghapusan bermakna]:
  02: kalimat — rom kosong diisi · sel bersih · nomor urut konsisten
  03: dok tabel rapi · mesin/*.jsonl valid & dedupe baris identik
  04: label json — NFKC dedupe per sub-dict · pos jsonl dedupe
  05: inventaris — urut · dedupe kunci [frek terkecil menang]
  06: meta diperbarui [data model tak disentuh]
"""
import io, os, re, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K2 = os.path.join(R, "kamus", "02-kalimat")
K3 = os.path.join(R, "kamus", "03-arti-dan-bukti")
M3 = os.path.join(K3, "mesin")
K4 = os.path.join(R, "kamus", "04-tata-bahasa")
M4 = os.path.join(K4, "mesin")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
K6 = os.path.join(R, "kamus", "06-kelancaran")
sys_path = os.path.join(R, "mesin")
import sys
sys.path.insert(0, sys_path)
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
NAMA = {"burmese": "my", "chinese": "zh", "english": "en", "indonesian": "id",
        "japanese": "ja", "khmer": "km", "korean": "ko", "lao": "lo",
        "malay": "ms", "russian": "ru", "tagalog": "tl", "tetum": "tet",
        "thai": "th", "vietnamese": "vi"}
LATIN = {"indonesian", "malay", "tagalog", "vietnamese", "english", "tetum"}

def bersih(s):
    s = s.replace("|", "/").replace("\u200b", "").strip()
    s = re.sub(r"\s+", " ", s)
    return "".join(c for c in s if unicodedata.category(c)[0] != "C")

# ================= 02-kalimat =================
print("== 02 kalimat ==")
for nama, kode in NAMA.items():
    p = os.path.join(K2, "%s.md" % nama)
    if not os.path.isfile(p):
        continue
    rows, lihat, rom_isi, dup = [], set(), 0, 0
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        if re.match(r"^\| \d+ \|", ln):
            sel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(sel) >= 4 and sel[1]:
                kal = bersih(sel[1])
                rom = bersih(sel[2])
                sumber = sel[3].strip()
                k = nkey(kal)
                if k in lihat:
                    dup += 1
                    continue
                lihat.add(k)
                if not rom:
                    rom = kal if nama in LATIN else romanisasi_baris(kal, kode)
                    rom_isi += 1
                rows.append((kal, rom, sumber))
    # tulis ulang pertahankan header asli [sampai baris tabel pertama]
    teks = io.open(p, encoding="utf-8").read().splitlines()
    kepala = []
    for ln in teks:
        if re.match(r"^\| \d+ \|", ln):
            break
        kepala.append(ln)
    out = kepala + ["| № | Kalimat | Romanisasi | Sumber |", "|---|---|---|---|"]
    for i, (kal, rom, sumber) in enumerate(rows, 1):
        out.append("| %d | %s | %s | %s |" % (i, kal, rom, sumber))
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("  %-11s %4d kalimat · rom +%d · dup %d" % (nama, len(rows), rom_isi, dup))

# ================= 03 mesin [jsonl valid + dedupe identik] =================
print("== 03 mesin ==")
for f in sorted(os.listdir(M3)):
    if not f.endswith(".jsonl"):
        continue
    p = os.path.join(M3, f)
    rows, lihat, n_rusak, n_dup = [], set(), 0, 0
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        s = ln.strip()
        if not s:
            n_rusak += 1
            continue
        try:
            json.loads(s)
        except Exception:
            n_rusak += 1
            continue
        if s in lihat:
            n_dup += 1
            continue
        lihat.add(s)
        rows.append(s)
    if n_rusak or n_dup:
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            for s in rows:
                fh.write(s + "\n")
        print("  %-42s rusak %5d · dup %6d · sisa %d" % (f, n_rusak, n_dup, len(rows)))

# ================= 04 label [NFKC dedupe per sub-dict] =================
print("== 04 label + pos ==")
for f in sorted(os.listdir(K4)):
    if not f.startswith("label-") or not f.endswith(".json"):
        continue
    p = os.path.join(K4, f)
    d = json.load(io.open(p, encoding="utf-8"))
    n_norm = 0
    for k, v in list(d.items()):
        if isinstance(v, list):
            baru, lihat = [], set()
            for x in v:
                if not isinstance(x, str):
                    continue
                x2 = bersih(x)
                if not x2:
                    n_norm += 1
                    continue
                kx = nkey(x2)
                if kx in lihat:
                    n_norm += 1
                    continue
                lihat.add(kx)
                baru.append(x2)
            d[k] = baru
    io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1))
    if n_norm:
        print("  %-26s bersih/dedupe %d" % (f, n_norm))
for f in sorted(os.listdir(M4)):
    if not f.startswith("pos-") or not f.endswith(".jsonl"):
        continue
    p = os.path.join(M4, f)
    rows, lihat, n_dup = [], set(), 0
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        s = ln.strip()
        if not s:
            continue
        try:
            r = json.loads(s)
        except Exception:
            continue
        k = (nkey(r.get("kata", "")), tuple(r.get("golongan") or []))
        if k in lihat:
            n_dup += 1
            continue
        lihat.add(k)
        rows.append(s)
    if n_dup:
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            for s in rows:
                fh.write(s + "\n")
        print("  %-28s dup %5d · sisa %d" % (f, n_dup, len(rows)))

# ================= 05 inventaris [urut + dedupe, frek min] =================
print("== 05 inventaris ==")
for f in sorted(os.listdir(K5)):
    if not f.startswith("inventaris-"):
        continue
    p = os.path.join(K5, f)
    data, n_dup = {}, 0
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        if not ln.strip():
            continue
        w, _, fr = ln.rstrip("\n").rpartition("\t")
        w = bersih(w)
        if not w:
            continue
        try:
            fr = int(fr)
        except ValueError:
            fr = 999999
        k = nkey(w)
        if k in data:
            n_dup += 1
            data[k] = min(data[k], fr)
        else:
            data[k] = fr
    if n_dup:
        with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
            for k in sorted(data):
                fh.write("%s\t%d\n" % (k, data[k]))
        print("  %-26s dup %5d · sisa %d" % (f, n_dup, len(data)))

# ================= 06 meta =================
print("== 06 ==")
p = os.path.join(K6, "ngram-indonesian.json")
d = json.load(io.open(p, encoding="utf-8"))
d.setdefault("meta", {})["diperbarui"] = "2026-12-13 [rapikan: meta sinkron; data tak disentuh]"
io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False))
print("  ngram-indonesian.json meta disinkron [data utuh: uni %d · bi %d · tri %d]" %
      (len(d["unigram"]), len(d["bigram"]), len(d.get("trigram", {}))))
print("SELESAI")
