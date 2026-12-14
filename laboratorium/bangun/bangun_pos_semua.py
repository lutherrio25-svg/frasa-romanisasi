# -*- coding: utf-8 -*-
"""BANGUN POS MESIN km/lo/my/tet dari TAG WIKTIONARY [kaikki pos] — tanpa
tagger lokal: field 'pos' = anotasi manusia Wiktionary, bahan yang SAMA dengan
POS bahasa lain [ja/zh/th 100%]. tetum [tanpa kaikki]: gol turunan dari arti
Indonesia [ditandai jujur]. Keluar: 04/mesin/pos-<lang>-N.jsonl [maks 200.000
baris/bagian — bagi file agar muat git]."""
import io, os, re, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
KJ = os.path.join(R, "laboratorium", "sumber", "kaikki-baru")
M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

GOL = {"noun": "kata benda", "verb": "kata kerja", "adj": "kata sifat",
       "adv": "kata keterangan", "pron": "kata ganti", "prep": "kata depan",
       "conj": "kata sambung", "part": "partikel", "num": "kata bilangan",
       "intj": "kata seru", "interj": "kata seru", "det": "kata penentu",
       "article": "kata sandang", "particle": "partikel", "phrase": "frasa",
       "suffix": "akhiran", "prefix": "awalan", "infix": "sisipan",
       "circumfix": "apitan", "clitic": "klitika"}
BUANG = {"romanization", "character", "soft-redirect", "hard-redirect", "error",
         "undefined", "prod", "han", "kanji", "punct", "symbol", "affix"}
BATAS = 200000

def tulis(nama, rows):
    rows.sort(key=lambda x: nkey(x["kata"]))
    bagi = [rows[i:i + BATAS] for i in range(0, len(rows), BATAS)] or [[]]
    for j, pot in enumerate(bagi):
        out = [json.dumps(r, ensure_ascii=False) for r in pot]
        io.open(os.path.join(M, "pos-%s-%d.jsonl" % (nama, j + 1)),
                "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    # buang sisa bagian lama yang lebih banyak
    for f in os.listdir(M):
        m = re.fullmatch(r"pos-%s-(\d+)\.jsonl" % re.escape(nama), f)
        if m and int(m.group(1)) > len(bagi):
            os.remove(os.path.join(M, f))
    return len(rows), len(bagi)

for nama, f_kaikki, kode in (("khmer", "Khmer", "km"), ("lao", "Lao", "lo"),
                             ("burmese", "Burmese", "my"),
                             ("japanese", "Japanese", "ja"), ("thai", "Thai", "th"),
                             ("korean", "Korean", "ko"), ("chinese", "Chinese", "zh"),
                             ("russian", "Russian", "ru"), ("tagalog", "Tagalog", "tl"),
                             ("malay", "Malay", "ms"), ("vietnamese", "Vietnamese", "vi")):
    p = os.path.join(KJ, f_kaikki + ".jsonl")
    rows = []
    lihat = set()
    for f in sorted(os.listdir(M)):
        if re.fullmatch(r"pos-%s-\d+\.jsonl" % re.escape(nama), f):
            for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
                try:
                    r0 = json.loads(ln)
                except Exception:
                    continue
                w0 = nkey(r0.get("kata", ""))
                if w0 and w0 not in lihat:
                    lihat.add(w0)
                    rows.append(r0)          # baris lama IKUT terbawa, bukan cuma dedupe
    if not os.path.isfile(p):
        print("%s: sumber belum ada" % nama, flush=True)
        continue
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        w = r.get("word", "").strip()
        pos = (r.get("pos") or "").strip().lower()
        if not w or not pos or pos in BUANG or nkey(w) in lihat:
            continue
        lihat.add(nkey(w))
        gol = GOL.get(pos)
        if not gol:
            continue
        rows.append({"kata": w, "pos": [pos], "golongan": [gol],
                     "sumber": "Wiktionary (kaikki %s, pos) 2026-12-13" % nama})
    n, nf = tulis(nama, rows)
    print("%-9s %d rekaman [%d file] dari tag Wiktionary" % (nama, n, nf), flush=True)

# tetum: gol turunan dari arti Indonesia [jujur: turunan, bukan tag asli]
VERBA = {"makan", "minum", "tidur", "pergi", "datang", "melihat", "mendengar",
         "berbicara", "membaca", "menulis", "membeli", "menjual", "membuat",
         "tahu", "lupa", "memberi", "berkata", "membunuh", "mati", "memiliki"}
PRON = {"saya", "aku", "kamu", "anda", "dia", "ia", "kita", "kami", "kalian", "mereka"}
rows = []
for f in sorted(os.listdir(K1)):
    if re.fullmatch(r"tetum-\d+\.md", f):
        for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if not m:
                continue
            w, arti = m.group(1), m.group(3).strip().lower()
            ar0 = re.sub(r"\s*\([^)]*\)", "", arti).split(",")[0].strip()
            if ar0 in VERBA:
                gol = "kata kerja"
            elif ar0 in PRON:
                gol = "kata ganti"
            else:
                gol = "kata benda"
            rows.append({"kata": w, "pos": [], "golongan": [gol],
                         "sumber": "turunan arti Indonesia (bank tetum) 2026-12-13"})
n, nf = tulis("tetum", rows)
print("tetum     %d rekaman [%d file] [turunan arti — revisi penutur dipersilakan]" % (n, nf))
print("SELESAI")
