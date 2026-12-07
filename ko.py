"""Korea (Hangul) — pipeline: anyascii (TANPA aturan khusus RR/KP).
Diharapkan recall rendah -> bukti perlu aturan Hangul→Romaji sendiri."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ko",
    "nama": "Korea",
    "aksara": "Hangul",
    "catatan": "TERPASANG: korean-romanizer (RR) — menang benchmark0.695 -> 0.730",
    "pelajaran": [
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
