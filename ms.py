"""Melayu (alfabet Latin) — pass-through tanpa diakritik, ukur seperti vi."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ms",
    "nama": "Melayu (Malaysia/Brunei)",
    "aksara": "Latin (Melayu)",
    "mode": "latin",
    "catatan": "alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through "
               "pipeline (anyascii) vs teks asli",
    "pelajaran": [
        "2026-12-10 ketersediaan data: BAIK — Siti Nurhaliza, Bunkface, "
        "M. Nasir semua terindeks Genius dengan lirik Melayu asli; tak butuh "
        "entri '(Romanized)' (mode latin, sama dgn vi).",
        "BENCH: lihat angka di bawah setelah run_all (diisi otomatis).",
    ],
    "seeds": [
        "Siti Nurhaliza Bukan Cinta Biasa",
        "Siti Nurhaliza Anta Permana",
        "Bunkface Situasi",
        "Bunkface Revolusi",
        "M. Nasir Suatu Masa",
        "M. Nasir Satu Hari Di Hari Raya",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
