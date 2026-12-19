# -*- coding: utf-8 -*-
"""AUDIT DUPLIKAT LAPISAN 00-07 [read-only, 2026-12-15].

Kunci per lapisan (beda lapisan = beda hakikat baris; kunci dipilih agar
tidak ada entri sah yang dianggap dobel):

  00  token di blok kode, kunci = token PERSIS [nkey menggabungkan À/a —
      bukan dobel di inventaris karakter]; nkey tetap dilaporkan sbg rujukan
  01  nkey(Kata) per bahasa [aturan dedupe_07.py — lapisan ini wajib unik]
  02  nkey(Kalimat) per file [kalimat sama = dobel]
  03a padanan/frasa md : baris identik [kecuali №] per tabel — 03 = lapisan
      BUKTI, banyak baris per kata (multi-sense / multi-sumber) = sah;
      nkey(kata,arti) dilaporkan sbg rujukan
  03b mesin/*.jsonl    : rekaman identik dalam file · rekaman identik lintas
      file dalam satu keluarga · kunci (kata,artí) sbg rujukan
  04a label-*.json     : kunci engine `norm()` = NFC+strip+lower [mesin/
      terjemahan.py::_label_set] · nkey sbg rujukan
  04b dokumen md       : baris identik [kecuali №] per tabel; nkey(kata)
      rujukan [kata sama di konsep Swadesh beda = sah]
  05/06/07             : nkey per file/bahasa [07 makna tunggal = haram dobel]

Keluar tabel + rincian. Tanpa menulis apa pun.
Pakai: python laboratorium/audit/audit_duplikat.py"""
import io, os, re, json, glob, unicodedata, collections

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
NAMA = ["burmese", "chinese", "english", "indonesian", "japanese", "khmer", "korean",
        "lao", "malay", "russian", "tagalog", "tetum", "thai", "vietnamese"]
SEP = re.compile(r"^\|[\s:-]+\|$")
ROW_N = re.compile(r"^\| (\d+) \| (.*)$")


def nkey(w):
    """Kunci dedupe07 [NFKD + buang Mn + buang ZWSP + lower + spasi tunggal]."""
    w = str(w).replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def norm(w):
    """Kunci engine mesin/terjemahan.py (tameng label 04)."""
    return unicodedata.normalize("NFC", str(w)).strip().lower()


def tabel(path):
    """yield (header, [(cells, baris_asli)]) per tabel md."""
    lines = io.open(path, encoding="utf-8", errors="ignore").read().splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|"):
            blk = []
            while i < len(lines) and lines[i].startswith("|"):
                blk.append(lines[i])
                i += 1
            hdr, rows = None, []
            for b in blk:
                if SEP.match(b.strip()):
                    continue
                cells = [c.strip() for c in b.strip().strip("|").split("|")]
                if hdr is None:
                    hdr = cells
                    continue
                rows.append((cells, b))
            if hdr is not None:
                yield hdr, rows
        else:
            i += 1


def kolom(hdr, *pref):
    for j, c in enumerate(hdr):
        cl = c.lower().strip()
        for p in pref:
            if cl.startswith(p):
                return j
    return None


def kolom_no(hdr):
    for j, c in enumerate(hdr):
        if c.strip().lower() in ("№", "#", "no", "nomor"):
            return j
    return None


lap = []


def catat(lapis, ket, **kw):
    lap.append((lapis, ket, kw))


# ---------------- 00 ----------------
tot = persis = nk = 0
for p in sorted(glob.glob(os.path.join(R, "kamus", "00-karakter", "**", "*.md"), recursive=True)):
    if os.path.basename(p) == "README.md":
        continue
    t = io.open(p, encoding="utf-8", errors="ignore").read()
    for b in re.findall(r"```\n(.*?)```", t, re.S):
        toks = b.split()
        c = collections.Counter(toks)
        tot += len(toks)
        persis += sum(v - 1 for v in c.values() if v > 1)
        cn = collections.Counter(nkey(x) for x in toks)
        nk += sum(v - 1 for v in cn.values() if v > 1)
catat("00-karakter", "token blok kode", baris=tot, dup_token_persis=persis,
      rujukan_dup_nkey=nk)

