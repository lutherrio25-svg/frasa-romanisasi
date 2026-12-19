# -*- coding: utf-8 -*-
"""AUDIT POLA DASAR KALIMAT 02 [2026-12-17] — 3.592 kalimat vs HUKUM pola
kamus/02-kalimat/pola-kalimat-dunia.md.

Klasifikasi per bahasa:
  TAAT     : pola dasar bahasa itu terpenuhi menurut aturan sederhana
  MELANGGAR: pelanggaran pola JELAS terlihat dari aturan sederhana
  RAGU     : aturan sederhana tak bisa memutuskan (tanya/imperatif/kutipan/
             topikalisasi/modifikator frasa nomina/POS tak dikenal) —
             TIDAK dipaksa jadi taat/melanggar

Hukum yang diuji:
  id/ms/tet/th/lo/km/vi/en : S-P-O-K — K (keterangan) di AKHIR; keterangan
      ['di','ke','dari','pada' (id/ms) · padanan lokal] tak boleh berada DI
      ANTARA subjek dan verba
  ja/ko                    : S-K-O-P — predikat WAJIB di akhir (verba/adjektiva
      + partikel/kalimat-penutup yang sah)
  my                       : S-K-O-P + akhiran WAJIB တယ်/မယ်/ပြီ
      (varian tanya/sopan: လား/မလား/ပါ …)
  zh                       : S-Waktu-Tempat-P-O — penanda waktu HARUS sebelum P
  ru                       : S-P-O-K [fleksibel, kasus] — longgar
  tl                       : P-S-O-K — predikat DEPAN + penanda ang/ng/sa
      (pola alternatif resmi: S-P-O dengan 'ay')

Deteksi golongan kata: mesin (tokenisasi mesin/terjemahan.py) + bank POS
kamus/04-tata-bahasa/mesin/pos-*.jsonl ['golongan'].

Tanpa menyunting file (audit read-only). Pakai:
  python laboratorium/audit/audit_pola_02.py [--semua]"""
import io, os, re, sys, json, glob, unicodedata, collections

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(R, "mesin"))

NAMA2KODE = {"indonesian": "id", "malay": "ms", "tetum": "tet", "thai": "th",
             "lao": "lo", "khmer": "km", "vietnamese": "vi", "english": "en",
             "japanese": "ja", "korean": "ko", "burmese": "my", "chinese": "zh",
             "russian": "ru", "tagalog": "tl"}
HUKUM = {"id": "S-P-O-K", "ms": "S-P-O-K", "tet": "S-P-O-K", "th": "S-P-O-K",
         "lo": "S-P-O-K", "km": "S-P-O-K", "vi": "S-P-O-K", "en": "S-P-O-K",
         "ja": "S-K-O-P", "ko": "S-K-O-P", "my": "S-K-O-P+akhiran",
         "zh": "S-Waktu-Tempat-P-O", "ru": "S-P-O-K fleksibel", "tl": "P-S-O-K"}

try:
    from terjemahan import tokenisasi as _tok_mesin
except Exception:
    _tok_mesin = None


def norm(w):
    """Kunci bank POS (NFC + strip + lower) — sama dgn mesin."""
    return unicodedata.normalize("NFC", str(w)).strip().lower()


_POS_CACHE = {}


