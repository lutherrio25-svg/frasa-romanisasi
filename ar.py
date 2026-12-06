"""Arab (Abjad Arab) — pipeline: anyascii (transliterasi kasar, bukan
transkripsi fonetik Arab). Musik pop Arab sangat populer."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ar",
    "nama": "Arab",
    "aksara": "Abjad Arab",
    "catatan": "pipeline: anyascii (bukan ALA-LC/ISO fonetik baku)",
    "seeds": [
        "عمرو دياب معاك",
        "نانسي عجرم يا طبطبة",
        "ماهر زين إن شاء الله",
        "سعد المجرد غرامة",
        "حسين الجسمي يا طيبة",
        "أحمد عدوية مات القلب",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
