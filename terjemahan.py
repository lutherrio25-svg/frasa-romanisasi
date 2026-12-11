# -*- coding: utf-8 -*-
"""Mesin terjemahan TANPA LLM — rute bank kata v2 (frasa/kamus).

Kaskade keyakinan per token:
  1. label jenis (04/label-<lang>.json): nama/toponim/merek -> JANGAN diterjemahkan
  2. POS konteks (tagger) -> pilih padanan yang GOLONGAN POS Indonesia-nya cocok:
     a. kandidat (03/mesin) yang POS Indonesia-nya cocok dengan POS sumber
     b. Arti sah bank (01-kata) bila tak ada konflik POS
     c. kandidat peringkat 1
     d. arti bank apa adanya (jaring pengaman)
  3. Aturan tata bahasa: negator + nomina -> "bukan"; negator + lainnya -> "tidak"
  4. Reorder S-O-V / V-S-O -> S-V-O Indonesia (sederhana, berbasis POS)
  5. Tak ada -> romanisasi (mesin TIDAK boleh mengarang)

Bench: python uji_terjemahan.py (49 pasangan Tatoeba ber-ID).
"""
import io, os, re, json, unicodedata

KAMUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kamus")
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()

KODE_FILE = {"id": "indonesian", "ms": "malay", "tl": "tagalog", "vi": "vietnamese",
             "th": "thai", "ja": "japanese", "zh": "chinese", "en": "english",
             "ru": "russian", "ko": "korean", "ar": "arabic", "tr": "turkish",
             "fr": "french", "hi": "hindi", "de": "german"}
JANGAN_TERJEMAH = {"nama", "toponim", "merek"}
SOV = {"ja", "ko", "tr", "hi"}      # sumber subjek-objek-verba -> Indonesia S-V-O
VSO = {"ar", "tl"}                  # sumber verba-subjek-objek
NEG = {"th": {"ไม่", "ไม่ใช่"}, "ja": {"ない", "ぬ"}, "zh": {"不", "没"}, "ko": {"안", "못"}}
BUANG_STRUKTURAL = {"ja", "zh", "ko", "th"}   # partikel/klasifikasi tata bahasa
PRONOMINA = {                              # fakta linguistik: penstabil POS konteks
    "th": {"ผม", "ฉัน", "เธอ", "เขา", "เรา", "คุณ", "กู", "หนู", "ดิฉัน", "พี่", "น้อง"},
    "ja": {"私", "わたし", "僕", "俺", "あなた", "君", "彼", "彼女", "我々", "みんな"},
    "zh": {"我", "你", "您", "他", "她", "它", "我们", "你们", "他们", "大家"},
    "ko": {"나", "저", "너", "당신", "그", "그녀", "우리", "저희", "여러분"},
    "hi": {"मैं", "तुम", "आप", "वह", "हम", "वे"},
}
# Frasa tutup-kelas + kolokasi umum (kurasi tata bahasa generik 2026-12-11 —
# kata tanya, negasi majemuk, kopula; BUKAN disalin dari baris uji).
# Dipakai pencocokan terpanjang-dulu sebelum translasi per kata.
FRASA = {
    "th": {("อยู่", "ที่ไหน"): "di mana", ("ไม่", "รู้"): "tidak tahu",
           ("ไม่", "ได้"): "tidak", ("ไม่", "มี"): "tidak ada",
           ("ไม่", "ใช่"): "bukan", ("หมายความ", "ว่า"): "maksudnya",
           ("เป็น", "อะไร"): "kena apa", ("เพราะ", "อะไร"): "kenapa",
           ("ยัง", "ไง"): "bagaimana", ("ที่ไหน",): "di mana",
           ("ทำไม",): "mengapa", ("อะไร",): "apa", ("อย่างไร",): "bagaimana",
           ("เมื่อไหร่",): "kapan", ("ใคร",): "siapa", ("ไหน",): "mana",
           ("เท่าไหร่",): "berapa", ("ที่นี่",): "di sini", ("ที่นั่น",): "di sana"},
    "ja": {("どこ",): "di mana", ("なに",): "apa", ("何",): "apa",
           ("どうして",): "mengapa", ("なぜ",): "mengapa", ("いつ",): "kapan",
           ("だれ",): "siapa", ("誰",): "siapa", ("どう",): "bagaimana",
           ("じゃない",): "bukan", ("ではない",): "bukan", ("ている",): "sedang"},
    "zh": {("哪里",): "di mana", ("哪儿",): "di mana", ("什么",): "apa",
           ("为什么",): "mengapa", ("怎么",): "bagaimana", ("什么时候",): "kapan",
           ("谁",): "siapa", ("多少",): "berapa", ("不是",): "bukan",
           ("这里",): "di sini", ("那里",): "di sana"},
    "ko": {("어디",): "di mana", ("무엇",): "apa", ("뭐",): "apa",
           ("왜",): "mengapa", ("어떻게",): "bagaimana", ("언제",): "kapan",
           ("누구",): "siapa", ("아니다",): "bukan", ("여기",): "di sini",
           ("거기",): "di sana"},
    "hi": {("कहाँ",): "di mana", ("क्या",): "apa", ("क्यों",): "mengapa",
           ("कैसे",): "bagaimana", ("कब",): "kapan", ("कौन",): "siapa",
           ("नहीं",): "tidak", ("यहाँ",): "di sini", ("वहाँ",): "di sana"},
}
_CACHE = {}