# ---------------- 01 ----------------
tot = dup = 0
for n in NAMA:
    seen = set()
    for f in sorted(glob.glob(os.path.join(R, "kamus", "01-kata", "%s-*.md" % n))):
        for l in io.open(f, encoding="utf-8", errors="ignore"):
            m = re.match(r"^\| \d+ \| ([^|]+) \| \d+ \|\s*$", l)
            if m:
                tot += 1
                k = nkey(m.group(1))
                if k in seen:
                    dup += 1
                seen.add(k)
catat("01-kata", "nkey per bahasa", baris=tot, dup=dup)

# ---------------- 02 ----------------
tot = dup = 0
rincian02 = {}
for n in NAMA:
    p = os.path.join(R, "kamus", "02-kalimat", "%s.md" % n)
    if not os.path.isfile(p):
        continue
    seen, d = set(), 0
    for l in io.open(p, encoding="utf-8", errors="ignore"):
        m = ROW_N.match(l.rstrip("\n"))
        if not m:
            continue
        cells = [c.strip() for c in m.group(2).split("|")]
        if cells and cells[-1] == "":
            cells = cells[:-1]
        if not cells:
            continue
        tot += 1
        k = nkey(cells[0])
        if k in seen:
            d += 1
        seen.add(k)
    if d:
        rincian02[n] = d
    dup += d
catat("02-kalimat", "nkey per file", baris=tot, dup=dup, rincian=rincian02)

# ---------------- 03a md ----------------
tot = identik = 0
nk_pair = 0
per = {}
for p in sorted(glob.glob(os.path.join(R, "kamus", "03-arti-dan-bukti", "*.md"))):
    if os.path.basename(p) == "README.md":
        continue
    f = pr = rowsn = 0
    for hdr, rows in tabel(p):
        ino = kolom_no(hdr)
        ik = kolom(hdr, "kata", "frasa", "kalimat")
        ia = kolom(hdr, "arti", "padanan")
        sf, sp = collections.Counter(), set()
        for cells, _ in rows:
            rowsn += 1
            rid = tuple(x for j, x in enumerate(cells) if j != ino)
            if sf[rid] > 0:
                f += 1
            sf[rid] += 1
            if ik is not None and ia is not None and ik < len(cells) and ia < len(cells):
                k = (nkey(cells[ik]), nkey(cells[ia]))
                if k in sp:
                    pr += 1
                sp.add(k)
    if f or pr:
        per[os.path.basename(p)] = (rowsn, f, pr)
    tot += rowsn
    identik += f
    nk_pair += pr
catat("03-md padanan+frasa", "baris identik per tabel", baris=tot, dup=identik,
      rujukan_dup_nkey_kata_arti=nk_pair, rincian=per)

