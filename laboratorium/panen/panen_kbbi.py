# -*- coding: utf-8 -*-
"""PANEN KBBI VI -> 01-kata/indonesian [daftar KATA saja].

SUMBER: github.com/Definisi/kbbi kbbi_v6_data.json [194.692 entri,
ekstraksi APK resmi v6.1.0].
LISENSI: (c) Badan Pengembangan dan Pembinaan Bahasa — dilarang KOMERSIAL
[UU 28/2014]. Karena itu repo ini HANYA mengambil DAFTAR KATA [kata ·
turunan · varian] — definisi/contoh/etimologi TIDAK disalin ke mana pun.
Pengguna bertanggung jawab atas penggunaannya.

Idempoten: kata yang sudah ada di 01 [frek nyata] dipertahankan; kata baru
diberi Frek 999999 [belum terhitung korpus]."""
import io, os, json, re, unicodedata
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def nkey(w):
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| (\d+) \|$")

sudah = {}
p01 = os.path.join(R, "kamus", "01-kata")
for f in sorted(os.listdir(p01)):
    if re.fullmatch(r"indonesian-\d+\.md", f):
        for ln in io.open(os.path.join(p01, f), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if m:
                sudah[nkey(m.group(1))] = (m.group(1).strip(), int(m.group(2)))

kbbi = json.load(io.open(os.path.join(R, "laboratorium", "sumber", "kbbi", "kbbi_v6_data.json"), encoding="utf-8"))
kata_baru = {}
n_entri = 0
for e in kbbi:
    n_entri += 1
    kandidat = [e.get("kata", "")]
    for t in ("turunan", "varian", "dasar"):
        v = e.get(t) or []
        if isinstance(v, list):
            kandidat += v
    for w in kandidat:
        w = (w or "").strip()
        if not w or len(w) < 2 or not any(c.isalnum() for c in w):
            continue
        if re.search(r"[A-Z]", w[1:]):      # sengkalan camelCase/akronim aneh
            continue
        k = nkey(w)
        if k not in sudah and k not in kata_baru:
            kata_baru[k] = w
print("entri KBBI %d · kata baru %d · sudah ada %d" % (n_entri, len(kata_baru), len(sudah)))

# gabung + urut + tulis ulang
semua = [(w, fr) for w, fr in sudah.values()] + [(w, 999999) for w in kata_baru.values()]
semua.sort(key=lambda x: (x[1], nkey(x[0])))
for f in [f for f in os.listdir(p01) if re.fullmatch(r"indonesian-\d+\.md", f)]:
    os.remove(os.path.join(p01, f))
idx = 0
for i in range(0, len(semua), 49999):
    pot = semua[i:i+49999]
    out = ["# indonesian — daftar KATA LENGKAP, bagian %d" % (i // 49999 + 1), "",
           "> Format `| № | Kata | Frek |` · Frek = rangking korpus · 999999 =",
           "> dari KBBI VI [belum terhitung korpus]. Sumber: inventaris korpus +",
           "> KBBI VI [github.com/Definisi/kbbi — (c) Badan Bahasa, NON-KOMERSIAL;",
           "> hanya daftar kata yang diambil, definisi tidak disalin].",
           "", "| № | Kata | Frek |", "|---|---|---|"]
    for j, (w, fr) in enumerate(pot, i + 1):
        out.append("| %d | %s | %d |" % (j, w, fr))
    io.open(os.path.join(p01, "indonesian-%d.md" % (i // 49999 + 1)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("indonesian ditulis ulang: %d kata, %d bagian" % (len(semua), -(-len(semua) // 49999)))
