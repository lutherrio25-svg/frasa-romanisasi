"""Korea (Hangul) — pipeline: anyascii (TANPA aturan khusus RR/KP).
Diharapkan recall rendah -> bukti perlu aturan Hangul→Romaji sendiri."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "ko",
    "nama": "Korea",
    "aksara": "Hangul",
    "catatan": "TERPASANG: korean-romanizer (RR) — menang benchmark0.695 -> 0.730",
    "pelajaran": [
        "2026-12-10: PASANGAN BENCH DIPERBAIKI di common.py (murni data, bukan "
        "aturan romanisasi): (a) suffix versi '(Diplo Remix)'/'(Twin Version)'/"
        "'(Fanchant Ver.)' dibuang saat mencocokkan judul roman vs original, "
        "(b) relevansi fallback diukur terhadap judul ROMAN bukan terhadap seed, "
        "(c) pencarian original KEDUA memakai judul roman sendiri, (d) gate entri "
        "roman dengan relevansi <0.25. Dampak: Gangnam Style 0.344 -> 0.953 "
        "(dulu salah ambil lirik REMIX penuh kata Inggris), Cupid 0.453 -> 0.868 "
        "(kembali ke original 'Cupid', bukan 'Twin Version'), recall MANUSIA "
        "0.842 -> 0.944 dan precision 0.825 -> 0.908 (7 lagu,6 ref manusia). "
        "Seed 'BTS Dynamite' kadang menemukan lagu roman lain (variasi Genius) -> "
        "kini diabaikan lewat gate relevansi, bukan jadi pasangan sampah.",
        "2026-12-07: bench recall0.842/prec0.796 (6 lagu) — hilang: oh×12, ah×10, seutail×9 (kata seru tak ada di padanan); LLM poles DITOLAK guardrail (469→204, LLM memangkas bagian berulang/kredit)",
    ],
    "seeds": [
        "BTS Dynamite",
        "BLACKPINK How You Like That",
        "IVE Love Dive",
        "NewJeans Ditto",
        "Stray Kids God's Menu",
        "FIFTY FIFTY Cupid",
        "(G)I-DLE Tomboy",
        "PSY Gangnam Style",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
