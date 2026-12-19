# -*- coding: utf-8 -*-
"""PANEN KERING — serap SEMUA sumber laboratorium/sumber yang belum masuk lapisan.

Prinsip:
  * IDEMPOTEN — semua keluaran di-DEDUPE dengan nkey terhadap isi lapisan target;
    entri lama TIDAK pernah ditimpa/dihapus, penambahan bersifat APPEND-ONLY.
  * JUJUR — jumlah dibaca vs +baru dilaporkan apa adanya (boleh 0).

Sumber -> lapisan:
  [a] jmdict-yomitan staging
      contoh-ja.jsonl  -> kamus/02-kalimat/japanese.md   [contoh ja ber-ID]
                        + kamus/03-arti-dan-bukti/kandidat-wsd-ja.md
                          [glosa en -> kandidat WSD ja]
      nama-ja.jsonl    -> kamus/04-tata-bahasa/label-japanese.json
                          [place/station/geog -> toponim, sisanya -> nama,
                           format label lama = daftar token polos]
  [b] ALT Parallel Corpus (CC BY 4.0, NICT)
      alt/data_khm|lo|my.txt + pivot data_id.txt
                        -> laboratorium/korpus-paralel/{km,lo,my}.jsonl
                           [{"s","sid":"ALT:SNT..","r","rid","jarak"}]
                        + kamus/02-kalimat/{khmer,lao,burmese}.md [ID `ALT:SNT..`]
  [c] sisa lain
      panlex/padanan-ind-*.tsv     -> kamus/07-terverifikasi/<lang>-1.md
      kamus-luar/*                 -> kamus/03-arti-dan-bukti/kandidat-glosa-kamus-luar.md
      tatoeba/ (folder kosong)     -> tidak ada data, dilaporkan 0

Pakai: python laboratorium/bangun/panen_kering.py
"""
import io
import os
import re
import sys
import json
import html
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUM = os.path.join(R, "laboratorium", "sumber")
KP = os.path.join(R, "laboratorium", "korpus-paralel")
K2 = os.path.join(R, "kamus", "02-kalimat")
K3 = os.path.join(R, "kamus", "03-arti-dan-bukti")
K4 = os.path.join(R, "kamus", "04-tata-bahasa")
K7 = os.path.join(R, "kamus", "07-terverifikasi")

sys.path.insert(0, os.path.join(R, "mesin"))
try:
    from romanisasi import _romanize_local

    def rom(t):
        try:
            return (_romanize_local(t) or "").strip() or "—"
        except Exception:
            return "—"
except Exception:
    def rom(t):
        return "—"


def nkey(w):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", (w or "").strip().lower()))


def esc(t):
    return (t or "").replace("|", "\\|").replace("\t", " ").replace("\n", " ").strip()


LAPORAN = []  # (sumber, lapisan, dibaca, baru)


def catat(sumber, lapisan, dibaca, baru):
    LAPORAN.append((sumber, lapisan, dibaca, baru))
    print("[%-34s -> %-46s] dibaca %7d | +baru %7d" % (sumber, lapisan, dibaca, baru))


def baca_tabel(path, kolom=1):
    """(set nkey kolom tabel, nomor baris maksimum) dari file markdown tabel."""
    keys, mx = set(), 0
    if not os.path.exists(path):
        return keys, mx
    for ln in io.open(path, encoding="utf-8"):
        m = re.match(r"^\| (\d+) \|", ln)
        if m:
            mx = max(mx, int(m.group(1)))
            sel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(sel) > kolom:
                keys.add(nkey(sel[kolom].replace("\\|", "|")))
    return keys, mx


def tulis_sesi_baru(path, judul, header, baris):
    """APPEND bagian baru + tabel; tak pernah menyentuh isi lama."""
    if not baris:
        return
    teks = ""
    if os.path.exists(path):
        teks = io.open(path, encoding="utf-8").read()
        if not teks.endswith("\n"):
            teks += "\n"
    teks += "\n## %s\n\n%s\n%s\n%s\n" % (
        judul, header, re.sub(r"^\|[^|]*\|", "|---|", header, count=1), "\n".join(baris))
    io.open(path, "w", encoding="utf-8", newline="\n").write(teks)


HDR_ID = "| № | Kalimat | Romanisasi (mesin) | ID |"
HDR_WSD = "| № | Kalimat (ja) | Kandidat glosa (en) | ID sumber |"
HDR_07 = "| № | Kata | Romanisasi | Arti | Frek |"
HDR_GLOSA = "| № | Bahasa | Kata | Glosa (sumber) | Bukti |"

