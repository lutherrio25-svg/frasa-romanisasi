# -*- coding: utf-8 -*-
"""Gabungkan baris duplikat sumber yang sama di padanan-kalimat-tatoeba.md
menjadi satu baris multi-referensi dengan pemisah ' || '.

Cara pakai:
  python laboratorium/gabung_multi_referensi.py --kering
  python laboratorium/gabung_multi_referensi.py
"""
import argparse
import os
import re
import shutil
import unicodedata

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_MD = os.path.join(_ROOT, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")


def _kunci_teks(s):
    s = unicodedata.normalize("NFC", str(s or "")).strip().lower()
    return re.sub(r"\s+", " ", s)

def _pecah_ref(sel_padanan):
    return [r.strip() for r in sel_padanan.replace("||", "\u0001").split("\u0001") if r.strip()]

def gabung_tabel(path_md, kering=False):
    with open(path_md, encoding="utf-8") as f:
        baris_asli = f.read().splitlines()

    keluar = []
    seksi_aktif = "awal"
    peta_indeks = {}
    jumlah_awal = 0
    jumlah_gabung = 0

    for ln in baris_asli:
        if re.match(r"^#{2,3}\s+", ln):
            # kunci seksi = BAHASA-nya ('## 1. Thai' & '### thai (tambahan)'
            # satu bahasa) supaya pasangan baku+santai lintas sub-seksi ikut
            # tergabung; keterangan ('(ind)') tetap bagian dari kunci baris.
            m_bhs = re.match(r"^##\s+\d+\.\s+(\w+)", ln) or re.match(r"^###\s+(\w+)", ln)
            seksi_aktif = (m_bhs.group(1).lower() if m_bhs else ln.strip().lower())
            keluar.append(ln)
            continue

        if not ln.startswith("|"):
            keluar.append(ln)
            continue

        sel = [c.strip() for c in ln.replace(" || ", "\u0001").strip().strip("|").split("|")]
        if len(sel) < 5 or not sel[0].isdigit():
            keluar.append(ln)
            continue

        jumlah_awal += 1
        sumber, keterangan, padanan = sel[1], sel[2], sel[3]
        tag = tuple(sorted(set(re.findall(r"\((?:ind|eng)\)", ln.lower()))))
        kunci = (seksi_aktif, tag, keterangan.lower(), _kunci_teks(sumber))
        daftar_ref = _pecah_ref(padanan)

        if kunci not in peta_indeks:
            sel[3] = " || ".join(dict.fromkeys(daftar_ref))
            peta_indeks[kunci] = (len(keluar), sel)
            keluar.append("| " + " | ".join(sel) + " |")
        else:
            idx_baris, sel_lama = peta_indeks[kunci]
            ref_lama = _pecah_ref(sel_lama[3])
            dilihat = {_kunci_teks(r) for r in ref_lama}
            for r in daftar_ref:
                rk = _kunci_teks(r)
                if rk not in dilihat:
                    dilihat.add(rk)
                    ref_lama.append(r)
            sel_lama[3] = " || ".join(ref_lama)
            keluar[idx_baris] = "| " + " | ".join(sel_lama) + " |"
            jumlah_gabung += 1

    print(f"Baris data awal: {jumlah_awal} | Digabung: {jumlah_gabung} | Sisa unik: {jumlah_awal - jumlah_gabung}")
    if kering:
        print("Mode --kering aktif: berkas tidak diubah.")
        return

    backup = path_md + ".bak"
    shutil.copy2(path_md, backup)
    with open(path_md, "w", encoding="utf-8", newline="\n") as out:
        out.write("\n".join(keluar) + "\n")
    print(f"Selesai menulis {path_md} (backup: {backup})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default=DEFAULT_MD)
    ap.add_argument("--kering", action="store_true")
    args = ap.parse_args()
    gabung_tabel(args.file, kering=args.kering)


if __name__ == "__main__":
    main()
