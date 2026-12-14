# -*- coding: utf-8 -*-
"""LENGKAPI RAK (kamus/07-terverifikasi): isi arti skala penuh dari 2 sumber terukur
1) GLOSA PERSIS — kecocokan makna inti Wiktionary [tier gloss-sense; sama
   dengan yang mengisi bank km/lo/my/tet: 87-88% saat diuji]
2) KANDIDAT TUNGGAL — hanya satu kandidat = keputusan tak ambigu
Aturan ambang operator TETAP: selebihnya PERLU VERIFIKASI, tidak masuk bank.
Keluar: bank bertambah [terurut abjad, dinomori ulang] + jejak audit."""
import io, os, re, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
INV = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys_path = None
import sys
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))

GLOSA_PERSIS = {
    "i": "saya", "me": "saya", "you": "kamu", "he": "dia", "she": "dia", "it": "itu",
    "we": "kita", "they": "mereka", "this": "ini", "that": "itu",
    "one": "satu", "two": "dua", "three": "tiga", "four": "empat", "five": "lima",
    "six": "enam", "seven": "tujuh", "eight": "delapan", "nine": "sembilan", "ten": "sepuluh",
    "water": "air", "fire": "api", "sun": "matahari", "moon": "bulan", "star": "bintang",
    "earth": "bumi", "sky": "langit", "tree": "pohon", "leaf": "daun", "root": "akar",
    "mother": "ibu", "father": "ayah", "child": "anak", "man": "laki-laki", "woman": "perempuan",
    "name": "nama", "eye": "mata", "ear": "telinga", "mouth": "mulut", "hand": "tangan",
    "foot": "kaki", "heart": "hati", "blood": "darah", "bone": "tulang",
    "fish": "ikan", "bird": "burung", "dog": "anjing", "cat": "kucing",
    "eat": "makan", "drink": "minum", "sleep": "tidur", "die": "mati", "kill": "membunuh",
    "give": "memberi", "say": "berkata", "know": "tahu", "see": "melihat", "hear": "mendengar",
    "big": "besar", "small": "kecil", "long": "panjang", "short": "pendek",
    "good": "baik", "bad": "buruk", "new": "baru", "old": "tua",
    "hot": "panas", "cold": "dingin", "full": "penuh", "white": "putih", "black": "hitam",
    "red": "merah", "yellow": "kuning", "green": "hijau", "day": "hari", "night": "malam",
    "year": "tahun", "who": "siapa", "what": "apa", "where": "di mana", "how": "bagaimana",
    "not": "tidak", "all": "semua", "many": "banyak", "few": "sedikit",
}

NAMA_FILE = {"thai": "th", "japanese": "ja", "chinese": "zh", "korean": "ko",
             "russian": "ru", "malay": "ms", "tagalog": "tl", "vietnamese": "vi",
             "burmese": "my", "khmer": "km", "lao": "lo", "tetum": "tet"}
jejak = ["# Jejak pengisian arti (glosa persis + kandidat tunggal)", "",
         "| Bahasa | kata baru | dari glosa | dari tunggal |", "|---|---|---|---|"]
for nama, kode in NAMA_FILE.items():
    # frek dari inventaris
    frek = {}
    p_inv = os.path.join(INV, "inventaris-%s.txt" % nama)
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                try:
                    frek[nkey(w)] = int(fr)
                except ValueError:
                    pass
    # bank kini
    punya = set()
    baris_lama = []
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = re.match(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$", ln)
                if m:
                    punya.add(nkey(m.group(1)))
                    baris_lama.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    # kandidat mesin -> arti baru
    baru = {}
    n_glosa = n_tunggal = 0
    for f in sorted(os.listdir(M)):
        if not f.startswith("padanan-kandidat-%s-" % nama):
            continue
        for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            k = nkey(r.get("kata", ""))
            if not k or k in punya or k in baru:
                continue
            kand = [re.sub(r"\s*\([^)]*\)", "", str(c).split(",")[0]).strip()
                    for c in (r.get("kandidat") or [])]
            kand = [c for c in kand if c]
            if not kand:
                continue
            g0 = re.sub(r"\s*\([^)]*\)", "", (r.get("glosa") or r.get("gloss_en") or [""])[0]).split(",")[0].strip().lower()
            sumber = None
            if g0 in GLOSA_PERSIS and GLOSA_PERSIS[g0] in kand:
                baru[k] = (r.get("kata"), GLOSA_PERSIS[g0], "glosa-persis", frek.get(k, 999999))
                n_glosa += 1
                sumber = "glosa"
            elif len(kand) == 1:
                baru[k] = (r.get("kata"), kand[0], "kandidat-tunggal", frek.get(k, 999999))
                n_tunggal += 1
                sumber = "tunggal"
            if sumber:
                # tandai di mesin
                r["terpilih"] = baru[k][1]
                r["status"] = "SAH (%s 2026-12-13)" % baru[k][2]
    if not baru:
        continue
    # tulis ulang bank: lama + baru, urut abjad, nomor berlanjut
    semua = baris_lama + [(v[0], romanisasi_baris(v[0], kode) if not v[0].isascii() else v[0], v[1], v[3]) for v in baru.values()]
    unik = {}
    for v in semua:
        k = nkey(v[0])
        if k not in unik or (unik[k][2] == "\u2014" and v[2] != "\u2014"):
            unik[k] = v
    urut = sorted(unik.values(), key=lambda x: nkey(x[0]))
    # tulis dulu, hapus sisa belakangan
    idx = nf = 0
    while idx < len(urut):
        potong = urut[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
               "> Format `| \u2116 | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))
    jejak.append("| %s | %d | %d | %d |" % (nama, len(baru), n_glosa, n_tunggal))
    print("%-10s +%d [glosa %d · tunggal %d] -> total %d" % (nama, len(baru), n_glosa, n_tunggal, len(urut)), flush=True)
io.open(os.path.join(R, "kamus", "03-arti-dan-bukti", "jejak-kurasi.md"), "w", encoding="utf-8", newline="\n").write("\n".join(jejak) + "\n")
print("SELESAI")
