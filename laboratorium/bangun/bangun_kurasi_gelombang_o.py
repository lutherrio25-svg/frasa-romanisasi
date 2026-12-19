# -*- coding: utf-8 -*-
"""GELOMBANG O — peningkatan 07 dari pool sisa [idempoten].

Sumber kandidat sisa, dikurasi manual dgn pengetahuan kurator:
  - hasil/review-pengetahuan/*.txt [verdicts.json belum terpakai: lo/ms/vi]
  - kamus/03-arti-dan-bukti/mesin/padanan-kandidat-{english,russian,thai,
    tagalog,khmer,chinese,vietnamese}-*.jsonl [glosa, top-frek, belum di 07]
  - hasil/review-{japanese,russian}.json sisa
Aturan: arti BENAR + makna tunggal -> tulis ke 07 [format
`| № | Kata | Romanisasi | Arti | Frek |` · rom=romanisasi_baris ·
frek=inventaris 05 · ragu SKIP [contoh salah: made->belatung] ·
kata meta/infleksi/proper obscure = SKIP · nkey sudah ada di 07 = SKIP].
Entri kurasi: entri_gelombang_o.txt [baris `kode|kata|arti`].

Idempoten: baris (nkey Kata) yang sudah ada TIDAK ditulis ulang.
Dipakai: python "laboratorium/bangun/bangun_kurasi_gelombang_o.py" [--kering]
"""
import io, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
KODE2NAMA = {"en": "english", "ja": "japanese", "ms": "malay",
             "ru": "russian", "th": "thai", "tl": "tagalog", "vi": "vietnamese"}


def nkey(w):
    w = w.replace("\u200b", "").strip().lower()
    w = unicodedata.normalize("NFKD", w)
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def frek_inv(nama, kata):
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    try:
        for ln in io.open(p, encoding="utf-8"):
            if "\t" in ln:
                w, fr = ln.rstrip("\n").rsplit("\t", 1)
                if nkey(w) == nkey(kata) and fr.isdigit():
                    return int(fr)
    except Exception:
        pass
    return 999999


ENTRI = []
path_entri = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entri_gelombang_o.txt")
for ln in io.open(path_entri, encoding="utf-8"):
    ln = ln.strip()
    if not ln or ln.startswith("#"):
        continue
    kode, kata, arti = ln.split("|", 2)
    ENTRI.append((kode.strip(), kata, arti))

per_bahasa = {}
n_baru = n_lewati = 0
for kode, kata, arti in ENTRI:
    nama = KODE2NAMA[kode]
    d07 = os.path.join(R, "kamus", "07-terverifikasi")
    bagian = sorted(f for f in os.listdir(d07)
                    if re.fullmatch(re.escape(nama) + r"-\d+\.md", f))
    if not bagian:
        raise SystemExit("07 bagian tak ada utk %s" % nama)
    ada = set()
    no_max = 0
    for f in bagian:
        for ln in io.open(os.path.join(d07, f), encoding="utf-8"):
            m = ROW07.match(ln.rstrip("\n"))
            if m:
                ada.add(nkey(m.group(1)))
                no = int(ln.split("|")[1])
                if no > no_max:
                    no_max = no
    if nkey(kata) in ada:
        n_lewati += 1
        continue
    rom_out = romanisasi_baris(kata, kode) or ""
    frek = frek_inv(nama, kata)
    baris = "| %d | %s | %s | %s | %d |" % (no_max + 1, kata, rom_out, arti, frek)
    if not KERING:
        with io.open(os.path.join(d07, bagian[-1]), "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ 07 %s: %s" % (nama, baris))
    per_bahasa[nama] = per_bahasa.get(nama, 0) + 1
    n_baru += 1

print("gelombang O: 07 +%d baris [%d lewat sudah ada]%s"
      % (n_baru, n_lewati, " · KERING" if KERING else ""))
print("per bahasa:", per_bahasa)
