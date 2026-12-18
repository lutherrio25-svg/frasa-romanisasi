# -*- coding: utf-8 -*-
"""Tambal label-shield (nama & toponim) untuk km, lo, my, tet dari PanLex CC0."""
import csv, json, os, re, unicodedata

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PANLEX_DIR = os.path.join(_ROOT, "laboratorium", "sumber", "panlex")
LABEL_DIR = os.path.join(_ROOT, "kamus", "04-tata-bahasa")

TARGET = {"km": "khm-000", "lo": "lao-000", "my": "mya-000", "tet": "tet-000"}
NAMA_FILE = {"km": "khmer", "lo": "lao", "my": "burmese", "tet": "tetum"}
_norm = lambda s: unicodedata.normalize("NFC", s).strip()

def tambal_label_sea():
    expr_txt = {}
    with open(os.path.join(PANLEX_DIR, "expr.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            lv = row["langvar"]
            if lv in ("eng-000", "ind-000", *TARGET.values()):
                expr_txt[row["id"]] = (lv, _norm(row["txt"]))

    konsep = {}
    with open(os.path.join(PANLEX_DIR, "denotation.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            info = expr_txt.get(row["expr"])
            if info and info[1]:
                konsep.setdefault(row["meaning"], {}).setdefault(info[0], []).append(info[1])

    # Deteksi meaning yang merupakan Proper Noun (kapital di EN/ID, bukan singkatan)
    meaning_nama = set()
    for m_id, grup in konsep.items():
        ref = grup.get("eng-000", []) + grup.get("ind-000", [])
        if any(re.fullmatch(r"[A-Z][a-z]{2,}(?:\s+[A-Z][a-z]{2,})*", w) for w in ref):
            meaning_nama.add(m_id)

    for kode, lv in TARGET.items():
        path_json = os.path.join(LABEL_DIR, f"label-{NAMA_FILE[kode]}.json")
        data = json.load(open(path_json, encoding="utf-8")) if os.path.isfile(path_json) else {}
        existing = {w for v in data.values() if isinstance(v, list) for w in v}

        baru = set()
        for m_id in meaning_nama:
            for kata in konsep.get(m_id, {}).get(lv, []):
                if kata not in existing and 2 <= len(kata) <= 25:
                    if kode == "tet" and not kata[:1].isupper():
                        continue
                    baru.add(kata)

        if baru:
            data.setdefault("nama", []).extend(sorted(baru))
            data["nama"] = sorted(set(data["nama"]))
            with open(path_json, "w", encoding="utf-8", newline="\n") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"[{kode}] +{len(baru)} label nama/toponim ditambahkan (total: {len(data['nama'])})")

if __name__ == "__main__":
    tambal_label_sea()
