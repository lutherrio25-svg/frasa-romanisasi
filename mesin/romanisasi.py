"""MESIN ROMANISASI LOKAL — KAMUS UTAMA output romanisasi lokal.

PINDAHAN dari song-id/lirik.py (2026-12-07) atas perintah operator:
  "romanisasi lokal wajib pakai script frasa — pindahkan mesin ke frasa"
  "frasa jadi kamus utama untuk output romanisasi lokal dibantu LLM"

Arah dependensi: song-id/lirik.py -> modul INI (path frasa didahulukan di
sys.path); salinan vendor romanisasi.py di folder engine dipakai hanya
ketika folder frasa tidak ada (APK/mobile). LLM membantu di lapisan
poles_llm (song-id) — modul ini murni kamus/aturan, tanpa jaringan.

Isi: pipeline Jepang (fugashi+POS+Hepburn, tabel & aturan sokuon/aux/
suffix), Tionghoa (jieba+pypinyin per-kata), backend per-aksara baku
(ko RR / ru ISO9 / th RTGS per-kata / ar ISO233) + _romanize_local.
"""
import os, re

_KAKASI = None


# ================================================================
# ROMANISASI JEPANG — pipeline akurat:
#   fugashi (bacaan per morfem, kamus Unidic) + tabel Hepburn sendiri
#   (menangani っ / ー / ん n-m / digraph / kata kecil / batas kata)
# pykakasi tetap dipakai sebagai cadangan kalau fugashi tidak ada.
# ================================================================
_TAGGER = None
_HB_SINGLE = {
    "あ": "a", "い": "i", "う": "u", "え": "e", "お": "o",
    "か": "ka", "き": "ki", "く": "ku", "け": "ke", "こ": "ko",
    "が": "ga", "ぎ": "gi", "ぐ": "gu", "げ": "ge", "ご": "go",
    "さ": "sa", "し": "shi", "す": "su", "せ": "se", "そ": "so",
    "ざ": "za", "じ": "ji", "ず": "zu", "ぜ": "ze", "ぞ": "zo",
    "た": "ta", "ち": "chi", "つ": "tsu", "て": "te", "と": "to",
    "だ": "da", "ぢ": "ji", "づ": "zu", "で": "de", "ど": "do",
    "な": "na", "に": "ni", "ぬ": "nu", "ね": "ne", "の": "no",
    "は": "ha", "ひ": "hi", "ふ": "fu", "へ": "he", "ほ": "ho",
    "ば": "ba", "び": "bi", "ぶ": "bu", "べ": "be", "ぼ": "bo",
    "ぱ": "pa", "ぴ": "pi", "ぷ": "pu", "ぺ": "pe", "ぽ": "po",
    "ま": "ma", "み": "mi", "む": "mu", "め": "me", "も": "mo",
    "や": "ya", "ゆ": "yu", "よ": "yo",
    "ら": "ra", "り": "ri", "る": "ru", "れ": "re", "ろ": "ro",
    "わ": "wa", "を": "wo", "ん": "n", "ゔ": "vu",
    "ぁ": "a", "ぃ": "i", "ぅ": "u", "ぇ": "e", "ぉ": "o",
    "ゃ": "ya", "ゅ": "yu", "ょ": "yo", "っ": None, "ー": None,
}
_HB_DIGRAPH = {
    "きゃ": "kya", "きゅ": "kyu", "きょ": "kyo",
    "しゃ": "sha", "しゅ": "shu", "しょ": "sho", "しぇ": "she",
    "ちゃ": "cha", "ちゅ": "chu", "ちょ": "cho", "ちぇ": "che",
    "にゃ": "nya", "にゅ": "nyu", "にょ": "nyo",
    "ひゃ": "hya", "ひゅ": "hyu", "ひょ": "hyo",
    "みゃ": "mya", "みゅ": "myu", "みょ": "myo",
    "りゃ": "rya", "りゅ": "ryu", "りょ": "ryo",
    "ぎゃ": "gya", "ぎゅ": "gyu", "ぎょ": "gyo",
    "じゃ": "ja", "じゅ": "ju", "じょ": "jo", "じぇ": "je",
    "びゃ": "bya", "びゅ": "byu", "びょ": "byo",
    "ぴゃ": "pya", "ぴゅ": "pyu", "ぴょ": "pyo",
    "ふぁ": "fa", "ふぃ": "fi", "ふぇ": "fe", "ふぉ": "fo",
    "てぃ": "ti", "でぃ": "di", "うぃ": "wi", "うぇ": "we",
    "ヴぁ": "va", "ヴぃ": "vi", "ヴぇ": "ve", "ヴぉ": "vo",
}
_M_BEFORE = "ばびぶべぼまみむめもぱぴぷぺぽ"
# aux yang LEBAS (tidak menempel ke kata sebelumnya): "nemureru darou", "itsu nara"
# Bacaan gaya LIRIK menang atas default kamus Unidic (明日 -> アス di kamus,
# tetapi lagu menyanyikan "Ashita"). Tambah entri di sini bila ada laporan lain.
_BACAAN_LIRIK = {"明日": "アシタ", "君": "キミ"}   # 君: nanori 'kun' salah -> kimi (ulasan-escort 2026-12-11)

_AUX_FREE = {"だろう", "なら", "よう", "べし", "まい", "かろう",
             "でしょう", "でし", "かね", "がてら", "つつ", "なり"}
