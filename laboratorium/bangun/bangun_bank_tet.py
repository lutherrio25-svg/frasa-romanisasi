# -*- coding: utf-8 -*-
"""BANK TETUM (salah satu bahasa berdata-terbatas) — dari Swadesh Wiktionary (CC BY-SA 4.0):
207 konsep universal: kata Tetum (halaman Swadesh Wiktionary) x arti Indonesia
(daftar Swadesh Indonesia, sumber sama). Format bank ramping. Frek = urutan
konsep Swadesh (1 = paling universal; BUKAN korpus — dicatat jujur di header)."""
import io, os, re, json, subprocess

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
d = json.load(io.open(os.path.join(R, "laboratorium", "sumber", "swadesh_wiktionary.json"), encoding="utf-8"))
gloss, sw = d["gloss"], d["sw"]

# Swadesh Indonesia dari git (pra-dedupe, 207 konsep)
teks = subprocess.run(["git", "show", "5970e73:kamus/07-terverifikasi/indonesian.md"],
                      capture_output=True, text=True, cwd=R, encoding="utf-8").stdout
id_map = {}
for ln in teks.splitlines():
    m = re.match(r"^\| (\d+) \| ([^|]+?) \|", ln)
    if m:
        id_map[m.group(1)] = [x.strip() for x in m.group(2).split(",")]

baris = []
for n in range(1, 208):
    s = sw.get("tet", {}).get(str(n))
    if not s:
        continue
    kata = re.findall(r"\[([^\]]+)\]\(", s)
    if not kata:
        kata = [s.strip()]
    arti = id_map.get(str(n), [])
    for k in kata:
        k = k.strip()
        if not k:
            continue
        baris.append((k.lower(), k, k, (arti[0] if arti else "\u2014"), n))
# dedupe kata (Swadesh bisa punya varian sama di konsep berbeda)
lihat = set()
unik = []
for _, k, rom, arti, fr in sorted(baris):
    if k.lower() in lihat:
        continue
    lihat.add(k.lower())
    unik.append((k, rom, arti, fr))
out = ["# tetum — bank kata (Swadesh 207 konsep, campur semua sumber)",
       "",
       "> Format `| \u2116 | Kata | Romanisasi | Arti | Frek |` · Frek = URUTAN KONSEP",
       "> Swadesh (1 = paling universal; bukan frekuensi korpus — sumber:",
       "> Wiktionary Appendix Swadesh Tetum, CC BY-SA 4.0; arti = Swadesh Indonesia",
       "> sumber sama). Inventaris penuh: `../05-perluasan-frekuensi/inventaris-tetum.txt`.",
       "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
for i, (k, rom, arti, fr) in enumerate(unik, 1):
    out.append("| %d | %s | %s | %s | %d |" % (i, k, rom, arti, fr))
io.open(os.path.join(K1, "tetum-1.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
with io.open(os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-tetum.txt"), "w", encoding="utf-8", newline="\n") as f:
    for k, rom, arti, fr in unik:
        f.write("%s\t%d\n" % (k, fr))
print("bank tetum: %d kata Swadesh (arti terkurasi)" % len(unik))
print("contoh:", unik[:5])
