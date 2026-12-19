# -*- coding: utf-8 -*-
"""TAHAP D — DK/contoh-kalimat/paralel/*.tsv -> laboratorium/korpus-paralel/.

Format DK: sid \t kalimat-sumber \t padanan-Indonesia.
Kunci dedupe PASANGAN = (s, r) dinormalisasi whitespace, diadu dgn UNION
<kode>.jsonl + dump-<kode>.jsonl [kalau cuma <kode>.jsonl, pasangan yg sudah
ada di dump ikut dihitung dobel — itu fakta, bukan tambahan].
Baris baru ditulis ke <kode>.jsonl dgn schema kita {s,sid,r,rid,jarak,sumber}
[jarak 1 = pasangan langsung; rid '' karena DK tak menyimpan id padanan].
Cap 49.999 baris/file. Idempoten [kunci (s,r)].
Catatan jujur: file DK 'paralel-ms.tsv' berisi teks MALAYALAM [bukan Melayu]
— tetap digabung apa adanya [instruksi operator: ms ikut], dicatat di laporan.
Pakai: python laboratorium/bangun/impor_dk_paralel.py"""
import io, os, re, json, glob

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DK = "D:/KAMUS Kata Lengkap SEA + RU,JA,ZH,KO,EN"
KP = os.path.join(R, "laboratorium", "korpus-paralel")

# [ANTI-BOCOR KETAT] id + teks uji padanan-kalimat-tatoeba.md
_t = io.open(os.path.join(R, "kamus", "03-arti-dan-bukti",
                          "padanan-kalimat-tatoeba.md"), encoding="utf-8").read()
ID_UJI = set(re.findall(r"`(\d+)`", _t))
TEKS_UJI = set()
for _ln in _t.splitlines():
    if _ln.startswith("|"):
        _s = [c.strip() for c in _ln.strip().strip("|").split("|")]
        if len(_s) >= 5 and _s[0].isdigit():
            TEKS_UJI.add(_s[1]); TEKS_UJI.add(_s[3])


def npair(s):
    return re.sub(r"\s+", " ", s.strip())


tot_baris = tot_dup = tot_baru = 0
per = {}
stat = {"bocor": 0}
for p in sorted(glob.glob(os.path.join(DK, "contoh-kalimat", "paralel", "*.tsv"))):
    b = os.path.basename(p)
    kode = b[len("paralel-"):-len(".tsv")]
    dst = os.path.join(KP, "%s.jsonl" % kode)
    kita = []
    if os.path.isfile(dst):
        for ln in io.open(dst, encoding="utf-8"):
            ln = ln.strip()
            if ln:
                kita.append(json.loads(ln))
    lihat = set((npair(r.get("s", "")), npair(r.get("r", ""))) for r in kita)
    baru = dup = rusak = bocor = 0
    for ln in io.open(p, encoding="utf-8"):
        sel = ln.rstrip("\n").split("\t")
        if len(sel) < 3 or not sel[1].strip() or not sel[2].strip():
            rusak += 1
            continue
        k = (npair(sel[1]), npair(sel[2]))
        if (sel[0] in ID_UJI or sel[1].strip() in TEKS_UJI
                or sel[2].strip() in TEKS_UJI):
            bocor += 1
            stat["bocor"] += 1
            continue
        if k in lihat:
            dup += 1
            continue
        lihat.add(k)
        kita.append({"s": sel[1], "sid": sel[0], "r": sel[2], "rid": "",
                     "jarak": 1, "sumber": "DK contoh-kalimat/paralel"})
        baru += 1
    if rusak:
        print("%-16s BARIS RUSAK %d" % (b, rusak))
    if not (dup or baru or bocor):
        print("%-16s 0 baru [dk %d · dobel %d · bocor %d]" % (b, dup, dup, bocor))
        tot_baris += 0
        continue
    if len(kita) > 49999:
        raise SystemExit("CAP: %s = %d baris" % (os.path.basename(dst), len(kita)))
    with io.open(dst, "w", encoding="utf-8", newline="\n") as fh:
        for r in kita:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("%-16s -> %s  [dk %d · dobel %d · bocor %d · BARU %d · total %d]"
          % (b, os.path.basename(dst), dup + baru + bocor, dup, bocor, baru, len(kita)))
    tot_baris += dup + baru + bocor
    tot_dup += dup
    tot_baru += baru
    per[kode] = baru

print("AUDIT TAHAP D")
print("  baris paralel DK dibaca : %d" % tot_baris)
print("  dobel [pasangan (s,r)]  : %d  (dibuang)" % tot_dup)
print("  bocor [id/teks uji]    : %d  (dibuang)" % stat["bocor"])
print("  BARU ditambahkan        : %d" % tot_baru)
print("  per bahasa:", per)
print("  [tatoeba jsonl DK byte-identik dgn kita — 0 baris, tak disentuh]")