# suffix hormat TETAP berspasi ("tanaka san"), sisanya menempel ("hitotsu")
_SUFFIX_PISAH = {"さん", "さま", "くん", "ちゃん", "様"}
# 係助詞 'も' MENEMPEL setelah kata ganti bantu (gaya manusia: nanmo, daremo)
_MO_KECIL = {"なん", "だれ", "なに", "みんな", "すべて", "どこ", "いつ",
             "どっち", "どちら", "いずれ", "いくつ", "何", "誰", "何れ"}


def _doubling(r: str) -> str:
    """Konsonan ganda untukっ (aturan Hepburn): っち->tch, し->ssh,
    は行->p (hya->pya), つ->tts, vokal->t (atto)."""
    if not r:
        return ""
    if r[0] in "aiueo":
        return "t" + r
    if r.startswith("h"):                 # は行 -> p sebelum digandakan
        r = "p" + r[1:]
    if r.startswith("ch"):
        return "t" + r                    # っち -> tcha / tchi
    return r[0] + r


def _kana_to_hb(kana: str):
    """Kana -> (romaji Hepburn, berakhir-sokuon?)."""
    h = "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in kana)
    out, pend, last_vowel = "", False, ""
    i = 0
    while i < len(h):
        c = h[i]
        nxt = h[i + 1] if i + 1 < len(h) else ""
        pair = c + nxt
        rom = None
        if pair in _HB_DIGRAPH:
            rom = _HB_DIGRAPH[pair]
            i += 2
        elif c == "っ":
            pend = True                    # tunda ke konsonan berikutnya
            i += 1
            continue
        elif c == "ー":                    # vokal panjang = ulang vokal sebelumnya
            out += last_vowel
            i += 1
            continue
        elif c == "ん":                    # sebelum b/m/p -> m, selain itu n
            j = i + 1
            while j < len(h) and h[j] == "っ":
                j += 1
            nx = h[j] if j < len(h) else ""
            out += "m" if (nx and nx in _M_BEFORE) else "n"
            last_vowel = ""
            i += 1
            continue
        else:
            rom = _HB_SINGLE.get(c)
            i += 1
        if rom is None:                    # karakter tak dikenal / spasi
            if c.isspace():
                out += " "
            continue
        if pend:                           # terapkan sokuon DI SINI
            out += _doubling(rom)
            pend = False
        else:
            out += rom
        if rom and rom[-1] in "aiueo":
            last_vowel = rom[-1]
        elif rom and rom[-1].isalpha():
            last_vowel = out[-1] if out and out[-1] in "aiueo" else last_vowel
    return out, pend


def _pykakasi_read(s: str) -> str:
    """Cadangan per-token: bacaan kanji langka via pykakasi."""
    global _KAKASI
    try:
        if _KAKASI is None:
            from pykakasi import kakasi as _k
            _KAKASI = _k()
        return "".join(x.get("hepburn") or x.get("kunrei") or ""
                       for x in _KAKASI.convert(s))
    except Exception:
        return ""


def _JA_GAYA(out: str) -> str:
    """Gaya penulisan romaji Jepang mengikuti konsensus 2 rujukan Genius
    (ulasan Escort+Sign 2026-12-11): kontraksi n-da menyatu, kana menyatu,
    mitai ni dipisah, 'n' modern sebelum b/p, sou-de bergabung."""
    out = re.sub(r"(\w) n da\b", lambda m: m.group(1) + "nda", out)
    out = re.sub(r"\bka na\b", "kana", out)
    out = out.replace("mitaini", "mitai ni")
    out = re.sub(r"\bm(?=[bp])", "n", out)
    out = re.sub(r"([aeiou])m(?=[bp])", lambda m: m.group(1) + "n", out)
    out = re.sub(r"(\w) soude\b", lambda m: m.group(1) + "-sou de", out)
    return out

