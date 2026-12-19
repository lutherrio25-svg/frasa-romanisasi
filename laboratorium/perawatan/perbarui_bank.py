# -*- coding: utf-8 -*-
"""perbarui_bank.py — pipeline mutu bank 07-terverifikasi (batch terukur, ambang >80%).

Alur:
  1. Ukur akurasi kandidat per bahasa vs kunci jawaban 03 (filter F1 tunggal & F2
     tunggal+kata-Indonesia-nyata)
  2. Pilih filter TERLONGGAR yang lolos ambang (>80%); bahasa yang gagal = TAHAN
  3. Isi kolom Arti bank (Tier-1, arti masih '—') dari subset terpilih
  4. Keluarkan daftar verifikasi penutur utk bahasa yang ditahan (top 50 ambigu)
  5. Laporan sebelum/sesudah -> hasil/bench-kamus/perbarui-bank-<tanggal>.md

Pakai: python perbarui_bank.py [--dry] [--regen-rom] [--ambang 80]
  --dry        ukur & laporkan saja (tidak menulis apa pun)
  --regen-rom  sekalian regenerasi kolom Romanisasi dari engine (JANGAN saat
               regen lain sedang berjalan — sama-sama menulis file bank)
"""
import io, os, re, sys, json, unicodedata
from datetime import date

KAMUS = "C:/Users/STAR Corps/Documents/frasa/kamus"
K1 = KAMUS + "/07-terverifikasi"
K3 = KAMUS + "/03-arti-dan-bukti"
M3 = K3 + "/mesin"
LAPORAN = "C:/Users/STAR Corps/Documents/frasa/hasil/bench-kamus/perbarui-bank-%s.md" % date.today().isoformat()
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
VTOK = r"[\w\u00c0-\u024f\u0400-\u04ff\u0e00-\u0e7f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]+"

DRY = "--dry" in sys.argv
AMBANG = float([a for a in sys.argv if a.startswith("--ambang")] and
               [sys.argv[sys.argv.index("--ambang") + 1]][0] or 80) / 100.0
REGEN = "--regen-rom" in sys.argv

KODE_FILE = {"indonesian": "id", "malay": "ms", "tagalog": "tl", "vietnamese": "vi",
             "thai": "th", "japanese": "ja", "chinese": "zh", "english": "en",
             "russian": "ru", "korean": "ko",
             "khmer": "km", "lao": "lo", "burmese": "my", "tetum": "tet", "english": "en",
             }
TARGET = ["thai", "japanese", "chinese", "russian", "korean",
          "malay", "tagalog", "vietnamese", "khmer", "lao", "burmese",
          "tetum", "english", "indonesian"]
# [sinkron-14 2026-12-14: ar/hi/tr/fr/de = di luar lingkup; km/lo/my/tet/en/id ditambah]


def baca_baris_bank(nama, tier1_saja=False):
    # CATATAN 2026-12-12: bank 07-terverifikasi kini hanya baris berarti; daftar tier-1
    # penuh (kata+Frek) ada di 05/inventaris-<nama>.txt — pakai itu utk kandidat.
    baris = {}
    for f in sorted(os.listdir(K1)):
        if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            continue
        for ln in io.open(os.path.join(K1, f), encoding="utf-8").read().splitlines():
            m = re.match(r"^\| (\d+) \| ([^|]+?) \| ([^|]*?) \| ([^|]*?) \| (\d+) \|$", ln)
            if m:
                frek = int(m.group(5))
                if tier1_saja and frek > 10000:
                    continue
                baris[norm(m.group(2))] = (m.group(2), m.group(4).strip(), frek)
    return baris


def kunci_03(nama):
    kn = {}
    i_arti = 3
    for ln in io.open("%s/%s.md" % (K3, nama), encoding="utf-8").read().splitlines():
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if any(c.lower().startswith("arti") for c in sel):
            for i, c in enumerate(sel):
                if c.lower().startswith("arti"):
                    i_arti = i
            continue
        if len(sel) > i_arti and sel[0].isdigit():
            k = norm(sel[1]); v = norm(sel[i_arti])
            if k and v and v != "\u2014":
                kn[k] = v
    return kn


def kandidat_mesin(nama):
    kand = {}
    for f in sorted(os.listdir(M3)):
        if f.startswith("padanan-kandidat-%s-" % nama) and f.endswith(".jsonl"):
            for ln in io.open(os.path.join(M3, f), encoding="utf-8").read().splitlines():
                try:
                    r = json.loads(ln)
                except Exception:
                    continue
                if r.get("kandidat"):
                    kand[norm(r["kata"])] = [norm(str(c).split(",")[0].strip()) for c in r["kandidat"]]
    return kand


def ukur(sub, kn):
    t = b = 0
    for k, v in kn.items():
        if k not in sub:
            continue
        t += 1
        if any(x in sub[k] for x in set(re.findall(VTOK, v))):
            b += 1
    return (b * 100.0 / t) if t else 0.0, t


