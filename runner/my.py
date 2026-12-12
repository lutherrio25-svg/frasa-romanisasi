"""Myanmar/Burma (aksara Myanmar) — pasangan romanisasi manusia LANGKA di Genius.

Temuan 2026-12-10 (probe cari_entri):
  -2 lagu TERBUKTI punya entri '(Romanized)' manusia:
      'Wine Su Khine Thein - A Lwan Tay Pann Chi (Romanized)'
      'Idiots - D Lo Pal (Romanized)'
  - lainnya hanya lirik aksara asli -> ref = lokal-otomatis (bukan akurasi)
  - TIDAK ada seed yang menghasilkan lagu salah (fallback >=0.75/kata-judul)
"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "my",
    "nama": "Myanmar (Birma)",
    "aksara": "Myanmar",
    "catatan": "aksara Myanmar — pasangan romanisasi manusia LANGKA (2 dari "
               "seed); backend: kamus tulis-sendiri (bukti menang bench) "
               "atau anyascii",
    "pelajaran": [
        "2026-12-10 ketersediaan data: hanya2 seed dgn romanisasi MANUSIA "
        "(A Lwan Tay Pann Chi, D Lo Pal) — sisanya ref lokal-otomatis "
        "(coverage, BUKAN akurasi). Judul Genius sering membawa romanisasi "
        "dalam kurung -> sumber rujukan masa depan (29 pasang judul terkumpul).",
        "2026-12-10 hambatan struktural: aksara Myanmar TANPA spasi antar "
        "kata -> romanisasi per-karakter menghasilkan token panjang yang tak "
        "pernah match dgn manusia; pemisah batas suku wajib.",
        "2026-12-10 bench_tool my (2 lagu pasangan manusia): pipeline "
        "anyascii recall0.040 -> backend tulis-sendiri per suku0.161 "
        "(delta +0.121); rujukan judul (29 pasang) anyascii0.000 -> 0.072. "
        "MENANG -> DIPASANG di romanisasi._aksara_ke_roman.",
        "2026-12-10 catatan jujur: recall absolut masih rendah karena gaya "
        "romanisasi manusia longgar (mis. 'ta-kal-so-yin', 'D Lo Pal') dan "
        "aksara Myanmar tanpa segmentasi kata;4 seed lain tanpa entri "
        "roman -> ref lokal-otomatis (coverage).",
    ],
    "seeds": [
        # pasangan manusia (roman + asli)
        "Wine Su Khine Thein A Lwan Tay Pann Chi",
        "Idiots D Lo Pal",
        # lirik aksara asli saja (ref lokal-otomatis / coverage)
        "Bigg-Y of Ontrack Moe Koung Kin Aein Met",
        "Lay Phyu Than Yaw Zin",
        "Eternal Gosh Thel Moe",
        "Lay Phyu Kha Yii Asung Htih",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
