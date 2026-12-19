# -*- coding: utf-8 -*-
"""PANEN DUMP TATOEBA -> korpus-paralel/dump-<kode>.jsonl [pasangan latih
frasa, ANTI-BOCOR ketat].

Mengapa: `korpus-paralel/*.jsonl` isi API-lama (th cuma 1.123 pasangan) —
padahal `laboratorium/sumber/tatoeba/` memuat DUMP RESMI [links.csv 461MB +
sentences.tar.bz2 220MB] yang TIDAK PERNAH dipakai [bangun_korpus_paralel
membaca berkas per-bahasa yang tak ada]. Dump = seluruh tautan translasi
Tatoeba (CC BY 2.0 FR, atribusi = ID kalimat).

Pasangan yang dihasilkan (jarak <= 2):
  jarak 1 : ind <-> X  [tautan langsung]
  jarak 2 : X <-> eng <-> ind   dan   X <-> X2 <-> ind  [pivot satu langkah]
Buang: pasangan uji [ID + teks baris padanan-kalimat-tatoeba.md] ·
       duplikat teks dgn isi korpus-paralel lama.

Keluar: laboratorium/korpus-paralel/dump-<kode>.jsonl [idempoten].
Pakai: python laboratorium/bangun/bangun_paralel_dump.py
"""
import io, os, re, json, sys, tarfile, array
from collections import defaultdict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAT = os.path.join(R, "laboratorium", "sumber", "tatoeba")
KP = os.path.join(R, "laboratorium", "korpus-paralel")
K3 = os.path.join(R, "kamus", "03-arti-dan-bukti")
KODES = ("th", "ja", "zh", "ko", "vi", "tl", "ms", "ru")
T3 = {"th": "tha", "ja": "jpn", "zh": "cmn", "ko": "kor",
      "vi": "vie", "tl": "tgl", "ms": "zsm", "ru": "rus"}
KODE2IDX = {k: i + 1 for i, k in enumerate(KODES)}   # 1..8
IND, ENG = 9, 10
MAKS_PASANGAN = 60000        # cap per bahasa [jaga runtime IBM1]
MAKS_PIVOT = 6               # cap padanan per kalimat sumber

# ---- anti-bocor (identik bangun_frasa_03) ----
id_uji, teks_uji = set(), set()
for ln in io.open(os.path.join(K3, "padanan-kalimat-tatoeba.md"), encoding="utf-8"):
    id_uji.update(re.findall(r"`(\d+)`", ln))
    if ln.startswith("|"):
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(sel) >= 5 and sel[0].isdigit():
            teks_uji.add(sel[1]); teks_uji.add(sel[3])
print("anti-bocor: %d ID · %d teks uji" % (len(id_uji), len(teks_uji)), flush=True)


def kode_lang(l):
    if l == "ind":
        return IND
    if l == "eng":
        return ENG
    for k, t3 in T3.items():
        if l == t3:
            return KODE2IDX[k]
    return 0


# ---------- PASS 1: id -> kode bahasa (array padat) ----------
lang = bytearray()
n_sent = 0
with tarfile.open(os.path.join(TAT, "sentences.tar.bz2"), "r:bz2") as tf:
    for ang in tf:
        if not ang.isfile():
            continue
        f = tf.extractfile(ang)
        for ln in io.TextIOWrapper(f, encoding="utf-8", errors="ignore"):
            sel = ln.rstrip("\n").split("\t")
            if len(sel) < 3:
                continue
            try:
                i = int(sel[0])
            except ValueError:
                continue
            if i >= len(lang):
                lang.extend(b"\x00" * (i + 1 - len(lang)))
            lang[i] = kode_lang(sel[1])
            n_sent += 1
print("kalimat dipetakan: %d · id maks %d" % (n_sent, len(lang) - 1), flush=True)


def bahasa(i):
    return lang[i] if 0 <= i < len(lang) else 0


# ---------- PASS 2: tautan -> kategori ----------
ind_eng = defaultdict(list)          # eng_id -> [ind_id]
edges = {k: array.array("I") for k in KODES}   # pasangan mentah per bahasa
MAKS_ID = len(lang)
n_link = n_pakai = 0
with tarfile.open(os.path.join(TAT, "links.tar.bz2"), "r:bz2") as tf:
    ang = tf.getmembers()[0]
    f = tf.extractfile(ang)
    for ln in io.TextIOWrapper(f, encoding="utf-8", errors="ignore"):
        sel = ln.split("\t")
        if len(sel) < 2:
            continue
        n_link += 1
        try:
            a, b = int(sel[0]), int(sel[1])
        except ValueError:
            continue
        la, lb = bahasa(a), bahasa(b)
        if not la or not lb:
            continue
        if la == ENG and lb == IND:
            ind_eng[a].append(b); n_pakai += 1
        elif lb == ENG and la == IND:
            ind_eng[b].append(a); n_pakai += 1
        elif la == IND and lb <= 8:
            e = edges[KODES[lb - 1]]; e.append(a); e.append(b); n_pakai += 1
        elif lb == IND and la <= 8:
            e = edges[KODES[la - 1]]; e.append(a); e.append(b); n_pakai += 1
        elif la <= 8 and lb == ENG:
            e = edges[KODES[la - 1]]; e.append(a); e.append(b); n_pakai += 1
        elif lb <= 8 and la == ENG:
            e = edges[KODES[lb - 1]]; e.append(a); e.append(b); n_pakai += 1
