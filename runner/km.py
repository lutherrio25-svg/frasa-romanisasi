"""Khmer/Kampuchea (aksara Khmer) — lirik asli banyak, romanisasi manusia nihil.

Temuan 2026-12-10 (probe cari_entri + pencarian '(Romanized)'):
  - 'Genius Romanizations' TIDAK memuat Khmer (hasil = India/Jepang/Korea)
  - lirik Khmer asli ADA (Sinn Sisamouth, Ros Sereysothea, Mann Doss, ...)
  - tanpa pasangan manusia -> ref = lokal-otomatis (coverage, bukan akurasi)
Backend: anyascii (ISC) — sudah terpasang, kata per kata utk Khmer lumayan
(khmaer/suostei/chett), tanpa dependensi baru (aman utk APK).
"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "km",
    "nama": "Khmer (Kamboja)",
    "aksara": "Khmer",
    "catatan": "aksara Khmer — BENCH MENUNGGU DATA: belum ada entri "
               "'(Romanized)' utk Khmer di Genius; backend = anyascii (ISC)",
    "pelajaran": [
        "2026-12-10 ketersediaan data: TIDAK ADA pasangan romanisasi manusia "
        "Khmer di Genius (pencarian 'Khmer (Romanized)'/'ភាសាខ្មែរ (Romanized)' "
        "->0 hasil relevan). Semua angka = ref lokal-otomatis (coverage).",
        "2026-12-10 backend: anyascii (lisensi ISC, terpasang) — uji kata "
        "rujukan: khmaer~khmer, suostei=suostei, chett~chit, 'rkon~orkun. "
        "Tak ada library Khmer lain di venv; ICU/unihandecode = GPL (ide saja).",
        "BENCH MENUNGGU DATA: begitu Genius punya entri '(Romanized)' Khmer, "
        "jalankan run_all km + bench_tool utk angka akurasi sebenarnya.",
    ],
    "seeds": [
        "Sinn Sisamouth Nov Teh Prathna",
        "Sinn Sisamouth Phat Cheay Bondol Chit",
        "Ros Sereysothea Kaun Komsott",
        "Sin Sisamuth Champa Battambang",
        "Mann Doss Nisai",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
