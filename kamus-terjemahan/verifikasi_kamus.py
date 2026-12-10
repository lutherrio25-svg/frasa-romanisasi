"""Verifikasi integritas data kamus (skrip kecil, offline, stdlib).

Cek per file data/*.json:
  1. meta lengkap: judul_kamus, sumber_dan_lisensi (per sumber + lisensi),
     catatan_cakupan, tanggal_kurasi.
  2. entri: kata/frasa & arti/id tidak kosong, `sumber` tidak kosong,
     kunci tidak duplikat (dalam dan antar bagian).
  3. urutan alfabetis sungguhan (kunci_urut, sama dgn yang dipakai modul).
  4. jumlah entri minimum per bahasa (ms/tl/tet >=200 kamus_dasar).
  5. sumber terdaftar: hanya sumber berlisensi/ kurasi sendiri yang dikenal.

Jalankan:  python kamus-terjemahan/verifikasi_kamus.py
Keluaran:  OK  (exit 0)  atau  DAFTAR MASALAH (exit 1)

Membaca frasa/bank-kata/<bahasa>/bank.json (bukan data privat engine).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent
sys.path.insert(0, str(AKAR))
from kamus_latin_id import kunci_urut  # noqa: E402

BANK = AKAR.parent / "bank-kata"          # frasa/bank-kata/<bahasa>/bank.json
MIN_DASAR = {"ms": 200, "tl": 200, "tet": 200, "vi": 100}
MIN_FRASA = 20
PREFIX_SUMBER = ("kurasi", "wiktionary:", "wikivoyage:")


def cek() -> list[str]:
    masalah: list[str] = []
    if not BANK.is_dir():
        return [f"folder bank tidak ada: {BANK}"]
    for jalur in sorted(BANK.glob("*/bank.json")):
        nama = f"{jalur.parent.name}/bank.json"
        dok = json.loads(jalur.read_text(encoding="utf-8"))
        b = dok.get("bahasa", jalur.parent.name)

        # --- meta ---
        for kunci in ("judul_kamus", "catatan_cakupan", "tanggal_kurasi"):
            if not str(dok.get(kunci, "")).strip():
                masalah.append(f"{nama}: meta '{kunci}' kosong")
        sumber_meta = dok.get("sumber_dan_lisensi")
        if not isinstance(sumber_meta, list) or not sumber_meta:
            masalah.append(f"{nama}: sumber_dan_lisensi bukan daftar/non-kosong")
        else:
            for s in sumber_meta:
                if not str(s.get("sumber", "")).strip():
                    masalah.append(f"{nama}: ada sumber tanpa nama")
                if not str(s.get("lisensi", "")).strip():
                    masalah.append(f"{nama}: sumber '{s.get('sumber')}' tanpa lisensi")

        dasar = dok.get("kamus_dasar")
        frasa = dok.get("frasa_umum")
        if not isinstance(dasar, list) or not dasar:
            masalah.append(f"{nama}: kamus_dasar kosong/hilang")
            continue
        if not isinstance(frasa, list) or not frasa:
            masalah.append(f"{nama}: frasa_umum kosong/hilang")

        # --- entri kamus_dasar ---
        kunci_dasar: list[str] = []
        for e in dasar:
            set_kunci = set(e)
            if not set_kunci <= {"kata", "arti", "sumber", "catatan"}:
                masalah.append(f"{nama}: field janggal di kamus_dasar: {sorted(set_kunci)}")
            if not str(e.get("kata", "")).strip():
                masalah.append(f"{nama}: kata kosong: {e}")
            if not str(e.get("arti", "")).strip():
                masalah.append(f"{nama}: arti kosong: {e}")
            if not str(e.get("sumber", "")).strip():
                masalah.append(f"{nama}: sumber kosong: {e}")
            elif not e["sumber"].lower().startswith(PREFIX_SUMBER):
                masalah.append(f"{nama}: sumber tak dikenal: {e['sumber']}")
            kunci_dasar.append(str(e.get("kata", "")).lower())
        if len(kunci_dasar) != len(set(kunci_dasar)):
            dup = sorted({k for k in kunci_dasar if kunci_dasar.count(k) > 1})
            masalah.append(f"{nama}: kata duplikat di kamus_dasar: {dup}")
        urut = sorted(kunci_dasar, key=lambda k: kunci_urut(k))
        if kunci_dasar != urut:
            masalah.append(f"{nama}: kamus_dasar TIDAK urut alfabetis")

        # --- entri frasa_umum ---
        kunci_frasa: list[str] = []
        for e in frasa:
            set_kunci = set(e)
            if not set_kunci <= {"frasa", "id", "sumber", "catatan"}:
                masalah.append(f"{nama}: field janggal di frasa_umum: {sorted(set_kunci)}")
            if not str(e.get("frasa", "")).strip():
                masalah.append(f"{nama}: frasa kosong: {e}")
            if not str(e.get("id", "")).strip():
                masalah.append(f"{nama}: arti frasa kosong: {e}")
            if not str(e.get("sumber", "")).strip():
                masalah.append(f"{nama}: sumber kosong: {e}")
            kunci_frasa.append(str(e.get("frasa", "")).lower())
        if len(kunci_frasa) != len(set(kunci_frasa)):
            dup = sorted({k for k in kunci_frasa if kunci_frasa.count(k) > 1})
            masalah.append(f"{nama}: frasa duplikat di frasa_umum: {dup}")
        urut = sorted(kunci_frasa, key=lambda k: kunci_urut(k))
        if kunci_frasa != urut:
            masalah.append(f"{nama}: frasa_umum TIDAK urut alfabetis")

        bentrok = set(kunci_dasar) & set(kunci_frasa)
        if bentrok:
            masalah.append(f"{nama}: kunci ada di dua bagian: {sorted(bentrok)}")

        # --- jumlah minimum ---
        if len(dasar) < MIN_DASAR.get(b, 200):
            masalah.append(f"{nama}: kamus_dasar {len(dasar)} < "
                           f"{MIN_DASAR.get(b, 200)}")
        if len(frasa) < MIN_FRASA:
            masalah.append(f"{nama}: frasa_umum {len(frasa)} < {MIN_FRASA}")
    return masalah


def main() -> int:
    masalah = cek()
    if masalah:
        print("DAFTAR MASALAH:")
        for m in masalah:
            print(" -", m)
        return 1
    for jalur in sorted(BANK.glob("*/bank.json")):
        dok = json.loads(jalur.read_text(encoding="utf-8"))
        print(f"{jalur.parent.name}: kamus_dasar={len(dok['kamus_dasar'])} "
              f"frasa_umum={len(dok['frasa_umum'])}")
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
