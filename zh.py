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
        "2026-12-07: probe6 judul populer tambahan (林俊杰/陳奕迅/王力宏/張學友/周杰倫晴天/鄧紫棋) -> SEMUA0 entri "
        "'(Romanized)' — batas STRUKTURAL: Genius hanya romanisasi lagu K-pop/J-pop. Bench zh tidak bisa ditambah via "
        "seed; alternatif ukur = referensi pinyin resmi (di luar jalur keyless), jadi1 lagu = apa adanya.",
        "2026-12-08: ref OTOMATIS dipasang (generate dari aksara asli via romanisasi lokal) -> zh coverage1 ->7 lagu "
        "(1 manusia +6 lokal-otomatis); recall campur0.926 TAPI recall MANUSIA tetap0.479 — angka akurasi = yang "
        "manusia (lihat README Metrik).",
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
