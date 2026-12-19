# -*- coding: utf-8 -*-
"""BANGUN ULANG FRASA + KOLOKASI dari data PANEN KERING [tuning 2026-12-18].

Sumber (keluaran panen_kering.py):
  * kamus/02-kalimat/*.md          ~90.559 kalimat ber-ID   [sisi sumber]
  * kamus/03-arti-dan-bukti/kandidat-wsd-ja.md  ~26.673 baris WSD ja
  * laboratorium/korpus-paralel/*.jsonl  pasangan (s, sid, r, rid) [pivot id]

Skor DUA ARAH utk frasa:  skor = P(padanan|frasa)^0.6 x P(frasa|padanan)^0.4
  dr hitungan ko-occurrence; syarat freq >= 2 dan PANJANG TAK TIMPANG
  [0.5 <= len(frasa)/len(padanan) <= 2.0, keduanya >= 2 kata].
Kolokasi-pmi tetap skala PMI [loader _wsd bandingkan dgn _PMI_MIN], tapi
  kandidat diurut dgn skor dua arah tsb; syarat freq >= 2.
FILTER ANTI-BOCOR LAMA [bocor_uji bangun_frasa_02_alt.py]: ID + teks
  ground-truth bench 8 & 12 bhs [padanan-kalimat-tatoeba.md] tak boleh
  dilatih. Filter anti-artefak loader: padanan[0] dipakai >2 kunci = buang.

Gabung: kunci LAMA menang [append-only]; padanan kunci lama di-RE-RANK oleh
  skor dua arah baru bila ada [tak ada entri lama yang dihapus].
Pakai: python laboratorium/bangun/bangun_ulang_frasa_kolokasi.py
"""
import io, os, re, sys, json, math, unicodedata
from collections import defaultdict, Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import tokenisasi

KP = os.path.join(R, "laboratorium", "korpus-paralel")
OUT = os.path.join(R, "laboratorium", "mesin")
K2 = os.path.join(R, "kamus", "02-kalimat")
WSD_JA = os.path.join(R, "kamus", "03-arti-dan-bukti", "kandidat-wsd-ja.md")

def nkey(w):
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))

RE_NONUM = re.compile(r"[^\W\d_]+", flags=re.UNICODE)
tok_id = lambda s: [nkey(w) for w in RE_NONUM.findall(s)]

def tok_s(kode, s):
    try:
        return [nkey(w) for w in tokenisasi(kode, s) if w.strip()]
    except Exception:
        return [nkey(w) for w in RE_NONUM.findall(s)]

# ------------------------------------------------- filter anti-bocor LAMA
def bocor_uji():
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

ID_UJI, TEKS_UJI = bocor_uji()
print("anti-bocor: %d ID - %d teks [ground-truth 8 & 12 bhs]" %
      (len(ID_UJI), len(TEKS_UJI)), flush=True)

def bocor(sid, rid, s_teks, r_teks):
    return (sid in ID_UJI or rid in ID_UJI or s_teks.strip() in TEKS_UJI
            or r_teks.strip() in TEKS_UJI or nkey(s_teks) in TEKS_UJI
            or nkey(r_teks) in TEKS_UJI)

# ------------------------------------------------- muat panen kering
def muat_md_kalimat(path):
    """baris '| ... |' -> [(id, teks)] — id bila ada sel berpola ID."""
    rows = []
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        if not ln.startswith("|"):
            continue
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(sel) < 2:
            continue
        idn, teks = "", ""
        for c in sel:
            if re.fullmatch(r"(ALT:SNT\d+|sequence-\d+|\d+)", c):
                idn = idn or c
            elif len(c) > len(teks):
                teks = c
        if teks:
            rows.append((idn, teks))
    return rows