print("tautan dibaca %d · relevan %d · ind-eng %d" %
      (n_link, n_pakai, sum(len(v) for v in ind_eng.values())), flush=True)

# ---------- PASS 3: teks kalimat yang dipakai ----------
pasangan = {k: [] for k in KODES}    # (sid, rid) per bahasa
for k in KODES:
    e = edges[k]
    for i in range(0, len(e) - 1, 2):
        a, b = e[i], e[i + 1]
        # a & b: sisi non-ind (X) dan sisi ind ATAU eng
        if bahasa(a) == KODE2IDX[k] and bahasa(b) == IND:
            pasangan[k].append((a, b, 1))
        elif bahasa(b) == KODE2IDX[k] and bahasa(a) == IND:
            pasangan[k].append((b, a, 1))
        elif bahasa(a) == KODE2IDX[k] and bahasa(b) == ENG:
            for ind_id in ind_eng.get(b, ())[:MAKS_PIVOT]:
                pasangan[k].append((a, ind_id, 2))
        elif bahasa(b) == KODE2IDX[k] and bahasa(a) == ENG:
            for ind_id in ind_eng.get(a, ())[:MAKS_PIVOT]:
                pasangan[k].append((b, ind_id, 2))
for k in KODES:
    # dedupe (sid, rid) + cap
    lihat, unik = set(), []
    for sid, rid, jarak in pasangan[k]:
        if (sid, rid) in lihat:
            continue
        lihat.add((sid, rid))
        unik.append((sid, rid, jarak))
    pasangan[k] = unik[:MAKS_PASANGAN]
    print("%-3s pasangan kandidat: %d" % (k, len(unik)), flush=True)

butuh = set()
for k in KODES:
    for sid, rid, _ in pasangan[k]:
        butuh.add(sid); butuh.add(rid)
print("ID teks dibutuhkan: %d" % len(butuh), flush=True)
teks = {}
with tarfile.open(os.path.join(TAT, "sentences.tar.bz2"), "r:bz2") as tf:
    for ang in tf:
        if not ang.isfile():
            continue
        f = tf.extractfile(ang)
        for ln in io.TextIOWrapper(f, encoding="utf-8", errors="ignore"):
            sel = ln.rstrip("\n").split("\t")
            if len(sel) < 3:
                continue
            try:
                i = int(sel[0])
            except ValueError:
                continue
            if i in butuh:
                teks[i] = sel[2]
print("teks terkumpul: %d" % len(teks), flush=True)

# ---------- tulis ----------
for k in KODES:
    n_bocor = n_hilang = 0
    baris, lihat_teks = [], set()
    # hindari dobel dgn korpus-paralel lama [teks pasangan]
    lama = set()
    p_lama = os.path.join(KP, "%s.jsonl" % k)
    if os.path.isfile(p_lama):
        for ln in io.open(p_lama, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            lama.add((r.get("s", "").strip(), r.get("r", "").strip()))
    for sid, rid, jarak in pasangan[k]:
        s, r = teks.get(sid), teks.get(rid)
        if not s or not r:
            n_hilang += 1
            continue
        if sid in id_uji or rid in id_uji or s.strip() in teks_uji or r.strip() in teks_uji:
            n_bocor += 1
            continue
        if (s.strip(), r.strip()) in lama:
            continue
        if (s.strip(), r.strip()) in lihat_teks:
            continue
        lihat_teks.add((s.strip(), r.strip()))
        baris.append({"s": s, "sid": str(sid), "r": r, "rid": str(rid),
                      "jarak": jarak, "sumber": "dump-tatoeba"})
    keluar = os.path.join(KP, "dump-%s.jsonl" % k)
    io.open(keluar, "w", encoding="utf-8", newline="\n").write(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in baris) + "\n")
    print("%-3s tulis %d [buang uji %d · teks hilang %d] -> %s" %
          (k, len(baris), n_bocor, n_hilang, os.path.basename(keluar)), flush=True)
print("SELESAI", flush=True)
