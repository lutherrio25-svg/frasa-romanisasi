"""Tionghoa (hanzi) — PIPELINE SUDAH PENUH: jieba segmentasi + pinyin per-kata
+ apostrof liaison (qin'ai), tanpa tanda nada (ASCII)."""
from common import jalankan, simpan

BAHASA = {
    "kode": "zh",
    "nama": "Tionghoa (Mandarin)",
    "aksara": "Hanzi (Sederhana & Tradisional)",
    "catatan": "pipeline penuh (jieba+pypinyin per-kata + apostrof)",
    "pelajaran": [
        "2026-12-07: bench recall0.479/prec0.714 (hanya1 lagu,6 lewati — pasangan Genius langka) — hilang: qin'ai×4; LLM poles AKTIF lolos guardrail (panjang identik) — berguna untuk spasi/apostrof pinyin",
    ],
    "seeds": [
        "周杰倫 告白氣球",
        "周杰倫 晴天",
        "周杰倫 七里香",
        "鄧紫棋 光年之外",
        "李榮浩 年少有為",
        "五月天 突然好想你",
        "S.H.E 我愛你",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
