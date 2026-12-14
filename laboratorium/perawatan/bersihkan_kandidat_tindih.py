# -*- coding: utf-8 -*-
"""Bersihkan kandidat utk kata yang SUDAH punya arti bank [hierarki bukti:
bank menang; kandidat hanya utk kata tanpa arti]. Terbukti dari kasus
'абсолютно': baris kandidat v2 junk ['meninggal'] membajak bank ['mutlak']."""
import io, os, re, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
def tanpa_stres(w):
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if not (0x300 <= ord(c) <= 0x36F))
    return unicodedata.normalize("NFC", w)
ROW = re.compile(r"^\| \d+ \| ([^|]+) \|")

bank = {}
for f in sorted(os.listdir(K1)):
    m = re.fullmatch(r"([a-z-]+?)-\d+\.md", f)
    if not m:
        continue
    b = bank.setdefault(m.group(1), set())
    for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
        mm = ROW.match(ln)
        if mm:
            b.add(nkey(mm.group(1)))
            b.add(nkey(tanpa_stres(mm.group(1))))

KODE2NAMA = {"ja": "japanese", "th": "thai", "ko": "korean", "zh": "chinese",
             "ru": "russian", "tl": "tagalog", "ms": "malay", "vi": "vietnamese",
             "km": "khmer", "lo": "lao", "my": "burmese", "tet": "tetum",
             "en": "english", "id": "indonesian"}
total = 0
for f in sorted(os.listdir(M)):
    if not f.startswith("padanan-kandidat-") or not f.endswith(".jsonl"):
        continue
    nama = f[len("padanan-kandidat-"):-6].rsplit("-", 1)[0]
    kunci_bank = bank.get(nama)
    if not kunci_bank:
        continue
    rows, n_del = [], 0
    for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        k = nkey(r.get("kata", ""))
        if k in kunci_bank or nkey(tanpa_stres(r.get("kata", ""))) in kunci_bank:
            n_del += 1
            continue
        rows.append(r)
    if n_del:
        with io.open(os.path.join(M, f), "w", encoding="utf-8", newline="\n") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("%-42s hapus %6d" % (f, n_del))
        total += n_del
print("TOTAL kandidat tumpang-tindih bank dihapus:", total)
