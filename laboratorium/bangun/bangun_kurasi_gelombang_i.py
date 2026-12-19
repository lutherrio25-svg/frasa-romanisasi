# -*- coding: utf-8 -*-
"""GELOMBANG I — impor kurasi parsial ke 07-terverifikasi [idempoten].

Sumber:
  1. hasil/review-pengetahuan/verdicts.json — verdict kurasi pengetahuan
     {kode: {nomor_baris: arti}}; kata diambil dari baris bernomor sama di
     hasil/review-pengetahuan/<kode>.txt.
  2. kurasi-a-siap.json / pool_draft.json (scratch) — seleksi kurasi-A dari
     entri benar=false {kode: [{kata, arti, catatan}]}.

Aturan operator TETAP: makna TUNGGAL [arti tanpa ";"]; ragu TIDAK masuk
[posisi tercatat di _rej.json dibuang dari seleksi kurasi-A; indeks baris
tercatat dibuang dari jalur verdict]; rom = romanisasi_baris [mesin];
frek = inventaris 05 [999999 bila tak tercatat]. Idempotent: nkey sudah ada
di 07 -> dilewati; duplikat dalam run -> dilewati.
Keluar: baris `| № | Kata | Romanisasi | Arti | Frek |` ditambahkan ke
kamus/07-terverifikasi/<nama>-<bagian>.md [cap 49.999 baris/file],
ringkasan +N per bahasa ke stdout dan scratch/gelombang_i_counts.json.
Dipakai: python laboratorium/bangun/bangun_kurasi_gelombang_i.py
"""
import io, json, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRATCH = "C:/Users/STAR Corps/AppData/Local/hermes/profiles/joko/cache/scratch"
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

