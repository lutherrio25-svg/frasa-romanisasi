# -*- coding: utf-8 -*-
"""PANEN SEA CC0/CC-BY [PanLex Lite + ALT NICT] -> 07-terverifikasi [km/lo/my/tet].

Sumber [keduanya bebas komersial, dicatat di laboratorium/sumber/README.md]:
  1) PanLex Lite [CC0 1.0 Universal] — laboratorium/sumber/panlex/
     [db.sqlite di dalam panlex_lite.zip].
     URL resmi github.com/roedhaheimer/panlex-lite & db.panlex.org/panlex_lite.zip
     MATI [404 / NXDOMAIN] — dipakai arsip Wayback utk FILE RESMI itu:
     https://web.archive.org/web/20240623005609id_/https://db.panlex.org/panlex_lite.zip
  2) ALT Parallel Corpus [CC BY 4.0, NICT] — laboratorium/sumber/alt/
     data_khm.txt / data_lo.txt / data_my.txt [20.106 kalimat sejajar dgn data_id.txt]
     https://www2.nict.go.jp/astrec-att/member/mutiyama/ALT/ALT-Parallel-Corpus-20191206.zip

Rancangan auditer:
  arti = padanan ind-000 TERVERALIDASI glosa [semua kata glosa ada di
         frek-ind.json · maks 4 kata · tanpa angka/tanda] — kandidat terbaik =
         kualitas sumber (uq) turun, lalu frek-ind turun, lalu lebih pendek
  frek = hitungan kemunculan di ALT [longest-match / maximal-munch utk km/lo/my
         yang tanpa spasi] · tak muncul di ALT / tetum [tanpa corpus ALT] =
         999999 [konvensi repo: belum terhitung korpus], urut glosa terbaik
  urut frek ALT turun · dedupe vs 07 existing via nkey · rom = romanisasi_baris
Keluar: kamus/07-terverifikasi/{khmer,lao,burmese,tetum}-02.md
        format `| № | Kata | Romanisasi | Arti | Frek |` · MAKNA TUNGGAL ·
        target 5.000-10.000 entri/bahasa [jujur: berhenti bila sumber habis]
Pakai: python laboratorium/bangun/panen_sea_cc0.py
[tahap ekstrak -> padanan-ind-<kode>.tsv; lalu panen -> <nama>-02.md]"""
import io, os, re, sys, json, zipfile, sqlite3, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUMBER = os.path.join(R, "laboratorium", "sumber")
PANLEX = os.path.join(SUMBER, "panlex")
ALT = os.path.join(SUMBER, "alt")
K07 = os.path.join(R, "kamus", "07-terverifikasi")
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

UID = {"khmer": ("khm-000", "khm", "data_khm.txt", "km"),
       "lao": ("lao-000", "lao", "data_lo.txt", "lo"),
       "burmese": ("mya-000", "mya", "data_my.txt", "my"),
       "tetum": ("tet-000", "tet", None, "tet")}
NAMA = {"khm": "khmer", "lao": "lao", "mya": "burmese", "tet": "tetum"}
LATIN = {"tet"}          # aksara Latin: rom = kata sendiri
SKRIP = {"khmer": (0x1780, 0x17FF),         # blok Unicode Khmer
         "lao": (0x0E80, 0x0EFF),           # blok Unicode Lao
         "burmese": (0x1000, 0x109F),       # blok Unicode Myanmar
         "tetum": None}                     # Latin — cukup ada huruf Latin
BATAS_ATAS = 10000       # target 5.000-10.000 entri/bahasa
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def norm(w):
    """normalisasi pencocokan ALT: NFC + hilangkan zero-width + spasi tunggal"""
    w = w.replace("\u200b", "").replace("\u200c", "").replace("\u200d", "")
    w = unicodedata.normalize("NFC", w).lower()
    return re.sub(r"\s+", " ", w).strip()


# ---------- glosa tervalidasi [frek-ind.json · maks 4 kata · tanpa angka/tanda]
FREK_IND = json.load(io.open(os.path.join(R, "laboratorium", "mesin", "frek-ind.json"),
                             encoding="utf-8"))
GLOSA_RE = re.compile(r"^[^\W\d_]+(?: [^\W\d_]+){0,3}$", re.UNICODE)


def glosa_sah(a):
    a = re.sub(r"\s+", " ", a.strip().lower())
    if not GLOSA_RE.match(a) or "{" in a or "|" in a:
        return None
    tok = a.split()
    if any(t not in FREK_IND for t in tok):
        return None
    return a


def kata_sah(nama, k):
    """ekspresi harus skrip asli bahasa [buang latinisasi & campuran]"""
    blok = SKRIP[nama]
    if blok is None:
        return any("a" <= c.lower() <= "z" for c in k)
    if any("a" <= c.lower() <= "z" for c in k):
        return False
    return any(blok[0] <= ord(c) <= blok[1] for c in k)