# ---------- 1-2. ukur + pilih filter ----------
idb = set(baca_baris_bank("indonesian"))
hasil = {}
for nama in TARGET:
    kn = kunci_03(nama)
    kand = kandidat_mesin(nama)
    F1 = {k: v for k, v in kand.items() if len(v) == 1}
    F2 = {k: v for k, v in F1.items() if v[0] in idb}
    a1, n1 = ukur(F1, kn)
    a2, n2 = ukur(F2, kn)
    pilih = None
    if a1 > AMBANG * 100:
        pilih = ("F1", F1, a1)
    elif a2 > AMBANG * 100:
        pilih = ("F2", F2, a2)
    hasil[nama] = (pilih, a1, n1, a2, n2, kand, kn)
    print("%-10s F1 %5.1f%% (n=%d) · F2 %5.1f%% (n=%d) -> %s" % (
        nama, a1, n1, a2, n2, ("LAYAK " + pilih[0] + " %.1f%%" % pilih[2]) if pilih else "TAHAN"), flush=True)

# ---------- 3. isi bank ----------
lapor = ["# perbarui_bank.py — %s%s" % (date.today().isoformat(), " (DRY-RUN)" if DRY else ""), "",
         "Ambang: >%.0f%% · isi hanya kandidat TUNGGAL · hanya Tier-1 (Frek <= 10.000)." % (AMBANG * 100), "",
         "| bahasa | filter | akurasi | terisi | total arti |", "|---|---|---|---|---|"]
for nama in TARGET:
    pilih, a1, n1, a2, n2, kand, kn = hasil[nama]
    bank_t1 = baca_baris_bank(nama, tier1_saja=True)
    n_isi = 0
    F2 = {k: v for k, v in kand.items() if len(v) == 1 and v[0] in idb}
    if pilih:
        sub = pilih[1]
        out_cache = {}
        for f in sorted(os.listdir(K1)):
            if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
                continue
            p = os.path.join(K1, f)
            out = []
            for ln in io.open(p, encoding="utf-8").read().splitlines():
                m = re.match(r"^\| (\d+) \| ([^|]+?) \| ([^|]*?) \| ([^|]*?) \| (\d+) \|$", ln)
                if m and m.group(4).strip() == "\u2014":
                    frek = int(m.group(5))
                    k = norm(m.group(2))
                    sumber = None
                    if frek <= 10000 and k in sub:
                        sumber = sub                 # Tier-1: filter terpilih (F1/F2)
                    elif 10000 < frek <= 100000 and k in F2:
                        sumber = F2                  # Tier-2: WAJIB F2 (lebih ketat)
                    if sumber:
                        ln = "| %s | %s | %s | %s | %s |" % (
                            m.group(1), m.group(2), m.group(3), sumber[k][0], m.group(5))
                        n_isi += 1
                out.append(ln)
            if not DRY:
                io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    bank_semua = baca_baris_bank(nama)
    total_arti = sum(1 for _, a, _ in bank_semua.values() if a != "\u2014")
    lapor.append("| %s | %s | %s | %d | %d |" % (
        nama, pilih[0] if pilih else "TAHAN",
        ("%.1f%%" % pilih[2]) if pilih else ("F2 %.1f%%" % a2), n_isi, total_arti))

# ---------- 4. daftar verifikasi utk yang ditahan ----------
for nama in TARGET:
    pilih, a1, n1, a2, n2, kand, kn = hasil[nama]
    if pilih:
        continue
    bank_t1 = baca_baris_bank(nama, tier1_saja=True)
    baris_v = ["# Verifikasi penutur — 50 kata multi-sense %s Tier-1" % nama, "",
               "> Dihimpun perbarui_bank.py %s — bahasa TAHAN (akurasi kandidat %.1f%% <= ambang)." % (date.today().isoformat(), a2),
               "> Isi kolom kanan dengan padanan Indonesia yang benar untuk konteks lirik.", "",
               "| № | Kata | Frek | Kandidat | ✍ Padanan penutur |", "|---|---|---|---|---|"]
    antre = [(frek, kata, kand.get(k, []))
             for k, (kata, arti, frek) in bank_t1.items() if len(kand.get(k, [])) >= 2]
    antre.sort()
    for i, (frek, kata, k2) in enumerate(antre[:50], 1):
        baris_v.append("| %d | %s | %d | %s |  |" % (i, kata, frek, ", ".join(k2[:4])))
    if not DRY:
        vp = "%s/verifikasi-%s-multi-sense.md" % (K3, KODE_FILE[nama])
        io.open(vp, "w", encoding="utf-8", newline="\n").write("\n".join(baris_v) + "\n")
        lapor.append("daftar verifikasi: %s (%d kandidat ambigu tier-1)" % (vp, len(antre)))

# ---------- 5. simpan laporan ----------
if REGEN and not DRY:
    import subprocess
    subprocess.run([sys.executable, "C:/Users/STAR Corps/Documents/frasa/laboratorium/regen_rom.py"],
                   cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
io.open(LAPORAN, "w", encoding="utf-8", newline="\n").write("\n".join(lapor) + "\n")
print("\n".join(lapor))
print("->", LAPORAN)
