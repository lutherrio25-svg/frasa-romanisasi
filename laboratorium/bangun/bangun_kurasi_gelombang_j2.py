# -*- coding: utf-8 -*-
"""GELOMBANG J-2 — kurasi ber-glosa TERSARING KETAT ke 07-terverifikasi [idempoten].

Pengganti gelombang J [revert dd93851: junk 13-17%]. SARINGAN PRA-KETAT wajib
jalan SEBELUM baris ditulis — SKIP bila:
  (a) glosa memuat meta/varian/infleksi ["spelling of" / "abbreviation of" /
      "synonym of" / "variant of" / "past tense of" / "plural of" / "form of" dst]
  (b) Kata = proper noun / akronim / penanda tempat ["Point Fortin",
      "Wurtsboro", "vestry clerk"] — kata multi-kata harus unit umum
      ["gratis", "blood pressure"]
  (c) glosa > 6 kata [trivia]
  (d) glosa memuat huruf kapital nama orang/tempat tanpa fungsi
  (e) frek 999999 = tak berfrekensi
  (f) ragu = SKIP [verifikasi SALAH-JANGAN-PROMOSI + _rej.json]
Kualitas > kuantitas MUTLAK · target ±10-30rb entri bersih.

Sumber [hanya 10 bahasa: th tl km en ru zh my vi ms lo]:
  1. kamus/03-arti-dan-bukti/mesin/padanan-kandidat-*.jsonl — kolom `glosa`.
  2. hasil/review-pengetahuan/<kode>.txt — kolom `glosa=` [BUKAN kolom kand].

Aturan lama TETAP: Arti = GLOSA · makna tunggal [glosa `;` / multi-butir = skip] ·
kata berpenanda morfem [~()] / awalan "-" = skip · rom = romanisasi_baris ·
frek = inventaris 05 · cap 49.999 baris/file · nkey sudah ada di 07 -> dilewati.

Keluar: baris `| № | Kata | Romanisasi | Arti | Frek |` ke
kamus/07-terverifikasi/<nama>-<bagian>.md · rekap +N & skip per aturan ke stdout
dan scratch/gelombang_j2_counts.json.
Dipakai: python "laboratorium/bangun/bangun_kurasi_gelombang_j2.py" [--kering]
"""
import io, json, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRATCH = "C:/Users/STAR Corps/AppData/Local/hermes/profiles/joko/cache/scratch"
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
CAP = 49999
KODE2NAMA = {"en": "english", "km": "khmer", "lo": "lao", "ms": "malay",
             "my": "burmese", "ru": "russian", "th": "thai", "tl": "tagalog",
             "vi": "vietnamese", "zh": "chinese"}
NAMA2KODE = {v: k for k, v in KODE2NAMA.items()}
KODE_BOLEH = set(KODE2NAMA)
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
BARIS_REVIEW = re.compile(r"^\s*(\d+)\.\s*([^|]+?)\s*\|")
GLOSA_REVIEW = re.compile(r"\|\s*glosa=(.*)$")

# (a) meta / varian / infleksi — "X of" kelas meta + frasa eksplisit operator
META = re.compile(
    r"(?:\b(?:spelling|abbreviation|abbrev|synonym|variant|past tense|plural"
    r"|singular|feminine|masculine|neuter|genitive|dative|accusative|nominative"
    r"|vocative|instrumental|locative|ablative|imperative|subjunctive|conditional"
    r"|infinitive|gerund|participle|comparative|superlative|transliteration"
    r"|romanization|imperfect|perfect|supine|archaic|obsolete|alternative"
    r"|misspelling|definite|indefinite|form|inflection|declension|conjugation"
    r"|initialism|acronym|clipping|diminutive|augmentative|pejorative"
    r"|hypocoristic|combining|stem|root|suffix|prefix|letter|name|word|phrase"
    r"|counterpart|equivalent|euphemism)\s+of\b)"
    r"|(?:\b(?:short for|stands? for|named after|also called|otherwise called)\b)"
    r"|(?:^(?:form|inflection|declension|conjugation|plural|singular|past"
    r"|present|gerund|participle|transliteration)\b)", re.I)

# (b) penanda tempat/peran di GLOSA + akronim/proper noun di KATA
TEMPAT = re.compile(
    r"\b(?:village|town|city|borough|county|district|parish|municipality"
    r"|commune|hamlet|locality|suburb|ward|prefecture|province|state|region"
    r"|territory|island|isle|river|lake|mountain|mount|cape|peninsula|gulf"
    r"|bay|strait|channel|desert|forest|valley|glacier|waterfall|brook|creek"
    r"|fort|fortress|castle|abbey|monastery|convent|cathedral|church|chapel"
    r"|temple|shrine|palace|manor|hall|tower|bridge|street|road|avenue"
    r"|station|airport|harbor|harbour|port|seaport|park|garden|cemetery"
    r"|market|square|principality|kingdom|empire|republic|colony|settlement"
    r"|township|shire|precinct|canton|arrondissement|oblast|raion|krai|okrug"
    r"|voivodeship|regency|kabupaten|kecamatan|kelurahan|kampung|nagara"
    r"|tambon|muban|muang|srok|barangay|barrio)\s+(?:in|of|on|at|near|off|from)\b",
    re.I)
PERAN = re.compile(
    r"\b(?:officer|official|clerk|magistrate|mayor|sheriff|constable|bailiff"
    r"|steward|warden|beadle|verger|sexton|curate|vicar|rector|bishop"
    r"|archbishop|pope|cardinal|monk|nun|priest|priestess|saint|prophet"
    r"|apostle|king|queen|prince|princess|duke|duchess|earl|baron|baronet"
    r"|emperor|empress|tsar|sultan|shah|pharaoh|god|goddess|deity|hero|titan"
    r"|surname|given name|family name|patronymic|toponym|eponym|namesake"
    r"|inhabitant|citizen|denizen|title of)\b", re.I)
