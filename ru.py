"""Rusia (Cyrillic) — pipeline: anyascii (transliterasi Unicode, bukan
transkripsi fonetik Rusia baku). Diukur seberapa dekat ke gaya manusia."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ru",
    "nama": "Rusia",
    "aksara": "Cyrillic",
    "catatan": "pipeline: anyascii (bukan GOST/ISO9 fonetik baku)",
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
