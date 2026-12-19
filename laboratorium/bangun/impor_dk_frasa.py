# -*- coding: utf-8 -*-
"""TAHAP C — impor DK/padanan-terjemah/frasa/*.jsonl -> 03/mesin/frasa-*.jsonl.

Skema DK {kata,bahasa,jenis,padanan,skor,sumber,mutu,flag} DIKONVERSI ke skema
kita {kata,frasa,padanan,hitung,bukti} — loader _FRASA_BELAJAR mewajibkan
r["frasa"] [kalau tak dikonversi, KeyError menghentikan seluruh folder].
BUANG baris flag 'uji' [anti-bocor: data uji bench — pola sama dgn
padanan-kalimat-tatoeba.md]. Dedupe kunci = nkey(frasa) [loader setdefault(k,v):
frasa sama dgn padanan beda = baris ke-2 tak pernah terbaca]. Baris kita
menang [duluan]. Cap 49.999 baris/file.
Keluar: tulis ulang penuh tiap file terdampak. Idempoten.
Pakai: python laboratorium/bangun/impor_dk_frasa.py"""
import io, os, re, json, glob, unicodedata, collections

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DK = "D:/KAMUS Kata Lengkap SEA + RU,JA,ZH,KO,EN"
OUT = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")

# [ANTI-BOCOR KETAT] teks/id uji padanan-kalimat-tatoeba.md tak boleh masuk
_t = io.open(os.path.join(R, "kamus", "03-arti-dan-bukti",
                          "padanan-kalimat-tatoeba.md"), encoding="utf-8").read()
TEKS_UJI = set()
for _ln in _t.splitlines():
    if _ln.startswith("|"):
        _s = [c.strip() for c in _ln.strip().strip("|").split("|")]
        if len(_s) >= 5 and _s[0].isdigit():
            TEKS_UJI.add(_s[1]); TEKS_UJI.add(_s[3])


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


stat = collections.Counter()
per = {}
for p in sorted(glob.glob(os.path.join(DK, "padanan-terjemah", "frasa", "*.jsonl"))):
    b = os.path.basename(p)
    m = re.match(r"frasa-([a-z]{2,3})(?:-\d+)?\.jsonl$", b)
    kode = m.group(1)
    # file target kita (bentuk -N utama; kalau tak ada, pakai nama DK)
    cand = sorted(glob.glob(os.path.join(OUT, "frasa-%s-*.jsonl" % kode)))
    dst = cand[0] if cand else os.path.join(OUT, b)
    kita = []
    nkita = 0
    if os.path.isfile(dst):
        for ln in io.open(dst, encoding="utf-8"):
            ln = ln.strip()
            if ln:
                kita.append(json.loads(ln))
                nkita += 1
    ada = set(nkey(r["kata"]) for r in kita)
    dk = uji = 0
    for ln in io.open(p, encoding="utf-8"):
        ln = ln.strip()
        if not ln:
            continue
        r = json.loads(ln)
        dk += 1
        if "uji" in (r.get("flag") or []):
            uji += 1
            stat["uji"] += 1
            continue
        pad = r.get("padanan") or []
        if not pad:
            stat["tanh_padanan"] += 1
            continue
        if any(t.strip() in TEKS_UJI for t in [r["kata"]] + pad):
            stat["bocor"] += 1
            continue
        k = nkey(r["kata"])
        if k in ada:
            stat["dobel"] += 1
            continue
        ada.add(k)
        kita.append({"kata": r["kata"], "frasa": r["kata"], "padanan": pad,
                     "hitung": 1,
                     "bukti": {"sumber": "DK padanan-terjemah/frasa",
                               "mutu": r.get("mutu"), "flag": r.get("flag") or []}})
        stat["baru"] += 1
        per[kode] = per.get(kode, 0) + 1
    if dk == 0:
        continue
    # dedupe internal file kita [kunci nkey(frasa), baris pertama menang]
    bersih = []
    lihat = set()
    dup_internal = 0
    for r in kita:
        k = nkey(r["kata"])
        if k in lihat:
            dup_internal += 1
            stat["dobel_internal_kita"] += 1
            continue
        lihat.add(k)
        bersih.append(r)
    if len(bersih) > 49999:
        raise SystemExit("CAP: %s = %d baris" % (os.path.basename(dst), len(bersih)))
    with io.open(dst, "w", encoding="utf-8", newline="\n") as fh:
        for r in bersih:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("%-20s kita %5d -> %5d [dk %5d · uji %d · dobel %d · internal-dibuang %d]"
          % (os.path.basename(dst), nkita, len(bersih), dk, uji,
             stat["dobel"], dup_internal))

print("AUDIT TAHAP C")
print("  baris DK dibaca        : %d" % (stat["baru"] + stat["dobel"] + stat["uji"] + stat["tanh_padanan"]))
print("  dibuang flag 'uji'     : %d [anti-bocor]" % stat["uji"])
print("  dibuang tanpa padanan  : %d" % stat["tanh_padanan"])
print("  dibuang bocor [teks uji]: %d" % stat["bocor"])
print("  dobel [nkey frasa]     : %d  (sudah ada di kita — dibuang)" % stat["dobel"])
print("  dobel internal [kita]  : %d  (dibuang saat rewrite)" % stat["dobel_internal_kita"])
print("  BARU ditambahkan       : %d" % stat["baru"])
print("  per bahasa:", per)
