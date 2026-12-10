"""Benchmark: backend romanisasi BARU (tools) vs pipeline sekarang (anyascii),
diukur terhadap romanisasi MANUSIA per bahasa.

    python bench_tool.py [hi ko ru th ar]

Tersimpan ke hasil/bench.json + tabel stdout.
"""
from __future__ import annotations

import importlib
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import common  # noqa: E402

HASIL = Path(__file__).resolve().parent / "hasil"


# ------------------------------------------------------- backend tools ----
def _per_baris(teks: str, fungsi) -> str:
    """Terapkan fungsi per baris; baris tanpa aksara target dibiarkan."""
    return "\n".join(fungsi(l) for l in teks.splitlines())


def tool_hi(teks: str) -> str:
    """Hindi/Punjabi -> IAST (aksharamukha): Devanagari & Gurmukhi."""
    from aksharamukha.transliterate import convert_default

    def f(l):
        if any("ऀ" <= c <= "ॿ" for c in l):
            return convert_default("Devanagari", "IAST", l)
        if any("਀" <= c <= "੿" for c in l):
            return convert_default("Gurmukhi", "IAST", l)
        return l
    return _per_baris(teks, f)


def tool_ar(teks: str) -> str:
    """Arab -> ISO233 (aksharamukha)."""
    from aksharamukha.transliterate import convert_default

    def f(l):
        return convert_default("Arabic", "ISO233", l) if any(
            "؀" <= c <= "ۿ" for c in l) else l
    return _per_baris(teks, f)


def tool_ko(teks: str) -> str:
    """Korea -> Revised Romanization (korean-romanizer)."""
    from korean_romanizer.romanizer import Romanizer

    def f(l):
        if any("가" <= c <= "힯" for c in l):
            return Romanizer(l).romanize()
        return l
    return _per_baris(teks, f)


def tool_th(teks: str) -> str:
    """Thailand -> RTGS per KATA (pythainlp tokenize + royin) + buang
    sisa tanda nada. Spasi antar kata = gaya manusia."""
    import unicodedata
    from pythainlp.tokenize import word_tokenize
    from pythainlp.transliterate import romanize

    def bersih(s: str) -> str:
        s = unicodedata.normalize("NFD", s)
        return "".join(c for c in s if not unicodedata.combining(c))

    def f(l):
        if any("฀" <= c <= "๿" for c in l):
            kata = word_tokenize(l)
            return bersih(" ".join(romanize(k) for k in kata if k.strip()))
        return l
    return _per_baris(teks, f)


def tool_ru(teks: str) -> str:
    """Rusia -> gaya ISO9/GOST (transliterate, reversed) — sama dgn gaya manusia."""
    from transliterate import translit

    def f(l):
        if any("Ѐ" <= c <= "ӿ" for c in l):
            try:
                return translit(l, language_code="ru", reversed=True)
            except Exception:
                return l
        return l
    return _per_baris(teks, f)


def tool_ar_kasual(teks: str) -> str:
    """Kandidat AR2: anyascii + rapikan gaya kasual manusia.
    Hipotesis dari diff: manusia nulis "el/ana/wel/la" (dialek Latin polos),
    ISO233 kita nulis "ʾl/ʾn/wʾ" berdiakritik -> recall rendah0.275.
    Aturan: (1) buang modifier huruf ʾ ˈ ʿ, (2) buang diakritik panjang
    (āīūēō), (3) kata "al"->"el" umum gaya manusia, (4) spasi per kata."""
    from anyascii import anyascii as _a
    import re as _r

    def f(l):
        if not any("؀" <= c <= "ۿ" for c in l):
            return l
        out = _a(l)
        out = _r.sub("[ʾʻʼ'ˈʿ]", "", out)
        out = _r.sub("[āīūēōĀĪŪĒŌ]", lambda m: m.group(0).lower(), out)
        out = _r.sub(r"\bal-", "el-", out, flags=_r.I)
        out = _r.sub(r"\s{2,}", " ", out)
        return out.strip()
    return _per_baris(teks, f)


def tool_my(teks: str) -> str:
    """Birma -> Latin per suku (kamus+tata suku tulis-sendiri, romanisasi.py)."""
    from romanisasi import _my_to_roman

    def f(l):
        return _my_to_roman(l) if any("\u1000" <= c <= "\u109F" for c in l) else l
    return _per_baris(teks, f)


