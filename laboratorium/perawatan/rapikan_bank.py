# -*- coding: utf-8 -*-
"""RAPIKAN BANK: hilangkan duplikat sumber<->bank (varian yang sudah ada di bank
dibuang dari tabel sumber; konsep Swadesh & varian unik TETAP) + perbaiki
duplikat mesin. Cadangan: git (semua perubahan bisa di-rollback)."""
import io, os, re, json, unicodedata
from collections import Counter

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))

# --- kumpulkan kunci kata bank per bahasa (hanya file bagian -N.md) ---
bank = {}
for f in sorted(os.listdir(K1)):
    m = re.fullmatch(r"([a-z-]+?)-\d+\.md", f)
    if not m:
        continue
    bhs = m.group(1)
    s = bank.setdefault(bhs, set())
    for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
        r = re.match(r"^\| \d+ \| ([^|]+) \|", ln)
        if r:
            s.add(nkey(r.group(1)))
print("bank kata unik per bahasa:", {k: len(v) for k, v in sorted(bank.items())})

# --- bersihkan tabel sumber <lang>.md ---
total_buang = 0
for f in sorted(os.listdir(K1)):
    if not re.fullmatch(r"([a-z-]+)\.md", f) or f == "sumber-kata.md":
        continue
    bhs = f[:-3]
    p = os.path.join(K1, f)
    milik = bank.get(bhs, set())
    if not milik:
        continue
    out = []
    buang = 0
    for ln in io.open(p, encoding="utf-8", errors="ignore").read().splitlines():
        m = re.match(r"^\| (\d+) \| ([^|]+) \| ([^|]*) \|$", ln)
        if not m:
            out.append(ln)
            continue
        nomor, varian, rom = m.group(1), m.group(2), m.group(3)
        vs = [x.strip() for x in varian.split(",")]
        rs = [x.strip() for x in rom.split(",")]
        if len(vs) == len(rs) and any(nkey(v) in milik for v in vs):
            pasangan = [(v, r) for v, r in zip(vs, rs) if nkey(v) not in milik]
            buang += len(vs) - len(pasangan)
            if not pasangan:
                continue                          # seluruh baris terduplikasi
            vs2, rs2 = zip(*pasangan)
            out.append("| %s | %s | %s |" % (nomor, ", ".join(vs2), ", ".join(rs2)))
        elif any(nkey(v) in milik for v in vs) and len(vs) == 1:
            buang += 1
            continue
        else:
            out.append(ln)                        # tak selaras -> biarkan utuh
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    if buang:
        print("  %-14s varian duplikat dibuang: %d" % (f, buang))
        total_buang += buang
print("TOTAL varian sumber dibuang:", total_buang)

# --- perbaiki mesin: duplikat lintas file + internal kandidat ---
for jenis in ("padanan-kandidat", "padanan-en"):
    per_bhs = {}
    for f in sorted(os.listdir(M)):
        m = re.fullmatch(re.escape(jenis) + r"-([a-z]+)-\d+\.jsonl", f)
        if m:
            per_bhs.setdefault(m.group(1), []).append(f)
    for bhs, files in per_bhs.items():
        lihat = {}
        for f in files:
            p = os.path.join(M, f)
            baris = []
            for ln in io.open(p, encoding="utf-8", errors="ignore"):
                try:
                    r = json.loads(ln)
                except Exception:
                    baris.append(ln)
                    continue
                k = nkey(r.get("kata", ""))
                kand = r.get("kandidat") or []
                if isinstance(kand, list):
                    r["kandidat"] = list(dict.fromkeys(str(c).strip() for c in kand))
                if k in lihat:                    # duplikat lintas file -> gabung
                    lama = lihat[k]
                    lk = lama.get("kandidat") or []
                    lama["kandidat"] = list(dict.fromkeys([str(c).strip() for c in lk] +
                                                          [str(c).strip() for c in (r.get("kandidat") or [])]))
                    continue
                lihat[k] = r
                baris.append(json.dumps(r, ensure_ascii=False))
            io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(x.rstrip("\n") for x in baris) + "\n")
print("mesin dirapikan")
print("SELESAI")
