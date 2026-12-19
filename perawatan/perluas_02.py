# -*- coding: utf-8 -*-
"""PERLUAS 02-kalimat dari korpus-paralel [ID Tatoeba asli].
Per bahasa: ambil kalimat 's' + 'sid' dari laboratorium/korpus-paralel/<kode>.jsonl,
prioritas jarak=1 [pasangan langsung], APPEND ke 02-kalimat/<nama>.md [25 kalimat
pertama tak disentuh — kontrak P2 tahap-2 memakai 25 baris awal].
Romanisasi diisi mesin romanisasi [kecuali id: '—'].
Target: total ~300 kalimat per bahasa. Idempoten [dedupe by kalimat]."""
import io, os, json, re, glob, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, R)
from mesin import romanize as _romanize

KODE2NAMA = {"burmese": "my", "chinese": "zh", "english": "en", "indonesian": "id",
             "japanese": "ja", "khmer": "km", "korean": "ko", "lao": "lo",
             "malay": "ms", "russian": "ru", "tagalog": "tl", "tetum": "tet",
             "thai": "th", "vietnamese": "vi"}
TARGET = 1000

for nama, kode in KODE2NAMA.items():
    p02 = os.path.join(R, "kamus", "02-kalimat", "%s.md" % nama)
    pkr = os.path.join(R, "laboratorium", "korpus-paralel", "%s.jsonl" % kode)
    if not os.path.isfile(p02) or not os.path.isfile(pkr):
        print("%-10s SKIP [sumber hilang]" % nama)
        continue
    t = io.open(p02, encoding="utf-8").read()
    # baris existing [hanya baris data]
    rows = [l for l in t.splitlines() if re.match(r"^\| \d+ \|", l)]
    punya = set()
    for l in rows:
        m = re.match(r"^\| \d+ \| ([^|]+) \|", l)
        if m:
            punya.add(m.group(1).strip())
    # kandidat dari korpus [jarak 1 dulu]
    kand = []
    seen = set(punya)
    with io.open(pkr, encoding="utf-8", errors="ignore") as f:
        for ln in f:
            try:
                r = json.loads(ln)
            except Exception:
                continue
            s = (r.get("s") or "").strip()
            sid = str(r.get("sid") or "")
            if not s or s in seen or "|" in s:
                continue
            seen.add(s)
            kand.append((r.get("jarak", 9), s, sid))
    kand.sort(key=lambda x: x[0])   # jarak kecil = kualitas tinggi
    butuh = max(0, TARGET - len(rows))
    baru = kand[:butuh]
    if not baru:
        print("%-10s %d baris [sudah penuh/sumber habis]" % (nama, len(rows)))
        continue
    out = []
    for i, (_, s, sid) in enumerate(baru, len(rows) + 1):
        rom = "—" if kode == "id" else _romanize(s)
        out.append("| %d | %s | %s | `%s` |" % (i, s.replace("|", "/"), rom, sid))
    t = t.rstrip("\n") + "\n" + "\n".join(out) + "\n"
    io.open(p02, "w", encoding="utf-8", newline="\n").write(t)
    print("%-10s +%d kalimat -> %d total" % (nama, len(baru), len(rows) + len(baru)))
print("SELESAI — jalankan uji_tahap2 utk konfirmasi")