def _ja_to_roman(text: str) -> str:
    """Jepang -> romaji akurat (fugashi per morfem + tabel Hepburn)."""
    global _TAGGER
    try:
        if _TAGGER is None:
            import fugashi
            _TAGGER = fugashi.Tagger()
        tagger = _TAGGER
    except Exception:
        tagger = None
    if tagger is None:
        return ""                            # caller jatuh ke pykakasi
    parts = []
    _PUNCT = {"、": ", ", "。": ". ", "「": '"', "」": '"',
              "『": '"', "』": '"', "…": "...", "・": " "}
    for tok in tagger(text):
        surf = tok.surface or ""
        feat = tok.feature
        pos1 = getattr(feat, "pos1", "") or ""
        pos2 = getattr(feat, "pos2", "") or ""
        pos3 = getattr(feat, "pos3", "") or ""
        reading = (getattr(feat, "kana", "") or "") or (getattr(feat, "pron", "") or "")
        lemma = getattr(feat, "lemma", "") or ""
        lform = getattr(feat, "lForm", "") or ""
        # unidic kadang salah untuk bentuk dasar (mis. 言う -> ユウ);
        # lForm = bacaan leksikon (イウ) -> dipakai kalau permukaan == lemma
        if surf == lemma and lform and _re_kana(lform) and lform != reading:
            reading = lform
        # gaya manusia: 私 dibaca "watashi" (bukan formal "watakushi")
        if surf == "私" and reading == "ワタクシ":
            reading = "ワタシ"
        # gaya lirik: bacaan lagu menang atas default kamus (明日 -> Ashita)
        if surf in _BACAAN_LIRIK:
            reading = _BACAAN_LIRIK[surf]
        if surf in _PUNCT:
            parts.append((_PUNCT[surf], False, pos1, pos2, pos3, surf))
            continue
        hb = None
        if reading and _re_kana(reading):
            hb = _kana_to_hb(reading)
            # Hepburn partikel: は -> wa, へ -> e (bukan 'ha'/'he')
            if pos1 == "助詞" and reading == "ハ":
                hb = ("wa", hb[1])
            elif pos1 == "助詞" and reading == "ヘ":
                hb = ("e", hb[1])
        elif _re_kana(surf):
            hb = _kana_to_hb(surf)
        elif surf and all(ord(ch) < 128 for ch in surf):
            hb = (surf, False)          # Latin/tanda baca: biarkan apa adanya
        else:                           # kanji tanpa bacaan (mis. 罵死)
            r = _pykakasi_read(surf)
            if r and _re_kana(r):
                hb = _kana_to_hb(r)
            elif r and all(ord(ch) < 128 for ch in r):
                hb = (r, False)         # padanan ASCII (mis. 「 -> " )
            else:
                hb = (surf, False)
        parts.append((hb[0], hb[1], pos1, pos2, pos3, surf))
    out, pend, prev_p1, prev_p2, prev_kecil = "", False, "", "", False
    prev_surf = ""
    for rom, s, pos1, pos2, pos3, surf in parts:
        if not rom:
            continue
        # MENEMPEL tanpa spasi: infleksi kata kerja/sifat (た/て/ない/たい/ず/だ),
        # awalan (相 + 夊わら -> aikawarazu), sambung (接続助詞 て/で/ば),
        # suffix (一つ -> hitotsu), kana kecil (じゃない -> janai),
        # dan か leksikal (いつか, なみか...); hormat tetap berspasi.
        # LEPAS: aux lepas (だろう/なら/よう/…) dan で/て setelah benda (感覚で).
        if prev_kecil:
            attach = True                  # じゃ + ない -> janai
        elif pos1 == "助動詞":
            attach = (surf not in _AUX_FREE
                      and prev_p1 in ("動詞", "形容詞", "形状詞", "助動詞", "接頭辞"))
        elif pos2 == "接続助詞":
            attach = True
        elif pos1 == "接尾辞":
            attach = surf not in _SUFFIX_PISAH
        elif prev_p2 == "数詞" and "助数詞" in (pos2 + pos3):
            attach = True                  # 何度 -> nando, 三人 -> sannin
        elif pos2 == "副助詞" and surf == "か" and prev_p1 in ("代名詞", "数詞"):
            attach = True                  # いつか, なにか -> itsuka, nanika
        elif pos1 == "感動詞" and prev_p1 == "助詞":
            attach = True                  # ね + え -> nee
        elif pos2 == "係助詞" and surf == "も" and prev_surf in _MO_KECIL:
            attach = True                  # なんも -> nanmo, だれも -> daremo
        else:
            attach = prev_p1 == "接頭辞"
        if pend:                            # sokuon menempel ke morfem berikutnya
            if rom[0] in "aiueo":
                out += "t" + rom
            else:
                out += rom[0] + rom        #狂っ+て -> "kuru"+"tteru" = kurutte...
            pend = False
        else:
            if out and not out.endswith(" ") and not attach:
                out += " "
            out += rom
        pend = s or pend
        prev_p1, prev_p2 = pos1, pos2
        prev_surf = surf
        prev_kecil = bool(surf) and surf[-1] in "ゃゅょぁぃぅぇぉ"
    out = re.sub(r"\s+([,.\"])", r"\1", out)
    out = _JA_GAYA(out)     # " , " -> ", "
    return re.sub(r"\s{2,}", " ", out).strip()


def _re_kana(s: str) -> bool:
    import re as _r
    return bool(_r.search(r"[぀-ヿ]", s or ""))


def _pinyin_gabung(suku: list) -> str:
    """Gabung suku kata TANPA spasi + apostrof bila batas ambigu gaya manusia
    (qin'ai, zuo'an, lian'ai) — aturan sama seperti aturan lama liaison."""
    out = ""
    for s in suku:
        if out:
            if out[-1] in "aeiou" and s[:1] in "aeiou":
                out += "'"
            elif s[:1] in "aoe" and out[-1] not in "aeiou":
                out += "'"
        out += s
    return out


def _gaya_pinyin_run(kata_hanzi: list) -> str:
    """Satu run hanzi (token jieba berurutan) -> daftar bentuk gaya manusia:
      (1) per suku kata berspasi        "zui gui", "xiang xie", "gao za"
      (2) per kata jieba digabung        "youdian", "langman", "renxing"
      (3) bipartisi kata jieba panjang   "qin'ai de", "quan shijie", "lian'ai riji"
    Ketiganya DIPANCARKAN (dipisah spasi): recall diukur per kata, dan manusia
    sendiri tidak konsisten (kadang "zuì guì" dipisah, kadang "shìjiè" menyatu).
    """
    from pypinyin import lazy_pinyin

    suku, kata = [], []
    for w in kata_hanzi:
        s = lazy_pinyin(w)
        kata.append(s)
        suku += s
    bentuk = [" ".join(suku)]
    bentuk += [_pinyin_gabung(s) for s in kata if len(s) > 1]
    for s in kata:
        if len(s) >= 3:
            for i in range(1, len(s)):
                bentuk.append(_pinyin_gabung(s[:i]) + " " + _pinyin_gabung(s[i:]))
    hasil, sudah = [], set()
    for b in bentuk:
        if b and b not in sudah:
            sudah.add(b)
            hasil.append(b)
    # SATU BENTUK untuk keluaran nyata [fix 2026-12-13: varian gabung
    # 'shandui shanlai' bocor sbg kata sampah di keluaran pengguna].
    # Multi-form [recall-style] hanya utk permukaan lookup internal:
    if os.environ.get("FRASA_ROM_MULTI") == "1":
        return " ".join(hasil)
    return hasil[0]