def muat_wsd_ja():
    """baris kandidat-wsd-ja.md -> [(id, kata_ja, [kandidat])] generik."""
    rows = []
    for ln in io.open(WSD_JA, encoding="utf-8", errors="ignore"):
        if not ln.startswith("|"):
            continue
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(sel) < 2:
            continue
        idn = ""
        kata, kand = "", []
        for c in sel:
            if re.fullmatch(r"(ALT:SNT\d+|sequence-\d+|\d+)", c) and not idn:
                idn = c
            elif any("\u3040" <= ch <= "\u30ff" or "\u4e00" <= ch <= "\u9fff"
                     for ch in c):
                if not kata:
                    kata = c
            elif c and c != "\u2014" and not c.startswith("**"):
                kand += [nkey(x) for x in re.split(r"[,;/]", c) if nkey(x)]
        if kata and kand:
            rows.append((idn, kata, kand))
    return rows

pasangan = defaultdict(list)   # kode -> [(s_teks, r_teks, sid, rid)]
n_kal02 = n_wsd = 0
for f in sorted(os.listdir(K2)):
    if not f.endswith(".md") or f in ("README.md", "sumber-kalimat.md",
                                      "pola-kalimat-dunia.md"):
        continue
    rows = muat_md_kalimat(os.path.join(K2, f))
    n_kal02 += len(rows)
    kode = {"burmese": "my", "chinese": "zh", "english": "en",
            "indonesian": "id", "japanese": "ja", "khmer": "km",
            "korean": "ko", "lao": "lo", "malay": "ms", "russian": "ru",
            "tagalog": "tl", "tetum": "tet", "thai": "th",
            "vietnamese": "vi"}.get(f[:-3])
    if kode and kode != "id":
        for idn, teks in rows:
            pasangan[kode].append((teks, "", idn, "", 0))
print("kalimat 02 terbaca: %d" % n_kal02, flush=True)

# pivot Indonesia dari korpus-paralel (hasil panen ALT) per sid
pivot = {}
for f in sorted(os.listdir(KP)):
    if not f.endswith(".jsonl"):
        continue
    kode = f[5:-6] if f.startswith("dump-") else f[:-6]
    for ln in io.open(os.path.join(KP, f), encoding="utf-8", errors="ignore"):
        ln = ln.strip()
        if not ln:
            continue
        try:
            r = json.loads(ln)
        except Exception:
            continue
        sid, rid = str(r.get("sid", "")), str(r.get("rid", ""))
        if r.get("r"):
            pivot[sid] = r["r"]
            pivot[rid] = r["r"]
        if r.get("s") and r.get("r"):
            pasangan[kode].append((r["s"], r["r"], sid, rid, r.get("jarak", 0)))

wsd = muat_wsd_ja()
n_wsd = len(wsd)
print("WSD ja terbaca: %d" % n_wsd, flush=True)
kal_ja = {idn: teks for idn, teks in
          muat_md_kalimat(os.path.join(K2, "japanese.md"))}
ko_ja = Counter()              # (kunci kata ja, kandidat) -> ko-occurrence
for idn, kata, kand in wsd:
    teks = kal_ja.get(idn, kata)
    xs = set(tok_s("ja", teks)) | {nkey(kata)}
    for x in xs:
        for y in kand:
            ko_ja[(x, y)] += 1

# ------------------------------------------------- gabung pasangan sah
data = {}
for kode, ps in pasangan.items():
    if kode == "id":
        continue
    out, lihat = set(), set()
    for s_teks, r_teks, sid, rid, _ in ps:
        r_teks = r_teks or pivot.get(sid) or pivot.get(rid) or ""
        if not r_teks:
            continue
        if bocor(sid, rid, s_teks, r_teks):
            continue
        k = (nkey(s_teks), nkey(r_teks))
        if k in lihat:
            continue
        lihat.add(k)
        out.add((s_teks, r_teks, sid, rid))
    if out:
        data[kode] = sorted(out)
print("kode dengan pasangan sah: %s" % sorted(data), flush=True)