# ---------------------------------------------------------------- [a1] contoh ja -> 02
def panen_contoh_02():
    src = os.path.join(SUM, "jmdict-yomitan", "contoh-ja.jsonl")
    tgt = os.path.join(K2, "japanese.md")
    keys, mx = baca_tabel(tgt, 1)
    rows, dibaca = [], 0
    for ln in io.open(src, encoding="utf-8"):
        ln = ln.strip()
        if not ln:
            continue
        dibaca += 1
        rec = json.loads(ln)
        s = (rec.get("s") or "").strip()
        if not s or nkey(s) in keys:
            continue
        keys.add(nkey(s))
        mx += 1
        rows.append("| %d | %s | %s | `%s` |" % (mx, esc(s), esc(rom(s)), esc(rec.get("sid", ""))))
    tulis_sesi_baru(tgt, "Panen kering 2026-12-17 — contoh JMdict [jmdict-yomitan, CC BY-SA 4.0, EDRDG]", HDR_ID, rows)
    catat("jmdict contoh-ja", "02-kalimat/japanese.md", dibaca, len(rows))


# ---------------------------------------------------------------- [a2] contoh ja -> 03 WSD
def panen_contoh_wsd():
    src = os.path.join(SUM, "jmdict-yomitan", "contoh-ja.jsonl")
    tgt = os.path.join(K3, "kandidat-wsd-ja.md")
    if not os.path.exists(tgt):
        io.open(tgt, "w", encoding="utf-8", newline="\n").write(
            "# Jepang — Kandidat Glosa en untuk WSD\n\n"
            "Glosa en = terjemahan resmi contoh JMdict per kalimat ja (ID `sequence-idx`). "
            "Dipakai sebagai **kandidat arti** saat pembacaan kata ja dalam konteks "
            "(word-sense disambiguation) — bukan padanan kata tunggal.\n\n"
            "Sumber: JMdict examples via jmdict-yomitan · CC BY-SA 4.0 · atribusi EDRDG.\n")
    keys, mx = baca_tabel(tgt, 1)
    rows, dibaca = [], 0
    for ln in io.open(src, encoding="utf-8"):
        ln = ln.strip()
        if not ln:
            continue
        dibaca += 1
        rec = json.loads(ln)
        s = (rec.get("s") or "").strip()
        if not s or nkey(s) in keys:
            continue
        keys.add(nkey(s))
        mx += 1
        rows.append("| %d | %s | %s | `%s` |" % (mx, esc(s), esc(rec.get("r", "")), esc(rec.get("sid", ""))))
    tulis_sesi_baru(tgt, "Panen kering 2026-12-17 — kandidat glosa contoh JMdict", HDR_WSD, rows)
    catat("jmdict contoh-ja (glosa en)", "03/kandidat-wsd-ja.md", dibaca, len(rows))


# ---------------------------------------------------------------- [a3] nama ja -> 04 label
TOPO = {"place", "station", "geog", "parks", "city", "town", "village", "river",
        "island", "region", "pref", "county", "district", "penin", "cape"}


def panen_nama_label():
    src = os.path.join(SUM, "jmdict-yomitan", "nama-ja.jsonl")
    tgt = os.path.join(K4, "label-japanese.json")
    mentah = io.open(tgt, encoding="utf-8").read()
    data = json.loads(mentah)
    m_indent = re.search(r"\n( +)\"", mentah)
    indent = len(m_indent.group(1)) if m_indent else 1
    punya = {k: {nkey(t) for t in data.get(k, [])} for k in ("nama", "toponim")}
    tambah = {"nama": [], "toponim": []}
    dibaca = baru = 0
    for ln in io.open(src, encoding="utf-8"):
        ln = ln.strip()
        if not ln:
            continue
        dibaca += 1
        rec = json.loads(ln)
        kata = unicodedata.normalize("NFC", (rec.get("kata") or "").strip())
        if not kata:
            continue
        bakul = "toponim" if (rec.get("jenis") or "") in TOPO else "nama"
        k = nkey(kata)
        if k in punya[bakul]:
            continue
        punya[bakul].add(k)
        tambah[bakul].append(kata)
        baru += 1
    for bakul in ("nama", "toponim"):
        data.setdefault(bakul, []).extend(tambah[bakul])
    io.open(tgt, "w", encoding="utf-8", newline="\n").write(
        json.dumps(data, ensure_ascii=False, indent=indent) + "\n")
    catat("jmdict nama-ja", "04/label-japanese.json [nama/toponim]", dibaca, baru)


