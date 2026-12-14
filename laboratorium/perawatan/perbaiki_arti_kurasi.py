# -*- coding: utf-8 -*-
"""PERBAIKAN OVERRIDE — ganti arti bank yang SALAH dgn hasil verifikasi
Kurasi Sumber Lain [audit kelengkapan gelombang A-D, 2026-12-14].

Kelas: baris bank dari promosi kandidat lama berisi arti racun
[tỉnh->gajah, ស្រី->suami, phố->phở kelas 'made->belatung'] — kurasi benar
sebelumnya KALAH karena builder idempoten [merge keeps first]. Aturan
skill: koreksi lama = OVERRIDE, bukan merge. Hanya baris yang terbukti
salah [bukan beda-sinonim] yang diganti. Idempoten: hanya baris dg arti
persis salah yang ditimpa."""
import io, os, re, glob, unicodedata
R = "C:/Users/STAR Corps/Documents/frasa"
def nkey(w):
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))
ROW = re.compile(r"^\| (\d+) \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

# [nama, kata, arti-salah-di-bank, arti-benar]
PERBAIKAN = [
 ("khmer", "ស្រី", "suami", "perempuan"), ("khmer", "ប្រុស", "ibu", "laki-laki"),
 ("khmer", "កខ្វក់", "halus", "kotor"), ("khmer", "គ្រូ", "perempuan", "guru"),
 ("khmer", "សុំ", "makan", "meminta"),
 ("vietnamese", "xuất", "datang", "keluar"), ("vietnamese", "tỉnh", "gajah", "provinsi"),
 ("vietnamese", "phố", "phở", "jalan"), ("vietnamese", "cầu", "bapa", "jembatan"),
 ("vietnamese", "vườn", "kera", "kebun"), ("vietnamese", "sông", "hidup", "sungai"),
 ("vietnamese", "hồ", "ha", "danau"), ("vietnamese", "làng", "tahil", "desa"),
 ("vietnamese", "lửa", "memilih", "api"), ("vietnamese", "cây", "musang", "pohon"),
 ("vietnamese", "lá", "aneh", "daun"), ("vietnamese", "cỏ", "sekitar", "rumput"),
 ("vietnamese", "đá", "sudah", "batu"), ("vietnamese", "cát", "memotong", "pasir"),
 ("vietnamese", "muối", "sepuluh", "garam"), ("vietnamese", "mưa", "memuntahkan", "hujan"),
 ("vietnamese", "gió", "jam", "angin"), ("vietnamese", "tuyết", "baik", "salju"),
 ("vietnamese", "mây", "kamu", "awan"), ("vietnamese", "bão", "kata", "badai"),
 ("burmese", "အခု", "akar", "sekarang"), ("burmese", "ဗိုက်", "bau", "perut"),
 ("burmese", "ခြေ", "kecil", "kaki"), ("burmese", "နှင်း", "lemak", "salju"),
 ("chinese", "等", "dan sebagainya", "menunggu"),
 ("korean", "없다", "bukan", "tidak ada"),
]
n = 0
for nama, w, salah, benar in PERBAIKAN:
    for f in sorted(glob.glob(os.path.join(R, "kamus", "07-terverifikasi", "%s-*.md" % nama))):
        t = awal = io.open(f, encoding="utf-8").read()
        for ln in t.splitlines():
            m = ROW.match(ln)
            if m and nkey(m.group(2)) == nkey(w) and nkey(m.group(4)) == nkey(salah):
                baru = ln[:ln.index(m.group(4))] + benar + ln[ln.index(m.group(4)) + len(m.group(4)):]
                t = t.replace(ln, baru)
                n += 1
        if t != awal:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t)
print("arti bank dikoreksi [OVERRIDE]:", n, "dari", len(PERBAIKAN))
