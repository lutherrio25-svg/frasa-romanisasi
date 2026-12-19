# -*- coding: utf-8 -*-
"""IBM MODEL 1 EM + TABEL FRASA 2-4 GRAM + KOLOKASI PMI (WSD) — korpus paralel.

Alat : MURNI PYTHON — fast_align (clab/fast_align) gagal dibangun di Windows
       [pip: tak ada; build MSVC: error C3016 OpenMP di ttables.h, patch size_t
       -> int masih gagal link; g++/mgiza tak tersedia]. Pengganti yang dipakai:
       IBM Model 1 EM 5-10 iterasi dua arah (s<->r) + Viterbi -> INTERSECTION +
       GROW-DIAG sederhana, lalu ekstraksi frasa 2-4 gram.
Sumber : laboratorium/korpus-paralel/<kode>.jsonl + dump-<kode>.jsonl [s,r]
         — total 113.662 pasangan.
Keluar : format loader mesin/terjemahan.py:
         ibm1-<kode>.jsonl              {"kata","pilihan","skor"}  [t(r|s) EM]
         pilihan-statistik-<kode>.jsonl {"kata","pilihan"}         [ranking PMI]
         kolokasi-pmi-<kode>.jsonl      {"kata","pilihan","skor"}  [PMI WSD]
         frasa-<kode>-<N>.jsonl         {"frasa","padanan",
                                        "kata","pilihan"}          [2-4 gram]
Gabung : DEDUPE per kunci — kunci lama MENANG; skor lebih baik hanya menambah
         kandidat di depan (ibm1). Anti-artefak loader [padanan[0] dipakai >2
         kunci = buang] dihitung atas gabungan lama+baru supaya tak ada kunci
         LAMA yang ikut mati.
Pakai : python laboratorium/bangun/bangun_pfrasa_ibm1.py [--iter 5]
        [--bahasa en,ja,...]"""
import io, os, sys, json, math, re, unicodedata
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import tokenisasi

PAR = os.path.join(R, "laboratorium", "korpus-paralel")
OUT = os.path.join(R, "laboratorium", "mesin")
KAMUS3 = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
RE_NONUM = re.compile(r"[^\W\d_]+", flags=re.UNICODE)
MIN_FREK = 3          # frekuensi minimum kandidat
MIN_SKOR = 0.1        # skor minimum kandidat ibm1 [t(r|s)]
MAKS_KAND = 4         # kandidat per kunci
MAKS_FRASA = 3        # padanan per frasa
MIN_FRASA = 3         # frekuensi minimum pasangan frasa
MIN_PMI = 5.0         # ambang PMI kolokasi WSD

a = sys.argv
ITER = int(a[a.index("--iter") + 1]) if "--iter" in a else 5
PILIH = set(a[a.index("--bahasa") + 1].split(",")) if "--bahasa" in a else None


def tok_id(s):
    return [norm(w) for w in RE_NONUM.findall(s)]


def muat_korpus(kode):
    pas = []
    for fn in ("%s.jsonl" % kode, "dump-%s.jsonl" % kode):
        j = os.path.join(PAR, fn)
        if not os.path.exists(j):
            continue
        for ln in io.open(j, encoding="utf-8"):
            ln = ln.strip()
            if not ln:
                continue
            r = json.loads(ln)
            try:
                s = [norm(x) for x in tokenisasi(kode, r["s"])]
            except Exception:
                s = [norm(w) for w in r["s"].split()]
            t = tok_id(r["r"])
            if s and t and len(s) <= 40 and len(t) <= 40:
                pas.append((s, t))
    return pas


# ---------------------------------------------------------------- IBM 1 EM
def _em(pairs):
    """IBM Model 1 EM: hasil t_rs[y][x] = t(y|x) utk pasangan (x-seq, y-seq)."""
    t_rs = defaultdict(lambda: defaultdict(float))
    for s, tt in pairs:
        for y in tt:
            for x in s:
                t_rs[y][x] += 1.0
    for it in range(ITER):
        hit = defaultdict(lambda: defaultdict(float))
        tot = defaultdict(float)
        for s, tt in pairs:
            for y in tt:
                tab = t_rs[y]
                z = 0.0
                for x in s:
                    z += tab.get(x, 0.0)
                if z <= 0:
                    z = 1e-9
                for x in s:
                    c = tab.get(x, 0.0) / z
                    if c:
                        hit[y][x] += c
                        tot[y] += c
        t_rs = defaultdict(lambda: defaultdict(float))
        for y in hit:
            ty = tot[y] or 1.0
            for x in hit[y]:
                t_rs[y][x] = hit[y][x] / ty
        print("      em iterasi %d/%d: %d entri t" % (it + 1, ITER,
              sum(len(v) for v in t_rs.values())), flush=True)
    return t_rs


