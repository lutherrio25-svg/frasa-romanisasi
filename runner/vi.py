"""Vietnam (Quốc ngữ, Latin berdiakritik) — pipeline: anyascii membuang
diakritik. Diukur apakah hasilnya sesuai penulisan manusia (tanpa diakritik)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "vi",
    "nama": "Vietnam",
    "aksara": "Latin (Quốc ngữ, berdiakritik)",
    "mode": "latin",
    "catatan": "alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik",
    "pelajaran": [
        "2026-12-07 mode latin: bench recall0.954/prec0.954 (5 lagu, pass-through tanpa diakritik) — sisa hilang hanya kata seru (i×37); LLM poles AKTIF lolos guardrail",
    ],
    "seeds": [
        "Sơn Tùng M-TP Chạy Ngay Đi",
        "Sơn Tùng M-TP Lạc Trôi",
        "Đen Vâu Đom Đóm",
        "Bích Phương Đi Đu Đèn",
        "Hà Anh Tuấn Chỉ Còn Ký Ức",
        "Mỹ Linh Tóc Nâu",
        "Binz Get Out",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
