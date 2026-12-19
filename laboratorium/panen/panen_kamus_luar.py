# -*- coding: utf-8 -*-
"""PANEN PENUH kamus luar -> 5 lapisan utk bahasa TERCAKUP + jejak jujur utk
yang tidak. Sumber: OMW 1.4 [jpn/cmn/tha/zsm + hub wn-data-ind] ·
wordnet.zip [EN: index/data n-v-a-r] · CEDICT [zh->en].
Lapisan: 01 bank [promosi subset 1-sinset x 1-arti, DIUKUR dulu] ·
03 kandidat berbukti sinset · 04 POS [gap-fill] · 05 inventaris union ·
02 TIDAK tersentuh [jujur: sumber kamus tak memuat kalimat ber-ID]."""
import io, os, re, json, zipfile, gzip, unicodedata
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OMW = os.path.join(R, "laboratorium", "sumber", "omw")
KL = os.path.join(R, "laboratorium", "sumber", "kamus-luar")
M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
OUT3 = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
J = os.path.join(R, "kamus", "03-arti-dan-bukti", "jejak-kurasi.md")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
GOL = {"n": "kata benda", "v": "kata kerja", "a": "kata sifat", "r": "kata keterangan"}
AM = 0.80

jejak = ["", "## Panen kamus luar -> 5 lapisan [2026-12-13]", "",
 "Sumber luar: OMW 1.4 [CC BY 4.0] · English WordNet · CC-CEDICT [CC BY-SA 4.0].",
 "Promosi 01 = subset 1-sinset x 1-arti Indonesia, DIUKUR vs bank [ambang >80%].",
 "02 tidak tersentuh [sumber kamus tak memuat kalimat ber-ID — jujur].", ""]

def bank_rows(nama):
    punya, rows = set(), []
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    punya.add(nkey(m.group(1)))
                    rows.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    return punya, rows

def tulis_bank(nama, rows):
    rows.sort(key=lambda x: nkey(x[0]))
    idx, nf = 0, 0
    while idx < len(rows):
        potong = rows[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
               "> Format `| № | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "", "| № | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))

z = zipfile.ZipFile(os.path.join(OMW, "omw.zip"))

def parse_omw(path, kode_lemma):
    out = {}
    for ln in z.read(path).decode("utf-8", "ignore").splitlines():
        if ln.startswith("#"):
            continue
        sel = ln.split("\t")
        if len(sel) < 3:
            continue
        syn = sel[0].strip()
        fld = sel[1]
        if fld == kode_lemma or fld == "lemma":
            out.setdefault(syn, []).append(sel[2].strip())
    return out

# hub ind: sinset -> [arti indonesia]
ind = {}
for ln in z.read("omw-1.4/msa/wn-data-ind.tab").decode("utf-8", "ignore").splitlines():
    if ln.startswith("#"):
        continue
    sel = ln.split("\t")
    if len(sel) >= 3 and sel[1] == "ind:lemma":
        ind.setdefault(sel[0].strip(), []).append(sel[2].strip())

PAIRS = [("omw-1.4/jpn/wn-data-jpn.tab", "jpn:lemma", "japanese", "ja"),
         ("omw-1.4/cow/wn-data-cmn.tab", "cmn:lemma", "chinese", "zh"),
         ("omw-1.4/tha/wn-data-tha.tab", "lemma", "thai", "th"),
         ("omw-1.4/msa/wn-data-zsm.tab", "zsm:lemma", "malay", "ms")]

