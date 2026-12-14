# -*- coding: utf-8 -*-
"""BUANG baris bank tanpa arti (redundan dgn inventaris 05; mesin hanya membaca
kolom Arti). Bank 07-terverifikasi -> 100% baris bermakna. Alat penilai dialihkan ke
inventaris. Dokumen & ambang uji_e2e disinkron."""
import io, os, re, json

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

per_bhs = {}
for f in sorted(os.listdir(K1)):
    m = re.fullmatch(r"([a-z-]+?)-(\d+)\.md", f)
    if m:
        per_bhs.setdefault(m.group(1), []).append(int(m.group(2)))

tot_simpan = tot_buang = 0
for bhs, bagian in sorted(per_bhs.items()):
    simpan = []
    buang = 0
    for n in sorted(bagian):
        for ln in io.open(os.path.join(K1, "%s-%d.md" % (bhs, n)), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if not m:
                continue
            if m.group(3).strip() in ("", "\u2014"):
                buang += 1
            else:
                simpan.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    simpan.sort(key=lambda x: x[0])
    # TULIS dulu, hapus sisa belakangan (aman dari crash)
    idx = nf = 0
    while idx < len(simpan):
        potong = simpan[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (bhs, nf),
               "",
               "> Format `| \u2116 | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor",
               "> berlanjut antar file. HANYA baris berarti (Arti != \u2014) — kata tanpa",
               "> arti + tier Frek tinggal di `../05-perluasan-frekuensi/inventaris-%s.txt`." % bhs,
               "> Arti menyusul = tambah baris baru [alur perbarui_bank].",
               "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (bhs, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for n in range(nf + 1, max(bagian) + 1):
        p = os.path.join(K1, "%s-%d.md" % (bhs, n))
        if os.path.isfile(p):
            os.remove(p)
    print("%-11s simpan %6d · buang %6d" % (bhs, len(simpan), buang))
    tot_simpan += len(simpan)
    tot_buang += buang
print("TOTAL simpan:", tot_simpan, "| dibuang:", tot_buang)
