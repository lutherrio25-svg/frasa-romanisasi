"""Thailand — pipeline: anyascii (bukan Romanisasi RTGS/RTA baku)."""
from common import jalankan, simpan

BAHASA = {
    "kode": "th",
    "nama": "Thailand",
    "aksara": "Thai",
    "catatan": "TERPASANG: pythainlp RTGS PER KATA — menang besar0.119 -> 0.557",
    "seeds": [
        # --- seed LAMA (tidak punya entri romanisasi, tetap sebagai kontrol) ---
        "Slot Machine ยังไงก็ไม่หาย",
        "Palmy อยู่ตรงนี้",
        # --- seed BARU: judul yang TERBUKTI punya '(Romanized)' di Genius ---
        "Three Man Down เพลงรัก",
        "SPRITE x GUYGEEGEE ทน",
        "Jeff Satur ซ่อน(ไม)หา",
        "LYKN ทัก",
        "Gemini Norawit เพลงรัก",
        "Fourth Nattawat ก้อนหินกับดวงดาว",
        "Third เตือนแล้วนะ",
        "Kinkaworn ซ้อมมีแฟน",
        "FORTH เทคะแนน",
        "Daou Pittaya รักไม่รู้ประสา",
        "PtrpStudio ชอบเธออะ",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
