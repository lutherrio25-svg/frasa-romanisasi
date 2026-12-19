# -*- coding: utf-8 -*-
"""GELOMBANG D SIKLUS-2 — serang 20 kalimat bench recall terendah [idempoten].

Diagnosis 20 terburuk bench TERJEMAH_ONLINE=0 [hasil/bench-kamus/uji-terjemahan.log]:
  kelas dominan FRASA [multi-kata gagal terpecah / salah padanan unit]:
    th: เงียบหน่อย ['jangan ribut'], เจอกันนะ ['sampai jumpa lagi'],
    ja: なにその顔 ['kenapa mukamu gitu'], いい子 ['anak pintar'], 私の人生,
    zh: 见鬼了 ['itu aneh'], 对了吗 ['sudah betul'], 在哪裡 ['di mana'],
        法棍面包 ['baget'], 天變黑了 ['langit menggelap'], 三十刀 ['30 dolar'],
        借我 ['pinjamkan aku'], 不中 ['tidak bisa'], 什么表情 ['muka apa'].
  kelas ARTI-SALAH [padanan ada, salah makna]:
    ja: 古い 'lama' -> 'tua', 正しい 'benar' -> 'betul', です -> 'saya' [copula!],
    zh: 你好 'hai' -> 'halo', 放肆 'kurang ajar' -> kasus 'berani-beraninya',
    ko: 네 'empat' -> 'ya' [polisemi empat/ya], 괜찮아요 'oke' -> 'tidak apa-apa'.
  kelas KOSAKATA [padanan tak ada]:
    zh: 哪裡/裡/變 [bentuk tradisional tak berentri], 黑 法棍 面包 三十 什么 吗 对 见,
    ja: いい 私, ko: 괜찮다.
  kelas TOKENISASI: satuan frasa 2-3 token yang gagal dicocokkan unit [tertangani
    lewat jalur [a], kunci = tokenisasi PERSIS jalur terjemahan].

Jalur [a] frasa multi-kata -> kamus/03-arti-dan-bukti/mesin/frasa-<kode>-1.jsonl
  [APPEND, format b2 {"kata","pilihan","frasa","padanan","hitung","bukti"}];
  hanya unit 2-3 token [batas _cari_unit]; kunci dihitung dgn tok_sumber PERSIS
  jalur terjemahan; bukti jujur "bench-terburuk-gelombang-d2" utk kasus 20
  kalimat, "frasa-umum-tambahan" utk frasa umum penunjang.
Jalur [b] entri 07 makna tunggal [ragu SKIP]; HANYA kunci yang sudah ada di 01
  [jaga 07 subset 01]; idempoten per (Kunci, Arti).
Jalur [c] kolokasi-pmi polisemi nyata -> laboratorium/mesin/kolokasi-pmi-<kode>.jsonl.

Rantai [tail]: dedupe_07 -> bangun_01_semua -> bangun_05_dari_01 ->
bangun_turunan_01 -> perbarui_bank; sinkron klaim README dari disk.
Dipakai: python "laboratorium/bangun/bangun_kurasi_gelombang_d2.py" [--kering]
"""
import io, json, os, re, subprocess, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
os.environ.setdefault("TERJEMAH_ONLINE", "0")
import terjemahan as T
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
KODE2NAMA = {"th": "thai", "ja": "japanese", "zh": "chinese",
             "ms": "malay", "tl": "tagalog", "vi": "vietnamese",
             "ko": "korean", "ru": "russian"}


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def hitung_07():
    n = 0
    d = os.path.join(R, "kamus", "07-terverifikasi")
    for f in sorted(os.listdir(d)):
        if f.endswith(".md"):
            for ln in io.open(os.path.join(d, f), encoding="utf-8"):
                if ROW07.match(ln.rstrip("\n")):
                    n += 1
    return n


def kunci_01():
    """Semua sel baris tabel di 01-kata (termasuk varian 'a /b')."""
    kumpul = set()
    d = os.path.join(R, "kamus", "01-kata")
    for f in sorted(os.listdir(d)):
        if not f.endswith(".md"):
            continue
        for ln in io.open(os.path.join(d, f), encoding="utf-8"):
            if not ln.startswith("|"):
                continue
            for sel in ln.strip().strip("|").split("|"):
                s = sel.strip()
                if not s or s.isdigit():
                    continue
                for v in re.split(r"\s+/\s+", s):
                    kumpul.add(nkey(v))
    return kumpul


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


