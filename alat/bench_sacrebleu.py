# -*- coding: utf-8 -*-
"""Bench sacreBLEU + chrF atas output bench terjemahan yang SUDAH ada.
Sumber data: hasil/bench-kamus/uji-terjemahan.log (format alat/uji_terjemahan.py,
834 pasangan sumber+output mesin+referensi manusia). Tidak menjalankan mesin lagi.
Keluaran: hasil/bench-kamus/sacrebleu-baseline-2026-12-16.md
Pakai: python bench_sacrebleu.py [path-log]"""
import io
import os
import re
import sys

import sacrebleu

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(REPO, "hasil", "bench-kamus", "uji-terjemahan.log")
KELUAR = os.path.join(REPO, "hasil", "bench-kamus", "sacrebleu-baseline-2026-12-16.md")
if len(sys.argv) > 1:
    LOG = sys.argv[1]

RE_SUMBER = re.compile(r"^\[(\w+)\] sumber : (.*)$")
RE_MESIN = re.compile(r"^\s+mesin   : (.*)$")
RE_MANUSIA = re.compile(r"^\s+manusia : (.*?)\s*\(recall .*$")


def baca_log(path):
    """Kembalikan list (kode, sumber, output, referensi)."""
    uji = []
    kode = sumber = out = None
    for ln in io.open(path, encoding="utf-8").read().splitlines():
        m = RE_SUMBER.match(ln)
        if m:
            kode, sumber = m.group(1), m.group(2)
            continue
        m = RE_MESIN.match(ln)
        if m:
            out = m.group(1)
            continue
        m = RE_MANUSIA.match(ln)
        if m and kode is not None and out is not None:
            uji.append((kode, sumber, out, m.group(1)))
            kode = sumber = out = None
    return uji


def main():
    uji = baca_log(LOG)
    if not uji:
        sys.exit("tidak ada pasangan terbaca dari %s" % LOG)
    print("pasangan terbaca: %d dari %s" % (len(uji), LOG), flush=True)

    hipotesis = [t[2] for t in uji]
    referensi = [[t[3] for t in uji]]
    met_bleu, met_chrf = sacrebleu.BLEU(), sacrebleu.CHRF()
    bleu = met_bleu.corpus_score(hipotesis, referensi)
    chrf = met_chrf.corpus_score(hipotesis, referensi)

    per = {}
    for kode, _, out, ref in uji:
        per.setdefault(kode, ([], []))
        per[kode][0].append(out)
        per[kode][1].append(ref)

    baris = ["# Baseline sacreBLEU / chrF — bench terjemahan frasa",
             "",
             "- sumber: `hasil/bench-kamus/uji-terjemahan.log` (%d pasangan, output mesin tanpa LLM)" % len(uji),
             "- referensi: terjemahan manusia Tatoeba (kolom `manusia`)",
             "- skrip: `alat/bench_sacrebleu.py` · sacrebleu %s" % sacrebleu.__version__,
             "",
             "## TOTAL",
             "",
             "- **sacreBLEU: %.2f** (%s)" % (bleu.score, met_bleu.get_signature()),
             "- **chrF: %.2f** (%s)" % (chrf.score, met_chrf.get_signature()),
             "",
             "## Per bahasa sumber",
             "",
             "| kode | n | sacreBLEU | chrF |",
             "|---|---|---|---|"]
    for kode in sorted(per):
        h, r = per[kode]
        b = sacrebleu.corpus_bleu(h, [r]).score
        c = sacrebleu.corpus_chrf(h, [r]).score
        baris.append("| %s | %d | %.2f | %.2f |" % (kode, len(h), b, c))

    teks = "\n".join(baris) + "\n"
    io.open(KELUAR, "w", encoding="utf-8", newline="\n").write(teks)
    print(teks)
    print("->", KELUAR)


if __name__ == "__main__":
    main()
