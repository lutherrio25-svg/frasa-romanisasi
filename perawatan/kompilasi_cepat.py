# -*- coding: utf-8 -*-
"""Kompilasi baca-cepat: sumber kanonik -> bundle pickle di mesin/cepat/.

Artefak BUILD (di-gitignore; dibangun ulang bila sumber berubah):
  mesin/cepat/kosakata.pkl    {kode: set hasil _kunci} dari
                              kamus/06-kelancaran/kosakata-01-<bhs>.txt [14 bhs]
  mesin/cepat/bank-<bhs>.pkl  {bank, kandidat, pilihan, glos} dari
                              kamus/07-terverifikasi/*.md + kamus/03-arti-dan-bukti/
                              mesin/*.jsonl [yang dibaca muat() & _glos()]
  mesin/cepat/ngram.pkl       {nama-file: objek} dari kamus/06-kelancaran/ngram*.json
  mesin/cepat/pos.pkl         {kode: (label, pos, pos_id)} dari
                              kamus/04-tata-bahasa/label-*.json +
                              04-tata-bahasa/mesin/pos-*.jsonl [pos/label 04]

Pakai:
    python perawatan/kompilasi_cepat.py
    python perawatan/kompilasi_cepat.py --hanya bank --kode en,ja

Isi tiap bundle dibangun oleh pembaca sumber milik mesin/terjemahan.py SENDIRI
[_baca_sumber_bank() / _glos() / _kosakata_indeks() / json.load] dengan
FRASA_CEPAT=0, sehingga hasil pickle DIJAMIN identik dengan jalur lama —
loader cukup memilih .pkl bila ADA & SEGAR, jatuh ke jalur lama bila absen/basi.
Tiap bundle memuat SHA256 + size + mtime tiap sumber utk deteksi basi.
"""
import argparse
import hashlib
import io
import json
import os
import pickle
import sys
import time

_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ["FRASA_CEPAT"] = "0"          # paksa baca sumber kanonik, bukan bundle
from mesin import terjemahan as T        # noqa: E402  [pembaca sumber kanonik]


def _ukur(rel):
    """{mtime, size, sha256} satu sumber [relatif thd root data]."""
    p = os.path.join(T._DATA, rel)
    s = os.stat(p)
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return {"mtime": s.st_mtime, "size": s.st_size, "sha256": h.hexdigest()}


def tulis(nama_bundle, isi, rel_sumber):
    """Dump {format, sumber[stat+sha256], isi} -> mesin/cepat/<nama_bundle>."""
    cepat = os.path.join(T._DATA, "mesin", "cepat")
    os.makedirs(cepat, exist_ok=True)
    p = os.path.join(cepat, nama_bundle)
    t0 = time.time()
    sumber = {rel: _ukur(rel) for rel in rel_sumber}
    with open(p, "wb") as f:
        pickle.dump({"format": 1, "sumber": sumber, "isi": isi}, f,
                    protocol=pickle.HIGHEST_PROTOCOL)
    print("%-22s %7.1f MB  %5.1fs  sumber %d file" % (
        nama_bundle, os.path.getsize(p) / 1e6, time.time() - t0, len(sumber)))
    return p


def bangun_kosakata():
    isi, rel = {}, []
    for kode, nama in sorted(T.KODE_FILE.items()):
        r = "kamus/06-kelancaran/kosakata-01-%s.txt" % nama
        if not os.path.isfile(os.path.join(T._DATA, r)):
            continue
        t0 = time.time()
        s = T._kosakata_indeks(kode)        # FRASA_CEPAT=0 -> set dari teks sumber
        isi[kode] = s
        rel.append(r)
        print("  kosakata %-4s %8d kata %5.1fs" % (kode, len(s) if s else 0,
                                                    time.time() - t0))
    tulis("kosakata.pkl", isi, rel)


def bangun_bank(kode):
    nama = T.KODE_FILE.get(kode, kode)
    t0 = time.time()
    bank, kandidat, pilihan = T._baca_sumber_bank(kode, nama)   # verbatim jalur lama
    glos = T._glos(kode)                                        # verbatim jalur lama
    isi = {"bank": bank, "kandidat": kandidat, "pilihan": pilihan, "glos": glos}
    rel = T._daftar_sumber_bank(nama)
    tulis("bank-%s.pkl" % nama, isi, rel)
    print("  bank %-4s  bank %d | kandidat %d | pilihan %d | glos %d  %.1fs" % (
        kode, len(bank), len(kandidat), len(pilihan), len(glos), time.time() - t0))


def bangun_ngram():
    d = os.path.join(T.KAMUS, "06-kelancaran")
    isi, rel = {}, []
    for f in sorted(os.listdir(d)):
        if f.startswith("ngram") and f.endswith(".json"):
            t0 = time.time()
            isi[f] = json.load(io.open(os.path.join(d, f), encoding="utf-8"))
            rel.append("kamus/06-kelancaran/%s" % f)
            print("  ngram %-32s %5.1fs" % (f, time.time() - t0))
    tulis("ngram.pkl", isi, rel)


def bangun_pos():
    """bundle pos.pkl: label + pos + pos_id 04-tata-bahasa utk 14 bahasa."""
    isi, rel = {}, []
    for kode, nama in sorted(T.KODE_FILE.items()):
        t0 = time.time()
        label, pos, pos_id = T._baca_sumber_pos(kode, nama)   # verbatim jalur lama
        isi[kode] = (label, pos, pos_id)
        for r in T._daftar_sumber_pos(nama):
            if r not in rel:
                rel.append(r)
        print("  pos %-4s  label %d | pos %d | pos_id %d  %.1fs" % (
            kode, len(label), len(pos), len(pos_id), time.time() - t0))
    tulis("pos.pkl", isi, rel)


def utama():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hanya", default="semua",
                    choices=["semua", "kosakata", "bank", "pos", "ngram"])
    ap.add_argument("--kode", default="",
                    help="csv kode bahasa utk --hanya bank [default: 14 bahasa]")
    a = ap.parse_args()
    T._siapkan_data()
    mula = time.time()
    if a.hanya in ("semua", "kosakata"):
        bangun_kosakata()
    if a.hanya in ("semua", "bank"):
        for kode in ([k.strip() for k in a.kode.split(",") if k.strip()]
                     or sorted(T.KODE_FILE)):
            bangun_bank(kode)
    if a.hanya in ("semua", "pos"):
        bangun_pos()
    if a.hanya in ("semua", "ngram"):
        bangun_ngram()
    print("selesai %.1fs -> %s" % (time.time() - mula,
                                   os.path.join(T._DATA, "mesin", "cepat")))


if __name__ == "__main__":
    utama()
