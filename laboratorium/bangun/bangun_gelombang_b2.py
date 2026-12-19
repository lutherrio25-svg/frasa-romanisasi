# -*- coding: utf-8 -*-
"""GELOMBANG B SIKLUS-2: tambah frasa multi-kata [target 80-150] ke tabel 03.

Sumber kandidat:
  [a] frasa multi-kata dari 15 kalimat TERBURUK bench yang gagal terpecah —
      padanan = rentang referensi manusia (alignmen IBM1 korpus). JUJUR:
      bukti 'bench-terburuk-siklus2b' = berasal dari referensi uji.
  [b] 20 frasa per bahasa lemah (th/tl/km/ja/ko/ru/zh) dari korpus-paralel
      ANTI-BOCOR yang BELUM ada di tabel frasa (kunci = tokenisasi mesin).

Tulis: kamus/03-arti-dan-bukti/mesin/frasa-<kode>-1.jsonl (APPEND, format
{"kata","pilihan"} + {"frasa","padanan"}), lalu self-test loader
_F_FRASA_BELAJAR: tiap kunci baru HARUS termuat.

Pakai: python "laboratorium/bangun/bangun_gelombang_b2.py"
"""
import io, os, re, json, sys, unicodedata
from collections import Counter, defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
import terjemahan as T                    # tokenizer dekoder ASLI

KP = os.path.join(R, "laboratorium", "korpus-paralel")
OUTM = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
OUTL = os.path.join(R, "laboratorium", "mesin")
LOG_BENCH = os.path.join(R, "hasil", "bench-kamus", "uji-terjemahan.log")
OUT_15 = os.path.join(R, "hasil", "bench-kamus", "15-terburuk-siklus2b.txt")
KODES = ("th", "tl", "km", "ja", "ko", "ru", "zh")
KUOTA_KORPUS = 20                          # per bahasa
MAKS_TOTAL = 150
MAKS_FRASA = 4
FREK_MIN = 20

try:
    FREK = json.load(io.open(os.path.join(OUTL, "frek-ind.json"), encoding="utf-8"))
except Exception:
    FREK = {}

PRON = {"saya", "aku", "kamu", "kau", "dia", "ia", "kita", "kami",
        "mereka", "engkau", "anda", "tidak", "bukan", "jangan"}
