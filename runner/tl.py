"""Filipino/Tagalog (alfabet Latin) — pass-through tanpa diakritik, ukur seperti vi."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "tl",
    "nama": "Filipino (Tagalog)",
    "aksara": "Latin (Tagalog)",
    "mode": "latin",
    "catatan": "alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through "
               "pipeline (anyascii) vs teks asli",
    "pelajaran": [
        "2026-12-10 ketersediaan data: BAIK — Ben&Ben, SB19, Moira Dela Torre, "
        "juan karlos terindeks Genius (campur Inggris/Tagalog, wajar utk "
        "lirik pop Pinoy); mode latin tanpa '(Romanized)'.",
        "2026-12-10 catatan jujur: sebagian lirik pop Pinoy berbahasa Inggris "
        "(mis. Ben&Ben 'Leaves') — recall pass-through jadi terlalu mudah "
        "untuk lagu Inggris; baca angka bersama asli judul.",
        "BENCH: lihat angka di bawah setelah run_all (diisi otomatis).",
    ],
    "seeds": [
        "Ben&Ben Kathang Isip",
        "SB19 GENTO",
        "SB19 MAPA",
        "Moira Dela Torre Tagpuan",
        "juan karlos Buwan",
        "Ben&Ben Leaves",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
