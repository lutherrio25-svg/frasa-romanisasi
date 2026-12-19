# -*- coding: utf-8 -*-
"""BANK KM/LO/MY — pipeline penuh dari Wiktionary (kaikki per-bahasa, CC BY-SA):
1) kandidat padanan: kata -> terjemahan EN (kaikki 'translations') -> ID via
   peta EN->ID (dibalik dari padanan-en-indonesian mesin) + glosa sbg referensi
2) arti kurasi (bank SAH): HANYA kecocokan glosa PERSIS dgn makna inti yang
   dikenal (depan tertutup: pronomina/angka/kata dasar) — tier 'gloss-sense'
   dalam hierarki bukti; sisanya PERLU VERIFIKASI di mesin
3) inventaris: headword + Frek dari korpus paralel/pivot (999999 bila tak ada)
Keluar: mesin/padanan-kandidat-{khmer,lao,burmese}-1.jsonl · 07-terverifikasi/<lang>-1.md
       · 05/inventaris-<lang>.txt"""
import io, os, re, sys, json, unicodedata
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KJ = os.path.join(R, "laboratorium", "sumber", "kaikki-baru")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys.path.insert(0, R)
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))

# peta EN -> ID dari padanan-en-indonesian (dibalik)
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

# glosa persis -> arti inti (depan tertutup; sumber: makna standar Wiktionary)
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
KODE_NAMA = {"khmer": "km", "lao": "lo", "burmese": "my"}
for nama, kode in KODE_NAMA.items():
    p = os.path.join(KJ, {"khmer": "Khmer", "lao": "Lao", "burmese": "Burmese"}[nama] + ".jsonl")
    if not os.path.isfile(p):
        print("%s: sumber belum ada" % nama, flush=True)
        continue
    # frekuensi korpus pivot (tatoeba bila ada)
    frek = Counter()
    for f in os.listdir(os.path.join(R, "laboratorium", "korpus-paralel")):
        if f.startswith(kode):
            for ln in io.open(os.path.join(R, "laboratorium", "korpus-paralel", f), encoding="utf-8", errors="ignore"):
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                for w in re.findall(r"[^\W\d_]+", r.get("s", ""), flags=re.UNICODE):
                    frek[nkey(w)] += 1
    kandidat_baris = []
    bank_baris = []
    lihat = set()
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
        # glosa persis -> arti kurasi
        arti = None
        for g in glosa:
            g0 = re.sub(r"\s*\([^)]*\)", "", g).split(",")[0].strip()
            if g0 in GLOSA_PERSIS:
                arti = GLOSA_PERSIS[g0]
                break
            kata_glosa = [re.sub(r"[^a-z]", "", x) for x in g0.split()]
            for kg in kata_glosa:
                if kg in GLOSA_PERSIS:
                    arti = GLOSA_PERSIS[kg]
                    break
            if arti:
                break
        if arti and arti not in id_kand:
            id_kand.insert(0, arti)
        if id_kand:
            kandidat_baris.append({"kata": r.get("word", ""), "status": "PERLU VERIFIKASI",
                                   "sumber": "Wiktionary (kaikki %s 2026-12-12)" % nama,
                                   "kandidat": id_kand[:4], "glosa": glosa[:2]})
        if arti:
            bank_baris.append((w, r.get("word", ""), arti))
    # tulis mesin
    out = []
    for r in kandidat_baris:
        out.append(json.dumps(r, ensure_ascii=False))
    io.open(os.path.join(M, "padanan-kandidat-%s-1.jsonl" % nama), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    # tulis bank (hanya arti kurasi glosa-persis)
    bank_baris.sort(key=lambda x: x[0])
    rows = ["# %s — bank kata bermakna (kocokan glosa-persis Wiktionary, bagian 1)" % nama,
            "",
            "> Sumber: Wiktionary (kaikki, CC BY-SA 4.0) — arti dari kecocokan GLOSA",
            "> PERSIS makna inti (tier gloss-sense). Kandidat penuh di",
            "> `../03-arti-dan-bukti/mesin/padanan-kandidat-%s-1.jsonl` (PERLU VERIFIKASI)." % nama,
            "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
    for i, (w, asli, arti) in enumerate(bank_baris, 1):
        rom = romanisasi_baris(asli, kode) if kode != "lo" else asli
        rows.append("| %d | %s | %s | %s | %d |" % (i, asli, rom, arti, frek.get(w, 999999)))
    io.open(os.path.join(K1, "%s-1.md" % nama), "w", encoding="utf-8", newline="\n").write("\n".join(rows) + "\n")
    with io.open(os.path.join(K5, "inventaris-%s.txt" % nama), "w", encoding="utf-8", newline="\n") as f:
        for w in sorted(lihat):
            f.write("%s\t%d\n" % (w, frek.get(w, 999999)))
    print("%-8s kata %d · kandidat-ID %d · bank kurasi %d" %
          (nama, len(lihat), len(kandidat_baris), len(bank_baris)), flush=True)
print("SELESAI")