def align(pas, fwd, rev):
    """Viterbi dua arah -> INTERSECTION -> GROW-DIAG sederhana."""
    L = []
    for s, t in pas:
        lf = set()
        for j, y in enumerate(t):
            tab = fwd[y]
            best, bi = -1.0, 0
            for i, x in enumerate(s):
                v = tab.get(x, 0.0)
                if v > best:
                    best, bi = v, i
            lf.add((bi, j))
        lr = set()
        for i, x in enumerate(s):
            tab = rev[x]
            best, bj = -1.0, 0
            for j, y in enumerate(t):
                v = tab.get(y, 0.0)
                if v > best:
                    best, bj = v, j
            lr.add((i, bj))
        grow = set(lf & lr)                 # intersection
        uni = lf | lr
        berubah = True
        while berubah:                      # grow-diag sederhana
            berubah = False
            for (i, j) in uni:
                if (i, j) in grow:
                    continue
                for di in (-1, 0, 1):
                    for dj in (-1, 0, 1):
                        if (i + di, j + dj) in grow:
                            grow.add((i, j))
                            berubah = True
                            break
                    if (i, j) in grow:
                        break
        L.append((s, t, grow))
    return L


# ---------------------------------------------------------------- ekstraksi
def ekstrak(pas, links_all):
    """Ko-occurrence kalimat (PMI) + pasangan frasa 2-4 gram konsisten."""
    cnt_ko = defaultdict(int)              # (x, y) -> ko-occurrence kalimat
    frek_s = defaultdict(int)              # x -> frekuensi sisi sumber
    frek_t = defaultdict(int)              # y -> frekuensi sisi Indonesia
    frasa = defaultdict(lambda: defaultdict(int))
    for s, t, links in links_all:
        xs, ys = set(s), set(t)
        for x in xs:
            frek_s[x] += 1
        for y in ys:
            frek_t[y] += 1
        for x in xs:
            for y in ys:
                cnt_ko[(x, y)] += 1
        n = len(s)
        for awal in range(n):
            for pan in (2, 3, 4):
                akhir = awal + pan
                if akhir > n:
                    break
                js = [j for (i, j) in links if awal <= i < akhir]
                if not js:
                    continue
                lo, hi = min(js), max(js)
                sah = True
                for (i, j) in links:
                    if lo <= j <= hi and not (awal <= i < akhir):
                        sah = False
                        break
                if not sah:
                    continue
                frasa[" ".join(s[awal:akhir])][" ".join(t[lo:hi + 1])] += 1
    return cnt_ko, frek_s, frek_t, frasa


def baris_ibm1(fwd, frek_s):
    """t(r|s) EM -> baris loader {"kata","pilihan","skor"}."""
    kand = defaultdict(list)
    for y in fwd:
        for x, v in fwd[y].items():
            if frek_s[x] >= MIN_FREK and len(x) >= 2 and not x.isdigit():
                kand[x].append((v, y))
    kel = []
    for x, daftar in kand.items():
        daftar.sort(reverse=True)
        pil, sk = [], []
        for v, y in daftar:
            if v < MIN_SKOR or len(pil) >= MAKS_KAND:
                break
            if y not in pil:
                pil.append(y)
                sk.append(round(v, 3))
        if pil:
            kel.append({"kata": x, "pilihan": pil, "skor": sk})
    kel.sort(key=lambda r: r["kata"])
    return kel


