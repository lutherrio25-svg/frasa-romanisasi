# -*- coding: utf-8 -*-
"""Finalisasi: baca log bench 2 mode -> pesan commit -> git commit -F (tanpa push)."""
import io, os, re, subprocess
R = "C:/Users/STAR Corps/Documents/frasa"
def total(path):
    for ln in reversed(io.open(path, encoding="utf-8", errors="ignore").read().splitlines()):
        if ln.startswith("TOTAL"):
            return ln.strip()
    return "?"
def agregat(path):
    rc = pc = 0.0; n = 0; per = {}
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"^\[(\w+)\] sumber", ln)
        if m: k = m.group(1)
        mm = re.search(r"\(recall ([\d.]+) prec ([\d.]+)\)", ln)
        if mm:
            r_, p_ = float(mm.group(1)), float(mm.group(2))
            rc += r_; pc += p_; n += 1
            a = per.setdefault(k, [0.0, 0])
            a[0] += (r_ + p_) / 2; a[1] += 1
    return rc / n, pc / n, n, {k: round(v[0] / v[1], 3) for k, v in per.items()}
t8 = total(os.path.join(R, "hasil", "bench-kamus", "uji-terjemahan.log"))
t12 = total(os.path.join(R, "hasil", "bench-kamus", "uji-terjemahan-semua.log"))
r8, p8, n8, per8 = agregat(os.path.join(R, "hasil", "bench-kamus", "uji-terjemahan.log"))
r12, p12, n12, per12 = agregat(os.path.join(R, "hasil", "bench-kamus", "uji-terjemahan-semua.log"))
msg = """kurasi bench12: entri 07 + frasa + PMI lawan kelas dominan kosakata/tokenisasi

Bedah log uji-terjemahan-semua.log [12 bhs] · 15 kalimat skor-terendah per bahasa
diklasifikasi [kosakata/arti/frasa/urutan/tokenisasi; bukti: hasil/bench-kamus/
bedah-log-12-bahasa.json]:
- kosakata DOMINAN 12/12 bhs [ko tl vi 15/15; ja 10; th zh km 10]
- tokenisasi km/lo/my/th/zh [unit terpecah: 'อ า ย ั' -> 'bibi yu', 'နား မလ ည်']
- arti [th แพ้ -> 'kalah' vs alergi; tl baka sapi/mungkin], frasa [ja/ms], urutan [ms]

Lever [builder idempoten baru laboratorium/bangun/bangun_kurasi_bench12.py]:
- +128 entri 07 MAKNA TUNGGAL [ragu/keluar-01 SKIP 17: baka basa akin fuma karee
  nain မဟုတ် ဂုဏ်ယူ နားမလည် អត់ដឹង អត់យល់ ...]; arti diganti eksplisit
- +49 frasa multi-kata -> tabel frasa [kunci = token mesin; padanan bernegasi
  disaring filter polaritas jadi jatuh ke 07]
- +8 kolokasi PMI [WSD multi-kandidat; aktif saat FRASA_WSD=1]

Contoh sebelum -> sesudah [probe mesin]:
- [tet] Obrigadu!              : "Obrigadu!"                 -> "terima kasih!"
- [lo]  ຂອບໃຈ!                 : "kamu!"                     -> "terima kasih!"
- [km]  អរគុណ !                : "kamu!"                     -> "terima kasih!"
- [km]  លាងចាន ។               : "langchan"                  -> "cuci piring!"
- [km]  អត់ដឹង ។               : "' ta doe ng"               -> "tidak tahu!"
- [vi]  Quá đắt!               : "banget bisnis!"            -> "terlalu mahal!"
- [th]  คุณแพ้อะไรหรือปล่าว     : "apa kamu kalah atau bukan?" -> "Anda atau bukan? alergi"

Bench 2 mode [SEKALI, jujur]:
- 8 bhs  recall %.3f prec %.3f [sebelum 0,516] · %s
- 12 bhs recall %.3f prec %.3f [sebelum 0,429] · %s
- per-bhs F [12]: %s

Gerbang: dedupe_07 -> bangun_01_semua -> bangun_05_dari_01 -> bangun_turunan_01
+ README sinkron · alat/uji_tahap7.py SEMUA HIJAU [P1 07<=01 · P3 makna tunggal ·
P4 README=disk] · alat/uji_e2e.py exit 0. TANPA push.
""" % (r8, p8, t8, r12, p12, t12, per12)
p = os.path.join(R, "pesan-commit-bench12.txt")
io.open(p, "w", encoding="utf-8", newline="\n").write(msg)
for cmd in (["git", "add", "-A", "--", ".", ":!LICENSE", ":!manifest_data.json", ":!perawatan/bangun_manifest.py"],
            ["git", "diff", "--cached", "--name-only"],
            ["git", "commit", "-F", "pesan-commit-bench12.txt"],
            ["git", "rev-parse", "HEAD"]):
    r = subprocess.run(cmd, cwd=R, capture_output=True, text=True)
    print("$", " ".join(cmd), "->", r.returncode)
    print((r.stdout or "")[:1200], (r.stderr or "")[:400])
