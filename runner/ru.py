"""Rusia (Cyrillic) — pipeline: anyascii (transliterasi Unicode, bukan
transkripsi fonetik Rusia baku). Diukur seberapa dekat ke gaya manusia."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "ru",
    "nama": "Rusia",
    "aksara": "Cyrillic",
    "catatan": "TERPASANG: transliterate ISO9/GOST — menang benchmark0.764 -> 0.851",
    "pelajaran": [
        "2026-12-07: bench recall0.851/prec0.590 (2 lagu) — recall tinggi tapi precision rendah: kata latin serap (pet, chorus) tak ada padanan Cyrillic; LLM poles AKTIF lolos guardrail",
    ],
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