def baris_pmi(cnt_ko, frek_s, frek_t, n_pas):
    """Kolokasi PMI: PMI(x,y) = log( c(x,y)*N / (f(x)*f(y)) ).
    -> pilihan-statistik [ranking PMI utk WSD] + kolokasi-pmi [asosiasi kuat]."""
    ps, kol = [], []
    kand = defaultdict(list)
    for (x, y), c in cnt_ko.items():
        if (frek_s[x] >= MIN_FREK and frek_t[y] >= MIN_FREK and c >= MIN_FREK
                and len(x) >= 2 and not x.isdigit()):
            pmi = math.log(c * n_pas / float(frek_s[x] * frek_t[y]))
            if pmi > 0:
                kand[x].append((pmi, y, c))
    for x, daftar in kand.items():
        daftar.sort(reverse=True)
        pil, sk = [], []
        for pmi, y, c in daftar:
            if len(pil) >= MAKS_KAND:
                break
            if y not in pil:
                pil.append(y)
                sk.append(round(pmi, 2))
        if pil:
            ps.append({"kata": x, "pilihan": pil})
            if max(sk) >= MIN_PMI:
                kuat = [(v, y) for v, y in zip(sk, pil) if v >= MIN_PMI]
                kol.append({"kata": x,
                            "pilihan": [y for v, y in kuat],
                            "skor": [v for v, y in kuat]})
    ps.sort(key=lambda r: r["kata"])
    kol.sort(key=lambda r: r["kata"])
    return ps, kol


# ---------------------------------------------------------------- gabung/tulis
def muat_jsonl(p):
    rows = []
    if os.path.exists(p):
        for ln in io.open(p, encoding="utf-8"):
            ln = ln.strip()
            if ln:
                rows.append(json.loads(ln))
    return rows


def tulis_jsonl(p, rows):
    with io.open(p, "w", encoding="utf-8") as w:
        for r in rows:
            w.write(json.dumps(r, ensure_ascii=False) + "\n")


def gabung_ibm1(kode, baru):
    p = os.path.join(OUT, "ibm1-%s.jsonl" % kode)
    lama = muat_jsonl(p)
    by = {}
    for r in lama:
        by.setdefault(norm(r["kata"]), r)
    n_baru = 0
    for row in baru:
        k = norm(row["kata"])
        if k not in by:
            lama.append(row)
            by[k] = row
            n_baru += 1
        else:
            # kunci lama menang; hanya bila skor baru lebih baik, kandidat
            # baru didahulukan [dedupe per pilihan]
            old = by[k]
            sl = max(old.get("skor") or [0.0])
            sb = max(row.get("skor") or [0.0])
            if sb > sl:
                pil = list(row["pilihan"])
                sk = list(row["skor"])
                for p2, s2 in zip(old["pilihan"], (old.get("skor") or []) + [0.0] * 9):
                    if p2 not in pil:
                        pil.append(p2)
                        sk.append(s2)
                old["pilihan"] = pil[:5]
                old["skor"] = sk[:5]
    tulis_jsonl(p, lama)
    return n_baru, len(lama)


def gabung_tanpa_skor(nama, kode, baru):
    """pilihan-statistik / kolokasi-pmi: kunci lama menang, kunci baru ditambah."""
    p = os.path.join(OUT, "%s-%s.jsonl" % (nama, kode))
    lama = muat_jsonl(p)
    kunci = set(norm(r["kata"]) for r in lama)
    n_baru = 0
    for row in baru:
        k = norm(row["kata"])
        if k not in kunci:
            lama.append(row)
            kunci.add(k)
            n_baru += 1
    tulis_jsonl(p, lama)
    return n_baru, len(lama)


RE_LOADER_NEG = re.compile(r"(ない|なか|ず|нет|не\b|tidak|bukan|ไม่|ไม|不|没|안)")
RE_ID_NEG = re.compile(r"\b(tidak|bukan|jangan|tak|belum)\b")
PRON = {"saya", "aku", "kamu", "kau", "dia", "ia", "kita", "kami",
        "mereka", "engkau", "anda", "tidak", "bukan", "jangan"}


