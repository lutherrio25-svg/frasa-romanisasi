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
    "pelajaran": [
        "2026-12-07 mode latin: bench recall0.717/prec0.833 (7 lagu) — hilang: na×24, y×14 (akhiran kata tak ikut di-strip); LLM poles DITOLAK guardrail (166→144)",
    ],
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
