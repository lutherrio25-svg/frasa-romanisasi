# -*- coding: utf-8 -*-
"""Bench mesin terjemahan TANPA LLM vs terjemahan manusia (Tatoeba ber-ID).
Kunci jawaban: 03/padanan-kalimat-tatoeba.md baris ber-pasangan (ind).
Metrik: recall/precision token Indonesia (multiset) + cocok-persis.
Keluaran: hasil/bench-kamus/uji-terjemahan[-en][-semua].log
Pakai: python uji_terjemahan.py [--semua]
  [default] : 8 bahasa historis [th/ja/zh/ko/vi/tl/ms/ru] — komparasi
              historis tetap apple-to-apple [n=709 terdedupe]
  --semua   : 12 bahasa [+ km/lo/my/tet dari 'Pasangan korpus-paralel']
"""
import io, os, re, sys
try:
    import sacrebleu
except Exception:
    sacrebleu = None
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from collections import Counter
from terjemahan import terjemahkan


def _ambil_opsi_gaya(argv):
    """--gaya (baku|santai|gaul) -> (sisa_argv, gaya); gaya valid diset ke
    env FRASA_GAYA supaya seluruh terjemahkan() ikut register [default baku]."""
    gaya, sisa, i = None, [], 0
    while i < len(argv):
        if argv[i] == "--gaya" and i + 1 < len(argv):
            gaya = argv[i + 1].strip().lower(); i += 2
        elif argv[i].startswith("--gaya="):
            gaya = argv[i].split("=", 1)[1].strip().lower(); i += 1
        else:
            sisa.append(argv[i]); i += 1
    if gaya in ("baku", "santai", "gaul"):
        os.environ["FRASA_GAYA"] = gaya
    return sisa, gaya


sys.argv[1:], GAYA_AKTIF = _ambil_opsi_gaya(sys.argv[1:])
# --arah id-x : mode balik — sisi Indonesia 834 pasangan Tatoeba diterjemahkan
# ke masing-masing bahasa target; recall/prec/bigram vs referensi bahasa target.
ARAH = "x-id"
for _i, _a in enumerate(sys.argv):
    if _a == "--arah" and _i + 1 < len(sys.argv):
        ARAH = sys.argv[_i + 1].strip().lower()
if ARAH not in ("x-id", "id-x"):
    ARAH = "x-id"
BALIK = ARAH == "id-x"
TARGET = "X" if BALIK else ("en" if "--en" in sys.argv else "id")
TANDA = "(eng)" if TARGET == "en" else "(ind)"
SEMUA = "--semua" in sys.argv

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
F = os.path.join(_ROOT, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")
LOG = os.path.join(_ROOT, "hasil", "bench-kamus", "uji-terjemahan%s%s.log"
                   % ("-id-x" if BALIK else ("" if TARGET == "id" else "-en"),
                      "-semua" if SEMUA else ""))
KODE = {"Thai": "th", "Japanese": "ja", "Chinese": "zh", "Korean": "ko", "Vietnamese": "vi", "Tagalog": "tl",
        "Malay": "ms", "Russian": "ru",
        "Khmer": "km", "Lao": "lo", "Burmese": "my", "Tetum": "tet"}
BAHASA_8 = {"th", "ja", "zh", "ko", "vi", "tl", "ms", "ru"}     # filter default
BAHASA_4 = {"km", "lo", "my", "tet"}                            # hanya --semua
BOLEH = BAHASA_8 | (BAHASA_4 if SEMUA else set())
tok = lambda s: Counter(w.lower() for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE))
def bigram(s):
    w = [x.lower() for x in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]
    return set(zip(w, w[1:]))

# [mode balik] aksara tanpa spasi: token = huruf, bukan blok satu kalimat
# utuh — supaya recall/prec/bigram vs referensi target bermakna.
RUMPUN = {"zh", "ja", "th", "my", "km", "lo"}
def tok_x(s, kode):
    if kode in RUMPUN:
        return Counter(c.lower() for c in re.findall(r"[^\W\d_]", s, flags=re.UNICODE))
    return tok(s)
def bigram_x(s, kode):
    if kode in RUMPUN:
        w = [c.lower() for c in re.findall(r"[^\W\d_]", s, flags=re.UNICODE)]
        return set(zip(w, w[1:]))
    return bigram(s)

baris = io.open(F, encoding="utf-8").read().splitlines()
kode = None
uji = []
seen = set()   # [audit-4.1] dedupe (kode, sumber): korpus ms berisi 10
               # kalimat diulang 10x [100/109 baris] -> rerata jangan dikunci
