"""Kamus BAHASA Latin SEA (ms/tl/tet/vi) -> Bahasa Indonesia. OFFLINE, tanpa LLM.

Struktur data menyerupai buku kamus — per bahasa satu file
`frasa/bank-kata/<bahasa>/bank.json` (BANK KATA bersama, satu titik setor)
dengan dua bagian utama:
  * `kamus_dasar` : kepala kata (kata dasar), terurut alfabetis seperti buku kamus
                    -> entri {"kata", "arti", "sumber", "asal"[, "catatan"]}
  * `frasa_umum`  : frasa/ungkapan sehari-hari, juga terurut alfabetis
                    -> entri {"frasa", "id", "sumber", "asal"[, "catatan"]}
  * `kata_serap_*` (opsional, mis. `kata_serap_portugis` / `kata_serap_spanyol`):
                    padanan kata tunggal untuk teks campur / code-switching
                    -> entri {"kata", "arti"[, "catatan"]}
  + meta: judul_kamus, sumber_dan_lisensi (per sumber), catatan_cakupan,
          tanggal_kurasi.

Tag `asal` menandai asal kata: "austronesia" | "portugis" | "spanyol" |
"campuran" (tl memakai "spanyol"). Tag dipakai untuk audit & antrean
verifikasi penutur (lihat `bank-kata/daftar_verifikasi.py`), bukan untuk
lookup.

Prinsip operator: semua isi kamus dalam bahasa manusia — terjemahan Indonesia
yang mengalir dan AKURAT, bukan kata-per-kata kaku, dan tidak mengarang entri.

API utama: terjemah_latin_id(teks, bahasa) -> dict konsisten dgn lirik.terjemah_id()
  status: "aktif"             -> seluruh terjemahan ketemu
          "sebagian"          -> sebagian cocok; sisanya dibiarkan utuh
                                 dan ditandai pada kunci "belum"
          "tidak_ada"         -> tak ada satupun cocok
          "bahasa_tidak_didukung" -> daftar bahasa tersedia di "alasan"
          "kosong"            -> teks kosong/putih

Mekanisme (tanpa jaringan, tanpa dependensi eksternal):
  1. normalisasi: huruf kecil + spasi dirapatkan; tanda baca di tepi kata
     dipisahkan supaya "Apa khabar?" == "apa khabar".
  2. LONGEST-MATCH dulu: frasa terpanjang (>=2 kata) yang cocok menang atas
     frasa lebih pendek pada posisi yang sama.
  3. fallback KATA-PER-KATA: kata tersisa dicoba terhadap `kamus_dasar`.
  4. KATA CAMPUR: bila tetap tidak ketemu, kata dicoba ke bagian
     `kata_serap_*` (padanan code-switching PT/ES -> Indonesia) SEBELUM
     memutuskan "tidak diterjemahkan".
  5. sisanya DIBIARKAN UTUH (jangan mengarang) + ditandai pada "belum".
  6. transparansi: kunci "entri_dipakai" mencantumkan entri kamus yang benar-
     benar dipakai (kata sumber -> arti Indonesia); padanan dari `kata_serap_*`
     ditandai "sumber": "kata_serap".

Data: frasa/bank-kata/<bahasa>/bank.json (bank kata bersama, di luar folder ini).
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

FOLDER_BANK = Path(__file__).resolve().parent.parent / "bank-kata"
# alias lama (dipakai sebelum struktur bank-kata ada)
FOLDER_DATA = FOLDER_BANK

# cache per bahasa: {"frasa": {kunci: id}, "kata": {kunci: id}, "meta": {...}}
_CACHE: dict[str, dict] = {}

# pemisah kata: spasi/tab/newline (input dipecah per potongan tanpa spasi)
_RE_POTONGAN = re.compile(r"\S+")
# tepi kata yang bukan huruf/angka -> dipisahkan dari inti kata
_RE_TEPI = re.compile(r"^([^\w]*)(.*?)([^\w]*)$", re.UNICODE)


def kunci_urut(kata: str) -> tuple[str, str]:
    """Kunci pengurutan alfabetis gaya buku kamus.

    Urut berdasarkan huruf dasarnya saja (diakritik diabaikan) supaya
    "cá" < "chả" < "cơm" dan "a" < "á" tidak melompat ke huruf lain.
    Huruf kecil/ besar diseragamkan. Mengembalikan (huruf_dasar, asli).
    """
    asli = (kata or "").strip().lower()
    dasar = unicodedata.normalize("NFD", asli)
    dasar = "".join(c for c in dasar if not unicodedata.combining(c))
    return (dasar, asli)


def jalur_bank(bahasa: str) -> Path:
    """Jalur file bank satu bahasa: frasa/bank-kata/<bahasa>/bank.json."""
    return FOLDER_BANK / (bahasa or "").strip().lower() / "bank.json"


def daftar_bahasa() -> list[str]:
    """Kode bahasa yang tersedia (terurut), dari folder bank-kata."""
    if not FOLDER_BANK.is_dir():
        return []
    return sorted(p.parent.name for p in FOLDER_BANK.glob("*/bank.json"))


def muat_kamus(bahasa: str) -> dict:
    """Muat + cache kamus satu bahasa dari bank-kata. KeyError bila tidak ada.

    `kamus_dasar` (kata -> arti) dan `frasa_umum` (frasa -> id) digabung menjadi
    dua peta lookup; entri satu kata masuk peta kata, entri >=2 kata masuk peta
    frasa. Peta frasa diisi belakangan supaya kepala kata menang untuk kata
    tunggal yang kebetulan sama.

    Bagian opsional `kata_serap_*` (nama bagian berawalan "kata_serap") masuk
    peta `serap` — dipakai paling akhir oleh `terjemah_latin_id` untuk kata
    campur/code-switching yang tidak ada di kamus_dasar.
    """
    b = (bahasa or "").strip().lower()
    if b in _CACHE:
        return _CACHE[b]
    jalur = jalur_bank(b)
    dok = json.loads(jalur.read_text(encoding="utf-8"))
    peta_frasa: dict[str, str] = {}
    peta_kata: dict[str, str] = {}
    peta_serap: dict[str, str] = {}

    def _tambah(kunci: str, terj: str) -> None:
        k = _norm(_inti(kunci))
        if not k or not (terj or "").strip():
            return
        if len(k.split()) == 1:
            peta_kata.setdefault(k, terj)
        else:
            peta_frasa.setdefault(k, terj)

    for e in dok.get("kamus_dasar", []):
        _tambah(e.get("kata", ""), e.get("arti", ""))
    for e in dok.get("frasa_umum", []):
        _tambah(e.get("frasa", ""), e.get("id", ""))
    for e in dok.get("entri", []):          # kompatibilitas skema lama
        _tambah(e.get("frasa", ""), e.get("id", ""))

    # kata_serap_* : padanan kata campur/code-switching -> peta `serap`
    for nama, isi in dok.items():
        if not str(nama).startswith("kata_serap") or not isinstance(isi, list):
            continue
        for e in isi:
            if not isinstance(e, dict):
                continue
            k = _norm(_inti(str(e.get("kata", ""))))
            terj = str(e.get("arti", "")).strip()
            if k and terj:
                peta_serap.setdefault(k, terj)

    muat = {"frasa": peta_frasa, "kata": peta_kata, "serap": peta_serap,
            "meta": dok}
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
    """Terjemahkan teks Latin SEA ke Bahasa Indonesia via kamus bahasa.

    Offline penuh. Frasa/kata yang tidak ada dibiarkan utuh (tidak dikarang).
    Urutan lookup: frasa_umum (longest-match) -> kamus_dasar -> `kata_serap_*`
    (kata campur/code-switching) -> biarkan utuh.
    Kunci `entri_dipakai` berisi daftar {"kata", "arti"[, "sumber"]} yang
    benar-benar dipakai dari kamus (transparansi), terurut sesuai urutan kata;
    padanan `kata_serap_*` bertanda "sumber": "kata_serap".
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
    peta_serap = kamus.get("serap", {})   # kata campur (kata_serap_*), paling akhir
    maks_kata = max((len(k.split()) for k in peta_frasa), default=1)

    # potongan asli dipertahankan (termasuk tanda baca) utk rekonstruksi
    potongan = []
    for m in _RE_POTONGAN.finditer(teks):
        core = _norm(_inti(m.group(0)))
        potongan.append({"asli": m.group(0), "core": core, "netral": not core})

    hasil: list[str] = []
    belum: list[str] = []
    dipakai: list[dict] = []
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
                ketemu = (L, peta_frasa[kunci], kunci)
                break
        # --- pass 2: fallback kata-per-kata (kamus_dasar / entri satu kata) ---
        if ketemu is None and p["core"] in peta_kata:
            ketemu = (1, peta_kata[p["core"]], p["core"])
        # --- pass 3: kata campur (kata_serap_*) sebelum menyatakan tak ada ---
        dari_serap = False
        if ketemu is None and p["core"] in peta_serap:
            ketemu = (1, peta_serap[p["core"]], p["core"])
            dari_serap = True
        if ketemu is None:
            # tak ada di kamus -> DIBIARKAN UTUH, jangan mengarang
            hasil.append(p["asli"])
            belum.append(p["asli"])
            i += 1
            continue
        L, terj, kunci = ketemu
        m_awal = _RE_TEPI.match(potongan[i]["asli"])
        m_akhir = _RE_TEPI.match(potongan[i + L - 1]["asli"])
        awal = m_awal.group(1) if m_awal else ""
        akhir = m_akhir.group(3) if m_akhir else ""
        # jangan gandakan tanda baca yang sudah ada di terjemahan
        # ("Ita nia naran saida?" -> "siapa namamu?", bukan "siapa namamu??")
        if akhir and terj.endswith(akhir):
            akhir = ""
        if awal and terj.startswith(awal):
            awal = ""
        hasil.append(f"{awal}{terj}{akhir}")
        entri_dipakai = {"kata": kunci, "arti": terj}
        if dari_serap:
            entri_dipakai["sumber"] = "kata_serap"
        dipakai.append(entri_dipakai)
        cocok += L
        jumlah += L - 1
        i += L

    keluar = " ".join(hasil)
    dasar = {"bahasa": b, "jumlah_kata": jumlah, "cocok": cocok,
             "entri_dipakai": dipakai}
    if cocok == 0:
        return {
            "status": "tidak_ada",
            "teks": teks,
            "alasan": "kata/frasa tidak ada di kamus",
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
