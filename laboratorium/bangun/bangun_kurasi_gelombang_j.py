# -*- coding: utf-8 -*-
"""GELOMBANG J — kurasi entri ber-GLOSA ke 07-terverifikasi [idempoten].

Sumber [hanya 10 bahasa: th tl km en ru zh my vi ms lo]:
  1. kamus/03-arti-dan-bukti/mesin/padanan-kandidat-*.jsonl — kolom `glosa`.
  2. hasil/review-pengetahuan/<kode>.txt — kolom `glosa=` [BUKAN kolom kand].
  3. scratch/pool_draft.json — kurasi-A sisa gelombang I.

Aturan operator TETAP:
  - Arti = GLOSA, bukan kolom kand.
  - Makna TUNGGAL: glosa >1 butir atau mengandung ";" -> skip.
  - Infleksi -> skip [glosa pola "past tense of ...", "plural of ...", dst;
    kata berpenanda morfem [~()] atau awalan "-" -> skip].
  - Ragu -> skip [verifikasi == "SALAH-JANGAN-PROMOSI"; posisi di _rej.json].
  - rom = romanisasi_baris [mesin]; frek = inventaris 05 [999999 bila tak ada].
  - Cap 49.999 baris/file; idempoten: nkey sudah ada di 07 -> dilewati.

Keluar: baris `| № | Kata | Romanisasi | Arti | Frek |` ke
kamus/07-terverifikasi/<nama>-<bagian>.md, ringkasan +N per bahasa ke stdout
dan scratch/gelombang_j_counts.json.
Dipakai: python laboratorium/bangun/bangun_kurasi_gelombang_j.py
"""
import io, json, os, re, sys, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
SCRATCH = "C:/Users/STAR Corps/AppData/Local/hermes/profiles/joko/cache/scratch"
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

CAP = 49999
KODE2NAMA = {"en": "english", "km": "khmer", "lo": "lao", "ms": "malay",
             "my": "burmese", "ru": "russian", "th": "thai", "tl": "tagalog",
             "vi": "vietnamese", "zh": "chinese"}
