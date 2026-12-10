"""Alat bersama proyek FRASA — mengukur romanisasi LOKAL vs romanisasi MANUSIA.

Konsep: satu bahasa satu file (ja.py, zh.py, ko.py, ...). File bahasa hanya
berisi daftar seed lagu populer; semua logika ada di sini.

Metrik:
  recall    = kata manusia yang berhasil ditulis ulang oleh romanisasi lokal
  precision = kata lokal yang juga ada di romanisasi manusia
Token dinormalkan (diakritik dibuang) supaya pinyin bertanda nada ikut terukur.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

SONGID = Path(r"C:\Users\STAR Corps\Documents\song-id")
if str(SONGID) not in sys.path:
    sys.path.insert(0, str(SONGID))

import engines as E  # noqa: E402

HASIL_DIR = Path(__file__).resolve().parent / "hasil"


# ------------------------------------------------------------ sumber ----
def strip_diacritics(teks: str) -> str:
    """Referensi untuk bahasa alfabet-Latin: teks asli tanpa diakritik
    (NFD lalu buang combining mark)."""
    t = unicodedata.normalize("NFD", teks or "")
    return "".join(c for c in t if not unicodedata.combining(c))


def _judul_dasar(t: str) -> str:
    """Judul TANPA suffix versi / '(Romanized)': 
    'Gangnam Style (Diplo Remix) (Romanized)' -> 'gangnam style'.
    Bukti 2026-12-10 (korea.md): suffix versi bikin pasangan bench salah ambil
    lirik REMIX (penuh kata Inggris) sehingga recall manusia anjlok padahal
    mesin benar — murni perbaikan DATA bench, bukan aturan romanisasi."""
    t = (t or "").strip().lower()
    while True:
        baru = re.sub(r"\s*\([^()]*\)\s*$", "", t).strip()
        if baru == t:
            return t
        t = baru


def cari_entri(q: str):
    """-> (hit_rom, hit_asli). Asli = entri non-roman yang BUKAN terjemahan,
    diprioritaskan yang judulnya sama dengan judul roman (tanpa ' (Romanized)').
    Fallback: kalau tak ada entri roman di hasil pertama, cari lagi dengan
    kata kunci 'romanized' ditambahkan."""
    hits = E._genius_search(q, per=15)
    if not any(("roman" in (((h.get("result") or {}).get("primary_artist") or {}).get("name") or "").lower())
               or ("romanized" in (((h.get("result") or {}).get("title") or "").lower()))
               for h in hits if h.get("result")):
        hits = hits + E._genius_search(q + " romanized", per=15)
    rom = None
    kandidat_asli: list[tuple[float, object]] = []
    for h in hits:
        res = h.get("result") or {}
        t = res.get("title") or ""
        a = ((res.get("primary_artist") or {}).get("name") or "")
        if E._is_translation(t, a):
            continue
        is_rom = ("roman" in a.lower() or "romanized" in t.lower())
        sc = E._relevance(q, t, a)
        if is_rom:
            # GATE: entri roman yang tak nyambung ke seed diabaikan — bukti
            # 2026-12-10: seed "Manga Beni Beni" menerima "(Pinyin/Romanized)"
            # lagu Tionghoa -> pasangan bench jadi sampah (tr recall campur
            # 0.738 -> 0.618). Relevansi 0 = judul sama sekali beda.
            if sc < 0.25:
                continue
            if rom is None or sc > E._relevance(q, (rom.get("result") or {}).get("title", ""),
                                                 ((rom.get("result") or {}).get("primary_artist") or {}).get("name", "")):
                rom = h
        else:
            kandidat_asli.append((sc, h))
    kandidat_asli.sort(key=lambda x: -x[0])
    asli = None
    base = ""                            # terdefinisi walau rom None
    if rom is not None:
        # base_raw: hanya '(Romanized)' dibuang (perilaku lama)
        # base_tanpa: suffix versi '(Diplo Remix)', '(Twin Version)', dst ikut dibuang
        base = re.sub(r"\s*\(Romanized\)\s*$", "",
                      (rom.get("result") or {}).get("title", ""),
                      flags=re.I).strip().lower()
        base_tanpa = _judul_dasar(base)
        judul_kandidat = [((((h.get("result") or {}).get("title")) or "").strip().lower())
                          for sc, h in kandidat_asli]
        # Urutan pencocokan (murni perbaikan DATA bench, 2026-12-10):
        #   1) judul mentah SAMA PERSIS   -> "Kesariya" menang atas "Kesariya (Dance Mix)"
        #   2) judul mentah saling mengandung (perilaku lama — dipertahankan)
        #   3) judul TANPA suffix versi SAMA PERSIS
        #   4) judul tanpa suffix versi saling mengandung -> buang "(Diplo Remix)"
        for tanpa_versi in (False, True):
            b = base_tanpa if tanpa_versi else base
            ubah = _judul_dasar if tanpa_versi else (lambda x: x)
            for fungsi in (lambda t: t == b, lambda t: b in t or t in b):
                for (sc, h), t_mentah in zip(kandidat_asli, judul_kandidat):
                    t = ubah(t_mentah)
                    if b and fungsi(t):
                        asli = h
                        break
                if asli is not None:
                    break
            if asli is not None:
                break
        base = base_tanpa               # dipakai fallback ketat di bawah
    # Fallback KETAT: original wajib nyambung ke judul romanisasi (>=1 kata
    # judul berarti ada di kandidat) ATAU relevansi sangat tinggi (>=0.75).
    # Bukti2026-12-09: fallback lama (>=0.5) menerima original yang TIDAK
    # nyambung ("Valeti Daaru (Romanized)" -> lagu lain) sehingga diff ukur
    # jadi vs lagu salah dan recall hi anjlok.
    if asli is None and kandidat_asli:
        sc, cand = kandidat_asli[0]
        judul_raw = ((((cand.get("result") or {}).get("title")) or "")).lower()
        judul_k = _judul_dasar(judul_raw)
        # buang diakritik dulu: "Chạy Ngay Đi" -> [chay, ngay] (kata nyata),
        # tanpa ini pemisah [^a-z0-9] memotong kata jadi huruan acak
        dasar = strip_diacritics(base or q).lower()   # tanpa judul roman -> query
        judul_n = strip_diacritics(judul_k)
        kata = [w for w in re.split(r"[^a-z0-9]+", dasar) if len(w) > 2]
        cocok = any(w in judul_n for w in kata) if kata else False
        # Relevansi diukur terhadap judul ROMAN, bukan terhadap seed: tanpa ini
        # seed "BTS Dynamite" menerima original "BTS - Dynamite (Përkthim në
        # Shqip)" untuk lagu roman YANG BERBEDA (BIG Naughty) -> diff jadi
        # sampah dan recall manusia ko anjlok (bukti 2026-12-10).
        sc_judul = E._relevance(base or q, judul_raw,
                                (((cand.get("result") or {}).get("primary_artist") or {})
                                 .get("name") or ""))
        if sc_judul >= 0.75 or cocok:
            asli = cand
    # Pencarian KEDUA memakai judul ROMAN sendiri (bukan seed): seed yang
    # "kabur" (mis. "BTS Dynamite" menemukan lagu roman lain) tak boleh
    # menentukan pasangan, dan "… (Gangnam Style) (Romanized)" perlu original
    # "Gangnam Style" yang tak selalu ada di hasil pencarian seed.
    if asli is None and base and rom is not None:
        try:
            hits2 = E._genius_search(base, per=15)
        except Exception:
            hits2 = []
        for h in hits2:
            res = h.get("result") or {}
            t = res.get("title") or ""
            a = ((res.get("primary_artist") or {}).get("name") or "")
            if E._is_translation(t, a):
                continue
            if "roman" in a.lower() or "romanized" in t.lower():
                continue                        # lewati entri romanisasi lain
            if E._relevance(base, t, a) >= 0.75:
                asli = h
                break
    return rom, asli


def lirik_dari(hit) -> str:
    if not hit:
        return ""
    url = (hit.get("result") or {}).get("url") or ""
    if not url:
        return ""
    try:
        return E._genius_page_lyrics(url)
    except Exception:
        return ""


# -------------------------------------------------------------- metrik ----
def kata(teks: str) -> list[str]:
    """Token tahan diakritik: 'nǐ'->'ni', 'qīng'->'qing'."""
    t = unicodedata.normalize("NFD", teks or "").lower()
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9']+", t)


def diff_lokal_vs_manusia(asli: str, manusia: str) -> dict:
    lokal = E._romanize_local(asli)
    # SAMAKAN DENGAN ALUR PRODUKSI: hasil juga lewat _bersih_akhir
    # (buang header metadata/kredit, rapikan spasi, kapital awal baris) —
    # supaya angka di sini = kualitas output NYATA, bukan romanisasi mentah.
    lokal = E._bersih_akhir({"lyrics": lokal,
                             "source": "romanisasi-lokal"}).get("lyrics", lokal)
    A, M = kata(manusia), kata(lokal)
    sa, sm = set(A), set(M)
    common = sa & sm
    recall = len(common) / max(1, len(sa))
    precision = len(common) / max(1, len(sm))
    return {
        "recall": round(recall, 3),
        "precision": round(precision, 3),
        "kata_manusia": len(A),
        "top_hilang": Counter(w for w in A if w not in sm).most_common(15),
        "top_lebih": Counter(w for w in M if w not in sa).most_common(10),
        "cuplikan_lokal": lokal[:500],
        "cuplikan_manusia": manusia[:500],
    }


def statistik_gaya(teks: str) -> dict:
    baris = [l for l in teks.splitlines() if l.strip()]
    kata_n = re.findall(r"[A-Za-z']+", teks)
    return {
        "baris": len(baris),
        "kata_per_baris": round(len(kata_n) / max(1, len(baris)), 2),
        "macron": len(re.findall(r"[āīūēōāàéèíìóòúù]", teks)),
        "spasi_sebelum_tanda": len(re.findall(r"\s[?!]", teks)),
        "apostrof_curly": sum(1 for c in teks if ord(c) in (0x2018, 0x2019)),
        "awal_baris_kapital": round(
            sum(1 for l in baris if l and l[0].isalpha() and l[0].isupper())
            / max(1, sum(1 for l in baris if l and l[0].isalpha())), 2),
    }


# --------------------------------------------------------------- jalankan ----
def jalankan(bahasa: dict) -> dict:
    """Jalankan satu bahasa: seed -> (roman manusia, asli) -> diff -> agregat."""
    kode = bahasa["kode"]
    laporan = {"kode": kode, "nama": bahasa["nama"],
               "aksara": bahasa.get("aksara", ""),
               "catatan": bahasa.get("catatan", ""),
               "seed": bahasa.get("seeds", []),
               "gaya_manusia": [], "diff": [], "lewati": []}
    for q in bahasa.get("seeds", []):
        try:
            rom, asli = cari_entri(q)
        except Exception as e:
            laporan["lewati"].append({"q": q, "alasan": f"pencarian: {e}"[:120]})
            continue
        mode = bahasa.get("mode", "romanisasi")
        if mode == "latin":
            # Bahasa alfabet-Latin (vi/tr): tidak pernah ada entri '(Romanized)'.
            # Ukur PASS-THROUGH: romanisasi lokal vs teks asli tanpa diakritik.
            if not asli:
                laporan["lewati"].append({"q": q, "alasan": "teks asli tidak ketemu"})
                continue
            t_asli = lirik_dari(asli)
            if not t_asli:
                laporan["lewati"].append({"q": q, "alasan": "lirik asli kosong"})
                continue
            t_rom = strip_diacritics(t_asli)
            judul = ((asli.get("result") or {}).get("title") or "")[:70]
            d = diff_lokal_vs_manusia(t_asli, t_rom)
            d["lagu"] = judul
            d["asli_judul"] = judul
            laporan["diff"].append(d)
            laporan["gaya_manusia"].append({"lagu": judul, **statistik_gaya(t_rom)})
            print(f"  [{kode}] {judul[:58]:58} recall={d['recall']:.3f} "
                  f"prec={d['precision']:.3f} (mode latin)")
            continue
        t_asli = lirik_dari(asli)
        if not t_asli:
            laporan["lewati"].append({"q": q, "alasan": "teks asli tidak ketemu"})
            continue
        t_rom = lirik_dari(rom)
        ref = "manusia"
        if not t_rom:
            # TIDAK ADA entri romanisasi manusia -> GENERATE OTOMATIS dari lirik
            # aksara asli memakai romanisasi lokal PRODUKSI (instruksi operator
            # 2026-12-07). Ref buatan dipakai untuk parity/coverage/poles —
            # BUKAN ukuran akurasi (vs diri sendiri selalu ~1.0), jadi selalu
            # dilabeli dan dihitung terpisah dari ref manusia.
            t_rom = E._bersih_akhir({"lyrics": E._romanize_local(t_asli),
                                     "source": "romanisasi-lokal"}).get("lyrics") or ""
            ref = "lokal-otomatis"
        if not t_rom:
            laporan["lewati"].append({"q": q, "alasan": "gagal generate romanisasi lokal"})
            continue
        if ref == "manusia":
            gaya = statistik_gaya(t_rom)
            gaya["lagu"] = (((rom or {}).get("result") or {}).get("title") or "")[:70]
            laporan["gaya_manusia"].append(gaya)
            judul_g = gaya["lagu"]
        else:
            judul_g = (((asli or {}).get("result") or {}).get("title") or "")[:70]
        d = diff_lokal_vs_manusia(t_asli, t_rom)
        d["ref"] = ref
        d["lagu"] = judul_g
        d["asli_judul"] = (((asli or {}).get("result") or {}).get("title") or "")[:70]
        laporan["diff"].append(d)
        print(f"  [{kode}] {d['lagu'][:58]:58} recall={d['recall']:.3f} "
              f"prec={d['precision']:.3f}"
              + ("  [ref lokal-otomatis]" if ref != "manusia" else ""))

    if laporan["diff"]:
        n = len(laporan["diff"])
        agg = Counter()
        for d in laporan["diff"]:
            agg.update(dict(d["top_hilang"]))
        n_man = sum(1 for d in laporan["diff"] if d.get("ref") == "manusia")
        rec_man = [d["recall"] for d in laporan["diff"]
                   if d.get("ref") == "manusia"]
        laporan["agregat"] = {
            "jumlah_lagu": n,
            "jumlah_ref_manusia": n_man,
            "jumlah_ref_lokal_otomatis": n - n_man,
            "jumlah_lewati": len(laporan["lewati"]),
            "recall_rata2": round(sum(d["recall"] for d in laporan["diff"]) / n, 3),
            "precision_rata2": round(sum(d["precision"] for d in laporan["diff"]) / n, 3),
            "recall_manusia_rata2": (round(sum(rec_man) / len(rec_man), 3)
                                     if rec_man else None),
            "kata_hilang_paling_sering": agg.most_common(25),
        }
    else:
        laporan["agregat"] = {"jumlah_lagu": 0, "jumlah_lewati": len(laporan["lewati"]),
                              "recall_rata2": None, "precision_rata2": None,
                              "kata_hilang_paling_sering": [],
                              "catatan": "belum ada pasangan (asli+roman) untuk bahasa ini"}
    return laporan


def simpan(laporan: dict) -> Path:
    HASIL_DIR.mkdir(exist_ok=True)
    p = HASIL_DIR / f"{laporan['kode']}.json"
    p.write_text(json.dumps(laporan, ensure_ascii=False, indent=2), encoding="utf-8")
    return p
