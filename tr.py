"""Turki — populer di Indonesia lewat serial/dizi (Kiraliq Ask, Yargı, dst).
Alfabet Latin TAPI berdiakritik (ş ğ ı ö ü ç) — pipeline: anyascii membuang
diakritik (setara studi Vietnam)."""
from common import jalankan, simpan

BAHASA = {
    "kode": "tr",
    "nama": "Turki",
    "aksara": "Latin (berdiakritik: ş ğ ı ö ü ç)",
    "mode": "latin",
    "catatan": "alfabet Latin — tak ada entri '(Romanized)'; ukur pass-through tanpa diakritik",
    "seeds": [
        "Tarkan Şımarık",
        "Tarkan Simarik",
        "Hadise Düm Tek Tek",
        "Sezen Aksu Gülümse",
        "Ezhel Felaket",
        "Manga Beni Beni",
        "Sertab Erener Aşk Ölmez",
        "Mor ve Ötesi Dünyanın Sonuna Doğmuşum",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