# ---------------------------------------------------------------- [b] ALT -> korpus-paralel + 02
def panen_alt():
    alt = os.path.join(SUM, "alt")
    pivot = {}
    for ln in io.open(os.path.join(alt, "data_id.txt"), encoding="utf-8"):
        if "\t" in ln:
            sid, txt = ln.rstrip("\r\n").split("\t", 1)
            pivot[sid] = txt.strip()
    for berkas, (kode, k2) in {"data_khm.txt": ("km", "khmer"),
                               "data_lo.txt": ("lo", "lao"),
                               "data_my.txt": ("my", "burmese")}.items():
        # korpus-paralel jsonl
        tgt = os.path.join(KP, "%s.jsonl" % kode)
        keys = set()
        if os.path.exists(tgt):
            for ln in io.open(tgt, encoding="utf-8"):
                ln = ln.strip()
                if ln:
                    try:
                        keys.add(nkey(json.loads(ln).get("s", "")))
                    except Exception:
                        pass
        rows_json, rows_md = [], []
        tgt2 = os.path.join(K2, "%s.md" % k2)
        keys2, mx = baca_tabel(tgt2, 1)
        dibaca = 0
        for ln in io.open(os.path.join(alt, berkas), encoding="utf-8"):
            if "\t" not in ln:
                continue
            sid, s = ln.rstrip("\r\n").split("\t", 1)
            s = s.strip()
            r = pivot.get(sid, "").strip()
            if not s or not r:
                continue
            dibaca += 1
            k = nkey(s)
            if k in keys:
                continue
            keys.add(k)
            sidt = "ALT:%s" % sid
            rows_json.append(json.dumps({"s": s, "sid": sidt, "r": r, "rid": sidt, "jarak": 1},
                                        ensure_ascii=False))
            if k not in keys2:
                keys2.add(k)
                mx += 1
                rows_md.append("| %d | %s | %s | `%s` |" % (mx, esc(s), esc(rom(s)), sidt))
        if rows_json:
            teks = "".join(l + "\n" for l in rows_json)
            if os.path.exists(tgt):
                lama = io.open(tgt, encoding="utf-8").read()
                if not lama.endswith("\n"):
                    lama += "\n"
                teks = lama + teks
            io.open(tgt, "w", encoding="utf-8", newline="\n").write(teks)
        tulis_sesi_baru(tgt2, "Panen kering 2026-12-17 — kalimat ALT Parallel Corpus [NICT, CC BY 4.0, ID `ALT:SNT..`]",
                        "| № | Kalimat | Romanisasi (mesin) | ID |", rows_md)
        catat("ALT %s" % berkas, "korpus-paralel/%s.jsonl + 02/%s.md" % (kode, k2), dibaca, len(rows_json))


# ---------------------------------------------------------------- [c1] panlex tsv sisa -> 07
def panen_panlex_sisa():
    tsv2lang = {"padanan-ind-khmer.tsv": "khmer", "padanan-ind-lao.tsv": "lao",
                "padanan-ind-burmese.tsv": "burmese", "padanan-ind-tetum.tsv": "tetum"}
    for berkas, lang in sorted(tsv2lang.items()):
        tgt = os.path.join(K7, "%s-1.md" % lang)
        keys, mx = baca_tabel(tgt, 1)
        rows, dibaca = [], 0
        for ln in io.open(os.path.join(SUM, "panlex", berkas), encoding="utf-8"):
            ln = ln.rstrip("\r\n")
            if "\t" not in ln:
                continue
            kata, rest = ln.split("\t", 1)
            kata = kata.split("|")[0].strip()
            if not kata:
                continue
            dibaca += 1
            k = nkey(kata)
            if k in keys:
                continue
            kand = []
            for potong in rest.split("\x1f"):
                if "\x1e" in potong:
                    arti, uq = potong.split("\x1e", 1)
                    try:
                        kand.append((int(uq.strip()), arti.strip()))
                    except ValueError:
                        kand.append((0, arti.strip()))
                elif potong.strip():
                    kand.append((0, potong.strip()))
            kand = [a for _, a in sorted(kand, key=lambda x: -x[0]) if a]
            if not kand:
                continue
            arti = " · ".join(kand[:3])
            keys.add(k)
            mx += 1
            rows.append("| %d | %s | %s | %s | 999999 |" % (mx, esc(kata), esc(rom(kata)), esc(arti)))
        tulis_sesi_baru(tgt, "Panen kering 2026-12-17 — sisa PanLex Lite [CC0, padanan-ind]", HDR_07, rows)
        catat("panlex %s" % berkas, "07/%s-1.md" % lang, dibaca, len(rows))


