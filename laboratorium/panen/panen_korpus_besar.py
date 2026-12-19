# -*- coding: utf-8 -*-
'''PANEN KORPUS BESAR [2026-12-19] — korpus besar 9 bahasa LEMAH -> 01/02/03.
Sumber [URL+lisensi lengkap: laboratorium/sumber/README.md, bagian "korpus besar"]:
  * Wikipedia dump <kode>wiki-latest-pages-articles.xml.bz2 [CC BY-SA 4.0]
    tet lo km tl my th
  * Leipzig Wortschatz zho/kor_news_2020_100K [Terms of Usage Wortschatz Leipzig]
  * OPUS OpenSubtitles v2018 moses id-<kode>.txt.zip [OpenSubtitles via OPUS]
    ko th tl ms
  * OPUS TED2020 v1 moses id-zh.txt.zip [lisensi sumber asli TED/OPUS]
Panen [hanya 3 lapisan; ngram TIDAK ke 06]:
  01-kata    token baru huruf-murni len>=3 frek>=2, frek TERHITUNG [min antar sumber]
  02-kalimat contoh tersaring pola taat [huruf+tanda baca, tanpa digit/URL/markup]
  03 kandidat frasa 2-4 gram baru -> mesin/kandidat-frasa-korpus-<lang>-1.jsonl
Aturan: file 01 maks 49.999 baris [bangun_01_semua yang membagi], nkey dedupe global,
tidak ada kata yang dipotong [segmen panjang dilewati, bukan dipotong].
Cache hasil panen: laboratorium/sumber/korpus-besar/hasil-panen-<nama>-korpusbesar.json
Idempoten. Pakai: python "laboratorium/panen/panen_korpus_besar.py" [--panen] [--pasang]
'''
import io, os, re, sys, json, bz2, zipfile, tarfile, unicodedata
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIR = os.path.join(R, "laboratorium", "korpus", "unduhan-korpus")
SUMBER = os.path.join(R, "laboratorium", "sumber")
CACHE = os.path.join(SUMBER, "korpus-besar")
K3 = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
K2 = os.path.join(R, "kamus", "02-kalimat")
BANGUN = os.path.join(R, "laboratorium", "bangun", "bangun_01_semua.py")

NAMA = {"ko": "korean", "zh": "chinese", "th": "thai", "tl": "tagalog",
        "ms": "malay", "tet": "tetum", "lo": "lao", "my": "burmese", "km": "khmer"}
SPASI = {"ko", "ms", "tl", "tet", "my"}          # token = unit ber-spasi
BUJET = 4000000          # maks karakter teks bersih per sumber
BUJET_FRASA = 1200000    # maks karakter utk hitung n-gram
MAKS_KAL = 1500
MAKS_FRASA = 3000
MAKS_KATA = 30000
ROW = re.compile(r"^\| \d+ \| ([^|]+) \|")
TOK = re.compile(r"[^\W\d_]+", re.UNICODE)


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def taat(s):
    """pola taat: kalimat = huruf + tanda baca; tanpa digit/URL/markup/kutip teknis."""
    s = s.strip()
    if not (8 <= len(s) <= 240):
        return False
    if any(c.isdigit() for c in s):
        return False
    if re.search(r"https?://|www\.|@|<|>|\{|\}|\[|\]|=|\||\\|\*|#", s):
        return False
    huruf = sum(1 for c in s if c.isalpha())
    if huruf < 6:
        return False
    if sum(1 for c in s if c.isupper()) * 3 > huruf:
        return False
    for c in s:
        if c.isalpha() or unicodedata.category(c)[0] in "MN PZ".replace(" ", ""):
            continue
        return False
    return True


def potong(teks, kode):
    """belah jadi kandidat kalimat TANPA memotong kata [belah di tanda/ spasi]."""
    for seg in re.split(r"[\n\u2028]+|(?<=[.!?。！？។។…])", teks):
        seg = re.sub(r"\s+", " ", seg).strip()
        if not seg:
            continue
        if len(seg) <= 240:
            yield seg
        elif kode != "zh":
            buf = []
            for w in seg.split(" "):
                if buf and len(" ".join(buf)) + 1 + len(w) > 180:
                    yield " ".join(buf)
                    buf = []
                buf.append(w)
            if buf:
                yield " ".join(buf)