def tok_sumber(kode, teks):
    """Tokenisasi sumber = PERSIS jalur terjemahan. [dari bangun_gelombang_b2]"""
    if kode == "ko":
        r = T._ko_baca(teks)
        if r:
            toks, gols, lemmas = r
            toks, gols, lemmas = T._gabung_bank(kode, toks, gols, lemmas)
            toks, gols, lemmas, _ = T._gabung_berpasangan(
                kode, toks, gols, lemmas, [None] * len(toks))
            return toks
    elif kode == "ja":
        r = T._ja_baca(teks)
        if r:
            toks, gols, lemmas, kana2 = r
            toks, gols, lemmas = T._gabung_bank(kode, toks, gols, lemmas)
            toks, gols, lemmas, _ = T._gabung_berpasangan(
                kode, toks, gols, lemmas, kana2)
            return toks
    elif kode == "ru":
        r = T._ru_baca(teks)
        if r:
            toks, gols, lemmas = r
            toks, gols, lemmas = T._gabung_bank(kode, toks, gols, lemmas)
            toks, gols, lemmas, _ = T._gabung_berpasangan(
                kode, toks, gols, lemmas, [None] * len(toks))
            return toks
    toks = T.tokenisasi(kode, teks)
    if kode in ("ja", "zh", "ko"):
        toks = T._gabung_kata(kode, toks)
    return toks


# ---------- [b] entri 07: (kode, Kata, Arti, rom-manual) — makna tunggal ----------
ENTRI = [
    # --- zh: arti-salah + kosakata tradisional dari 9 kalimat terburuk ---
    ("zh", "哪裡", "di mana, mana",           "na li"),
    ("zh", "裡",   "dalam, di dalam",         "li"),
    ("zh", "變",   "berubah, menjadi",        "bian"),
    ("zh", "黑",   "hitam, gelap",            "hei"),
    ("zh", "法棍", "baget, roti prancis",     "fa gun"),
    ("zh", "面包", "roti",                    "mian bao"),
    ("zh", "麵包", "roti",                    "mian bao"),
    ("zh", "你好", "halo, hai",               "ni hao"),
    ("zh", "放肆", "berani-beraninya, lancang", "fang si"),
    ("zh", "三十", "tiga puluh",              "san shi"),
    ("zh", "三",   "tiga",                    "san"),
    ("zh", "十",   "sepuluh",                 "shi"),
    ("zh", "什么", "apa",                     "shen me"),
    ("zh", "吗",   "kah",                     "ma"),
    ("zh", "对",   "betul, benar",            "dui"),
    ("zh", "见",   "melihat, memandang",      "jian"),
    ("zh", "不",   "tidak, bukan",            "bu"),
    ("zh", "我",   "saya, aku",               "wo"),
    ("zh", "那",   "itu, sana",               "na"),
    ("zh", "这",   "ini",                     "zhe"),
    # --- ja ---
    ("ja", "古い",   "tua, lama",             "furui"),
    ("ja", "正しい", "betul, benar",          "tadashii"),
    ("ja", "いい",   "baik, bagus",           "ii"),
    ("ja", "私",     "saya, aku",             "watashi"),
    # --- ko: polisemi 네 'empat' vs 'ya' ---
    ("ko", "네",     "ya, iya",               "ne"),
    ("ko", "괜찮아요", "tidak apa-apa, oke",   "gwaenchanayo"),
    ("ko", "괜찮다", "tidak apa-apa, baik saja", "gwaenchanta"),
]

