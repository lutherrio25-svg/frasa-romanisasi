"""Kamus frasa Latin SEA (ms/tl/tet/vi) -> Bahasa Indonesia. OFFLINE, tanpa LLM.

Prinsip operator: semua frasa dalam bahasa manusia — kamus berisi frasa alami
sehari-hari dengan terjemahan Indonesia yang mengalir, BUKAN kata-per-kata kaku.

API utama: terjemah_latin_id(teks, bahasa) -> dict konsisten dgn lirik.terjemah_id()
  status: "aktif"             -> seluruh terjemahan ketemu
          "sebagian"          -> sebagian frasa ketemu; sisanya dibiarkan utuh
                                 dan ditandai pada kunci "belum"
          "tidak_ada"         -> tak ada satupun frasa cocok
          "bahasa_tidak_didukung" -> daftar bahasa tersedia di "alasan"
          "kosong"            -> teks kosong/putih

Mekanisme (tanpa jaringan, tanpa dependensi eksternal):
  1. normalisasi: huruf kecil + spasi dirapatkan; tanda baca di tepi kata
     dipisahkan supaya "Apa khabar?" == "apa khabar".
  2. LONGEST-MATCH dulu: frasa terpanjang (>=2 kata) yang cocok menang atas
     frasa lebih pendek pada posisi yang sama.
  3. fallback KATA-PER-KATA: kata tersisa dicoba terhadap entri satu kata.
  4. sisanya DIBIARKAN UTUH (jangan mengarang) + ditandai pada "belum".

Data: folder data/ di sebelah file ini (ms.json, tl.json, tet.json, vi.json).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

FOLDER_DATA = Path(__file__).resolve().parent / "data"

# cache per bahasa: {"frasa": {kunci: id}, "kata": {kunci: id}, "meta": {...}}
_CACHE: dict[str, dict] = {}

# pemisah kata: spasi/tab/newline (input dipecah per potongan tanpa spasi)
_RE_POTONGAN = re.compile(r"\S+")
# tepi kata yang bukan huruf/angka -> dipisahkan dari inti kata
_RE_TEPI = re.compile(r"^([^\w]*)(.*?)([^\w]*)$", re.UNICODE)


def daftar_bahasa() -> list[str]:
    """Kode bahasa yang tersedia (terurut), dari file data/*.json."""
    if not FOLDER_DATA.is_dir():
        return []
    return sorted(p.stem for p in FOLDER_DATA.glob("*.json"))


def muat_kamus(bahasa: str) -> dict:
    """Muat + cache kamus satu bahasa. KeyError bila file tidak ada."""
    b = (bahasa or "").strip().lower()
    if b in _CACHE:
        return _CACHE[b]
    jalur = FOLDER_DATA / f"{b}.json"
    dok = json.loads(jalur.read_text(encoding="utf-8"))
    peta_frasa: dict[str, str] = {}
    peta_kata: dict[str, str] = {}
    for e in dok.get("entri", []):
        kunci = _norm(_inti(e["frasa"]))
        if not kunci:
            continue
        # entri satu kata -> peta kata (fallback); sisanya -> peta frasa
        if len(kunci.split()) == 1:
            peta_kata.setdefault(kunci, e["id"])
        else:
            peta_frasa.setdefault(kunci, e["id"])
    muat = {"frasa": peta_frasa, "kata": peta_kata, "meta": dok}
    _CACHE[b] = muat
    return muat


def _norm(teks: str) -> str:
    """Huruf kecil + spasi dirapatkan + tanda baca tepi dibuang."""
    t = (teks or "").strip().lower()
    t = re.sub(r"\s+", " ", t)
    return t


def _inti(kunci: str) -> str:
    """Inti kata tanpa tanda baca di tepi ('Apa khabar?' -> 'apa khabar')."""
    m = _RE_TEPI.match(kunci.strip())
    return m.group(2) if m else ""


def terjemah_latin_id(teks: str, bahasa: str) -> dict:
    """Terjemahkan teks Latin SEA ke Bahasa Indonesia via kamus frasa.

    Offline penuh. Frasa yang tidak ada dibiarkan utuh (tidak dikarang).
    """
    b = (bahasa or "").strip().lower()
    daftar = daftar_bahasa()
    if b not in daftar:
        return {
            "status": "bahasa_tidak_didukung",
            "teks": teks or "",
            "alasan": (f"bahasa '{bahasa}' tidak didukung; "
                       f"tersedia: {', '.join(daftar) or '(data kosong)'}"),
        }
    if not (teks or "").strip():
        return {"status": "kosong", "teks": "", "alasan": "teks kosong"}

    kamus = muat_kamus(b)
    peta_frasa, peta_kata = kamus["frasa"], kamus["kata"]
    maks_kata = max((len(k.split()) for k in peta_frasa), default=1)

    # potongan asli dipertahankan (termasuk tanda baca) utk rekonstruksi
    potongan = []
    for m in _RE_POTONGAN.finditer(teks):
        core = _norm(_inti(m.group(0)))
        potongan.append({"asli": m.group(0), "core": core, "netral": not core})

    hasil: list[str] = []
    belum: list[str] = []
    cocok = 0
    jumlah = 0
    i = 0
    while i < len(potongan):
        p = potongan[i]
        if p["netral"]:                      # tanda baca lepas -> lewat apa adanya
            hasil.append(p["asli"])
            i += 1
            continue
        jumlah += 1
        # --- pass 1: LONGEST-MATCH frasa (>=2 kata) ---
        ketemu = None
        panjang = min(maks_kata, len(potongan) - i)
        for L in range(panjang, 1, -1):
            span = potongan[i:i + L]
            if any(s["netral"] for s in span):
                continue
            kunci = " ".join(s["core"] for s in span)
            if kunci in peta_frasa:
                ketemu = (L, peta_frasa[kunci])
                break
        # --- pass 2: fallback kata-per-kata (entri satu kata) ---
        if ketemu is None and p["core"] in peta_kata:
            ketemu = (1, peta_kata[p["core"]])
        if ketemu is None:
            # tak ada di kamus -> DIBIARKAN UTUH, jangan mengarang
            hasil.append(p["asli"])
            belum.append(p["asli"])
            i += 1
            continue
        L, terj = ketemu
        m_awal = _RE_TEPI.match(potongan[i]["asli"])
        m_akhir = _RE_TEPI.match(potongan[i + L - 1]["asli"])
        awal = m_awal.group(1) if m_awal else ""
        akhir = m_akhir.group(3) if m_akhir else ""
        hasil.append(f"{awal}{terj}{akhir}")
        cocok += L
        jumlah += L - 1
        i += L

    keluar = " ".join(hasil)
    dasar = {"bahasa": b, "jumlah_kata": jumlah, "cocok": cocok}
    if cocok == 0:
        return {
            "status": "tidak_ada",
            "teks": teks,
            "alasan": "frasa tidak ada di kamus",
            **dasar,
        }
    if belum:
        return {
            "status": "sebagian",
            "teks": keluar,
            "alasan": (f"{cocok} dari {jumlah} kata cocok di kamus; "
                       f"sisa dibiarkan apa adanya"),
            "belum": belum,
            **dasar,
        }
    return {"status": "aktif", "teks": keluar, "alasan": "", **dasar}


def terjemah_latin_json(teks: str, bahasa: str) -> str:
    """Versi JSON dari terjemah_latin_id (seragam dgn lirik.terjemah_json)."""
    return json.dumps(terjemah_latin_id(teks, bahasa), ensure_ascii=False)
