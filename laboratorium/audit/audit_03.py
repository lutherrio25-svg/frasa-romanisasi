"""Audit turunan 01/05 -> 03 (kamus/03-arti-dan-bukti/**).

Cek: (a) kunci kata 1-token di mesin/ yang tak ada di 01/05 [frasa multi-kata = sah],
     (b) duplikat kunci dalam file sama, (c) jsonl rusak / field wajib hilang,
     (d) angka README 03 vs disk, (e) baris tabel tak lengkap di padanan-kalimat-*.md.

Pakai : python "laboratorium/audit/audit_03.py" [--fix]
--fix : perbaiki HANYA kesalahan format + duplikat dalam 03
        (baris rusak/duplikat dibuang; kunci nyasar TIDAK dihapus - tugas kurasi).
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZONA = ROOT / "kamus" / "03-arti-dan-bukti"
MESIN = ZONA / "mesin"
K01 = ROOT / "kamus" / "01-kata"
K05 = ROOT / "kamus" / "05-perluasan-frekuensi"

KODE = {
    "en": "english", "id": "indonesian", "ja": "japanese", "km": "khmer",
    "ko": "korean", "lo": "lao", "ms": "malay", "my": "burmese",
    "ru": "russian", "tet": "tetum", "th": "thai", "tl": "tagalog",
    "vi": "vietnamese", "zh": "chinese",
}

# (nama-famil, pola file, field wajib)
FAMILI = [
    ("padanan-kandidat", re.compile(r"^padanan-kandidat-([a-z]+)(?:-\d+)?\.jsonl$"), ["kata", "kandidat"]),
    ("frasa", re.compile(r"^frasa-([a-z]+)(?:-\d+)?\.jsonl$"), ["kata", "frasa", "padanan"]),
    ("ibm1", re.compile(r"^ibm1-([a-z]+)\.jsonl$"), ["kata", "pilihan"]),
    ("pilihan-statistik", re.compile(r"^pilihan-statistik-([a-z]+)\.jsonl$"), ["kata", "pilihan"]),
    ("kamus-luar", re.compile(r"^kamus-luar-([a-z]+)\.jsonl$"), ["kata", "pilihan"]),
    ("kolokasi-pmi", re.compile(r"^kolokasi-pmi-([a-z]+)\.jsonl$"), ["kata", "pmi"]),
]


def muat_kosakata():
    """kunci dikenal per bahasa dari 01-kata + 05 inventaris (huruf kecil juga)."""
    kenal = collections.defaultdict(set)
    for p in sorted(K01.glob("*.md")):
        lang = p.stem.rsplit("-", 1)[0]
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            s = line.strip()
            if not s.startswith("|"):
                continue
            parts = [x.strip() for x in s.strip("|").split("|")]
            if len(parts) >= 2 and parts[0].isdigit() and parts[1]:
                kenal[lang].add(parts[1])
    for p in sorted(K05.glob("inventaris-*.txt")):
        lang = p.stem.split("-", 1)[1]
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            w = line.split("\t")[0].strip()
            if w:
                kenal[lang].add(w)
    for lang in list(kenal):
        kenal[lang] |= {w.lower() for w in kenal[lang]}
    return kenal


def audit_jsonl(path, lang, wajib, kenal, fix):
    """Kembalikan dict hasil + (opsional) tulis ulang file tanpa baris rusak/duplikat."""
    a, b, c = [], [], []
    seen = set()
    kept = []
    baris_baca = 0
    frasa_sah = 0
    with path.open(encoding="utf-8", errors="strict") as f:
        for no, line in enumerate(f, 1):
            s = line.rstrip("\r\n")
            if not s.strip():
                c.append((no, "baris kosong", ""))
                continue
            baris_baca += 1
            try:
                obj = json.loads(s)
            except Exception as e:
                c.append((no, "json rusak", str(e)[:60]))
                continue
            if not isinstance(obj, dict):
                c.append((no, "bukan objek JSON", ""))
                continue
            hilang = [k for k in wajib if k not in obj]
            if hilang:
                c.append((no, "field wajib hilang: " + ",".join(hilang), ""))
                continue
            kunci = obj.get("kata")
            if not isinstance(kunci, str) or not kunci.strip():
                c.append((no, "'kata' kosong/bukan string", ""))
                continue
            if kunci in seen:
                b.append((no, kunci, ""))
                continue  # duplikat dibuang saat fix; tak perlu cek (a)
            seen.add(kunci)
            nilai_periksa = []
            for kf in ("kata", "frasa"):
                v = obj.get(kf)
                if isinstance(v, str) and v.strip() and v not in nilai_periksa:
                    nilai_periksa.append(v)
            for v in nilai_periksa:
                toks = v.split()
                if len(toks) >= 2:
                    frasa_sah += 1
                elif v not in kenal.get(lang, ()) and v.lower() not in kenal.get(lang, ()):
                    a.append((no, v, kf))
            kept.append(s)
    if fix:
        tmp = path.with_suffix(".jsonl.tmp")
        with tmp.open("w", encoding="utf-8", newline="\n") as f:
            for s in kept:
                f.write(s + "\n")
        tmp.replace(path)
    return {"a": a, "b": b, "c": c, "baris": baris_baca, "frasa_sah": frasa_sah,
            "dibuang": baris_baca + sum(1 for x in c if x[1] == "baris kosong") - len(kept)}


def audit_md(path, fix):
    """(e) baris tabel tak lengkap: jumlah sel beda dari header / sel kosong / pipa hilang."""
    e = []
    teks = path.read_text(encoding="utf-8", errors="replace")
    lines = teks.splitlines()
    expected = None
    diubah = False
    for no, line in enumerate(lines, 1):
        s = line.strip()
        if not s:
            expected = None
            continue
        if not s.startswith("|") and "|" in s:
            continue
        if not s.startswith("|"):
            expected = None
            continue
        if not s.endswith("|") and fix:
            lines[no - 1] = line + " |"
            s = lines[no - 1].strip()
            diubah = True
        cells = [x.strip() for x in s.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{2,}:?", x) for x in cells if x):
            expected = len(cells)
            continue
        if expected is None:
            continue
        if len(cells) != expected:
            e.append((no, f"jumlah sel {len(cells)} != header {expected}", s[:80]))
        elif any(not x for x in cells):
            e.append((no, "sel kosong", s[:80]))
    if fix and diubah:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return e


def baris_tabel_md(path):
    """Jumlah baris data tabel (di luar header/separator) di sebuah .md."""
    n = 0
    expected = None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            expected = None
            continue
        cells = [x.strip() for x in s.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{2,}:?", x) for x in cells if x):
            expected = len(cells)
            continue
        if expected is not None:
            n += 1
    return n


def periksa_readme():
    """(d) angka README 03 vs disk."""
    hasil = []
    jsonl = sorted(MESIN.glob("*.jsonl"))
    n_file = len(jsonl)
    n_baris = 0
    per_fam = collections.Counter()
    for p in jsonl:
        with p.open(encoding="utf-8", errors="replace") as f:
            n = sum(1 for _ in f)
        n_baris += n
        if p.name.startswith("padanan-kandidat-"):
            per_fam["padanan-kandidat"] += n
            per_fam["padanan-kandidat-file"] += 1
        if p.name.startswith("omw-"):
            per_fam["omw"] += n
    hasil.append(("mesin/*.jsonl jumlah file", "299", str(n_file)))
    hasil.append(("mesin/*.jsonl jumlah baris", "7.070.821", f"{n_baris:,}".replace(",", ".")))
    hasil.append(("padanan-kandidat-* file", "239", str(per_fam["padanan-kandidat-file"])))
    hasil.append(("padanan-kandidat-* baris", "1.809.034", f"{per_fam['padanan-kandidat']:,}".replace(",", ".")))
    hasil.append(("omw-* baris", "530.088", f"{per_fam['omw']:,}".replace(",", ".")))
    for nama, klaim in (("khmer", 1056), ("burmese", 1033), ("lao", 478), ("tetum", 252)):
        p = ZONA / f"{nama}.md"
        hasil.append((f"{nama}.md baris tabel", str(klm := klaim), str(baris_tabel_md(p))))
    for nama, klaim in (("malay", 420), ("tagalog", 456), ("vietnamese", 349)):
        p = ZONA / f"{nama}.md"
        hasil.append((f"{nama}.md baris tabel", str(klaim), str(baris_tabel_md(p))))
    p = ZONA / "padanan-kalimat-tatoeba.md"
    hasil.append(("padanan-kalimat-tatoeba.md baris tabel", "1.157 (267+890)", str(baris_tabel_md(p))))
    return hasil


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true")
    args = ap.parse_args()
    kenal = muat_kosakata()

    keluar = []
    contoh = {"a": [], "b": [], "c": [], "e": []}
    total = collections.Counter()
    per_file = []

    for p in sorted(MESIN.iterdir()):
        if not p.name.endswith(".jsonl"):
            continue
        for nama, pola, wajib in FAMILI:
            m = pola.match(p.name)
            if not m:
                continue
            kode = m.group(1)
            lang = KODE.get(kode, kode)
            h = audit_jsonl(p, lang, wajib, kenal, args.fix)
            per_file.append((p.name, h))
            for k in ("a", "b", "c"):
                total[k] += len(h[k])
                for no, isi, _ in h[k][: max(0, 5 - len([x for x in contoh[k] if x[0] == p.name]))]:
                    if len(contoh[k]) < 5 * 4:
                        contoh[k].append((p.name, no, isi))
            total["baris"] += h["baris"]
            total["frasa_sah"] += h["frasa_sah"]
            break

    md_files = sorted(ZONA.glob("padanan-kalimat-*.md"))
    hasil_md = {}
    for p in md_files:
        e = audit_md(p, args.fix)
        hasil_md[p.name] = e
        total["e"] += len(e)
        for no, isi, _ in e:
            if len(contoh["e"]) < 20:
                contoh["e"].append((p.name, no, isi))

    # ---- laporan ----
    print("== TABEL PER FILE [a-e] ==")
    print("| file | (a) kunci nyasar | (b) duplikat | (c) format rusak | (e) tabel |")
    print("|---|---|---|---|---|")
    for nama, h in per_file:
        if h["a"] or h["b"] or h["c"]:
            print(f"| `mesin/{nama}` | {len(h['a'])} | {len(h['b'])} | {len(h['c'])} | - |")
    for nama, e in hasil_md.items():
        print(f"| `{nama}` | - | - | - | {len(e)} |")
    print(f"| **TOTAL** (baris diperiksa {total['baris']:,}) | **{total['a']}** | **{total['b']}** | **{total['c']}** | **{total['e']}** |")
    print(f"\n(a) keterangan: frasa multi-kata sah tanpa 01/05 = {total['frasa_sah']} kunci dilewati.")
    print(f"    file jsonl diaudit: {len(per_file)} (famil: padanan-kandidat, frasa, ibm1, pilihan-statistik, kamus-luar, kolokasi-pmi)")

    for k, judul in (("a", "(a) kunci nyasar 1-token tak ada di 01/05"),
                     ("b", "(b) duplikat kunci dalam file sama"),
                     ("c", "(c) jsonl rusak / field wajib hilang"),
                     ("e", "(e) baris tabel tak lengkap")):
        print(f"\n-- {judul}: 5 contoh --")
        for nama, no, isi in contoh[k][:5]:
            print(f"  {nama}:{no}  {isi}")
        if not contoh[k]:
            print("  (tidak ada)")

    print("\n== (d) README 03 vs disk ==")
    print("| klaim | README | disk |")
    print("|---|---|---|")
    beda = 0
    for klaim, readme, disk in periksa_readme():
        tanda = "" if readme.replace(".", "") == disk.replace(".", "") else "  <-- BEDA"
        if tanda:
            beda += 1
        print(f"| {klaim} | {readme} | {disk}{tanda} |")
    print(f"baris README beda angka: {beda}")

    if args.fix:
        dibuang = sum(h["dibuang"] for _, h in per_file)
        print(f"\n== FIX: baris rusak/duplikat dibuang = {dibuang}; kunci nyasar tidak diubah ==")
    print(f"RINGKAS a={total['a']} b={total['b']} c={total['c']} d_bedah={beda} e={total['e']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
