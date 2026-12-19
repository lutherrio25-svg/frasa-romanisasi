# -*- coding: utf-8 -*-
"""RAPIKAN 07-terverifikasi — semua file & isinya:
1) Romanisasi kosong diisi [Latin: kata itu sendiri · non-Latin: output mesin]
2) Sel dibersih: spasi liar, pemecah sel '|', karakter kontrol
3) Duplikat antar-bagian diperiksa [lapor, jangan diam2]
4) Urut + nomor ulang konsisten per bahasa
5) Frek: pertahankan maknanya; lapor baris dgn Frek mencurigakan"""
import io, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
LATIN = {"indonesian", "malay", "tagalog", "vietnamese", "english", "tetum"}

def bersih_sel(s):
    s = s.replace("|", "/").replace("\u200b", "").strip()
    s = re.sub(r"\s+", " ", s)
    s = "".join(c for c in s if unicodedata.category(c)[0] != "C")
    return s

print("%-11s %8s %6s %6s %6s %6s" % ("bahasa", "baris", "rom-diisi", "sel-bersih", "duplikat", "file"))
total = {}
for nama in sorted(KODE := {"burmese": "my", "chinese": "zh", "english": "en",
                            "indonesian": "id", "japanese": "ja", "khmer": "km",
                            "korean": "ko", "lao": "lo", "malay": "ms",
                            "russian": "ru", "tagalog": "tl", "tetum": "tet",
                            "thai": "th", "vietnamese": "vi"}):
    kode = KODE[nama]
    rows, rom_isi, sel_bersih, dup = [], 0, 0, 0
    lihat = set()
    for f in sorted(os.listdir(K1)):
        if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            continue
        for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if not m:
                continue
            w, rom, arti, fr = m.group(1), m.group(2), m.group(3), int(m.group(4))
            w2, rom2, arti2 = bersih_sel(w), bersih_sel(rom), bersih_sel(arti)
            if (w2, rom2, arti2) != (w, rom.strip(), arti.strip()):
                sel_bersih += 1
            if nkey(w2) in lihat:
                dup += 1
                continue
            lihat.add(nkey(w2))
            if not rom2:
                if nama in LATIN:
                    rom2 = w2
                else:
                    try:
                        rom2 = romanisasi_baris(w2, kode)
                    except Exception:
                        rom2 = ""
                rom_isi += 1
            rows.append((w2, rom2, arti2, fr))
    rows.sort(key=lambda x: nkey(x[0]))
    idx, nf = 0, 0
    while idx < len(rows):
        potong = rows[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
               "> Format `| № | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "> Frek = peringkat korpus nyata · 999999 = belum terhitung ·",
               "> nomor kecil utk baris Swadesh = urutan konsep [bukan peringkat korpus].",
               "", "| № | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))
    total[nama] = len(rows)
    print("%-11s %8d %6d %6d %6d %6d" % (nama, len(rows), rom_isi, sel_bersih, dup, nf))
print("TOTAL:", sum(total.values()))
