# -*- coding: utf-8 -*-
"""Lapisan 5 — Penilai Cakupan & Kandidat Perluasan Frekuensi.
Jawab: berapa % teks lirik tercakup bank sekarang + kata ke berapa yang ditambah berikutnya.

Sumber teks sampel:
  1. hasil/cache/<kode>.json -> d['lirik'] (lirik Genius nyata, cache bench)
  2. kamus/02-kalimat/<lang>.md (kalimat Tatoeba/susunan)
Sumber Frek: kamus/05-perluasan-frekuensi/inventaris-<lang>.txt (kata + Frek penuh;
bank 07-terverifikasi kini hanya baris berarti; tier T1 <= 10.000 / T2 <= 100.000 / T3).
Keluaran: hasil/bench-kamus/laporan-cakupan.md + 05/kandidat-perluasan.md [gabungan].

Pakai: python penilai_cakupan.py            (semua bahasa)
       python penilai_cakupan.py th         (satu bahasa)
"""
import io, os, re, json, sys, unicodedata
from collections import Counter

KAMUS = "C:/Users/STAR Corps/Documents/frasa/kamus"
CACHE = "C:/Users/STAR Corps/Documents/frasa/hasil/cache"
DST = os.path.join(KAMUS, "05-perluasan-frekuensi")
HASIL = "C:/Users/STAR Corps/Documents/frasa/hasil/bench-kamus"


def _tulis_bagian(kode, kand):
    """Perbarui SATU bagian bahasa di file gabungan kandidat-perluasan.md."""
    path = os.path.join(DST, "kandidat-perluasan.md")
    try:
        t = io.open(path, encoding="utf-8").read()
    except FileNotFoundError:
        t = "# Kandidat perluasan\n"
    bagian = "## " + kode + "\n\n" + "\n".join("- %s [%d]" % (w, n) for w, n in kand) + "\n\n"
    pola = re.compile(r"(?ms)^## " + re.escape(kode) + r"\n.*?(?=^## |\Z)")
    if pola.search(t):
        t = pola.sub(bagian, t)
    else:
        t = t.rstrip("\n") + "\n\n" + bagian
    io.open(path, "w", encoding="utf-8", newline="\n").write(t)
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()

KODE_FILE = {"id": "indonesian", "ms": "malay", "tl": "tagalog", "vi": "vietnamese",
             "th": "thai", "ja": "japanese", "zh": "chinese", "en": "english",
             "ru": "russian", "ko": "korean",
             "km": "khmer", "lo": "lao", "my": "burmese", "tet": "tetum"}
KODE2F2L = {v: k for k, v in KODE_FILE.items()}

def kunci(kode, w):
    w = norm(w)
    if kode == "ar":  # harakat Arab = metadata pelafalan; samakan sisi pencocokan
        w = "".join(c for c in w if not unicodedata.category(c).startswith("M"))
    return w

