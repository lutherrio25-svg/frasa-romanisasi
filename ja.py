"""Jepang (kana/kanji) — PIPELINE SUDAH PENUH: fugashi+Unidic POS, aturan
Hepburn (wa/wo/e), sokuon, suffix, kapital awal baris. File ini = baseline
pengukur seberapa dekat kita ke romanisasi manusia."""
from common import jalankan, simpan

BAHASA = {
    "kode": "ja",
    "nama": "Jepang",
    "aksara": "Hiragana/Katakana/Kanji",
    "catatan": "pipeline penuh (fugashi+POS+Hepburn) — patokan kualitas tertinggi",
    "seeds": [
        "優里 ドライフラワー",
        "Official髭男dism ホワイトノイズ",
        "YOASOBI アイドル",
        "THE BEAT GARDEN エスコート",
        "忘れらんねえよ なんもねえ",
        "ヨルシカ ただしかたがない",
        "米津玄師 Lemon",
        "あいみょん マリーゴールド",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
