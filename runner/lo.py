"""Lao (aksara Lao, mirip Thai) — lirik asli ada, romanisasi manusia nihil.

Temuan 2026-12-10 (probe cari_entri):
  - lirik Lao asli ADA (Lil Thop 'College love', Thinla 'Water')
  - 'Lao (Romanized)' di Genius = Jepang/Korea (bukan Lao) -> TIDAK ada
    pasangan manusia -> ref = lokal-otomatis (coverage, bukan akurasi)
Backend: Lao->Thai (peta huruf, ditulis sendiri) + pythainlp RTGS per kata
(pythainlp sudah terpasang, lisensi Apache-2.0) — uji kata rujukan menang
25/31 vs anyascii13/31.
"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "lo",
    "nama": "Lao",
    "aksara": "Lao",
    "catatan": "aksara Lao — BENCH MENUNGGU DATA: belum ada entri "
               "'(Romanized)' utk Lao; backend: Lao->Thai + pythainlp RTGS",
    "pelajaran": [
        "2026-12-10 ketersediaan data: TIDAK ADA pasangan romanisasi manusia "
        "Lao di Genius; lirik asli terbatas (Lil Thop, Thinla). Angka = ref "
        "lokal-otomatis (coverage), bukan akurasi.",
        "2026-12-10 uji kata rujukan (31 kata frasa, mis. ສະບາຍດີ->sabaidi, "
        "ຂອບໃຈ->khopchai): peta Lao->Thai + pythainlp menang25/31 vs "
        "anyascii13/31. BUKAN bench Genius — jujur disebut uji rujukan.",
        "2026-12-10 aturan peta: ຊ->ส (bunyi /s/), ົ (mai kon) dibuang "
        "(ເຈົ້າ->เจ้า), tanda nada Thai ikut dipetakan; sisa aksara Lao "
        "tak terpetakan -> jatuh ke anyascii.",
        "2026-12-10 bench_tool lo: seed 'Thinla Water' DIBUANG — pasangan "
        "roman salah (korelasi 'Water' -> lagu Keith Ape, delta0.000); "
        "sisa seed tak punya entri roman -> jumlah lagu0 di bench "
        "(bukan angka 0.000 karangan).",
        "BENCH MENUNGGU DATA: begitu ada entri '(Romanized)' Lao, jalankan "
        "run_all lo + bench_tool utk angka akurasi sebenarnya.",
    ],
    "seeds": [
        "Lil Thop College love",
        "Lil Roxz Doja",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
