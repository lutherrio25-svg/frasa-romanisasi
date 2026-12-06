"""Vietnam (Quốc ngữ, Latin berdiakritik) — pipeline: anyascii membuang
diakritik. Diukur apakah hasilnya sesuai penulisan manusia (tanpa diakritik)."""
from common import jalankan, simpan

BAHASA = {
    "kode": "vi",
    "nama": "Vietnam",
    "aksara": "Latin (Quốc ngữ, berdiakritik)",
    "mode": "latin",
    "catatan": "alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik",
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
