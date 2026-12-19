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
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

SONGID = Path(r"C:\Users\STAR Corps\Documents\song-id")
if str(SONGID) not in sys.path:
    sys.path.insert(0, str(SONGID))

try:
    import engines as E  # noqa: E402
except ImportError:
    E = None  # modul eksternal [alat ukur] opsional — jalur inti tak membutuhkannya

HASIL_DIR = Path(__file__).resolve().parents[1] / "hasil"
CACHE_DIR = HASIL_DIR / "cache"
_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
       "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


class GagalJaringan(RuntimeError):
    """Fetch Genius GAGAL (jaringan putus / server menolak) — BUKAN
    'data memang tidak ada'. Dipisah tegas supaya bench tidak pernah
    diam-diam menghasilkan sampel kecil (laporan 2026-12-10: fetch
    senyap -> jumlah lagu antar run berfluktuatif tanpa penanda)."""


# ---------------------------------------------------------- cache fetch ----
# Kenapa: hasil pencarian/lirik Genius BERUBAH tiap run (urutan hasil
# bergeser) sehingga jumlah lagu per bahasa ikut berfluktuatif (vi/ru/th)
# padahal kode tidak diubah -> bench tidak reproduktif. Cache mentah
# (hit pencarian per query + lirik per URL) membuat run kedua IDENTIK;
# PAIRING tetap dihitung ulang tiap run supaya perbaikan aturan langsung
# terukur (cache menyimpan DATA, bukan keputusan).
_FETCH_GAGAL: list[dict] = []
_FETCH_Q = ""
_KODE_CACHE: str | None = None
_CACHE_AKTIF = False
_REFRESH = False
_LAMA: dict = {"cari": {}, "lirik": {}}
_BARU: dict = {"cari": {}, "lirik": {}}
_PROBE: tuple = (None, 0.0)          # (bool|None, waktu detik)


def set_refresh(refresh: bool) -> None:
    """--refresh: paksa fetch ulang (tulis juga menimpa cache lama)."""
    global _REFRESH
    _REFRESH = bool(refresh)


def fetch_gagal() -> list[dict]:
    """Kegagalan fetch pada bahasa yang sedang berjalan (-> INCOMPLETE)."""
    return list(_FETCH_GAGAL)


def mulai_seed(q: str) -> None:
    """Ikat kegagalan fetch berikutnya ke seed q (dipanggil per seed)."""
    global _FETCH_Q
    _FETCH_Q = q or ""


def _catat_fetch(alasan: str) -> None:
    if len(_FETCH_GAGAL) < 500:
        _FETCH_GAGAL.append({"q": _FETCH_Q, "alasan": alasan[:220]})


def mulai_bahasa(kode: str | None, refresh: bool | None = None) -> None:
    """Aktifkan cache fetch per bahasa + reset pencatat kegagalan.
    Dipanggil otomatis oleh jalankan(); bench_tool memanggilnya manual.
    Tanpa pemanggilan ini (pemakaian lama) fetch tetap jalan langsung
    tanpa cache — perilaku lama terpelihara."""
    global _KODE_CACHE, _CACHE_AKTIF, _REFRESH, _LAMA, _BARU, _PROBE, _FETCH_Q
    selesai_bahasa()
    _KODE_CACHE, _CACHE_AKTIF = kode, kode is not None
    if refresh is not None:
        _REFRESH = bool(refresh)
    _FETCH_GAGAL.clear()
    _FETCH_Q = ""
    _PROBE = (None, 0.0)
    _LAMA, _BARU = {"cari": {}, "lirik": {}}, {"cari": {}, "lirik": {}}
    if kode:
        try:                        # muat cache lama (untuk baca & gabung saat refresh)
            data = json.loads((CACHE_DIR / f"{kode}.json").read_text(encoding="utf-8"))
            _LAMA = {"cari": data.get("cari", {}) or {},
                     "lirik": data.get("lirik", {}) or {}}
        except (OSError, ValueError):
            _LAMA = {"cari": {}, "lirik": {}}   # tak ada / rusak -> anggap kosong


