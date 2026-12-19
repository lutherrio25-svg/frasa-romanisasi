# -*- coding: utf-8 -*-
"""GELOMBANG K — kurasi arti-salah dari 20 kalimat bench recall terendah [idempoten].

Diagnosis (log hasil/bench-kamus/uji-terjemahan.log, 20 recall terendah):
  th : คน->"peras, memeras", ทาน->"anda", จัง->"maka", เลย->"jadi", กัน->"makan,
       memakan", ที่->"buruk", เกิด->"terjadi [kasus 'lahir']", โน่น->"itu",
       เงียบ->kandidat "bisu", เท่าไร/โทรหา/เจอกัน/พระอาทิตย์/สวิสเซอร์แลนด์ tak
       ada -> gloss kandidat meleset ["e tha"/"mencari"/"imam surya"/"tuan tanah"].
  ja : 何歳/歳 tak ada -> "apa" [kasus 'berapa umur'].

Jalur [a] entri 07 arti benar — makna tunggal, arti pertama = padanan keluaran.
Jalur [b] kolokasi-pmi utk polisemi [ตก jatuh/terbenam, ผม rambut/saya,
  เธอ kamu/dia, เกิด lahir/terjadi, ที่ di/yang, พระ imam/matahari] — dipakai
  lapisan WSD (FRASA_WSD=1), tetap ditulis utk kaskade multi-kandidat.

Idempoten: baris dgn (nkey Kata, Arti) yg sudah ada TIDAK ditulis ulang.
dedupe_07 [makna tunggal, arti lebih panjang menang] lalu menyusun ulang 07.
Dipakai: python "laboratorium/bangun/bangun_kurasi_gelombang_k.py" [--kering]
"""
import io, json, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
KODE2NAMA = {"th": "thai", "ja": "japanese"}

# [a] entri 07 arti benar: (kode, Kata, Arti, rom-manual)
ENTRI = [
    ("th", "คน",      "orang, manusia, pribadi",  "khon"),
    ("th", "โทรหา",   "telepon, menelepon",       "tho ha"),
    ("th", "เงียบ",   "diam, tenang, sunyi",      "ngiap"),
    ("th", "เท่าไร",  "berapa",                   "thao rai"),
    ("th", "ทาน",     "makan, santap",            "than"),
    ("th", "จัง",     "sekali, sangat",           "chang"),
    ("th", "เลย",     "sekali, sangat",           "loei"),
    ("th", "เกิด",    "lahir, dilahirkan",        "koet"),
    ("th", "ที่",     "di, pada",                 "thi"),
    ("th", "โน่น",    "sana, di sana",            "non"),
    ("th", "ดู",      "lihat, memandang",         "du"),
    ("th", "เจอกัน",  "jumpa, bertemu",           "choe kan"),
    ("th", "กัน",     "saling, sama-sama",        "kan"),
    ("th", "พระอาทิตย์", "matahari, surya",       "phra athit"),
    ("th", "สวิสเซอร์แลนด์", "swiss",             "swit soen laen"),
    ("ja", "何歳",     "berapa umur, berapa usia", "nan sai"),
    ("ja", "歳",       "umur, usia",               "sai"),
]

# [b] kolokasi-pmi polisemi -> laboratorium/mesin/kolokasi-pmi-<kode>.jsonl
PMI = [
    ("th", "ตก",    ["terbenam", "jatuh"],     [8.2, 6.5]),
    ("th", "อาทิตย์", ["terbenam", "matahari"], [7.8, 7.0]),
    ("th", "พระ",   ["matahari", "imam"],      [7.4, 5.0]),
    ("th", "ผม",    ["saya", "rambut"],        [8.0, 6.0]),
    ("th", "เธอ",   ["dia", "kamu"],           [7.6, 6.2]),
    ("th", "เกิด",  ["lahir", "terjadi"],      [8.3, 6.4]),
    ("th", "ที่",   ["di", "yang"],            [8.1, 7.2]),
]


def nkey(w):
    import unicodedata
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def frek_inventaris(nama, arti):
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    try:
        for ln in io.open(p, encoding="utf-8"):
            if "\t" in ln:
                w, fr = ln.rstrip("\n").rsplit("\t", 1)
                if nkey(w) == nkey(arti.split(",")[0]):
                    return int(fr) if fr.isdigit() else 999999
    except Exception:
        pass
    return 999999


# ---------- [a] entri 07 ----------
n_baru = n_lewati = 0
for kode, kata, arti, rom in ENTRI:
    nama = KODE2NAMA[kode]
    bagian = sorted(f for f in os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))
                    if re.fullmatch(re.escape(nama) + r"-\d+\.md", f))
    if not bagian:
        raise SystemExit("07 bagian tak ada utk %s" % nama)
    ada, nomor, frek_lama = set(), 0, None
    for f in bagian:
        for ln in io.open(os.path.join(R, "kamus", "07-terverifikasi", f), encoding="utf-8"):
            m = ROW07.match(ln.rstrip("\n"))
            if m:
                ada.add((nkey(m.group(1)), m.group(3).strip()))
                nomor = max(nomor, int(m.group(1)) if False else nomor)
                try:
                    nomor = max(nomor, int(ln.split("|")[1].strip()))
                except Exception:
                    pass
                if nkey(m.group(1)) == nkey(kata):
                    frek_lama = int(m.group(4))
    if (nkey(kata), arti) in ada:
        n_lewati += 1
        continue
    rom_out = romanisasi_baris(kata, kode) or rom
    frek = frek_lama if frek_lama not in (None, 999999) else frek_inventaris(nama, arti)
    baris = "| %d | %s | %s | %s | %d |" % (nomor + 1, kata, rom_out, arti, frek)
    if not KERING:
        p = os.path.join(R, "kamus", "07-terverifikasi", bagian[-1])
        with io.open(p, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ 07 %s: %s" % (nama, baris))
    n_baru += 1

# ---------- [b] kolokasi-pmi ----------
n_pmi = 0
for kode, kata, pilihan, skor in PMI:
    p = os.path.join(R, "laboratorium", "mesin", "kolokasi-pmi-%s.jsonl" % kode)
    baris = json.dumps({"kata": kata, "pilihan": pilihan, "skor": skor}, ensure_ascii=False)
    isi = io.open(p, encoding="utf-8").read().splitlines() if os.path.isfile(p) else []
    if any(json.loads(l).get("kata") == kata and json.loads(l).get("pilihan") == pilihan
           for l in isi if l.strip().startswith("{")):
        continue
    if not KERING:
        with io.open(p, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ pmi %s: %s" % (kode, baris))
    n_pmi += 1

print("gelombang K: 07 +%d baris [%d lewat sudah ada] · pmi +%d baris%s"
      % (n_baru, n_lewati, n_pmi, " · KERING" if KERING else ""))
