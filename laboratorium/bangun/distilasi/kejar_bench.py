# -*- coding: utf-8 -*-
"""kejar_bench.py — orkestrasi kejar bench 0,540 -> 0,641 [2026-12-19].
Urutan: (1) perluasan distilasi tl,ja,ko,ru --maks 60000 [--sampel 1200 utk
ekstraksi lebih luas] dgn auto-rollback + pemulihan tabel lama; (2) distilasi
ulang vi,th,zh --dukungan 3 [filter presisi]; (3) tuning A/B lebar beam ja/ko
[2/3/4] x bobot _skor_seq [0.5/1.0/1.5] pada 60 kalimat tahanan [hold-out
korpus-paralel, sama dgn distilasi]; (4) gerbang uji_e2e + uji_tahap7 sekali;
(5) bench 8 bahasa TERJEMAH_ONLINE=0 FRASA_CEPAT=0 sekali.
Log: hasil/bench-kamus/kejar-*.log + kejar-ringkasan.json
Pakai: python laboratorium/bangun/distilasi/kejar_bench.py
"""
import io
import os
import re
import sys
import json
import time
import shutil
import subprocess
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
MESIN = os.path.join(R, "laboratorium", "mesin")
HASIL = os.path.join(R, "hasil", "bench-kamus")
os.environ["TERJEMAH_ONLINE"] = "0"
os.environ["FRASA_CEPAT"] = "0"
sys.path.insert(0, os.path.join(R, "mesin"))

EXPAND = ["tl", "ja", "ko", "ru"]
STRICT = ["vi", "th", "zh"]
SEBELUM_KONTEKS = [0.540, 0.517, 0.168]


def _tok(s):
    return Counter(w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE))


def baca_paralel(kode):
    pasangan, lihat = [], set()
    for nama in ("%s.jsonl" % kode, "dump-%s.jsonl" % kode):
        p = os.path.join(R, "laboratorium", "korpus-paralel", nama)
        if not os.path.isfile(p):
            continue
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            try:
                d = json.loads(ln)
            except Exception:
                continue
            s = (d.get("s") or "").strip()
            r = (d.get("r") or "").strip()
            if s and r and s not in lihat:
                lihat.add(s)
                pasangan.append((s, r))
    return pasangan


# ---------- mode pekerja tuning [dipanggil subproses per kombinasi] ----------
if "--pekerja" in sys.argv:
    import terjemahan as T
    keluar = {}
    for kode in ("ja", "ko"):
        uji = baca_paralel(kode)[:60]
        rc = pc = 0.0
        for s, r in uji:
            pred, benar = _tok(T.terjemahkan(s, kode)), _tok(r)
            irisan = sum((pred & benar).values())
            rc += irisan / max(1, sum(benar.values()))
            pc += irisan / max(1, sum(pred.values()))
        n = max(1, len(uji))
        r_, p_ = rc / n, pc / n
        keluar[kode] = [r_, p_, (2 * r_ * p_ / (r_ + p_) if (r_ + p_) else 0.0)]
    print(json.dumps({"lebar": os.environ.get("FRASA_BEAM_LEBAR"),
                      "bobot": os.environ.get("FRASA_BOBOT_SKOR"),
                      "hasil": keluar}))
    sys.exit(0)


def jalan(perintah, nama_log, env_tambahan=None):
    env = dict(os.environ)
    if env_tambahan:
        env.update(env_tambahan)
    t0 = time.time()
    perintah = [sys.executable if x == "python" else x for x in perintah]
    p = subprocess.run(perintah, cwd=R, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="ignore")
    teks = (p.stdout or "") + ("\n[stderr]\n" + (p.stderr or "") if p.stderr else "")
    with io.open(os.path.join(HASIL, nama_log), "w", encoding="utf-8", newline="\n") as f:
        f.write(teks)
    print("  selesai %s rc=%d %.0fs" % (nama_log, p.returncode, time.time() - t0), flush=True)
    return p.returncode, teks


def tulis(nama, obj):
    io.open(os.path.join(HASIL, nama), "w", encoding="utf-8", newline="\n").write(
        json.dumps(obj, ensure_ascii=False, indent=1))


ringkas = {"mulai": time.strftime("%Y-%m-%d %H:%M:%S"), "langkah": {}}

