# -*- coding: utf-8 -*-
"""PANEN LEIPZIG-ID -> 01-kata [2026-12-18, permintaan operator].
Sumber: laboratorium/korpus/leipzig_ind_news.txt [CC BY 4.0, Leipzig] — 1,13jt kalimat.
FILTER KETAT [anti-junk berita]: token huruf murni [huruf saja, tanpa digit/simbol],
len >= 3, kemunculan >= 2 di seluruh korpus [buang typo/one-off/onomatope],
bukan kata umum Indonesia yang sudah ada [anti-dobel nkey].
Output: laboratorium/sumber/kata-indonesian-leipzig.txt [satu kata per baris] +
tambahan DICT di bangun_01_semua.py [via patch manual setelah run].
Idempoten: nol tambahan bila sudah terpasang semua."""
import io, os, re, glob, unicodedata
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEIPZIG = os.path.join(R, "laboratorium", "korpus", "leipzig_ind_news.txt")
KELUAR = os.path.join(R, "laboratorium", "sumber", "kata-indonesian-leipzig.txt")


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def muat_01():
    k = set()
    for f in glob.glob(os.path.join(R, "kamus", "01-kata", "indonesian-*.md")):
        for l in io.open(f, encoding="utf-8", errors="ignore"):
            m = re.match(r"^\| \d+ \| ([^|]+) \|", l)
            if m:
                k.add(nkey(m.group(1)))
    return k


def main():
    print("membaca Leipzig (1,13jt kalimat)...")
    hitung = Counter()
    for ln in io.open(LEIPZIG, encoding="utf-8", errors="ignore"):
        for w in re.findall(r"[^\W\d_]+", ln, re.UNICODE):
            if len(w) >= 3 and w.isalpha():
                hitung[w.lower()] += 1
    kunci01 = muat_01()
    # filter akhir: frek >= 2 [buang typo/one-off] + belum ada di 01
    baru = sorted(k for k, v in hitung.items() if v >= 2 and nkey(k) not in kunci01)
    ada = set()
    if os.path.isfile(KELUAR):
        ada = {l.strip() for l in io.open(KELUAR, encoding="utf-8") if l.strip()}
    baru = [k for k in baru if k not in ada]
    if baru:
        with io.open(KELUAR, "a", encoding="utf-8", newline="\n") as f:
            for k in baru:
                f.write(k + "\n")
    print("total kandidat leipzig (frek>=2, bukan-01): %d | baru ditulis: %d" % (len(baru) + len(ada), len(baru)))
    print("contoh:", baru[:10])
    print("\nLANGKAH BERIKUT: tambah 'kata-indonesian-leipzig.txt' ke DICT indonesian di bangun_01_semua.py, lalu jalankan rantai.")


if __name__ == "__main__":
    main()
