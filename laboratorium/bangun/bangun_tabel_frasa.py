# -*- coding: utf-8 -*-
"""BANGUN TABEL FRASA SMT dari korpus-paralel [42rb pasangan Tatoeba]:
EM IBM-1 -> alignmen kata -> ekstraksi frasa 2-4 gram yang koheren.
Aturan mutu: frasa masuk hanya bila hitungan >= MIN_COBA & lebar alignmen
kompak [anti-junk alignmen]. DIBAGI maks 50.000 baris/file [muat git].
Keluar: laboratorium/mesin/frasa-<lang>-N.jsonl [merge anti-dobel dgn isi lama]."""
import io, os, re, json, sys, unicodedata
from collections import Counter, defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KP = os.path.join(R, "laboratorium", "korpus-paralel")
OUT = os.path.join(R, "laboratorium", "mesin")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import tokenisasi
SPASI = {"ms", "tl", "vi", "ru", "de", "en"}
def tok(s, kode="?"):
    if kode in SPASI:
        return [w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]
    return [w.lower() for w in tokenisasi(kode, s) if w.strip()]   # CJK/TH: segmentasi mesin
MIN_COBA = 3
MAKS_FRASA = 4

def ibm1(pasangan, iterasi=4):
    """p(t|s) EM sederhana; pasangan = [(src_tokens, tgt_tokens), ...]."""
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

def ekstraksi(pasangan, p):
    """Frasa s 2-4 gram -> rentang t teralignmen [min,max] bila kompak."""
    cnt = Counter()
    for s, t in pasangan:
        n, m = len(s), len(t)
        if n < 2 or n > 60 or m > 60:
            continue
        # alignmen: tiap v dalam t -> s-idx dgn prob tertinggi
        pasangan_v = []
        for j, v in enumerate(t):
            kandidat = [(p[w][v], i) for i, w in enumerate(s) if p[w][v] > 0]
            pasangan_v.append(max(kandidat)[1] if kandidat else None)
        for L in range(2, MAKS_FRASA + 1):
            for i0 in range(n - L + 1):
                rentang = [pasangan_v[j] for j in range(m)
                           if pasangan_v[j] is not None and i0 <= pasangan_v[j] < i0 + L]
                if not rentang:
                    continue
                lo, hi = min(rentang), max(rentang)
                if hi - lo + 1 > L + 1:          # alignmen tidak kompak -> buang [rapat]
                    continue
                f_s = nkey(" ".join(s[i0:i0 + L]))
                f_t = nkey(" ".join(t[lo:hi + 1]))
                if f_s and f_t and f_s != f_t:
                    cnt[(f_s, f_t)] += 1
    return cnt

for f in sorted(os.listdir(KP)):
    if not f.endswith(".jsonl") or f.startswith("frasa") or f[:-6] not in ("ja", "zh", "ko", "th", "ms", "tl", "vi", "ru", "km", "lo", "my", "tet", "en"):
        continue
    nama = f[:-6]
    pasangan = []
    for ln in io.open(os.path.join(KP, f), encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        if int(r.get("jarak", 3)) > 2:          # jarak 3 = kualitas terendah -> buang
            continue
        s, t = tok(r.get("s", ""), nama), tok(r.get("r", ""), "id")
        s = [w for w in s if w.strip(".,!?;:。、「」")]
        t = [w for w in t if w.strip(".,!?;:。、「」")]
        if s and t:
            pasangan.append((s, t))
    if len(pasangan) < 50:
        print("%-4s pasangan terlalu sedikit (%d) -- lewati" % (nama, len(pasangan)), flush=True)
        continue
    p = ibm1(pasangan)
    cnt = ekstraksi(pasangan, p)
    # agregasi: frasa s -> daftar t teratas [dedupe]
    per_s = defaultdict(Counter)
    for (fs, ft), c in cnt.items():
        if c >= MIN_COBA:
            per_s[fs][ft] += c
    # dominasi: padanan teratas harus menguasai >=60% [anti ambigu/junk]
    for fs in list(per_s):
        d = per_s[fs]
        tot = sum(d.values())
        atas = d.most_common(1)[0]
        if atas[1] < 0.6 * tot:
            del per_s[fs]
        else:
            per_s[fs] = Counter({atas[0]: atas[1]})
    baris = [{"frasa": fs, "padanan": [ft for ft, _ in d.most_common(4)]}
             for fs, d in sorted(per_s.items())]
    # merge dgn file lama [frasa-<nama>.jsonl polos & pecahan]
    lama = {}
    for pola in (r"frasa-%s\.jsonl" % re.escape(nama),
                 r"frasa-%s-(\d+)\.jsonl" % re.escape(nama)):
        for f2 in os.listdir(OUT):
            if re.match(pola, f2):
                for ln in io.open(os.path.join(OUT, f2), encoding="utf-8", errors="ignore"):
                    try:
                        r2 = json.loads(ln)
                        if r2.get("frasa"):
                            lama[nkey(r2["frasa"])] = r2
                    except Exception:
                        continue
                os.remove(os.path.join(OUT, f2))
    for b in baris:
        lama.setdefault(b["frasa"], b)
    semua = [lama[k] for k in sorted(lama)]
    bagi = [semua[i:i + 50000] for i in range(0, len(semua), 50000)] or [[]]
    for j, pot in enumerate(bagi):
        out = [json.dumps(x, ensure_ascii=False) for x in pot]
        io.open(os.path.join(OUT, "frasa-%s-%d.jsonl" % (nama, j + 1)),
                "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("%-4s pasangan %d -> frasa %d [baru %d] [%d file]" %
          (nama, len(pasangan), len(semua), len(baris), len(bagi)), flush=True)
print("SELESAI")
