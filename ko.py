"""Korea (Hangul) — pipeline: anyascii (TANPA aturan khusus RR/KP).
Diharapkan recall rendah -> bukti perlu aturan Hangul→Romaji sendiri."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ko",
    "nama": "Korea",
    "aksara": "Hangul",
    "catatan": "TERPASANG: korean-romanizer (RR) — menang benchmark0.695 -> 0.730",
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
