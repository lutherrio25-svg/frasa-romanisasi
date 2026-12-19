# -*- coding: utf-8 -*-
"""Uji akurasi resolver ONLINE pada kunci jawaban 03 (angka yang belum terukur):
jalankan _cari_online utk tiap kata kunci -> bandingkan dgn jawaban benar.
Hasil: akurasi per bahasa + subset konsensus (online == kandidat kaikki) ->
dasar keputusan promosi bank (ambang >80%).
Keluaran: hasil/bench-kamus/akurasi-online.md
Pakai: python uji_online_kunci.py"""
import io, os, re, json, unicodedata, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from terjemahan import _cari_online, muat

K3 = "C:/Users/STAR Corps/Documents/frasa/kamus/03-arti-dan-bukti"
M3 = K3 + "/mesin"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()
VTOK = r"[\w\u00c0-\u024f\u0400-\u04ff\u0e00-\u0e7f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]+"
LANGS = {"malay": "ms", "tagalog": "tl", "vietnamese": "vi", "thai": "th",
         "japanese": "ja", "chinese": "zh", "russian": "ru", "korean": "ko",
         "turkish": "tr", "french": "fr", "hindi": "hi", "german": "de"}

out = ["# Akurasi resolver ONLINE pada kunci jawaban (2026-12-11)", "",
       "| Bahasa | kata diuji | online tepat | akurasi | konsensus(=kaikki) tepat/total |",
       "|---|---|---|---|---|"]
tot = tepat = 0
for nama, kode in LANGS.items():
    kn = {}
    i_arti = 3
    for ln in io.open("%s/%s.md" % (K3, nama), encoding="utf-8").read().splitlines():
        sel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if any(c.lower().startswith("arti") for c in sel):
            for i, c in enumerate(sel):
                if c.lower().startswith("arti"): i_arti = i
            continue
        if len(sel) > i_arti and sel[0].isdigit():
            k = norm(sel[1]); v = norm(sel[i_arti])
            if k and v and v != "\u2014": kn[k] = v
    _, _, kand, pil, _, _ = muat(kode)
    benar = n = benar_k = n_k = 0
    for k, v in kn.items():
        vt = set(re.findall(VTOK, v))
        jawab = _cari_online(kode, k)
        if jawab:
            n += 1
            if any(x in norm(jawab) or norm(jawab) in x for x in vt):
                benar += 1
            k2 = (pil.get(k) or (kand.get(k) or [None])[0])
            if k2:
                n_k += 1
                if norm(jawab) == norm(k2) or norm(jawab) in norm(k2) or norm(k2) in norm(jawab):
                    if any(x in norm(k2) or norm(k2) in x for x in vt):
                        benar_k += 1
    tot += n; tepat += benar
    out.append("| %s | %d | %d | %s | %d/%d |" % (
        nama, n, benar, ("%.0f%%" % (benar * 100.0 / n)) if n else "-", benar_k, n_k))
    print("%-10s uji %3d · tepat %3d = %s" % (nama, n, benar, ("%.0f%%" % (benar*100.0/n)) if n else "-"), flush=True)
out.append("")
out.append("**TOTAL: %d kata diuji · %d tepat = %.1f%%**" % (tot, tepat, tepat * 100.0 / max(tot, 1)))
io.open("C:/Users/STAR Corps/Documents/frasa/hasil/bench-kamus/akurasi-online.md", "w",
        encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("TOTAL %d/%d = %.1f%%" % (tepat, tot, tepat * 100.0 / max(tot, 1)))
