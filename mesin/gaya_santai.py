# -*- coding: utf-8 -*-
"""Lapisan gaya bahasa Indonesia (baku | santai | gaul) untuk mesin terjemahan."""
import io
import json
import os
import re

_DATA = os.environ.get("FRASA_DATA") or os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
_KAMUS_GAYA = os.path.join(_DATA, "kamus", "04-tata-bahasa", "gaya-santai.json")
_CACHE_GAYA = None

def _muat_gaya():
    global _CACHE_GAYA
    if _CACHE_GAYA is not None:
        return _CACHE_GAYA
    try:
        with io.open(_KAMUS_GAYA, encoding="utf-8") as f:
            _CACHE_GAYA = json.load(f)
    except Exception:
        _CACHE_GAYA = {"santai": {"kata": {}}, "gaul": {"kata": {}}, "pengecualian_me": [], "partikel_akhir": {}}
    return _CACHE_GAYA

def _santaisasi_verba(kata, pengecualian):
    """Ubah verba baku berimbuhan ('membeli', 'mengartikan') -> bentuk santai ('beli', 'artiin')."""
    w = kata.lower()
    if w in pengecualian or len(w) < 5:
        return kata

    # 1. Konversi sufiks -kan / -i -> -in (mis. 'memperhatikan' -> 'perhatiin')
    ubah_sufiks = False
    if w.endswith("kan") and len(w) > 6:
        w = w[:-3] + "in"
        ubah_sufiks = True
    elif w.endswith("i") and not w.endswith(("ai", "ui", "oi")) and len(w) > 5:
        w = w[:-1] + "in"
        ubah_sufiks = True

    # 2. Kupas prefiks meN- pada kata kerja transitif
    for pref in ("memper", "meny", "meng", "mem", "men", "me"):
        if w.startswith(pref) and len(w) - len(pref) >= 3:
            sisa = w[len(pref):]
            if pref == "meny":
                w = "s" + sisa
            elif pref == "mem" and sisa[0] in "aiueo":
                w = "p" + sisa
            elif pref == "men" and sisa[0] in "aiueo":
                w = "t" + sisa
            elif pref == "meng" and sisa[0] in "aiueo" and ubah_sufiks:
                w = sisa
            else:
                w = sisa
            break

    return w

def deteksi_partikel_akhir(kode_sumber, toks_sumber):
    """Tangkap partikel nada di akhir kalimat sumber (ne, yo, na, si, ba, dll)."""
    if not toks_sumber:
        return ""
    cfg = _muat_gaya().get("partikel_akhir", {}).get(kode_sumber, {})
    if not cfg:
        return ""
    # Cek 1-2 token terakhir sebelum tanda baca
    bersih = [t.strip(".,!?;:。！？") for t in toks_sumber if t.strip(".,!?;:。！？")]
    if not bersih:
        return ""
    if len(bersih) >= 2:
        gab2 = bersih[-2] + bersih[-1]
        if gab2 in cfg:
            return cfg[gab2]
    return cfg.get(bersih[-1], "")

def terapkan_gaya(slots, gaya="santai", partikel_akhir=""):
    """Ubah daftar slot [(gol, kata), ...] sesuai register ('baku' | 'santai' | 'gaul')."""
    gaya = (gaya or "baku").strip().lower()
    if gaya == "baku" or not slots:
        return slots

    cfg = _muat_gaya()
    peta_santai = cfg.get("santai", {}).get("kata", {})
    peta_gaul = cfg.get("gaul", {}).get("kata", {})
    pengecualian = set(cfg.get("pengecualian_me", []))

    hasil = [list(x) for x in slots]

    # 1. Pembalikan penguat: ['sangat', <kata_sifat>] -> [<kata_sifat>, 'banget']
    #    [EXT] penguat baku hasil mesin bisa juga 'benar-benar' (ko 정말,
    #    ja とても) — tetap pembalikan post-adjektiva yg sama.
    PENGUAT = ("sangat", "benar-benar", "sungguh-sungguh")
    i = 0
    while i < len(hasil) - 1:
        if hasil[i][1].lower() in PENGUAT and hasil[i + 1][0] in ("kata sifat", "kata keterangan", "lain"):
            sifat = hasil[i + 1]
            hasil[i] = sifat
            hasil[i + 1] = ["kata keterangan", "banget"]
            i += 2
        else:
            i += 1

    # 2. Substitusi kosakata & peluluhan verba.
    #    [EXT] Padanan mesin sering berupa SATU slot gabung ['aku tak akan']
    #    sehingga pemetaan kata-per-kata menembus batas slot; pemetaan seluruh
    #    slot tetap dicoba dulu [perilaku lampiran utuh].
    def _per_kata(teks, peta, verba=False):
        keluar = []
        for w in re.split(r"(\s+)", teks):
            lw = w.lower()
            if not w.strip():
                keluar.append(w)
            elif lw in peta:
                keluar.append(peta[lw])
            elif verba and re.fullmatch(r"[A-Za-z]+", w):
                keluar.append(_santaisasi_verba(w, pengecualian))
            else:
                keluar.append(w)
        return "".join(keluar)

    for item in hasil:
        gol, teks = item[0], item[1]
        if not teks:
            continue
        low = teks.lower()

        if low in peta_santai:
            teks = peta_santai[low]
        else:
            teks = _per_kata(teks, peta_santai, verba=(gol == "kata kerja"))

        if gaya == "gaul":
            low2 = teks.lower()
            if low2 in peta_gaul:
                teks = peta_gaul[low2]
            else:
                teks = _per_kata(teks, peta_gaul)

        item[1] = teks

    # 3. Sisipkan partikel pragmatik di ujung kalimat jika belum ada
    if partikel_akhir:
        akhir_ada = hasil[-1][1].lower().strip(".,!?") if hasil else ""
        if akhir_ada not in ("ya", "kan", "nih", "tuh", "kok", "dong", "yuk", "sih", "deh"):
            hasil.append(["partikel", partikel_akhir])

    return hasil
