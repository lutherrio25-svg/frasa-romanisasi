"""Hindi/Devanagari — pipeline: anyascii (bukan IAST/ITRANS baku).
Musik Bollywood + Punjabi modern sangat populer."""
from common import jalankan, simpan

BAHASA = {
    "kode": "hi",
    "nama": "Hindi (Devanagari)",
    "aksara": "Devanagari",
    "catatan": "anyascii (IAST DITOLAK benchmark:0.266 -> 0.207 kalah)",
    "pelajaran": [
        "2026-12-07: bench recall0.266/prec0.332 (2 lagu) — IAST sudah DITOLAK benchmark; anyascii dipakai (ishq×27 hilang = gaya lirik vs IAST); LLM poles DITOLAK guardrail (325→228)",
    ],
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