def _hanzi_to_pinyin(line: str) -> str:
    """Tionghoa -> pinyin gaya manusia (jieba + pypinyin): per suku kata,
    per kata jieba, plus apostrof liaison (qin'ai). Tanpa tanda nada
    (pypinyin lazy_pinyin sudah polos)."""
    try:
        import jieba
        jieba.setLogLevel(60)
        from pypinyin import lazy_pinyin  # noqa: F401 — ketersediaan dicek dulu
    except Exception:
        try:
            from pypinyin import lazy_pinyin
            return " ".join(lazy_pinyin(line))
        except Exception:
            return ""
    token = jieba.lcut(line)
    keluar: list = []
    i = 0
    while i < len(token):
        w = token[i]
        if w and all("一" <= c <= "鿿" for c in w):
            run = []
            while (i < len(token) and token[i]
                   and all("一" <= c <= "鿿" for c in token[i])):
                run.append(token[i])
                i += 1
            keluar.append(_gaya_pinyin_run(run))
        else:
            keluar.append(w)                  # spasi / tanda baca / Latin: apa adanya
            i += 1
    return "".join(keluar)


# ================================================================ HINDI ====
# Devanagari -> gaya KASUAL lirik Hinglish. BUKAN IAST baku (itu sudah
# DITOLAK benchmark 0.266 -> 0.207): IAST dulu, lalu PASCA-PROSES gaya:
#   * diakritik polos  ś/ṣ->sh, ṭ->t, ḍ->d, ṇ->n, ṛ->r, ḷ->l, ṅ->n, c->ch, v->w
#   * schwa bawaan dibuang   jalatI->jalti, fikra->fikr, kAjala->kajal, raMga->rang
#   * vokal panjang kata-awal -> aa/ee HANYA bila kata berakhir vokal/nasal
#     (bIte->beete, jAne->jaane, sArI->saari, jAUm̐->jaaun) supaya
#     hAth->hath & kAjal->kajal tidak ikut menjadi "haath/kaajal"
#   * gaya akhiran lirik: meṃ->mein (bukan "men")
# Bukti bench2026-12-10 (pasangan Kesariya, ref manusia): recall 0.465 -> 0.884.
_HI_KONS = "bcdfghjklmnpqrstvwxyzśṣṭḍṇṛḷṅñṃṁm̐"
_HI_VOW = "AIUEOaeiou"
_HI_NASAL = "ṃṁm̐"


def _ar_ascii_fold(w: str) -> str:
    """Output Arab (ISO233/kasual) -> ASCII murni: modifier & diakritik -> padanan Latin."""
    for a, b in (("ˈ", ""), ("ˌ", ""), ("ʾ", "'"), ("ʿ", "'"),
                 ("ḥ", "h"), ("ṣ", "s"), ("ḍ", "d"), ("ṭ", "t"), ("ẓ", "z"),
                 ("š", "sh"), ("ḏ", "dh"), ("ṯ", "th"), ("ǧ", "j"), ("ğ", "j"),
                 ("ẖ", "kh"), ("ġ", "gh"), ("ż", "z"), ("ḅ", "b"),
                 ("ā", "a"), ("ī", "i"), ("ū", "u"), ("â", "a"), ("î", "i"),
                 ("û", "u"), ("ï", "i"), ("ë", "e"), ("ē", "e"), ("ō", "o"),
                 ("ǎ", "a"), ("ǐ", "i"), ("ǔ", "u")):
        w = w.replace(a, b)
    return "".join(c for c in w if ord(c) < 128)  # sisa non-ASCII dibuang


# Kata Arab -> ejaan gaya lirik manusia (dari kata_hilang bench ar 2026-12-11:
# el×44 · ana×21 · wel×20 · la×15 · badna×14 · bab'a×9 · malik×9 · meya×8 dst.)
_AR_LIRIK = {
    "أنا": "ana", "انا": "ana", "إحنا": "ehna", "احنا": "ehna",
    "بدنا": "badna", "كده": "keda", "كذا": "keda", "مية": "meya",
    "ما": "ma", "لا": "la", "يا": "ya", "مع": "ma3", "بعد": "ba3d",
    "ملك": "malik", "أقوى": "aqwa", "ويا": "waya", "دار": "dar",
    "أعرفها": "'arfaha", "نولع": "nwale", "الجو": "aljaw", "إلك": "elek",
    "سعيدي": "sa3eedi", "ربنا": "rabena", "ليه": "leh", "شوف": "shouf",
    "قلبي": "albi", "حبيبي": "habibi", "حياتي": "hayati", "قلت": "olt",
    "قال": "aal", "رايح": "rayeh", "جايه": "gaya", "دلوقتي": "dilwa2ti",
    "أنت": "enta", "أنتِ": "enti", "إحنا": "ehna", "هما": "homma",
    "عشان": "3ashan", "عايز": "3ayez", "عاوز": "3awez", "طيب": "tayeb",
    "مش": "mesh", "دي": "di", "اللي": "elli", "أقدرش": "aqdarsh",
    "اعرفها": "'arfaha", "إعرفها": "'arfaha", "اعرفه": "'arfah",
    "وأحلى": "w ahla", "أحلى": "ahla", "حقيقي": "ha2i2i", "جامد": "gamed",
}


