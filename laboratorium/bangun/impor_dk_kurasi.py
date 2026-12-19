# -*- coding: utf-8 -*-
"""IMPOR KURASI DK -> 07-terverifikasi [tahap A merge sumber luar].

Sumber: D:/KAMUS .../hasil-kurasi/kurasi_verif_<kode>.json [19.869 entri].
Ambil HANYA: benar=true · makna TUNGGAL [arti tanpa ';' '/' ' — ' '–' 'atau'
utuh] · aman tabel [tanpa '|' '{' '}' newline, tak kosong].
Anti-dobel [nkey]: kandidat yg sudah ada di 07 Dibuang; dobel dalam
kandidat sendiri Dibuang. Rom = romanisasi_baris [bahasa Latin = kata
sendiri]. Frek = inventaris 05, default 999999. Id: arti==kata -> '—'
[konvensi 07: kata Indonesia maknanya dirinya sendiri].
Keluar: baris ditambahkan ke kamus/07-terverifikasi/<nama>-<bagian>.md
[tulis lanjutan, nomor menyusul — dedupe_07 renumber di rantai].
Pakai: python laboratorium/bangun/impor_dk_kurasi.py"""
import io, os, re, sys, json, glob, unicodedata
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DK = "D:/KAMUS Kata Lengkap SEA + RU,JA,ZH,KO,EN"
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
NAMA = {"en": "english", "id": "indonesian", "ja": "japanese", "km": "khmer",
        "ko": "korean", "lo": "lao", "ms": "malay", "my": "burmese",
        "ru": "russian", "tet": "tetum", "th": "thai", "tl": "tagalog",
        "vi": "vietnamese", "zh": "chinese"}
LATIN = {"en", "id", "ms", "tl", "vi", "tet"}   # aksara Latin: rom = kata
MULTI = re.compile(r";|/|\batau\b| — |\u2013")

# frek 05
FREK = {}
for nama in set(NAMA.values()):
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    d = {}
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                if w and fr.isdigit():
                    d[nkey(w)] = int(fr)
    FREK[nama] = d

# nkey yang sudah ada di 07
ada = {}
for f in glob.glob(os.path.join(R, "kamus", "07-terverifikasi", "*-*.md")):
    m = re.match(r"([a-z]+)-\d+\.md$", os.path.basename(f))
    if not m:
        continue
    s = ada.setdefault(m.group(1), set())
    for ln in io.open(f, encoding="utf-8", errors="ignore"):
        mm = ROW07.match(ln)
        if mm:
            s.add(nkey(mm.group(1)))

stat = {"total": 0, "bukan_benar": 0, "multi": 0, "rusak": 0,
        "dobel_07": 0, "dobel_kandidat": 0, "baru": 0}
perbaru = {}
for p in sorted(glob.glob(os.path.join(DK, "hasil-kurasi", "kurasi_verif_*.json"))):
    d = json.load(io.open(p, encoding="utf-8"))
    kode = [k for k in d if k != "aturan"][0]
    nama = NAMA[kode]
    terlihat = set(ada[nama])
    tambah = []
    for k, v in d[kode].items():
        stat["total"] += 1
        if v.get("benar") is not True:
            stat["bukan_benar"] += 1
            continue
        a = str(v.get("arti", "")).strip()
        if not a or MULTI.search(a):
            stat["multi"] += 1
            continue
        if any(c in k for c in "|{}\n") or any(c in a for c in "|{}\n"):
            stat["rusak"] += 1
            continue
        nk = nkey(k)
        if nk in ada[nama]:
            stat["dobel_07"] += 1
            continue
        if nk in terlihat:
            stat["dobel_kandidat"] += 1
            continue
        terlihat.add(nk)
        if nama == "indonesian" and a == k:
            a = "\u2014"
        rom = k if kode in LATIN else (romanisasi_baris(k, kode).strip() or k)
        tambah.append((k, rom, a, FREK[nama].get(nk, 999999)))
    if not tambah:
        continue
    # tulis ke bagian terakhir
    bagian = sorted(int(m.group(1)) for m in
                    (re.fullmatch(r"%s-(\d+)\.md" % re.escape(nama), g)
                     for g in os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))) if m)
    dst = os.path.join(R, "kamus", "07-terverifikasi", "%s-%d.md" % (nama, bagian[-1]))
    # nomor lanjutan = baris terakhir saat ini
    n = sum(1 for ln in io.open(dst, encoding="utf-8", errors="ignore") if ROW07.match(ln))
    baris = ["| %d | %s | %s | %s | %d |" % (n + i + 1, w, r, a, fr)
             for i, (w, r, a, fr) in enumerate(tambah)]
    with io.open(dst, "a", encoding="utf-8", newline="\n") as fh:
        if io.open(dst, "rb").read()[-1:] not in (b"", b"\n"):
            fh.write("\n")
        fh.write("\n".join(baris) + "\n")
    stat["baru"] += len(tambah)
    perbaru[nama] = len(tambah)
    print("%-12s +%4d -> %s" % (nama, len(tambah), os.path.basename(dst)))

print("AUDIT TAHAP A")
print("  entri kandidat DK      : %d" % stat["total"])
print("  bukan benar=true       : %d" % stat["bukan_benar"])
print("  makna ganda/dilewati   : %d" % stat["multi"])
print("  rusak tabel            : %d" % stat["rusak"])
print("  dobel [nkey] sdh di 07 : %d  (dibuang)" % stat["dobel_07"])
print("  dobel [nkey] internal  : %d  (dibuang)" % stat["dobel_kandidat"])
print("  BARU ditambahkan       : %d" % stat["baru"])
print("  per bahasa:", perbaru)