def selesai_bahasa() -> None:
    """Tulis cache bahasa aktif (atomik) ke hasil/cache/<kode>.json."""
    global _KODE_CACHE, _CACHE_AKTIF
    if not (_CACHE_AKTIF and _KODE_CACHE):
        _KODE_CACHE, _CACHE_AKTIF = None, False
        return
    cari = dict(_LAMA.get("cari", {}))
    cari.update(_BARU.get("cari", {}))
    lirik = dict(_LAMA.get("lirik", {}))
    lirik.update(_BARU.get("lirik", {}))
    if cari or lirik:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        tuju = CACHE_DIR / f"{_KODE_CACHE}.json"
        tmp = CACHE_DIR / f".{_KODE_CACHE}.json.tmp"
        tmp.write_text(json.dumps({"kode": _KODE_CACHE, "cari": cari,
                                   "lirik": lirik}, ensure_ascii=False),
                       encoding="utf-8")
        os.replace(tmp, tuju)       # atomik — aman kalau bench lain jalan paralel
    _KODE_CACHE, _CACHE_AKTIF = None, False


def _jaringan_ok() -> bool:
    """Probe endpoint pencarian Genius: membedakan 'jaringan putus' dari
    'memang tidak ada hasil' — E._genius_search menelan exception dan
    mengembalikan [] untuk keduanya. Hasil di-cache per run: False
    bertahan sampai run selesai (fetch berikutnya tidak perlu timeout
    lagi), True kedaluwarsa30 dtk."""
    global _PROBE
    val, ts = _PROBE
    if val is not None and (val is False or time.time() - ts < 30):
        return val
    ok = False
    for url in ("https://genius.com/api/search?q=probe&per_page=1",
                "https://api.genius.com/search?q=probe&per_page=1"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": _UA})
            with urllib.request.urlopen(req, timeout=10) as r:
                ok = (getattr(r, "status", 200) or 200) < 500
        except urllib.error.HTTPError as e:
            # server MERESPONS -> jaringan hidup; 403/429 = server menolak
            # permintaan kita -> tetap dianggap fetch gagal
            ok = e.code < 400 or e.code not in (403, 429)
        except Exception:      # noqa: BLE001 — probe tak boleh pernah menjatuhkan bench
            ok = False
        if ok:
            break
    _PROBE = (ok, time.time())
    return ok


def _probe_url(url: str) -> str:
    """'ok' | 'data' (server menjawab tapi halaman tak ada) | 'gagal'.
    Dipakai saat lirik kosong: jaringan putus -> INCOMPLETE, halaman
    memang tanpa lirik -> bukan kegagalan fetch."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": _UA})
        with urllib.request.urlopen(req, timeout=10) as r:
            kode = getattr(r, "status", 200) or 200
    except urllib.error.HTTPError as e:
        return "data" if e.code in (404, 410) else "gagal"
    except Exception:      # noqa: BLE001 — probe tak boleh pernah menjatuhkan bench
        return "gagal"
    if kode in (404, 410):
        return "data"
    return "ok" if kode < 400 else "gagal"


def _cari_hit(q: str, per: int = 15) -> list:
    """E._genius_search + lapis cache + deteksi jaringan putus.
    [] karena jaringan -> GagalJaringan (bukan hasil kosong biasa)."""
    kunci = f"{per}:{q}"
    if _CACHE_AKTIF and not _REFRESH and kunci in _LAMA["cari"]:
        return _LAMA["cari"][kunci]
    hits = E._genius_search(q, per=per) or []
    if not hits and not _jaringan_ok():
        _catat_fetch(f"pencarian Genius gagal (jaringan putus): {q}")
        raise GagalJaringan(f"jaringan putus saat pencarian '{q}'")
    if _CACHE_AKTIF:
        _BARU["cari"][kunci] = hits
    return hits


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


def _potongan_aksara(teks: str) -> list[str]:
    """Kata-kata teks (>=2 huruf) terpisah batas baca/pemisah DAN batas
    aksara ASCII/non-ASCII — 'abc周' -> ['abc', '周'].

    Pemisah dihitung per KATEGORI Unicode (L/M/N = huruf/penanda/angka),
    BUKAN regex \\w: matra Devanagari (ु ि े …) berkategori Mn sehingga
    r'[^\\w]+' memotong 'तुम' jadi 'त','م' dan seluruh potongan aksara
    India hilang diam-diam (bukti 2026-12-10)."""
    potongan: list[str] = []
    buf = ""
    for c in (teks or ""):
        if unicodedata.category(c)[0] in ("L", "M", "N"):
            buf += c
        elif buf:
            potongan.append(buf)
            buf = ""
    if buf:
        potongan.append(buf)
    out: list[str] = []
    for tok in potongan:
        for bagian in re.findall(r"[A-Za-z0-9_]+|[^\x00-\x7F]+", tok):
            if len(bagian) >= 2:
                out.append(bagian.lower())
    return out


_RE_TERJEMAH = re.compile(
    r"\b(?:auf\s+deutsch|deutsch|english\s+version|in\s+english|versione|"
    r"versión|versão|versione\s+italiana|français|franceza|na\s+russkom|"
    r"русская|한국어|日本語|中文版|përkthim|shqip|subtitulado|"
    r"lyric\s+translation|in\s+hindi|in\s+tamil)\b", re.IGNORECASE)


_RE_VARIAN = re.compile(
    r"\b(?:remix(?:ed)?|rmx|remaster(?:ed)?|parodie|parody|mashup|medley|live|"
    r"cover|demo|acoustic|instrumental|karaoke|edit(?:ed)?|re-?rub|"
    r"sped\s*up|speed\s*up|slowed|nightcore|unplugged|session|version|ver)\b",
    re.IGNORECASE)


def _norm_judul(t: str) -> str:
    """Judul dinormalisasi utk pencocokan pasangan bench (tier terakhir):
    buang SEMUA grup kurung/siku '(Diplo Remix)' '[Remastered]', marker
    feat./ft., varian (remix/remaster/live/…), dash, dan tanda baca —
    huruf semua aksara dipertahankan. Contoh:
    'Song (feat. X) - Remastered' -> 'song x'."""
    t = (t or "").lower()
    t = re.sub(r"[\(\[][^\)\]]*[\)\]]", " ", t)
    t = re.sub(r"\b(?:feat|ft|featuring)\b\.?", " ", t)
    t = _RE_VARIAN.sub(" ", t)
    t = "".join(c if unicodedata.category(c)[0] in ("L", "N") else " " for c in t)
    return re.sub(r"\s+", " ", t).strip()


def _relevance_ketat(query: str, title: str, artist: str = "") -> float:
    """Relevansi KETAT utk fallback pasangan bench pada query BERAKSARA.

    E._relevance memakai rasio karakter utk query non-Latin: judul panjang
    yang kebetulan memuat SEMUA huruf query mendapat skor ~1.0 — bukti
    2026-12-10, seed ru "Время и Стекло Наше Лето" salah pasang dengan
    "последняя весна демо телефон вер 0.1" (1.0 vs 0.0) sehingga recall
    campur ru berisi angka palsu.

    Ganti dgn PENCOCOKAN POTONGAN AKSARA: SEMUA potongan kata query
    (artist + judul) harus muncul di judul+artis kandidat (spasi diabaikan,
    urutan bebas — seed '周杰倫 晴天' cocok dgn judul '晴天 (Sunny Day)' +
    artis '周杰倫'). Query Latin tetap E._relevance (perilaku lama)."""
    if not any(ord(c) > 127 and c.isalpha() for c in query or ""):
        return E._relevance(query, title, artist)
    pot = _potongan_aksara(strip_diacritics(query))
    if not pot:
        return E._relevance(query, title, artist)
    tgt = re.sub(r"\s+", "",
                 strip_diacritics(f"{title or ''} {artist or ''}")).lower()
    return 1.0 if all(p in tgt for p in pot) else 0.0


def cari_entri(q: str):
    """-> (hit_rom, hit_asli). Asli = entri non-roman yang BUKAN terjemahan,
    diprioritaskan yang judulnya sama dengan judul roman (tanpa ' (Romanized)').
    Fallback: kalau tak ada entri roman di hasil pertama, cari lagi dengan
    kata kunci 'romanized' ditambahkan."""
    hits = _cari_hit(q, per=15)
    if not any(("roman" in (((h.get("result") or {}).get("primary_artist") or {}).get("name") or "").lower())
               or ("romanized" in (((h.get("result") or {}).get("title") or "").lower()))
               for h in hits if h.get("result")):
        hits = hits + _cari_hit(q + " romanized", per=15)
    rom = None
    kandidat_asli: list[tuple[float, dict]] = []
    for h in hits:
        res = h.get("result") or {}
        t = res.get("title") or ""
        a = ((res.get("primary_artist") or {}).get("name") or "")
        if E._is_translation(t, a) or _RE_TERJEMAH.search(f"{t} {a}"):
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
        # Tier NORMALISASI (2026-12-10): marker (feat./ft.), grup
        # '[Remix]', '- Remastered' dan dash akhir dibuang dari KEDUA sisi
        # sebelum dibandingkan — dipakai HANYA kalau tier ff96dd3 (suffix
        # versi) tidak menemukan pasangan, supaya angka lama tidak berubah.
        if asli is None:
            nb = _norm_judul(base_tanpa or base)
            if nb:
                for fungsi in (lambda t: t == nb, lambda t: nb in t or t in nb):
                    for (sc, h), t_mentah in zip(kandidat_asli, judul_kandidat):
                        if fungsi(_norm_judul(t_mentah)):
                            asli = h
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
        dasar = strip_diacritics(base or q).lower()   # tanpa judul roman -> query
        # Pemisah Unicode (bukan [^a-z0-9]): seed beraksara (Cyrillic/Hanzi/
        # Hangul/…) dulu selalu menghasilkan kata=[] sehingga fallback cuma
        # bergantung skor relevansi — dan skor utk query non-Latin terlalu
        # lunak (lihat _relevance_ketat).
        kata = [w for w in re.split(r"[^\w]+", dasar) if len(w) > 2]
        # Urut skor relevansi (skor KETAT dulu utk query beraksara), lalu
        # kandidat pertama yang LOLOS gerbang menang. Iterasi aman selama
        # gerbangnya ketat — gerbang lama (E._relevance rasio-karakter)
        # terlalu lunak utk aksara dan membuat kandidat lemah menang
        # sebelum blok pencarian KEDUA (bukti regresi ko 0.944 -> 0.842).
        def _kunci_urut(x):
            jud = (((x[1].get("result") or {}).get("title")) or "")
            art = (((x[1].get("result") or {}).get("primary_artist") or {}).get("name") or "")
            if any(ord(c) > 127 and c.isalpha() for c in base or q):
                return -_relevance_ketat(base or q, jud, art)   # aksara: skor ketat
            return -E._relevance(q, jud, art)   # Latin: urutan lama persis
        kandidat_asli.sort(key=_kunci_urut)
        # Buang kandidat VARIAN (remix/parodie/mashup/live/…): bench harus
        # mempasangkan dgn rekaman ASLI. Tanpa ini, urutan skor ketat
        # menjadikan '…(강남스타일) PARODIE' kandidat[0] utk seed Gangnam dan
        # recall manusia ko anjlok 0.944 -> 0.016 (bukti 2026-12-10).
        kandidat_bersih = [x for x in kandidat_asli
                           if not _RE_VARIAN.search(
                               (x[1].get("result") or {}).get("title") or "")]
        # HANYA kandidat teratas yang dinilai (perilaku lama): kalau ditolak,
        # blok pencarian KEDUA (judul roman) jadi jaring pengaman. Menilai
        # SEMUA kandidat membuat kata umum ('летo' di 'Прощай, лето!') lolos
        # dan menghasilkan pasangan salah (bukti regresi ko/ru/hi 2026-12-10).
        if kandidat_bersih:
            sc, cand = kandidat_bersih[0]
            judul_raw = ((((cand.get("result") or {}).get("title")) or "")).lower()
            judul_n = strip_diacritics(_judul_dasar(judul_raw))
            cocok = any(w in judul_n for w in kata) if kata else False
            # Relevansi diukur terhadap judul ROMAN, bukan terhadap seed: tanpa ini
            # seed "BTS Dynamite" menerima original "BTS - Dynamite (Përkthim në
            # Shqip)" untuk lagu roman YANG BERBEDA (BIG Naughty) -> diff jadi
            # sampah dan recall manusia ko anjlok (bukti 2026-12-10).
            sc_judul = _relevance_ketat(base or q, judul_raw,
                                        (((cand.get("result") or {}).get("primary_artist") or {})
                                         .get("name") or ""))
            beraksara = any(ord(c) > 127 and c.isalpha() for c in base or q)
            # Query beraksara: HANYA pencocokan potongan aksara (sc_ketat
            # mengembalikan 1.0/0.0) — 'cocok' lewat kata Latin umum ('psy')
            # pernah meloloskan '…ROFLmix' utk seed Gangnam (0.944 -> 0.806).
            # Query Latin: gerbang lama (skor E._relevance ATAU kata judul).
            if sc_judul >= 0.75 or (cocok and not beraksara):
                asli = cand
    # Pencarian KEDUA memakai judul ROMAN sendiri (bukan seed): seed yang
    # "kabur" (mis. "BTS Dynamite" menemukan lagu roman lain) tak boleh
    # menentukan pasangan, dan "… (Gangnam Style) (Romanized)" perlu original
    # "Gangnam Style" yang tak selalu ada di hasil pencarian seed.
    if asli is None and base and rom is not None:
        try:
            hits2 = _cari_hit(base, per=15)
        except Exception:
            hits2 = []          # gagal -> sudah dicatat sebagai fetch GAGAL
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
    if _CACHE_AKTIF and not _REFRESH and url in _LAMA["lirik"]:
        return _LAMA["lirik"][url]
    try:
        txt = E._genius_page_lyrics(url)
    except Exception:
        txt = ""
    if txt:
        if _CACHE_AKTIF:
            _BARU["lirik"][url] = txt
        return txt
    # kosong -> bedakan jaringan putus (INCOMPLETE) dari halaman yang
    # memang tanpa lirik (bukan kegagalan fetch)
    if _probe_url(url) == "gagal":
        _catat_fetch(f"unduh lirik gagal (jaringan putus): {url}")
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
    """Jalankan satu bahasa: seed -> (roman manusia, asli) -> diff -> agregat.
    Cache fetch (hasil/cache/<kode>.json) dibuka ditutup di sini — flush
    tetap terjadi walau ada exception (finally)."""
    mulai_bahasa(bahasa["kode"])
    try:
        return _jalankan_isi(bahasa)
    finally:
        selesai_bahasa()


def _jalankan_isi(bahasa: dict) -> dict:
    kode = bahasa["kode"]
    laporan = {"kode": kode, "nama": bahasa["nama"],
               "aksara": bahasa.get("aksara", ""),
               "catatan": bahasa.get("catatan", ""),
               "seed": bahasa.get("seeds", []),
               "gaya_manusia": [], "diff": [], "lewati": []}
    for q in bahasa.get("seeds", []):
        mulai_seed(q)                    # kegagalan fetch terikat ke seed ini
        try:
            rom, asli = cari_entri(q)
        except Exception as e:
            alasan = (str(e) if isinstance(e, GagalJaringan)
                      else f"pencarian: {e}")
            laporan["lewati"].append({"q": q, "alasan": alasan[:120]})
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
    # Kegagalan fetch -> penanda INCOMPLETE di ringkasan (2026-12-10):
    # jaringan putus tidak boleh disajikan sebagai angka valid.
    laporan["fetch_gagal"] = fetch_gagal()
    return laporan


def simpan(laporan: dict) -> Path:
    HASIL_DIR.mkdir(exist_ok=True)
    p = HASIL_DIR / f"{laporan['kode']}.json"
    p.write_text(json.dumps(laporan, ensure_ascii=False, indent=2), encoding="utf-8")
    return p
