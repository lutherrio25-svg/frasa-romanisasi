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
import re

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
_BACAAN_LIRIK = {"明日": "アシタ"}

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
    out = re.sub(r"\s+([,.\"])", r"\1", out)     # " , " -> ", "
    return re.sub(r"\s{2,}", " ", out).strip()


def _re_kana(s: str) -> bool:
    import re as _r
    return bool(_r.search(r"[぀-ヿ]", s or ""))


def _hanzi_to_pinyin(line: str) -> str:
    """Tionghoa -> pinyin PER KATA (jieba) + apostrof liaison gaya manusia
    (亲爱 -> qin'ai, 天鹅 -> tian'e). Fallback: pinyin per-karakter."""
    try:
        import jieba
        jieba.setLogLevel(60)
        from pypinyin import lazy_pinyin
    except Exception:
        try:
            from pypinyin import lazy_pinyin
            return " ".join(lazy_pinyin(line))
        except Exception:
            return ""
    out: list[str] = []
    prev_hanzi = False
    for w in jieba.lcut(line):
        if not w:
            continue
        if all("一" <= c <= "鿿" for c in w):
            syl = lazy_pinyin(w)
            if len(syl) >= 3:
                buf = " ".join(syl)       # frasa panjang: wo ai ni (bukan wo'aini)
            else:
                buf = ""
                for s in syl:
                    if buf and buf[-1] in "aoeng" and s[:1] in "aeiou":
                        buf += "'"        # qin+ai -> qin'ai (gaya manusia)
                    buf += s
            if prev_hanzi:
                out.append(" ")            # spasi ANTAR kata
            out.append(buf)
            prev_hanzi = True
        else:
            out.append(w)                  # spasi / tanda baca / Latin: apa adanya
            prev_hanzi = False
    return "".join(out)


def _aksara_ke_roman(line: str) -> str:
    """Backend romanisasi BAKU per aksara -> Latin. Mengembalikan "" kalau
    tidak ada backend cocok -> pemanggil pakai anyascii.

    Dipilih HANYA yang menang benchmark vs romanisasi manusia
    (frasa/bench_tool.py, hasil/):
      Hangul    -> korean-romanizer (RR)          ko 0.695 -> 0.730
      Cyrillic  -> transliterate (ISO9/GOST)      ru 0.764 -> 0.851
      Thai      -> pythainlp RTGS PER KATA        th 0.119 -> 0.557 (+0.437!)
      Arab      -> aksharamukha ISO233            ar 0.275 -> 0.285
    DITOLAK (bukti benchmark): Hindi/IAST -> kalah0.266 ->0.207
    ("tuma" IAST vs gaya lirik "tum") — standar ≠ gaya lirik.
    """
    import re as _r
    import unicodedata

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
            kata = word_tokenize(line)
            s = " ".join(_rtgs(k) for k in kata if k.strip())
            s = unicodedata.normalize("NFD", s)
            s = "".join(c for c in s if not unicodedata.combining(c))
            if s.strip():
                return s
        except Exception:
            pass
    # Arab -> ISO233 (nama src "Arab" = lookup paling bersih di aksharamukha)
    if _r.search(r"[؀-ۿݐ-ݿ]", line):
        try:
            import warnings as _w
            from aksharamukha.transliterate import convert_default
            with _w.catch_warnings():
                _w.simplefilter("ignore")
                s = convert_default("Arab", "ISO233", line)
            if s and s != line:
                return s
        except Exception:
            pass
    # Cyrillic -> ISO9/GOST (gaya romanisasi manusia)
    if _r.search(r"[Ѐ-ӿ]", line):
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