def muat_bank(nama, kode):
    """{kata: frek} dari inventaris 05 [paling lengkap; bank 07-terverifikasi kini hanya
    baris berarti] — fallback ke bank bila inventaris absen."""
    inv = os.path.join(KAMUS, "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    bank = {}
    if os.path.isfile(inv):
        for ln in io.open(inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                if w:
                    try:
                        bank[kunci(kode, w)] = int(fr)
                    except ValueError:
                        pass
        return bank
    for f in sorted(os.listdir(os.path.join(KAMUS, "07-terverifikasi"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(KAMUS, "07-terverifikasi", f), encoding="utf-8").read().splitlines():
                m = re.match(r"^\| \d+ \| ([^|]+?) \| [^|]*? \| [^|]*? \| (\d+) \|$", ln)
                if m:
                    bank[kunci(kode, m.group(1))] = int(m.group(2))
    return bank

SKRIP = {
    "ko": ((0xAC00, 0xD7AF), (0x1100, 0x11FF), (0x3130, 0x318F)),
    "ar": ((0x0600, 0x06FF), (0x0750, 0x077F), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF)),
    "ja": ((0x3040, 0x30FF), (0x31F0, 0x31FF), (0x4E00, 0x9FFF), (0xFF66, 0xFF9F)),
    "zh": ((0x4E00, 0x9FFF), (0x3400, 0x4DBF)),
    "th": ((0x0E00, 0x0E7F),),
    "ru": ((0x0400, 0x04FF),),
    "en": ((0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x024F)),
    "id": ((0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x024F)),
    "ms": ((0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x024F)),
    "tl": ((0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x024F)),
    "vi": ((0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x024F), (0x1EA0, 0x1EF9)),
}

def _di_skrip(kode, kata):
    rentang = SKRIP.get(kode)
    if not rentang:
        return True
    for c in kata:
        if c.isalnum() and not unicodedata.category(c).startswith("M"):
            o = ord(c)
            return any(a <= o <= b for a, b in rentang)
    return False

def tokenisasi(kode, teks):
    if kode == "th":
        try:
            from pythainlp import word_tokenize
            return [t for t in word_tokenize(teks, keep_whitespace=False) if t.strip()]
        except Exception:
            pass
    if kode == "ja":
        try:
            from fugashi import Tagger
            tg = Tagger()
            return [w.surface for w in tg(teks) if w.surface.strip()]
        except Exception:
            pass
    if kode == "zh":
        try:
            import jieba
            return [t for t in jieba.cut(teks) if t.strip()]
        except Exception:
            pass
    # generik: alnum + tanda gabung (M*) utk matra Devanagari/harakat Arab
    return [m.group(0) for m in re.finditer(r"(?:[\w]|[\u0300-\u036f\u064B-\u065F\u0900-\u0903\u093A-\u097F])+", teks, flags=re.UNICODE)]

def sampel_teks(kode, nama):
    """Gabungan lirik bench + kalimat 02."""
    teks = []
    pj = os.path.join(CACHE, "%s.json" % kode)
    if os.path.isfile(pj):
        d = json.load(io.open(pj, encoding="utf-8"))
        teks.extend(d.get("lirik", {}).values())
    p2 = os.path.join(KAMUS, "02-kalimat", "%s.md" % nama)
    if os.path.isfile(p2):
        for ln in io.open(p2, encoding="utf-8").read().splitlines():
            if ln.startswith("|") and not ln.startswith("| #") and not ln.startswith("|---"):
                sel = [c.strip() for c in ln.strip().strip("|").split("|")]
                if sel and sel[0].isdigit() and len(sel) > 1:
                    teks.append(sel[1])
    hasil = "\n".join(teks)
    if kode in ("km", "lo", "my", "th", "zh", "ja", "ko", "ru"):
        # baris korpus yang memang berbentuk romanisasi [bukan aksara target]
        # jangan dihitung sbg 'kosakata hilang' — artefak pengukuran
        hasil = re.sub(r"\b[A-Za-z]{2,}\b", " ", hasil)
    return hasil

def main(pilih=None):
    hasil = []
    for kode, nama in sorted(KODE_FILE.items()):
        if pilih and kode != pilih and nama != pilih:
            continue
        bank = muat_bank(nama, kode)
        if not bank:
            continue
        teks = sampel_teks(kode, nama)
        if not teks.strip():
            continue
        toks = [t for t in tokenisasi(kode, teks) if _di_skrip(kode, t)]
        hit = Counter(kunci(kode, t) for t in toks if kunci(kode, t))
        total = sum(hit.values())
        cakup = {k: v for k, v in hit.items() if k in bank}
        n_cakup = sum(cakup.values())
        t1 = sum(v for k, v in cakup.items() if bank[k] <= 10000)
        t2 = sum(v for k, v in cakup.items() if 10000 < bank[k] <= 100000)
        t3 = n_cakup - t1 - t2
        hilang = Counter({k: v for k, v in hit.items() if k not in bank})
        kand = hilang.most_common(50)
        pct = n_cakup * 100.0 / max(total, 1)
        hasil.append((kode, total, len(hit), pct, t1 * 100.0 / max(total, 1),
                      t2 * 100.0 / max(total, 1), t3 * 100.0 / max(total, 1), len(hilang)))
        _tulis_bagian(kode, kand)
        print("%-4s token %6d unik %5d · cakup %5.1f%% (T1 %.1f · T2 %.1f · T3 %.1f) · hilang unik %d"
              % (kode, total, len(hit), pct, t1 * 100.0 / max(total, 1), t2 * 100.0 / max(total, 1),
                 t3 * 100.0 / max(total, 1), len(hilang)), flush=True)

    baris = ["# Laporan cakupan bank 07-terverifikasi (lapisan 5)", "",
             "Sampel: lirik Genius (cache bench) + kalimat 02-kalimat · dihitung %s" % __import__("datetime").date.today().isoformat(), "",
             "| kode | token | unik | cakup | T1 | T2 | T3 | hilang unik |",
             "|---|---|---|---|---|---|---|---|"]
    for r in hasil:
        baris.append("| %s | %d | %d | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %d |"
                     % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7]))
    baris += ["", "Kandidat perluasan per bahasa: `kamus/05/kandidat-perluasan.md` [file",
              "gabungan; per bahasa, maks 50 = 1 batch kecil; aturan: tambah batch kecil",
              "+ uji, jangan 500 sekaligus)."]
    io.open(os.path.join(HASIL, "laporan-cakupan.md"), "w", encoding="utf-8", newline="\n").write("\n".join(baris) + "\n")
    print("-> hasil/bench-kamus/laporan-cakupan.md + 05/kandidat-perluasan.md")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
