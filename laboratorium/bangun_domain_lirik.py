# -*- coding: utf-8 -*-
"""BANGUN KORPUS DOMAIN LIRIK (di LUAR Genius): lirik asli + romanisasi
(transliteration/Romanization/Romaji) + terjemahan Indonesia — SEJAJAR BARIS
(kaedah ll-X-Y sama antarhalaman). Sumber: lyricstranslate.com (CC BY 3.0
lisensi situs; teks lagu berhak cipta -> LOKAL, tidak di-push).
Keluar: hasil/bench-kamus/domain-lirik/<kode>.jsonl
Pakai: python bangun_domain_lirik.py [--bahasa ja,ko]"""
import io, os, re, sys, json, time, html, urllib.request

OUT = "C:/Users/STAR Corps/Documents/frasa/hasil/bench-kamus/domain-lirik"
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
a = sys.argv
PILIH = a[a.index("--bahasa") + 1].split(",") if "--bahasa" in a else None

def ambil(url):
    for coba in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception:
            time.sleep(1.5)
    return ""

def baris_ll(t):
    """[(nomor, teks)] dari div ll-X-Y (urut kemunculan; ll = verse-line)."""
    hasil = []
    for m in re.finditer(r'<div class="ll-(\d+)-(\d+)">(.*?)</div>', t, re.S):
        teks = html.unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip()
        if teks:
            hasil.append((int(m.group(1)), int(m.group(2)), teks))
    return hasil

def tag_bahasa(t):
    """[(label, href)] terjemahan dari tag halaman — label teks atau title utk #2."""
    out = []
    for m in re.finditer(r'<a class="tags__tag tag" href="(/en/[^"]+)"([^>]*)>([^<]{1,30})</a>', t):
        href, attr, teks = m.group(1), m.group(2), m.group(3).strip()
        tm = re.search(r'title="([^"]+)"', attr)
        label = (tm.group(1) if tm and teks.startswith("#") else teks)
        out.append((label, href))
    return out

kand = json.load(io.open(os.path.join(OUT, "kandidat.json"), encoding="utf-8"))
for kode, daftar in sorted(kand.items()):
    if PILIH and kode not in PILIH:
        continue
    p_out = os.path.join(OUT, "%s.jsonl" % kode)
    sudah = set()
    if os.path.isfile(p_out):
        for ln in io.open(p_out, encoding="utf-8"):
            sudah.add(json.loads(ln)["url"])
    n = 0
    for item in daftar:
        url = "https://www.lyricstranslate.com" + item["href"]
        if url in sudah:
            continue
        t = ambil(url)
        if not t:
            continue
        jud = re.search(r"<title>([^<]+)</title>", t)
        tags = tag_bahasa(t)
        id_link = next((h for l, h in tags if l.lower().startswith("indonesian")), None)
        rom_link = next((h for l, h in tags
                         if l.lower() in ("transliteration", "romanization", "romaji", "romanisation", "romanized")), None)
        if not id_link and not rom_link:
            continue
        asli = baris_ll(t)
        rec = {"kode": kode, "url": url,
               "judul": html.unescape(jud.group(1)) if jud else item["href"],
               "asli": [[v, l, x] for v, l, x in asli], "romanisasi": [], "terjemahan": []}
        if rom_link:
            rec["romanisasi"] = [[v, l, x] for v, l, x in baris_ll(ambil("https://www.lyricstranslate.com" + rom_link))]
            time.sleep(0.3)
        if id_link:
            rec["terjemahan"] = [[v, l, x] for v, l, x in baris_ll(ambil("https://www.lyricstranslate.com" + id_link))]
            time.sleep(0.3)
        with io.open(p_out, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        n += 1
        print("%-3s %s | asli %d · rom %d · id %d" %
              (kode, item["href"][:40], len(rec["asli"]), len(rec["romanisasi"]), len(rec["terjemahan"])), flush=True)
        time.sleep(0.4)
    print("== %s: %d lagu baru" % (kode, n), flush=True)
print("SELESAI ->", OUT)
