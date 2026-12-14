# -*- coding: utf-8 -*-
"""GABUNG multi-sumber ke bank per bahasa (operator 2026-12-12):
'kumpulkan kata dari multi sumber di bank kata, susun filenya campur sesuai
bahasa — tidak ada pemisahan file antar swadesh dan lainnya'.
- kata sumber yang belum ada di bank -> baris bank penuh (Romanisasi mesin,
  Arti dari 03 bila ada, Frek = peringkat korpus paralel / 999999 bila tak ada)
- bank diurut abjad + dinomori ulang berlanjut antar file (maks 20.000/file)
- bagian sumber+lisensi file sumber DIARSIPKAN ke sumber-kata.md, lalu file
  kata terpisah DIHAPUS (kata hidup hanya di bank)"""
import io, os, re, json, unicodedata
from collections import defaultdict, Counter

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
PAR = os.path.join(R, "laboratorium", "korpus-paralel")
import sys
sys.path.insert(0, R)
from terjemahan import romanisasi_baris

nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))
KODE = {"chinese": "zh", "japanese": "ja", "korean": "ko", "malay": "ms",
        "russian": "ru", "tagalog": "tl", "thai": "th", "vietnamese": "vi",
        "english": "en", "indonesian": "id"}
BESAR = 999999

# frekuensi korpus paralel per bahasa (sumber)
frek_korpus = {}
for f in os.listdir(PAR) if os.path.isdir(PAR) else []:
    if f.endswith(".jsonl"):
        kode = f[:-6]
        c = Counter()
        for ln in io.open(os.path.join(PAR, f), encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            for w in re.findall(r"[^\W\d_]+", r.get("s", ""), flags=re.UNICODE):
                c[nkey(w)] += 1
        urut = sorted(c.values(), reverse=True)
        frek_korpus[kode] = (c, urut)

def peringkat(kode, w):
    if kode not in frek_korpus:
        return BESAR
    c, urut = frek_korpus[kode]
    n = c.get(w)
    if not n:
        return BESAR
    return urut.index(n) + 1 if n in urut else BESAR

# arti dari mesin (03)
arti_mesin = {}
for f in sorted(os.listdir(M)):
    m = re.fullmatch(r"padanan-kandidat-([a-z]+)-\d+\.jsonl", f)
    if not m:
        continue
    d = arti_mesin.setdefault(m.group(1), {})
    for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        a = r.get("arti_bank") or r.get("arti")
        if a and nkey(r.get("kata", "")) not in d:
            d[nkey(r["kata"])] = re.sub(r"\s*\([^)]*\)", "", str(a).split(",")[0]).strip()

arsip = ["", "## 4. Arsip sumber per bahasa (dari file yang digabung ke bank, 2026-12-12)",
         "", "> Semua kata kini hidup di `07-terverifikasi/<lang>-N.md` (campur semua sumber).",
         "> Bagian sumber+lisensi dari file lama diarsipkan di bawah.", ""]
n_baru_total = 0
for f in sorted(os.listdir(K1)):
    m = re.fullmatch(r"([a-z-]+)\.md", f)
    if not m or f in ("sumber-kata.md", "sumber-kata.md"):
        continue
    bhs = m.group(1)
    bhs_bank = "english" if bhs == "english-uk" else bhs   # english-uk = varian en
    p = os.path.join(K1, f)
    # 1) baca bank lama
    baris = {}
    files_bank = sorted(x for x in os.listdir(K1) if re.fullmatch(re.escape(bhs_bank) + r"-\d+\.md", x))
    for fb in files_bank:
        for ln in io.open(os.path.join(K1, fb), encoding="utf-8", errors="ignore"):
            r = re.match(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$", ln)
            if r:
                k = nkey(r.group(1))
                if k not in baris:
                    baris[k] = (r.group(1), r.group(2), r.group(3), int(r.group(4)))
    # 2) sumber: baris kata + arsip non-kata
    baru = {}
    isi_sumber = io.open(p, encoding="utf-8", errors="ignore").read().splitlines()
    for ln in isi_sumber:
        r = re.match(r"^\| \d+ \| ([^|]+) \| ([^|]*) \|$", ln) or re.match(r"^\| \d+ \| ([^|]+) \|$", ln)
        if r:
            roms = [x.strip() for x in (r.group(2) if r.lastindex and r.lastindex >= 2 and r.group(2) else "").split(",")]
            vs = [x.strip() for x in r.group(1).split(",")]
            for i, v in enumerate(vs):
                k = nkey(v)
                if k and k not in baris and k not in baru:
                    rom = roms[i] if i < len(roms) and roms[i] not in ("", "\u2014") else ""
                    baru[k] = (v, rom)
    # arsip teks sumber (judul + bagian non-tabel)
    teks = [l for l in isi_sumber if not re.match(r"^\|", l)]
    arsip += ["### " + f, ""] + teks + [""]
    if not files_bank:
        print("  %s: TANPA bank bagian — dilewati (dokumen)" % f)
        continue
    # 3) bangun baris baru
    for k, (v, rom) in baru.items():
        rom = rom or romanisasi_baris(v, KODE.get(bhs, bhs)) if KODE.get(bhs) else rom
        arti = arti_mesin.get(KODE.get(bhs, ""), {}).get(k, "")
        baris[k] = (v, rom or "\u2014", arti or "\u2014", peringkat(KODE.get(bhs, ""), k))
    # 4) tulis ulang: urut abjad, nomor berlanjut, maks 20.000/file
    urut = sorted(baris.values(), key=lambda x: nkey(x[0]))
    for fb in files_bank:
        os.remove(os.path.join(K1, fb))
    n = 0
    idx = 0
    while idx < len(urut):
        potong = urut[idx:idx + 20000]
        nama = "%s-%d.md" % (bhs_bank, n + 1)
        out = ["# %s — bank kata (campur semua sumber, bagian %d)" % (bhs_bank, n + 1),
               "",
               "> Format: `| \u2116 | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor",
               "> berlanjut antar file · maks 20.000 baris/file · **tanpa potong**.",
               "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, nama), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
        n += 1
    n_baru_total += len(baru)
    os.remove(p)
    print("  %-14s +%d kata -> %d file bank (%d total)" % (f, len(baru), n, len(urut)))

io.open(os.path.join(K1, "sumber-kata.md"), "a", encoding="utf-8", newline="\n").write("\n".join(arsip) + "\n")
print("TOTAL kata digabung:", n_baru_total)
print("SELESAI")
