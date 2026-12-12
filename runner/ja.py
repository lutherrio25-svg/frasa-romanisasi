"""Jepang (kana/kanji) — PIPELINE SUDAH PENUH: fugashi+Unidic POS, aturan
Hepburn (wa/wo/e), sokuon, suffix, kapital awal baris. File ini = baseline
pengukur seberapa dekat kita ke romanisasi manusia.

PELAJARAN (2026-12-07): bacaan KAMUS ≠ bacaan LAGU. Unidic menandai
明日 -> アス (bacaan baku), padahal lagu menyanyikan "Ashita" — akibatnya
baris chorus keluar "Asu chikyuu…" padahal baris judul "Ashita chikyuu…"
(konsistensi kata sama hilang). Solusi di produksi: dict _BACAAN_LIRIK di
song-id/lirik.py (bacaan lagu menang atas default kamus, cabang _ja_to_roman
setelah override 私->watashi). Bench ini otomatis ikut: common.py memasukkan
song-id ke sys.path sehingga memakai kode produksi yang sama.
Tambah entri di sini bila ada laporan bacaan salah berikutnya."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "ja",
    "nama": "Jepang",
    "aksara": "Hiragana/Katakana/Kanji",
    "catatan": "pipeline penuh (fugashi+POS+Hepburn) — patokan kualitas tertinggi",
    "pelajaran": [
        "2026-12-07: bench recall0.826/prec0.812 (6 lagu,2 lewati) — hilang teratas kara×8, you×7, demo×4; LLM poles DITOLAK guardrail (kata259→180, LLM memangkas ~30%) — kamus lokal = acuan, poles LLM bukan syarat",
        "bacaan kamus vs lagu: 明日 Unidic=アス tapi lagu=Ashita -> "
        "_BACAAN_LIRIK di song-id/lirik.py (bacaan lagu menang)",
    ],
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
