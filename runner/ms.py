"""Melayu (alfabet Latin) — pass-through tanpa diakritik, ukur seperti tl/vi."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "ms",
    "nama": "Melayu (Malaysia/Brunei)",
    "aksara": "Latin (Rumi)",
    "mode": "latin",
    "catatan": "alfabet Latin Rumi — pass-through utuh (identitas); teks Jawi "
               "jarang di lirik populer, tak diromanisasi",
    "pelajaran": [
        "2026-12-12 dibuat kembali: runner ms sempat dihapus 2026-12-11 sebagai "
        "'Latin polos' padahal tl/vi (juga Latin) tetap punya runner — kini "
        "konsisten: semua 12 bahasa lingkup punya runner.",
        "BENCH: lihat angka di bawah setelah run_all (diisi otomatis).",
    ],
    "seeds": [
        "Siti Nurhaliza Cintaku",
        "Awie Aku Bukan Untukmu",
        "Exists Jesnita",
        "Hujan Aku Skrang",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
