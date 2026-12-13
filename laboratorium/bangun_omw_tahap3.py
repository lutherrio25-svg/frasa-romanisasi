# -*- coding: utf-8 -*-
"""BANGUN POS TAHAP 3 dari Open Multilingual WordNet 1.4 [sumber luar,
anotasi ahli bahasa — bukan mesin]:
- POS dari sufiks sinset ['00001740-a' -> adj] utk ja/zh/th/ms -> 04/mesin
  [hanya utk kata yang BELUM punya gol; jangan menimpa tag Wiktionary]
- BONUS: pasangan kata->Indonesia via hub wn-data-ind [sinset sama] ->
  mesin/omw-<lang>.jsonl [bukti sinset, utk promosi terukur berikutnya]
Keluaran aman git: dipecah 200rb baris."""
import io, os, re, json, zipfile, unicodedata
from collections import defaultdict

R = "C:/Users/STAR Corps/Documents/frasa"
Z = os.path.join(R, "laboratorium", "sumber", "omw", "omw.zip")
M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
OUT3 = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
GOL = {"n": "kata benda", "v": "kata kerja", "a": "kata sifat", "r": "kata keterangan",
       "s": "kata sifat"}

z = zipfile.ZipFile(Z)

def parse(path, kode):
    """{sinset: ([kata], pos)} dari file OMW."""
    out = defaultdict(lambda: ([], ""))
    for ln in z.read(path).decode("utf-8", "ignore").splitlines():
        if ln.startswith("#"):
            continue
        sel = ln.split("\t")
        if len(sel) < 2:
            continue
        syn = sel[0].strip()
        m = re.match(r"([\d]+)-([nvars])$", syn)
        if not m:
            continue
        pos = GOL.get(m.group(2), "")
        field = sel[1]
        if field.startswith(kode + ":lemma"):
            w = sel[2].strip() if len(sel) > 2 else ""
            if w and w not in out[syn][0]:
                out[syn][0].append(w)
                out[syn] = (out[syn][0], pos)
    return out

ind = parse("omw-1.4/msa/wn-data-ind.tab", "ind")
print("hub ind: %d sinset" % len(ind), flush=True)

BHS = {"jpn": "japanese", "cmn": "chinese", "tha": "thai", "zsm": "malay"}
PATH = {"jpn": "omw-1.4/jpn/wn-data-jpn.tab", "cmn": "omw-1.4/cow/wn-data-cmn.tab",
        "tha": "omw-1.4/tha/wn-data-tha.tab", "zsm": "omw-1.4/msa/wn-data-zsm.tab"}
for kode_omw, nama in BHS.items():
    data = parse(PATH[kode_omw], kode_omw)
    # POS per kata [suara terbanyak]
    votes = defaultdict(Counter) if False else defaultdict(lambda: defaultdict(int))
    for syn, (katas, pos) in data.items():
        if not pos:
            continue
        for w in katas:
            votes[nkey(w)][pos] += 1
    # gabung ke pos-<nama>-1.jsonl [isi gap saja]
    p_pos = os.path.join(M, "pos-%s-1.jsonl" % nama)
    rows, sudah = [], set()
    if os.path.isfile(p_pos):
        for ln in io.open(p_pos, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
                rows.append(r)
                sudah.add(nkey(r.get("kata", "")))
            except Exception:
                pass
    n_pos = 0
    for w, d in votes.items():
        if not w or w in sudah:
            continue
        gol = max(d.items(), key=lambda x: x[1])[0]
        rows.append({"kata": w, "pos": ["omw"], "golongan": [gol],
                     "sumber": "OMW WordNet 1.4 [anotasi ahli, CC BY 4.0]"})
        sudah.add(w)
        n_pos += 1
    with io.open(p_pos, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # BONUS pasangan omw<->ind via sinset [disimpan utk promosi terukur]
    pasangan = []
    for syn, (katas, _p) in data.items():
        id_kata = ind.get(syn, ([], ""))[0]
        if not id_kata:
            continue
        for w in katas[:2]:
            for arti in id_kata[:2]:
                pasangan.append({"kata": w, "arti": arti, "sinset": syn,
                                 "sumber": "OMW 1.4 x Wordnet Bahasa [bukti sinset]"})
    n_bagi = 0
    for i in range(0, len(pasangan), 200000):
        pot = pasangan[i:i + 200000]
        with io.open(os.path.join(OUT3, "omw-%s-%d.jsonl" % (nama, i // 200000 + 1)),
                     "w", encoding="utf-8", newline="\n") as f:
            for r in pot:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        n_bagi += 1
    print("%-9s sinset %6d · POS baru %6d · pasangan omw %7d [%d file]" %
          (nama, len(data), n_pos, len(pasangan), n_bagi), flush=True)
print("SELESAI")