# ---------- 0. sebelum: TOTAL log bench lama ----------
log_bench = os.path.join(HASIL, "uji-terjemahan.log")
TOTAL_RE = re.compile(r"^TOTAL n=(\d+) \u00b7 recall ([\d.]+) \u00b7 prec ([\d.]+) \u00b7 bigram ([\d.]+)", re.M)
BARIS_RE = re.compile(r"^(\w{2,3}) n=(\d+) \u00b7 recall ([\d.]+) \u00b7 prec ([\d.]+) \u00b7 bigram ([\d.]+)", re.M)
sebelum_log = None
if os.path.isfile(log_bench):
    m = TOTAL_RE.search(io.open(log_bench, encoding="utf-8", errors="ignore").read())
    if m:
        sebelum_log = [float(m.group(2)), float(m.group(3)), float(m.group(4))]
ringkas["sebelum_konteks"] = SEBELUM_KONTEKS
ringkas["sebelum_log_lama"] = sebelum_log
print("sebelum [konteks] %s | log lama %s" % (SEBELUM_KONTEKS, sebelum_log), flush=True)

# ---------- 1. perluasan distilasi tl,ja,ko,ru ----------
cadangan = {}
for k in EXPAND:
    src = os.path.join(MESIN, "frasa-%s-guru.jsonl" % k)
    if os.path.isfile(src):
        dst = os.path.join(os.environ.get("TMPDIR") or HASIL, "cadangan-frasa-%s-guru.jsonl" % k)
        shutil.copy(src, dst)
        cadangan[k] = dst
print("cadangan tabel lama: %s" % sorted(cadangan), flush=True)

print("=== 1. DISTILASI EXPAND tl,ja,ko,ru --maks 60000 --sampel 1200 ===", flush=True)
jalan(["python", os.path.join("laboratorium", "bangun", "distilasi", "distilasi_opus.py"),
       "--maks", "60000", "--sampel", "1200", "--tanpa-rantai",
       "--bahasa", ",".join(EXPAND)], "kejar-distilasi-expand.log")
hasil_dist = json.load(io.open(os.path.join(R, "laboratorium", "bangun", "distilasi",
                                            "distilasi_opus.hasil.json"), encoding="utf-8"))
expand_ringkas = []
for h in hasil_dist:
    k = h.get("kode")
    status = h.get("status", "")
    dipulihkan = False
    if status.startswith("ROLLBACK") and k in cadangan:
        dst = os.path.join(MESIN, "frasa-%s-guru.jsonl" % k)
        if not os.path.isfile(dst):
            shutil.copy(cadangan[k], dst)
            dipulihkan = True
    expand_ringkas.append({"kode": k, "tulis": h.get("tulis"), "status": status,
                           "sebelum": h.get("sebelum"), "sesudah": h.get("sesudah"),
                           "tabel_lama_dipulihkan": dipulihkan})
    print("  %s: %s %s" % (k, status, "[tabel lama dipulihkan]" if dipulihkan else ""), flush=True)
ringkas["langkah"]["expand"] = expand_ringkas

# ---------- 2. distilasi ulang vi,th,zh --dukungan 3 ----------
print("=== 2. DISTILASI STRICT vi,th,zh --dukungan 3 ===", flush=True)
jalan(["python", os.path.join("laboratorium", "bangun", "distilasi", "distilasi_opus.py"),
       "--maks", "60000", "--sampel", "1200", "--dukungan", "3", "--tanpa-rantai",
       "--bahasa", ",".join(STRICT)], "kejar-distilasi-strict.log")
hasil_dist2 = json.load(io.open(os.path.join(R, "laboratorium", "bangun", "distilasi",
                                             "distilasi_opus.hasil.json"), encoding="utf-8"))
strict_ringkas = []
for h in hasil_dist2:
    strict_ringkas.append({"kode": h.get("kode"), "tulis": h.get("tulis"),
                           "status": h.get("status", ""),
                           "sebelum": h.get("sebelum"), "sesudah": h.get("sesudah")})
    print("  %s: %s" % (h.get("kode"), h.get("status")), flush=True)
ringkas["langkah"]["strict"] = strict_ringkas

