# -*- coding: utf-8 -*-
"""ISI 02-kalimat utk 4 bahasa SEA (khmer/lao/burmese/tetum) dari Tatoeba:
pasangan langsung ind-<bhs> + pivot eng [<bhs>-eng ∩ ind-eng], teks dari
sentences.tar.bz2, atribusi CC BY 2.0 FR via ID kalimat. Format = sama dengan
02/<lang>.md lain. Anti-bocor: ID yang ada di padanan-kalimat-tatoeba.md
[ground-truth bench] DIKECUALIKAN."""
import io, os, re, json, bz2, tarfile, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
TAT = os.path.join(R, "laboratorium", "sumber", "tatoeba")
K2 = os.path.join(R, "kamus", "02-kalimat")

id_uji = set()
for ln in io.open(os.path.join(R, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md"), encoding="utf-8").read().splitlines():
    for m in re.findall(r"`(\d+)`", ln):
        id_uji.add(m)

def links(nama):
    p = os.path.join(TAT, nama)
    if not os.path.isfile(p):
        return []
    try:
        return [tuple(l.split("\t")) for l in
                bz2.decompress(open(p, "rb").read()).decode("utf-8", "ignore").splitlines() if "\t" in l]
    except Exception:
        return []

# pivot eng: eng_id -> {ind_id}
pivot = {}
for a, b in links("ind-eng-links.tsv.bz2"):
    pivot.setdefault(a, set()).add(b)
    pivot.setdefault(b, set()).add(a)

need = set()
pas = {}
for t3, kode in (("khm", "khmer"), ("mya", "burmese"), ("lao", "lao"), ("tet", "tetum")):
    s = set(links("ind-%s-links.tsv.bz2" % t3))
    langsung = len(s)
    eng2 = {}
    for a, b in links("%s-eng-links.tsv.bz2" % t3):
        eng2.setdefault(a, set()).add(b)
        eng2.setdefault(b, set()).add(a)
    for eid, xs in eng2.items():
        for x in xs:
            for y in pivot.get(eid, ()):
                s.add((x, y))
    pas[kode] = (langsung, s)
    for pr in s:
        need.update(pr)
print("pasangan per bahasa:", {k: (v[0], len(v[1])) for k, v in pas.items()}, flush=True)

teks = {}
with tarfile.open(os.path.join(TAT, "sentences.tar.bz2"), "r:bz2") as tf:
    for ang in tf:
        if not ang.isfile():
            continue
        for ln in io.TextIOWrapper(tf.extractfile(ang), encoding="utf-8", errors="ignore"):
            sel = ln.rstrip("\n").split("\t")
            if len(sel) >= 3 and sel[0] in need:
                teks[sel[0]] = (sel[1], sel[2])
print("teks terkumpul:", len(teks), flush=True)

POLA = {"khmer": "S-P-O", "burmese": "S-P-O", "lao": "S-P-O", "tetum": "S-P-O"}
for kode, (langsung, s) in sorted(pas.items()):
    baris = []
    for a, b in sorted(s):
        ta, tb = teks.get(a), teks.get(b)
        if not ta or not tb:
            continue
        if a in id_uji or b in id_uji:
            continue
        sisi = (b, a) if ta[0] == "ind" else ((a, b) if tb[0] == "ind" else None)
        if not sisi:
            continue
        src, rid = sisi
        if teks[src][0] == "ind":
            continue
        baris.append((teks[src][1], src))
        if len(baris) >= 50:
            break
    judul = {"khmer": "Khmer (Kamboja)", "burmese": "Burmese/Myanmar", "lao": "Lao (Laos)", "tetum": "Tetum (Timor-Leste)"}[kode]
    out = ["# %s (MENTAH + Romanisasi mesin)" % judul, "",
           "**Pertanyaan: contoh kalimat asli bagaimana — dan tersusunnya pola apa?**",
           "",
           "Aturan identik dengan lapisan karakter & kata: sumber+lisensi wajib ·",
           "verifikasi programatik · atribusi via ID Tatoeba.",
           "",
           "**Pola dasar (tipologi umum): %s** — padanan arti kalimat = lapisan `03-arti-dan-bukti`." % POLA[kode],
           "",
           "## Sumber (diverifikasi 2026-12-12)",
           "",
           "| Sumber | Isi | Lisensi |", "|---|---|---|",
           "| **Tatoeba** (`tatoeba.org`, pasangan `ind-%s` + pivot eng) | **%d kalimat** (langsung %d) | **CC BY 2.0 FR** — atribusi via ID |"
           % ({"khmer": "khm", "burmese": "mya", "lao": "lao", "tetum": "tet"}[kode], len(baris), langsung),
           "",
           "> Setiap baris membawa **ID Tatoeba** -> `tatoeba.org/sentences/<id>` = jejak asal +",
           "> penulis kalimat. ID yang sudah jadi ground-truth bench dikecualikan (anti bocor).",
           "",
           "| \u2116 | Kalimat | Romanisasi (mesin) | ID |", "|---|---|---|---|"]
    for i, (kal, sid) in enumerate(baris, 1):
        out.append("| %d | %s | %s | `%s` |" % (i, kal.replace("|", "/"), romanisasi_baris(kal, kode), sid))
    # pertahankan kalimat disusun/kurasi yang sudah ada [jangan hilang oleh regen]
    p_lama = os.path.join(K2, "%s.md" % kode)
    jaga = []
    if os.path.isfile(p_lama):
        for ln in io.open(p_lama, encoding="utf-8", errors="ignore"):
            if re.match(r"^\| \d+ \|", ln):
                sel = ln.split("|")
                if len(sel) >= 5 and not re.match(r"^\s*`\d+`\s*$", sel[4]):
                    jaga.append((sel[2].strip(), sel[3].strip(), sel[4].strip()))
    for i, (kal, rom, sumber) in enumerate(jaga, len(baris) + 1):
        out.append("| %d | %s | %s | %s |" % (i, kal, rom, sumber))
    io.open(os.path.join(K2, "%s.md" % kode), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("%-8s -> %d kalimat (langsung %d)" % (kode, len(baris), langsung), flush=True)
print("SELESAI")
