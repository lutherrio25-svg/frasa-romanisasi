"""Thailand — pipeline: anyascii (bukan Romanisasi RTGS/RTA baku)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "th",
    "nama": "Thailand",
    "aksara": "Thai",
    "catatan": "TERPASANG: pythainlp RTGS PER KATA — menang besar0.119 -> 0.557",
    "pelajaran": [
        "2026-12-07: bench recall0.551/prec0.559 (7 lagu) — RTGS per-kata sudah naik dari0.119; hilang: ter×23, plao×20; LLM lewati (seed gabung gagal — wajib pisah artist/judul; perlu curiga variant lirik Inggris dari bini)",
        "2026-12-07: salah-lagunya DIPERBAIKI di song-id — lirik Inggris 'Free Fall' (bini) dan judul 'ไม่ยัก' Keng Tachaya "
        "kini DITOLAK gerbang skrip + relevansi + lantai ketat0.75 (query murni-Thai tanpa kata artis). Seed kontrol lama "
        "memang tak terindeks di sumber mana pun (LRCLIB0 hasil) -> hasil jujur 'tidak ditemukan' lebih baik dari lagu salah.",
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
