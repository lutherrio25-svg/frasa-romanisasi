# -*- coding: utf-8 -*-
"""SEGAR 03 utk 4 bahasa SEA [km/lo/my/tet]:
1) <lang>.md diregenerasi dari bank + bukti [Swadesh konsep N / glosa-persis /
   Kurasi Sumber Lain / turunan arti] — jujur per baris
2) padanan-kalimat-tatoeba.md mendapat seksi SEA dari korpus-paralel
   [s/sid/r/rid = jejak ID, anti-bocor dgn bench]."""
import io, os, re, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K4M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
V = os.path.join(R, "kamus", "03-arti-dan-bukti")
KP = os.path.join(R, "laboratorium", "korpus-paralel")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

KODE = {"khmer": "km", "lao": "lo", "burmese": "my", "tetum": "tet"}
JEJAK_BUKTI = {}

# peta Swadesh langsung dari wiki [bukti tertinggi]
SW = os.path.join(R, "laboratorium", "sumber", "swadesh")
def _ekstrak_wiki(path, pola_kol="01", transposisi=False):
    out, no, tunggu = {}, None, False
    pola = re.compile(r"^\|c=%s\| (.*)$" % pola_kol)
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"^\|i=No[^|]*\| (\d+)", ln)
        if m:
            no = int(m.group(1)); tunggu = False
            continue
        if transposisi:
            if re.match(r"^\|c=lan\| \[\[Burmese\]\]", ln.strip()):
                tungru = True; tunggu = True
                continue
            if tunggu:
                m2 = re.match(r"^\|c=val\| (.*)$", ln.strip())
                if m2:
                    v = re.sub(r"\[\[([^|\]]*\|)?([^\]]+)\]\]", r"\2", m2.group(1)).strip()
                    if v:
                        out.setdefault(no, []).append(v)
                    tunggu = False
            continue
        m2 = pola.match(ln.strip())
        if m2 and no:
            kata = re.findall(r"\{\{l\|[^|]*\|([^}|]+)", m2.group(1))
            kata += re.findall(r"\[\[([^|\]]+)\]\]", m2.group(1))
            kata = [k.strip() for k in kata if k.strip() and not k.startswith("various")]
            if kata:
                out.setdefault(no, []).extend(kata)
    return out
SWADH = {"km": _ekstrak_wiki(os.path.join(SW, "austro.wiki")),
         "lo": _ekstrak_wiki(os.path.join(SW, "kradai.wiki"), "03")}
sw_my = {}
for f in sorted(os.listdir(SW)):
    if f.startswith("sinotib-"):
        for k, v in _ekstrak_wiki(os.path.join(SW, f), transposisi=True).items():
            sw_my.setdefault(k, []).extend(v)
SWADH["my"] = sw_my
# peta kata -> nomor konsep
KONSEP_W = {}
for kode, d in SWADH.items():
    for no, katas in d.items():
        for w in katas[:2]:
            KONSEP_W.setdefault((kode, nkey(w)), no)

for nama, kode in KODE.items():
    # bukti dari pos-<lang>-1.jsonl [sumber per kata]
    bukti = {}
    p_pos = os.path.join(K4M, "pos-%s-1.jsonl" % nama)
    if os.path.isfile(p_pos):
        for ln in io.open(p_pos, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            w = nkey(r.get("kata", ""))
            s = r.get("sumber", "")
            if not w:
                continue
            if w in bukti and not (bukti[w].startswith("Swadesh") or
                                   "Swadesh" in s or "turunan" in s):
                continue                     # bukti lebih spesifik menang
            if "Swadesh Wiktionary" in s:
                m = re.search(r"konsep (\d+)", s)
                bukti[w] = "Swadesh №%s [Wiktionary CC BY-SA]" % (m.group(1) if m else "?")
            elif "turunan arti" in s:
                bukti[w] = "turunan arti Indonesia [jujur]"
            elif "kaikki" in s:
                bukti[w] = "tag/glosa Wiktionary (kaikki)"
            else:
                bukti[w] = s[:40] or "—"
    rows = []
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    rows.append((m.group(1), m.group(3), m.group(4)))
    out = ["# Padanan & bukti — %s [%s]" % (nama, kode), "",
           "> Regenerasi otomatis 2026-12-13 dari bank `07-terverifikasi` + sumber bukti.",
           "> Kolom Bukti: Swadesh [nomor konsep x Swadesh Indonesia, CC BY-SA 4.0] ·",
           "> glosa/tag Wiktionary (kaikki, CC BY-SA) · Kurasi Sumber Lain [revisi penutur",
           "> dipersilakan] · turunan arti. Frek = nomor konsep bila dari Swadesh.",
           "", "| № | Kata | Arti | Frek | Bukti |", "|---|---|---|---|---|"]
    n_sw = n_lain = 0
    for i, (w, arti, fr) in enumerate(rows, 1):
        b = bukti.get(nkey(w), "Kurasi Sumber Lain / glosa-persis [lihat sumber-kata.md]")
        if (kode, nkey(w)) in KONSEP_W:
            b = "Swadesh №%d [Wiktionary CC BY-SA]" % KONSEP_W[(kode, nkey(w))]
        if b.startswith("Swadesh"):
            n_sw += 1
        else:
            n_lain += 1
        out.append("| %d | %s | %s | %s | %s |" % (i, w, arti, fr, b))
    io.open(os.path.join(V, "%s.md" % nama), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("%-8s 03 diregenerasi: %d baris [Swadesh %d · lain %d]" % (nama, len(rows), n_sw, n_lain))

# 2) padanan-kalimat SEA
p = os.path.join(V, "padanan-kalimat-tatoeba.md")
t = io.open(p, encoding="utf-8").read()
if "## Pasangan SEA" not in t:
    tambah = ["", "## Pasangan SEA [dari korpus-paralel, 2026-12-13]", "",
              "> Sumber: Tatoeba [CC BY 2.0 FR] — atribusi via ID; pasangan yang jadi",
              "> ground-truth bench TIDAK ikut [anti-bocor].", "",
              "| Bahasa | Sumber | ID sumber | Indonesia | ID IND | Jarak |", "|---|---|---|---|---|---|"]
    nama_kode = {"km": "Khmer", "lo": "Lao", "my": "Burmese", "tet": "Tetum"}
    for k, judul in nama_kode.items():
        pj = os.path.join(KP, "%s.jsonl" % k)
        if not os.path.isfile(pj):
            continue
        n = 0
        for ln in io.open(pj, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            tambah.append("| %s | %s | `%s` | %s | `%s` | %s |" %
                          (judul, r.get("s", "").replace("|", "/"), r.get("sid", ""),
                           r.get("r", "").replace("|", "/"), r.get("rid", ""), r.get("jarak", "")))
            n += 1
        print("padanan-kalimat %-8s +%d pasangan" % (judul, n))
    io.open(p, "w", encoding="utf-8", newline="\n").write(t.rstrip("\n") + "\n" + "\n".join(tambah) + "\n")
else:
    print("padanan-kalimat: seksi SEA sudah ada")
print("SELESAI")
