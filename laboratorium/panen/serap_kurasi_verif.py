# -*- coding: utf-8 -*-
"""SERAP KURASI VERIFIKASI ASISTEN [dari pengetahuan model] ke daftar
verifikasi [kolom ✍ ditandai '(asisten)'] + bank 01 bila belum ada.
Bukan verifikasi penutur — revisi penutur dipersilakan. Idempoten."""
import io, os, re, json, sys, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
V = os.path.join(R, "kamus", "03-arti-dan-bukti")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

data = {}
import glob
for fp in sorted(glob.glob(os.path.join(R, "laboratorium", "kurasi_verif_*.json"))):
    d = json.load(io.open(fp, encoding="utf-8"))
    for k, v in d.items():
        if k != "aturan":
            data.setdefault(k, {}).update(v)
KODE = {"tl": "tagalog", "vi": "vietnamese", "ms": "malay", "th": "thai", "ja": "japanese"}
for nama, kode in KODE.items():
    pas = data.get(nama, {})
    if not pas:
        continue
    # 1) isi kolom ✍ di daftar verifikasi
    p = os.path.join(V, "verifikasi-%s.md" % nama)
    t = io.open(p, encoding="utf-8").read().splitlines()
    kand_idx, n_isi = 3, 0
    out = []
    for ln in t:
        if ln.startswith("|") and "Kandidat" in ln:
            hdr = [c.strip() for c in ln.strip().strip("|").split("|")]
            kand_idx = next((i for i, c in enumerate(hdr) if "Kandidat" in c), 3)
            out.append(ln)
            continue
        if re.match(r"^\| \d+ \|", ln):
            sel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(sel) > kand_idx and sel[1] in pas and not sel[-1].strip():
                sel[-1] = "(asisten) " + pas[sel[1]]["arti"]
                ln = "| " + " | ".join(sel) + " |"
                n_isi += 1
        out.append(ln)
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    # 2) naikkan ke bank bila belum ada
    frek = {}
    p_inv = os.path.join(K5, "inventaris-%s.txt" % kode)
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                try:
                    frek[nkey(w)] = int(fr)
                except ValueError:
                    pass
    punya, rows = set(), []
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(kode) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    punya.add(nkey(m.group(1)))
                    rows.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    n_baru = 0
    for w, d in pas.items():
        if nkey(w) in punya:
            continue
        rows.append((w, romanisasi_baris(w, nama), d["arti"], frek.get(nkey(w), 999999)))
        punya.add(nkey(w))
        n_baru += 1
    rows.sort(key=lambda x: nkey(x[0]))
    idx, nf = 0, 0
    while idx < len(rows):
        potong = rows[idx:idx + 20000]
        nf += 1
        hdr = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (kode, nf), "",
               "> Format `| № | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "", "| № | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            hdr.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (kode, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(hdr) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(kode) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))
    benar = sum(1 for d in pas.values() if d.get("benar"))
    print("%-4s kolom ✍ terisi %d · bank +%d [total %d] · kandidat daftar benar: %d/%d" %
          (nama, n_isi, n_baru, len(rows), benar, len(pas)), flush=True)
print("SELESAI")
