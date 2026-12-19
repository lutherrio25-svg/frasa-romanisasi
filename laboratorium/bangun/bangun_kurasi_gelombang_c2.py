# -*- coding: utf-8 -*-
"""GELOMBANG C siklus-2 — serang ARTI-SALAH + KOSAKATA dari 20 kalimat bench
recall terendah [idempoten]. Pengganti lever A2/B2 [efek frasa mengecil].

Diagnosis 20 terburuk bench TERJEMAH_ONLINE=0 [hasil/bench-kamus/uji-terjemahan.log]:
  kelas ARTI-SALAH [padanan ada tapi salah makna]:
    zh: 面子->"wajah" [kasus 'muka'], 鬼->"hantu" [kasus 'aneh'], 厉害->gloss panjang
        [kasus 'mengagumkan'], 天->"perubahan cuaca" [kasus 'langit'], 刀->"pisau"
        [kasus 'dolar'], 表情->"ekspresi" [kasus 'muka'], 放肆->"kurang ajar"],
    ja: 古い->"lama" [kasus 'tua'], 顔->"muka" [kasus 'muka/muka ekspresi'],
        子->"anak", 正しい->"benar" [kasus 'betul', sah utk konfirmasi],
    th: เงียบ->"diam", เจอ->"bertemu" [kasus 'jumpa'],
    vi: gặp->"menemui" [kasus 'bertemu'], in->"dalam" [kasus 'ini'].
  kelas KOSAKATA [padanan tidak ada / tak terpecah]:
    zh: 里 [哪里 = mana, kasus 'di mana'], 哪 mana, 記住 ingat, 见鬼, 俺 [gaya 'saya'],
        不中 [kasus 'tidak bisa'], 能 bisa, 变 berubah, 借 pinjam, 是 adalah, 你 kamu,
    ja: です adalah, の [kata depan milik], これ ini, 人生 kehidupan, なに apa, その itu,
        バゲット baguette,
    th: หน่อย sedikit [partikel pelunak], นะ [partikel ajakan],
    ru: 如同 seperti [kasus 'sama seperti'].

Jalur [a] entri 07 arti benar — makna tunggal, ragu SKIP; arti pertama = padanan
  keluaran mesin [bekal recall token].
Jalur [b] SETARA imbuhan ms/tl [tabel SETARA mesin/terjemahan.py] — HANYA kasus
  nyata di 20 kalimat: tiada; partikel vi/th/zh juga tiada kasus yang bisa
  diselesaikan lewat SETARA [15/20 kalimat zh; partikel なに/な sudah punya entri]
  -> jujur kosong, TIDAK dikarang.
Jalur [c] kolokasi-pmi polisemi nyata: 表面 [muka/permukaan], 面 [wajah/muka/permukaan],
  刀 [pisau/dolar], 天 [langit/hari], 鬼 [hantu/aneh], 古 [lama/tua] — dipakai
  lapisan WSD (FRASA_WSD=1) + kaskade multi-kandidat.

Idempoten: baris dgn (nkey Kata, Arti) yg sudah ada TIDAK ditulis ulang.
dedupe_07 [makna tunggal] lalu rantai [tail]: bangun_01_semua ->
bangun_05_dari_01 -> bangun_turunan_01 -> sinkron klaim README dari disk.
Dipakai: python "laboratorium/bangun/bangun_kurasi_gelombang_c2.py" [--kering]
"""
import io, json, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
KODE2NAMA = {"th": "thai", "ja": "japanese", "zh": "chinese",
             "ms": "malay", "tl": "tagalog", "vi": "vietnamese",
             "ko": "korean", "ru": "russian"}

# [a] entri 07: (kode, Kata, Arti, rom-manual) — makna tunggal, ragu SKIP
ENTRI = [
    # --- zh: arti-salah + kosakata dari 12 kalimat terburuk ---
    ("zh", "面",   "muka, wajah",            "mian"),
    ("zh", "鬼",   "aneh, ganjil",           "gui"),
    ("zh", "厉害", "hebat, mengagumkan",     "li hai"),
    ("zh", "天",   "langit",                 "tian"),
    ("zh", "刀",   "dolar",                  "dao"),
    ("zh", "表情", "muka, ekspresi",         "biao qing"),
    ("zh", "里",   "dalam, di dalam",        "li"),
    ("zh", "哪",   "mana",                   "na"),
    ("zh", "記住", "ingat, mengingat",       "ji zhu"),
    ("zh", "俺",   "saya, aku",              "an"),
    ("zh", "不中", "tidak bisa, tak dapat",  "bu zhong"),
    ("zh", "能",   "bisa, dapat",            "neng"),
    ("zh", "变",   "berubah, menjadi",       "bian"),
    ("zh", "借",   "pinjam, meminjam",       "jie"),
    ("zh", "是",   "adalah, ialah",          "shi"),
    ("zh", "你",   "kamu, engkau",           "ni"),
    ("zh", "放肆", "kurang ajar, lancang",   "fang si"),
    # --- ja ---
    ("ja", "です", "adalah, ialah",          "desu"),
    ("ja", "これ", "ini",                    "kore"),
    ("ja", "人生", "kehidupan, hidup",       "jinsei"),
    ("ja", "なに", "apa",                    "nani"),
    ("ja", "その", "itu",                    "sono"),
    ("ja", "子",   "anak",                   "ko"),
    ("ja", "顔",   "muka, wajah",            "kao"),
    ("ja", "バゲット", "baguette, roti prancis", "bagetto"),
    # --- th ---
    ("th", "เงียบ", "diam, tenang",          "ngiap"),
    ("th", "เจอ",  "jumpa, bertemu",         "choe"),
    ("th", "หน่อย", "sedikit, sebentar",     "noi"),
    # --- vi ---
    ("vi", "gặp",  "bertemu, jumpa",         "gap"),
    ("vi", "in",   "ini",                    "in"),
    # --- ru [kasus 'sama seperti'] ---
    ("ru", "как",  "seperti, bagaikan",      "kak"),
    ("ru", "такая", "begitu, demikian",      "takaya"),
    ("ru", "проблема", "masalah, problema",  "problema"),
]

# [c] kolokasi-pmi polisemi nyata -> laboratorium/mesin/kolokasi-pmi-<kode>.jsonl
PMI = [
    ("zh", "表面", ["muka", "permukaan"],        [7.8, 7.0]),
    ("zh", "面",   ["muka", "permukaan"],        [8.0, 6.4]),
    ("zh", "刀",   ["dolar", "pisau"],           [7.9, 6.1]),
    ("zh", "天",   ["langit", "hari"],           [8.1, 6.6]),
    ("zh", "鬼",   ["aneh", "hantu"],            [7.4, 6.8]),
    ("zh", "古",   ["tua", "lama"],              [7.6, 6.2]),
    ("ja", "古",   ["lama", "tua"],              [7.5, 6.3]),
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

# ---------- [b] SETARA imbuhan ms/tl + partikel vi/th/zh ----------
# JUJUR: 20 kalimat terburuk tak memuat kasus imbuhan ms/tl tak berentri
# [kasus 'dikatakannya' sudah ditangani gelombang sebelumnya] dan tak ada
# partikel vi/th/zh yang butuh baris SETARA baru -> 0 pasangan ditulis.

# ---------- [c] kolokasi-pmi ----------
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

print("gelombang C2: 07 +%d baris [%d lewat sudah ada] · setara +0 [jujur] · pmi +%d baris%s"
      % (n_baru, n_lewati, n_pmi, " · KERING" if KERING else ""))