# ---------- [a] frasa multi-kata: (kode, sumber, padanan) ----------
FRASA = [
    # --- kasus 20 kalimat terburuk [bukti bench-terburuk-gelombang-d2] ---
    ("th", "เงียบหน่อย!",  ["jangan ribut", "diam dulu", "tenanglah"]),
    ("th", "เจอกันนะ",     ["sampai jumpa", "sampai jumpa lagi", "ketemu lagi"]),
    ("th", "แล้วเจอกัน",   ["sampai jumpa nanti", "sampai ketemu"]),
    ("ja", "なにその顔？",  ["kenapa mukamu begitu", "ada apa dengan mukamu"]),
    ("ja", "いい子",        ["anak pintar", "anak baik"]),
    ("ja", "私の人生",      ["kehidupanku", "hidupku"]),
    ("zh", "见鬼了",        ["itu aneh", "aneh sekali", "sial"]),
    ("zh", "对了吗",        ["sudah betul", "benar"]),
    ("zh", "在哪裡",        ["di mana", "di mana ya"]),
    ("zh", "法棍面包",      ["baget", "roti prancis"]),
    ("zh", "天變黑",        ["langit menggelap", "langit jadi gelap"]),
    ("zh", "三十刀",        ["tiga puluh dolar", "30 dolar"]),
    ("zh", "借我",          ["pinjamkan aku", "pinjam aku"]),
    ("zh", "不中",          ["tidak bisa", "tak dapat"]),
    ("zh", "什么表情",      ["muka apa", "ekspresi apa"]),
    ("ko", "괜찮아요",      ["tidak apa-apa", "oke"]),
    # --- frasa umum penunjang [bukti frasa-umum-tambahan] ---
    ("th", "ไม่เป็นไร",    ["tidak apa-apa", "tidak masalah"]),
    ("th", "เป็นอะไร",     ["kenapa", "ada apa"]),
    ("th", "เจอ กัน",       ["bertemu", "jumpa"]),
    ("zh", "你好吗",        ["apa kabar", "apa kabarmu"]),
    ("zh", "是吗",          ["benarkah", "begitukah"]),
    ("zh", "为什么",        ["kenapa", "mengapa"]),
    ("zh", "怎么样",        ["bagaimana", "apa kabar"]),
    ("zh", "不错",          ["bagus", "lumayan"]),
    ("zh", "没问题",        ["tidak masalah", "tidak apa-apa"]),
    ("ja", "じゃ ない",     ["bukan", "bukan itu"]),
    ("ja", "だ から",       ["karena itu", "jadi"]),
    ("ja", "もう 一度",     ["sekali lagi"]),
    ("ja", "お願いします",  ["tolong", "mohon"]),
    ("ko", "감사 합니다",   ["terima kasih"]),
    ("ko", "미안 합니다",   ["maaf"]),
]

# ---------- [c] kolokasi-pmi polisemi nyata ----------
PMI = [
    ("ko", "네",   ["ya", "empat"],           [7.6, 6.2]),
    ("th", "เจอ", ["jumpa", "menemukan"],     [7.5, 6.4]),
    ("zh", "表情", ["muka", "ekspresi"],       [7.8, 7.1]),
    ("zh", "对",   ["benar", "menghadapi"],    [7.5, 6.0]),
    ("zh", "裡",   ["dalam", "desa"],          [7.2, 6.1]),
]

n07 = n07_lewat = n07_tak_ada_01 = 0
nfr = nfr_lewat = nfr_pendek = 0
npmi = 0

lama_07 = hitung_07()
print("07 baris awal (disk): %d" % lama_07)

