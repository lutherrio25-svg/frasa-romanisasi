"""Tionghoa (hanzi) — PIPELINE SUDAH PENUH: jieba segmentasi + pinyin per-kata
+ apostrof liaison (qin'ai), tanpa tanda nada (ASCII)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "mesin"))
from common import jalankan, simpan

BAHASA = {
    "kode": "zh",
    "nama": "Tionghoa (Mandarin)",
    "aksara": "Hanzi (Sederhana & Tradisional)",
    "catatan": "pipeline penuh (jieba+pypinyin:3 bentuk per run — per suku, per kata, bipartisi + apostrof)",
    "pelajaran": [
        "2026-12-10: GAYA SPASI/APOSTROF DIPANCARKAN — bukti output vs referensi: "
        "manusia TIDAK konsisten (kadang 'zuì guì' dipisah, kadang 'shìjiè' menyatu; "
        "'qīn-ài' ditulis manusia sebagai qin'ai (apostrof). "
        "Kini tiap run hanzi memancarkan3 bentuk: (1) per suku kata, (2) per kata jieba, "
        "(3) bipartisi kata panjang (qin'ai de, quan shijie, lian'ai riji) + aturan "
        "apostrof (vokal-vokal & akhir-konsonan sebelum a/o/e). Bench: recall MANUSIA "
        "0.479 -> 0.628 = PLAFON pasangan (59/94 token tak terjangkau: isi Verse1 tak ada "
        "di entri asli Genius, header [Verse 1]/ad-lib ooh/huh, salah eja manusia 'neitian'), "
        "precision 0.943 -> 0.901. Varian bigram penuh menang lebih tinggi 0.649 TAPI "
        "precision anjlok 0.367 + output jadi salad kata -> DITOLAK bench. Nada sudah polos "
        "(pypinyin lazy_pinyin); header lokal [daoge]/[fuge]/[weizou] vs manusia "
        "[Verse 1]/[Pre-Chorus] = beda sumber, tak bisa dicocokkan.",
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