# ---------------- 03b mesin jsonl ----------------
tot = dalam = 0
nk_pair = 0
gl = collections.defaultdict(list)
for p in sorted(glob.glob(os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin", "*.jsonl"))):
    lines = [l.rstrip("\n") for l in io.open(p, encoding="utf-8", errors="ignore") if l.strip()]
    tot += len(lines)
    dalam += sum(v - 1 for v in collections.Counter(lines).values() if v > 1)
    kp = collections.Counter()
    for l in lines:
        try:
            r = json.loads(l)
        except Exception:
            continue
        kp[(nkey(r.get("kata", "")), nkey(r.get("arti", "")))] += 1
    nk_pair += sum(v - 1 for v in kp.values() if v > 1)
    gl[re.sub(r"-\d+\.jsonl$", "", os.path.basename(p))].append(p)
lintas = 0
for g, fs in gl.items():
    if len(fs) < 2:
        continue
    c = collections.Counter()
    for f in fs:
        for l in io.open(f, encoding="utf-8", errors="ignore"):
            if l.strip():
                c[l.rstrip("\n")] += 1
    lintas += sum(v - 1 for v in c.values() if v > 1)
catat("03-mesin/*.jsonl", "rekaman identik [dalam file + lintas-file/keluarga]",
      baris=tot, dup=dalam + lintas, dup_dalam_file=dalam,
      dup_lintas_file_keluarga=lintas,
      rujukan_dup_nkey_kata_arti=nk_pair)

# ---------------- 04a label ----------------
tot = dup_norm = 0
nk = 0
per = {}
for p in sorted(glob.glob(os.path.join(R, "kamus", "04-tata-bahasa", "label-*.json"))):
    try:
        d = json.load(io.open(p, encoding="utf-8"))
    except Exception:
        continue
    for k, v in d.items():
        if not isinstance(v, list):
            continue
        c = collections.Counter(norm(x) for x in v)
        a = sum(x - 1 for x in c.values() if x > 1)
        c2 = collections.Counter(nkey(x) for x in v)
        b = sum(x - 1 for x in c2.values() if x > 1)
        if a:
            per["%s:%s" % (os.path.basename(p), k)] = (len(v), a, b)
        tot += len(v)
        dup_norm += a
        nk += b
catat("04-label-*.json", "kunci engine norm() per daftar", baris=tot, dup=dup_norm,
      rujukan_dup_nkey=nk, rincian=per)

# ---------------- 04b dokumen md ----------------
tot = identik = nk = 0
per = {}
for p in sorted(glob.glob(os.path.join(R, "kamus", "04-tata-bahasa", "*.md"))):
    if os.path.basename(p) == "README.md":
        continue
    f = kk = rowsn = 0
    for hdr, rows in tabel(p):
        ino = kolom_no(hdr)
        ik = kolom(hdr, "kata", "frasa", "kalimat")
        sf, sk = collections.Counter(), set()
        for cells, _ in rows:
            rowsn += 1
            rid = tuple(x for j, x in enumerate(cells) if j != ino)
            if sf[rid] > 0:
                f += 1
            sf[rid] += 1
            if ik is not None and ik < len(cells):
                k = nkey(cells[ik])
                if k in sk:
                    kk += 1
                sk.add(k)
    if f or kk:
        per[os.path.basename(p)] = (rowsn, f, kk)
    tot += rowsn
    identik += f
    nk += kk
catat("04-dokumen md", "baris identik per tabel", baris=tot, dup=identik,
      rujukan_dup_nkey_kata=nk, rincian=per)

# ---------------- 05 / 06 ----------------
for lapisan, pat in (("05-perluasan-frekuensi", "kamus/05-perluasan-frekuensi/inventaris-*.txt"),
                     ("06-kelancaran", "kamus/06-kelancaran/kosakata-01-*.txt")):
    tot = dup = 0
    for p in sorted(glob.glob(os.path.join(R, pat))):
        seen = set()
        for l in io.open(p, encoding="utf-8", errors="ignore"):
            if not l.strip():
                continue
            tot += 1
            k = nkey(l.rstrip("\n").rpartition("\t")[0])
            if k in seen:
                dup += 1
            seen.add(k)
    catat(lapisan, "nkey per file", baris=tot, dup=dup)

# ---------------- 07 ----------------
tot = dup = 0
for n in NAMA:
    seen = set()
    for f in sorted(glob.glob(os.path.join(R, "kamus", "07-terverifikasi", "%s-*.md" % n))):
        for l in io.open(f, encoding="utf-8", errors="ignore"):
            m = re.match(r"^\| \d+ \| ([^|]+) \|", l)
            if m:
                tot += 1
                k = nkey(m.group(1))
                if k in seen:
                    dup += 1
                seen.add(k)
catat("07-terverifikasi", "nkey per bahasa [makna tunggal]", baris=tot, dup=dup)

# ---------------- laporan ----------------
print("%-24s %10s %9s  %s" % ("LAPISAN", "BARIS", "DUPLIKAT", "KUNCI"))
for l, ket, kw in lap:
    print("%-24s %10d %9d  %s" % (l, kw.get("baris", 0), kw.get("dup", 0), ket))
    for k, v in kw.items():
        if k in ("baris", "dup"):
            continue
        if k == "rincian":
            print("%-24s   rincian: %s" % ("", v))
        else:
            print("%-24s   %s = %s" % ("", k, v))
print("\nTOTAL DUPLIKAT (kunci utama): %d" % sum(kw.get("dup", 0) for _, _, kw in lap))
