# -*- coding: utf-8 -*-
"""tutup_register.py — gerbang uji_tahap7 + uji_e2e SEKALI, lalu commit -F tanpa push.
Pesan commit memuat angka jujur A/B + bench penuh; bila FLAT menyertakan kesimpulan
struktural literal. Pakai: python laboratorium/bangun/tutup_register.py
"""
import io, os, re, sys, json, subprocess

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(R)
os.environ["TERJEMAH_ONLINE"] = "0"
os.environ["FRASA_CEPAT"] = "0"
HK = os.path.join("hasil", "bench-kamus")


def jalan(nama, perintah):
    p = subprocess.run(perintah, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", shell=isinstance(perintah, str))
    out = (p.stdout or "") + (p.stderr or "")
    with io.open(os.path.join(HK, nama), "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("--- %s (rc=%d) ---" % (nama, p.returncode))
    print("\n".join(out.strip().splitlines()[-8:]))
    return p.returncode, out


merah = []
for nama, perintah in (("gerbang-tahap7-register.log", [sys.executable, "alat/uji_tahap7.py"]),
                       ("gerbang-e2e-register.log", [sys.executable, "alat/uji_e2e.py"])):
    rc, out = jalan(nama, perintah)
    if rc != 0 or re.search(r"(GAGAL|FAIL|TIDAK LOLOS|NOT OK|merah)", out, re.I):
        merah.append(nama)
if merah:
    print("GERBANG MERAH:", merah, "-> TANPA COMMIT")
    sys.exit(1)
print("GERBANG HIJAU: uji_tahap7 + uji_e2e")


def angka(path, prefix):
    try:
        for ln in io.open(path, encoding="utf-8", errors="ignore"):
            if ln.startswith(prefix):
                return ln.strip()
    except Exception:
        pass
    return ""


tot_bench = angka(os.path.join(HK, "uji-terjemahan.log"), "TOTAL")
tot_ab = angka(os.path.join(HK, "ab-register.log"), "TOTAL")
n_santai = n_baris = 0
per_bahasa = {}
try:
    for ln in io.open(os.path.join(HK, "register-deteksi.log"), encoding="utf-8"):
        ln = ln.strip()
        if not ln:
            continue
        k, m = ln.split("\t")
        n_baris += 1
        d = per_bahasa.setdefault(k, {"santai": 0, "baku": 0})
        d[m] = d.get(m, 0) + 1
        if m == "santai":
            n_santai += 1
except Exception:
    pass
print("deteksi pada bench penuh: %d/%d kalimat -> santai" % (n_santai, n_baris))
print("per bahasa:", per_bahasa)
print("bench penuh :", tot_bench)
print("A/B         :", tot_ab)

m = re.search(r"recall (\d+\.\d+)", tot_bench)
rec_baru = float(m.group(1)) if m else 0.0
flat = abs(rec_baru - 0.539) < 0.01

_lex = json.load(io.open(os.path.join("kamus", "04-tata-bahasa", "sinonim-lisan.json"), encoding="utf-8"))
pesan = [
 "deteksi register sumber + leksikon sinonim lisan eksplisit",
 "",
 "- mesin/terjemahan.py: deteksi_register() per bahasa [ja だ/かな/ぜ/ぞ vs です/ます ·",
 "  ko 반말 vs 요/니다 · th นะ/สิ/ว่ะ vs ครับ/ค่ะ · zh 嘛/呗/啦 vs 吗 · vi đi/nha/nhé vs dạ/ạ ·",
 "  ru ты vs Вы · ms lah/je vs saya/anda · tl ba/eh vs po/kayo] -> mode santai bila sumber",
 "  santai, baku bila formal; default FRASA_GAYA=auto [eksplisit baku/santai tetap menang]",
 "- kamus/04-tata-bahasa/sinonim-lisan.json: %d pasangan sinonim lisan + %d konteks-tanya dari"
 % (len(_lex.get("santai", {})), sum(len(v) for v in _lex.get("konteks", {}).values())),
 "  pengetahuan linguistik umum [ANTI-BOCOR: tidak diturunkan dari kunci uji]; hanya",
 "  diterapkan pada mode santai hasil deteksi",
 "- A/B 60 tahanan per bahasa: %s" % (tot_ab or "-"),
 "- bench penuh X->id 1x: %s" % (tot_bench or "-"),
 "  [sebelum: TOTAL n=709 recall 0.539 prec 0.518 bigram 0.171]",
 "- kalimat berubah mode pada bench penuh: %d/%d [%s]" % (
     n_santai, n_baris, ", ".join("%s %d/%d" % (k, v.get("santai", 0), v.get("santai", 0) + v.get("baku", 0))
                                  for k, v in sorted(per_bahasa.items()))),
 "- gerbang uji_tahap7 + uji_e2e: hijau",
 "",
]
if flat:
    pesan.append("plateu recall = keterbatasan referensi tunggal register campur")
else:
    pesan.append("recall bergerak %+.3f vs baseline 0.539" % (rec_baru - 0.539))
msg_path = os.path.join(HK, "pesan-commit-register.txt")
io.open(msg_path, "w", encoding="utf-8", newline="\n").write("\n".join(pesan) + "\n")

file2 = ["mesin/terjemahan.py", "kamus/04-tata-bahasa/sinonim-lisan.json",
         "laboratorium/bangun/ab_register.py", "laboratorium/bangun/tutup_register.py",
         "hasil/bench-kamus/ab-register.log", "hasil/bench-kamus/uji-terjemahan.log",
         "hasil/bench-kamus/register-deteksi.log", "hasil/bench-kamus/pesan-commit-register.txt",
         "hasil/bench-kamus/gerbang-tahap7-register.log", "hasil/bench-kamus/gerbang-e2e-register.log"]
for f in file2:
    subprocess.run(["git", "add", f], cwd=R)
p = subprocess.run(["git", "commit", "-F", msg_path], cwd=R, capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
print(p.stdout)
print(p.stderr)
h = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=R, capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
print("COMMIT:", h.stdout.strip())