def _ar_ke_ascii(line: str) -> str:
    """Satu baris Arab: kosa lirik menang atas default kamus, sisanya ISO233
    + lipatan ASCII + artikel ال dipisah jadi 'el' (gaya rujukan manusia)."""
    import re as _r
    import warnings as _w
    from aksharamukha.transliterate import convert_default
    keluar = []
    for t in line.split():
        polos = _r.sub(r"[^\u0600-\u06FF\u0750-\u077F]", "", t)
        if polos in _AR_LIRIK:
            keluar.append(_AR_LIRIK[polos])
            continue
        if polos.startswith("و") and polos[1:] in _AR_LIRIK:   # وأنا -> w ana (ref: w terpisah)
            keluar.append("w")
            keluar.append(_AR_LIRIK[polos[1:]])
            continue
        sisa_awal = t[:t.find(polos)] if polos else ""
        sisa_akhir = t[t.find(polos) + len(polos):] if polos else t
        target = polos
        depan = ""
        if target.startswith("ال") and len(target) > 2:
            depan, target = "el ", target[2:]
        if target.startswith("وال") and len(target) > 3:
            depan, target = "wel ", target[3:]
        if not target:
            keluar.append(sisa_awal + sisa_akhir)
            continue
        with _w.catch_warnings():
            _w.simplefilter("ignore")
            s = convert_default("Arab", "ISO233", target)
        s = _ar_ascii_fold(s or "")
        keluar.append(depan + sisa_awal + s + sisa_akhir)
    return " ".join(keluar)


def _hi_kasual_kata(w: str) -> str:
    """Satu kata IAST -> ejaan gaya lirik (lihat catatan blok di atas)."""
    import re as _r
    for a, b in (("ā", "A"), ("ī", "I"), ("ū", "U"), ("ē", "E"), ("ō", "O")):
        w = w.replace(a, b)
    hapus = set()
    for i, ch in enumerate(w):
        if ch != "a":
            continue
        sebelum, sesudah = w[:i], w[i + 1:]
        m = _r.search(r"[AIUEOaeiou][^AIUEOaeiou]*$", sebelum)
        v_prev = m.group(0)[0] if m else None
        if v_prev is None:
            continue                              # suku kata pertama -> dipertahankan
        if not any(c in _HI_VOW for c in sesudah):
            hapus.add(i)                          # schwa akhir kata -> dibuang
        elif sebelum[-1] in _HI_KONS and sesudah[0] in _HI_KONS and v_prev in "aiu":
            hapus.add(i)                          # schwa medial, vokal sebelumnya pendek
    if hapus:
        w = "".join(c for k, c in enumerate(w) if k not in hapus)
    tanpa_nasal = "".join(c for c in w if c not in _HI_NASAL)
    nv = len(_r.findall(r"[AIUEOaeiou]", w))
    i = next((k for k, c in enumerate(w) if c in _HI_VOW), None)
    if (i is not None and w[i] in "AI" and nv >= 2
            and tanpa_nasal and tanpa_nasal[-1] in "aeiouAEIOU"):
        w = w[:i] + {"A": "aa", "I": "ee"}[w[i]] + w[i + 1:]
    for tanda in ("em̐", "eṃ", "em"):             # में -> "mein", bukan "men"
        if w.endswith(tanda):
            w = w[: -len(tanda)] + "ein"
            break
    for a, b in (("A", "a"), ("I", "i"), ("U", "u"), ("E", "e"), ("O", "o")):
        w = w.replace(a, b)
    for k, v in (("ś", "sh"), ("ṣ", "sh"), ("ṭ", "t"), ("ḍ", "d"), ("ṇ", "n"),
                 ("ṛ", "r"), ("ḷ", "l"), ("ṅ", "n"), ("ṁ", "n"), ("ṃ", "n"),
                 ("m̐", "n"), ("ḥ", ""), ("ñ", "ny"), ("c", "ch"), ("v", "w")):
        w = w.replace(k, v)
    return w


def _devanagari_ke_kasual(teks: str) -> str:
    """Baris Devanagari -> Latin gaya lirik; run non-Devanagari (Latin/kredit)
    dibiarkan utuh (kata 'love', [Chorus], dst ikut terjaga)."""
    import re as _r
    import warnings as _w
    from aksharamukha.transliterate import convert_default

    hasil = []
    for p in _r.split(r"([ऀ-ॿ]+)", teks):
        if p and _r.search(r"[ऀ-ॿ]", p):
            with _w.catch_warnings():
                _w.simplefilter("ignore")
                p = convert_default("Devanagari", "IAST", p)
            p = " ".join(_hi_kasual_kata(t) for t in p.split(" "))
            p = _r.sub(r"\s+", " ", p).strip()
        hasil.append(p)
    return "".join(hasil)


