# -*- coding: utf-8 -*-
"""PANEN GLOSA-PERSIS 8 BAHASA dari kaikki penuh [adaptasi bangun_bank_sea]:
1) glosa persis makna inti -> arti kurasi [tier gloss-sense] -> MERGE ke 07-terverifikasi
2) translations field -> EN -> ID [peta padanan-en-indonesian] -> kandidat
   PERLU VERIFIKASI di mesin/ — HANYA yang punya petakan EN->ID [yang berguna],
   DIBAGI maks 50.000 baris per file [aturan: bagi file agar muat git].
Sumber: laboratorium/sumber/kaikki-baru [Wiktionary, CC BY-SA].
Keluar: 07-terverifikasi/<lang>-N.md [merge] · mesin/padanan-kandidat-<lang>-N.jsonl
       [bagian lanjut, loader glob otomatis]."""
import io, os, re, sys, json, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KJ = os.path.join(R, "laboratorium", "sumber", "kaikki-baru")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
BATAS_PER_FILE = 50000

# peta EN -> ID dari padanan-en-indonesian [dibalik]
en2id = {}
for f in sorted(os.listdir(M)):
    if f.startswith("padanan-en-indonesian-"):
        for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            idw = nkey(r.get("kata", ""))
            for en in (r.get("kandidat_en") or [])[:3]:
                for e in str(en).split(",")[:1]:
                    e = nkey(e)
                    if e and e not in en2id:
                        en2id[e] = idw
print("peta EN->ID:", len(en2id), flush=True)

GLOSA_PERSIS = {
    "i": "saya", "me": "saya", "you": "kamu", "he": "dia", "she": "dia", "it": "itu",
    "we": "kita", "they": "mereka", "this": "ini", "that": "itu",
    "one": "satu", "two": "dua", "three": "tiga", "four": "empat", "five": "lima",
    "six": "enam", "seven": "tujuh", "eight": "delapan", "nine": "sembilan", "ten": "sepuluh",
    "water": "air", "fire": "api", "sun": "matahari", "moon": "bulan", "star": "bintang",
    "earth": "bumi", "sky": "langit", "tree": "pohon", "leaf": "daun", "root": "akar",
    "mother": "ibu", "father": "ayah", "child": "anak", "man": "laki-laki", "woman": "perempuan",
    "name": "nama", "eye": "mata", "ear": "telinga", "mouth": "mulut", "hand": "tangan",
    "foot": "kaki", "heart": "hati", "blood": "darah", "bone": "tulang",
    "fish": "ikan", "bird": "burung", "dog": "anjing", "cat": "kucing",
    "eat": "makan", "drink": "minum", "sleep": "tidur", "die": "mati", "kill": "membunuh",
    "give": "memberi", "say": "berkata", "know": "tahu", "see": "melihat", "hear": "mendengar",
    "big": "besar", "small": "kecil", "long": "panjang", "short": "pendek",
    "good": "baik", "bad": "buruk", "new": "baru", "old": "tua",
    "hot": "panas", "cold": "dingin", "full": "penuh", "white": "putih", "black": "hitam",
    "red": "merah", "yellow": "kuning", "green": "hijau", "day": "hari", "night": "malam",
    "year": "tahun", "who": "siapa", "what": "apa", "where": "di mana", "how": "bagaimana",
    "not": "tidak", "all": "semua", "many": "banyak", "few": "sedikit",
}

KODE_NAMA = {"japanese": ("Japanese", "ja"), "thai": ("Thai", "th"),
             "korean": ("Korean", "ko"), "chinese": ("Chinese", "zh"),
             "russian": ("Russian", "ru"), "tagalog": ("Tagalog", "tl"),
             "malay": ("Malay", "ms"), "vietnamese": ("Vietnamese", "vi"),
             "khmer": ("Khmer", "km"), "lao": ("Lao", "lo"),
             "burmese": ("Burmese", "my"), "tetum": ("Tetum", "tet"),
             "english": ("English", "en"), "indonesian": ("Indonesian", "id")}
