# -*- coding: utf-8 -*-
"""Regenerasi kolom Romanisasi bank 07-terverifikasi dari engine terkini (romanisasi.py).
Hanya bahasa non-Latin (th ja zh ru ko ar hi); bahasa Latin tetap '—' (identik/utuh).
Baris yang Arti/Frek-nya TIDAK disentuh. Pakai: python regen_rom.py [--dry]"""
import io, os, re, sys, unicodedata
sys.path.insert(0, "C:/Users/STAR Corps/Documents/frasa/mesin")
from romanisasi import _romanize_local

K1 = "C:/Users/STAR Corps/Documents/frasa/kamus/07-terverifikasi"
LATIN = {"indonesian", "malay", "tagalog", "vietnamese", "english", "tetum"}
# [dibersihkan 2026-12-14: turkish/french/german = bahasa di luar lingkup]
DRY = "--dry" in sys.argv
norm = lambda w: unicodedata.normalize("NFC", w).strip()

for nama in ("thai", "japanese", "chinese", "russian", "korean", "khmer", "lao", "burmese"):
    n_ubah = n_baris = 0
    for f in sorted(os.listdir(K1)):
        if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            continue
        p = os.path.join(K1, f)
        out = []
        for ln in io.open(p, encoding="utf-8").read().splitlines():
            m = re.match(r"^\| (\d+) \| ([^|]+?) \| ([^|]*?) \| ([^|]*?) \| (\d+) \|$", ln)
            if m:
                n_baris += 1
                kata = m.group(2)
                rom_baru = _romanize_local(kata).strip() or "\u2014"
                if rom_baru != m.group(3).strip():
                    n_ubah += 1
                    ln = "| %s | %s | %s | %s | %s |" % (
                        m.group(1), kata, rom_baru, m.group(4), m.group(5))
            out.append(ln)
        if not DRY:
            io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("%-10s baris %7d · rom BERUBAH %7d%s" % (nama, n_baris, n_ubah, " (dry)" if DRY else ""), flush=True)
print("SELESAI" + (" (DRY)" if DRY else ""))