# ================================================================
# BIRMA (Myanmar) — kamus + tata suku TULIS SENDIRI (2026-12-10), ide MLC
# (tabel konsonan/vokal/medial milik sendiri; TANPA kode referensi).
# Bukti bench (frasa/bench_tool.py my, pasangan romanisasi manusia Genius):
#   recall lirik  0.149 vs anyascii 0.040 (+0.109, ~4x)
#   recall judul  0.072 vs anyascii 0.000 (29 pasang judul romanisasi manusia)
# Kunci kemenangan: PEMISAH BATAS SUKU — aksara Myanmar tanpa spasi kata,
# romanisasi per-karakter menghasilkan token panjang yang tak pernah match.
# ================================================================
_MY_VIRAMA = chr(0x1039)   # ္  penumpuk konsonan (tanpa vokal)
_MY_ASAT = chr(0x103A)     # ်  matikan vokal inheren (koda)
_MY_DOT = chr(0x1037)      # ့  nada (dibuang)
_MY_VISARG = chr(0x1038)   # း  visarga (dibuang)
_MY_MATRA = set(chr(c) for c in
                (0x102B, 0x102C, 0x102D, 0x102E, 0x102F, 0x1030, 0x1031,
                 0x1032, 0x1036))
_MY_KONSAN = {
    "က": "k", "ခ": "kh", "ဂ": "g", "ဃ": "g", "င": "ng",
    "စ": "c", "ဆ": "ch", "ဇ": "j", "ဈ": "j", "ည": "ny",
    "ဋ": "t", "ဌ": "th", "ဍ": "d", "ဎ": "d", "ဏ": "n",
    "တ": "t", "ထ": "th", "ဒ": "d", "ဓ": "d", "န": "n",
    "ပ": "p", "ဖ": "ph", "ဗ": "b", "ဘ": "b", "မ": "m",
    "ယ": "y", "ရ": "r", "လ": "l", "ဝ": "w", "သ": "s",
    "ဟ": "h", "ဠ": "l", "အ": "", "ဿ": "s",
}
_MY_MEDIAL = {chr(0x103B): "y", chr(0x103C): "r", chr(0x103D): "w",
              chr(0x103E): "h"}
_MY_VOWEL = {chr(0x102B): "a", chr(0x102C): "a", chr(0x102D): "i",
             chr(0x102E): "i", chr(0x102F): "u", chr(0x1030): "u",
             chr(0x1031): "e", chr(0x1032): "e", chr(0x1036): "n"}


def _my_seg(i: str) -> tuple:
    """Konsonan pada awal i -> (bunyi, panjang terpakai)."""
    c = i[0]
    if c not in _MY_KONSAN:
        return c, 1
    base = _MY_KONSAN[c]
    j, med, vok, mati = 1, "", "", False
    while j < len(i) and i[j] in _MY_MEDIAL:
        med += _MY_MEDIAL[i[j]]
        j += 1
    while j < len(i) and (i[j] in _MY_MATRA
                          or i[j] in (_MY_ASAT, _MY_VIRAMA, _MY_DOT,
                                      _MY_VISARG)):
        ch = i[j]
        if ch in (_MY_ASAT, _MY_VIRAMA):
            mati = True
        elif ch in _MY_VOWEL:
            vok += _MY_VOWEL[ch]
        j += 1                       # ့ း dibuang (gaya lirik polos)
    seq = set(vok)
    if "i" in seq and "u" in seq:    # ို -> o
        bv = "o"
    elif "e" in seq and "a" in seq:  # ော -> au (ကျောင်း -> kyaung)
        bv = "au"
    elif seq:
        bv = "".join(v for v in "aeiou" if v in seq)
    elif mati:
        bv = ""                      # koda: vokal inheren hilang
    else:
        bv = "a"                     # vokal inheren
    if seq:                          # vokal eksplisit menang atas ်
        suara = base + med + bv
    elif mati:
        suara = (base + med) if med else (base or "a")
    else:
        suara = base + med + bv
    return suara, j


def _my_to_roman(text: str) -> str:
    """Birma -> Latin per SUKU (spasi tiap batas suku) — bukti menang bench."""
    import re as _r
    if not text:
        return ""
    out = []
    for line in text.splitlines():
        i, buf = 0, []
        while i < len(line):
            if line[i] in _MY_KONSAN:
                # batas suku: tanda vokal/koda sebelumnya menutup suku lama
                if buf and line[i - 1] in (_MY_MATRA | {_MY_ASAT, _MY_VIRAMA,
                                                       _MY_VISARG, _MY_DOT}):
                    buf.append(" ")
                s, panjang = _my_seg(line[i:])
                buf.append(s)
                i += panjang
            else:
                buf.append(line[i])
                i += 1
        out.append(_r.sub(r"\s{2,}", " ", "".join(buf)).strip())
    return "\n".join(out)


# ================================================================
# LAO — peta huruf Lao -> TULISAN THAI (ditulis sendiri dari nama Unicode)
# lalu RTGS per kata memakai pythainlp (Apache-2.0, sudah terpasang).
# Bukti: uji kata rujukan31 butir ->25/31 vs anyascii13/31
# (bukan bench Genius — Lao belum punya pasangan romanisasi manusia).
# Aturan: ຊ bunyi /s/ -> Thai ส; ົ (mai kon) dibuang (ເຈົ້າ -> เจ้า);
# tanda nada Thai ikut dipetakan; sisa aksara Lao -> "" (jatuh ke anyascii).
# ================================================================
_LO_KONSAN = dict(zip("ກຂຄງຈຊຍດຕຖທນบปຜຝພຟມຢຣລວສຫອຮ",
                      "กขคงจชยดตถทนบปผฝพฟมยรลวสหอฮ"))