def proses_pasangan(nama, sumber_nama, kata2sin):
    """kata2sin: {kata: set(sinset)} -> subset 1x1 diukur -> bank/candidates/inventaris."""
    sub = []        # (kata, arti) utk sinset dgn 1 kata tiap sisi
    for w, syns in kata2sin.items():
        for s in syns:
            if len(syns) == 1 and len(ind.get(s, [])) == 1:
                sub.append((w, ind[s][0]))
    # ukur vs bank [arti cocok = benar]
    punya, rows = bank_rows(nama)
    bank_cek = {nkey(r[0]): nkey(r[2]) for r in rows}
    benar = n_ov = 0
    for w, a in sub:
        k = nkey(w)
        if k in bank_cek:
            n_ov += 1
            if bank_cek[k] == nkey(a) or nkey(a) in bank_cek[k]:
                benar += 1
    akur = benar / n_ov if n_ov else 0
    n_pro = 0
    if n_ov >= 30 and akur > AM:
        n_baru = []
        for w, a in sub:
            k = nkey(w)
            if k not in punya:
                n_baru.append((w, "", a, 999999))
                punya.add(k)
        rows += n_baru
        tulis_bank(nama, rows)
        n_pro = len(n_baru)
    # kandidat penuh [SEMUA sinset, bukan hanya 1x1] -> 03
    kand = []
    for w, syns in kata2sin.items():
        for s in syns:
            for a in ind.get(s, [])[:2]:
                kand.append({"kata": w, "arti": a, "sinset": s,
                             "sumber": "OMW 1.4 x Wordnet Bahasa [bukti sinset]"})
    bagi = max(1, (len(kand) + 199999) // 200000)
    for j in range(bagi):
        pot = kand[j * 200000:(j + 1) * 200000]
        with io.open(os.path.join(OUT3, "omw-%s-%d.jsonl" % (nama, j + 1)),
                     "w", encoding="utf-8", newline="\n") as f:
            for r in pot:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # inventaris union
    p_inv = os.path.join(K5, "inventaris-%s.txt" % nama)
    inv = {}
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                try:
                    inv[nkey(w)] = int(fr)
                except ValueError:
                    inv[nkey(w)] = 999999
    for w in kata2sin:
        inv.setdefault(nkey(w), 999999)
    with io.open(p_inv, "w", encoding="utf-8", newline="\n") as f:
        for k in sorted(inv):
            f.write("%s\t%d\n" % (k, inv[k]))
    jejak.append("- **%s** [%s]: pasangan %d · subset-1x1 %d [akurasi overlap %.1f%%] · "
                 "promosi +%d · inventaris %d" %
                 (nama, sumber_nama, len(kand), len(sub), akur * 100, n_pro, len(inv)))
    print("%-9s kandidat %6d · 1x1 %5d · akur %5.1f%% [ov %d] · promosi +%d" %
          (nama, len(kand), len(sub), akur * 100, n_ov, n_pro), flush=True)

# ---- A. OMW 4 bahasa ----
for path, kode_lem, nama, kode in PAIRS:
    data = parse_omw(path, kode_lem)
    kata2sin = defaultdict(set)
    votes = defaultdict(lambda: defaultdict(int))
    for syn, kata in data.items():
        m = re.match(r"[\d]+-([nvars])$", syn)
        pos = GOL.get(m.group(1), "") if m else ""
        for w in kata:
            kata2sin[w].add(syn)
            if pos:
                votes[nkey(w)][pos] += 1
    # POS gap-fill ke 04
    p_pos = os.path.join(M, "pos-%s-1.jsonl" % nama)
    rows, sudah = [], set()
    if os.path.isfile(p_pos):
        for ln in io.open(p_pos, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
                rows.append(r)
                sudah.add(nkey(r.get("kata", "")))
            except Exception:
                pass
    n_pos = 0
    for w, d in votes.items():
        if not w or w in sudah:
            continue
        gol = max(d.items(), key=lambda x: x[1])[0]
        rows.append({"kata": w, "pos": ["omw"], "golongan": [gol],
                     "sumber": "OMW WordNet 1.4 [anotasi ahli, CC BY 4.0]"})
        sudah.add(w)
        n_pos += 1
    with io.open(p_pos, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    proses_pasangan(nama, "OMW 1.4 + hub ind", kata2sin)
    jejak.append("  - POS gap-fill %s: +%d rekaman OMW" % (nama, n_pos))

# ---- B. English WordNet [wordnet.zip] ----
wz = zipfile.ZipFile(os.path.join(OMW, "wordnet.zip"))
kata2sin_en = defaultdict(set)
votes_en = defaultdict(lambda: defaultdict(int))
for pos_file, pos_tag in (("wordnet/index.noun", "n"), ("wordnet/index.verb", "v"),
                          ("wordnet/index.adj", "a"), ("wordnet/index.adv", "r")):
    try:
        txt = wz.read(pos_file).decode("utf-8", "ignore")
    except KeyError:
        continue
    for ln in txt.splitlines():
        if ln.startswith("  ") or ln.startswith("#"):
            continue
        sel = ln.split()
        if len(sel) < 4:
            continue
        w = sel[0].replace("_", " ")
        nsyn = int(sel[2]) if sel[2].isdigit() else 0
        syns = sel[3 + nsyn:]           # offset list
        for off in syns[:3]:
            syn = "%08d-%s" % (int(off), pos_tag) if off.isdigit() else ""   # format hub OMW
            if syn:
                kata2sin_en[w].add(syn)
                votes_en[nkey(w)][GOL[pos_tag]] += 1
p_pos = os.path.join(M, "pos-english-1.jsonl")
rows, sudah = [], set()
if os.path.isfile(p_pos):
    for ln in io.open(p_pos, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
            rows.append(r)
            sudah.add(nkey(r.get("kata", "")))
        except Exception:
            pass
n_pos = 0
for w, d in votes_en.items():
    if not w or w in sudah:
        continue
    rows.append({"kata": w, "pos": ["wn"], "golongan": [max(d.items(), key=lambda x: x[1])[0]],
                 "sumber": "English WordNet 3.0 [anotasi ahli, CC BY 4.0]"})
    sudah.add(w)
    n_pos += 1
with io.open(p_pos, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
# hub ind utk wn: sinset punya format sama 'eng-3-n-...' — cek kecocokan
kata2sin_en2 = defaultdict(set)
for w, syns in kata2sin_en.items():
    for s in syns:
        if s in ind:
            kata2sin_en2[w].add(s)
if kata2sin_en2:
    proses_pasangan("english", "WordNet 3.0 + hub ind", kata2sin_en2)
else:
    jejak.append("- **english** [WordNet]: POS +%d; pasangan 0 [format sinset hub tak cocok — dicatat]" % n_pos)
    print("english: POS +%d · pasangan hub 0 [format sinset beda]" % n_pos, flush=True)
jejak.append("  - POS gap-fill english: +%d rekaman WordNet" % n_pos)

# ---- C. CEDICT -> zh kandidat via en2id ----
p_c = os.path.join(KL, "cedict.txt.gz")
if os.path.isfile(p_c) and os.path.getsize(p_c) > 100000:
    en2id = {}
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(r"english-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m2 = ROW.match(ln)
                if m2:
                    a = re.sub(r"\s*\([^)]*\)", "", m2.group(3)).split(",")[0].strip().lower()
                    if a and a != "\u2014":
                        en2id.setdefault(nkey(m2.group(1)), a)
    for f in sorted(os.listdir(OUT3)):
        if f.startswith("padanan-en-indonesian-"):
            for ln in io.open(os.path.join(OUT3, f), encoding="utf-8", errors="ignore"):
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                idw = nkey(r.get("kata", ""))
                for en in (r.get("kandidat_en") or [])[:3]:
                    e = nkey(str(en).split(",")[0])
                    if e and e not in en2id:
                        en2id[e] = idw
    kand = []
    with gzip.open(p_c, "rt", encoding="utf-8", errors="ignore") as fh:
        for ln in fh:
            if ln.startswith("#"):
                continue
            m = re.match(r"^\s*(\S+)\s+(\S+)\s+\[([^\]]+)\]\s*(.+)$", ln)
            if not m:
                continue
            han, _simpl, _pin, glos = m.groups()
            g0 = re.sub(r"\s*\([^)]*\)", "", glos.lower())
            kandidat_g = [c.strip() for c in re.split(r"[;/]", g0) if c.strip()]
            arti = ""
            for g0 in (kandidat_g[:2] or [""]):
                arti = en2id.get(nkey(g0), "")
                if not arti and g0.startswith("to "):
                    arti = en2id.get(nkey(g0[3:]), "")
                if arti:
                    break
            if arti:
                kand.append({"kata": han, "arti": arti, "sinset": "cedict",
                             "sumber": "CC-CEDICT x peta EN->ID [bukti kamus]"})
    with io.open(os.path.join(OUT3, "cedict-chinese-1.jsonl"), "w", encoding="utf-8", newline="\n") as f:
        for r in kand[:200000]:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    jejak.append("- **chinese + CEDICT**: +%d kandidat [cedict x peta EN->ID]" % len(kand))
    print("cedict-chinese: kandidat %d" % len(kand), flush=True)

# ---- jejak utk bahasa tanpa sumber luar ----
jejak += ["",
 "### Cakupan sumber luar per bahasa [jujur]",
 "",
 "Tercakup langsung: ja · zh · th · ms · en [OMW/WordNet/CEDICT].",
 "TIDAK tersentuh sumber luar: ko · ru · vi · tl · km · lo · my · tet · id —",
 "data mereka tetap dari Wiktionary/kaikki · Swadesh · Tatoeba · Kurasi Sumber Lain",
 "[sudah terpanen; OMW tak memuat bahasa ini].",
]
t = io.open(J, encoding="utf-8").read().rstrip("\n") + "\n" + "\n".join(jejak) + "\n"
io.open(J, "w", encoding="utf-8", newline="\n").write(t)
print("SELESAI")
