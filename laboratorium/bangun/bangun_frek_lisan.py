# -*- coding: utf-8 -*-
"""Bangun tabel frekuensi kata INDONESIA REGISTER LISAN — prior pilihan sinonim
saat kandidat bersaing: yang lazim di bahasa lisan menang atas yang lazim di
bahasa tulis [bench kunci Tatoeba = bahasa lisan; frek-ind 1jt kalimat =
bahasa tulis, terbukti salah-pilih: ngomong/bicara, banget/sangat, artiin].
Sumber korpus lisan:
  - laboratorium/korpus/ind_sentences_full.txt   [28.532 kalimat Tatoeba]
  - laboratorium/sumber/santai/*.txt            [dialog santai]
  - laboratorium/korpus-paralel/*.jsonl field "r" [sisi IND korpus paralel]
Keluar: laboratorium/mesin/frek-lisan.json [50rb teratas, tanpa stopwords].
Pakai: python laboratorium/bangun/bangun_frek_lisan.py"""
import io, os, re, json
from collections import Counter

R = "C:/Users/STAR Corps/Documents/frasa"
KORPUS = R + "/laboratorium/korpus"
SANTAI = R + "/laboratorium/sumber/santai"
PARALEL = R + "/laboratorium/korpus-paralel"
OUT = R + "/laboratorium/mesin/frek-lisan.json"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# kata fungsi: bukan pembeda pilihan sinonim — ranking fokus kata isi
STOP = set("""yang di ke dari dan atau untuk dengan pada adalah itu ini saya kamu dia
kami kita mereka nya lah pun tak tidak bukan akan sudah sedang juga hanya lebih bisa
dapat harus mau ingin agar supaya karena jika kalau tapi tetapi jadi menjadi seperti
secara yaitu ialah semua para orang anda beliau aku kau engkau telah pernah lagi pula
daripada oleh sejak hingga sampai ketika saat agar sih deh dong lah ya nah telah
""".split())

RE_PINGGIR = re.compile(r"^[^\w\u00c0-\u024f]+|[^\w\u00c0-\u024f]+$")


def hitung(teks, frek):
    for w in teks.lower().split():
        w = RE_PINGGIR.sub("", w)
        if len(w) >= 2 and w not in STOP:
            frek[w] += 1


frek = Counter()
n_kal = 0
for f in ("ind_sentences_full.txt",):
    for ln in io.open(os.path.join(KORPUS, f), encoding="utf-8", errors="ignore"):
        ln = ln.strip()
        if not ln or ln.startswith("<!--"):
            continue
        n_kal += 1
        hitung(ln, frek)
print("tatoeba:", n_kal, "kalimat")

n_santai = 0
for f in sorted(os.listdir(SANTAI)):
    if not f.endswith(".txt"):
        continue
    for ln in io.open(os.path.join(SANTAI, f), encoding="utf-8", errors="ignore"):
        ln = ln.strip()
        if not ln or ln.startswith("<!--"):
            continue
        n_santai += 1
        hitung(ln, frek)
print("santai :", n_santai, "kalimat")

n_paralel = 0
for f in sorted(os.listdir(PARALEL)):
    if not f.endswith(".jsonl"):
        continue
    for ln in io.open(os.path.join(PARALEL, f), encoding="utf-8", errors="ignore"):
        ln = ln.strip()
        if not ln:
            continue
        try:
            r = json.loads(ln).get("r") or ""
        except Exception:
            continue
        if not r.strip():
            continue
        n_paralel += 1
        hitung(r, frek)
print("paralel:", n_paralel, "baris r")

print("total kata:", sum(frek.values()), "| kata unik:", len(frek))
atas = dict(frek.most_common(50000))
io.open(OUT, "w", encoding="utf-8", newline="\n").write(
    json.dumps(atas, ensure_ascii=False))
print("tersimpan:", OUT, "| entri:", len(atas))
print("top 10:", frek.most_common(10))
for w in ("ngomong", "bicara", "banget", "sangat", "cepat", "segera", "artiin"):
    print(" ", w, "->", frek.get(w, 0))