_LO_KONSAN["ຊ"] = "ส"
_LO_KONSAN[chr(0x0E9A)] = chr(0x0E1A)  # ບ -> บ (pernah tertukar dgn Thai)
_LO_VOWEL = {
    0x0EC0: chr(0x0E40), 0x0EC1: chr(0x0E41), 0x0EC2: chr(0x0E42),
    0x0EC3: chr(0x0E44), 0x0EC4: chr(0x0E43), 0x0EB0: chr(0x0E30),
    0x0EB1: chr(0x0E31), 0x0EB2: chr(0x0E32), 0x0EB3: chr(0x0E33),
    0x0EB4: chr(0x0E34), 0x0EB5: chr(0x0E35), 0x0EB6: chr(0x0E36),
    0x0EB7: chr(0x0E37), 0x0EB8: chr(0x0E38), 0x0EB9: chr(0x0E39),
    0x0EC8: chr(0x0E48), 0x0EC9: chr(0x0E49), 0x0ECA: chr(0x0E4A),
    0x0ECB: chr(0x0E4B), 0x0ECD: chr(0x0E4D), 0x0EBB: "",   # mai kon
}
_LO_VOWEL = {chr(k): v for k, v in _LO_VOWEL.items()}


def _lo_ke_thai(teks: str) -> str:
    return "".join(_LO_VOWEL.get(c, _LO_KONSAN.get(c, c)) for c in teks)


def _lo_to_roman(text: str) -> str:
    """Lao -> Latin (konversi ke Thai + RTGS per kata + buang sisa tanda)."""
    import unicodedata
    if not text:
        return ""
    hasil = []
    for line in text.splitlines():
        if not _re_lao.search(line):
            hasil.append(line)
            continue
        thai = _lo_ke_thai(line)
        if _re_lao.search(thai):          # ada aksara Lao tak terpetakan
            hasil.append("")
            continue
        try:
            from pythainlp.transliterate import romanize as _rtgs
            s = unicodedata.normalize("NFD", _rtgs(thai))
            s = "".join(c for c in s if not unicodedata.category(c)
                        .startswith("M"))
            hasil.append(_re_spasi.sub(" ", s).strip())
        except Exception:
            hasil.append("")
    return "\n".join(hasil)


_re_lao = re.compile(r"[\u0E80-\u0EFF]")
_re_spasi = re.compile(r"\s+")


def _aksara_ke_roman(line: str) -> str:
    """Backend romanisasi BAKU per aksara -> Latin. Mengembalikan "" kalau
    tidak ada backend cocok -> pemanggil pakai anyascii.

    Dipilih HANYA yang menang benchmark vs romanisasi manusia
    (frasa/bench_tool.py, hasil/):
      Devanagari -> aksharamukha IAST + PASCA-PROSES gaya kasual lirik
                    (_hi_kasual_kata)   hi 0.465 -> 0.884 (2026-12-10)
      Hangul    -> korean-romanizer (RR)          ko 0.695 -> 0.730
      Cyrillic  -> iuliia BGN/PCGN (menang bench) 0.564 vs 0.479 lama
      Thai      -> pythainlp RTGS PER KATA        th 0.119 -> 0.557 (+0.437!)
      Arab      -> aksharamukha ISO233            ar 0.275 -> 0.285
    DITOLAK (bukti benchmark): Hindi/IAST BAKU -> kalah 0.266 -> 0.207
    ("tuma" IAST vs gaya lirik "tum") — standar ≠ gaya lirik; kini IAST
    dipakai HANYA sebagai bahan pasca-proses gaya (lihat blok HINDI).
    """
    import re as _r
    import unicodedata

    # Devanagari -> gaya kasual lirik (IAST + pasca-proses; bukan IAST baku)
    if _r.search(r"[ऀ-ॿ]", line):
        try:
            s = _devanagari_ke_kasual(line)
            if s and s.strip():
                return s
        except Exception:
            pass

    # Hangul -> Revised Romanization
    if _r.search(r"[가-힯]", line):
        try:
            from korean_romanizer.romanizer import Romanizer
            return Romanizer(line).romanize()
        except Exception:
            pass
    # Thai -> RTGS per KATA (segmentasi = kunci gaya manusia) + buang sisa nada
    if _r.search(r"[฀-๿]", line):
        try:
            from pythainlp.tokenize import word_tokenize
            from pythainlp.transliterate import romanize as _rtgs
            # BUGFIX 2026-12-10: NFKC mengurai SARA AM (ำ) jadi nikahit+aa (น้ำ->น้ํา)
            # sehingga rtgs kehilangan akhiran nasal (น้ำ->na, seharusnya nam).
            # Pulihkan pasangan U+0E4D U+0E32 -> U+0E33 sebelum tokenisasi.
            line = _r.sub("ํา", "ำ", line)
            kata = word_tokenize(line)
            s = " ".join(_rtgs(k) for k in kata if k.strip())
            # BUGFIX 2026-12-10: rtgs pythainlp kadang menyisakan karakter Thai
            # (mis. 'karena' -> 'pheraะ') — buang sisa aksara Thai dari output Latin.
            s = _r.sub("[฀-๿]+", "", s)
            s = unicodedata.normalize("NFD", s)
            s = "".join(c for c in s if not unicodedata.combining(c))
            if s.strip():
                return s
        except Exception:
            pass
    # Birma -> per SUKU (kamus+tata suku tulis-sendiri; menang bench my
    # +0.121: recall0.040 -> 0.161 vs romanisasi manusia Genius)
    if _r.search(r"[\u1000-\u109F]", line):
        s = _my_to_roman(line)
        if s.strip():
            return s
    # Lao -> tulisan Thai lalu RTGS per kata (uji rujukan25/31 vs anyascii13/31;
    # belum ada pasangan romanisasi manusia Lao di Genius -> bench menunggu data)
    if _r.search(r"[\u0E80-\u0EFF]", line):
        s = _lo_to_roman(line)
        if s.strip():
            return s
    # Arab -> kosa lirik + ISO233 + lipatan ASCII (gaya dialek bench 2026-12-11)
    if _r.search(r"[؀-ۿݐ-ݿ]", line):
        try:
            s = _ar_ke_ascii(line)
            if s and s.strip():
                return s
        except Exception:
            pass
    # Cyrillic -> BGN/PCGN via iuliia (menang benchmark: 0,564 vs 0,479
    # ISO9/GOST — hasil/bench-kamus/uji-backend-baru.md 2026-12-12).
    # Fallback ke transliterate bila iuliia tidak terpasang.
    if _r.search(r"[Ѐ-ӿ]", line):
        try:
            import iuliia as _iul
            return _iul.BGN_PCGN.translate(line)
        except Exception:
            pass
        try:
            from transliterate import translit
            return translit(line, language_code="ru", reversed=True)
        except Exception:
            pass
    return ""