def muat_pos(nama):
    """{kata: set(golongan)} dari 04-tata-bahasa/mesin/pos-<nama>-*.jsonl."""
    if nama in _POS_CACHE:
        return _POS_CACHE[nama]
    pos = {}
    for f in sorted(glob.glob(os.path.join(R, "kamus", "04-tata-bahasa", "mesin",
                                           "pos-%s-*.jsonl" % nama))):
        for ln in io.open(f, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            if r.get("golongan"):
                pos.setdefault(norm(r["kata"]), set()).update(r["golongan"])
    _POS_CACHE[nama] = pos
    return pos


_RE_TOK = {"ja": re.compile(r"[\u3040-\u30ff\u4e00-\u9fff\uff00-\uffef]+|[A-Za-z]+|[^\s]"),
           "ko": re.compile(r"[\uac00-\ud7af]+|[A-Za-z]+|[^\s]"),
           "my": re.compile(r"[\u1000-\u109f]+"),
           "zh": re.compile(r"[\u4e00-\u9fff]+|[A-Za-z]+"),
           "km": re.compile(r"[\u1780-\u17ff\u19e0-\u19ff]+"),
           "th": re.compile(r"[\u0e00-\u0e7f]+"),
           "lo": re.compile(r"[\u0e80-\u0eff]+")}


def tokenkan(kode, teks):
    if _tok_mesin:
        try:
            t = _tok_mesin(kode, teks)
            if t:
                return [x for x in t if x.strip()]
        except Exception:
            pass
    if kode in _RE_TOK:
        return _RE_TOK[kode].findall(teks)
    return re.findall(r"[\w'\u00c0-\u024f\u0400-\u04ff\u0100-\u017f-]+|[^\s\w]", teks)


def gol(tok, pos):
    """Golongan POS token; lepas tanda baca tepi; None bila tak dikenal."""
    t = tok.strip().strip(".,!?;:\u201c\u201d\u2018\u2019\"'()[]{}。\u3001\uff01\uff1f"
                          "\uff1b\uff1a\u300c\u300d\u300e\u300f\u2026\u00b7\u104a\u104b")
    if not t:
        return None
    g = pos.get(norm(t))
    return g


def ada(gset, *kata):
    return bool(gset) and any(k in gset for k in kata)


def cari_verba(toks, pos):
    for i, t in enumerate(toks):
        if ada(gol(t, pos), "kata kerja"):
            return i
    return None


# ---------- penanda K per bahasa SPOK [token awal frasa keterangan] ----------
K_TANDA = {
    "id": {"di", "ke", "dari", "pada"}, "ms": {"di", "ke", "dari", "pada"},
    "tet": {"iha", "husi", "ba", "tuir", "iha-nia"},
    "vi": {"\u1edf", "t\u1ea1i", "t\u1eeb", "trong", "\u0111\u1ebfn", "ngo\u00e0i",
           "tr\u00ean", "d\u01b0\u1edbi"},
    "en": {"in", "at", "from", "on", "into", "near", "during", "inside", "outside"},
    "th": {"\u0e17\u0e35\u0e48", "\u0e43\u0e19", "\u0e08\u0e32\u0e01",
           "\u0e40\u0e21\u0e37\u0e48\u0e2d", "\u0e15\u0e2d\u0e19", "\u0e1a\u0e19",
           "\u0e43\u0e15\u0e49", "\u0e43\u0e01\u0e25\u0e49"},
    "lo": {"\u0eae\u0e99\u0e48", "\u0e43\u0e19", "\u0e88\u0e32\u0e01",
           "\u0e40\u0e17\u0e34\u0e49\u0e19", "\u0e43\u0e01\u0e25\u0e49"},
    "km": {"\u1793\u17c4", "\u1798\u17b6\u1793", "\u1780\u17d2\u1793\u17bb",
           "\u179b\u17be", "\u1787\u17b6\u1798"},
}
K_WAKTU = {
    "id": {"hari", "malam", "pagi", "siang", "sore", "minggu", "bulan", "tahun",
           "kemarin", "besok", "tadi", "nanti", "sekarang", "tiba"},
    "ms": {"hari", "malam", "pagi", "minggu", "bulan", "tahun", "semalam",
           "esok", "tadi", "nanti", "sekarang"},
    "tet": {"loron", "kalan", "tempu", "ohin", "abada", "tomak"},
    "vi": {"h\u00f4m", "ng\u00e0y", "tu\u1ea7n", "th\u00e1ng", "n\u0103m",
           "s\u00e1ng", "t\u1ed1i", "chi\u1ec1u", "nay", "qua"},
    "en": {"today", "yesterday", "tomorrow", "morning", "evening", "night",
           "week", "month", "year", "monday", "now", "soon"},
    "th": {"\u0e27\u0e31\u0e19\u0e19\u0e35\u0e49", "\u0e21\u0e37\u0e48\u0e2d\u0e27\u0e32\u0e19",
           "\u0e1e\u0e23\u0e38\u0e48\u0e07\u0e19\u0e35\u0e49", "\u0e40\u0e0a\u0e49\u0e32",
           "\u0e40\u0e22\u0e47\u0e19", "\u0e04\u0e37\u0e19", "\u0e2a\u0e31\u0e1b\u0e14\u0e32\u0e2b\u0e4c",
           "\u0e40\u0e14\u0e37\u0e2d\u0e19", "\u0e1b\u0e35"},
    "lo": {"\u0ea1\u0eb7\u0ec9\u0e99\u0eb5\u0ec9", "\u0ea1\u0eb7\u0ec9\u0e27\u0eb2\u0e19",
           "\u0ea1\u0eb7\u0ec9\u0ead\u0eb7\u0ec8\u0e99", "\u0ec0\u0e0a\u0ec9\u0eb2",
           "\u0ec1\u0e25\u0e07", "\u0e84\u0eb7\u0e99"},
    "km": {"\u1791\u17c6\u1793\u17d2\u1793\u0e48\u17b8\u17d4", "\u1798\u17b7\u0e19\u17d2\u1797\u17b8",
           "\u179f\u17c6\u1787\u17ba\u178a", "\u1794\u17d2\u179a\u17bb\u1780",
           "\u179b\u17c4\u1794\u1785", "\u1799\u1794\u1789"},
}

_AKHIR_JA = ("\u307e\u3059", "\u307e\u3057\u305f", "\u307e\u305b\u3093", "\u3067\u3057\u305f",
             "\u3067\u3059", "\u3060", "\u3060\u3063\u305f", "\u305f", "\u306a\u3044",
             "\u304b\u3063\u305f", "\u307e\u3057\u3087\u3046", "\u305f\u3044", "\u3089\u3057\u3044",
             "\u305d\u3046\u3060", "\u3093\u3060", "\u306e\u3060", "\u3066\u308b", "\u3066\u3044\u308b",
             "\u3067\u304d\u308b", "\u3057\u307e\u3046", "\u304f\u3060\u3055\u3044", "\u306a\u3055\u3044",
             "\u308d\u3046", "\u3070", "\u3051\u308c\u3069", "\u3082\u306e", "\u308f\u3051")
_PART_JA = {"\u304b", "\u306d", "\u3088", "\u3055", "\u306a", "\u305e", "\u308f",
            "\u306a\u3042", "\u304b\u3044", "\u304b\u3057\u3089", "\u3082\u306e",
            "\u3060\u3051", "\u304b\u3089", "\u304c", "\u306e", "\u3092", "\u306b",
            "\u3067", "\u3068", "\u306f", "\u3082", "\u3088\u308a", "\u307e\u3067",
            "\u306a\u3069", "\u3057", "\u304b\u306a", "\u3051\u308c\u3069", "\u306e\u306b"}
_RE_HURUF = re.compile(r"[\u3040-\u30ff\u4e00-\u9fffA-Za-z\u0400-\u04ff]")


def bersih_akhir(s):
    """Buang tanda baca/format/whitespace tepi (semua aksara) — utk cek predikat."""
    s = s.strip()
    while s and (unicodedata.category(s[-1]).startswith("P") or
                 unicodedata.category(s[-1]).startswith("S") or
                 unicodedata.category(s[-1]).startswith("C") or
                 s[-1].isspace()):
        s = s[:-1]
    return s


# ---------- klasifikasi per kelompok ----------
def cek_spok(kode, teks, toks, pos):
    """S-P-O-K: K ['di','ke','dari','pada' dll] tak boleh DI ANTARA S dan P."""
    v = cari_verba(toks, pos)
    if v is None:
        return "RAGU", "verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus"
    kt = K_TANDA.get(kode, set())
    kw = K_WAKTU.get(kode, set())
    kidx, ktoken = None, None
    for i, t in enumerate(toks):
        if i >= v:
            break
        w = norm(t).strip(".,!?;:\"'")
        if w in kt or t in kt:
            nxt = norm(toks[i + 1]).strip(".,!?;:\"'") if i + 1 < len(toks) else ""
            if w in ("dari", "from") and nxt.replace(".", "").isdigit():
                continue      # 'akar kuadrat DARI 609' = modifikator frasa nomina
            kidx, ktoken = i, t
            break
    if kidx is None:
        return "TAAT", "S-P-O(-K) urut; tak ada keterangan sebelum verba"
    sidx = None
    for i, t in enumerate(toks):
        if i >= kidx:
            break
        if ada(gol(t, pos), "kata ganti", "kata benda", "kata penunjuk", "kata sandang"):
            sidx = i
            break
    kata_set = {norm(x).strip(".,!?;:\"'") for x in toks[kidx:kidx + 3]}
    waktu = bool(kata_set & kw)
    n_nomina = sum(1 for t in toks[:kidx]
                   if ada(gol(t, pos), "kata ganti", "kata benda", "kata penunjuk",
                          "kata sandang", "kata bilangan"))
    if sidx is None or waktu:
        return "RAGU", ("keterangan '%s' difronting di depan subjek / keterangan "
                        "waktu — topikalisasi lazim; tak bisa diputus" % ktoken)
    if n_nomina > 1 or kidx != sidx + 1:
        return "RAGU", ("keterangan '%s' tampak sbg modifikator frasa nomina, "
                        "bukan K klausa — tak bisa diputus" % ktoken)
    return "MELANGGAR", ("keterangan '%s' berada DI ANTARA subjek dan verba "
                         "[hukum %s: K selalu di akhir]" % (ktoken, HUKUM[kode]))


def cek_ja(toks, teks):
    asli = teks.strip()
    t = bersih_akhir(teks)
    if not t:
        return "RAGU", "kalimat kosong"
    if asli.endswith(("\u300d", "\u300f", "\"", "'")):
        return "RAGU", "kalimat kutipan — predikat ada di dalam kutipan"
    ekor = asli[-1] if asli else ""
    if ekor in "\u304b\uff1f?":
        return "TAAT", "tanya dgn \u304b di akhir — predikat tetap di akhir"
    if ekor in "\uff01!":
        return "RAGU", "imperatif/seruan — pola kalimat utuh tak bisa diputus"
    if t.endswith(("\u306a\u3044\u3067", "\u3066", "\u3067", "\u3051\u3069",
                   "\u3051\u308c\u3069", "\u304b\u3089", "\u306e\u306b", "\u3063\u3066")):
        return "RAGU", "imperatif \u3066/\u306a\u3044\u3067 atau klausa menggantung — tak bisa diputus"
    AKHIR = _AKHIR_JA + ("\u306a\u3044\u3067", "\u3044", "\u3093", "\u306a\u306e",
                         "\u3084", "\u3067\u3057\u3087\u3046", "\u3060\u308d\u3046",
                         "\u307d\u3044", "\u307f\u305f\u3044", "\u3082\u306e",
                         "\u308b", "\u308c\u308b", "\u3046", "\u3059", "\u304f",
                         "\u3050", "\u3080", "\u3076", "\u306c", "\u3064", "\u305f",
                         "\u305b\u308b", "\u3089\u308c\u308b")
    kandidat = [t]
    for p in ("\u306a\u3042", "\u306a", "\u3088", "\u306d", "\u305e", "\u308f",
              "\u3055", "\u306e", "\u3084"):
        if t.endswith(p) and len(t) > len(p):
            kandidat.append(t[:-len(p)])
            break
    if any(k.endswith(AKHIR) for k in kandidat):
        return "TAAT", "predikat di akhir [S-K-O-P]"
    akhir = None
    for x in reversed(toks):
        if any(c.isalpha() for c in x):
            akhir = x
            break
    if akhir is None:
        return "RAGU", "hanya partikel — tak ada predikat terdeteksi"
    g = gol(akhir, pos_ja)
    if ada(g, "kata kerja", "kata sifat"):
        return "TAAT", "predikat '%s' di akhir [S-K-O-P]" % akhir
    if ada(g, "kata benda", "kata ganti") or g is None:
        for x in toks:
            if x == akhir:
                continue
            xx = bersih_akhir(x)
            if ada(gol(x, pos_ja), "kata kerja") and any(xx.endswith(a) for a in AKHIR):
                return "MELANGGAR", ("verba '%s' di TENGAH & objek '%s' di akhir — "
                                     "verba wajib di akhir [S-K-O-P]" % (x, akhir))
        return "RAGU", ("predikat nomina/kopula gugur dlm wicara — tak bisa "
                        "diputus ('%s')" % akhir)
    return "RAGU", "golongan token akhir '%s' tak dikenal" % akhir


_AKHIR_KO = re.compile(r"(\uc2b5\ub2c8\ub2e4|\ub2d8\ub2c8\ub2e4|\ub2c8\ub2e4|\uc2b5\ub2c8\uae4c|"
                       r"\ub2d8\ub2c8\uae4c|\uAE4C|\ud574\uc694|\uc608\uc694|\uc774\uc5d0\uc694|\uc694|"
                       r"\ub2e4|\ub2e4\uc694|\ub124\uc694|\uc8e0|\ub098\uc694|\ub798\uc694|\ub798|\ub300|\ub370|"
                       r"\uc57c|\uc9c0|\uad6c\uc694|\uad6c\ub098|\uac70\uc6b0\ub2c8|\ub290\ub370\uc694|\uc740\ub370|"
                       r"\ub290\ub370|\uc54c\uce58|\uc624\ub824|\uc5b4\uc694|\uc5d0\uc694|\uc5ec\uc694|"
                       r"\uc55e|\uc774\uc5b4|\uc5c6\ub2e4|\uc788\ub2e4|\uaf2c|\uc778\uac00|\ub290\uac00|"
                       r"\uc77c\uae4c|\ud560\uae4c|\uc778\uac00\uc694|\uac00\uc694|\uc600\ub2e4|\uc774\uc5c8\ub2e4|"
                       r"\ud55c\ub2e4|\ub41c\ub2e4|\ubcf4\ub2e4|\uaf2c\uc694|\uc9c0\ub9cc|\ud558\uac8c|"
                       r"\ud560\uac8c\uc694|\ud560\uae4c\uc694|\ud558\uc790|\ud55c\ub2e4|"
                       r"\ub41c|\ud574|\uc57c|\uc9c0|\ub798|\ub300|\uac70\uc57c|\ub124|"
                       r"\uad6c\ub098|\uc790|\ub77c|\uac8c\uc694|\uc138\uc694|\uc2dc\uc624)$")
_JOSA_KO = re.compile(r"(\uc740|\ub294|\uc774|\uac00|\uc744|\ub97c|\uc5d0|\uc5d0\uc11c|\ub85c|\uc73c\ub85c|"
                      r"\uacfc|\uc640|\uc758|\ub3c4|\ub9cc|\ubd80\ud130|\uae4c\uc9c0|\ucc98\ub7fc|\ubcf4\ub2e4|"
                      r"\ubc16\uc5d0|\uc774\ub77c|\uc774\uc57c|\uc57c|\uc774\ub791|\ub791|\uc774\ub098|\ub098|"
                      r"\uAEDC|\uc5d0\uac8c|\ud55c\ud14c|\uAED8|\ub9c8\ub2e4)$")


def cek_ko(toks, teks):
    asli = teks.strip()
    t = bersih_akhir(teks)
    if not t:
        return "RAGU", "kalimat kosong"
    if asli.endswith(("\u300d", "\u300f", "\"", "'")):
        return "RAGU", "kalimat kutipan — predikat ada di dalam kutipan"
    ekor = asli[-1] if asli else ""
    if ekor in "\uff1f?":
        return "TAAT", "tanya [intonasi/까] — predikat tetap di akhir"
    if ekor in "\uff01!":
        return "RAGU", "imperatif/seruan — pola kalimat utuh tak bisa diputus"
    if _AKHIR_KO.search(t) or _AKHIR_KO.search(t.rsplit(",", 1)[0].rstrip()) or \
       (t and t[-1] in "\uc694\ub2d8\ud574\ub41c\uc57c\uc8e0\uc9c0\ub798\ub300\ub124"):
        return "TAAT", "predikat berakhiran baku di akhir [S-K-O-P]"
    if len(t.split()) <= 1:
        return "RAGU", "entri kata/interjeksi tunggal — bukan klausa berpola"
    if _JOSA_KO.search(t):
        return "MELANGGAR", ("kalimat berakhir dgn '%s' [nomina+partikel peran] — "
                             "verba wajib di akhir [S-K-O-P]" % _JOSA_KO.search(t).group(1))
    huruf = [x for x in toks if any(c.isalpha() for c in x)]
    if not huruf:
        return "RAGU", "token kosong"
    akhir = huruf[-1]
    g_last = gol(akhir, pos_ko)
    if ada(g_last, "kata kerja", "kata sifat", "kata bantu"):
        return "TAAT", "predikat '%s' di akhir [S-K-O-P]" % akhir
    if ada(g_last, "kata benda", "kata ganti"):
        for x in toks:
            if x == akhir:
                continue
            xx = bersih_akhir(x)
            g = gol(x, pos_ko)
            if _AKHIR_KO.search(xx) or (ada(g, "kata kerja") and not ada(g, "kata ganti")):
                return "MELANGGAR", ("predikat '%s' di TENGAH & objek '%s' di akhir — "
                                     "verba wajib di akhir [S-K-O-P]" % (x, akhir))
    return "RAGU", "akhiran predikat tak terdeteksi pada '%s'" % t[-6:]


_AKHIR_MY = ("\u1010\u101a\u103a", "\u1019\u101a\u103a", "\u1015\u103c\u102e",
             "\u101e\u100a\u103a", "\u1019\u100a\u103a", "\u101c\u102c\u1038",
             "\u1019\u101c\u102c\u1038", "\u1018\u1030\u1038", "\u1017\u102c\u1038",
             "\u1015\u102b", "\u1004\u103a\u1038", "\u1010\u102c", "\u1019\u103a\u1038",
             "\u101c\u1032", "\u1015\u1032", "\u1005\u1031", "\u1031\u102c\u1037",
             "\u1026\u1038", "\u1015\u102b\u101f\u1010\u101a\u103a",
             "\u101b\u1015\u102b\u101f\u1010\u101a\u103a", "\u1015\u102b\u102e\u1038",
             "\u1019\u101c\u102c", "\u101b\u1015\u103a")


def cek_my(toks, teks):
    asli = teks.strip()
    t = bersih_akhir(teks)
    if not t:
        return "RAGU", "kalimat kosong"
    ekor = asli[-1] if asli else ""
    if ekor in "\uff01!":
        return "RAGU", "imperatif/seruan — akhiran wajib tak berlaku utk sapaan"
    for a in _AKHIR_MY:
        if t.endswith(a):
            return "TAAT", "akhiran '%s' di akhir [S-K-O-P+akhiran]" % a
    huruf = [x for x in toks if any(c.isalpha() for c in x)]
    if len(huruf) <= 1:
        return "RAGU", "entri kata/imperatif tunggal — bukan klausa berpola"
    akhir = huruf[-1]
    g = gol(akhir, pos_my)
    if ada(g, "kata benda", "kata ganti") and " " in t:
        for x in toks:
            if x == akhir:
                continue
            if ada(gol(x, pos_my), "kata kerja"):
                return "MELANGGAR", ("predikat '%s' di TENGAH & objek '%s' di akhir "
                                     "tanpa akhiran တယ်/မယ်/ပြီ — hukum my: "
                                     "S-K-O-P+akhiran" % (x, akhir))
    if ada(g, "kata kerja"):
        return "RAGU", ("predikat '%s' tanpa akhiran တယ်/မယ်/ပြီ — bisa imperatif/"
                        "informal; tak bisa diputus" % akhir)
    return "RAGU", "akhiran တယ်/မယ်/ပြီ tak terlihat & gol akhir tak dikenal"


_WAKTU_ZH = ("\u4eca\u5929", "\u660e\u5929", "\u6628\u5929", "\u540e\u5929", "\u524d\u5929",
             "\u73b0\u5728", "\u521a\u624d", "\u6bcf\u5929", "\u6bcf\u5468", "\u6bcf\u6708",
             "\u6bcf\u5e74", "\u65e9\u4e0a", "\u4e0a\u5348", "\u4e2d\u5348", "\u4e0b\u5348",
             "\u665a\u4e0a", "\u591c\u91cc", "\u4eca\u5e74", "\u53bb\u5e74", "\u660e\u5e74",
             "\u4e0a\u4e2a\u661f\u671f", "\u4e0b\u4e2a\u661f\u671f", "\u4e0a\u4e2a\u6708",
             "\u4e0b\u4e2a\u6708", "\u5468\u672b", "\u4ee5\u524d", "\u4ee5\u540e",
             "\u6700\u8fd1", "\u521a\u521a", "\u793c\u62dc")


def cek_zh(toks, teks):
    asli = teks.strip()
    t = bersih_akhir(teks)
    if not t:
        return "RAGU", "kalimat kosong"
    ekor = asli[-1] if asli else ""
    if ekor in "\uff1f?":
        return "RAGU", "kalimat tanya — urutan tak bisa diputus aturan dasar"
    if ekor in "\uff01!":
        return "RAGU", "imperatif/seruan — pola kalimat utuh tak bisa diputus"
    pos_p = None
    for i, tk in enumerate(toks):
        if ada(gol(tk, pos_zh), "kata kerja"):
            pos_p = i
            break
    if pos_p is None:
        return "RAGU", "predikat tak terdeteksi (POS tak dikenal)"
    sebelum = "".join(toks[:pos_p])
    sesudah = "".join(toks[pos_p + 1:])
    for w in _WAKTU_ZH:
        if w in sesudah and w not in sebelum:
            return "MELANGGAR", ("penanda waktu '%s' SETELAH predikat — hukum zh: "
                                 "S-Waktu-Tempat-P-O [waktu sebelum P]" % w)
        if w in sebelum:
            return "TAAT", "penanda waktu '%s' sebelum P [S-Waktu-Tempat-P-O]" % w
    if "\u5728" in sebelum:
        return "TAAT", "penanda tempat 在… sebelum P [S-Waktu-Tempat-P-O]"
    return "TAAT", "tanpa K — S-P-O mengikuti urutan baku"


def cek_ru(toks, teks):
    asli = teks.strip()
    t = bersih_akhir(teks)
    if not t:
        return "RAGU", "kalimat kosong"
    ekor = asli[-1] if asli else ""
    if ekor in "\uff1f?\uff01!":
        return "RAGU", "kalimat tanya/seruan — urutan fleksibel tak bisa diputus"
    v = cari_verba(toks, pos_ru)
    if v is not None:
        return "TAAT", "verba terdeteksi — ru fleksibel [kasus] menurut S-P-O-K"
    if any(ada(gol(tk, pos_ru), "kata sifat") for tk in toks):
        return "TAAT", "predikat adjektiva/nomina tanpa verba kini — sah utk ru"
    return "RAGU", "verba tak terdeteksi — kasus tak terbaca aturan sederhana"


_AFIKS_TL = ("magpa", "nagpa", "magka", "nagka", "maki", "makipag", "nakipag",
             "maka", "makapa", "ipag", "ipang", "ipa", "pag", "naka", "nagsi",
             "magsi", "maging", "naging", "nagig", "napa", "nai", "mag", "nag",
             "taga", "pang", "pa", "ma", "um", "in", "i")
_PRONOM_TL = {"ako", "ikaw", "siya", "kami", "tayo", "kayo", "sila"}
_KLITIK_TL = {"ko", "mo", "niya", "namin", "natin", "ninyo", "nila", "ka", "ni"}
_TANYA_TL = {"saan", "ano", "sino", "kailan", "bakit", "kanino", "paano",
             "gaano", "magkano", "alin", "nasaan"}
_MODAL_TL = {"siguro", "baka", "sana", "dapat", "kaya", "pala", "raw", "daw",
             "yata", "mukhang", "parang", "ewan", "marahil", "abala", "wala"}


def cek_tl(toks, teks):
    asli = teks.strip()
    t = bersih_akhir(teks)
    if not t:
        return "RAGU", "kalimat kosong"
    ekor = asli[-1] if asli else ""
    if ekor in "\uff01!":
        return "RAGU", "imperatif/seruan — pola kalimat utuh tak bisa diputus"
    low = t.lower()
    if re.search(r"\bay\b", low) or re.search(r"'y\b", low):
        return "TAAT", "pola alternatif resmi S-P-O dgn penanda 'ay'"
    if not toks:
        return "RAGU", "token kosong"
    if len([x for x in toks if any(c.isalpha() for c in x)]) <= 1:
        return "RAGU", "entri kata tunggal — bukan klausa berpola"
    kata = [x.lower().strip(".,!?;:\"'") for x in toks]
    i = 0
    while i < len(kata) and kata[i] in ("hindi", "huwag", "wag", "ayaw"):
        i += 1                        # negasi di awal — sebelum predikat
    while i < len(kata) and kata[i] in _KLITIK_TL:
        i += 1                        # klitik pronomina = bukan S utuh di depan P
    if i >= len(kata):
        return "RAGU", "tak ada predikat terdeteksi setelah negasi/klitik"
    p = kata[i]
    if p in _TANYA_TL:
        return "RAGU", "kata tanya di depan — urutan tak bisa diputus aturan dasar"
    if p in _MODAL_TL:
        return "RAGU", "partikel modal '%s' di depan — bukan pelanggaran pola" % p
    golp = gol(toks[i], pos)
    verb_depan = ada(golp, "kata kerja") or \
        any(p.startswith(a) and len(p) > len(a) for a in _AFIKS_TL)
    if verb_depan or ada(golp, "kata sifat"):
        if re.search(r"\b(ng|ang|sa|ni|kay)\b", low):
            return "TAAT", "predikat '%s' di depan + penanda ang/ng/sa" % toks[i]
        return "RAGU", "predikat di depan tp penanda ang/ng/sa tak terlihat"
    if p in _PRONOM_TL or ada(golp, "kata ganti"):
        return "MELANGGAR", ("subjek '%s' di depan tanpa 'ay' — hukum tl: "
                             "P-S-O-K [predikat harus di depan]" % toks[i])
    if ada(golp, "kata benda"):
        return "RAGU", ("nomina '%s' di depan — bisa topik/fokus ang; tak bisa "
                        "diputus aturan sederhana" % toks[i])
    return "RAGU", "golongan kata pertama '%s' tak dikenal" % toks[i]


# ---------- muat kalimat dari tabel md ----------
ROW = re.compile(r"^\| (\d+) \| (.*)$")


def muat_kalimat(path):
    baris = []
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = ROW.match(ln.strip())
        if not m:
            continue
        sel = [c.strip() for c in m.group(2).split("|")]
        if sel and sel[0] and sel[0] not in ("Kalimat", "Kalimat (mentah)",
                                             "\u2116", "Kalimat mentah"):
            baris.append((int(m.group(1)), sel[0].strip(), ln.rstrip("\r\n")))
    return baris


def main():
    sem = "--semua" in sys.argv
    global pos_ja, pos_ko, pos_my, pos_zh, pos_ru, pos
    hasil = {}
    pelanggar = collections.OrderedDict()
    for nama in sorted(NAMA2KODE):
        kode = NAMA2KODE[nama]
        pos = muat_pos(nama)
        if kode == "ja":
            pos_ja = pos
        elif kode == "ko":
            pos_ko = pos
        elif kode == "my":
            pos_my = pos
        elif kode == "zh":
            pos_zh = pos
        elif kode == "ru":
            pos_ru = pos
        path = os.path.join(R, "kamus", "02-kalimat", "%s.md" % nama)
        hit = collections.Counter()
        contoh = collections.defaultdict(list)
        for no, kal, _ in muat_kalimat(path):
            toks = tokenkan(kode, kal)
            if kode in ("id", "ms", "tet", "th", "lo", "km", "vi", "en"):
                status, alasan = cek_spok(kode, kal, toks, pos)
            elif kode == "ja":
                status, alasan = cek_ja(toks, kal)
            elif kode == "ko":
                status, alasan = cek_ko(toks, kal)
            elif kode == "my":
                status, alasan = cek_my(toks, kal)
            elif kode == "zh":
                status, alasan = cek_zh(toks, kal)
            elif kode == "ru":
                status, alasan = cek_ru(toks, kal)
            else:
                status, alasan = cek_tl(toks, kal)
            hit[status] += 1
            if status == "MELANGGAR":
                pelanggar.setdefault(nama, []).append((no, kal, alasan))
            if len(contoh[status]) < 5:
                contoh[status].append((no, kal, alasan))
        hasil[nama] = (hit, contoh)

    # ===== tabel ringkas =====
    print("=" * 78)
    print("AUDIT POLA DASAR 02 — %d kalimat · hukum pola-kalimat-dunia.md" %
          sum(sum(h[0].values()) for h in hasil.values()))
    print("=" * 78)
    print("%-12s %-22s %6s %9s %5s" % ("bahasa", "pola", "TAAT", "MELANGGAR", "RAGU"))
    tot = collections.Counter()
    for nama in sorted(hasil):
        hit, _ = hasil[nama]
        tot.update(hit)
        print("%-12s %-22s %6d %9d %5d" % (nama, HUKUM[NAMA2KODE[nama]],
                                           hit["TAAT"], hit["MELANGGAR"], hit["RAGU"]))
    print("%-12s %-22s %6d %9d %5d" % ("TOTAL", "", tot["TAAT"], tot["MELANGGAR"],
                                       tot["RAGU"]))

    # ===== 5 contoh MELANGGAR per bahasa =====
    for nama in sorted(pelanggar):
        print("\n### %s — contoh MELANGGAR (maks 5)" % nama)
        for no, kal, alasan in pelanggar[nama][:5]:
            print("  #%d %s" % (no, kal))
            print("      -> %s" % alasan)
    if sem:
        print("\n===== SEMUA MELANGGAR =====")
        for nama in sorted(pelanggar):
            print("\n## %s (%d)" % (nama, len(pelanggar[nama])))
            for no, kal, alasan in pelanggar[nama]:
                print("  #%d %s || %s" % (no, kal, alasan))
    return hasil


if __name__ == "__main__":
    main()