def skor_glosa(a, uq):
    """kandidat terbaik: uq turun · frek-ind turun · lebih pendek · leksikal"""
    return (-uq, -sum(FREK_IND[t] for t in a.split()), len(a.split()), a)


# ---------- ekstrak PanLex Lite [db.sqlite: lv / ex / dnx] -> TSV padanan
def buka_db():
    db = os.path.join(PANLEX, "db.sqlite")
    if not os.path.isfile(db):
        zf = os.path.join(PANLEX, "panlex_lite.zip")
        if not os.path.isfile(zf):
            sys.exit("panlex_lite.zip tidak ada di %s" % PANLEX)
        print("ekstrak db.sqlite dari panlex_lite.zip ...")
        with zipfile.ZipFile(zf) as z:
            nama = [n for n in z.namelist() if n.endswith("db.sqlite")]
            if not nama:
                sys.exit("db.sqlite tidak ada dalam zip: %s" % z.namelist())
            with z.open(nama[0]) as src, io.open(db, "wb") as dst:
                while True:
                    b = src.read(1 << 22)
                    if not b:
                        break
                    dst.write(b)
    return sqlite3.connect("file:%s?mode=ro" % db.replace("\\", "/"), uri=True)


def ekstrak():
    con = buka_db()
    cur = con.cursor()
    tabel = {r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if {"langvar", "expr", "denotationx"} <= tabel:          # skema resmi PanLex Lite
        lvk, exk, dnxk = "langvar", "expr", "denotationx"
        kol = {"lv": "id", "uid": "uid", "exid": "id", "extxt": "txt", "exlv": "langvar",
               "dnxex": "expr", "dnxmn": "meaning", "dnxuq": "quality", "dnxui": "grp",
               "dnxlv": "langvar"}
    elif {"lv", "ex", "dnx"} <= tabel:                       # skema reader NLTK
        lvk, exk, dnxk = "lv", "ex", "dnx"
        kol = {"lv": "lv", "uid": "uid", "exid": "ex", "extxt": "tt", "exlv": "lv",
               "dnxex": "ex", "dnxmn": "mn", "dnxuq": "uq", "dnxui": "ui",
               "dnxlv": "lv"}
    else:
        sys.exit("skema PanLex tak dikenal: %s" % sorted(tabel))
    punya = {r[0] for r in cur.execute("SELECT %s FROM %s" % (kol["uid"], lvk))}
    for nama, (uid, lc, _, _k) in UID.items():
        if uid not in punya:
            kandidat = sorted(u for u in punya if u.startswith(lc + "-"))
            sys.exit("%s: uid %s tidak ada di PanLex Lite [ada: %s]" % (nama, uid, kandidat))
    lv_id = {u: cur.execute("SELECT %s FROM %s WHERE %s=?" % (kol["lv"], lvk, kol["uid"]),
                            (u,)).fetchone()[0]
             for u in [UID[n][0] for n in UID] + ["ind-000"]}
    out_tot = 0
    for nama, (uid, lc, _f, _k) in UID.items():
        # padanan ind-000 per makna, kualitas maks per [glosa, grup sumber] —
        # agregat = jumlah kualitas lintas grup sumber [algoritma resmi PanLex
        # translation-evaluation = TRANSLATION_Q reader NLTK]
        q = """
        SELECT s.kata, s.ind, SUM(s.uq) FROM (
          SELECT ex1.%(extxt)s AS kata, ex2.%(extxt)s AS ind, MAX(d.%(dnxuq)s) AS uq
          FROM %(dnxk)s d
          JOIN %(exk)s ex1 ON (ex1.%(exid)s = d.%(dnxex)s AND ex1.%(exlv)s = ?)
          JOIN %(dnxk)s d2 ON (d2.%(dnxmn)s = d.%(dnxmn)s AND d2.%(dnxex)s != d.%(dnxex)s)
          JOIN %(exk)s ex2 ON (ex2.%(exid)s = d2.%(dnxex)s AND ex2.%(exlv)s = ?)
          GROUP BY ex1.%(extxt)s, ex2.%(extxt)s, d.%(dnxui)s
        ) s GROUP BY s.kata, s.ind""" % dict(kol, dnxk=dnxk, exk=exk)
        pasangan = {}
        for kata, ind, uq in cur.execute(q, (lv_id[uid], lv_id["ind-000"])):
            a = glosa_sah(ind or "")
            if not a or not kata_sah(nama, kata or ""):
                continue
            pasangan.setdefault(norm(kata), []).append((a, int(uq or 0)))
        # simpan kandidat glosa sah per kata [urut skor_glosa] — bahan panen
        dst = os.path.join(PANLEX, "padanan-ind-%s.tsv" % NAMA[lc])
        n = 0
        with io.open(dst, "w", encoding="utf-8", newline="\n") as fh:
            for k in sorted(pasangan):
                kand = sorted(set(pasangan[k]), key=lambda x: skor_glosa(*x))
                if not kand:
                    continue
                fh.write("%s\t%s\n" % (k, "\x1f".join("%s\x1e%d" % kv for kv in kand)))
                n += 1
        out_tot += n
        print("ekstrak %-8s %-8s kata dgn glosa sah -> %s" % (nama, uid, os.path.basename(dst)))
    con.close()
    print("TOTAL ekstrak:", out_tot)


# ---------- frek ALT [longest-match / maximal munch]
def hitung_alt(path, kandidat):
    maxlen = max((len(w) for w in kandidat), default=1)
    frek = {}
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        teks = norm(ln.split("\t", 1)[-1])
        i, n = 0, len(teks)
        while i < n:
            c = teks[i]
            if not (c.isalnum() or c.isspace()):
                i += 1
                continue
            cocok = None
            for L in range(min(maxlen, n - i), 0, -1):
                sub = teks[i:i + L]
                if sub in kandidat:
                    cocok = sub
                    break
            if cocok:
                frek[cocok] = frek.get(cocok, 0) + 1
                i += len(cocok)
            else:
                i += 1
    return frek


# ---------- panen -> 07
def panen():
    ada = {}
    for nama in NAMA.values():
        s = ada.setdefault(nama, set())
        for g in sorted(os.listdir(K07)):
            if re.fullmatch(re.escape(nama) + r"-\d+\.md", g):
                for ln in io.open(os.path.join(K07, g), encoding="utf-8", errors="ignore"):
                    m = ROW07.match(ln)
                    if m:
                        s.add(nkey(m.group(1)))
    perbaru = {}
    for nama, (uid, lc, file_alt, kode) in UID.items():
        src = os.path.join(PANLEX, "padanan-ind-%s.tsv" % NAMA[lc])
        if not os.path.isfile(src):
            sys.exit("jalankan tahap ekstrak dulu: %s tidak ada" % src)
        kata = {}
        for ln in io.open(src, encoding="utf-8"):
            k, _, isi = ln.rstrip("\n").partition("\t")
            kand = []
            for pot in isi.split("\x1f"):
                a, _, uq = pot.partition("\x1e")
                kand.append((a, int(uq or 0)))
            if not kand:
                continue
            a, uq = min(kand, key=lambda x: skor_glosa(*x))   # kandidat terbaik
            kata[norm(k)] = (k, a, uq, nkey(k))
        # frek ALT [longest-match atas kunci norm]
        if file_alt:
            frek = hitung_alt(os.path.join(ALT, file_alt), set(kata))
        else:
            frek = {}
        kandidat, terlihat = [], set(ada[nama])
        for mk, (k, a, uq, nk) in kata.items():
            if nk in terlihat:
                continue
            if any(c in k for c in "|\n") or not any(c.isalnum() for c in k):
                continue
            terlihat.add(nk)
            kandidat.append((k, a, uq, mk, nk))
        # urut: frek ALT turun · tetum [tanpa ALT] = glosa terbaik dulu
        if file_alt:
            kandidat.sort(key=lambda x: (-frek.get(x[3], 0), nkey(x[0])))
        else:
            kandidat.sort(key=lambda x: (skor_glosa(x[1], x[2]), nkey(x[0])))
        dipakai = kandidat[:BATAS_ATAS]
        n_frek = sum(1 for x in dipakai if frek.get(x[3], 0) > 0)
        baris = []
        for i, (k, a, uq, mk, nk) in enumerate(dipakai, 1):
            rom = k if kode in LATIN else (romanisasi_baris(k, kode).strip() or k)
            # frek = hitungan ALT; tak muncul/tanpa korpus = 999999 [konvensi repo:
            # 'belum terhitung korpus' — sama dgn bangun_bank_kurasi5, aman utk
            # _muat_balik yang memprioritaskan Frek kecil]
            fr = (frek.get(mk, 0) or 999999) if file_alt else 999999
            baris.append("| %d | %s | %s | %s | %d |" % (i, k, rom, a, fr))
        dst = os.path.join(K07, "%s-02.md" % nama)
        out = ["# %s — arti terverifikasi [kunci jawaban], bagian 2" % nama, "",
               "> Format `| № | Kata | Romanisasi | Arti | Frek |` · MAKNA TUNGGAL.",
               "> Sumber: PanLex Lite [CC0] padanan ind-000 · frek = ALT NICT [CC BY 4.0]",
               "> [longest-match] — lihat laboratorium/sumber/README.md.", "",
               "| № | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"] + baris
        io.open(dst, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        perbaru[nama] = len(baris)
        print("%-8s kandidat %5d · frek ALT >0 %5d · ditulis %5d -> %s"
              % (nama, len(kandidat), n_frek, len(baris), os.path.basename(dst)))
    print("PANEN:", perbaru)


if __name__ == "__main__":
    if "--panen" in sys.argv:
        panen()
    else:
        ekstrak()
        panen()