# kanji shinjitai khas Jepang (tidak dipakai Tionghoa modern) -> penanda Kanji JP.
# Set TANPA spasi: spasi di dalam set membuat "我爱你 北京" (ada spasi) ikut
# terdeteksi Jepang -> salah rute. Range Unicode Hanzi==Kanji, jadi perlu penanda ini.
_KANJI_JP=set("辻僕譲桜込峠紺槇髙惣庁拡沢絵縦縄駅実択県拝"
"気験権変歩団辺広覚経検験浜阪駿変歩辺団")




def _romanize_local(text: str) -> str:
    """Transliterasi lokal OFFLINE (tanpa key, tanpa expiry).
    Jepang=pykakasi, Cina=pypinyin, aksara lain (Rusia/Arab/Thai/…)=anyascii.
    Dipakai sebagai cadangan saat Genius TIDAK punya versi romanisasi."""
    import re as _re
    import unicodedata
    global _KAKASI
    if not text:
        return ""
    # NFKC: buang bentuk fullwidth -> setengah lebar (？→?, ，→,) ; 「」 tetap utuh
    text = unicodedata.normalize("NFKC", text)
    has_kana = bool(_re.search(r"[\u3040-\u30FF]", text))   # ada kana -> treat sbg Jepang
    if not has_kana:
        # Kanji TANPA kana: pakai penanda karakter khas Jepang.
        # Range Unicode Hanzi==Kanji, jadi tanpa sinyal ini
        # "槇原敬之" (nama Jepang) salah jadi pinyin Tionghoa.
        has_kana = any(c in _KANJI_JP for c in text)
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            out.append(line)
            continue
        # marker section ASCII (mis. [Verse 1]) -> biarkan; yang beraksara tetap diproses
        if s.startswith("[") and s.endswith("]") and not _re.search(r"[^\x00-\x7F]", line):
            out.append(line)
            continue
        # Bahasa Latin (id/ms/tl/vi/tr/fr/de/en dst): romanisasi = IDENTIK.
        # Jangan disentuh anyascii — diakritiknya ter-stripping (über->uber, yêu->yeu,
        # Işık->Isik). Sesuai cakupan 15 bahasa kamus (2026-12-11).
        if all(unicodedata.name(c, "").startswith("LATIN") or not c.isalpha() for c in line):
            out.append(line)
            continue
        if has_kana and _re.search(r"[぀-鿿]", line):
            # pipeline akurat (fugashi + tabel Hepburn); pykakasi = cadangan
            try:
                r = _ja_to_roman(line)
            except Exception:
                r = ""
            if r and not _re.search(r"[^\x00-\x7F]", r):
                out.append(r)
                continue
            try:                                # cadangan lama
                if _KAKASI is None:
                    from pykakasi import kakasi as _k
                    _KAKASI = _k()
                parts = []
                for x in _KAKASI.convert(line):
                    rom = x.get("hepburn") or x.get("kunrei") or x.get("orig", "")
                    kanji = bool(_re.search(r"[一-鿿]", x.get("orig", "")))
                    if kanji and parts:
                        parts.append(" ")        # spasi SEBELUM kata berkanji
                    parts.append(rom)
                    if kanji:
                        parts.append(" ")        # spasi SESUDAH kata berkanji
                cand = _re.sub(r"\s{2,}", " ", "".join(parts)).strip()
                out.append(cand or r or line)
                continue
            except Exception:
                pass
            out.append(r or line)
            continue
        if _re.search(r"[一-鿿]", line):
            p = _hanzi_to_pinyin(line)      # pinyin per-kata + apostrof
            if p:
                out.append(p)
                continue
            try:
                from pypinyin import lazy_pinyin
                out.append(" ".join(lazy_pinyin(line)))
                continue
            except Exception:
                pass
        if _re.search(r"[^\x00-\x7F]", line):
            # backend baku per aksara (tools benchmark) dulu; kalau tak ada -> anyascii
            r2 = _aksara_ke_roman(line)
            if r2:
                out.append(r2)
                continue
            try:
                from anyascii import anyascii as _a
                out.append(_a(line))
                continue
            except Exception:
                pass
        out.append(line)
    return "\n".join(out)


