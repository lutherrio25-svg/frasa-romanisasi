# -*- coding: utf-8 -*-
"""AUDIT 05 — periksa kesalahan turunan 01-kata -> 05-perluasan-frekuensi.

SIFAT: READ-ONLY terhadap zona kamus [01-kata & 05-perluasan-frekuensi].
       Skrip ini hanya MEMBACA keduanya dan menulis laporan ke hasil/.

Kelas kesalahan [a-e]:
  a1 kata di 01 TIDAK ada di 05  ·  a2 kata di 05 TIDAK ada di 01
  b  frek BEDA antara 01 dan 05 untuk nkey sama
  c  tier salah kelas [T1 <=10.000 · T2 <=50.000 · T3 sisanya;
     frek 999999 = penanda 'tak diketahui' -> harus T3 paling akhir]
  d  duplikat nkey dalam 05 per bahasa
  e  frek aneh [0, negatif, non-numerik]

Identitas kata = nkey [NFKD + buang tanda diakritik Mn + NFC + kolaps spasi],
sama seperti alat/uji_tahap7.py. Frek harapan 05 = frek MINIMUM di antara
baris 01 dengan nkey sama [aturan bangun_05_dari_01.py: kunci sama -> frek
terkecil menang].

Keluar: laporan  hasil/audit-05/laporan-audit-05.md  + tabel ringkas stdout.
Jalankan: python "laboratorium/audit/audit_05.py"
"""
import io
import os
import re
import glob
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ROW01 = re.compile(r"^\| \d+ \| ([^|]+) \| (\d+) \|$")
NAMA = ["burmese", "chinese", "english", "indonesian", "japanese", "khmer",
        "korean", "lao", "malay", "russian", "tagalog", "tetum", "thai",
        "vietnamese"]
KELAS = ["a1-kurang", "a2-lebih", "b-frek-beda", "c-tier-salah",
         "d-duplikat", "e-frek-aneh"]


def nkey(w):
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def tier(fr):
    """T1 <=10.000 · T2 <=50.000 · T3 sisanya · 999999 = tak-diketahui [4]."""
    if fr == 999999:
        return 4
    if fr <= 10000:
        return 1
    if fr <= 50000:
        return 2
    return 3


lapor = {}          # bahasa -> {kelas: [contoh, ...]}
hitung = {}         # bahasa -> {kelas: jumlah}
info01 = {}         # bahasa -> anomali sumber 01 [lapor-saja]
total = {k: 0 for k in KELAS}