NAMA2KODE = {v: k for k, v in KODE2NAMA.items()}
KODE_BOLEH = set(KODE2NAMA)
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
BARIS_REVIEW = re.compile(r"^\s*(\d+)\.\s*([^|]+?)\s*\|")
GLOSA_REVIEW = re.compile(r"\|\s*glosa=(.*)$")
# infleksi: "past tense of make", "plural of cat", "form of ...", dst
INFL = re.compile(
    r"(?:\b(?:past|present|future|simple|singular|plural|feminine|masculine|neuter"
    r"|genitive|dative|accusative|nominative|vocative|instrumental|locative|ablative"
    r"|imperative|subjunctive|conditional|infinitive|gerund|participle|comparative"
    r"|superlative|transliteration|romanization|imperfect|perfect|supine|archaic"
    r"|obsolete|alternative|misspelling|definite|indefinite|form|inflection"
    r"|declension|conjugation)\b[^;]{0,60}\bof\b)"
    r"|(?:^(?:form|inflection|declension|conjugation|plural|singular|past|present"
    r"|gerund|participle|transliteration)\b)", re.I)


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def bersih(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", " ").replace("\u200b", "")).strip()


def layak(kata, arti):
    """Aturan operator: makna tunggal + infleksi + bentuk kata."""
    kata, arti = bersih(kata), bersih(arti)
    if not kata or not arti:
        return None
    if ";" in arti:
        return None
    if INFL.search(arti):
        return None
    if re.search(r"[~()]", kata) or kata.startswith("-"):
        return None
    if not re.search(r"[^\W\d_]", kata, re.UNICODE):
        return None
    return kata, arti


# ---------- kumpulkan kandidat: [kode] -> [(kata, arti, blok, posisi)] ----------
kandidat = {}

# 1) padanan-kandidat-*.jsonl [glosa field]
d = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
for fn in sorted(os.listdir(d)):
    m = re.fullmatch(r"padanan-kandidat-([a-z]+)-\d+\.jsonl", fn)
    if not m or m.group(1) not in NAMA2KODE:
        continue
    kode = NAMA2KODE[m.group(1)]
    for ln in io.open(os.path.join(d, fn), encoding="utf-8", errors="ignore"):
        ln = ln.strip()
        if not ln:
            continue
        try:
            e = json.loads(ln)
        except Exception:
            continue
        if e.get("verifikasi") == "SALAH-JANGAN-PROMOSI":
            continue
        g = e.get("glosa")
        if not (isinstance(g, list) and len(g) == 1):
            continue  # multi-sense -> skip
        pas = layak(e.get("kata", ""), g[0])
        if pas:
            kandidat.setdefault(kode, []).append((pas[0], pas[1], "padanan", fn))

# 2) hasil/review-pengetahuan/<kode>.txt [glosa= saja, kand DILARANG]
for fn in sorted(os.listdir(os.path.join(R, "hasil", "review-pengetahuan"))):
    m = re.fullmatch(r"([a-z]{2})\.txt", fn)
    if not m or m.group(1) not in KODE_BOLEH:
        continue
    kode = m.group(1)
    for ln in io.open(os.path.join(R, "hasil", "review-pengetahuan", fn),
                      encoding="utf-8", errors="ignore"):
        mk = BARIS_REVIEW.match(ln)
        mg = GLOSA_REVIEW.search(ln)
        if not (mk and mg):
            continue
        pas = layak(mk.group(2), mg.group(1).replace(";;", ";"))
        if ";" in mg.group(1):
            continue  # multi-sense " ;; " -> skip
        if pas:
            kandidat.setdefault(kode, []).append(
                (pas[0], pas[1], "review", int(mk.group(1))))

# 3) pool_draft.json sisa kurasi-A
pool = json.load(io.open(os.path.join(SCRATCH, "pool_draft.json"), encoding="utf-8"))
for kode, items in pool.items():
    if kode not in KODE_BOLEH:
        continue
    for i, e in enumerate(items):
        pas = layak(e.get("kata", ""), e.get("arti", ""))
        if pas:
            kandidat.setdefault(kode, []).append((pas[0], pas[1], "pool", i))

# 4) _rej.json -> posisi ragu dibuang
rej = json.load(io.open(os.path.join(SCRATCH, "_rej.json"), encoding="utf-8"))
ban_pool, ban_review = {}, {}
for key, idxs in rej.items():
    kode = key.rsplit("_", 1)[1] if "_" in key else None
    if kode not in KODE_BOLEH:
        continue
    n = len(pool.get(kode, []))
    ban_pool.setdefault(kode, set()).update(i for i in idxs if i < n)
    ban_review.setdefault(kode, set()).update(i for i in idxs if 1 <= i <= 300)

# ---------- tulis ke 07 ----------
d7 = os.path.join(R, "kamus", "07-terverifikasi")
total_baru, contoh, rekap = 0, [], {}
for kode in sorted(kandidat):
    nama = KODE2NAMA[kode]
    frek = {}
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    if os.path.exists(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            if not ln.strip():
                continue
            w, _, fr = ln.rstrip("\n").rpartition("\t")
            if w and fr.isdigit():
                frek[nkey(w)] = int(fr)
    ada = set()
    bagian = []
    for f in sorted(os.listdir(d7)):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m:
            bagian.append(int(m.group(1)))
            for ln in io.open(os.path.join(d7, f), encoding="utf-8", errors="ignore"):
                mm = ROW07.match(ln.rstrip("\n"))
                if mm:
                    ada.add(nkey(mm.group(1)))
    tolak_ragu = 0
    baru, terlihat = [], set()
    for w, a, blok, pos in kandidat[kode]:
        if blok == "pool" and pos in ban_pool.get(kode, ()):
            tolak_ragu += 1
            continue
        if blok == "review" and pos in ban_review.get(kode, ()):
            tolak_ragu += 1
            continue
        k = nkey(w)
        if not k or k in ada or k in terlihat:
            continue
        terlihat.add(k)
        rom = bersih(romanisasi_baris(w, kode)) or w
        baru.append((w, rom, a, frek.get(k, 999999)))
    if not baru:
        print("%-9s : 0 baris baru [ragu %d · sudah ada/skip %d]"
              % (nama, tolak_ragu, len(kandidat[kode]) - tolak_ragu))
        rekap[nama] = 0
        continue
    tujuan = bagian[-1] if bagian else 1
    dst = os.path.join(d7, "%s-%d.md" % (nama, tujuan))
    isi = io.open(dst, encoding="utf-8", errors="ignore").read() if os.path.exists(dst) else ""
    no = max([int(x.group(1)) for x in re.finditer(r"^\| (\d+) \|", isi, re.M)] or [0])
    baris_file = len(re.findall(r"^\| \d+ \|", isi, re.M))
    out = []
    for w, rom, a, fr in baru:
        if baris_file >= CAP:
            tujuan += 1
            dst = os.path.join(d7, "%s-%d.md" % (nama, tujuan))
            isi, no, baris_file = "", 0, 0
        no += 1
        baris_file += 1
        out.append((dst, "| %d | %s | %s | %s | %d |" % (no, w, rom, a, fr)))
    per_dst = {}
    for dst, baris in out:
        per_dst.setdefault(dst, []).append(baris)
    for dst, baris in per_dst.items():
        with io.open(dst, "a", encoding="utf-8", newline="\n") as fh:
            if os.path.getsize(dst) and io.open(dst, "rb").read()[-1:] != b"\n":
                fh.write("\n")
            fh.write("\n".join(baris) + "\n")
    total_baru += len(baru)
    rekap[nama] = len(baru)
    if len(contoh) < 3:
        contoh.extend(out[i][1] for i in range(min(3 - len(contoh), len(out))))
    print("%-9s : +%d baris baru [ragu %d · sudah ada/skip %d] -> %s"
          % (nama, len(baru), tolak_ragu,
             len(kandidat[kode]) - len(baru) - tolak_ragu,
             os.path.basename(out[-1][0])))
print("TOTAL BARU: %d baris" % total_baru)
for c in contoh:
    print("CONTOH %s" % c)
json.dump({"total": total_baru, "per_bahasa": rekap, "contoh": contoh},
          io.open(os.path.join(SCRATCH, "gelombang_j_counts.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
