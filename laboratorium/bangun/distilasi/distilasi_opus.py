# -*- coding: utf-8 -*-
"""distilasi_opus.py — Tahap C: distilasi phrase-table 2-4 gram dari guru OPUS-MT.

Alur per bahasa [tl vi ja th ko zh ru]:
  1. Sumber kalimat: 02-kalimat [kamus/02-kalimat/<bhs>.md, mentah] +
     korpus-paralel [laboratorium/korpus-paralel/<kode>.jsonl + dump-*.jsonl].
  2. Guru OPUS-MT [mesin/guru_opus.py · rantai pivot <src>->en->id, CC-BY-4.0]
     menerjemahkan sampel kalimat -> 'jawaban model guru'.
  3. Ekstraksi frasa 2-4 TOKEN mesin dari pasangan (token sumber, token target)
     [target = jawaban guru + padanan manusia korpus-paralel] dengan alignment
     IBM-1 [EM 5 iterasi]; kunci = _kunci(kode, token) ber-spasi.
  4. Tulis laboratorium/mesin/frasa-<kode>-guru.jsonl {"frasa","padanan","skor"}.
  5. AUTO-ROLLBACK per bahasa: kalimat uji tahanan [hold-out, tak ikut ekstraksi]
     diterjemahkan mesin SEBELUM vs SESUDAH tabel guru [metrik recall/prec token
     Indonesia seperti bench alat/uji_terjemahan.py]; bila F1 TURUN atau probe
     gerbang uji_e2e berubah -> tabel bahasa itu DIBUANG.

Pakai: python laboratorium/bangun/distilasi_opus.py [--sampel 600] [--maks 30000]
       [--uji 60] [--bahasa tl,vi,ja,th,ko,zh,ru]
"""
import io
import os
import re
import sys
import json
import math
import argparse
import unicodedata
from collections import Counter

R = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))      # akar repo [frasa/]
sys.path.insert(0, os.path.join(R, "mesin"))
os.environ["TERJEMAH_ONLINE"] = "0"       # produk murni offline
os.environ["FRASA_CEPAT"] = "0"           # baca sumber kanonik langsung

import terjemahan as T                    # noqa: E402
import guru_opus                          # noqa: E402

KELUAR = os.path.join(R, "laboratorium", "mesin")
NAMA_MD = {"tl": "tagalog", "vi": "vietnamese", "ja": "japanese", "th": "thai",
           "ko": "korean", "zh": "chinese", "ru": "russian"}
URUT = ["tl", "vi", "ja", "th", "ko", "zh", "ru"]     # urutan tugas
NEG_ID = re.compile(r"\b(tidak|bukan|jangan|tak|belum)\b")
NEG_SUMBER = re.compile(r"(ない|なか|ず|нет|не\b|ไม่|ไม|不|没|안|không|tidak)")
# padanan murni kata fungsi = artefak alignment [contoh buruk: 'wala akong'->'apa']
STOP_ID = {"yang", "di", "ke", "dari", "dan", "atau", "itu", "ini", "saya", "aku",
           "kamu", "dia", "kami", "kita", "mereka", "untuk", "dengan", "pada",
           "adalah", "akan", "sudah", "telah", "bisa", "dapat", "juga", "saja",
           "ada", "apa", "siapa", "mana", "bagaimana", "mengapa", "kapan", "ya",
           "tidak", "bukan", "tapi", "tetapi", "karena", "jika", "kalau", "saat"}


# ---------- sumber kalimat ----------
def baca_paralel(kode):
    """[(s, r)] dari korpus-paralel [s = sumber, r = padanan manusia Indonesia]."""
    pasangan, lihat = [], set()
    for nama in ("%s.jsonl" % kode, "dump-%s.jsonl" % kode):
        p = os.path.join(R, "laboratorium", "korpus-paralel", nama)
        if not os.path.isfile(p):
            continue
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            try:
                d = json.loads(ln)
            except Exception:
                continue
            s = (d.get("s") or "").strip()
            r = (d.get("r") or "").strip()
            if s and r and s not in lihat:
                lihat.add(s)
                pasangan.append((s, r))
    return pasangan


def baca_02(kode):
    """[kalimat mentah] dari tabel kamus/02-kalimat/<bhs>.md [tanpa padanan]."""
    p = os.path.join(R, "kamus", "02-kalimat", NAMA_MD[kode] + ".md")
    if not os.path.isfile(p):
        return []
    out, lihat = [], set()
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        if not ln.startswith("|"):
            continue
        sel = [c.strip().replace("**", "") for c in ln.strip().strip("|").split("|")]
        if len(sel) < 3 or not re.fullmatch(r"\d+", sel[0]):
            continue
        kal = sel[1].strip()
        if not kal or kal.lower().startswith("kalimat") or kal in lihat:
            continue
        lihat.add(kal)
        out.append(kal)
    return out


