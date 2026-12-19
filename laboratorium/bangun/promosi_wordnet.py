# -*- coding: utf-8 -*-
"""PROMOSI WordNet-ID ke bank (sub-grup terukur >80%):
- malay: kata dengan ada sinset ber-kata-ID tunggal (87,6% n=193)
- chinese: 1-sinset & 1-kata-ID (88,5% n=78)
HANYA mengisi baris bank yang Arti-nya '—'. Jejak audit: 03/wordnet-id-promosi.md"""
import io, os, re, zipfile, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OMW = R + "/laboratorium/sumber/omw"
K1 = R + "/kamus/07-terverifikasi"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
zo = zipfile.ZipFile(OMW + "/omw.zip")

def omw_lang(k3, folder):
    h = {}
    for ln in zo.read("omw-1.4/%s/wn-data-%s.tab" % (folder, k3)).decode("utf-8", "ignore").splitlines():
        sel = ln.split("\t")
        if len(sel) >= 3 and sel[1].endswith("lemma"):
            h.setdefault(norm(sel[2]), []).append(sel[0])
    return h

ind = {}
for ln in zo.read("omw-1.4/msa/wn-data-ind.tab").decode("utf-8", "ignore").splitlines():
    sel = ln.split("\t")
    if len(sel) >= 3 and sel[1].endswith("lemma"):
        ind.setdefault(sel[0], []).append(norm(sel[2]))

def pilih(k, o, syarat):
    s = o.get(k, [])[:4]
    if not s or not syarat(s):
        return ""
    for off in s:
        w = ind.get(off, [])
        if len(w) == 1:
            return w[0]
    return ""

atur = {
    "malay": ("zsm", "msa", lambda s: any(len(ind.get(x, [])) == 1 for x in s)),
    "chinese": ("cmn", "cow", lambda s: len(s) == 1 and len(ind.get(s[0], [])) == 1),
}
jejak = ["# Jejak promosi WordNet-ID ke bank (2026-12-11)",
         "", "Sub-grup terukur >80% vs kunci (lihat hasil/bench-kamus/wordnet-id.md):",
         "- malay: sinset dgn kata-ID tunggal — 87,6% (n=193)",
         "- chinese: 1-sinset & 1-kata-ID — 88,5% (n=78)",
         "", "| Bahasa | kata diisi | contoh |", "|---|---|---|"]
for nama, (k3, folder, syarat) in atur.items():
    o = omw_lang(k3, folder)
    n = 0
    contoh = []
    for f in sorted(os.listdir(K1)):
        if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            continue
        p = os.path.join(K1, f)
        t = io.open(p, encoding="utf-8").read()
        baru = []
        for ln in t.splitlines():
            m = re.match(r"^(\| \d+ \| [^|]+? \| [^|]*? \| )([^|]*?)( \|.*)$", ln)
            if m and m.group(2).strip() in ("", "\u2014"):
                kata = ln.split("|")[2].strip()
                isi = pilih(norm(kata), o, syarat)
                if isi:
                    ln = m.group(1) + isi + m.group(3)
                    n += 1
                    if len(contoh) < 4:
                        contoh.append("%s → %s" % (kata, isi))
            baru.append(ln)
        io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(baru) + "\n")
    jejak.append("| %s | %d | %s |" % (nama, n, "; ".join(contoh)))
    print(nama, "diisi:", n)
io.open(R + "/kamus/03-arti-dan-bukti/wordnet-id-promosi.md", "w", encoding="utf-8", newline="\n").write("\n".join(jejak) + "\n")
print("jejak: 03/wordnet-id-promosi.md")
