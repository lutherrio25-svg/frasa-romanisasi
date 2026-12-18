# -*- coding: utf-8 -*-
"""Bangun kamus/06-kelancaran/ngram-indonesian-santai.json dari korpus dialog & medsos
untuk mendukung beam search & reranking pada mode gaya='santai' / 'gaul'.
"""
import json, os, re, unicodedata
from collections import Counter

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUMBER_DIR = os.path.join(_ROOT, "laboratorium", "sumber")
OUT_06 = os.path.join(_ROOT, "kamus", "06-kelancaran")
UJI_MD = os.path.join(_ROOT, "kamus", "03-arti-dan-bukti", "padanan-kalimat-tatoeba.md")

_norm = lambda s: unicodedata.normalize("NFC", s).strip().lower()
_token = lambda s: re.findall(r"[^\W\d_]+", _norm(s), flags=re.UNICODE)

PENANDA_SANTAI = {
    "aku", "gue", "gw", "kamu", "lo", "lu", "nggak", "gak", "ga", "udah", "udh",
    "lagi", "bakal", "kenapa", "gimana", "tapi", "cuma", "aja", "pas", "kalau",
    "kalo", "kayak", "banget", "bgt", "dong", "sih", "nih", "tuh", "deh", "kok",
    "kan", "ya", "yuk", "bilang", "bikin", "kasih", "ngasih", "perhatiin", "artiin"
}

def _muat_kalimat_uji():
    uji = set()
    if os.path.isfile(UJI_MD):
        for ln in open(UJI_MD, encoding="utf-8"):
            if ln.startswith("|") and "(ind)" in ln:
                sel = [c.strip() for c in ln.strip().strip("|").split("|")]
                if len(sel) >= 4:
                    uji.add(_norm(sel[3]))
    return uji

def bangun_lm_santai(batas_uni=35000, batas_bi=90000, batas_tri=180000):
    kalimat_uji = _muat_kalimat_uji()
    uni, bi, tri = Counter(), Counter(), Counter()
    total_kal = 0

    def _proses(teks, bobot_dasar=1):
        nonlocal total_kal
        if _norm(teks) in kalimat_uji:
            return
        # Bersihkan URL, mention @user, dan hashtag #tag khas media sosial
        teks = re.sub(r"https?://\S+|@\w+|#\w+", " ", teks)
        ws = _token(teks)
        if not (2 <= len(ws) <= 30):
            return

        # Beri bobot 2x jika kalimat mengandung penanda percakapan sehari-hari
        bobot = bobot_dasar * (2 if any(w in PENANDA_SANTAI for w in ws) else 1)
        seq = ["<s>"] + ws + ["</s>"]
        for i in range(len(seq)):
            if seq[i] not in ("<s>", "</s>"):
                uni[seq[i]] += bobot
            if i + 1 < len(seq):
                bi[f"{seq[i]} {seq[i+1]}"] += bobot
            if i + 2 < len(seq):
                tri[f"{seq[i]} {seq[i+1]} {seq[i+2]}"] += bobot
        total_kal += 1

    # 1. Korpus khusus percakapan & medsos (laboratorium/sumber/santai/*.txt atau *.tsv)
    santai_dir = os.path.join(SUMBER_DIR, "santai")
    if os.path.isdir(santai_dir):
        for fn in sorted(os.listdir(santai_dir)):
            fp = os.path.join(santai_dir, fn)
            if not os.path.isfile(fp):
                continue
            for ln in open(fp, encoding="utf-8", errors="ignore"):
                kol = ln.rstrip("\n").split("\t")
                _proses(kol[-1] if len(kol) > 1 else kol[0], bobot_dasar=2)

    # 2. Tatoeba Indonesian (dialog penutur asli)
    tatoeba_id = os.path.join(SUMBER_DIR, "tatoeba", "ind_sentences.tsv")
    if os.path.isfile(tatoeba_id):
        for ln in open(tatoeba_id, encoding="utf-8", errors="ignore"):
            bagian = ln.rstrip("\n").split("\t")
            if len(bagian) >= 3 and bagian[1] == "ind":
                _proses(bagian[2], bobot_dasar=3)

    data = {
        "_meta": {
            "gaya": "santai",
            "sumber": ["Tatoeba Indonesian (CC-BY 2.0)", "Korpus Dialog & Medsos Terbuka"],
            "total_kalimat": total_kal,
        },
        "unigram": dict(uni.most_common(batas_uni)),
        "bigram": {k: v for k, v in bi.most_common(batas_bi) if v >= 2},
        "trigram": {k: v for k, v in tri.most_common(batas_tri) if v >= 2},
    }

    os.makedirs(OUT_06, exist_ok=True)
    out_path = os.path.join(OUT_06, "ngram-indonesian-santai.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

    print(f"[LM-SANTAI] {total_kal} kalimat -> uni={len(data['unigram'])} bi={len(data['bigram'])} tri={len(data['trigram'])}")
    print(f"Tersimpan di: {out_path}")

if __name__ == "__main__":
    bangun_lm_santai()