# ---------- alignment IBM-1 [p(s|t)] ----------
def ibm1(pasangan, iterasi=5):
    prob, kosakata = {}, set()
    for s, t in pasangan:
        kosakata.update(s)
    dasar = 1.0 / max(1, len(kosakata))
    for _ in range(iterasi):
        hitung, total = {}, {}
        for s, t in pasangan:
            if not s or not t:
                continue
            for w in s:
                bagi = sum(prob.get((w, v), dasar) for v in t) or dasar
                for v in t:
                    c = prob.get((w, v), dasar) / bagi
                    hitung[(w, v)] = hitung.get((w, v), 0.0) + c
                    total[v] = total.get(v, 0.0) + c
        for (w, v), c in hitung.items():
            prob[(w, v)] = c / total[v]
    return prob


def _latih_murni(teks):
    return not any(c.isalpha() and not c.isascii() for c in teks)


def ekstrak(pasangan, prob, kode):
    """{(kunci, padanan): [dukungan, jumlah prob]} dari pasangan token."""
    kumpul = {}
    for s, t in pasangan:
        if len(s) < 2 or not t:
            continue
        for n in (2, 3, 4):
            for i in range(0, len(s) - n + 1):
                seg = s[i:i + n]
                kunci = " ".join(T._kunci(kode, x) for x in seg)
                if len(kunci) < 3:
                    continue
                pos, paut = [], []
                for w in seg:
                    terbaik, p = None, 0.0
                    for j, v in enumerate(t):
                        q = prob.get((w, v), 0.0)
                        if q > p:
                            terbaik, p = j, q
                    if terbaik is not None:
                        pos.append(terbaik)
                        paut.append(p)
                if not pos:
                    continue
                a, b = min(pos), max(pos)
                if (b - a + 1) > min(n + 2, 6):
                    continue
                padanan = " ".join(T._kunci("id", x) for x in t[a:b + 1])
                if not padanan or padanan == kunci or not _latih_murni(padanan):
                    continue
                if len(padanan.split()) > 6:
                    continue
                if set(padanan.split()) <= STOP_ID:      # artefak kata fungsi
                    continue
                if NEG_ID.search(padanan) and not NEG_SUMBER.search(kunci):
                    continue
                rata = sum(paut) / len(paut)
                k = (kunci, padanan)
                if k not in kumpul:
                    kumpul[k] = [0, 0.0]
                kumpul[k][0] += 1
                kumpul[k][1] += rata
    return kumpul


def jadwal_entri(kumpul, maks, dukungan=2):
    """[{"frasa","padanan","skor"}] — padanan terbaik per frasa, skor 0..1.
    --dukungan: minimal jumlah kalimat pendukung [2 = frasa konsisten, bukan
    artefak alignment satu kalimat]."""
    terbaik = {}
    for (kunci, padanan), (n, jp) in kumpul.items():
        if n < dukungan:
            continue
        skor = min(1.0, 0.5 * (jp / n) + 0.5 * min(1.0, n / 3.0))
        lama = terbaik.get(kunci)
        if lama is None or (n, jp) > (lama[0], lama[1]):
            terbaik[kunci] = (n, jp, padanan, skor)
    entri = [{"frasa": k, "padanan": v[2], "skor": round(v[3], 4)}
             for k, v in terbaik.items()]
    entri.sort(key=lambda e: (-e["skor"], e["frasa"]))
    return entri[:maks]


# ---------- metrik uji [sama dgn bench alat/uji_terjemahan.py] ----------
def _tok(teks):
    return Counter(w.lower() for w in re.findall(r"[^\W\d_]+", teks, flags=re.UNICODE))


def metrik_daftar(kalimat_uji):
    """rerata (recall, prec, f1) token Indonesia multiset vs padanan manusia."""
    rc = pc = 0.0
    for s, r in kalimat_uji:
        pred, benar = _tok(T.terjemahkan(s, KODE_AKTIF)), _tok(r)
        irisan = sum((pred & benar).values())
        rc += irisan / max(1, sum(benar.values()))
        pc += irisan / max(1, sum(pred.values()))
    n = max(1, len(kalimat_uji))
    r_, p_ = rc / n, pc / n
    return r_, p_, (2 * r_ * p_ / (r_ + p_) if (r_ + p_) else 0.0)


def probe_gerbang():
    """Probe tepat uji_e2e [jangan sampai tabel guru merusak gerbang]."""
    ko = T.terjemahkan("너는 사과를 좋아합니다.", "ko") == "kamu suka apel."
    ms = T.terjemahkan("Mereka suka bernyanyi bersama.", "ms").lower().startswith("mereka suka")
    return ko and ms, ko, ms


# ---------- rantai guru kecil [smoke rantai pivot] ----------
def rantai_kecil():
    print("=== RANTAI KECIL guru OPUS-MT [<src>->en->id] ===")
    contoh = {"tl": "Kumusta ka?", "vi": "Tôi yêu cà phê.", "ja": "猫が好きです。",
              "th": "ฉันรักเมืองไทย", "ko": "나는 학생입니다.", "zh": "我爱你。",
              "ru": "Я люблю тебя."}
    for kode in URUT:
        try:
            t = guru_opus.terjemah_guru([contoh[kode]], kode)[0]
            print("  [%s] %-18s -> %s" % (kode, contoh[kode], t))
        except Exception as e:
            print("  [%s] GAGAL: %s" % (kode, e))
    print()


