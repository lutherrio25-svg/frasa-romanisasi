"""Verifikasi integritas data kamus (skrip kecil, offline, stdlib).

Cek per file data/*.json:
  1. meta lengkap: judul_kamus, sumber_dan_lisensi (per sumber + lisensi),
     catatan_cakupan, tanggal_kurasi.
  2. entri: kata/frasa & arti/id tidak kosong, `sumber` tidak kosong,
     kunci tidak duplikat (dalam dan antar bagian).
  3. urutan alfabetis sungguhan (kunci_urut, sama dgn yang dipakai modul).
  4. jumlah entri minimum per bahasa (ms/tl/tet >=200 kamus_dasar).
  5. sumber terdaftar: hanya sumber berlisensi/ kurasi sendiri yang dikenal.
  6. tag `asal` valid & wajib diisi (tet & tl): nilai diizinkan
     austronesia | portugis | spanyol | campuran (tet tanpa "spanyol",
     tl tanpa "portugis"); entri ber-tag portugis/spanyol wajib punya
     `arti` non-kosong dan berbeda dari kepalanya (cek struktural, bukan
     pemeriksaan makna).
  7. bagian `kata_serap_*` (opsional): daftar entri {kata, arti[, catatan]}
     terurut alfabetis, tanpa duplikat, arti tidak kosong.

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
from kamus_latin_id import kunci_urut  # noqa: E402, RUF100

BANK = AKAR.parent / "bank-kata"          # frasa/bank-kata/<bahasa>/bank.json
MIN_DASAR = {"ms": 200, "tl": 200, "tet": 200, "vi": 100}
MIN_FRASA = 20
PREFIX_SUMBER = ("kurasi", "wiktionary:", "wikivoyage:")
# tag asal: nilai yang diakui + pembatasan per bahasa + bahasa wajib bertag
ASAL_DIAKUI = {"austronesia", "portugis", "spanyol", "campuran"}
ASAL_DISEBABKAN = {"portugis", "spanyol"}     # wajib punya arti masuk akal
ASAL_PER_BAHASA = {"tet": {"austronesia", "portugis", "campuran"},
                   "tl": {"austronesia", "spanyol", "campuran"}}
TAG_WAJIB = ("tet", "tl")                     # semua entri wajib bertag asal
FIELD_DASAR = {"kata", "arti", "sumber", "asal", "catatan"}
FIELD_FRASA = {"frasa", "id", "sumber", "asal", "catatan"}
FIELD_SERAP = {"kata", "arti", "catatan"}


def cek_asal(bahasa: str, nama: str, entri: dict, bagian: str,
             masalah: list[str]) -> None:
    """Cek tag `asal` satu entri: wajib (tet/tl), nilai sah, arti masuk akal."""
    asal = entri.get("asal")
    kepala = str(entri.get("kata", entri.get("frasa", "")))
    if bahasa in TAG_WAJIB and not str(asal or "").strip():
        masalah.append(f"{nama}: entri '{kepala}' ({bagian}) tanpa tag asal")
        return
    if asal is None:
        return                                   # ms/vi: tag asal opsional
    if asal not in ASAL_DIAKUI:
        masalah.append(f"{nama}: entri '{kepala}' asal tidak dikenal: {asal!r}")
        return
    izin = ASAL_PER_BAHASA.get(bahasa, ASAL_DIAKUI)
    if asal not in izin:
        masalah.append(f"{nama}: entri '{kepala}' asal '{asal}' tidak berlaku "
                       f"untuk bahasa {bahasa} (diizinkan: {sorted(izin)})")
    if asal in ASAL_DISEBABKAN:
        arti = str(entri.get("arti", entri.get("id", ""))).strip()
        if not arti:
            masalah.append(f"{nama}: entri '{kepala}' asal '{asal}' tanpa arti")
        elif arti == kepala.strip():
            masalah.append(f"{nama}: entri '{kepala}' asal '{asal}' tapi arti "
                           f"sama dgn kepalanya (cek struktural)")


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
            if not set_kunci <= FIELD_DASAR:
                masalah.append(f"{nama}: field janggal di kamus_dasar: {sorted(set_kunci)}")
            cek_asal(b, nama, e, "kamus_dasar", masalah)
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
            if not set_kunci <= FIELD_FRASA:
                masalah.append(f"{nama}: field janggal di frasa_umum: {sorted(set_kunci)}")
            cek_asal(b, nama, e, "frasa_umum", masalah)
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

        # --- bagian kata_serap_* (kata campur / code-switching, opsional) ---
        for nama_bagian, isi in dok.items():
            if not str(nama_bagian).startswith("kata_serap"):
                continue
            if not isinstance(isi, list) or not isi:
                masalah.append(f"{nama}: {nama_bagian} bukan daftar/non-kosong")
                continue
            kunci_serap: list[str] = []
            for e in isi:
                if not isinstance(e, dict) or not set(e) <= FIELD_SERAP:
                    masalah.append(f"{nama}: {nama_bagian} entri janggal: {e}")
                    continue
                if not str(e.get("kata", "")).strip():
                    masalah.append(f"{nama}: {nama_bagian} kata kosong: {e}")
                if not str(e.get("arti", "")).strip():
                    masalah.append(f"{nama}: {nama_bagian} arti kosong: {e}")
                kunci_serap.append(str(e.get("kata", "")).lower())
            if len(kunci_serap) != len(set(kunci_serap)):
                dup = sorted({k for k in kunci_serap if kunci_serap.count(k) > 1})
                masalah.append(f"{nama}: {nama_bagian} kata duplikat: {dup}")
            urut = sorted(kunci_serap, key=lambda k: kunci_urut(k))
            if kunci_serap != urut:
                masalah.append(f"{nama}: {nama_bagian} TIDAK urut alfabetis")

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
        n_serap = sum(len(dok[k]) for k in dok if str(k).startswith("kata_serap"))
        n_tag = sum(1 for e in dok["kamus_dasar"] if e.get("asal"))
        print(f"{jalur.parent.name}: kamus_dasar={len(dok['kamus_dasar'])} "
              f"frasa_umum={len(dok['frasa_umum'])} asal_tertag={n_tag} "
              f"kata_serap={n_serap}")
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