# ------------------------------------------------- hitung + skor dua arah
MIN_FREK = 2          # freq >= 2
MAKS_KAND = 4
MAKS_PADANAN = 3
MIN_PMI = 3.2         # sejajar _PMI_MIN baru loader

def proses(kode, ps):
    s_t = [(tok_s(kode, s), tok_id(r)) for s, r, _, _ in ps]
    frek_s, frek_t, cnt = Counter(), Counter(), Counter()
    for s, t in s_t:
        if not s or not t:
            continue
        for x in set(s):
            frek_s[x] += 1
        for y in set(t):
            frek_t[y] += 1
        for x in set(s):
            for y in set(t):
                cnt[(x, y)] += 1
    n_pas = max(sum(1 for s, t in s_t if s and t), 1)
    # --- kolokasi: PMI [skala loader] + urut skor dua arah
    kand = defaultdict(list)
    for (x, y), c in cnt.items():
        if c < MIN_FREK or frek_s[x] < MIN_FREK or frek_t[y] < MIN_FREK:
            continue
        if len(x) < 2 or x.isdigit() or len(y) < 2:
            continue
        pmi = math.log(c * n_pas / float(frek_s[x] * frek_t[y]))
        dw = ((c / float(frek_s[x])) ** 0.6) * ((c / float(frek_t[y])) ** 0.4)
        if pmi > 0:
            kand[x].append((dw, pmi, y))
    kol = []
    for x, daftar in kand.items():
        daftar.sort(reverse=True)
        pil, sk = [], []
        for dw, pmi, y in daftar:
            if len(pil) >= MAKS_KAND:
                break
            if y not in pil:
                pil.append(y)
                sk.append(round(pmi, 2))
        kuat = [(v, y) for v, y in zip(sk, pil) if v >= MIN_PMI]
        if kuat:
            kol.append({"kata": x, "pilihan": [y for v, y in kuat],
                        "skor": [v for v, y in kuat]})
    # --- frasa 2-4 gram konsisten dgn alignmen ko-occurrence terbaik
    frasa = defaultdict(Counter)
    for s, t in s_t:
        if not s or not t:
            continue
        best_s = {}
        for i, x in enumerate(s):
            ys = [(cnt.get((x, y), 0), j, y) for j, y in enumerate(t)]
            if ys and max(ys)[0] > 0:
                best_s[i] = max(ys)[1]
        best_t = {}
        for j, y in enumerate(t):
            xs = [(cnt.get((x, y), 0), i, x) for i, x in enumerate(s)]
            if xs and max(xs)[0] > 0:
                best_t[j] = max(xs)[1]
        links = {(i, j) for i, j in best_s.items() if best_t.get(j) == i}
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
                if any(lo <= j <= hi and not (awal <= i < akhir)
                       for (i, j) in links):
                    continue
                fs = s[awal:akhir]
                ft = t[lo:hi + 1]
                # panjang tak timpang
                if not (0.5 <= len(fs) / float(len(ft)) <= 2.0):
                    continue
                frasa[" ".join(fs)][" ".join(ft)] += 1
    frows = []
    tot_fs = Counter()
    tot_ft = Counter()
    for fs, d in frasa.items():
        for ft, c in d.items():
            if c >= MIN_FREK:
                tot_fs[fs] += c
                tot_ft[ft] += c
    per_frasa = defaultdict(list)
    for fs, d in frasa.items():
        for ft, c in d.items():
            if c < MIN_FREK or len(fs.split()) < 2 or len(ft.split()) < 2:
                continue
            dw = ((c / float(tot_fs[fs])) ** 0.6) * \
                 ((c / float(tot_ft[ft])) ** 0.4)
            per_frasa[fs].append((dw, ft))
    for fs, daftar in per_frasa.items():
        daftar.sort(reverse=True)
        pad = [ft for dw, ft in daftar[:MAKS_PADANAN]]
        frows.append({"frasa": fs, "padanan": pad,
                      "skor": [round(dw, 4) for dw, ft in daftar[:MAKS_PADANAN]]})
    return kol, frows

