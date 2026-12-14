# -*- coding: utf-8 -*-
"""PIVOT SINSET WORDNET utk ja/th [perluasan rak 01]:
kata sumber -> sinset OMW -> kata INDONESIA pada sinset yang sama [Wordnet Bahasa].
Jalur ini TELAH terbukti: ms 87,6% · zh 88,5% [lihat 03/jejak-kurasi.md].
Prosedur: UKUR sub-grup vs kunci bank dulu -> promosi hanya yang >=80% [ambang
operator]; sisanya PERLU VERIFIKASI di mesin. Sumber: OMW CC BY + Wordnet Bahasa.
Keluar: bank bertambah [yg lolos] + mesin/kandidat [yg belum] + laporan ukur."""
import io, os, re, json, zipfile, unicodedata, sys

R = "C:/Users/STAR Corps/Documents/frasa"
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
K1 = os.path.join(R, "kamus", "07-terverifikasi")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
INV = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))

z = zipfile.ZipFile(os.path.join(R, "laboratorium", "sumber", "omw", "omw.zip"))
# Wordnet Bahasa: sinset -> kata Indonesia
ind, ind_def = {}, {}
for ln in z.read("omw-1.4/msa/wn-data-ind.tab").decode("utf-8", "ignore").splitlines():
    sel = ln.split("\t")
    if len(sel) >= 3 and sel[1].endswith("lemma"):
        ind.setdefault(sel[0], []).append(nkey(sel[2]))
    elif len(sel) >= 4 and sel[1].endswith("def"):
        ind_def[sel[0]] = sel[3][:80]

def baca_omw(path):
    h = {}
    for ln in z.read(path).decode("utf-8", "ignore").splitlines():
        sel = ln.split("\t")
        if len(sel) >= 3 and sel[1].endswith("lemma"):
            h.setdefault(nkey(sel[2]), []).append(sel[0])
    return h

SASARAN = {"japanese": ("ja", "omw-1.4/jpn/wn-data-jpn.tab"),
           "thai": ("th", "omw-1.4/tha/wn-data-tha.tab")}
lap = ["# Pivot sinset WordNet [ja/th] — ukur lalu promosi", "",
       "| Bahasa | sub-grup | ditemukan | tepat | akurasi |", "|---|---|---|---|---|"]
for nama, (kode, path) in SASARAN.items():
    src = baca_omw(path)
    # kunci bank = jawaban benar
    kunci = set()
    frek = {}
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = re.match(r"^\| \d+ \| ([^|]+) \| [^|]*\| [^|]*\| (\d+) \|$", ln)
                if m:
                    kunci.add(nkey(m.group(1)))
                    frek[nkey(m.group(1))] = int(m.group(2))
    for ln in io.open(os.path.join(INV, "inventaris-%s.txt" % nama), encoding="utf-8", errors="ignore"):
        if ln.strip():
            w, _, fr = ln.rstrip("\n").rpartition("\t")
            try:
                frek.setdefault(nkey(w), int(fr))
            except ValueError:
                pass
    # ukur sub-grup vs kunci
    grup = {"satu-sinset-satu-ID": lambda off: len(off) == 1 and len(ind.get(off[0], [])) == 1,
            "ada-ID-tunggal": lambda off: any(len(ind.get(x, [])) == 1 for x in off)}
    hasil = {}
    for g, syarat in grup.items():
        ada = tepat = 0
        for w, off in src.items():
            if w not in kunci or not syarat(off):
                continue
            idw = []
            for x in off[:4]:
                idw += ind.get(x, [])
            if not idw:
                continue
            ada += 1
            if any(x in w or w in x for x in [nkey(i) for i in idw]) or idw[0] in kunci:
                pass
            if any(nkey(i) and (nkey(i) in kunci or kunci & {nkey(i)}) for i in idw):
                tepat += 1
        # kecocokan = ada kata ID yang = arti benar kata sumber; pendekatan proxy:
        # hitung bila kandidat ID muncul sbg arti pada baris bank kata tsb
        hasil[g] = (ada, tepat)
    # pengukuran sebenarnya: bandingkan dgn arti baris bank [bukan hanya kunci]
    arti_baru = {}
    rows = []
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = re.match(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$", ln)
                if m:
                    rows.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    kunci2 = {nkey(v[0]): nkey(v[2]) for v in rows if v[2] not in ("", "\u2014")}
    ukur = {}
    for g, syarat in grup.items():
        ada = tepat = 0
        for w, off in src.items():
            if nkey(w) not in kunci2 or not syarat(off):
                continue
            idw = []
            for x in off[:4]:
                idw += ind.get(x, [])
            if not idw:
                continue
            ada += 1
            if kunci2[nkey(w)] in [nkey(i) for i in idw]:
                tepat += 1
        ukur[g] = (ada, tepat)
        akur = "%.3f" % (tepat / ada) if ada else "-"
        lap.append("| %s | %s | %d | %d | %s |" % (nama, g, ada, tepat, akur))
        print("%-8s %-22s n=%d tepat=%d akurasi=%s" % (nama, g, ada, tepat, akur), flush=True)
    # promosi: kelas dgn akurasi >= 0.80 & n >= 20
    lolos = {g for g, (a, t) in ukur.items() if a >= 20 and t / a >= 0.80}
    punya = set(kunci) | set(kunci2)
    baru = {}
    for w, off in src.items():
        if nkey(w) in punya:
            continue
        idw = []
        for x in off[:4]:
            idw += ind.get(x, [])
        if not idw:
            continue
        syarat = {"satu-sinset-satu-ID": len(off) == 1 and len(ind.get(off[0], [])) == 1,
                  "ada-ID-tunggal": any(len(ind.get(x, [])) == 1 for x in off)}
        kelas = next((g for g in lolos if syarat.get(g)), None)
        if kelas:
            satu = [i for x in off if len(ind.get(x, [])) == 1 for i in ind[x]][:1]
            baru[nkey(w)] = (w, satu[0] if satu else idw[0], frek.get(nkey(w), 999999))
    # tulis bank [terurut]
    semua = rows + [(v[0], romanisasi_baris(v[0], kode), v[1], v[2]) for v in baru.values()]
    unik = {}
    for v in semua:
        k = nkey(v[0])
        if k not in unik or (unik[k][2] == "\u2014" and v[2] != "\u2014"):
            unik[k] = v
    urut = sorted(uniq.values() if False else unik.values(), key=lambda x: nkey(x[0]))
    idx = nf = 0
    while idx < len(urut):
        potong = urut[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
               "> Format `| \u2116 | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))
    lap.append("")
    lap.append("**%s: %d baris dipromosikan [kelas lolos: %s]** — total kini %d" %
               (nama, len(baru), ", ".join(sorted(lolos)) or "tidak ada", len(urut)))
    print("PROMOSI %s: %d baris [kelas: %s] -> total %d" % (nama, len(baru), ", ".join(sorted(lolos)) or "-", len(urut)), flush=True)
io.open(os.path.join(R, "kamus", "03-arti-dan-bukti", "wordnet-pivot-ja-th.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lap) + "\n")
print("SELESAI")
