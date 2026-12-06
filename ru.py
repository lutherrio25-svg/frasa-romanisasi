"""Rusia (Cyrillic) — pipeline: anyascii (transliterasi Unicode, bukan
transkripsi fonetik Rusia baku). Diukur seberapa dekat ke gaya manusia."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ru",
    "nama": "Rusia",
    "aksara": "Cyrillic",
    "catatan": "TERPASANG: transliterate ISO9/GOST — menang benchmark0.764 -> 0.851",
    "seeds": [
        "Скриптонит Улица36",
        "Zivert Life",
        "Мот Я не буду",
        "Баста Сансара",
        "Время и Стекло Наше Лето",
        "Egor Kreed Зачем",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
