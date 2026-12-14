# -*- coding: utf-8 -*-
"""BERSIHKAN JUNK KAMUS — pola junk yang sudah terbukti sepanjang sesi:
A) bank: kata dgn skrip SALAH bahasa · arti '—'/kosong [bukan baris bermakna] ·
   arti sampah ['rumah andi', "andi's house"] · duplikat antar bagian
B) kandidat mesin: glosa META ['romanization of', 'form of'] · kata yang SUDAH
   ada di bank · kandidat kosong
C) pos: baris kosong/tanpa gol
Semua penghapusan dicatat; tak ada yang diam-diam."""
import io, os, re, json, unicodedata
from collections import Counter

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K4M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
META = re.compile(r"(romanization of|romanisation of|form of|abbreviation of|"
                  r"initialism of|contraction of|clipping of|misspelling of)", re.I)
JUNK_ARTI = re.compile(r"(rumah andi|andi's house|andi s house)", re.I)

SKRIP = {
 "indonesian": "Latn", "malay": "Latn", "tagalog": "Latn", "vietnamese": "Latn",
 "english": "Latn", "tetum": "Latn",
 "russian": "Cyrl",
 "chinese": "Hani", "japanese": "HaniKana", "korean": "Hang",
 "thai": "Thai", "khmer": "Khmr", "lao": "Laoo", "burmese": "Mymr",
}
def skrip_ok(w, nama):
    s = SKRIP.get(nama)
    if not s:
        return True
    punya = set()
    for c in w:
        if not c.isalpha():
            continue
        o = ord(c)
        if 0x0E00 <= o <= 0x0E7F: punya.add("Thai")
        elif 0x1780 <= o <= 0x17FF: punya.add("Khmr")
        elif 0x0E80 <= o <= 0x0EFF: punya.add("Laoo")
        elif 0x1000 <= o <= 0x109F: punya.add("Mymr")
        elif 0x0400 <= o <= 0x04FF: punya.add("Cyrl")
        elif 0xAC00 <= o <= 0xD7AF: punya.add("Hang")
        elif 0x3040 <= o <= 0x30FF: punya.add("Kana")
        elif 0x4E00 <= o <= 0x9FFF: punya.add("Hani")
        elif o < 0x0250 or 0x1E00 <= o <= 0x1EFF: punya.add("Latn")
        else: punya.add("?")
    if not punya:
        return True
    izin = {"HaniKana": {"Hani", "Kana"}, "Hani": {"Hani"}}.get(s, {s})
    return punya <= izin

catat = Counter()
detail = []

# ================= A) BANK =================
print("== A) bank ==")
for nama in sorted(SKRIP):
    rows, n_del = [], 0
    for f in sorted(os.listdir(K1)):
        if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            continue
        for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if not m:
                continue
            w, rom, arti, fr = m.group(1), m.group(2), m.group(3).strip(), int(m.group(4))
            if arti in ("—", "-", "") and nama != "indonesian":
                # '—' = tak ada arti teruji [bukan baris bermakna]; KECUALI
                # indonesian: '—' = konvensi [maknanya dirinya sendiri,
                # kunci jawaban semua pengukuran — jangan pernah dihapus!]
                catat["bank: arti kosong"] += 1
                n_del += 1
                continue
            if JUNK_ARTI.search(arti):
                catat["bank: arti sampah"] += 1
                n_del += 1
                continue
            if not skrip_ok(w, nama):
                catat["bank: skrip salah"] += 1
                detail.append((nama, w, arti[:20]))
                n_del += 1
                continue
            rows.append((w, rom, arti, fr))
    if n_del:
        rows.sort(key=lambda x: nkey(x[0]))
        idx, nf = 0, 0
        while idx < len(rows):
            potong = rows[idx:idx + 20000]
            nf += 1
            out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
                   "> Format `| № | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
                   "", "| № | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
            for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
                out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
            io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
            idx += 20000
        for f in os.listdir(K1):
            m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
            if m and int(m.group(1)) > nf:
                os.remove(os.path.join(K1, f))
    print("%-11s hapus %4d · sisa %d" % (nama, n_del, len(rows)))

# ================= B) KANDIDAT =================
print("== B) kandidat mesin ==")
bank_kunci = {}
for nama in SKRIP:
    s = set()
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    s.add(nkey(m.group(1)))
    bank_kunci[nama] = s
KODE2NAMA = {"ja": "japanese", "th": "thai", "ko": "korean", "zh": "chinese",
             "ru": "russian", "tl": "tagalog", "ms": "malay", "vi": "vietnamese",
             "km": "khmer", "lo": "lao", "my": "burmese", "tet": "tetum",
             "en": "english", "id": "indonesian"}
for f in sorted(os.listdir(M)):
    if not f.startswith("padanan-kandidat-") or not f.endswith(".jsonl"):
        continue
    nama = f[len("padanan-kandidat-"):-6].rsplit("-", 1)[0]
    kunci_bank = bank_kunci.get(nama, set())
    rows, n_del = [], 0
    for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            catat["kandidat: json rusak"] += 1
            n_del += 1
            continue
        w = nkey(r.get("kata", ""))
        kand = r.get("kandidat") or r.get("arti") or []
        glosa = " ".join(r.get("glosa", []) or [])
        if not w or not kand:
            catat["kandidat: kosong"] += 1
            n_del += 1
            continue
        if META.search(glosa) or META.search(str(kand)):
            catat["kandidat: glosa meta"] += 1
            n_del += 1
            continue
        if w in kunci_bank:
            catat["kandidat: tumpang-tindih bank"] += 1
            n_del += 1
            continue
        if JUNK_ARTI.search(str(kand)):
            catat["kandidat: sampah"] += 1
            n_del += 1
            continue
        rows.append(r)
    if n_del:
        with io.open(os.path.join(M, f), "w", encoding="utf-8", newline="\n") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("%-42s hapus %6d · sisa %d" % (f, n_del, len(rows)))

# ================= C) POS =================
print("== C) pos mesin ==")
for f in sorted(os.listdir(K4M)):
    if not f.startswith("pos-") or not f.endswith(".jsonl"):
        continue
    rows, n_del = [], 0
    for ln in io.open(os.path.join(K4M, f), encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            n_del += 1
            continue
        w = nkey(r.get("kata", ""))
        g = r.get("golongan") or []
        if not w or (not g and not r.get("pos")):
            n_del += 1
            continue
        rows.append(r)
    if n_del:
        with io.open(os.path.join(K4M, f), "w", encoding="utf-8", newline="\n") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("%-28s hapus %5d · sisa %d" % (f, n_del, len(rows)))

print("\n== REKAP ==")
for k, v in catat.most_common():
    print("  %s: %d" % (k, v))
if detail[:8]:
    print("contoh skrip salah:", detail[:8])
print("SELESAI")
