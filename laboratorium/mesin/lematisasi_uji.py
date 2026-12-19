# -*- coding: utf-8 -*-
# Harness lemmatisasi TERPISAH - panggil mesin/lemmatizer.py langsung
# (bukan lewat mesin/terjemahan.py). 200 kata berimbuhan per bahasa;
# lemma emas diambil dari bank kamus/07-terverifikasi [wajib ada di bank].
# Pakai: python "laboratorium/mesin/lematisasi_uji.py" sebelum|sesudah
import importlib.util
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

BANK07 = {
    "id": "indonesian-1.md", "ms": "malay-1.md", "th": "thai-1.md",
    "vi": "vietnamese-1.md", "tl": "tagalog-1.md", "ja": "japanese-1.md",
    "ko": "korean-1.md", "ru": "russian-1.md", "zh": "chinese-1.md",
    "km": "khmer-1.md", "lo": "lao-1.md",
}


def muat_lemmatizer():
    path = os.path.join(REPO, "mesin", "lemmatizer.py")
    spec = importlib.util.spec_from_file_location("lemmatizer_uji", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def bank(lang):
    kata = set()
    path = os.path.join(REPO, "kamus", "07-terverifikasi", BANK07[lang])
    with open(path, encoding="utf-8") as fh:
        for baris in fh:
            if not baris.startswith("|"):
                continue
            kol = [c.strip() for c in baris.strip().strip("|").split("|")]
            if len(kol) >= 2 and kol[0].isdigit() and kol[1]:
                kata.add(kol[1])
    return kata


def akar_dipilih(semua, pred, n=300):
    daftar = [w for w in sorted(semua) if pred(w)]
    if not daftar:
        return []
    langkah = max(1, len(daftar) // n)
    return daftar[::langkah][:n]


def rakit(kategori, akar2, n=200):
    hasil, sudah = [], set()
    gi = 0
    guard = 0
    while len(hasil) < n and guard < n * 400:
        guard += 1
        for f in kategori:
            for _ in range(len(akar2)):
                r = akar2[gi % len(akar2)]
                gi += 1
                try:
                    s = f(r)
                except Exception:
                    s = None
                if s and s not in sudah:
                    sudah.add(s)
                    hasil.append([s, r])
                    break
            if len(hasil) >= n:
                break
    return hasil


# ------------------------------------------------------- id / ms (meN peN)
KAT_NS = [
    lambda r: "mem" + r[1:] if r[0] == "p" else None,
    lambda r: "mem" + r if r[0] in "bm" else None,
    lambda r: "men" + r[1:] if r[0] == "t" else None,
    lambda r: "men" + r if r[0] in "dcj" else None,
    lambda r: "meny" + r[1:] if r[0] == "s" else None,
    lambda r: "meng" + r[1:] if r[0] == "k" else None,
    lambda r: "meng" + r if r[0] in "ghaiueo" else None,
    lambda r: "me" + r if r[0] in "lrwy" else None,
    lambda r: "pem" + r[1:] if r[0] == "p" else None,
    lambda r: "pem" + r if r[0] in "bm" else None,
    lambda r: "pen" + r[1:] if r[0] == "t" else None,
    lambda r: "pen" + r if r[0] in "dcj" else None,
    lambda r: "peny" + r[1:] if r[0] == "s" else None,
    lambda r: "peng" + r[1:] if r[0] == "k" else None,
    lambda r: "peng" + r if r[0] in "ghaiueo" else None,
    lambda r: "pe" + r if r[0] in "lrwy" else None,
    lambda r: "ber" + r,
    lambda r: "ter" + r,
    lambda r: "di" + r,
    lambda r: r + "kan",
    lambda r: r + "i" if not r.endswith("i") else None,
    lambda r: r + "an" if not r.endswith("n") else None,
    lambda r: r + "nya",
    lambda r: r + "ku",
    lambda r: r + "mu",
    lambda r: r + "lah",
    lambda r: r + "kah",
    lambda r: r + "pun",
    lambda r: r + "-" + r,
    lambda r: "ke" + r + "an",
    lambda r: "men" + r[1:] + "kan" if r[0] == "t" else None,
    lambda r: "mem" + r[1:] + "i" if r[0] == "p" else None,
    lambda r: "ber" + r + "kan",
    lambda r: "peng" + r + "an" if r[0] in "ghaiueo" else None,
]
KAT_ID = KAT_NS + [lambda r: r + "in"]
KAT_MS = KAT_NS

# ------------------------------------------------------------------- th
KAT_TH = [
    lambda r: "ความ" + r,
    lambda r: "การ" + r,
    lambda r: "ผู้" + r,
    lambda r: "นัก" + r,
    lambda r: "อย่าง" + r,
    lambda r: "เจ้า" + r,
    lambda r: r + "ๆ",
    lambda r: r + "แล้ว",
    lambda r: r + "ได้",
    lambda r: "ไม่" + r,
    lambda r: "กำลัง" + r,
    lambda r: "จะ" + r,
]

# ------------------------------------------------------------------- vi
KAT_VI = [
    lambda r: "siêu" + r,
    lambda r: "phi" + r,
    lambda r: "vô" + r,
    lambda r: "bất" + r,
    lambda r: "tự" + r,
    lambda r: r + "hóa",
    lambda r: r + "viên",
    lambda r: r + "gia",
    lambda r: r + "tử",
    lambda r: r + "cơ",
    lambda r: r + " " + r,
    lambda r: "đã " + r,
    lambda r: "đang " + r,
    lambda r: "sẽ " + r,
    lambda r: "không " + r,
]

# ------------------------------------------------------------------- tl
KAT_TL = [
    lambda r: "mag" + r,
    lambda r: "nag" + r,
    lambda r: "ma" + r,
    lambda r: "na" + r,
    lambda r: "pag" + r,
    lambda r: "i" + r,
    lambda r: r[0] + "um" + r[1:] if len(r) >= 4 else None,
    lambda r: r[0] + "in" + r[1:] if len(r) >= 4 else None,
    lambda r: r[:2] + r if len(r) >= 4 else None,
    lambda r: r[0] + "um" + r[:2] + r if len(r) >= 4 else None,
]

# ------------------------------------------------------------------- ja
_A_ROW = {"う": "わ", "く": "か", "ぐ": "が", "す": "さ", "つ": "た",
          "ぬ": "な", "ぶ": "ば", "む": "ま", "る": "ら"}
_I_ROW = {"う": "い", "く": "き", "ぐ": "ぎ", "す": "し", "つ": "ち",
          "ぬ": "に", "ぶ": "び", "む": "み", "る": "り"}
_PAST = {"う": "った", "く": "いた", "ぐ": "いだ", "す": "した", "つ": "った",
         "ぬ": "んだ", "ぶ": "んだ", "む": "んだ", "る": "った"}
KAT_JA = [
    lambda r: r[:-1] + _A_ROW[r[-1]] + "ない" if r[-1] in _A_ROW and len(r) >= 2 else None,
    lambda r: r[:-1] + _PAST[r[-1]] if r[-1] in _PAST and len(r) >= 2 else None,
    lambda r: r[:-1] + _I_ROW[r[-1]] + "ます" if r[-1] in _I_ROW and len(r) >= 2 else None,
    lambda r: r[:-1] + _I_ROW[r[-1]] + "たい" if r[-1] in _I_ROW and len(r) >= 2 else None,
    lambda r: r[:-1] + "ない" if r[-1] == "る" and len(r) >= 3 else None,
    lambda r: r[:-1] + "た" if r[-1] == "る" and len(r) >= 3 else None,
    lambda r: r[:-1] + "なかった" if r[-1] == "る" and len(r) >= 3 else None,
    lambda r: r[:-1] + "られる" if r[-1] == "る" and len(r) >= 3 else None,
]

# ------------------------------------------------------------------- ko
KAT_KO = [
    (lambda r, s=s: r[:-1] + s if r.endswith("다") and len(r) >= 2 else None)
    for s in ["었다", "았다", "는다", "ㅂ니다", "습니다", "어요", "아요",
              "지 않았다", "고 싶다", "네요"]
]

# ------------------------------------------------------------------- ru
KAT_RU = [
    (lambda r, s=s: r[:-2] + s if r.endswith("ть") and len(r) >= 4 else None)
    for s in ["л", "ла", "ло", "ли", "ю", "ешь", "ет", "ют", "ут", "ят"]
]

# ------------------------------------------------------------------- zh
KAT_ZH = [
    lambda r: r + "了", lambda r: r + "过", lambda r: r + "会",
    lambda r: r + "没", lambda r: r + "不", lambda r: r + "将",
    lambda r: r + r if len(r) == 1 else None,
]

# ------------------------------------------------------------------ km/lo
KAT_KM = [
    (lambda r, s=s: r + s) for s in ["ហើយ", "កំពុង", "នឹង", "មិន", "រួច"]
]
KAT_LO = [
    (lambda r, s=s: r + s) for s in ["ແລ້ວ", "ກຳລັງ", "ຈະ", "ບໍ່"]
]


def bangun_id(b):
    return rakit(KAT_ID, akar_dipilih(b, lambda w: re.fullmatch(r"[a-z]{4,8}", w)), 200)


def bangun_ms(b):
    return rakit(KAT_MS, akar_dipilih(b, lambda w: re.fullmatch(r"[a-z]{4,8}", w)), 200)


def bangun_th(b):
    return rakit(KAT_TH, akar_dipilih(b, lambda w: re.fullmatch(r"[\u0E00-\u0E7F]{2,8}", w)), 200)


def bangun_vi(b):
    return rakit(KAT_VI, akar_dipilih(b, lambda w: w.isalpha() and " " not in w and 2 <= len(w) <= 10), 200)


def bangun_tl(b):
    return rakit(KAT_TL, akar_dipilih(b, lambda w: re.fullmatch(r"[a-z]{3,8}", w)), 200)


def bangun_ja(b):
    return rakit(KAT_JA, akar_dipilih(b, lambda w: re.fullmatch(r"[ぁ-んァ-ヶ一-龥々ー]{2,6}", w)), 200)


def bangun_ko(b):
    return rakit(KAT_KO, akar_dipilih(b, lambda w: w.endswith("다") and 2 <= len(w) <= 6), 200)


def bangun_ru(b):
    return rakit(KAT_RU, akar_dipilih(b, lambda w: w.endswith("ть") and 4 <= len(w) <= 12), 200)


def bangun_zh(b):
    return rakit(KAT_ZH, akar_dipilih(b, lambda w: re.fullmatch(r"[\u4e00-\u9fff]{1,2}", w)), 200)


def bangun_km(b):
    return rakit(KAT_KM, akar_dipilih(b, lambda w: re.fullmatch(r"[\u1780-\u17FF]{2,8}", w)), 200)


def bangun_lo(b):
    return rakit(KAT_LO, akar_dipilih(b, lambda w: re.fullmatch(r"[\u0E80-\u0EFF]{2,8}", w)), 200)


BANGUN = {
    "id": bangun_id, "ms": bangun_ms, "th": bangun_th, "vi": bangun_vi,
    "tl": bangun_tl, "ja": bangun_ja, "ko": bangun_ko, "ru": bangun_ru,
    "zh": bangun_zh, "km": bangun_km, "lo": bangun_lo,
}


def uji_bahasa(lang, mod, items, b):
    ada = (lambda w: w in b)
    benar = 0
    di_bank = 0
    salah = []
    for surf, gold in items:
        d = mod.lemmatize_token(surf, lang, ada)
        if d["lemma"] in b:
            di_bank += 1
        if d["lemma"] == gold and gold in b:
            benar += 1
        elif len(salah) < 5:
            salah.append({"surface": surf, "harap": gold, "dapat": d["lemma"]})
    n = max(1, len(items))
    return {"total": len(items), "benar": benar,
            "akurasi_persen": round(100.0 * benar / n, 1),
            "lemma_di_bank_persen": round(100.0 * di_bank / n, 1),
            "contoh_salah": salah}


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else "sebelum"
    mod = muat_lemmatizer()
    hasil = {}
    for lang in ["id", "ms", "th", "vi", "tl", "ja", "ko", "ru", "zh", "km", "lo"]:
        b = bank(lang)
        items = BANGUN[lang](b)
        hasil[lang] = uji_bahasa(lang, mod, items, b)
        hasil[lang]["kata_uji"] = len(items)
        print("%-3s n=%-3d akurasi=%-5s lemma_di_bank=%s" % (
            lang, len(items), hasil[lang]["akurasi_persen"],
            hasil[lang]["lemma_di_bank_persen"]))
        for s in hasil[lang]["contoh_salah"][:3]:
            print("     salah: %s | harap=%s | dapat=%s" % (s["surface"], s["harap"], s["dapat"]))
    out = os.path.join(REPO, "laboratorium", "mesin", "lematisasi_hasil_%s.json" % label)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(hasil, fh, ensure_ascii=False, indent=1)
    print("TULIS:", out)


if __name__ == "__main__":
    main()
