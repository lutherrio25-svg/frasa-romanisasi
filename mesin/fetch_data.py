# -*- coding: utf-8 -*-
"""FETCHER DATA MALAS — data kamus tetap tinggal di GitHub; saat modul dipakai
tanpa checkout lokal, file yang DIPERLUKAN saja ditarik ke cache lalu offline.

Urutan resolusi data:
  1. env FRASA_DATA  -> folder yang memuat kamus/ [offline penuh]
  2. repo lokal      -> dua tingkat naik dari modul ini [pip install -e]
  3. cache           -> FRASA_DATA_CACHE atau %LOCALAPPDATA%/frasa/data
     [Windows] / ~/.cache/frasa/data [lainnya]; tarik dari
     raw.githubusercontent bila belum ada — idempoten + inkremental.

Manifest: mesin/manifest_data.json [dibangun perawatan/bangun_manifest_data.py].
Pemakaian: `siapkan_data("ms")` -> path root yang memuat kamus/."""
import io, os, json, urllib.request

BASE_URL = ("https://raw.githubusercontent.com/lutherrio25-svg/"
            "frasa-romanisasi/main/")
_TIMEOUT = 60


def _manifest():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "manifest_data.json")
    try:
        return json.load(io.open(p, encoding="utf-8"))
    except Exception:
        return {"bersama": [], "bahasa": {}}


def _cache_dir():
    env = os.environ.get("FRASA_DATA_CACHE")
    if env:
        return env
    if os.name == "nt":
        return os.path.join(os.environ.get("LOCALAPPDATA",
                            os.path.expanduser("~")), "frasa", "data")
    return os.path.join(os.path.expanduser("~"), ".cache", "frasa", "data")


def _unduh(rel, tujuan):
    """Tarik satu file dari repo GitHub -> tujuan [atomik: .bagian lalu rename]."""
    os.makedirs(os.path.dirname(tujuan), exist_ok=True)
    url = BASE_URL + rel.replace("\\", "/")
    bagian = tujuan + ".bagian"
    with urllib.request.urlopen(url, timeout=_TIMEOUT) as r:
        data = r.read()
    with open(bagian, "wb") as f:
        f.write(data)
    os.replace(bagian, tujuan)
    return len(data)


def siapkan_data(kode=None, bahasa=None):
    """Kembalikan root data [yg memuat kamus/]; unduh seperlunya ke cache.

    kode = bahasa yang akan dipakai [opsional; 'bersama' selalu ikut]."""
    # 1) env / 2) repo lokal
    dasar = os.environ.get("FRASA_DATA") or os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    if os.path.isdir(os.path.join(dasar, "kamus")):
        return dasar
    # 3) cache + tarik yang kurang
    cache = _cache_dir()
    m = _manifest()
    perlu = list(m.get("bersama") or [])
    for k in (kode, bahasa):
        if k and k in (m.get("bahasa") or {}):
            perlu.extend(m["bahasa"][k])
    diunduh = 0
    for rel in perlu:
        tujuan = os.path.join(cache, *rel.split("/"))
        if not os.path.isfile(tujuan):
            _unduh(rel, tujuan)
            diunduh += 1
    return cache
