"""Tetum (Timor-Leste, alfabet Latin) — pass-through tanpa diakritik, ukur seperti vi.

Sumber seed 2026-12-10: pencarian 'Tetun' di Genius -> Endure Crew
(lirik TETUM asli: "Hamosu ho maneira", "Ha'u lakon ona iha mundu",
"Ran fakar ba nasaun" — bukan Inggris/Portugis).
"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "tet",
    "nama": "Tetum (Timor-Leste)",
    "aksara": "Latin (Tetum)",
    "mode": "latin",
    "catatan": "alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through "
               "pipeline (anyascii) vs teks asli",
    "pelajaran": [
        "2026-12-10 ketersediaan data: TERBATAS — satu artis dengan lirik "
        "Tetum asli di Genius (Endure Crew). Seed lama 'Tetum song'/'Ego "
        "Lemos'/'Aloisio da Costa' TIDAK menghasilkan lirik Tetum (hasil = "
        "lagu lain) -> dibuang, bukan dipaksa.",
        "2026-12-10 sisa risiko: recall pass-through dihitung utk bahasa "
        "Tetum; kalau Genius menambah artis Tetum, tambah seed di sini.",
        "BENCH: lihat angka di bawah setelah run_all (diisi otomatis).",
    ],
    "seeds": [
        "Endure Crew Povu Nia Lian",
        "Endure Crew Anju Lian Laek",
        "Endure Crew 12 de Novembro",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