# [diperluas 8 -> 14 bahasa 2026-12-14: semua dimensi panen kini 14 bahasa]


def nomor_berikut(folder, pola):
    """Nomor bagian TERBESAR berikutnya utk file padanan-kandidat-<nama>-N.jsonl"""
    n = 1
    for f in os.listdir(folder):
        m = re.match(pola, f)
        if m:
            n = max(n, int(m.group(1)) + 1)
    return n


for nama, (f_kaikki, kode) in KODE_NAMA.items():
    p = os.path.join(KJ, f_kaikki + ".jsonl")
    if not os.path.isfile(p):
        print("%s: sumber belum ada" % nama, flush=True)
        continue
    # bank lama [MERGE, jangan timpa]
    punya, rows = set(), []
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    punya.add(nkey(m.group(1)))
                    rows.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    frek = {}
    p_inv = os.path.join(K5, "inventaris-%s.txt" % nama)
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                try:
                    frek[nkey(w)] = int(fr)
                except ValueError:
                    pass
    kandidat_baris, bank_baris, lihat = [], [], set()
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        w = nkey(r.get("word", ""))
        if not w or len(w) < 2 or w in lihat:
            continue
        lihat.add(w)
        glosa = [(s.get("glosses") or [""])[0].lower().strip(" .,;") for s in (r.get("senses") or [])[:3]]
        id_kand = []
        for tr in (r.get("translations") or [])[:20]:
            if tr.get("lang") == "en":
                e = nkey(tr.get("word", ""))
                if e in en2id and en2id[e] not in id_kand:
                    id_kand.append(en2id[e])
        arti = None
        for g in glosa:
            g0 = re.sub(r"\s*\([^)]*\)", "", g).split(",")[0].strip()
            if g0 in GLOSA_PERSIS:      # PERSIS saja [sesuai docstring; fallback
                arti = GLOSA_PERSIS[g0]  # per-kata dulu terbukti liar: +15.706 utk ja
                break
        if arti and arti not in id_kand:
            id_kand.insert(0, arti)
        if id_kand and w not in punya:      # kandidat HANYA utk kata di luar bank
            kandidat_baris.append({"kata": r.get("word", ""), "status": "PERLU VERIFIKASI",
                                   "sumber": "Wiktionary (kaikki %s penuh 2026-12-13)" % nama,
                                   "kandidat": id_kand[:4], "glosa": glosa[:2]})
        if arti and w not in punya:
            bank_baris.append((w, r.get("word", ""), arti))
    # tulis kandidat: DIBAGI maks BATAS_PER_FILE baris per file, nomor lanjut
    n0 = nomor_berikut(M, r"padanan-kandidat-%s-(\d+)\.jsonl" % re.escape(nama))
    bagi = [kandidat_baris[i:i + BATAS_PER_FILE] for i in range(0, len(kandidat_baris), BATAS_PER_FILE)] or [[]]
    for j, pot in enumerate(bagi):
        out = [json.dumps(r, ensure_ascii=False) for r in pot]
        io.open(os.path.join(M, "padanan-kandidat-%s-%d.jsonl" % (nama, n0 + j)),
                "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    # tulis bank: MERGE + sort + pecah 20.000 [jangan timpa nomor lama]
    bank_baris.sort(key=lambda x: x[0])
    for w, asli, arti in bank_baris:
        rom = romanisasi_baris(asli, kode)
        rows.append((asli, rom, arti, frek.get(w, 999999)))
        punya.add(w)
    rows.sort(key=lambda x: nkey(x[0]))
    idx, nf = 0, 0
    while idx < len(rows):
        potong = rows[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
               "> Format `| \u2116 | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for i, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (i, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))
    print("%-10s kata %d · kandidat %d [%d file] · bank kurasi +%d (total %d)" %
          (nama, len(lihat), len(kandidat_baris), len(bagi), len(bank_baris), len(rows)), flush=True)
print("SELESAI")
