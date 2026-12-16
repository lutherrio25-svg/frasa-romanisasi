# -*- coding: utf-8 -*-
"""Pembaca verdict pengetahuan bahasa -> pasangan (kata, arti).

Sumber kata: hasil/review-pengetahuan/<kode>.txt [dump kandidat top-frekuensi,
urut rank inventaris 05 naik (rank kecil = sering) lalu urut file].
Sumber arti : hasil/review-pengetahuan/verdicts.json {kode: {indeks: arti}}.
Indeks = nomor baris di dump; arti = padanan Indonesia hasil VERIFIKASI
pengetahuan bahasa (makna tunggal, ragu tidak dicatat).
"""
import io, json, os, re

OUT = os.path.dirname(os.path.abspath(__file__))


def muat_verdict():
    with io.open(os.path.join(OUT, "verdicts.json"), encoding="utf-8") as fh:
        return json.load(fh)


def pasangan(kode, verdict=None):
    """[(kata, arti), ...] sesuai urut dump; indeks tanpa baris = lewati."""
    v = verdict if verdict is not None else muat_verdict()
    d = v.get(kode, {})
    out, dipakai = [], set()
    path = os.path.join(OUT, "%s.txt" % kode)
    for ln in io.open(path, encoding="utf-8"):
        m = re.match(r"\s*(\d+)\. (.+?) \| rank=", ln)
        if not m:
            continue
        idx, kata = m.group(1), m.group(2).strip()
        if idx in d and idx not in dipakai:
            dipakai.add(idx)
            out.append((kata, d[idx]))
    hilang = sorted(set(d) - dipakai, key=int)
    return out, hilang


if __name__ == "__main__":
    v = muat_verdict()
    for kode in sorted(v):
        p, h = pasangan(kode, v)
        print("%s: %d pasangan, %d indeks hilang %s" % (kode, len(p), len(h), h))
        for w, a in p[:3]:
            print("   ", w, "->", a)
