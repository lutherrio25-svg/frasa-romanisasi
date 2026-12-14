# -*- coding: utf-8 -*-
"""RAMPINGKAN BANK (operator 2026-12-12 'gas'):
- 07-terverifikasi/<lang>-N.md = hanya baris bermakna: Arti != '—' ATAU Tier-1 (Frek<=10.000)
- sisanya (inventaris panjang) -> 05-perluasan-frekuensi/inventaris-<lang>.txt
  (baris: kata<TAB>frek — fungsi audit cakupan tetap hidup)
- kolom Romanisasi tetap pada baris tersimpan (tampilan audit); cache rom penuh
  bisa dibuat ulang regen_rom.py kapan pun
Mesin TIDAK berubah (perilaku identik: baris '—' = tak ada baris utk mesin)."""
import io, os, re, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

per_bahasa = {}
for f in sorted(os.listdir(K1)):
    m = re.fullmatch(r"([a-z-]+?)-(\d+)\.md", f)
    if not m:
        continue
    per_bahasa.setdefault(m.group(1), []).append(int(m.group(2)))

os.makedirs(K5, exist_ok=True)
tot_simpan = tot_inventaris = 0
for bhs, bagian in sorted(per_bahasa.items()):
    baris = []
    for n in sorted(bagian):
        for ln in io.open(os.path.join(K1, "%s-%d.md" % (bhs, n)), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if m:
                baris.append((nkey(m.group(1)), m.group(1), m.group(2), m.group(3), int(m.group(4))))
    kunci_simpan = {b[0] for b in baris if b[3].strip() not in ("", "\u2014") or b[4] <= 10000}
    simpan = [b for b in baris if b[0] in kunci_simpan]
    inventaris = [b for b in baris if b[0] not in kunci_simpan]
    # urut abjad; TULIS dulu (overwrite), hapus sisa file belakangan — aman dari crash
    simpan.sort(key=lambda x: x[0])
    idx = 0
    nf = 0
    while idx < len(simpan):
        potong = simpan[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti / Tier-1), bagian %d" % (bhs, nf),
               "",
               "> Format `| \u2116 | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor",
               "> berlanjut antar file · maks 20.000 baris/file. Inventaris penuh (kata+Frek)",
               "> di `../05-perluasan-frekuensi/inventaris-%s.txt`. Baris `—` tanpa arti" % bhs,
               "> tidak disimpan di sini (perilaku mesin identik; rom cache = regen_rom.py).",
               "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (_, v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (bhs, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    # inventaris
    inv = sorted(inventaris, key=lambda x: x[0])
    with io.open(os.path.join(K5, "inventaris-%s.txt" % bhs), "w", encoding="utf-8", newline="\n") as f:
        for k, v, _, _, fr in inv:
            f.write("%s\t%d\n" % (v, fr))
    # hapus sisa file bagian lama yang lebih banyak dari nf (setelah tulis sukses)
    for n in range(nf + 1, max(bagian) + 1):
        p = os.path.join(K1, "%s-%d.md" % (bhs, n))
        if os.path.isfile(p):
            os.remove(p)
    print("%-11s simpan %6d baris (%d file) · inventaris %7d" % (bhs, len(simpan), nf, len(inv)))
    tot_simpan += len(simpan)
    tot_inventaris += len(inv)
print("TOTAL simpan:", tot_simpan, "| inventaris:", tot_inventaris)
