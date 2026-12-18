# -*- coding: utf-8 -*-
"""guru_opus.py — model guru OPUS-MT [Helsinki-NLP, CC-BY-4.0] utk distilasi frasa.

CATATAN MODEL [cek API HuggingFace 2026-12-19, status HTTP]:
  Helsinki-NLP/opus-mt-<src>-id HANYA ada utk en [200]. Untuk ja/ko/zh/ru/th/vi/tl
  model langsung <src>-id TIDAK ADA [401], termasuk varian jap/mul/tha/cmn/kor/
  tc-big. Maka guru = RANTAI PIVOT <src>->en [opus-mt-<src>-en] lalu en->id
  [opus-mt-en-id] — semuanya Helsinki-NLP OPUS-MT, lisensi CC-BY-4.0.

Pakai:
  python mesin/guru_opus.py --unduh     # pramuat 8 model ke cache HF lokal
"""
import os
import sys

LISENSI = "CC-BY-4.0 (Helsinki-NLP/opus-mt)"

# rantai model per bahasa sumber -> id
RANTAI = {
    "en": ("Helsinki-NLP/opus-mt-en-id",),
    "ja": ("Helsinki-NLP/opus-mt-ja-en", "Helsinki-NLP/opus-mt-en-id"),
    "ko": ("Helsinki-NLP/opus-mt-ko-en", "Helsinki-NLP/opus-mt-en-id"),
    "zh": ("Helsinki-NLP/opus-mt-zh-en", "Helsinki-NLP/opus-mt-en-id"),
    "ru": ("Helsinki-NLP/opus-mt-ru-en", "Helsinki-NLP/opus-mt-en-id"),
    "th": ("Helsinki-NLP/opus-mt-th-en", "Helsinki-NLP/opus-mt-en-id"),
    "vi": ("Helsinki-NLP/opus-mt-vi-en", "Helsinki-NLP/opus-mt-en-id"),
    "tl": ("Helsinki-NLP/opus-mt-tl-en", "Helsinki-NLP/opus-mt-en-id"),
}
SEMUA_MODEL = tuple(dict.fromkeys(m for r in RANTAI.values() for m in r))

_CACHE = {}          # nama model -> (tokenizer, model)


def _muat(nama):
    """(tokenizer, model) Marian dari cache HF lokal [unduh bila belum ada]."""
    if nama in _CACHE:
        return _CACHE[nama]
    import torch
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
    n = int(os.environ.get("GURU_THREAD") or os.cpu_count() or 4)
    torch.set_num_threads(n)
    tok = AutoTokenizer.from_pretrained(nama)
    # bobot Marian OPUS-MT = pickle legacy [pra PyTorch 1.6, non-zipfile] yang
    # TIDAK bisa dibaca weights_only=True [default torch>=2.6]. Cekpoint ini
    # milik org resmi Helsinki-NLP [terverifikasi via HF hub], jadi izinkan
    # weights_only=False HANYA utk berkas bobot opus-mt, lalu pulihkan torch.load.
    _load_lama = torch.load

    def _load_pilih(*a, **k):
        jejak = (str(a[0]) if a else str(k.get("f", ""))).replace("\\", "/")
        if "opus-mt" in jejak:
            k["weights_only"] = False
        return _load_lama(*a, **k)

    torch.load = _load_pilih
    try:
        model = AutoModelForSeq2SeqLM.from_pretrained(nama)
    finally:
        torch.load = _load_lama
    model.eval()
    _CACHE[nama] = (tok, model)
    return _CACHE[nama]


def _terjemah_model(nama, teks2, ukuran_batch=24, maks=112):
    """Terjemah daftar teks dgn satu model Marian [greedy, batched, CPU]."""
    import torch
    keluar = []
    tok, model = _muat(nama)
    for a in range(0, len(teks2), ukuran_batch):
        bungkus = teks2[a:a + ukuran_batch]
        enc = tok(bungkus, return_tensors="pt", padding=True, truncation=True,
                  max_length=maks)
        with torch.inference_mode():
            out = model.generate(**enc, num_beams=1, max_length=maks)
        keluar += tok.batch_decode(out, skip_special_tokens=True)
    return keluar


def terjemah_guru(teks2, kode, ukuran_batch=24):
    """[teks sumber] -> [teks indonesia] via rantai pivot guru. Kolom kosong
    [teks kosong] tetap kosong. Butuh kode di RANTAI."""
    rantai = RANTAI[kode]
    kerja = list(teks2)
    for nama in rantai:
        kerja = _terjemah_model(nama, kerja, ukuran_batch=ukuran_batch)
    return kerja


def unduh_semua():
    """Prakanan/unduh semua model guru ke cache HF lokal. -> daftar nama model."""
    for nama in SEMUA_MODEL:
        _muat(nama)
        print("siap:", nama)
    return list(SEMUA_MODEL)


if __name__ == "__main__":
    if "--unduh" in sys.argv:
        unduh_semua()
        print("SEMUA MODEL SIAP [lisensi %s]" % LISENSI)
    else:
        print("pakai: python mesin/guru_opus.py --unduh")