for ln in baris:
    m = re.match(r"^## \d+\. (\w+)", ln)
    if not m:
        m = re.match(r"^### (\w+)", ln)          # seksi tambahan: '### thai (tambahan)'
    if m:
        nama = m.group(1)
        kode = KODE.get(nama) or KODE.get(nama.capitalize())
        continue
    if not ln.startswith("|"):
        continue
    sel = [c.strip() for c in ln.strip().strip("|").split("|")]
    # format lama: | nomor | sumber | rom | (ind) ref | ... [8 bahasa]
    if TANDA in ln and len(sel) >= 5 and sel[0].isdigit():
        if kode in (None, "id", "en") or kode not in BOLEH:
            continue
        if BALIK:
            # mode balik: sumber = sisi Indonesia, referensi = sisi bahasa
            # target — semua 834 pasangan [tanpa dedupe sisi sumber]
            uji.append((kode, sel[3], sel[1]))
            continue
        kunci_uji = (kode, sel[1])
        if kunci_uji in seen:
            continue
        seen.add(kunci_uji)
        uji.append((kode, sel[1], sel[3]))
    # format korpus-paralel [km/lo/my/tet]: | Khmer | sumber | `id` | Indonesia | `id` | jarak |
    elif SEMUA and len(sel) >= 5 and sel[0] in KODE and KODE[sel[0]] in BAHASA_4:
        k2 = KODE[sel[0]]
        kunci_uji = (k2, sel[1])
        if kunci_uji in seen or not sel[1] or not sel[3]:
            continue
        seen.add(kunci_uji)
        uji.append((k2, sel[1], sel[3]))
print("pasangan (%s) terbaca: %d [%s%s]" % (TANDA, len(uji),
      "arah id->X · " if BALIK else "", "12 bhs --semua" if SEMUA else "8 bhs"), flush=True)

keluaran = ["# Uji mesin terjemahan TANPA LLM (rute bank kata) vs terjemahan manusia",
            "# kunci jawaban: padanan-kalimat-tatoeba.md baris %s · %d pasangan · target=%s · mode=%s%s"
            % (TANDA, len(uji), "per-bahasa" if BALIK else TARGET,
               "semua-12" if SEMUA else "default-8", " · arah id->X" if BALIK else ""), ""]
per = {}
per_kal = {}
tot_r = tot_p = tot_sama = tot_n = tot_bi = 0
for kode, src, ref in uji:
    if BALIK:
        out = terjemahkan(src, "id", target=kode)     # id -> bahasa target
    else:
        out = terjemahkan(src, kode, target=TARGET)
    if BALIK:
        a, b = tok_x(out, kode), tok_x(ref, kode)
    else:
        a, b = tok(out), tok(ref)
    irs = sum((a & b).values())
    r = irs / max(sum(b.values()), 1)
    p = irs / max(sum(a.values()), 1)
    sama = int(out.strip().lower() == ref.strip().lower())
    if BALIK:
        bo, br = bigram_x(out, kode), bigram_x(ref, kode)
    else:
        bo, br = bigram(out), bigram(ref)
    fbi = (2 * len(bo & br) / (len(bo) + len(br))) if (bo or br) else 0.0
    n, sr, sp, ss, sb = per.get(kode, (0, 0.0, 0.0, 0, 0.0))
    per[kode] = (n + 1, sr + r, sp + p, ss + sama, sb + fbi)
    per_kal.setdefault(kode, []).append((out, ref))
    tot_r += r; tot_p += p; tot_sama += sama; tot_n += 1; tot_bi += fbi
    keluaran.append("[%s] sumber : %s" % (kode, src))
    keluaran.append("        mesin   : %s" % out)
    keluaran.append("        manusia : %s   (recall %.2f prec %.2f%s)" % (ref, r, p, " · PERSIS" if sama else ""))

keluaran += ["", "=== REKAP ==="]

def _skor_korpus(pas):
    """sacreBLEU + chrF korpus per bahasa [kosong bila sacrebleu absen]."""
    if sacrebleu is None or not pas:
        return "", ""
    h = [x for x, _ in pas]
    rf = [y for _, y in pas]
    return (" · sacreBLEU %.1f" % sacrebleu.corpus_bleu(h, [rf]).score,
            " · chrF %.1f" % sacrebleu.corpus_chrf(h, [rf]).score)

for kode in sorted(per):
    n, sr, sp, ss, sb = per[kode]
    _b, _c = _skor_korpus(per_kal.get(kode, []))
    keluaran.append("%-4s n=%d · recall %.3f · prec %.3f · bigram %.3f · cocok-persis %d%s%s" % (kode, n, sr / n, sp / n, sb / n, ss, _b, _c))
_b, _c = _skor_korpus([p for k in sorted(per_kal) for p in per_kal[k]])
keluaran.append("TOTAL n=%d · recall %.3f · prec %.3f · bigram %.3f · cocok-persis %d%s%s" % (tot_n, tot_r / max(tot_n, 1), tot_p / max(tot_n, 1), tot_bi / max(tot_n, 1), tot_sama, _b, _c))
io.open(LOG, "w", encoding="utf-8", newline="\n").write("\n".join(keluaran) + "\n")
print("\n".join(keluaran[-15:]))
print("->", LOG)
