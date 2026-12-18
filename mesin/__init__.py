# -*- coding: utf-8 -*-
"""frasa — romanisasi & terjemahan offline, sadar-bahasa (API ala anyascii).

Pemakaian::

    from kataid import romanize, translate

    romanize("プロバシ")          -> "puraibashii"   # otomatis deteksi skrip
    romanize("프라이버시", "ko")   -> "peuraibeosi"
    translate("saya makan nasi", "id", "ja")  -> "私 は 食べる"

Bedanya dengan anyascii: anyascii = transliterasi PER-KARAKTER (tabel Unicode,
tanpa tahu bahasa). frasa = pembacaan SADAR-BAHASA (kanji->kana, pinyin, RTGS,
iuliia) + terjemahan rute bank kata. Untuk teks campuran tanpa kode bahasa,
``romanize(text)`` memilih backend per skrip — perilaku terdekat anyascii.

Data terjemahan: folder `kamus/` repo. Saat terpasang sbg paket, arahkan env
``FRASA_DATA`` ke folder yang memuat ``kamus/`` (mis. clone repo). Romanisasi
berdiri sendiri tanpa data apa pun (tabel tertanam + pustaka opsional lazy).
"""
import os

__version__ = "1.1.0"

# Impor lazy: mesin berat [terjemahan memuat bank] baru disentuh saat dipanggil.
__all__ = ["romanize", "romanisasi", "translate", "terjemah",
           "tokenisasi", "__version__"]


def _modul():
    try:
        from . import terjemahan as T
    except ImportError:                      # dipakai sbg modul flat
        import terjemahan as T
    return T


def romanize(text: str, kode: str = None) -> str:
    """Romanisasi satu baris -> aksara Latin. ``kode`` = ja/zh/ko/th/ru/vi/...

    Tanpa ``kode``: deteksi skrip per token [moda paling dekat anyascii].
    Bahasa Latin lolos utuh [diakritik dijaga]."""
    T = _modul()
    if kode:
        return T.romanisasi_baris(text, kode)
    # deteksi per skrip: campuran -> jalan per bahasa dominan per segmen
    keluar = []
    segmen, seg_kode = [], None
    for ch in text:
        k = _deteksi(ch)
        if k != seg_kode and segmen:
            keluar.append(T.romanisasi_baris("".join(segmen), seg_kode or "id"))
            segmen = []
        seg_kode = k or seg_kode
        segmen.append(ch)
    if segmen:
        keluar.append(T.romanisasi_baris("".join(segmen), seg_kode or "id"))
    return " ".join(x for x in keluar if x) if len(keluar) > 1 else (keluar[0] if keluar else "")


def _deteksi(ch: str):
    o = ord(ch)
    if 0x3040 <= o <= 0x30FF or 0x4E00 <= o <= 0x9FFF:
        return "ja"          # kana pasti ja; kanji -> jalur bacaan ja
    if 0xAC00 <= o <= 0xD7AF:
        return "ko"
    if 0x0E00 <= o <= 0x0E7F:
        return "th"
    if 0x0400 <= o <= 0x04FF:
        return "ru"
    if 0x0E80 <= o <= 0x0EFF:
        return "lo"
    if 0x1000 <= o <= 0x109F:
        return "my"
    if 0x1780 <= o <= 0x17FF:
        return "km"
    return None


def translate(teks: str, kode: str, target: str = "id", gaya: str = None) -> str:
    """Terjemahan offline rute bank kata [14 bahasa]. Butuh data kamus
    [FRASA_DATA bila terpasang sbg paket].

    gaya: register bahasa target ('baku' | 'santai' | 'gaul'); bila None
    membaca env FRASA_GAYA atau default 'baku' [gerbang uji lama utuh]."""
    return _modul().terjemahkan(teks, kode, target, gaya=gaya)


def tokenisasi(kode: str, teks: str):
    """Token per bahasa [tameng label + segmenter aksara tanpa spasi]."""
    return _modul().tokenisasi(kode, teks)


# alias gaya anyascii / Indonesia
romanisasi = romanize
terjemah = translate