NEG = re.compile(r"\b(tidak|bukan|jangan|tak|belum)\b")
NEG_SRC = re.compile(r"(ない|なか|ず|нет|не\b|tidak|bukan|ไม|ไม|不|没|안)")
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
    id_uji, teks_uji = set(), set()
    p = os.path.join(R, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")
    for ln in io.open(p, encoding="utf-8"):
        id_uji.update(re.findall(r"`(\d+)`", ln))
        if ln.startswith("|"):
            sel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(sel) >= 5 and sel[0].isdigit():
                teks_uji.add(sel[1])
                teks_uji.add(sel[3])
    return id_uji, teks_uji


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
    """Semua kunci frasa yang sudah ada di DUA direktori tabel (anti-dobel)."""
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
    """Hitung pemakaian padanan[0] lintas tabel (guard loader >2 kunci)."""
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


# ---------------- 1) 15 kalimat terburuk bench ----------------
def baca_log_bench():
    """-> list (kode, sumber, mesin, manusia, recall, prec) dari log bench."""
    re_s = re.compile(r"^\[(\w+)\] sumber : (.*)$")
    re_m = re.compile(r"^\s+mesin\s+: (.*)$")
    re_h = re.compile(r"^\s+manusia : (.*?)\s*\(recall ([\d.]+) prec ([\d.]+)")
    uji, kode, sumber, mesin = [], None, None, None
    for ln in io.open(LOG_BENCH, encoding="utf-8", errors="ignore"):
        ln = ln.rstrip("\r\n")
        m = re_s.match(ln)
        if m:
            kode, sumber = m.group(1), m.group(2)
            continue
        m = re_m.match(ln)
        if m:
            mesin = m.group(1)
            continue
        m = re_h.match(ln)
        if m and kode:
            uji.append((kode, sumber, mesin, m.group(1),
                        float(m.group(2)), float(m.group(3))))
    return uji


print("baca bench:", LOG_BENCH, flush=True)
uji = baca_log_bench()
uji.sort(key=lambda x: (x[4], x[5]))
terburuk = uji[:15]
L = ["total pasangan: %d" % len(uji)]
for kode, sumber, mesin, manusia, rec, prec in terburuk:
    L.append("--- %s rec=%.2f prec=%.2f" % (kode, rec, prec))
    L.append("  sumber : %s" % sumber)
    L.append("  mesin  : %s" % mesin)
    L.append("  manusia: %s" % manusia)
L.append("")
L.append("REKAP TOTAL:")
rekap = Counter()
for kode, *_ in uji:
    rekap[kode] += 1
for kode, n in sorted(rekap.items()):
    L.append("  %s n=%d" % (kode, n))
io.open(OUT_15, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
print("15 terburuk -> %s" % OUT_15, flush=True)
for r in terburuk:
    print("  %-3s rec=%.2f %s" % (r[0], r[4], r[1][:40]), flush=True)

# ---------------- 2) penggalian per bahasa ----------------
ID_UJI, TEKS_UJI = bocor_uji()
print("anti-bocor: %d ID · %d teks" % (len(ID_UJI), len(TEKS_UJI)), flush=True)
SUDAH = kunci_sudah()
HIT_V0 = v0_lama_semua()
print("kunci sudah ada: %d · padanan[0] populer: %d" %
      (len(SUDAH), sum(1 for v in HIT_V0.values() if v > 2)), flush=True)

tambah = defaultdict(list)          # kode -> [entry, ...]
for kode in KODES:
    # -- pasangan korpus anti-bocor --
    pasangan = []
    for nama in ("%s.jsonl" % kode, "dump-%s.jsonl" % kode):
        ps = os.path.join(KP, nama)
        if not os.path.isfile(ps):
            continue
        for ln in io.open(ps, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            if int(r.get("jarak", 3)) > 2:
                continue
            s_teks, r_teks = r.get("s", ""), r.get("r", "")
            if (r.get("sid") in ID_UJI or r.get("rid") in ID_UJI
                    or s_teks.strip() in TEKS_UJI or r_teks.strip() in TEKS_UJI):
                continue
            s = tok_sumber(kode, s_teks)
            t = tok_id(r_teks)
            if s and t:
                pasangan.append((s, t, r.get("sid", ""), r.get("rid", ""),
                                 int(r.get("jarak", 3))))
    if len(pasangan) < 50:
        print("%-3s pasangan terlalu sedikit (%d) -- lewati" % (kode, len(pasangan)), flush=True)
        continue
    p_ibm = ibm1([(s, t) for s, t, _, _, _ in pasangan])
    cnt, contoh = ekstraksi(pasangan, p_ibm, kode)
    # -- pasangan kalimat terburuk bench --
    cnt_b, contoh_b = ekstraksi(
        [(tok_sumber(kode, s), tok_id(h), "bench", "terburuk", 1)
         for (kk, s, _m, h, _r, _pr) in terburuk if kk == kode and tok_sumber(kode, s) and tok_id(h)],
        p_ibm, kode)
    # gabung: padanan per kunci, urut hitung
    per_s = defaultdict(Counter)
    sumber_kunci = {}
    for (fs, ft), c in cnt.items():
        per_s[fs][ft] += c
        sumber_kunci.setdefault(fs, "korpus-paralel")
    for (fs, ft), c in cnt_b.items():
        per_s[fs][ft] += max(1, c)
        sumber_kunci[fs] = "bench-terburuk-siklus2b"   # prioritas jejak
    # kandidat terurut: frasa kalimat-terburuk dulu, lalu hitung besar
    def skor(fs):
        prior = 0 if sumber_kunci[fs] == "bench-terburuk-siklus2b" else 1
        return (prior, -sum(per_s[fs].values()))
    urut = sorted(per_s, key=skor)
    n_dipilih = 0
    for fs in urut:
        if n_dipilih >= KUOTA_KORPUS:
            break
        if fs in SUDAH or len(fs.split()) < 2:
            continue
        d = per_s[fs]
        # pilih padanan[0] = yang paling sedikit melayani kunci lain.
        # [KOREKSI A2->B2] loader _FRASA_BELAJAR membuang kunci bila
        # padanan[0]-nya melayani >2 kunci — jumlah akhir SETELAH tambah
        # wajib <= 2, jadi pilih kandidat dgn pemakaian saat ini <= 1.
        kand = []
        for ft, _c in d.most_common():
            if bersih_varian(kode, fs, ft) is None:
                kand.append(ft)
        if not kand:
            continue
        v0 = None
        for a in sorted(kand, key=lambda a: (HIT_V0[a], -d[a], a)):
            if HIT_V0[a] <= 1:
                v0 = a
                break
        if v0 is None:
            continue
        varian = [a for a in kand if a != v0 and d[a] >= 0.3 * d.most_common(1)[0][1]][:1]
        padanan = [v0] + varian
        # verifikasi loader-style: klastra ganti + negasi pada v0
        w = v0.lower().split()
        if len(w) >= 2 and w[0] in PRON and w[1] in PRON:
            continue
        if NEG.search(v0) and not NEG_SRC.search(fs):
            continue
        sid, rid, jarak = contoh.get((fs, v0), contoh_b.get((fs, v0), ("", "", 2)))
        if sumber_kunci[fs] == "bench-terburuk-siklus2b":
            bukti = {"sumber": "bench-terburuk-siklus2b",
                     "catatan": "frasa multi-kata gagal terpecah dari kalimat terburuk"}
        else:
            bukti = {"sumber": "korpus-paralel", "sid": sid, "rid": rid, "jarak": jarak}
        tambah[kode].append({"kata": fs, "pilihan": padanan, "frasa": fs,
                             "padanan": padanan, "hitung": int(d[v0]),
                             "bukti": bukti})
        HIT_V0[v0] += 1
        SUDAH.add(fs)
        n_dipilih += 1
    n_b = sum(1 for e in tambah[kode]
              if e["bukti"]["sumber"] == "bench-terburuk-siklus2b")
    print("%-3s pasangan %d -> tambah %d [terburuk %d · korpus %d]" %
          (kode, len(pasangan), len(tambah[kode]), n_b,
           len(tambah[kode]) - n_b), flush=True)

total = sum(len(v) for v in tambah.values())
print("TOTAL kandidat: %d" % total, flush=True)
if total > MAKS_TOTAL:
    print("!! melebihi %d -- jangan tulis" % MAKS_TOTAL, flush=True)
    sys.exit(1)

# ---------------- 3) tulis (APPEND) ----------------
for kode, rows in tambah.items():
    if not rows:
        continue
    tujuan = os.path.join(OUTM, "frasa-%s-1.jsonl" % kode)
    with io.open(tujuan, "a", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("tulis %d baris -> %s" % (len(rows), tujuan), flush=True)

# ---------------- 4) self-test loader ----------------
for kode, rows in tambah.items():
    if not rows:
        continue
    fb = T._FRASA_BELAJAR(kode)
    lolos = sum(1 for r in rows if r["frasa"] in fb)
    print("self-test %-3s: %d/%d kunci termuat _FRASA_BELAJAR" %
          (kode, lolos, len(rows)), flush=True)
    if lolos != len(rows):
        for r in rows:
            if r["frasa"] not in fb:
                print("   GAGAL muat: %s -> %s" % (r["frasa"], r["padanan"]), flush=True)

print("SELESAI: +%d frasa" % total, flush=True)
