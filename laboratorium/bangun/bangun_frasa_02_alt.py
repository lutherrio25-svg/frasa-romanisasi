# -*- coding: utf-8 -*-
"""FRASA 02/ALT — tabel frasa 2-4 gram utk bahasa lemah ja/km/lo/my.

Sumber = kalimat BARU lapisan 02 [ja +26.665 · km 20.102 · lo 20.088 ·
my 20.092 · ALT sid] dgn sisi Indonesia:
  * km/lo/my : pasangan ALT [sid ALT:SNT..] di laboratorium/korpus-paralel
               {km,lo,my}.jsonl — pivot Indonesia = data_id ALT, sudah selaras
               saat panen_kering [02/ALT].
  * ja       : ALT-Parallel-Corpus-20191206.zip [data_ja.txt x data_id.txt,
               kunci SNT identik] + sisa korpus-paralel/ja.jsonl. [02 ja
               +26.665 = contoh JMdict ja<->en TANPA sisi Indonesia — glosa en
               tak bisa jadi padanan id, jadi dipakai ALT ja<->id sbg sumber
               paralel jujur utk ja.]
Builder = adaptasi bangun_gelombang_b2.py + bangun_pfrasa_ibm1.py:
IBM Model 1 EM -> Viterbi per kata -> ekstraksi frasa 2-4 gram konsisten.
Kunci = tokenisasi mesin [tok_sumber + T._kunci] · padanan <=2 per kunci.
Filter anti-bocor [ID+teks padanan-kalimat-tatoeba.md, termasuk baris
'Pasangan korpus-paralel' = ground-truth bench 12 bhs] + filter anti-artefak
loader [klaster ganti, polaritas negasi, verba-bocor, frek-ind, padanan[0]
melayani >2 kunci = buang]. Tulis APPEND
kamus/03-arti-dan-bukti/mesin/frasa-<kode>-1.jsonl + self-test
_FRASA_BELAJAR: semua kunci baru WAJIB termuat.
Pakai: python "laboratorium/bangun/bangun_frasa_02_alt.py"
"""
import io, os, re, json, sys, zipfile, unicodedata
from collections import Counter, defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
import terjemahan as T                    # tokenizer dekoder ASLI

KP = os.path.join(R, "laboratorium", "korpus-paralel")
SUMALT = os.path.join(R, "laboratorium", "sumber", "alt",
                      "ALT-Parallel-Corpus-20191206.zip")
OUTM = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
OUTL = os.path.join(R, "laboratorium", "mesin")
KODES = ("ja", "km", "lo", "my")
KUOTA = 300                                # target +150-300 per bahasa
MAKS_FRASA = 4
MAKS_PADANAN = 2                           # padanan <=2 per kunci
FREK_MIN = 20
MIN_HIT = 2                                # frek minimum pasangan frasa

try:
    FREK = json.load(io.open(os.path.join(OUTL, "frek-ind.json"), encoding="utf-8"))
except Exception:
    FREK = {}

PRON = {"saya", "aku", "kamu", "kau", "dia", "ia", "kita", "kami",
        "mereka", "engkau", "anda", "tidak", "bukan", "jangan"}
NEG = re.compile(r"\b(tidak|bukan|jangan|tak|belum)\b")
NEG_SRC = re.compile(r"(ない|なか|ず|нет|не\b|tidak|bukan|ไม|不|没|안)")
VERBA_ID = getattr(T, "VERBA_ID", set())
_sumber_tanpa_verba = getattr(T, "_sumber_tanpa_verba", None)
KATA_OK = re.compile(r"[^\W\d_]", re.UNICODE)


def nkey(w):
    w = unicodedata.normalize("NFC", w.strip().lower())
    return re.sub(r"\s+", " ", w)


def _kunci(kode, w):
    return T._kunci(kode, w)


