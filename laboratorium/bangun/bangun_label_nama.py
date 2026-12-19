# -*- coding: utf-8 -*-
"""PERLUAS DAFTAR NAMA dari gloss Wiktionary (sumber sudah di tangan):
pola 'given name/surname/placename/family name/...' -> gabung ke label-<lang>.json
(kolom 'nama' / 'toponim'; struktur lama TETAP, hanya daftar yang bertambah).
Sumber: C:/tmp/kaikki/gloss_*.json + laboratorium/sumber/kaikki-baru (CC BY-SA)."""
import io, os, re, json, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
K4 = os.path.join(R, "kamus", "04-tata-bahasa")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
POLA_NAMA = re.compile(r"(given name|surname|family name|male name|female name|unisex name|"
                       r"first name|middle name|patronymic|diminutive of| hypocoristic)", re.I)
POLA_TEMPAT = re.compile(r"(placename|place name|toponym|city|capital|province|"
                         r"country|island|river|mountain|village|district)", re.I)

# gloss per bahasa (file lama) + kaikki-baru (km/lo/my)
sumber = {
    "thai": "Thai", "japanese": "Japanese", "korean": "Korean",
    "chinese": "Chinese", "russian": "Russian", "malay": "Malay",
    "tagalog": "Tagalog", "vietnamese": "Vietnamese",
    "khmer": "Khmer", "lao": "Lao", "burmese": "Burmese", "tetum": "Tetum",
    "english": "English", "indonesian": "Indonesian",
}
kumpul = {}     # nama_file -> {"nama": set, "toponim": set}
for nama, f in sumber.items():
    p = os.path.join(R, "laboratorium", "sumber", "kaikki-baru", f + ".jsonl")
    if not os.path.isfile(p):
        print("  (sumber belum ada: %s)" % f)
        continue
    h = kumpul.setdefault(nama, {"nama": set(), "toponim": set()})
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        g = " ".join((s.get("glosses") or [""])[0] for s in (r.get("senses") or [])[:2])
        w = r.get("word", "").strip()
        if not w or len(w) < 2:
            continue
        # penanda kaikki lama 'proper noun' + baru 'name' [2026-12-14]
        if r.get("pos") in ("proper noun", "name") or POLA_NAMA.search(g):
            h["nama"].add(w)
        elif POLA_TEMPAT.search(g):
            h["toponim"].add(w)
for nama, k3 in (("khmer", "Khmer"), ("lao", "Lao"), ("burmese", "Burmese")):
    p = os.path.join(R, "laboratorium", "sumber", "kaikki-baru", k3 + ".jsonl")
    if not os.path.isfile(p):
        continue
    h = kumpul.setdefault(nama, {"nama": set(), "toponim": set()})
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        g = " ".join((s.get("glosses") or [""])[0] for s in (r.get("senses") or [])[:2])
        w = r.get("word", "").strip()
        if not w or len(w) < 2:
            continue
        # penanda kaikki lama 'proper noun' + baru 'name' [2026-12-14]
        if r.get("pos") in ("proper noun", "name") or POLA_NAMA.search(g):
            h["nama"].add(w)
        elif POLA_TEMPAT.search(g):
            h["toponim"].add(w)

# gabung ke label-<lang>.json
total = 0
for nama, h in sorted(kumpul.items()):
    p = os.path.join(K4, "label-%s.json" % nama)
    if not os.path.isfile(p):
        d = {"aturan": {"jenis": "nama/toponim/merek = JANGAN diterjemahkan (cukup romanisasi)"},
             "jumlah_token_bank": 0, "nama": [], "toponim": [], "kata+nama": [], "kata+toponim": []}
    else:
        d = json.load(io.open(p, encoding="utf-8"))
    n0 = len(d.get("nama", [])) + len(d.get("toponim", []))
    for kunci, s in (("nama", h["nama"]), ("toponim", h["toponim"])):
        daftar = set(d.get(kunci, []))
        # [fix 2026-12-15] O(n): kunci nkey dihitung SEKALI lalu di-update —
        # versi lama {nkey(x) for x in daftar} dibangun ulang PER KATA = O(|s|x|daftar|)
        # [198rb x 79rb = nyangkut 4,9 jam, ditemukan py-spy subagent tetum]
        kunci_daftar = {nkey(x) for x in daftar}
        for w in s:
            kw = nkey(w)
            if kw not in kunci_daftar:
                kunci_daftar.add(kw)
                daftar.add(w)
        d[kunci] = sorted(daftar)
    n1 = len(d.get("nama", [])) + len(d.get("toponim", []))
    d.setdefault("aturan", {})["sumber_tambahan"] = "gloss Wiktionary (kaikki) 2026-12-12"
    io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1))
    print("%-11s +%d (total %d -> %d)" % (nama, n1 - n0, n0, n1))
    total += n1 - n0
print("TOTAL nama/toponim baru:", total)
