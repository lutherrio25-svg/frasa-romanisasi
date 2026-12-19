# -*- coding: utf-8 -*-
"""PANEN KANDIDAT LUAS 7 BAHASA [th/jp/ko + zh/ru/ms/vi] dari kaikki [lanjutan stream 'join v2
sejajar-sensi']: tiap kata di luar bank -> kandidat padanan Indonesia dari
terjemahan EN + kata glosa via peta EN->ID, dengan glosa sbg bukti. Status
PERLU VERIFIKASI [memang jalur luas — bukan bank]. DIBAGI maks 50.000 baris
per file [aturan: bagi file agar muat git]. Sumber: kaikki penuh CC BY-SA.
Keluar: mesin/padanan-kandidat-<lang>-N.jsonl [nomor lanjut]."""
import io, os, re, sys, json, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KJ = os.path.join(R, "laboratorium", "sumber", "kaikki-baru")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \|")
BATAS = 50000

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


def nomor_berikut(folder, pola):
    n = 1
    for f in os.listdir(folder):
        m = re.match(pola, f)
        if m:
            n = max(n, int(m.group(1)) + 1)
    return n


for nama, f_kaikki in (("thai", "Thai"), ("japanese", "Japanese"), ("korean", "Korean"),
                       ("chinese", "Chinese"), ("russian", "Russian"),
                       ("malay", "Malay"), ("vietnamese", "Vietnamese"),
                       ("tagalog", "Tagalog"),
                       ("khmer", "Khmer"), ("lao", "Lao"),
                       ("burmese", "Burmese"), ("tetum", "Tetum"),
                       ("english", "English"), ("indonesian", "Indonesian")):
    p = os.path.join(KJ, f_kaikki + ".jsonl")
    if not os.path.isfile(p):
        print("%s: sumber belum ada" % nama, flush=True)
        continue
    # bank & kandidat lama -> jangan duplikasi
    punya = set()
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    punya.add(nkey(m.group(1)))
    sudah = set()
    for f in os.listdir(M):
        if f.startswith("padanan-kandidat-%s-" % nama) and f.endswith(".jsonl"):
            for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
                try:
                    sudah.add(nkey(json.loads(ln).get("kata", "")))
                except Exception:
                    continue
    kumpul = []
    lihat = set()
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        w = nkey(r.get("word", ""))
        if not w or len(w) < 2 or w in lihat or w in punya or w in sudah:
            continue
        lihat.add(w)
        META = re.compile(r"(transcription of|romanization of|form of|abbreviation of|"
                          r"initialism of|contraction of|suffix of|prefix of|"
                          r"clipping of|eye dialect|misspelling of|obsolete)", re.I)
        STOP_EN = {"the", "a", "an", "of", "in", "to", "for", "and", "or", "is", "are",
                   "on", "at", "by", "with", "as", "that", "this", "it", "its", "be",
                   "from", "word", "term", "one"}
        STOP_ID = {"sebuah", "yang", "dan", "di", "ke", "dari", "untuk", "atau", "itu",
                   "ini", "dengan", "pada", "adalah", "seorang", "satu"}
        glosa = [(s.get("glosses") or [""])[0].lower().strip(" .,;")
                 for s in (r.get("senses") or [])[:3]]
        glosa = [g for g in glosa if not META.search(g)]   # buang glosa meta
        if not glosa and not (r.get("translations") or []):
            continue
        kand = []
        # 1) terjemahan EN eksplisit per sense -> EN->ID
        for tr in (r.get("translations") or [])[:30]:
            if tr.get("lang") == "en":
                for e in (tr.get("word", ""),):
                    e = nkey(e)
                    for varian in (e, e.split(" to ", 1)[-1], e.replace("to ", "", 1)):
                        if varian in en2id and en2id[varian] not in kand                                 and en2id[varian] not in STOP_ID:
                            kand.append(en2id[varian])
        # 2) kata glosa -> EN->ID [luas; bukti glosa disertakan]
        for g in glosa:
            g0 = re.sub(r"\s*\([^)]*\)", "", g).split(",")[0].strip()
            for kata_en in g0.split():
                kata_en = re.sub(r"[^a-z]", "", kata_en)
                if kata_en in STOP_EN or len(kata_en) < 3:
                    continue
                if kata_en in en2id and en2id[kata_en] not in kand                         and en2id[kata_en] not in STOP_ID:
                    kand.append(en2id[kata_en])
        if kand:
            kumpul.append({"kata": r.get("word", ""), "status": "PERLU VERIFIKASI",
                           "sumber": "wiktionary (kaikki penuh 2026-12-13, sejajar-sensi luas)",
                           "kandidat": kand[:6], "glosa": glosa[:2]})
    n0 = nomor_berikut(M, r"padanan-kandidat-%s-(\d+)\.jsonl" % re.escape(nama))
    bagi = [kumpul[i:i + BATAS] for i in range(0, len(kumpul), BATAS)] or [[]]
    for j, pot in enumerate(bagi):
        out = [json.dumps(x, ensure_ascii=False) for x in pot]
        io.open(os.path.join(M, "padanan-kandidat-%s-%d.jsonl" % (nama, n0 + j)),
                "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("%-9s kata unik %d · kandidat baru %d [%d file]" %
          (nama, len(lihat), len(kumpul), len(bagi)), flush=True)
print("SELESAI")
