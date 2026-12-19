# -*- coding: utf-8 -*-
"""Bangun tabel frekuensi kata INDONESIA REGISTER LISAN v2 — sumber utama sisi
INDONESIA subtitle OpenSubtitles [dialog film = bahasa percakapan asli] +
TED2020, ditambah Tatoeba/santai/korpus-paralel. Prior pilihan sinonim saat
kandidat bersaing: yang lazim di bahasa lisan menang atas yang lazim di bahasa
tulis [bench kunci Tatoeba = bahasa lisan; frek-ind 1jt kalimat = bahasa tulis,
terbukti salah-pilih: ngomong/bicara, banget/sangat, artiin].
Sumber korpus lisan:
  - laboratorium/korpus/unduhan-korpus/os-id-{ko,ms,th,tl}.zip member *.id
    [sisi id OpenSubtitles v2018, CC-BY]
  - laboratorium/korpus/unduhan-korpus/id-zh.txt.zip member TED2020.id-zh.id
  - laboratorium/korpus/ind_sentences_full.txt   [kalimat Tatoeba]
  - laboratorium/sumber/santai/*.txt            [dialog santai]
  - laboratorium/korpus-paralel/*.jsonl field "r" [sisi IND korpus paralel]
Bersih: tag markup, kurung sumber (...)/[...], label pembicara, simbol musik;
lowercase. v2: STOPWORD IKUT DIHITUNG [bug v1: 'mau' di-stopword -> tak ada di
tabel -> flip salah arah mau->hendak].
Keluar: laboratorium/mesin/frek-lisan.json [50rb teratas].
Pakai: python laboratorium/bangun/bangun_frek_lisan.py"""
import io, os, re, json, zipfile
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KORPUS = R + "/laboratorium/korpus"
UNDUH = KORPUS + "/unduhan-korpus"
SANTAI = R + "/laboratorium/sumber/santai"
PARALEL = R + "/laboratorium/korpus-paralel"
OUT = R + "/laboratorium/mesin/frek-lisan.json"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

RE_TAG = re.compile(r"<[^>]*>")
RE_KURUNG = re.compile(r"[\(\[][^\)\]]*[\)\]]")
RE_LABEL = re.compile(r"^\s*[-–—]*\s*[A-Za-z][A-Za-z0-9 .'\-]{0,24}:\s+")
RE_SIMBOL = re.compile(r"[♪♫#]+")
RE_PINGGIR = re.compile(r"^[^\w\u00c0-\u024f]+|[^\w\u00c0-\u024f]+$")

# v2: tanpa daftar STOP — kata fungsi ikut dihitung ['mau' dst harus ada]


def bersih(ln):
    ln = RE_TAG.sub(" ", ln)
    ln = RE_KURUNG.sub(" ", ln)
    ln = RE_LABEL.sub("", ln)
    ln = RE_SIMBOL.sub(" ", ln)
    return ln.strip()


def hitung(teks, frek):
    for w in teks.lower().split():
        w = RE_PINGGIR.sub("", w)
        if len(w) >= 2:
            frek[w] += 1


frek = Counter()
n_total = 0

# --- 1. subtitle OpenSubtitles + TED2020 [sisi id = dialog film] ---
SUB = [("os-id-ko.zip", "OpenSubtitles.id-ko.id"),
       ("os-id-ms.zip", "OpenSubtitles.id-ms.id"),
       ("os-id-th.zip", "OpenSubtitles.id-th.id"),
       ("os-id-tl.zip", "OpenSubtitles.id-tl.id"),
       ("id-zh.txt.zip", "TED2020.id-zh.id")]
for zf_nama, anggota in SUB:
    p = os.path.join(UNDUH, zf_nama)
    if not os.path.isfile(p):
        print("LEWAT [tak ada]:", zf_nama)
        continue
    n = 0
    with zipfile.ZipFile(p) as z:
        with io.TextIOWrapper(z.open(anggota), encoding="utf-8", errors="ignore") as f:
            for ln in f:
                ln = bersih(ln)
                if not ln:
                    continue
                n += 1
                hitung(ln, frek)
    n_total += n
    print("%-18s %8d baris dialog" % (zf_nama, n), flush=True)

# --- 2. Tatoeba ---
n_tat = 0
for ln in io.open(os.path.join(KORPUS, "ind_sentences_full.txt"),
                  encoding="utf-8", errors="ignore"):
    ln = bersih(ln.strip())
    if not ln or ln.startswith("<!--"):
        continue
    n_tat += 1
    hitung(ln, frek)
print("%-18s %8d baris dialog" % ("tatoeba", n_tat), flush=True)
n_total += n_tat

# --- 3. santai ---
n_san = 0
for f in sorted(os.listdir(SANTAI)):
    if not f.endswith(".txt"):
        continue
    for ln in io.open(os.path.join(SANTAI, f), encoding="utf-8", errors="ignore"):
        ln = bersih(ln.strip())
        if not ln or ln.startswith("<!--"):
            continue
        n_san += 1
        hitung(ln, frek)
print("%-18s %8d baris dialog" % ("santai", n_san), flush=True)
n_total += n_san

# --- 4. sisi r korpus-paralel ---
n_par = 0
for f in sorted(os.listdir(PARALEL)):
    if not f.endswith(".jsonl"):
        continue
    for ln in io.open(os.path.join(PARALEL, f), encoding="utf-8", errors="ignore"):
        ln = ln.strip()
        if not ln:
            continue
        try:
            r = json.loads(ln).get("r") or ""
        except Exception:
            continue
        r = bersih(r.strip())
        if not r:
            continue
        n_par += 1
        hitung(r, frek)
print("%-18s %8d baris dialog" % ("paralel-r", n_par), flush=True)
n_total += n_par

print("TOTAL baris dialog:", n_total)
print("total kata:", sum(frek.values()), "| kata unik:", len(frek))
atas = dict(frek.most_common(50000))
io.open(OUT, "w", encoding="utf-8", newline="\n").write(
    json.dumps(atas, ensure_ascii=False))
print("tersimpan:", OUT, "| entri:", len(atas))
print("top 10:", frek.most_common(10))
for w in ("ngomong", "bicara", "artiin", "menerjemahkan", "banget", "sangat",
          "cepat", "segera", "mau", "hendak"):
    print(" ", w, "->", frek.get(w, 0))
