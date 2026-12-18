# -*- coding: utf-8 -*-
"""Promosi kandidat 03/mesin -> 07-terverifikasi dengan gerbang kalibrasi >80%.
Menjaga aturan peta-kata-silang.md:
  1. Kalibrasi akurasi pada irisan (kandidat ∩ bank) wajib > 0.80
  2. Kata baru wajib ada di inventaris 05/01 (07 ⊆ 01)
  3. Hanya arti tunggal bersih yang dipromosikan
"""
import json, os, re, sys, unicodedata

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_ROOT, "mesin"))
from romanisasi import _romanize_local

KAMUS = os.path.join(_ROOT, "kamus")
KODE_FILE = {
    "id": "indonesian", "ms": "malay", "tl": "tagalog", "vi": "vietnamese",
    "th": "thai", "ja": "japanese", "zh": "chinese", "en": "english",
    "ru": "russian", "ko": "korean", "tet": "tetum", "km": "khmer",
    "lo": "lao", "my": "burmese",
}
_norm = lambda s: unicodedata.normalize("NFC", s).strip()

def _bersih(s):
    s = re.sub(r"\s*\([^)]*\)", "", str(s or "").split(",")[0]).strip().lower()
    if not s or len(s) > 30 or any(c in s for c in "?!\"'0123456789"):
        return ""
    return s

def _muat_bank(nama_bhs):
    bank = {}
    d07 = os.path.join(KAMUS, "07-terverifikasi")
    for fn in sorted(os.listdir(d07)):
        if re.fullmatch(re.escape(nama_bhs) + r"-\d+\.md", fn):
            for ln in open(os.path.join(d07, fn), encoding="utf-8"):
                m = re.match(r"^\| \d+ \| ([^|]+?) \| [^|]*? \| ([^|]*?) \|", ln)
                if m:
                    bank[_norm(m.group(1)).lower()] = _bersih(m.group(2))
    return bank

def _muat_inventaris(nama_bhs):
    inv = {}
    p = os.path.join(KAMUS, "05-perluasan-frekuensi", f"inventaris-{nama_bhs}.txt")
    if os.path.isfile(p):
        for idx, ln in enumerate(open(p, encoding="utf-8", errors="ignore"), 1):
            w = ln.split("\t", 1)[0].strip()
            if w:
                inv[_norm(w).lower()] = (w, idx)
    return inv

def promosikan_bahasa(kode, batas_promosi=5000, ambang=0.80):
    nama_bhs = KODE_FILE[kode]
    bank = _muat_bank(nama_bhs)
    inv = _muat_inventaris(nama_bhs)
    if not bank or not inv:
        return

    d03 = os.path.join(KAMUS, "03-arti-dan-bukti", "mesin")
    antrean = []

    for fn in sorted(os.listdir(d03)):
        if not (fn.startswith(f"padanan-kandidat-{nama_bhs}-") and fn.endswith(".jsonl")):
            continue
        cocok = total_kalibrasi = 0
        kandidat_file = []

        for ln in open(os.path.join(d03, fn), encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            kata_asli = _norm(r.get("kata", ""))
            k_low = kata_asli.lower()
            kands = r.get("kandidat") or []
            if not k_low or not kands:
                continue
            arti_0 = _bersih(kands[0])
            if not arti_0:
                continue

            if k_low in bank:
                total_kalibrasi += 1
                if arti_0 == bank[k_low]:
                    cocok += 1
            elif k_low in inv:
                kandidat_file.append((inv[k_low][1], inv[k_low][0], arti_0))

        akurasi = (cocok / total_kalibrasi) if total_kalibrasi >= 20 else 0.0
        print(f"  [{kode}] {fn}: kalibrasi {cocok}/{total_kalibrasi} ({akurasi:.1%})")
        if akurasi >= ambang:
            antrean.extend(kandidat_file)

    if not antrean:
        return

    # Urutkan berdasarkan peringkat frekuensi inventaris 05 (frek teratas dulu)
    antrean.sort(key=lambda x: x[0])
    terpilih, dilihat = [], set(bank.keys())
    for frek, kata_asli, arti in antrean:
        if kata_asli.lower() in dilihat:
            continue
        dilihat.add(kata_asli.lower())
        terpilih.append((kata_asli, arti, frek))
        if len(terpilih) >= batas_promosi:
            break

    if not terpilih:
        return

    d07 = os.path.join(KAMUS, "07-terverifikasi")
    shard = 1
    while os.path.isfile(os.path.join(d07, f"{nama_bhs}-{shard:02d}.md")):
        shard += 1
    out_path = os.path.join(d07, f"{nama_bhs}-{shard:02d}.md")

    with open(out_path, "w", encoding="utf-8", newline="\n") as out:
        out.write("| no | kata | romanisasi | arti | frek |\n|---|---|---|---|---|\n")
        for idx, (kata, arti, frek) in enumerate(terpilih, 1):
            rom = _romanize_local(kata) or "\u2014"
            out.write(f"| {idx} | {kata} | {rom} | {arti} | {frek} |\n")
    print(f"  -> PROMOSI [{kode}]: +{len(terpilih)} entri lolos gerbang >80% ke {os.path.basename(out_path)}")

if __name__ == "__main__":
    for k in ("th", "tl", "vi", "ko", "ja", "zh", "ms", "ru"):
        promosikan_bahasa(k, batas_promosi=8000, ambang=0.80)
