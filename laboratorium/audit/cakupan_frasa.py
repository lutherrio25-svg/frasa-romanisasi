# -*- coding: utf-8 -*-
"""UKUR CAKUPAN TABEL FRASA di BENCH padanan-kalimat-tatoeba.md (baris ind).

Menjawab pertanyaan commit 0bc9dbc: berapa % kalimat bench punya >=1 rentang
frasa yang dilayani tabel frasa [FRASA tutup-kelas + _FRASA_BELAJAR], >=1
rentang frasa >=2 kata [bahan re-segmentasi], >=1 rentang ber-varian
[bahan kombinasi padanan] — rerata rentang/kalimat.

Cara: monkeypatch _opsi_frasa di mesin/terjemahan.py sehingga TOKENISASI &
PIPELINE PERSIS sama dengan yang dipakai dekoder saat bench (tak ada
reimplementasi tokenisasi yang bisa menyimpang). Satu kalimat = satu panggilan
terjemahkan -> satu rekaman.

Keluaran: stdout + hasil/bench-kamus/cakupan-frasa.log
Pakai: python laboratorium/audit/cakupan_frasa.py
"""
import io, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
import terjemahan as T

F = os.path.join(R, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")
LOG = os.path.join(R, "hasil", "bench-kamus", "cakupan-frasa.log")
KODE = {"Thai": "th", "Japanese": "ja", "Chinese": "zh", "Korean": "ko",
        "Vietnamese": "vi", "Tagalog": "tl", "Malay": "ms", "Russian": "ru"}
TANDA = "(ind)"

# ---- parse bench identik alat/uji_terjemahan.py ----
baris = io.open(F, encoding="utf-8").read().splitlines()
kode = None
uji = []
for ln in baris:
    m = re.match(r"^## \d+\. (\w+)", ln) or re.match(r"^### (\w+)", ln)
    if m:
        kode = KODE.get(m.group(1)) or KODE.get(m.group(1).capitalize())
        continue
    if not ln.startswith("|") or TANDA not in ln or kode in (None, "id", "en"):
        continue
    sel = [c.strip() for c in ln.strip().strip("|").split("|")]
    if len(sel) >= 5 and sel[0].isdigit():
        uji.append((kode, sel[1], sel[3]))
print("pasangan (ind) terbaca: %d" % len(uji), flush=True)

# ---- jaring: rekam hasil _opsi_frasa per kalimat ----
_asal = T._opsi_frasa
_kotak = []


def _jaring(kode, toks, target="id"):
    r = _asal(kode, toks, target)
    _kotak.append((list(toks), r))
    return r


T._opsi_frasa = _jaring

n = n1 = n2 = nvar = n_ragu = 0
tot_rentang = tot_rentang2 = 0
per_kode = {}
tidak_terukur = []
for k, src, ref in uji:
    _kotak.clear()
    try:
        T.terjemahkan(src, k, target="id")
    except Exception as e:                      # gagal = tak terukur, jangan
        tidak_terukur.append((k, src, repr(e)))  # dihitung sebagai nol
        continue
    if not _kotak:
        tidak_terukur.append((k, src, "tanpa-panggilan-_opsi_frasa"))
        continue
    toks, opsi = _kotak[0]
    rentang = list(opsi.keys())
    ada1 = bool(rentang)
    ada2 = any(L >= 2 for _, L in rentang)
    varian = any(len(v) >= 2 for v in opsi.values())
    n += 1
    n1 += ada1
    n2 += ada2
    nvar += varian
    tot_rentang += len(rentang)
    tot_rentang2 += sum(1 for _, L in rentang if L >= 2)
    d = per_kode.setdefault(k, [0, 0, 0, 0])
    d[0] += 1
    d[1] += ada1
    d[2] += ada2
    d[3] += varian

baris_out = []
def cetak(s=""):
    print(s)
    baris_out.append(s)

cetak("# Cakupan tabel frasa di bench padanan-kalimat-tatoeba (baris ind)")
cetak("kalimat terukur: %d · gagal/tanpa-panggilan: %d" % (n, len(tidak_terukur)))
cetak(">=1 rentang frasa        : %d/%d = %.1f%%" % (n1, n, 100.0 * n1 / max(n, 1)))
cetak(">=1 rentang frasa >=2 kata: %d/%d = %.1f%%" % (n2, n, 100.0 * n2 / max(n, 1)))
cetak(">=1 rentang ber-varian   : %d/%d = %.1f%%" % (nvar, n, 100.0 * nvar / max(n, 1)))
cetak("rerata rentang/kalimat   : %.2f (>=2 kata: %.2f)" %
      (tot_rentang / max(n, 1), tot_rentang2 / max(n, 1)))
cetak("")
cetak("%-4s %-6s %-6s %-6s %-6s" % ("kode", "n", "ada", ">=2k", "varian"))
for k in sorted(per_kode):
    d = per_kode[k]
    cetak("%-4s %-6d %-6d %-6d %-6d  (%.1f%% / %.1f%%)" %
          (k, d[0], d[1], d[2], d[3], 100.0 * d[1] / d[0], 100.0 * d[2] / d[0]))
for k, s, e in tidak_terukur:
    cetak("GAGAL [%s] %s : %s" % (k, s, e))
io.open(LOG, "w", encoding="utf-8", newline="\n").write("\n".join(baris_out) + "\n")
print("->", LOG)