# ---------------------------------------------------------------- [c2] kamus-luar -> 03 kandidat glosa
def panen_kamus_luar():
    berkas2lang = {"wiktionary-stardict-th-en.txt": "thai",
                   "wiktionary-stardict-tl-en.txt": "tagalog",
                   "wiktionary-stardict-lo-en.txt": "lao",
                   "wiktionary-stardict-my-en.txt": "burmese",
                   "khmer-chuon-nath-spice.txt": "khmer"}
    tgt = os.path.join(K3, "kandidat-glosa-kamus-luar.md")
    if not os.path.exists(tgt):
        io.open(tgt, "w", encoding="utf-8", newline="\n").write(
            "# Kandidat Glosa Kamus Luar (lapisan 03)\n\n"
            "Glosa mentah kamus luar untuk kandidat arti — **bukan padanan baku**; "
            "kurasi ke `*-1.md` menyusul. Satu baris per kata masukan (varian `|` dipecah). "
            "Sumber: Wiktionary stardict (th/tl/lo/my-en) · Chuon Nath (km) — lihat "
            "`laboratorium/sumber/kamus-luar/README.md`.\n")
    keys, mx = baca_tabel(tgt, 2)
    # kata yang SUDAH punya arti di lapisan padanan 03/07 = sudah pernah masuk
    sudah = dict(keys)
    for lang in set(berkas2lang.values()):
        k3, _ = baca_tabel(os.path.join(K3, "%s.md" % lang), 1)
        sudah.update({k: 1 for k in k3})
        if os.path.exists(K7):
            for f in os.listdir(K7):
                if re.fullmatch(re.escape(lang) + r"-\d+\.md", f):
                    k7, _ = baca_tabel(os.path.join(K7, f), 1)
                    sudah.update({k: 1 for k in k7})
    rows = []
    for berkas, lang in sorted(berkas2lang.items()):
        dibaca = baru = 0
        for ln in io.open(os.path.join(SUM, "kamus-luar", berkas), encoding="utf-8"):
            if "\t" not in ln:
                continue
            kata, isi = ln.rstrip("\r\n").split("\t", 1)
            dibaca += 1
            if berkas.startswith("wiktionary"):
                glosa = html.unescape(re.sub(r"<[^>]+>", " ", isi))
                glosa = re.sub(r"\s+", " ", glosa).strip(" .;:")
            else:
                glosa = isi.replace("/a", " ").replace("\\n", " ")
                glosa = re.sub(r"\s+", " ", glosa).strip()
            glosa = glosa[:240]
            if not glosa:
                continue
            for varian in kata.split("|"):
                varian = unicodedata.normalize("NFC", varian.strip())
                if not varian:
                    continue
                k = nkey(varian)
                if k in sudah:
                    continue
                sudah[k] = 1
                mx += 1
                baru += 1
                rows.append("| %d | %s | %s | %s | %s stardict/CC BY-SA 4.0 |" % (
                    mx, lang, esc(varian), esc(glosa),
                    "Wiktionary" if berkas.startswith("wiktionary") else "Chuon Nath"))
        catat("kamus-luar %s" % berkas, "03/kandidat-glosa-kamus-luar.md", dibaca, baru)
    tulis_sesi_baru(tgt, "Panen kering 2026-12-17 — glosa kamus-luar sisa", HDR_GLOSA, rows)


# ---------------------------------------------------------------- [c3] tatoeba
def cek_tatoeba():
    isi = os.listdir(os.path.join(SUM, "tatoeba")) if os.path.exists(os.path.join(SUM, "tatoeba")) else []
    catat("tatoeba/ (staging)", "— (folder kosong)", 0, 0) if not isi else \
        catat("tatoeba/ (staging)", "belum dipanen", len(isi), 0)


if __name__ == "__main__":
    print("=== PANEN KERING 2026-12-17 ===")
    panen_contoh_02()
    panen_contoh_wsd()
    panen_nama_label()
    panen_alt()
    panen_panlex_sisa()
    panen_kamus_luar()
    cek_tatoeba()
    print("\n| Sumber | Lapisan | Dibaca | +Baru |")
    print("|---|---|---|---|")
    for a, b, c, d in LAPORAN:
        print("| %s | %s | %d | %d |" % (a, b, c, d))
    print("| TOTAL +baru | | | %d |" % sum(x[3] for x in LAPORAN))