def tok_sumber(kode, teks):
    """Tokenisasi sumber = PERSIS jalur terjemahan."""
    if kode == "ko":
        r = T._ko_baca(teks)
        if r:
            toks, gols, lemmas = r
            toks, gols, lemmas = T._gabung_bank(kode, toks, gols, lemmas)
            toks, gols, lemmas, _ = T._gabung_berpasangan(
                kode, toks, gols, lemmas, [None] * len(toks))
            return toks
    elif kode == "ja":
        r = T._ja_baca(teks)
        if r:
            toks, gols, lemmas, kana2 = r
            toks, gols, lemmas = T._gabung_bank(kode, toks, gols, lemmas)
            toks, gols, lemmas, _ = T._gabung_berpasangan(
                kode, toks, gols, lemmas, kana2)
            return toks
    elif kode == "ru":
        r = T._ru_baca(teks)
        if r:
            toks, gols, lemmas = r
            toks, gols, lemmas = T._gabung_bank(kode, toks, gols, lemmas)
            toks, gols, lemmas, _ = T._gabung_berpasangan(
                kode, toks, gols, lemmas, [None] * len(toks))
            return toks
    toks = T.tokenisasi(kode, teks)
    if kode in ("ja", "zh", "ko"):
        toks = T._gabung_kata(kode, toks)
    return toks


def tok_id(teks):
    return [w.lower() for w in re.findall(r"[^\W\d_]+", teks, flags=re.UNICODE)]


def boleh_frasa(kode, seg):
    return bool(seg) and all(KATA_OK.search(x) for x in seg)