CAP = 49999
KODE2NAMA = {"en": "english", "id": "indonesian", "ja": "japanese",
             "km": "khmer", "ko": "korean", "lo": "lao", "ms": "malay",
             "my": "burmese", "ru": "russian", "tet": "tetum", "th": "thai",
             "tl": "tagalog", "vi": "vietnamese", "zh": "chinese"}
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def bersih(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", " ").replace("\u200b", "")).strip()


# ---------- kumpulkan kandidat: [kode] -> [(kata, arti, blok, posisi)] ----------
kandidat = {}

# 1) verdicts.json + <kode>.txt sebagai sumber kata
vp = os.path.join(R, "hasil", "review-pengetahuan", "verdicts.json")
verdict = json.load(io.open(vp, encoding="utf-8"))
kata_review = {}
for kode in verdict:
    m = {}
    p = os.path.join(R, "hasil", "review-pengetahuan", "%s.txt" % kode)
    if os.path.exists(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            mm = re.match(r"^\s*(\d+)\.\s*([^|]+?)\s*(?:\||$)", ln)
            if mm:
                m[int(mm.group(1))] = bersih(mm.group(2))
    kata_review[kode] = m
for kode, mp in verdict.items():
    for idx, arti in mp.items():
        i = int(idx)
        w = kata_review.get(kode, {}).get(i)
        if w and bersih(arti):
            kandidat.setdefault(kode, []).append((w, bersih(arti), "verdict", i))

# 2) seleksi kurasi-A [kurasi-a-siap.json / pool_draft.json]
pool = {}
pool_nama = None
for nama in ("kurasi-a-siap.json", "pool_draft.json"):
    p = os.path.join(SCRATCH, nama)
    if os.path.exists(p):
        pool = json.load(io.open(p, encoding="utf-8"))
        pool_nama = nama
        break
for kode, items in pool.items():
    for i, e in enumerate(items):
        w, a = bersih(e.get("kata", "")), bersih(e.get("arti", ""))
        if w and a:
            kandidat.setdefault(kode, []).append((w, a, "pool", i))

# 3) catatan tolak _rej.json -> posisi ragu dibuang
rej = json.load(io.open(os.path.join(SCRATCH, "_rej.json"), encoding="utf-8"))
ban_pool, ban_verdict = {}, {}
for key, idxs in rej.items():
    if "_" in key:
        kode = key.rsplit("_", 1)[1]
    else:
        print("REJ %-12s : %d posisi tanpa kode bahasa -> dicatat, tak terpetakan" % (key, len(idxs)))
        continue
    if kode not in KODE2NAMA:
        print("REJ %-12s : kode tak dikenal -> dilewati" % key)
        continue
    n = len(pool.get(kode, []))
    dipool = [i for i in idxs if i < n]
    if dipool:
        ban_pool.setdefault(kode, set()).update(dipool)
    if n and max(idxs) >= n:
        print("REJ %-12s : %d/%d posisi di luar seleksi %s (n=%d) -> hanya yang dalam rentang dibuang"
              % (key, sum(1 for i in idxs if i >= n), len(idxs), kode, n))
    ban_verdict.setdefault(kode, set()).update(i for i in idxs if 1 <= i <= 300)

# ---------- tulis ke 07 ----------
d7 = os.path.join(R, "kamus", "07-terverifikasi")
total_baru, contoh, rekap = 0, [], {}
for kode in sorted(kandidat):
    nama = KODE2NAMA[kode]
    frek = {}
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    if os.path.exists(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            if not ln.strip():
                continue
            w, _, fr = ln.rstrip("\n").rpartition("\t")
            if w and fr.isdigit():
                frek[nkey(w)] = int(fr)
    ada = set()
    bagian = []
    for f in sorted(os.listdir(d7)):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m:
            bagian.append(int(m.group(1)))
            for ln in io.open(os.path.join(d7, f), encoding="utf-8", errors="ignore"):
                mm = ROW07.match(ln.rstrip("\n"))
                if mm:
                    ada.add(nkey(mm.group(1)))
    tolak_ragu = tolak_majemuk = 0
    baru, terlihat = [], set()
    for w, a, blok, pos in kandidat[kode]:
        if blok == "pool" and pos in ban_pool.get(kode, ()):
            tolak_ragu += 1
            continue
        if blok == "verdict" and pos in ban_verdict.get(kode, ()):
            tolak_ragu += 1
            continue
        if ";" in a:
            tolak_majemuk += 1
            continue
        k = nkey(w)
        if not k or k in ada or k in terlihat:
            continue
        terlihat.add(k)
        rom = bersih(romanisasi_baris(w, kode)) or w
        baru.append((w, rom, a, frek.get(k, 999999)))
    if not baru:
        print("%-9s : 0 baris baru [ragu %d · majemuk %d · sudah ada %d]"
              % (nama, tolak_ragu, tolak_majemuk, len(kandidat[kode])))
        rekap[nama] = 0
        continue
    # cap 49.999 baris/file: lanjut ke bagian berikutnya bila perlu
    tujuan = bagian[-1] if bagian else 1
    dst = os.path.join(d7, "%s-%d.md" % (nama, tujuan))
    isi = io.open(dst, encoding="utf-8", errors="ignore").read() if os.path.exists(dst) else ""
    no = max([int(m.group(1)) for m in re.finditer(r"^\| (\d+) \|", isi, re.M)] or [0])
    baris_file = len(re.findall(r"^\| \d+ \|", isi, re.M))
    out = []
    for w, rom, a, fr in baru:
        if baris_file >= CAP:
            tujuan += 1
            dst = os.path.join(d7, "%s-%d.md" % (nama, tujuan))
            isi, no, baris_file = "", 0, 0
        no += 1
        baris_file += 1
        out.append((dst, "| %d | %s | %s | %s | %d |" % (no, w, rom, a, fr)))
    per_dst = {}
    for dst, baris in out:
        per_dst.setdefault(dst, []).append(baris)
    for dst, baris in per_dst.items():
        with io.open(dst, "a", encoding="utf-8", newline="\n") as fh:
            if os.path.getsize(dst) and io.open(dst, "rb").read()[-1:] != b"\n":
                fh.write("\n")
            fh.write("\n".join(baris) + "\n")
    total_baru += len(baru)
    rekap[nama] = len(baru)
    if len(contoh) < 3:
        contoh.extend(out[i][1] for i in range(min(3 - len(contoh), len(out))))
    print("%-9s : +%d baris baru [ragu %d · majemuk %d · sudah ada/skip %d] -> %s"
          % (nama, len(baru), tolak_ragu, tolak_majemuk,
             len(kandidat[kode]) - len(baru) - tolak_ragu - tolak_majemuk,
             os.path.basename(out[-1][0])))
print("TOTAL BARU: %d baris" % total_baru)
for c in contoh:
    print("CONTOH %s" % c)
json.dump({"pool_sumber": pool_nama, "total": total_baru, "per_bahasa": rekap,
           "contoh": contoh},
          io.open(os.path.join(SCRATCH, "gelombang_i_counts.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