# ---------- utama ----------
KODE_AKTIF = None


def proses(kode, sampel, maks, uji, dukungan=2):
    global KODE_AKTIF
    KODE_AKTIF = kode
    paralel = baca_paralel(kode)
    mentah = baca_02(kode)
    if not paralel:
        print("[%s] SKIP: korpus-paralel kosong" % kode)
        return None
    uji2 = paralel[:uji]                       # hold-out = kalimat uji
    sisa = paralel[uji:]
    ambil = sisa[:sampel // 2] + [(x, "") for x in mentah[:sampel - sampel // 2]]
    print("[%s] sumber: paralel=%d 02-kalimat=%d | ekstraksi=%d uji=%d"
          % (kode, len(paralel), len(mentah), len(ambil), len(uji2)))

    # jawaban model guru utk sampel ekstraksi
    teks = [s for s, _ in ambil]
    jawab = []
    for a in range(0, len(teks), 64):
        jawab += guru_opus.terjemah_guru(teks[a:a + 64], kode)

    # pasangan token: jawaban guru + padanan manusia [bila ada]
    pasangan = []
    for (s, r), t in zip(ambil, jawab):
        st = T.tokenisasi(kode, s)
        tt = T.tokenisasi("id", t)
        if tt:
            pasangan.append((st, tt))
        if r:
            pasangan.append((st, T.tokenisasi("id", r)))
    prob = ibm1(pasangan)
    kumpul = ekstrak(pasangan, prob, kode)
    entri = jadwal_entri(kumpul, maks)

    # baseline SEBELUM tabel guru
    sebelum = metrik_daftar(uji2)
    jalur = os.path.join(KELUAR, "frasa-%s-guru.jsonl" % kode)
    with io.open(jalur, "w", encoding="utf-8", newline="\n") as f:
        for e in entri:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    T._CACHE_FBEL.clear()
    sesudah = metrik_daftar(uji2)
    hijau, ko_ok, ms_ok = probe_gerbang()

    status = "LOLOS"
    if sesudah[2] < sebelum[2]:
        status = "ROLLBACK [F1 turun %.3f -> %.3f]" % (sebelum[2], sesudah[2])
    elif not hijau:
        status = "ROLLBACK [probe gerbang uji_e2e berubah ko=%s ms=%s]" % (ko_ok, ms_ok)
    if status.startswith("ROLLBACK"):
        if os.path.isfile(jalur):
            os.remove(jalur)
        T._CACHE_FBEL.clear()

    print("[%s] frasa=%d -> ditulis %d | uji F1 %.3f [R %.3f P %.3f] -> %.3f "
          "[R %.3f P %.3f] | %s" % (kode, len(kumpul), len(entri),
                                   sebelum[2], sebelum[0], sebelum[1],
                                   sesudah[2], sesudah[0], sesudah[1], status))
    for e in entri[:3]:                        # smoke 3 frasa
        print("    smoke %s | %-24s -> %-22s skor %.3f"
              % (kode, e["frasa"], e["padanan"], e["skor"]))
    return {"kode": kode, "kandidat": len(kumpul), "tulis": len(entri),
            "status": status, "sebelum": sebelum, "sesudah": sesudah}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sampel", type=int, default=600)
    ap.add_argument("--maks", type=int, default=30000)
    ap.add_argument("--uji", type=int, default=60)
    ap.add_argument("--dukungan", type=int, default=2)
    ap.add_argument("--bahasa", default=",".join(URUT))
    ap.add_argument("--tanpa-rantai", action="store_true")
    a = ap.parse_args()
    URUT[:] = [x.strip() for x in a.bahasa.split(",") if x.strip() in NAMA_MD]

    print("guru OPUS-MT [%s] · model rantai: %s"
          % (guru_opus.LISENSI, ", ".join(guru_opus.SEMUA_MODEL)))
    if not a.tanpa_rantai:
        rantai_kecil()

    hasil = []
    for kode in URUT:
        try:
            h = proses(kode, a.sampel, a.maks, a.uji, a.dukungan)
        except Exception as e:
            print("[%s] GAGAL: %r" % (kode, e))
            h = {"kode": kode, "status": "GAGAL %r" % (e,), "tulis": 0}
        hasil.append(h)

    print("\n=== RINGKASAN DISTILASI OPUS-MT ===")
    for h in hasil:
        print("  %-3s %6d entri | %s" % (h["kode"], h.get("tulis", 0), h.get("status")))
    simpan = os.path.join(R, "laboratorium", "bangun", "distilasi",
                          "distilasi_opus.hasil.json")
    io.open(simpan, "w", encoding="utf-8", newline="\n").write(
        json.dumps(hasil, ensure_ascii=False, indent=1))
    print("log mesin ->", simpan)
