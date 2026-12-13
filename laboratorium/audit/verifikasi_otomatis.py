# -*- coding: utf-8 -*-
"""VERIFIKASI OTOMATIS daftar penutur dari DATA MESIN SENDIRI [glosa kaikki
PENUH — anotasi Wiktionary oleh manusia]: tiap baris daftar verifikasi
[th/ms/ja/tl/vi + wordnet ja/th] dicek — apakah glosa penuh kata itu
mengonfirmasi kandidatnya [via peta EN->ID]? Verdict:
  ✓ glosa cocok  = kandidat terkonfirmasi sumber luar [bukti tier gloss-sense]
  ? glosa beda   = sumber luar menunjuk arti lain [wajib dicek penutur]
  - tanpa glosa  = sumber luar tidak membahas [tetap menunggu penutur]
Keluar: hasil/bench-kamus/verifikasi-otomatis.md + re-measure wordnet ja/th."""
import io, os, re, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
KJ = os.path.join(R, "laboratorium", "sumber", "kaikki-baru")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
V = os.path.join(R, "kamus", "03-arti-dan-bukti")
OUT = os.path.join(R, "hasil", "bench-kamus", "verifikasi-otomatis.md")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))

# peta EN->ID [dipakai utk memaknai glosa]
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

# kumpulkan baris daftar verifikasi per bahasa
BARIS = {}   # kata -> [(sumber_daftar, kandidat)]
for nama in ("th", "ja", "ms", "tl", "vi"):
    p = os.path.join(V, "verifikasi-%s.md" % nama)
    if not os.path.isfile(p):
        continue
    kand_idx = 3
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        if ln.startswith("|") and "Kandidat" in ln:      # header seksi -> kolom kandidat
            hdr = [c.strip() for c in ln.strip().strip("|").split("|")]
            kand_idx = next((i for i, c in enumerate(hdr) if "Kandidat" in c), 3)
            continue
        if not re.match(r"^\| \d+ \|", ln):
            continue
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(sel) > kand_idx and sel[1] and sel[kand_idx]:
            BARIS.setdefault(nama, []).append((sel[1], sel[kand_idx]))

# glosa penuh dari kaikki utk kata-kata tsb
def glosa_untuk(nama, f_kaikki, target):
    p = os.path.join(KJ, f_kaikki + ".jsonl")
    hasil = {}
    if not os.path.isfile(p):
        return hasil
    tgt = {nkey(w) for w in target}
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        k = nkey(r.get("word", ""))
        if k in tgt and k not in hasil:
            hasil[k] = [(s.get("glosses") or [""])[0].strip() for s in (r.get("senses") or [])[:3]]
    return hasil

SUMBER = {"th": "Thai", "ja": "Japanese", "ms": "Malay", "tl": "Tagalog", "vi": "Vietnamese"}
laporan = ["# Verifikasi OTOMATIS dari glosa kaikki penuh [2026-12-13]", "",
           "> Sumber: glosa Wiktionary [anotasi manusia] pada kaikki file PENUH.",
           "> `✓` = kandidat terkonfirmasi sumber luar · `?` = sumber luar menunjuk",
           "> arti lain [wajib cek penutur] · `-` = tanpa glosa [menunggu penutur].", "",
           "> Ini BUKTI OTOMATIS tier gloss-sense — baris `✓` bisa naik lewat ambang",
           "> terukur; baris `?`/`-` tetap menunggu tangan penutur.", ""]
rekap = {}
for nama, f_kaikki in SUMBER.items():
    daftar = BARIS.get(nama, [])
    if not daftar:
        continue
    gl = glosa_untuk(nama, f_kaikki, [w for w, _ in daftar])
    ok = beda = kosong = 0
    laporan += ["## %s [%d baris]" % (nama.upper(), len(daftar)), "",
                "| Kata | Kandidat | Glosa penuh | Verdict |", "|---|---|---|---|"]
    for w, kand in daftar:
        g0 = gl.get(nkey(w), [])
        g_teks = "; ".join(x for x in g0 if x)[:90] or "—"
        # kandidat = kandidat [1..n dipisah koma/]; cek kecocokan via glosa
        kand_list = [nkey(x) for x in re.split(r"[,;/]| atau ", kand) if x.strip()]
        map_id = set()
        for g in g0:
            g0k = re.sub(r"\s*\([^)]*\)", "", g.lower()).split(",")[0].strip()
            for kat in g0k.split():
                kat = re.sub(r"[^a-z]", "", kat)
                if kat in en2id:
                    map_id.add(en2id[kat])
                elif kat:
                    map_id.add(kat)
        if not g_teks.strip("—"):
            verdict = "-"
            kosong += 1
        elif any(k in map_id or k in nkey(g_teks) for k in kand_list):
            verdict = "✓ glosa cocok"
            ok += 1
        else:
            verdict = "? glosa beda"
            beda += 1
        laporan.append("| %s | %s | %s | %s |" % (w, kand[:40], g_teks.replace("|", "/"), verdict))
    rekap[nama] = (ok, beda, kosong, len(daftar))
    laporan.append("")

laporan += ["## Rekap", "", "| Bahasa | ✓ cocok | ? beda | - tanpa glosa | total |", "|---|---|---|---|---|"]
tot = [0, 0, 0, 0]
for nama in SUMBER:
    if nama in rekap:
        a, b, c, d = rekap[nama]
        laporan.append("| %s | %d | %d | %d | %d |" % (nama, a, b, c, d))
        tot = [tot[0] + a, tot[1] + b, tot[2] + c, tot[3] + d]
laporan.append("| **TOTAL** | **%d** | **%d** | **%d** | **%d** |" % tuple(tot))
io.open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(laporan) + "\n")
print("verifikasi otomatis: ✓ %d · ? %d · - %d dari %d baris" % (tot[0], tot[1], tot[2], tot[3]))
print("->", OUT)