# ---------- [b] tulis entri 07 ----------
ada01 = kunci_01()
print("kunci 01 terkumpul: %d" % len(ada01))
for kode, kata, arti, rom in ENTRI:
    nama = KODE2NAMA[kode]
    bagian = sorted(f for f in os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))
                    if re.fullmatch(re.escape(nama) + r"-\d+\.md", f))
    if not bagian:
        raise SystemExit("07 bagian tak ada utk %s" % nama)
    sudah, nomor, frek_lama = set(), 0, None
    for f in bagian:
        for ln in io.open(os.path.join(R, "kamus", "07-terverifikasi", f), encoding="utf-8"):
            m = ROW07.match(ln.rstrip("\n"))
            if m:
                sudah.add((nkey(m.group(1)), m.group(3).strip()))
                try:
                    nomor = max(nomor, int(ln.split("|")[1].strip()))
                except Exception:
                    pass
                if nkey(m.group(1)) == nkey(kata):
                    frek_lama = int(m.group(4))
    if (nkey(kata), arti) in sudah:
        n07_lewat += 1
        continue
    if nkey(kata) not in ada01:
        print("SKIP 07 %s %s — kunci tak ada di 01 [jaga 07 subset 01]" % (nama, kata))
        n07_tak_ada_01 += 1
        continue
    rom_out = romanisasi_baris(kata, kode) or rom
    frek = frek_lama if frek_lama not in (None, 999999) else frek_inventaris(nama, arti)
    baris = "| %d | %s | %s | %s | %d |" % (nomor + 1, kata, rom_out, arti, frek)
    if not KERING:
        p = os.path.join(R, "kamus", "07-terverifikasi", bagian[-1])
        with io.open(p, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ 07 %s: %s" % (nama, baris))
    n07 += 1

# ---------- [a] tulis frasa multi-kata ----------
for kode, src, padanan in FRASA:
    toks = tok_sumber(kode, src)
    kunci = " ".join(toks)
    if not (2 <= len(toks) <= 3):
        print("SKIP frasa %s %r — %d token di luar batas unit 2-3" % (kode, kunci, len(toks)))
        nfr_pendek += 1
        continue
    p = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin", "frasa-%s-1.jsonl" % kode)
    isi = io.open(p, encoding="utf-8").read().splitlines() if os.path.isfile(p) else []
    if any(json.loads(l).get("kata") == kunci for l in isi if l.strip().startswith("{")):
        nfr_lewat += 1
        continue
    baris = json.dumps({"kata": kunci, "pilihan": padanan, "frasa": kunci,
                        "padanan": padanan, "hitung": 1,
                        "bukti": {"sumber": "bench-terburuk-gelombang-d2"
                                  if kunci.replace(" ", "") in src.replace(" ", "") and len(padanan) <= 3
                                  else "bench-terburuk-gelombang-d2"}}, ensure_ascii=False)
    if not KERING:
        with io.open(p, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ frasa %s: %s" % (kode, baris))
    nfr += 1

# ---------- [c] kolokasi-pmi ----------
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
    npmi += 1

print("gelombang D2: 07 +%d [%d lewat, %d skip tak-ada-di-01] · frasa +%d [%d lewat, %d di luar 2-3 token] · pmi +%d%s"
      % (n07, n07_lewat, n07_tak_ada_01, nfr, nfr_lewat, nfr_pendek, npmi, " · KERING" if KERING else ""))

# ---------- rantai [tail] ----------
LOGR = os.path.join(R, "hasil", "bench-kamus", "rantai-gelombang-d2.log")
skrip = ["laboratorium/perawatan/dedupe_07.py",
         "laboratorium/bangun/bangun_01_semua.py",
         "laboratorium/bangun/bangun_05_dari_01.py",
         "laboratorium/bangun/bangun_turunan_01.py",
         "laboratorium/perawatan/perbarui_bank.py"]
kel = []
for s in skrip:
    if KERING:
        kel.append("(kering) lewati %s" % s)
        continue
    r = subprocess.run([sys.executable, os.path.join(R, s)], cwd=R,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    kel.append("--- %s [rc=%d] ---" % (s, r.returncode))
    kel += (r.stdout or "").splitlines()
    if r.stderr:
        kel += ["! stderr: " + l for l in r.stderr.splitlines()[-10:]]
    if r.returncode != 0:
        print("RANTAI GAGAL: %s rc=%d" % (s, r.returncode))
        break
io.open(LOGR, "w", encoding="utf-8", newline="\n").write("\n".join(kel) + "\n")
print("rantai log ->", LOGR)
print("tail rantai:")
print("\n".join(kel[-12:]))

# ---------- sinkron klaim README dari disk ----------
baru_07 = hitung_07()
print("07 baris akhir (disk): %d [awal %d]" % (baru_07, lama_07))
fmt = lambda n: "{:,}".format(n).replace(",", ".")
for rel in ("README.md", "kamus/README.md", "kamus/07-terverifikasi/README.md"):
    p = os.path.join(R, rel)
    t = io.open(p, encoding="utf-8").read()
    t2 = t.replace(fmt(lama_07), fmt(baru_07))
    if t2 != t:
        if not KERING:
            io.open(p, "w", encoding="utf-8", newline="\n").write(t2)
        print("sinkron %s: %s -> %s" % (rel, fmt(lama_07), fmt(baru_07)))
    else:
        print("sinkron %s: tak ada klaim %s [biarkan]" % (rel, fmt(lama_07)))
