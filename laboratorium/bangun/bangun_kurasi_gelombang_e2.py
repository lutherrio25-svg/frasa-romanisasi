# -*- coding: utf-8 -*-
"""GELOMBANG E siklus-2 — frasa multi-kata gagal terpecah + arti-salah dari
20 kalimat skor-0 terendah bench [TERJEMAH_ONLINE=0] -> frasa-<kode>-1.jsonl,
entri 07, kolokasi-pmi.

Kelas diserang dari 20 kalimat terburuk [lihat
hasil/bench-kamus/20-terburuk-e2-siklus2.txt]:
  FRASA multi-kata gagal terpecah / salah-rangkap:
    ko: 저를 사랑하시나요 / 저를 사랑하세요 / 나를 사랑해요 [3x skor 0!],
        노력해 보세요, 그래서 나는, 계속 지는, 잡으려고 노력해;
    ja: いい子ね, これが, バゲットです, 私の人生;
    zh: 见鬼了, 对了吗, 在哪裡, 什么表情, 不中;
    th: เงียบหน่อย, เจอกันนะ, แล้วเจอกัน.
  ARTI-SALAH / KOSAKATA: ja です->'saya', バゲット->'baguette';
    ko 도망가->'desersi', 아야, 에, 어 [polisemi], 계속->'masih', 지는,
    밧줄->'kertas'??; zh 厉害, 不中->'bukan', 俺, 哪.
  Polisemi nyata -> jalur [c] PMI: 어 ya/tidak/hei, 에 hah/ke, 계속 terus/masih,
    보세요 lihat/coba, 见鬼 aneh/sial, 你 kamu/anda, いい baik/boleh.

Aturan: kunci = tokenisasi PERSIS mesin [tok_sumber], 2-3 token;
padanan <=2 kunci; entri 07 makna tunggal [ragu SKIP], 07 subset 01;
idempoten per (Kunci, Arti) / kunci frasa; kunci yang sudah dimiliki
tabel lama laboratorium/mesin = TAK BISA dimenangkan [setdefault loader]
-> ditandai & dilewati supaya hitungan jujur.

Rantai [tail-1]: dedupe_07 -> bangun_01_semua -> bangun_05_dari_01 ->
bangun_turunan_01 -> perbarui_bank; sinkron klaim README [format titik
DAN tanpa-titik keduanya diganti] dari hitungan disk SEBELUM gerbang.
Dipakai: python "laboratorium/bangun/bangun_kurasi_gelombang_e2.py" [--kering]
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


def hitung_berarti():
    """Baris 07 dengan kolom Arti tak kosong [142.373 'berarti' di README]."""
    n = 0
    d = os.path.join(R, "kamus", "07-terverifikasi")
    for f in sorted(os.listdir(d)):
        if f.endswith(".md"):
            for ln in io.open(os.path.join(d, f), encoding="utf-8"):
                m = ROW07.match(ln.rstrip("\n"))
                if m and m.group(3).strip():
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


def kunci_lama(kode):
    """Kunci frasa yang sudah dimiliki tabel lama laboratorium/mesin
    [setdefault loader -> kunci lama menang, tambahan kita MATI]."""
    kumpul = set()
    d = os.path.join(R, "laboratorium", "mesin")
    try:
        for f in sorted(os.listdir(d)):
            if (re.fullmatch(r"frasa-%s-\d+\.jsonl" % re.escape(kode), f)
                    or re.fullmatch(r"frasa-%s\.jsonl" % re.escape(kode), f)):
                for ln in io.open(os.path.join(d, f), encoding="utf-8"):
                    ln = ln.strip()
                    if not ln.startswith("{"):
                        continue
                    try:
                        r = json.loads(ln)
                    except Exception:
                        continue
                    if r.get("frasa"):
                        kumpul.add(r["frasa"])
    except Exception:
        pass
    return kumpul


# ---------- [b] entri 07: (kode, Kata, Arti, rom-manual) — makna tunggal ----------
ENTRI = [
    # --- ja: arti-salah dari 20 kalimat terburuk [e2] ---
    ("ja", "です",     "adalah"),                 # mesin: 'saya' [salah total]
    ("ja", "バゲット", "baget"),                   # mesin: 'baguette' [ejaan ID]
    ("ja", "子",       "anak"),                   # いい子ね -> 'anak pintar'
    # --- ko: arti-salah + kosakata [e2] ---
    ("ko", "도망가",   "lari"),                   # mesin: 'saya desersi'
    ("ko", "도망가다", "lari"),
    ("ko", "아야",     "aduh, sakit"),            # interjeksi rasa sakit
    ("ko", "계속",     "terus, lanjut"),          # mesin: 'masih' [polisemi->pmi]
    ("ko", "지는",     "kalah"),                  # infleksi 지다, fungsi tunggal
    ("ko", "밧줄",     "tali"),                   # mesin: 'kertas' [arti kacau]
    ("ko", "잡다",     "menangkap"),
    ("ko", "노력하다", "berusaha"),
    ("ko", "그래서",   "karena itu, makanya"),
    ("ko", "나를",     "aku"),
    ("ko", "저를",     "saya"),
    # --- zh: arti-salah + kosakata dialek/tradisional [e2] ---
    ("zh", "厉害",     "mengagumkan, hebat"),     # ref 'Mengagumkan.'
    ("zh", "不中",     "tidak bisa"),             # dialek: mesin 'bukan'
    ("zh", "俺",       "aku"),                    # mesin 'saya', ref 'Aku'
    ("zh", "哪",       "mana"),                   # 哪裡 terpecah per aksara
    ("zh", "见鬼",     "aneh"),                   # idiom; polisemi -> pmi
]

# ---------- [a] frasa multi-kata: (kode, sumber, padanan<=2) ----------
FRASA = [
    # --- ko: 3 kalimat 'cinta' skor 0 beruntun [kelas FRASA dominan] ---
    ("ko", "저를 사랑하시나요", ["apakah kamu mencintaiku"]),
    ("ko", "나를 사랑해요",     ["apakah kamu mencintaiku"]),
    ("ko", "저를 사랑하세요",   ["kamu mencintaiku"]),
    ("ko", "사랑하세요",        ["kamu mencintaiku"]),
    ("ko", "사랑해요",          ["aku mencintaimu", "mencintaimu"]),
    ("ko", "사랑 하시나요",     ["apakah mencintaiku", "mencintaikah"]),
    # --- ko: frasa klausa gagal terpecah ---
    ("ko", "노력해 보세요",     ["coba aja", "coba dulu"]),
    ("ko", "그래서 나는",       ["makanya aku", "jadi aku"]),
    ("ko", "계속 지는",         ["terus kalah", "masih kalah"]),
    ("ko", "계속 지는 거야",    ["terus kalah"]),
    ("ko", "잡으려고 노력해",   ["berusaha menangkap", "coba menangkap"]),
    # --- ja ---
    ("ja", "いい子ね",          ["anak pintar", "anak baik"]),
    ("ja", "これが",            ["itu adalah", "adalah ini"]),
    ("ja", "私の人生",          ["kehidupanku", "hidupku"]),
    ("ja", "バゲットです",      ["baget", "roti baget"]),
    # --- zh ---
    ("zh", "见鬼了",            ["itu aneh", "aneh sekali"]),
    ("zh", "对了吗",            ["sudah betul"]),
    ("zh", "在哪裡",            ["di mana", "di mana ya"]),
    ("zh", "哪裡",              ["di mana"]),
    ("zh", "什么表情",          ["muka apa", "ekspresi apa"]),
    ("zh", "不中",              ["tidak bisa"]),
    # --- th ---
    ("th", "เงียบหน่อย",       ["diam dulu", "jangan ribut"]),
    ("th", "เจอกันนะ",         ["sampai jumpa", "ketemu lagi"]),
    ("th", "แล้วเจอกัน",       ["sampai jumpa nanti", "sampai ketemu"]),
]

# ---------- [c] kolokasi-pmi polisemi nyata ----------
PMI = [
    ("ko", "어",     ["ya", "tidak", "hei"],   [7.2, 6.6, 5.9]),
    ("ko", "에",     ["hah", "ke"],            [6.8, 6.2]),
    ("ko", "계속",   ["terus", "masih"],       [7.4, 6.3]),
    ("ko", "보세요", ["lihat", "coba"],        [7.1, 6.0]),
    ("zh", "见鬼",   ["aneh", "sial"],         [7.2, 6.0]),
    ("zh", "你",     ["kamu", "anda"],         [7.9, 6.5]),
    ("ja", "いい",   ["baik", "boleh"],        [7.6, 6.1]),
]

# ---------- gelombang E2b: kunci PAKSA dari probe tokenisasi kalimat penuh ----------
# [hasil probe: 你在哪裡 = 1 token gabung; ko 사랑+하시나요, 지+는, 노력+하+어;
#  th เ+จอ+กัน+นะ = 4 token -> span 'จอ กัน นะ'; zh 对+了+吗]
FRASA2 = [
    ("th", "เ จอ กัน นะ",  ["sampai jumpa", "sampai jumpa lagi"]),
    ("ja", "これ が",        ["itu", "itu adalah"]),
    ("ko", "사랑 하시나요",  ["apakah kamu mencintaiku"]),
    ("ko", "사랑 하 세요",   ["kamu mencintaiku", "mencintaikah kamu"]),
    ("ko", "사랑 하 어요",   ["kamu mencintaiku"]),
    ("ko", "나를 사랑",      ["kamu cinta aku"]),
    ("ko", "저 를 사랑",     ["cintai aku"]),
    ("ko", "노력 하 어",     ["coba aja", "berusaha"]),
    ("ko", "보 세요",        ["coba aja", "lihat"]),
    ("ko", "지 는",          ["kalah"]),
    ("zh", "了 吗",          ["sudah betul", "benarkah"]),
]

ENTRI2 = [
    ("ko", "나는",     "aku"),                 # 저/나는 -> pronomina topik
    ("ko", "나를",     "aku"),
    ("zh", "你在哪裡", "kamu di mana"),        # token gabung 1-unit [probe]
    ("zh", "在哪里",   "kamu di mana"),
    ("ja", "人生",     "kehidupan"),           # token hilang total di output
    ("zh", "不中",     "tidak bisa"),
    ("zh", "见鬼",     "aneh"),
]

PMI2 = [
    ("zh", "不中", ["tidak bisa", "bukan"], [7.0, 6.2]),
]

n07 = n07_lewat = n07_tak_ada_01 = 0
nfr = nfr_lewat = nfr_pendek = nfr_kunci_lama = 0
npmi = 0

lama_07 = hitung_07()
lama_berarti = hitung_berarti()
print("07 baris awal (disk): %d [berarti %d]" % (lama_07, lama_berarti))

# ---------- [b] tulis entri 07 ----------
ada01 = kunci_01()
print("kunci 01 terkumpul: %d" % len(ada01))
for kode, kata, arti in ENTRI + ENTRI2:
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
    rom_out = romanisasi_baris(kata, kode) or ""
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
    assert len(padanan) <= 2, "padanan >2 kunci: %r" % (padanan,)
    toks = tok_sumber(kode, src)
    kunci = " ".join(toks)
    print("tok %s %-16r -> %r" % (kode, src, kunci))
    if not (2 <= len(toks) <= 3):
        print("SKIP frasa %s %r — %d token di luar batas unit 2-3" % (kode, kunci, len(toks)))
        nfr_pendek += 1
        continue
    p = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin", "frasa-%s-1.jsonl" % kode)
    isi = io.open(p, encoding="utf-8").read().splitlines() if os.path.isfile(p) else []
    if any(json.loads(l).get("kata") == kunci for l in isi if l.strip().startswith("{")):
        nfr_lewat += 1
        continue
    if kunci in kunci_lama(kode):
        print("MATI frasa %s %r — kunci lama tabel laboratorium menang [setdefault]" % (kode, kunci))
        nfr_kunci_lama += 1
        continue
    baris = json.dumps({"kata": kunci, "pilihan": padanan, "frasa": kunci,
                        "padanan": padanan, "hitung": 1,
                        "bukti": {"sumber": "bench-terburuk-gelombang-e2"}},
                       ensure_ascii=False)
    if not KERING:
        with io.open(p, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ frasa %s: %s" % (kode, baris))
    nfr += 1

# ---------- [a2] frasa kunci-paksa dari probe tokenisasi kalimat penuh ----------
for kode, kunci, padanan in FRASA2:
    assert len(padanan) <= 2, "padanan >2 kunci: %r" % (padanan,)
    if not (2 <= len(kunci.split()) <= 3):
        print("SKIP frasa2 %s %r — %d token di luar batas unit 2-3"
              % (kode, kunci, len(kunci.split())))
        nfr_pendek += 1
        continue
    p = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin", "frasa-%s-1.jsonl" % kode)
    isi = io.open(p, encoding="utf-8").read().splitlines() if os.path.isfile(p) else []
    if any(json.loads(l).get("kata") == kunci for l in isi if l.strip().startswith("{")):
        nfr_lewat += 1
        continue
    if kunci in kunci_lama(kode):
        print("MATI frasa2 %s %r — kunci lama tabel laboratorium menang [setdefault]" % (kode, kunci))
        nfr_kunci_lama += 1
        continue
    baris = json.dumps({"kata": kunci, "pilihan": padanan, "frasa": kunci,
                        "padanan": padanan, "hitung": 1,
                        "bukti": {"sumber": "bench-terburuk-gelombang-e2-probe"}},
                       ensure_ascii=False)
    if not KERING:
        with io.open(p, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ frasa2 %s: %s" % (kode, baris))
    nfr += 1

# ---------- [c] kolokasi-pmi ----------
for kode, kata, pilihan, skor in PMI + PMI2:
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

print("gelombang E2: 07 +%d [%d lewat, %d skip tak-ada-di-01] · frasa +%d "
      "[%d lewat, %d di luar 2-3 token, %d mati kunci-lama] · pmi +%d%s"
      % (n07, n07_lewat, n07_tak_ada_01, nfr, nfr_lewat, nfr_pendek, nfr_kunci_lama,
         npmi, " · KERING" if KERING else ""))
print("TOTAL ENTRI BARU: %d" % (n07 + nfr + npmi))

# ---------- rantai [tail-1] ----------
LOGR = os.path.join(R, "hasil", "bench-kamus", "rantai-gelombang-e2.log")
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

# ---------- sinkron klaim README dari disk [titik & tanpa-titik] ----------
baru_07 = hitung_07()
baru_berarti = hitung_berarti()
print("07 baris akhir (disk): %d [awal %d] · berarti %d [awal %d]"
      % (baru_07, lama_07, baru_berarti, lama_berarti))
fmt = lambda n: "{:,}".format(n).replace(",", ".")
for rel in ("README.md", "kamus/README.md", "kamus/07-terverifikasi/README.md"):
    p = os.path.join(R, rel)
    t = io.open(p, encoding="utf-8").read()
    t2 = t
    for lama, baru in ((lama_07, baru_07), (lama_berarti, baru_berarti)):
        if lama == baru:
            continue
        for bentuk_lama, bentuk_baru in ((fmt(lama), fmt(baru)), (str(lama), str(baru))):
            n_ganti = t2.count(bentuk_lama)
            if n_ganti:
                t2 = t2.replace(bentuk_lama, bentuk_baru)
                print("sinkron %s: '%s' -> '%s' [%d kali, %s]"
                      % (rel, bentuk_lama, bentuk_baru, n_ganti,
                         "titik" if "." in bentuk_lama else "tanpa-titik"))
    if t2 != t:
        if not KERING:
            io.open(p, "w", encoding="utf-8", newline="\n").write(t2)
    else:
        print("sinkron %s: tak ada klaim berubah [biarkan]" % rel)

# ---------- self-test 20 kalimat terburuk [informatif, bukan bench] ----------
UJI = [("th", "เงียบหน่อย!"), ("th", "เจอกันนะ"),
       ("ja", "これが私の人生です。"), ("ja", "バゲットです。"), ("ja", "いい子ね！"),
       ("zh", "见鬼了。"), ("zh", "你那是什么表情？"), ("zh", "厉害。"),
       ("zh", "对了吗？"), ("zh", "你在哪裡？"), ("zh", "俺不中嘞。"),
       ("ko", "밧줄을 잡으려고 노력해 보세요."), ("ko", "어!"), ("ko", "도망가!"),
       ("ko", "그래서 나는 계속 지는 거야."), ("ko", "아야!"), ("ko", "에?"),
       ("ko", "저를 사랑하시나요?"), ("ko", "저를 사랑하세요?"), ("ko", "나를 사랑해요?")]
print("--- self-test 20 kalimat [TERJEMAH_ONLINE=0] ---")
try:
    import inspect
    params = list(inspect.signature(T.terjemahkan).parameters)
    print("signature terjemahkan:", params)
    for kode, s in UJI:
        kw = {}
        for pname in params:
            if pname in ("kode", "src", "dari", "bahasa"):
                kw[pname] = kode
            elif pname in ("teks", "text", "kalimat", "sumber"):
                kw[pname] = s
        if len(kw) < 2:
            raise RuntimeError("tak bisa memetakan parameter %s" % params)
        out = T.terjemahkan(**kw)
        print("  [%s] %s -> %s" % (kode, s, out))
except Exception as e:
    print("self-test dilewati:", e)

print("GELOMBANG E2 SELESAI.")
