"""Arab (Abjad Arab) — pipeline: anyascii (transliterasi kasar, bukan
transkripsi fonetik Arab). Musik pop Arab sangat populer."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ar",
    "nama": "Arab",
    "aksara": "Abjad Arab",
    "catatan": "TERPASANG: aksharamukha ISO233 — menang kecil0.275 -> 0.285",
    "pelajaran": [
        "2026-12-07: bench recall0.275/prec0.280 (6 lagu) — TERTERENDAH: transliterasi ISO233 vs gaya lirik berbeda jauh (el×44, ana×21 sering hilang); LLM poles AKTIF lolos guardrail — poles membantu tapi tak menaikkan recall",
    ],
    "seeds": [
        # --- seed LAMA (tidak punya entri romanisasi, tetap sebagai kontrol) ---
        "عمرو دياب معاك",
        "ماهر زين إن شاء الله",
        # --- seed BARU: judul yang TERBUKTI punya '(Romanized)' di Genius ---
        "Hussain Al Jassmi بشرة خير",
        "Nancy Ajram بدنا نولع الجو",
        "Nancy Ajram في حاجات",
        "TUL8TE حبيبي ليه",
        "Mohamed Habib Fidaka Qalbi Ya Rasool Allah",
        "Olexesh Mohamed Ramadan Pow Pow Pow",
        "Leh Benkhaby ومش بنقول",
        "Mohamed Habib Qalbi Fil Medina",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