def frasa_lama(kode):
    """Kunci + hitungan padanan[0] tabel frasa lama [2 direktori loader]."""
    kunci, hitung = set(), defaultdict(int)
    pola = re.compile(r"frasa-%s(-\d+)?\.jsonl" % re.escape(kode))
    for dasar in (OUT, KAMUS3):
        if not os.path.isdir(dasar):
            continue
        for f in sorted(os.listdir(dasar)):
            if not pola.fullmatch(f):
                continue
            for r in muat_jsonl(os.path.join(dasar, f)):
                k = r.get("frasa")
                v = r.get("padanan") or []
                if k and v:
                    kunci.add(k)
                    hitung[str(v[0])] += 1
    return kunci, hitung


def tulis_frasa(kode, frasa):
    kunci_lama, hitung = frasa_lama(kode)
    kand = []
    for k, v in frasa.items():
        if k in kunci_lama:
            continue
        pad = [p for p, c in sorted(v.items(), key=lambda kv: -kv[1])
               if c >= MIN_FRASA][:MAKS_FRASA]
        if pad:
            kand.append((k, pad))
    kand.sort()
    rows = []
    for k, pad in kand:
        p0 = str(pad[0])
        w = p0.lower().split()
        if hitung.get(p0, 0) >= 2:
            continue                       # artefak: padanan[0] >2 kunci
        if len(w) >= 2 and w[0] in PRON and w[1] in PRON:
            continue                       # klaster kata ganti
        if RE_ID_NEG.search(p0) and not RE_LOADER_NEG.search(k):
            continue                       # polaritas berlawanan
        rows.append({"frasa": k, "padanan": pad,
                     "kata": k, "pilihan": pad})
        hitung[p0] = hitung.get(p0, 0) + 1
    angka = [0]
    for f in os.listdir(OUT):
        m = re.fullmatch(r"frasa-%s-(\d+)\.jsonl" % re.escape(kode), f)
        if m:
            angka.append(int(m.group(1)))
    n_shard = max(angka) + 1
    tulis_jsonl(os.path.join(OUT, "frasa-%s-%d.jsonl" % (kode, n_shard)), rows)
    return len(rows), n_shard


# ---------------------------------------------------------------- utama
if __name__ == "__main__":
    semua = sorted(set(fn[:-6] for fn in os.listdir(PAR)
                       if fn.endswith(".jsonl") and not fn.startswith("dump-")))
    rekap, tot = [], [0, 0, 0, 0]
    for kode in semua:
        if PILIH and kode not in PILIH:
            continue
        pas = muat_korpus(kode)
        if not pas:
            continue
        print("== %s: %d pasangan · IBM1 EM %d iterasi dua arah" % (kode, len(pas), ITER),
              flush=True)
        print("   em arah s->r ...", flush=True)
        fwd = _em(pas)                       # fwd[y][x] = t(r|s)
        print("   em arah r->s ...", flush=True)
        rev = _em([(t, s) for s, t in pas])  # rev[x][y] = t(s|r)
        links_all = align(pas, fwd, rev)
        cnt_ko, frek_s, frek_t, frasa = ekstrak(pas, links_all)
        bi = baris_ibm1(fwd, frek_s)
        ps, kol = baris_pmi(cnt_ko, frek_s, frek_t, len(pas))
        n1, t1 = gabung_ibm1(kode, bi)
        n2, t2 = gabung_tanpa_skor("pilihan-statistik", kode, ps)
        n3, t3 = gabung_tanpa_skor("kolokasi-pmi", kode, kol)
        n4, shard = tulis_frasa(kode, frasa)
        print("   ibm1 +%d (total %d) · pilihan +%d (total %d) · kolokasi-pmi "
              "+%d (total %d) · frasa +%d (shard %d)"
              % (n1, t1, n2, t2, n3, t3, n4, shard), flush=True)
        rekap.append((kode, len(pas), n1, n2, n3, n4))
        tot[0] += n1; tot[1] += n2; tot[2] += n3; tot[3] += n4
    print("\n== RINGKASAN ==")
    print("alat: pure-python IBM Model 1 EM + intersection/grow-diag + PMI")
    for kode, n, n1, n2, n3, n4 in rekap:
        print("  %s: %d pasangan · ibm1 +%d · pilihan +%d · kolokasi +%d · frasa +%d"
              % (kode, n, n1, n2, n3, n4))
    print("TOTAL baru: ibm1 +%d · pilihan-statistik +%d · kolokasi-pmi +%d · frasa +%d"
          % tuple(tot))