MARKER_KATA = re.compile(
    r"\b(?:vestry|clerk|fort|county|parish|borough|shire|township|hamlet"
    r"|municipality|prefecture|oblast|raion|kabupaten|kecamatan|kelurahan"
    r"|barangay|tambon|srok|muang)\b", re.I)


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def bersih(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", " ").replace("\u200b", "")).strip()


def saring(kata, arti):
    """Saringan pra-ketat. Return (lolos, aturan) — aturan 'a'..'f' bila skip."""
    kata, arti = bersih(kata), bersih(arti)
    if not kata or not arti:
        return False, "-"
    if ";" in arti:        # makna majemuk ["one who abducts; a kidnapper"] -> skip
        return False, "m"
    if re.search(r"[~()]", kata) or kata.startswith("-"):
        return False, "-"
    if not re.search(r"[^\W\d_]", kata, re.UNICODE):
        return False, "-"
    if META.search(arti):                                     # (a) meta/infleksi
        return False, "a"
    if (any(c.isupper() for c in kata)                        # (b) proper/akronim
            or re.search(r"\b[A-Za-z](?:\.[A-Za-z])+\b", kata)
            or MARKER_KATA.search(kata)
            or TEMPAT.search(arti) or PERAN.search(arti)):
        return False, "b"
    if len(arti.split()) > 6:                                 # (c) trivia
        return False, "c"
    sisa = arti.split(None, 1)
    ekor = sisa[1] if len(sisa) > 1 else ""
    if re.search(r"\b[A-Z]", ekor) or re.search(r"\b[A-Z]{2,}\b", arti):
        return False, "d"                                     # (d) kapital nama
    return True, ""


# ---------- kumpulkan kandidat: [kode] -> [(kata, glosa, blok, posisi)] ----------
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
        g = e.get("glosa")
        if not (isinstance(g, list) and len(g) == 1):
            continue  # makna majemuk -> skip [pra-saringan]
        kandidat.setdefault(kode, []).append(
            (e.get("kata", ""), g[0], "padanan", fn,
             e.get("verifikasi") == "SALAH-JANGAN-PROMOSI"))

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
        g = mg.group(1).replace(";;", ";")
        if ";" in g:
            continue  # makna majemuk -> skip [pra-saringan]
        kandidat.setdefault(kode, []).append(
            (mk.group(2), g, "review", int(mk.group(1)), False))

# 3) _rej.json -> posisi ragu dibuang [aturan f]
rej = json.load(io.open(os.path.join(SCRATCH, "_rej.json"), encoding="utf-8"))
ban_review = {}
for key, idxs in rej.items():
    kode = key.rsplit("_", 1)[1] if "_" in key else None
    if kode in KODE_BOLEH:
        ban_review.setdefault(kode, set()).update(i for i in idxs if 1 <= i <= 300)

# ---------- saring + tulis ke 07 ----------
d7 = os.path.join(R, "kamus", "07-terverifikasi")
total_baru, contoh, rekap = 0, [], {}
skip_aturan = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0, "f": 0}
skip_lain = {"multi-makna-;": 0, "morfem-kosong": 0, "duplikat-sumber": 0, "sudah-ada-07": 0}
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
    baru, terlihat = [], set()
    for w, a, blok, pos, ragu in kandidat[kode]:
        if blok == "review" and pos in ban_review.get(kode, ()):
            ragu = True
        if ragu:                                    # (f) ragu
            skip_aturan["f"] += 1
            continue
        k = nkey(bersih(w))
        if not k:
            skip_lain["morfem-kosong"] += 1
            continue
        if k in terlihat:
            skip_lain["duplikat-sumber"] += 1
            continue
        terlihat.add(k)
        lolos, aturan = saring(w, a)
        if not lolos:
            if aturan in skip_aturan:
                skip_aturan[aturan] += 1
            elif aturan == "m":
                skip_lain["multi-makna-;"] += 1
            else:
                skip_lain["morfem-kosong"] += 1
            continue
        fr = frek.get(k, 999999)
        if fr == 999999:                            # (e) tak berfrekensi
            skip_aturan["e"] += 1
            continue
        if k in ada:
            skip_lain["sudah-ada-07"] += 1
            continue
        rom = bersih(romanisasi_baris(bersih(w), kode)) or bersih(w)
        baru.append((bersih(w), rom, bersih(a), fr))
    if not baru:
        print("%-9s : 0 baris baru" % nama)
        rekap[nama] = 0
        continue
    rekap[nama] = len(baru)
    total_baru += len(baru)
    if not KERING:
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
        if len(contoh) < 3:
            contoh.extend(out[i][1] for i in range(min(3 - len(contoh), len(out))))
    else:
        if len(contoh) < 3:
            contoh.extend("| ? | %s | %s | %s | %d |" % (w, rom, a, fr)
                           for w, rom, a, fr in baru[:3 - len(contoh)])
    print("%-9s : +%d baris baru" % (nama, len(baru)))

print("TOTAL BARU: %d baris%s" % (total_baru, " [KERING]" if KERING else ""))
for c in contoh:
    print("CONTOH %s" % c)
print("SKIP per aturan: " + " · ".join("%s=%d" % kv for kv in sorted(skip_aturan.items())))
print("SKIP lain: " + " · ".join("%s=%d" % kv for kv in skip_lain.items()))
json.dump({"total": total_baru, "per_bahasa": rekap, "contoh": contoh,
           "skip_peraturan": skip_aturan, "skip_lain": skip_lain},
          io.open(os.path.join(SCRATCH, "gelombang_j2_counts.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
