"""Thailand — pipeline: anyascii (bukan Romanisasi RTGS/RTA baku)."""
from common import jalankan, simpan

BAHASA = {
    "kode": "th",
    "nama": "Thailand",
    "aksara": "Thai",
    "catatan": "pipeline: anyascii (bukan RTGS baku)",
    "seeds": [
        "Slot Machine ยังไงก็ไม่หาย",
        "Three Man Down ไม่มีใครรู้",
        "Tilly Birds ไม่รู้ตอนนี้",
        "MEYOU เจ็บแทนเขาได้ไหม",
        "Bowky อยู่ตรงนี้",
        "BNK48 Koisuru Fortune Cookie",
        "Palmy อยู่ตรงนี้",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