def bersih(t):
    t = re.sub(r"<ref[^>]*?>.*?</ref>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    for _ in range(3):
        t2 = re.sub(r"\{\{[^{}]*\}\}", " ", t)
        if t2 == t:
            break
        t = t2
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\[(?:https?://)?[^\] ]+[ ]?([^\]]*)\]", r"\1", t)
    for a, b in ((" ", " "), ("&", "&"), ("<", "<"), (">", ">")):
        t = t.replace(a, b)
    t = re.sub(r"^[=|{!}\-].*$", " ", t, flags=re.M)
    return t


def baca_bz2(path):
    buf = io.TextIOWrapper(bz2.BZ2File(path, "rb"), encoding="utf-8", errors="ignore")
    while True:
        try:
            ln = buf.readline()
        except (OSError, EOFError):
            break
        if not ln:
            break
        yield ln


def unit_wiki(path):
    n = 0
    buf, inw = [], False
    for ln in baca_bz2(path):
        if not inw and "<text" in ln:
            inw = True
        if inw:
            buf.append(ln)
        if inw and "</text>" in ln:
            t = "".join(buf)
            buf, inw = [], False
            t = re.sub(r"^<text[^>]*>", "", t, flags=re.M).replace("</text>", "")
            t = bersih(t)
            n += len(t)
            yield t
            if n >= BUJET:
                break


def unit_zip(path, sisi):
    z = zipfile.ZipFile(path)
    kandidat = [x for x in z.namelist() if x.endswith("." + sisi)]
    if not kandidat:
        return
    n = 0
    with z.open(kandidat[0]) as f:
        for ln in io.TextIOWrapper(f, encoding="utf-8", errors="ignore"):
            t = bersih(ln.strip())
            if t:
                n += len(t)
                yield t
                if n >= BUJET:
                    break


def unit_leipzig(path):
    t = tarfile.open(path, "r:gz")
    ang = [m for m in t.getmembers() if m.name.endswith("-sentences.txt")][0]
    n = 0
    for ln in io.TextIOWrapper(t.extractfile(ang), encoding="utf-8", errors="ignore"):
        sel = ln.rstrip("\n").split("\t")
        tks = bersih(sel[-1] if sel else "")
        n += len(tks)
        yield tks
        if n >= BUJET:
            break


def frek_leipzig(path):
    """frek kata terhitung langsung dari berkas words Leipzig [rank/frek/word]."""
    out = {}
    t = tarfile.open(path, "r:gz")
    ang = [m for m in t.getmembers() if m.name.endswith("-words.txt")][0]
    for ln in io.TextIOWrapper(t.extractfile(ang), encoding="utf-8", errors="ignore"):
        sel = [x.strip() for x in ln.rstrip("\n").split("\t")]
        num = [int(x) for x in sel if x.isdigit() and x.isascii()]
        w = next((x for x in sel if x and not (x.isdigit() and x.isascii())), "")
        if w.isalpha() and len(w) >= 3 and num:
            out.setdefault(nkey(w), (w, num[-1]))
    return out


def sumber_iter(kode):
    hasil = []
    p = os.path.join(DIR, "%swiki-pages-articles.xml.bz2" % kode)
    if os.path.isfile(p):
        hasil.append(("wikipedia-dump", lambda p=p: unit_wiki(p)))
    p2 = os.path.join(DIR, "os-id-%s.zip" % kode)
    if os.path.isfile(p2):
        hasil.append(("opus-opensubtitles-id", lambda p2=p2: unit_zip(p2, kode)))
    nama_leip = {"zh": "zho_news_2020_100K", "ko": "kor_news_2020_100K"}.get(kode)
    if nama_leip and os.path.isfile(os.path.join(DIR, nama_leip + ".tar.gz")):
        pl = os.path.join(DIR, nama_leip + ".tar.gz")
        hasil.append(("leipzig-" + nama_leip, lambda pl=pl: unit_leipzig(pl)))
    p3 = os.path.join(DIR, "id-zh.txt.zip")
    if kode == "zh" and os.path.isfile(p3):
        hasil.append(("opus-ted2020-id", lambda p3=p3: unit_zip(p3, "zh")))
    return hasil


def panen_bahasa(kode):
    nama = NAMA[kode]
    hitung, frasa, kal = Counter(), Counter(), []
    lihat_kal, n_fr = set(), 0
    frek_leip = {}
    for label, it in sumber_iter(kode):
        if label.startswith("leipzig"):
            frek_leip = frek_leip or frek_leipzig(os.path.join(DIR, ("zho_news_2020_100K" if kode == "zh" else "kor_news_2020_100K") + ".tar.gz"))
        for teks in it():
            for seg in potong(teks, kode):
                if not taat(seg):
                    continue
                k = nkey(seg)
                if k in lihat_kal:
                    continue
                lihat_kal.add(k)
                if len(kal) < MAKS_KAL:
                    kal.append(seg)
            n_fr += len(teks)
            for w in TOK.findall(teks):
                if not w.isalpha():
                    continue
                L = len(w)
                ok = (3 <= L <= 4) if kode == "zh" else (3 <= L <= 24 if kode in SPASI else 3 <= L <= 12)
                if ok:
                    hitung[w] += 1
            if n_fr <= BUJET_FRASA:
                if kode in SPASI:
                    ws = [w for w in TOK.findall(teks) if w.isalpha() and len(w) >= 2]
                    for n in (2, 3, 4):
                        for i in range(len(ws) - n + 1):
                            frasa[" ".join(ws[i:i + n])] += 1
                else:
                    for run in TOK.findall(teks):
                        if run.isalpha():
                            for n in (2, 3, 4):
                                for i in range(len(run) - n + 1):
                                    frasa[run[i:i + n]] += 1
    # frek terhitung: Leipzig words.txt = frek korpus 100K [skala], selain itu = hitungan slice
    for k, (w, f) in frek_leip.items():
        if w in hitung:
            hitung[w] = max(hitung[w], min(f, 999998))
    kata = sorted(hitung.items(), key=lambda kv: (-kv[1], kv[0]))
    kata = [(w, f) for w, f in kata if f >= 2][:MAKS_KATA]
    fr = sorted(((f, (len(f.split(" ")) if kode in SPASI else len(f)), c)
                 for f, c in frasa.items()
                 if c >= 3 and 2 <= (len(f.split(" ")) if kode in SPASI else len(f)) <= 4),
                key=lambda x: (-x[2], x[0]))[:MAKS_FRASA]
    return {"kode": kode, "nama": nama, "kata": kata, "frasa": fr, "kalimat": kal}


def kunci01(nama):
    k = set()
    import glob
    for f in glob.glob(os.path.join(R, "kamus", "01-kata", "%s-*.md" % nama)):
        for ln in io.open(f, encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if m:
                k.add(nkey(m.group(1)))
    return k


def frasa_lama(nama):
    k = set()
    p = os.path.join(K3, "frasa-%s-1.jsonl" % nama)
    if os.path.isfile(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            try:
                d = json.loads(ln)
                for v in d.values():
                    if isinstance(v, str) and len(v) < 64:
                        k.add(nkey(v))
            except Exception:
                pass
    return k


def pasang(h):
    nama = h["nama"]
    kode = h["kode"]
    hasil = {}
    # ---- 01 kata baru [frek terhitung] ----
    k1 = kunci01(nama)
    baru = [(w, f) for w, f in h["kata"] if nkey(w) not in k1]
    p_kata = os.path.join(SUMBER, "kata-%s-korpusbesar.txt" % nama)
    ada = {}
    if os.path.isfile(p_kata):
        for ln in io.open(p_kata, encoding="utf-8", errors="ignore"):
            sel = ln.rstrip("\n").rsplit("\t", 1)
            if len(sel) == 2 and sel[1].isdigit():
                ada[nkey(sel[0])] = (sel[0], int(sel[1]))
            elif sel[0].strip():
                ada[nkey(sel[0])] = (sel[0], 999999)
    tulis = [(w, f) for w, f in baru if nkey(w) not in ada]
    if tulis:
        with io.open(p_kata, "a", encoding="utf-8", newline="\n") as f:
            for w, fr in sorted(tulis, key=lambda x: (-x[1], x[0])):
                f.write("%s\t%d\n" % (w, fr))
    # ---- 05 inventaris [frek terhitung utk bangun_01 min() ] ----
    p_inv = os.path.join(K5, "inventaris-%s.txt" % nama)
    inv_ada = set()
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                inv_ada.add(nkey(w if fr.isdigit() else ln.strip()))
    inv_baru = [(w, f) for w, f in tulis if nkey(w) not in inv_ada]
    if inv_baru:
        with io.open(p_inv, "a", encoding="utf-8", newline="\n") as f:
            for w, fr in sorted(inv_baru, key=lambda x: (-x[1], x[0])):
                f.write("%s\t%d\n" % (w, fr))
    hasil["kata_baru"] = len(tulis)
    # ---- 02 kalimat contoh [pola taat, nkey dedupe global] ----
    p02 = os.path.join(K2, "%s.md" % nama)
    k2 = set()
    ncols, indeks, akhir = 4, 0, 0
    teks02 = ""
    if os.path.isfile(p02):
        teks02 = io.open(p02, encoding="utf-8", errors="ignore").read()
        baris = teks02.splitlines()
        for i, ln in enumerate(baris):
            m = ROW.match(ln)
            if m:
                k2.add(nkey(m.group(1)))
                indeks = max(indeks, int(re.match(r"^\| (\d+) \|", ln).group(1)))
                akhir = i
            if re.match(r"^\|[\s:|-]+\|?\s*$", ln) and i > 0 and re.match(r"^\|\s*(№|#)", baris[i - 1]):
                ncols = ln.count("|") - 1
    else:
        teks02 = "# %s (MENTAH, korpus besar)\n" % nama
        akhir = -1
        indeks = 0
    try:
        sys.path.insert(0, os.path.join(R, "mesin"))
        from terjemahan import romanisasi_baris as rom_fn
    except Exception:
        rom_fn = None
    kal_baru = []
    for seg in h["kalimat"]:
        k = nkey(seg)
        if k in k2:
            continue
        k2.add(k)
        indeks += 1
        r = rom_fn(seg, kode) if rom_fn else "—"
        sel = [str(indeks), seg.replace("|", "/"), str(r).replace("|", "/"), "korpus-besar/%s" % h["sumber_label"] if "sumber_label" in h else "korpus-besar"]
        while len(sel) < ncols:
            sel.append("—")
        kal_baru.append("| " + " | ".join(sel[:ncols]) + " |")
    if kal_baru:
        baris = teks02.splitlines()
        if 0 <= akhir < len(baris):
            baris[akhir:akhir + 1] = baris[akhir:akhir + 1] + kal_baru
        else:
            baris = baris + ["", "| " + " | ".join(["№", "Kalimat", "Romanisasi", "Sumber"][:ncols]) + " |",
                             "|" + "---|" * ncols] + kal_baru
        io.open(p02, "w", encoding="utf-8", newline="\n").write("\n".join(baris) + "\n")
    hasil["kalimat_baru"] = len(kal_baru)
    # ---- 03 kandidat frasa 2-4 gram ----
    fl = frasa_lama(nama)
    p03 = os.path.join(K3, "kandidat-frasa-korpus-%s-1.jsonl" % nama)
    ada3 = set()
    if os.path.isfile(p03):
        for ln in io.open(p03, encoding="utf-8", errors="ignore"):
            try:
                ada3.add(nkey(json.loads(ln).get("frasa", "")))
            except Exception:
                pass
    tulis3 = []
    for f, n, c in h["frasa"]:
        k = nkey(f)
        if k in fl or k in ada3:
            continue
        ada3.add(k)
        tulis3.append({"frasa": f, "n": n, "frek": c, "sumber": "korpus-besar", "status": "PERLU VERIFIKASI"})
    if tulis3:
        with io.open(p03, "a", encoding="utf-8", newline="\n") as f:
            for d in tulis3:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
    hasil["frasa_baru"] = len(tulis3)
    return hasil


def pasang_dict(file_baru):
    t = io.open(BANGUN, encoding="utf-8").read()
    m = re.search(r"(DICT = \{)(.*?)(\}\s*\n)", t, re.S)
    if not m:
        print("  [dict] blok DICT tidak ketemu")
        return
    blok = m.group(2)
    baru = blok
    for nama, f in file_baru.items():
        mm = re.search(r'"%s": \[([^\]]*)\]' % re.escape(nama), baru)
        if not mm or f in mm.group(1):
            continue
        baru = baru[:mm.end(1)] + ', "%s"' % f + baru[mm.end(1):]
    if baru != blok:
        t = t[:m.start(2)] + baru + t[m.end(2):]
        io.open(BANGUN, "w", encoding="utf-8", newline="\n").write(t)
        print("  [dict] DICT bangun_01_semua.py diperbarui:", sorted(file_baru))


def hitung03():
    import glob
    n = 0
    for f in glob.glob(os.path.join(K3, "*.jsonl")):
        with open(f, "rb") as fh:
            for _ in fh:
                n += 1
    return n


def main():
    os.makedirs(CACHE, exist_ok=True)
    mode_panen = "--panen" in sys.argv or not any(x in sys.argv for x in ("--panen", "--pasang"))
    ringkasan = {}
    if mode_panen:
        for kode in ("tet", "lo", "km", "tl", "my", "th", "ko", "ms", "zh"):
            if not sumber_iter(kode):
                print("  [lewati %s] tidak ada sumber" % kode)
                continue
            pcache = os.path.join(CACHE, "hasil-panen-%s-korpusbesar.json" % NAMA[kode])
            if os.path.isfile(pcache) and "--paksa" not in sys.argv:
                print("== panen %s [cache ada, lewati]" % kode, flush=True)
                continue
            print("== panen %s ..." % kode, flush=True)
            h = panen_bahasa(kode)
            h["kata"] = [[w, f] for w, f in h["kata"]]
            h["frasa"] = [[f, n, c] for f, n, c in h["frasa"]]
            p = os.path.join(CACHE, "hasil-panen-%s-korpusbesar.json" % h["nama"])
            io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(h, ensure_ascii=False))
            print("   kata %d · frasa %d · kalimat %d" % (len(h["kata"]), len(h["frasa"]), len(h["kalimat"])), flush=True)
    if "--panen" not in sys.argv:
        import glob
        n03 = hitung03()
        file_baru = {}
        for p in sorted(glob.glob(os.path.join(CACHE, "hasil-panen-*-korpusbesar.json"))):
            h = json.load(io.open(p, encoding="utf-8"))
            h["kata"] = [(w, f) for w, f in h["kata"]]
            h["frasa"] = [(f, n, c) for f, n, c in h["frasa"]]
            hs = pasang(h)
            ringkasan[h["nama"]] = hs
            if hs["kata_baru"]:
                file_baru[h["nama"]] = "kata-%s-korpusbesar.txt" % h["nama"]
            print("== pasang %s: +kata %d +kalimat %d +frasa %d" %
                  (h["nama"], hs["kata_baru"], hs["kalimat_baru"], hs["frasa_baru"]), flush=True)
        if file_baru:
            pasang_dict(file_baru)
        print("03 sebelum %d -> sesudah %d" % (n03, hitung03()))
    print("RINGKASAN:", json.dumps(ringkasan, ensure_ascii=False))


if __name__ == "__main__":
    main()