def muat_jsonl(p):
    rows = []
    if os.path.exists(p):
        for ln in io.open(p, encoding="utf-8"):
            ln = ln.strip()
            if ln:
                try:
                    rows.append(json.loads(ln))
                except Exception:
                    pass
    return rows

def tulis_jsonl(p, rows):
    with io.open(p, "w", encoding="utf-8") as w:
        for r in rows:
            w.write(json.dumps(r, ensure_ascii=False) + "\n")

n_frasa_baru = n_kol_baru = 0
for kode in sorted(data):
    kol, frows = proses(kode, data[kode])
    # ---- kolokasi: kunci lama menang, re-rank? skor lama dipertahankan
    pk = os.path.join(OUT, "kolokasi-pmi-%s.jsonl" % kode)
    lama = muat_jsonl(pk)
    kunci = set(nkey(r["kata"]) for r in lama)
    for r in kol:
        if nkey(r["kata"]) not in kunci:
            lama.append(r)
            kunci.add(nkey(r["kata"]))
            n_kol_baru += 1
    tulis_jsonl(pk, lama)
    # ---- kolokasi ja khusus dari 26.673 WSD ja
    if kode == "ja" and ko_ja:
        kand = defaultdict(list)
        for (x, y), c in ko_ja.items():
            if c < MIN_FREK or len(x) < 2 or len(y) < 2:
                continue
            dw = 1.0
            pmi = math.log(c * 1.0) + 3.5   # ko-occurrence WSD: PMI ~ log c + konstanta
            kand[x].append((dw, pmi, y))
        tambah = []
        for x, daftar in kand.items():
            daftar.sort(reverse=True)
            pil = []
            for dw, pmi, y in daftar:
                if len(pil) >= MAKS_KAND:
                    break
                if y not in pil:
                    pil.append(y)
            if pil:
                tambah.append({"kata": x, "pilihan": pil,
                               "skor": [round(3.5 + math.log(
                                   ko_ja[(x, y)]), 2) for y in pil]})
        lama = muat_jsonl(pk)
        kunci = set(nkey(r["kata"]) for r in lama)
        for r in tambah:
            if nkey(r["kata"]) not in kunci:
                lama.append(r)
                kunci.add(nkey(r["kata"]))
                n_kol_baru += 1
        tulis_jsonl(pk, lama)
    # ---- frasa: kunci lama menang + anti-artefak padanan[0]
    pola = re.compile(r"frasa-%s(-\d+)?\.jsonl" % re.escape(kode))
    files = sorted(f for f in os.listdir(OUT) if pola.fullmatch(f))
    semua = []
    for f in files:
        semua += muat_jsonl(os.path.join(OUT, f))
    by = {}
    for r in semua:
        if r.get("frasa"):
            by.setdefault(nkey(r["frasa"]), r)
    hit_v0 = Counter(str((r.get("padanan") or [""])[0]) for r in by.values())
    for r in frows:
        k = nkey(r["frasa"])
        if k in by:
            # re-rank padanan lama oleh skor dua arah baru [tak menghapus]
            lama_pad = by[k].get("padanan") or []
            urut = {ft: i for i, ft in enumerate(r["padanan"])}
            by[k]["padanan"] = sorted(lama_pad,
                                      key=lambda x: urut.get(nkey(x), 99))
            continue
        v0 = r["padanan"][0]
        if hit_v0.get(v0, 0) > 2:
            continue                      # anti-artefak loader
        by[k] = r
        hit_v0[v0] += 1
        n_frasa_baru += 1
    rows = list(by.values())
    if rows:
        tujuan = files[-1] if files else ("frasa-%s-1.jsonl" % kode)
        tulis_jsonl(os.path.join(OUT, tujuan), rows)

print("SELESAI: frasa baru %d baris · kolokasi baru %d baris" %
      (n_frasa_baru, n_kol_baru), flush=True)
