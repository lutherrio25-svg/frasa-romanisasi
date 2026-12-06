"""Hindi/Devanagari — pipeline: anyascii (bukan IAST/ITRANS baku).
Musik Bollywood + Punjabi modern sangat populer."""
from common import jalankan, simpan

BAHASA = {
    "kode": "hi",
    "nama": "Hindi (Devanagari)",
    "aksara": "Devanagari",
    "catatan": "anyascii (IAST DITOLAK benchmark:0.266 -> 0.207 kalah)",
    "seeds": [
        "Arijit Singh तुम ही हो",
        "AP Dhillon Excuses",
        "Diljit Dosanjh Do You Know",
        "Neha Kakkar Karvaan",
        "Shreya Ghoshal Deewani Mastani",
        "Sidhu Moose Wala So High",
        "Arijit Singh Kesariya",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
