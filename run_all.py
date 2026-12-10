"""Jalankan SEMUA bahasa (1 file per bahasa) -> hasil/*.json + ringkasan.

    python run_all.py [ja zh ko ...]     # kosong = semua
"""
from __future__ import annotations

import importlib
import json
import sys
import time
from pathlib import Path

BAHASA_SEMUA = ["ja", "zh", "ko", "ru", "ar", "hi", "th", "vi", "tr",
                "my", "km", "lo", "ms", "tl", "tet"]
HASIL_DIR = Path(__file__).resolve().parent / "hasil"


def main() -> int:
    pilih = sys.argv[1:] or BAHASA_SEMUA
    semua = []
    t0 = time.time()
    for kode in pilih:
        print(f"\n=== {kode.upper()} ===")
        try:
            mod = importlib.import_module(kode)
            h = mod.jalankan(mod.BAHASA)
            mod.simpan(h)
            semua.append(h)
        except Exception as e:
            print(f"  GAGAL: {type(e).__name__}: {e}")
            semua.append({"kode": kode, "gagal": f"{type(e).__name__}: {e}"[:200]})

    # ringkasan gabungan
    baris = []
    for h in semua:
        ag = h.get("agregat") or {}
        baris.append({
            "kode": h.get("kode"),
            "nama": h.get("nama"),
            "aksara": h.get("aksara", ""),
            "catatan": h.get("catatan", ""),
            "lagu": ag.get("jumlah_lagu", 0),
            "ref_manusia": ag.get("jumlah_ref_manusia"),
            "ref_lokal": ag.get("jumlah_ref_lokal_otomatis"),
            "lewati": ag.get("jumlah_lewati", 0),
            "recall": ag.get("recall_rata2"),
            "recall_manusia": ag.get("recall_manusia_rata2"),
            "precision": ag.get("precision_rata2"),
            "top_hilang": (ag.get("kata_hilang_paling_sering") or [])[:8],
        })
    ringkasan = {
        "waktu": time.strftime("%Y-%m-%d %H:%M:%S"),
        "durasi_detik": round(time.time() - t0, 1),
        "bahasa": baris,
    }
    HASIL_DIR.mkdir(exist_ok=True)
    (HASIL_DIR / "ringkasan.json").write_text(
        json.dumps(ringkasan, ensure_ascii=False, indent=2), encoding="utf-8")

    # tabel markdown
    md = ["# Hasil Belajar Frasa — romanisasi lokal vs manusia",
          "", f"Waktu: {ringkasan['waktu']} · durasi {ringkasan['durasi_detik']} dtk", "",
          "| Kode | Bahasa | Aksara | Lagu | Ref M/L | Recall (campur) | Recall MANUSIA | Precision | Catatan pipeline |",
          "|---|---|---|---|---|---|---|---|---|"]
    for b in sorted(baris, key=lambda x: -(x["recall"] or 0)):
        md.append(f"| {b['kode']} | {b['nama']} | {b['aksara']} | {b['lagu']} | "
                  f"{b['ref_manusia'] if b['ref_manusia'] is not None else '-'}/"
                  f"{b['ref_lokal'] if b['ref_lokal'] is not None else '-'} | "
                  f"{b['recall'] if b['recall'] is not None else '-'} | "
                  f"{b['recall_manusia'] if b['recall_manusia'] is not None else '-'} | "
                  f"{b['precision'] if b['precision'] is not None else '-'} | {b['catatan']} |")
    md += ["", "## Kata paling sering hilang (kandidat aturan berikutnya)", ""]
    for b in baris:
        if b["top_hilang"]:
            md.append(f"- **{b['nama']}**: " +
                      ", ".join(f"`{w}`×{n}" for w, n in b["top_hilang"]))
    (HASIL_DIR / "ringkasan.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print("\n" + "=" * 70)
    print("\n".join(md[:6 + len(baris)]))
    print(f"\n-> {HASIL_DIR / 'ringkasan.json'}")
    print(f"-> {HASIL_DIR / 'ringkasan.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