# ---------- 3. tuning A/B pada 60 kalimat tahanan ja/ko ----------
print("=== 3. TUNING A/B lebar beam ja/ko x bobot _skor_seq [60 kalimat tahanan] ===", flush=True)
ab = []
for lebar in (2, 3, 4):
    for bobot in (0.5, 1.0, 1.5):
        rc, teks = jalan(["python", os.path.join("laboratorium", "bangun", "distilasi", "kejar_bench.py"),
                          "--pekerja"],
                         "kejar-tuning-kosong.log",
                         {"FRASA_BEAM_LEBAR": str(lebar), "FRASA_BOBOT_SKOR": str(bobot)})
        d = None
        for ln in teks.splitlines()[::-1]:
            if ln.strip().startswith("{"):
                d = json.loads(ln)
                break
        if d is None:
            print("  [lebar %s bobot %s] GAGAL parse" % (lebar, bobot), flush=True)
            continue
        f_ja = d["hasil"]["ja"][2]
        f_ko = d["hasil"]["ko"][2]
        ab.append({"lebar": lebar, "bobot": bobot, "f1_ja": f_ja, "f1_ko": f_ko,
                   "rata": (f_ja + f_ko) / 2.0})
        with io.open(os.path.join(HASIL, "kejar-tuning-ab.log"), "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(ab[-1], ensure_ascii=False) + "\n")
        print("  lebar=%d bobot=%.1f f1_ja=%.4f f1_ko=%.4f rata=%.4f"
              % (lebar, bobot, f_ja, f_ko, ab[-1]["rata"]), flush=True)
if ab:
    terbaik = max(ab, key=lambda h: (round(h["rata"], 6), h["lebar"] == 4, h["bobot"] == 1.0))
else:
    terbaik = {"lebar": 4, "bobot": 1.0, "rata": 0.0}
env_ab = {"FRASA_BEAM_LEBAR": str(terbaik["lebar"]), "FRASA_BOBOT_SKOR": str(terbaik["bobot"])}
ringkas["langkah"]["tuning_ab"] = {"semua": ab, "terpilih": terbaik}
print("terpilih: lebar=%s bobot=%s [rata F1 %.4f]" % (terbaik["lebar"], terbaik["bobot"], terbaik["rata"]), flush=True)

# ---------- 4. gerbang sekali ----------
print("=== 4. GERBANG uji_e2e + uji_tahap7 [sekali] ===", flush=True)
rc1, t1 = jalan(["python", os.path.join("alat", "uji_e2e.py")], "kejar-gerbang-e2e.log", env_ab)
rc2, t2 = jalan(["python", os.path.join("alat", "uji_tahap7.py")], "kejar-gerbang-tahap7.log", env_ab)
ringkas["langkah"]["gerbang"] = {
    "uji_e2e": {"rc": rc1, "ekor": "\n".join(t1.splitlines()[-8:])},
    "uji_tahap7": {"rc": rc2, "ekor": "\n".join(t2.splitlines()[-8:])}}
print("uji_e2e rc=%d | uji_tahap7 rc=%d" % (rc1, rc2), flush=True)

# ---------- 5. bench 8 bahasa sekali ----------
print("=== 5. BENCH 8 BAHASA TERJEMAH_ONLINE=0 [sekali] ===", flush=True)
rcb, tb = jalan(["python", os.path.join("alat", "uji_terjemahan.py")], "kejar-bench-stdout.log", env_ab)
teks_log = io.open(log_bench, encoding="utf-8", errors="ignore").read() if os.path.isfile(log_bench) else tb
m = TOTAL_RE.search(teks_log)
per_bhs = [{"kode": a, "n": int(b), "recall": float(c), "prec": float(d_), "bigram": float(e)}
           for a, b, c, d_, e in BARIS_RE.findall(teks_log)]
sesudah = [float(m.group(2)), float(m.group(3)), float(m.group(4))] if m else None
ringkas["langkah"]["bench"] = {"rc": rcb, "sesudah_total": sesudah, "per_bahasa": per_bhs,
                               "env": {"TERJEMAH_ONLINE": "0", "FRASA_CEPAT": "0", **env_ab}}
print("TOTAL sesudah %s [sebelum konteks %s]" % (sesudah, SEBELUM_KONTEKS), flush=True)

ringkas["selesai"] = time.strftime("%Y-%m-%d %H:%M:%S")
tulis("kejar-ringkasan.json", ringkas)
print("=== RINGKASAN KEJAR BENCH ===", flush=True)
print(json.dumps(ringkas, ensure_ascii=False), flush=True)