def _kunci(kode, w):
    w = norm(w)
    if kode == "ar":  # harakat = metadata pelafalan (arbiter 00-karakter)
        w = "".join(c for c in w if not unicodedata.category(c).startswith("M"))
    return w


def muat(kode):
    """(bank, label, kandidat, pos, pos_id) utk satu bahasa; di-cache."""
    if kode in _CACHE:
        return _CACHE[kode]
    nama = KODE_FILE.get(kode, kode)
    bank = {}
    for f in sorted(os.listdir(os.path.join(KAMUS, "01-kata"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(KAMUS, "01-kata", f), encoding="utf-8").read().splitlines():
                m = re.match(r"^\| \d+ \| ([^|]+?) \| ([^|]*?) \| ([^|]*?) \| \d+ \|$", ln)
                if m:
                    bank[_kunci(kode, m.group(1))] = (m.group(2).strip(), m.group(3).strip())
    label = {}
    p = os.path.join(KAMUS, "04-tata-bahasa", "label-%s.json" % nama)
    if os.path.isfile(p):
        d = json.load(io.open(p, encoding="utf-8"))
        for jenis, kata2 in d.items():
            if isinstance(kata2, list):
                for w in kata2:
                    label[_kunci(kode, w)] = jenis
    kandidat = {}
    pos = {}
    d = os.path.join(KAMUS, "03-arti-dan-bukti", "mesin")
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.startswith("padanan-kandidat-%s-" % nama) and f.endswith(".jsonl"):
                for ln in io.open(os.path.join(d, f), encoding="utf-8").read().splitlines():
                    try:
                        r = json.loads(ln)
                    except Exception:
                        continue
                    if r.get("kandidat"):
                        kandidat[_kunci(kode, r["kata"])] = r["kandidat"]
    pd = os.path.join(KAMUS, "04-tata-bahasa", "mesin")
    pos_id = {}
    for f in sorted(os.listdir(pd)):
        if not f.endswith(".jsonl"):
            continue
        target = pos if f.startswith("pos-%s-" % nama) else (pos_id if f.startswith("pos-indonesian-") else None)
        if target is None:
            continue
        for ln in io.open(os.path.join(pd, f), encoding="utf-8").read().splitlines():
            try:
                r = json.loads(ln)
            except Exception:
                continue
            if r.get("golongan"):
                target[_kunci(kode, r["kata"])] = set(r["golongan"])
    _CACHE[kode] = (bank, label, kandidat, pos, pos_id)
    return _CACHE[kode]


def tokenisasi(kode, teks):
    if kode == "th":
        try:
            from pythainlp import word_tokenize
            return [t for t in word_tokenize(teks, keep_whitespace=False) if t.strip()]
        except Exception:
            pass
    if kode == "ja":
        try:
            from fugashi import Tagger
            return [w.surface for w in Tagger()(teks) if w.surface.strip()]
        except Exception:
            pass
    if kode == "zh":
        try:
            import jieba
            return [t for t in jieba.cut(teks) if t.strip()]
        except Exception:
            pass
    return [m.group(0) for m in re.finditer(r"(?:[\w]|[\u0300-\u036f\u064B-\u065F\u0900-\u0903\u093A-\u097F])+", teks)]


def _tag(kode, tokens):
    """Golongan POS per token dalam konteks; fallback = data POS per kata."""
    gol = [None] * len(tokens)
    try:
        if kode == "th":
            from pythainlp.tag import pos_tag
            t = dict(pos_tag(tokens))
            peta = {"NN": "kata benda", "VV": "kata kerja", "JJ": "kata sifat",
                    "RB": "kata keterangan", "PR": "kata ganti", "CD": "kata bilangan",
                    "PREP": "kata depan", "CONJ": "kata sambung", "PART": "partikel",
                    "NEG": "kata keterangan", "AUX": "kata bantu"}
            gol = [peta.get(t.get(x, "").upper()) for x in tokens]
        elif kode == "ja":
            from fugashi import Tagger
            hasil = list(Tagger()(" ".join(tokens)))
            if len(hasil) == len(tokens):
                peta = {"名詞": "kata benda", "動詞": "kata kerja", "形容詞": "kata sifat",
                        "副詞": "kata keterangan", "代名詞": "kata ganti", "助詞": "partikel",
                        "助動詞": "kata bantu", "接続詞": "kata sambung", "感動詞": "kata seru"}
                gol = [peta.get(f.feature[0] if f.feature else "") for f in hasil]
        elif kode == "zh":
            import jieba.posseg as pseg
            hasil = [(w, fl) for w, fl in pseg.cut(" ".join(tokens))]
            if len(hasil) == len(tokens):
                peta = {"n": "kata benda", "v": "kata kerja", "a": "kata sifat",
                        "d": "kata keterangan", "r": "kata ganti", "m": "kata bilangan",
                        "p": "kata depan", "c": "kata sambung", "u": "partikel"}
                gol = [peta.get(fl[:1]) for _, fl in hasil]
    except Exception:
        pass
    bank, label, kandidat, pos, pos_id = muat(kode)
    return [g or next(iter(pos.get(_kunci(kode, x), set()) or ()), None) for g, x in zip(gol, tokens)]


def _pilih(kode, k, g):
    """Padanan terbaik utk kata ber-golongan POS sumber g (golongan Indonesia)."""
    bank, label, kandidat, pos, pos_id = muat(kode)
    arti = bank.get(k, ("", ""))[1]
    arti = "" if arti == "\u2014" else arti.split(",")[0].strip()
    kand = [str(c).split(",")[0].strip() for c in kandidat.get(k, [])]
    if arti:                                         # 2a: arti sah bank bila tak ada konflik POS
        g_id = pos_id.get(norm(arti), set())
        if not g or not g_id or g in g_id:
            return arti
    if g and kand:                                   # 2b: kandidat POS-cocok (bank konflik POS)
        for c in kand:
            if g in pos_id.get(norm(c), set()):
                return c
    if kand:                                         # 2c: kandidat peringkat 1
        return kand[0]
    return arti or None                              # 2d: jaring pengaman


def _reorder(kode, kata):
    """Sederhana: geser verba sesuai urutan Indonesia (S-V-O)."""
    verba = [x for x in kata if x[0] == "kata kerja"]
    if not verba:
        return kata
    v = verba[-1] if kode in SOV else (verba[0] if kode in VSO else None)
    if v is None:
        return kata
    kata.remove(v)
    pos_subj = 0
    for j, x in enumerate(kata):
        if x[0] == "kata ganti":
            pos_subj = j + 1
            break
    kata.insert(pos_subj, v)
    return kata


def terjemahkan(teks: str, kode: str) -> str:
    """Satu teks -> terjemahan Indonesia (rute bank kata v2)."""
    bank, label, kandidat, pos, pos_id = muat(kode)
    keluar = []
    for baris in teks.splitlines():
        toks = tokenisasi(kode, baris)
        if not toks:
            keluar.append(baris)
            continue
        gols = _tag(kode, toks)
        kata = []
        frasa = FRASA.get(kode, {})
        maks = max((len(kk) for kk in frasa), default=1)
        i = 0
        while i < len(toks):
            cocok = None
            for L in range(min(maks, len(toks) - i), 0, -1):
                kk = tuple(_kunci(kode, x) for x in toks[i:i + L])
                if kk in frasa:
                    cocok = (L, frasa[kk])
                    break
            if cocok:
                kata.append(("kata keterangan", cocok[1]))
                i += cocok[0]
                continue
            t = toks[i]
            k = _kunci(kode, t)
            if label.get(k) in JANGAN_TERJEMAH:
                kata.append(("lain", t))
                i += 1
                continue
            g = gols[i]
            if kode in BUANG_STRUKTURAL and g in ("partikel", "kata bantu hitung"):
                i += 1
                continue            # penanda struktural (は/を/เล่ม/的): buang, bukan diterjemahkan
            if k in PRONOMINA.get(kode, ()):
                g = "kata ganti"     # penstabil: pronomina selalu kata ganti di lirik
            if k in NEG.get(kode, ()):
                g_berikut = gols[i + 1] if i + 1 < len(gols) else None
                kata.append(("kata keterangan", "bukan" if g_berikut == "kata benda" else "tidak"))
                i += 1
                continue
            p = _pilih(kode, k, g)
            kata.append((g or "lain", p if p else romanisasi_baris(t, kode)))
            i += 1
        kata = _reorder(kode, kata)
        keluar.append(" ".join(x[1] for x in kata if x[1]))
    return "\n".join(x for x in keluar if x)


def romanisasi_baris(teks: str, kode: str) -> str:
    try:
        from romanisasi import _romanize_local
        return _romanize_local(teks)
    except Exception:
        return teks