def tool_lo(teks: str) -> str:
    """Lao -> Thai (peta huruf) + pythainlp RTGS per kata (romanisasi.py)."""
    from romanisasi import _lo_to_roman

    def f(l):
        return _lo_to_roman(l) if any("\u0e80" <= c <= "\u0eff" for c in l) else l
    return _per_baris(teks, f)


def tool_km(teks: str) -> str:
    """Khmer -> Latin: anyascii (satu-satunya backend terpasang; ISC)."""
    from anyascii import anyascii as _a

    def f(l):
        return _a(l) if any("\u1780" <= c <= "\u17ff" for c in l) else l
    return _per_baris(teks, f)


BACKEND = {"hi": tool_hi, "ar": tool_ar, "ko": tool_ko,
           "th": tool_th, "ru": tool_ru,
           "ar_kasual": tool_ar_kasual,
           "my": tool_my, "lo": tool_lo, "km": tool_km}


def main() -> int:
    pilih = sys.argv[1:] or ["hi", "ko", "ru", "th", "ar"]
    laporan = []
    for kode in pilih:
        print(f"\n=== {kode} ===")
        mod = importlib.import_module(kode)
        bahasa = mod.BAHASA
        tool = BACKEND.get(kode)
        if tool is None:
            print("  (tanpa backend tool)")
            continue
        baris_hasil = []
        for q in bahasa.get("seeds", []):
            try:
                rom, asli = common.cari_entri(q)
            except Exception as e:
                print(f"  {q[:40]} -> pencarian gagal: {e}")
                continue
            t_man = common.lirik_dari(rom)
            t_asli = common.lirik_dari(asli)
            if not t_man or not t_asli:
                print(f"  {q[:40]} -> pasangan tidak lengkap (lewati)")
                continue
            d_lama = common.diff_lokal_vs_manusia(t_asli, t_man)     # anyascii/pipeline
            lokal_tool = tool(t_asli)
            A = common.kata(t_man)
            M = common.kata(lokal_tool)
            sa, sm = set(A), set(M)
            rec_t = len(sa & sm) / max(1, len(sa))
            pre_t = len(sa & sm) / max(1, len(sm))
            baris_hasil.append({
                "lagu": (t_man.splitlines() or ["?"])[0][:50],
                "recall_pipeline": d_lama["recall"],
                "recall_tool": round(rec_t, 3),
                "precision_tool": round(pre_t, 3),
                "delta": round(rec_t - d_lama["recall"], 3),
            })
            print(f"  {baris_hasil[-1]['lagu'][:46]:46} "
                  f"pipeline={d_lama['recall']:.3f} tool={rec_t:.3f} "
                  f"delta={rec_t - d_lama['recall']:+.3f}")
        if baris_hasil:
            n = len(baris_hasil)
            laporan.append({
                "kode": kode,
                "jumlah": n,
                "recall_pipeline": round(sum(b["recall_pipeline"] for b in baris_hasil) / n, 3),
                "recall_tool": round(sum(b["recall_tool"] for b in baris_hasil) / n, 3),
                "delta_rata2": round(sum(b["delta"] for b in baris_hasil) / n, 3),
                "detail": baris_hasil,
            })
        else:
            laporan.append({"kode": kode, "jumlah": 0,
                            "catatan": "tidak ada pasangan asli+manusia (Genius)"})

    HASIL.mkdir(exist_ok=True)
    (HASIL / "bench.json").write_text(
        json.dumps({"backend": list(BACKEND), "hasil": laporan},
                   ensure_ascii=False, indent=2), encoding="utf-8")

    print("\n" + "=" * 74)
    print(f"{'kode':5} {'lagu':5} {'recall pipeline':>16} {'recall tool':>12} {'delta':>8}")
    for h in laporan:
        if h.get("jumlah"):
            print(f"{h['kode']:5} {h['jumlah']:5} {h['recall_pipeline']:16.3f} "
                  f"{h['recall_tool']:12.3f} {h['delta_rata2']:+8.3f}")
        else:
            print(f"{h['kode']:5} {0:5} {'-':>16} {'-':>12} {'-':>8}  ({h.get('catatan','')})")
    print(f"\n-> {HASIL / 'bench.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
