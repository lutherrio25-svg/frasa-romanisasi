"""Thailand — pipeline: anyascii (bukan Romanisasi RTGS/RTA baku)."""
from common import jalankan, simpan

BAHASA = {
    "kode": "th",
    "nama": "Thailand",
    "aksara": "Thai",
    "catatan": "TERPASANG: pythainlp RTGS PER KATA — menang besar0.119 -> 0.557",
    "pelajaran": [
        "2026-12-07: bench recall0.551/prec0.559 (7 lagu) — RTGS per-kata sudah naik dari0.119; hilang: ter×23, plao×20; LLM lewati (seed gabung gagal — wajib pisah artist/judul; perlu curiga variant lirik Inggris dari bini)",
    ],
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