for n in NAMA:
    hitung[n] = {k: 0 for k in KELAS}
    lapor[n] = {k: [] for k in KELAS}
    # ---- 01: nkey -> frek minimum [sumber kebenaran]
    kata01 = {}
    s01 = {"dup-nkey": 0, "frek-aneh": 0}
    for f in sorted(glob.glob(os.path.join(R, "kamus", "01-kata", "%s-*.md" % n))):
        for ln in io.open(f, encoding="utf-8", errors="ignore"):
            m = ROW01.match(ln)
            if not m:
                continue
            w, frs = m.group(1).strip(), m.group(2)
            fr = int(frs)
            k = nkey(w)
            if k in kata01:
                s01["dup-nkey"] += 1
            if fr <= 0:
                s01["frek-aneh"] += 1
            if k not in kata01 or fr < kata01[k]:
                kata01[k] = fr
    info01[n] = s01

    # ---- 05: baris mentah [urut file = urut tier]
    baris = []       # (lineno, kata, frek_atau_None, nkey, mentah)
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % n)
    for i, ln in enumerate(io.open(p, encoding="utf-8", errors="ignore"), 1):
        ln = ln.rstrip("\n")
        if not ln.strip():
            continue
        w, tab, frs = ln.rpartition("\t")
        if tab != "\t":
            baris.append((i, ln, None, nkey(ln), "non-tab"))
            continue
        fr = None
        if re.fullmatch(r"-?\d+", frs):
            fr = int(frs)
        baris.append((i, w, fr, nkey(w), frs))

    # ---- (e) frek aneh
    for i, w, fr, k, mentah in baris:
        if fr is None or fr <= 0:
            hitung[n]["e-frek-aneh"] += 1
            lapor[n]["e-frek-aneh"].append(
                "baris %d: %r frek=%r" % (i, w, mentah))

    # ---- (d) duplikat nkey dalam 05
    lihat = {}
    for i, w, fr, k, mentah in baris:
        lihat.setdefault(k, []).append((i, w, fr))
    for k, daftar in lihat.items():
        if len(daftar) > 1:
            hitung[n]["d-duplikat"] += len(daftar) - 1
            lapor[n]["d-duplikat"].append(
                "%r x%d %s" % (k, len(daftar),
                               " · ".join("baris %d %r fr=%s" % (i, w, fr)
                                          for i, w, fr in daftar)))

    # ---- (c) tier salah kelas: urutan file harus tak-menurun T1..T3+999999,
    #      dan semua 999999 harus berada di blok paling akhir
    terbesar = 0
    for i, w, fr, k, mentah in baris:
        if fr is None:
            continue
        t = tier(fr)
        if t < terbesar:
            hitung[n]["c-tier-salah"] += 1
            lapor[n]["c-tier-salah"].append(
                "baris %d: %r frek=%d tier=T%d muncul SETELAH tier lebih tinggi"
                % (i, w, fr, t))
        else:
            terbesar = t
    # 999999 harus paling akhir: tak boleh ada baris non-999999 sesudahnya
    pos999 = [i for i, w, fr, k, mentah in baris if fr == 999999]
    if pos999:
        akhir = pos999[-1]
        for i, w, fr, k, mentah in baris:
            if i > akhir and fr != 999999 and fr is not None:
                hitung[n]["c-tier-salah"] += 1
                lapor[n]["c-tier-salah"].append(
                    "baris %d: %r frek=%d NON-999999 sesudah blok 999999 "
                    "[999999 harus paling akhir]" % (i, w, fr))

    # ---- (a) & (b) cocok-kata + cocok-frek
    k05 = set(lihat)
    for k in sorted(set(kata01) - k05):
        hitung[n]["a1-kurang"] += 1
        if len(lapor[n]["a1-kurang"]) < 5:
            lapor[n]["a1-kurang"].append("%r frek01=%d" % (k, kata01[k]))
    for k in sorted(k05 - set(kata01)):
        hitung[n]["a2-lebih"] += 1
        if len(lapor[n]["a2-lebih"]) < 5:
            lapor[n]["a2-lebih"].append(
                "%r %s" % (k, " · ".join("baris %d %r" % (i, w)
                                         for i, w, fr in lihat[k][:2])))
    for k in sorted(k05 & set(kata01)):
        harap = kata01[k]
        for i, w, fr in lihat[k]:
            if fr != harap:
                hitung[n]["b-frek-beda"] += 1
                if len(lapor[n]["b-frek-beda"]) < 5:
                    lapor[n]["b-frek-beda"].append(
                        "%r: 05=%s vs 01=%d [baris %d]" % (k, fr, harap, i))

    for k in KELAS:
        total[k] += hitung[n][k]
    # contoh: maksimum 5 per kelas per bahasa
    for k in KELAS:
        lapor[n][k] = lapor[n][k][:5]

# ============================== LAPORAN ==============================
bar = "| bahasa | " + " | ".join(KELAS) + " | Σ |"
sep = "|---" * (len(KELAS) + 2) + "|"
rows = [bar, sep]
for n in NAMA:
    s = sum(hitung[n][k] for k in KELAS)
    rows.append("| %s | " % n + " | ".join(str(hitung[n][k]) for k in KELAS) +
                " | %d |" % s)
rows.append("| **TOTAL** | " + " | ".join("**%d**" % total[k] for k in KELAS) +
            " | **%d** |" % sum(total.values()))
tabel = "\n".join(rows)

contoh = []
for k in KELAS:
    contoh.append("### kelas %s [%d]" % (k, total[k]))
    ada = False
    for n in NAMA:
        if lapor[n][k]:
            ada = True
            contoh.append("- **%s**:" % n)
            for c in lapor[n][k][:5]:
                contoh.append("  - %s" % c)
    if not ada:
        contoh.append("- bersih")
    contoh.append("")

s01txt = "\n".join(
    "- %s: dup-nkey %d · frek-aneh(≤0) %d" % (n, info01[n]["dup-nkey"],
                                              info01[n]["frek-aneh"])
    for n in NAMA)

teks = """# LAPORAN AUDIT 05 — turunan 01-kata → 05-perluasan-frekuensi

Skrip: `laboratorium/audit/audit_05.py` [read-only] · identitas kata = nkey
[NFKD − diakritik Mn + NFC], sama dengan `alat/uji_tahap7.py`.
Tier: T1 ≤10.000 · T2 ≤50.000 · T3 sisanya · 999999 = 'tak diketahui' → T3
paling akhir. Frek harapan 05 = frek minimum 01 untuk nkey sama.

## Tabel kesalahan per bahasa [jumlah per kelas]

%s

## Contoh [maksimum 5 per kelas per bahasa]

%s
## Anomali sumber 01 [LAPOR SAJA — zona 01 sensitif, tidak diubah]

%s
""" % (tabel, "\n".join(contoh), s01txt)

os.makedirs(os.path.join(R, "hasil", "audit-05"), exist_ok=True)
out = os.path.join(R, "hasil", "audit-05", "laporan-audit-05.md")
io.open(out, "w", encoding="utf-8", newline="\n").write(teks)
print(tabel)
print("\nTOTAL KESELURAHAN: %d" % sum(total.values()))
print("Laporan lengkap: %s" % out)