def bocor_uji():
    """Anti-bocor: ID + TEKS ground-truth bench 8 & 12 bhs.
    [DIPERLUAS dari bangun_gelombang_b2.py: baris 'Pasangan korpus-paralel'
    di padanan-kalimat-tatoeba.md = ground-truth km/lo/my/tet bench --semua,
    ikut dikumpulkan teksnya.]"""
    id_uji, teks_uji = set(), set()
    nama = {"Thai", "Japanese", "Chinese", "Korean", "Vietnamese", "Tagalog",
            "Malay", "Russian", "Khmer", "Lao", "Burmese", "Tetum",
            "Indonesian", "English"}
    p = os.path.join(R, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")
    for ln in io.open(p, encoding="utf-8"):
        id_uji.update(re.findall(r"`(\d+)`", ln))
        if ln.startswith("|"):
            sel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(sel) >= 5 and (sel[0].isdigit() or sel[0] in nama):
                for c in (sel[1], sel[3]):
                    if c:
                        teks_uji.add(c)
                        teks_uji.add(nkey(c))
    return id_uji, teks_uji


# ---------------------------------------------------------------- sumber
def muat_alt_zip():
    """ALT zip: data_ja.txt x data_id.txt [kunci SNT identik] -> pasangan ja."""
    z = zipfile.ZipFile(SUMALT)

    def baca(n):
        out = []
        for ln in z.read("ALT-Parallel-Corpus-20191206/" + n).decode("utf-8").splitlines():
            if "\t" not in ln:
                continue
            k, v = ln.split("\t", 1)
            k, v = k.strip(), v.strip()
            if k and v:
                out.append((k, v))
        return out

    idn = {}
    for k, v in baca("data_id.txt"):
        idn.setdefault(k, v)
    pas, n_baca, n_pas = [], 0, 0
    for k, s in baca("data_ja.txt"):
        n_baca += 1
        r = idn.get(k)
        if r:
            pas.append((s, r, "ALT:" + k, "ALT:" + k, 1))
            n_pas += 1
    print("   ALT zip ja: %d baris -> %d pasangan ja<->id" % (n_baca, n_pas),
          flush=True)
    return pas


def muat_korpus(kode):
    """korpus-paralel/<kode>.jsonl: ALT [02/ALT] + Tatoeba, sisi r = id."""
    pas = []
    p = os.path.join(KP, "%s.jsonl" % kode)
    if not os.path.isfile(p):
        return pas
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        s_teks, r_teks = r.get("s", ""), r.get("r", "")
        if s_teks and r_teks:
            pas.append((s_teks, r_teks, r.get("sid", ""), r.get("rid", ""),
                        int(r.get("jarak", 3))))
    return pas


# ---------------------------------------------------------------- IBM 1 EM
def ibm1(pasangan, iterasi=4):
    p = defaultdict(Counter)
    for s, t in pasangan:
        for w in set(s):
            for v in set(t):
                p[w][v] += 1.0
    for _ in range(iterasi):
        hit = defaultdict(Counter)
        for s, t in pasangan:
            for w in s:
                z = sum(p[w][v] for v in t) or 1.0
                for v in t:
                    hit[w][v] += p[w][v] / z
        p = defaultdict(Counter)
        for w, d in hit.items():
            z = sum(d.values()) or 1.0
            for v, c in d.items():
                p[w][v] = c / z
    return p


def ekstraksi(pasangan, p, kode):
    """Frasa sumber 2-4 gram -> padanan Indonesia [rentang alignmen kompak]."""
    cnt = Counter()
    contoh = {}
    for s, t, sid, rid, jarak in pasangan:
        n, m = len(s), len(t)
        if n < 2 or n > 60 or m > 60:
            continue
        sel = []
        for j, v in enumerate(t):
            kand = [(p[w][v], i) for i, w in enumerate(s) if p[w][v] > 0]
            sel.append(max(kand)[1] if kand else None)
        for L in range(2, MAKS_FRASA + 1):
            for i0 in range(n - L + 1):
                seg = s[i0:i0 + L]
                if not boleh_frasa(kode, seg):
                    continue
                js = [j for j in range(m)
                      if sel[j] is not None and i0 <= sel[j] < i0 + L]
                if not js:
                    continue
                lo, hi = min(js), max(js)
                if hi - lo + 1 > L + 1:
                    continue
                if any(sel[j] is None or not (i0 <= sel[j] < i0 + L)
                       for j in range(lo, hi + 1)):
                    continue
                f_s = nkey(" ".join(_kunci(kode, x) for x in seg))
                f_t = nkey(" ".join(t[lo:hi + 1]))
                if not f_s or not f_t or f_s == f_t:
                    continue
                if not all(KATA_OK.search(x) for x in t[lo:hi + 1]):
                    continue
                cnt[(f_s, f_t)] += 1
                if (f_s, f_t) not in contoh:
                    contoh[(f_s, f_t)] = (sid, rid, jarak)
    return cnt, contoh


def bersih_varian(kode, fs, a):
    if not a or any(c.isalpha() and not c.isascii() for c in a):
        return "non-ascii"
    w = a.lower().split()
    if len(w) >= 2 and w[0] in PRON and w[1] in PRON:
        return "klaster-ganti"
    if NEG.search(a) and not NEG_SRC.search(fs):
        return "negasi"
    if (any(x in VERBA_ID for x in w) and _sumber_tanpa_verba is not None
            and _sumber_tanpa_verba(kode, fs)):
        return "verba-bocor"
    for kata in w:
        if FREK.get(kata, 0) < FREK_MIN:
            return "frek"
    return None


def kunci_sudah():
    sudah = set()
    for dasar in (OUTL, OUTM):
        if not os.path.isdir(dasar):
            continue
        for f in sorted(os.listdir(dasar)):
            if not re.fullmatch(r"frasa-[a-z]+(-\d+)?\.jsonl", f):
                continue
            for ln in io.open(os.path.join(dasar, f), encoding="utf-8", errors="ignore"):
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                if r.get("frasa"):
                    sudah.add(nkey(r["frasa"]))
    return sudah


def v0_lama_semua():
    mentah = {}
    for dasar in (OUTL, OUTM):
        if not os.path.isdir(dasar):
            continue
        for f in sorted(os.listdir(dasar)):
            if not re.fullmatch(r"frasa-[a-z]+(-\d+)?\.jsonl", f):
                continue
            for ln in io.open(os.path.join(dasar, f), encoding="utf-8", errors="ignore"):
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                k = r.get("frasa")
                v = r.get("padanan") or []
                if k and v:
                    mentah.setdefault(k, v)
    hit = Counter()
    for k, v in mentah.items():
        hit[str(v[0])] += 1
    return hit


# ---------------------------------------------------------------- utama
ID_UJI, TEKS_UJI = bocor_uji()
print("anti-bocor: %d ID · %d teks [termasuk ground-truth 12 bhs]" %
      (len(ID_UJI), len(TEKS_UJI)), flush=True)
SUDAH = kunci_sudah()
HIT_V0 = v0_lama_semua()
print("kunci sudah ada: %d · padanan[0] populer: %d" %
      (len(SUDAH), sum(1 for v in HIT_V0.values() if v > 2)), flush=True)

ALT = muat_alt_zip()
tulis = {}
for kode in KODES:
    mentah = ALT[:] if kode == "ja" else []
    mentah += muat_korpus(kode)
    # dedupe pasangan + anti-bocor [ID & teks, sisi sumber maupun Indonesia]
    pasangan, lihat = [], set()
    n_bocor = 0
    for s_teks, r_teks, sid, rid, jarak in mentah:
        if (sid in ID_UJI or rid in ID_UJI or s_teks.strip() in TEKS_UJI
                or r_teks.strip() in TEKS_UJI or nkey(s_teks) in TEKS_UJI
                or nkey(r_teks) in TEKS_UJI):
            n_bocor += 1
            continue
        s = tok_sumber(kode, s_teks)
        t = tok_id(r_teks)
        if not s or not t:
            continue
        k = (tuple(s), tuple(t))
        if k in lihat:
            continue
        lihat.add(k)
        pasangan.append((s, t, sid, rid, jarak))
    if len(pasangan) < 50:
        print("%-3s pasangan terlalu sedikit (%d) -- lewati" % (kode, len(pasangan)),
              flush=True)
        continue
    print("%-3s pasangan %d [bocor dibuang %d] -- IBM1 EM 4 iterasi ..." %
          (kode, len(pasangan), n_bocor), flush=True)
    p_ibm = ibm1([(s, t) for s, t, _, _, _ in pasangan])
    cnt, contoh = ekstraksi(pasangan, p_ibm, kode)
    per_s = defaultdict(Counter)
    for (fs, ft), c in cnt.items():
        per_s[fs][ft] += c
    # urut kandidat: hitungan besar dulu
    urut = sorted(per_s, key=lambda fs: (-sum(per_s[fs].values()), fs))
    n_dipilih = 0
    rows = []
    for fs in urut:
        if n_dipilih >= KUOTA:
            break
        if fs in SUDAH or len(fs.split()) < 2:
            continue
        d = per_s[fs]
        kand = []
        for ft, _c in d.most_common():
            if bersih_varian(kode, fs, ft) is None:
                kand.append(ft)
        if not kand:
            continue
        v0 = None
        for a in sorted(kand, key=lambda a: (HIT_V0[a], -d[a], a)):
            if HIT_V0[a] <= 1 and d[a] >= MIN_HIT:
                v0 = a
                break
        if v0 is None:
            continue
        varian = [a for a in kand
                  if a != v0 and d[a] >= 0.3 * d.most_common(1)[0][1]][:MAKS_PADANAN - 1]
        padanan = [v0] + varian
        w = v0.lower().split()
        if len(w) >= 2 and w[0] in PRON and w[1] in PRON:
            continue
        if NEG.search(v0) and not NEG_SRC.search(fs):
            continue
        sid, rid, jarak = contoh.get((fs, v0), ("", "", 1))
        rows.append({"kata": fs, "pilihan": padanan, "frasa": fs,
                     "padanan": padanan, "hitung": int(d[v0]),
                     "bukti": {"sumber": "02/ALT korpus-paralel",
                               "sid": sid, "rid": rid, "jarak": jarak}})
        HIT_V0[v0] += 1
        SUDAH.add(fs)
        n_dipilih += 1
    tulis[kode] = rows
    print("%-3s kandidat frasa %d -> tulis %d [target %d]" %
          (kode, len(per_s), len(rows), KUOTA), flush=True)
    # tulis APPEND per bahasa SEGERA [tahan timeout]
    tujuan = os.path.join(OUTM, "frasa-%s-1.jsonl" % kode)
    with io.open(tujuan, "a", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tulis %d baris -> %s" % (len(rows), tujuan), flush=True)

# ---------------------------------------------------------------- self-test
gagal_total = 0
for kode, rows in tulis.items():
    if not rows:
        continue
    fb = T._FRASA_BELAJAR(kode)
    lolos = sum(1 for r in rows if r["frasa"] in fb)
    gagal_total += len(rows) - lolos
    print("self-test %-3s: %d/%d kunci termuat _FRASA_BELAJAR" %
          (kode, lolos, len(rows)), flush=True)
    if lolos != len(rows):
        for r in rows:
            if r["frasa"] not in fb:
                print("   GAGAL muat: %s -> %s" % (r["frasa"], r["padanan"]), flush=True)

total = sum(len(v) for v in tulis.values())
print("SELESAI: +%d frasa [ja %d · km %d · lo %d · my %d] · gagal-muat %d"
      % (total, len(tulis.get("ja", [])), len(tulis.get("km", [])),
         len(tulis.get("lo", [])), len(tulis.get("my", [])), gagal_total),
      flush=True)
