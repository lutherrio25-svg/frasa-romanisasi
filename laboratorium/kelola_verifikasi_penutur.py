# -*- coding: utf-8 -*-
"""Ekspor & impor lembar validasi penutur asli (200 kata inti per bahasa).

Cara pakai:
  python laboratorium/kelola_verifikasi_penutur.py --ekspor ja
  python laboratorium/kelola_verifikasi_penutur.py --ekspor --semua
  python laboratorium/kelola_verifikasi_penutur.py --impor ja
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_ROOT, "mesin"))
from romanisasi import _romanize_local

KAMUS = os.path.join(_ROOT, "kamus")
DIR_VERIF = os.path.join(_ROOT, "verifikasi-penutur")
DIR_07 = os.path.join(KAMUS, "07-terverifikasi")
DIR_02 = os.path.join(KAMUS, "02-kalimat")
DIR_04_POS = os.path.join(KAMUS, "04-tata-bahasa", "mesin")
DIR_05 = os.path.join(KAMUS, "05-perluasan-frekuensi")

KODE_FILE = {
    "id": "indonesian", "ms": "malay", "tl": "tagalog", "vi": "vietnamese",
    "th": "thai", "ja": "japanese", "zh": "chinese", "en": "english",
    "ru": "russian", "ko": "korean", "tet": "tetum", "km": "khmer",
    "lo": "lao", "my": "burmese",
}

_norm = lambda s: unicodedata.normalize("NFC", str(s or "")).strip()
_esc = lambda s: _norm(s).replace("|", "/")


def _muat_bank_07(nama_bhs):
    bank = {}
    pola = os.path.join(DIR_07, f"{nama_bhs}-*.md")
    for fp in sorted(glob.glob(pola)):
        with open(fp, encoding="utf-8", errors="ignore") as f:
            for ln in f:
                m = re.match(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|", ln)
                if m:
                    kata = _norm(m.group(1))
                    key = kata.lower()
                    if key not in bank:
                        bank[key] = (_norm(m.group(2)), _norm(m.group(3)))
    return bank


def _muat_pos_04(nama_bhs):
    pos = {}
    for fp in sorted(glob.glob(os.path.join(DIR_04_POS, f"pos-{nama_bhs}-*.jsonl"))):
        with open(fp, encoding="utf-8", errors="ignore") as f:
            for ln in f:
                try:
                    rec = json.loads(ln)
                except Exception:
                    continue
                k = _norm(rec.get("kata", "")).lower()
                g = _norm(rec.get("pos") or rec.get("gol") or "")
                if k and g and k not in pos:
                    pos[k] = g
    return pos

def _muat_kalimat_02(nama_bhs):
    kalimat = []
    for fp in sorted(glob.glob(os.path.join(DIR_02, f"*{nama_bhs}*"))):
        if not os.path.isfile(fp):
            continue
        with open(fp, encoding="utf-8", errors="ignore") as f:
            for ln in f:
                s = ln.strip()
                if not s or s.startswith(("#", "| no", "|---")):
                    continue
                if s.startswith("|"):
                    sel = [c.strip() for c in s.strip("|").split("|")]
                    if len(sel) >= 2 and sel[0].isdigit():
                        s = sel[1]
                else:
                    s = s.split("\t", 1)[0].strip()
                if 2 <= len(s) <= 80:
                    kalimat.append(_norm(s))
    return kalimat

def _cari_contoh(kata, daftar_kalimat):
    k_low = kata.lower()
    for kal in daftar_kalimat:
        if k_low in kal.lower():
            return kal
    return "\u2014"

def _muat_daftar_inti(nama_bhs, bank, jumlah=200):
    kandidat = sorted(glob.glob(os.path.join(DIR_VERIF, f"*{nama_bhs}*.md")))
    kata_inti = []
    for fp in kandidat:
        if os.path.basename(fp).startswith("validasi-"):
            continue
        with open(fp, encoding="utf-8", errors="ignore") as f:
            for ln in f:
                m = re.match(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|", ln)
                if m:
                    w = _norm(m.group(1))
                    if w and w not in kata_inti:
                        kata_inti.append(w)
                if len(kata_inti) >= jumlah:
                    return kata_inti
    if len(kata_inti) < jumlah:
        for k in bank:
            if k not in {x.lower() for x in kata_inti}:
                kata_inti.append(k)
            if len(kata_inti) >= jumlah:
                break
    return kata_inti[:jumlah]


def _muat_induk_01(nama_bhs):
    """Baca inventaris 05 (yang sinkron dengan 01) untuk menjaga aturan 07 <= 01."""
    induk = set()
    p = os.path.join(DIR_05, f"inventaris-{nama_bhs}.txt")
    if os.path.isfile(p):
        with open(p, encoding="utf-8", errors="ignore") as f:
            for ln in f:
                w = _norm(ln.split("\t", 1)[0]).lower()
                if w:
                    induk.add(w)
    return induk


def ekspor_lembar(kode, jumlah=200):
    nama_bhs = KODE_FILE[kode]
    bank = _muat_bank_07(nama_bhs)
    pos = _muat_pos_04(nama_bhs)
    kalimat = _muat_kalimat_02(nama_bhs)
    daftar = _muat_daftar_inti(nama_bhs, bank, jumlah=jumlah)

    os.makedirs(DIR_VERIF, exist_ok=True)
    out_path = os.path.join(DIR_VERIF, f"validasi-{nama_bhs}.md")
    with open(out_path, "w", encoding="utf-8", newline="\n") as out:
        out.write(f"# Validasi Penutur Asli — Bahasa {nama_bhs.capitalize()} (`{kode}`)\n\n")
        out.write("- **Petunjuk:** Isi kolom `status` dengan `OK`, `REVISI`, atau `SALAH`.\n")
        out.write("- Jika `REVISI` atau `SALAH`, tulis padanan alami di kolom `koreksi_penutur`.\n\n")
        out.write("| no | kata | romanisasi | POS | arti_kataid | contoh_kalimat | status | koreksi_penutur |\n")
        out.write("|---|---|---|---|---|---|---|---|\n")
        for idx, kata in enumerate(daftar, 1):
            rom_bank, arti = bank.get(kata.lower(), ("", "\u2014"))
            rom = rom_bank or _romanize_local(kata) or "\u2014"
            gol = pos.get(kata.lower(), "\u2014")
            contoh = _cari_contoh(kata, kalimat)
            out.write(
                f"| {idx} | {_esc(kata)} | {_esc(rom)} | {_esc(gol)} | "
                f"{_esc(arti)} | {_esc(contoh)} |  |  |\n"
            )
    print(f"[EKSPOR {kode}] {len(daftar)} kata -> {out_path}")


def impor_lembar(kode):
    nama_bhs = KODE_FILE[kode]
    in_path = os.path.join(DIR_VERIF, f"validasi-{nama_bhs}.md")
    if not os.path.isfile(in_path):
        print(f"[IMPOR {kode}] File tidak ditemukan: {in_path}")
        return

    induk_01 = _muat_induk_01(nama_bhs)
    koreksi = {}
    dilewati_induk = 0

    with open(in_path, encoding="utf-8") as f:
        for ln in f:
            if not ln.startswith("|"):
                continue
            sel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(sel) < 8 or not sel[0].isdigit():
                continue
            kata, rom, status, baru = _norm(sel[1]), _norm(sel[2]), sel[6].upper(), _norm(sel[7])
            if status in ("REVISI", "SALAH") and baru:
                if induk_01 and kata.lower() not in induk_01:
                    dilewati_induk += 1
                    continue
                rom_final = rom if rom and rom != "\u2014" else (_romanize_local(kata) or "\u2014")
                koreksi[kata] = (rom_final, baru)

    if not koreksi:
        print(f"[IMPOR {kode}] Tidak ada koreksi REVISI/SALAH yang siap ditulis (dilewati non-01: {dilewati_induk}).")
        return

    # Nomor shard '00' dibaca paling awal oleh glob sorted() di muat()
    out_07 = os.path.join(DIR_07, f"{nama_bhs}-00-penutur.md")
    if os.path.isfile(out_07):
        with open(out_07, encoding="utf-8") as f:
            for ln in f:
                m = re.match(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|", ln)
                if m and _norm(m.group(1)) not in koreksi:
                    koreksi[_norm(m.group(1))] = (_norm(m.group(2)), _norm(m.group(3)))

    with open(out_07, "w", encoding="utf-8", newline="\n") as out:
        out.write("| no | kata | romanisasi | arti | frek |\n|---|---|---|---|---|\n")
        for idx, (kata, (rom, arti)) in enumerate(sorted(koreksi.items()), 1):
            out.write(f"| {idx} | {_esc(kata)} | {_esc(rom)} | {_esc(arti)} | 1 |\n")
    print(f"[IMPOR {kode}] {len(koreksi)} arti penutur -> {out_07} (dilewati non-01: {dilewati_induk})")


def main():
    ap = argparse.ArgumentParser()
    grup = ap.add_mutually_exclusive_group(required=True)
    grup.add_argument("--ekspor", nargs="?", const="__ALL__")
    grup.add_argument("--impor", nargs="?", const="__ALL__")
    ap.add_argument("--semua", action="store_true")
    ap.add_argument("--jumlah", type=int, default=200)
    args = ap.parse_args()

    mode = "ekspor" if args.ekspor is not None else "impor"
    nilai = args.ekspor if mode == "ekspor" else args.impor
    if args.semua or nilai == "__ALL__":
        target = [k for k in sorted(KODE_FILE) if k != "id"]
    else:
        target = [nilai.lower()]

    for kode in target:
        if kode not in KODE_FILE:
            print(f"Kode bahasa tidak dikenal: {kode}")
            continue
        if mode == "ekspor":
            ekspor_lembar(kode, jumlah=args.jumlah)
        else:
            impor_lembar(kode)


if __name__ == "__main__":
    main()
