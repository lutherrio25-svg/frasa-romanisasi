"""Ekspor antrean verifikasi penutur dari bank-kata (offline, stdlib).

Mengumpulkan SEMUA entri ragu dari `frasa/bank-kata/<bahasa>/bank.json`:
  1. entri ber-catatan mengandung "perlu verifikasi" (kamus_dasar, frasa_umum,
     dan bagian `kata_serap_*`), serta
  2. entri ber-tag `"asal": "campuran"` (asal tidak pasti / di luar kategori
     inti austronesia-portugis/spanyol).

Hasilnya ditulis ke `frasa/bank-kata/daftar_verifikasi.json` — satu file
siap kirim ke penutur asli Timor-Leste (Tetum) & Filipina (Tagalog). Tiap
entri membawa konteks lengkap: bahasa, bagian, kata/frasa, arti saat ini,
tag `asal`, catatan, sumber, dan alasan masuk antrean.

Sebelum menulis, integritas bank dicek ulang lewat `verifikasi_kamus.cek()`
(tag asal sah, urut alfabetis, nol duplikat, ...). Satu pun masalah ->
file tidak ditulis dan skrip exit 1.

Jalankan:  python kamus-terjemahan/daftar_verifikasi.py
Keluaran:  OK  (exit 0)  atau  DAFTAR MASALAH (exit 1)

Re-run aman (idempoten): file ekspor ditulis ulang penuh setiap kali.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent
sys.path.insert(0, str(AKAR))
from kamus_latin_id import kunci_urut  # noqa: E402, RUF100
from verifikasi_kamus import BANK, cek  # noqa: E402, RUF100

KELUAR = BANK / "daftar_verifikasi.json"
TANDA = "perlu verifikasi"
BAGIAN = (("kamus_dasar", "kata", "arti"),
          ("frasa_umum", "frasa", "id"))


def _alasan(catatan: str, asal: str | None) -> str:
    sebab = []
    if TANDA in (catatan or "").lower():
        sebab.append("perlu verifikasi")
    if asal == "campuran":
        sebab.append("asal campuran")
    return " + ".join(sebab)


def bangun() -> dict:
    """Kumpulkan entri ragu semua bahasa -> dokumen antrean (belum ditulis)."""
    entri: list[dict] = []
    for jalur in sorted(BANK.glob("*/bank.json")):
        b = jalur.parent.name
        dok = json.loads(jalur.read_text(encoding="utf-8"))

        def _proses(bagian: str, daftar: list, kunci: str, arti: str,
                    bahasa: str, nama_bahasa: str) -> None:
            for e in daftar:
                catatan = str(e.get("catatan", "") or "")
                asal = e.get("asal")
                alasan = _alasan(catatan, asal)
                if not alasan:
                    continue
                entri.append({
                    "bahasa": bahasa,
                    "nama_bahasa": nama_bahasa,
                    "bagian": bagian,
                    kunci: str(e.get(kunci, "")),
                    "arti_saat_ini": str(e.get(arti, "")),
                    "asal": asal,
                    "catatan": catatan,
                    "sumber": str(e.get("sumber", "")) or "kurasi",
                    "alasan": alasan,
                })

        nama_bahasa = str(dok.get("nama", b))
        for bagian, kunci, arti in BAGIAN:
            _proses(bagian, dok.get(bagian, []), kunci, arti, b, nama_bahasa)
        for nama, isi in dok.items():
            if str(nama).startswith("kata_serap") and isinstance(isi, list):
                _proses(nama, isi, "kata", "arti", b, nama_bahasa)

    entri.sort(key=lambda e: (e["bahasa"], e["bagian"],
                              kunci_urut(e.get("kata", e.get("frasa", "")))))
    return {
        "judul": "Antrean verifikasi penutur — bank-kata",
        "tanggal": str(json.loads(
            (BANK / "tet" / "bank.json").read_text(encoding="utf-8"))
            .get("tanggal_kurasi", "")),
        "tujuan": ("Dikirim ke penutur asli Timor-Leste (Tetum) dan Filipina "
                   "(Tagalog/Filipino) untuk konfirmasi arti, asal, dan ejaan."),
        "cara_baca": ("Setiap entri: 'arti_saat_ini' = terjemahan yang dipakai "
                      "engine sekarang; 'asal' = tag etimologi; 'alasan' = "
                      "kenapa masuk antrean. Konfirmasi penutur menang atas "
                      "isi saat ini."),
        "jumlah": len(entri),
        "per_bahasa": {b: sum(1 for e in entri if e["bahasa"] == b)
                       for b in sorted({e["bahasa"] for e in entri})},
        "entri": entri,
    }


def main() -> int:
    masalah = cek()
    if masalah:
        print("DAFTAR MASALAH (bank tidak valid, ekspor dibatalkan):")
        for m in masalah:
            print(" -", m)
        return 1
    dok = bangun()
    KELUAR.write_text(json.dumps(dok, ensure_ascii=False, indent=1) + "\n",
                      encoding="utf-8")
    for b, n in dok["per_bahasa"].items():
        print(f"{b}: {n} entri antrean")
    print(f"ditulis: {KELUAR}")
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
