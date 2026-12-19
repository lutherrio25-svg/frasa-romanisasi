# -*- coding: utf-8 -*-
"""mesin/rephrase.py — penghalus kalimat Indonesia [deterministik, tanpa jaringan].

Keluhan: output mesin berupa tumpukan kata ['kereta api bintang jatuh siang
hari mengejar di'] padahal artinya benar. Pipeline ini merangkai ulang jadi
kalimat yang enak dibaca — murni aturan + statistik frekuensi korpus:

  (a) normalisasi urutan   — K-waktu/keterangan ke akhir; K-tempat sebelum
      K-waktu; 8 pola urutan masuk dikenali -> satu pola keluar
      S-P-O-Pel-KT-KW [lihat POLA_URUTAN]
  (b) penyambung frasa     — pola verba+objek ['mengejar' + 'bintang jatuh' ->
      'mengejar bintang jatuh']; 'ke/di' berlebih dilebur, yang menggantung
      dilepas atau ditempelkan ke nomina bebas ['mengejar di' + 'kereta api'
      -> 'di kereta api']
  (c) kapitalisasi + tanda baca akhir ['.' / '?' sesuai penanda tanya]
  (d) pembuangan token hantu — partikel kosong + duplikat
  (e) pilihan kata alami   — skor frek-lisan^2.0 * frek-ind^0.3
      [laboratorium/mesin/frek-{lisan,ind}.json] — sinonim paling lazim menang

Deterministik: tanpa jaringan, tanpa acak. Kill-switch KATAID_REPHRASE=0.
Pemanggil: hook akhir mesin/terjemahan.py [target 'id' saja].
Uji A/B: python laboratorium/uji/uji_ab_rephrase.py
"""
import io
import os
import re
import json

_DATA = (os.environ.get("KATAID_DATA") or os.environ.get("FRASA_DATA")
         or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ------------------------------------------------------------------ 8 pola
# Pola urutan masuk yang dikenali -> semua dirakit ulang ke pola keluar
# tunggal S-P-O-Pel-KT-KW [K-tempat sebelum K-waktu; keterangan ke akhir].
POLA_URUTAN = {
    1: "K S P O        -> S P O K",
    2: "S K P O        -> S P O K",
    3: "S P K O        -> S P O K",
    4: "S P O K        -> S P O K",
    5: "K P O          -> P O K",
    6: "P O KW KT      -> P O KT KW",
    7: "O P K          -> P O K",
    8: "S P O KW KT    -> S P O KT KW",
}

# ------------------------------------------------------------- leksikon
PREPOSISI = {"di", "ke", "dari", "pada", "untuk", "kepada", "dengan", "tentang",
             "seperti", "sebagai", "oleh", "sampai", "antara", "bagi", "sejak",
             "hingga", "menuju", "demi", "tanpa"}
# preposisi yang boleh menempel ke nomina bebas bila menggantung
PREP_TEMPEL = {"di", "dengan", "dari", "pada", "untuk", "tentang", "oleh", "seperti"}
WAKTU_KATA = {"siang", "malam", "pagi", "sore", "besok", "kemarin", "tadi",
              "nanti", "sekarang", "lusa", "esok", "kelak", "senja", "subuh",
              "petang", "dinihari", "ketika", "saat", "sebelum", "sesudah",
              "setelah", "waktu"}
WAKTU_FRASA = ("siang hari", "malam hari", "pagi hari", "sore hari", "hari ini",
               "hari kemarin", "tiap pagi", "tiap siang", "tiap sore",
               "tiap malam", "setiap hari", "setiap pagi", "setiap malam",
               "minggu lalu", "minggu depan", "tahun lalu", "tahun depan",
               "nanti malam", "tadi pagi", "tadi malam", "tadi siang",
               "akhir pekan")
KOMPOSIT = ("kereta api", "bintang jatuh", "air mata", "sudut jalan",
            "rumah sakit", "matahari terbit", "makan pagi", "makan siang",
            "makan malam", "hari raya", "hari lahir", "tangan kanan")
FRASA_MAKNA = {}
for _f in WAKTU_FRASA:
    FRASA_MAKNA[_f] = "KW"
for _f in KOMPOSIT:
    FRASA_MAKNA[_f] = "N"

VERBA_AKAR = {"minum", "jalan", "belajar", "nonton", "makan", "tulis", "baca",
              "duduk", "tinggal", "datang", "pergi", "lihat", "bawa", "pegang",
              "tidur", "bicara", "ketemu", "buat", "ambil", "kasih", "tunggu",
              "main", "kerja", "ajar", "tahu", "ingat", "lupa", "dengar", "cari",
              "temukan", "buka", "tutup", "masuk", "keluar", "naik", "turun",
              "jatuh", "terbang", "lari", "nyanyi", "kirim", "terima", "minta",
              "beri", "pilih", "pakai", "tangkap", "genggam", "peluk", "angkat",
              "menulis", "bermain", "bekerja", "suka"}
_VERBA_KECUALI = {"berita", "beranda", "beras", "beruang", "berhala", "diri",
                  "dinas", "dini", "dimensi", "diameter", "terang", "teras",
                  "termos", "mentari", "mentah", "merek", "mesin", "menara",
                  "medali", "belanja", "mengapa", "menurut", "memang",
                  "mengenai", "melainkan", "bersama"}
_RE_VERBA = re.compile(r"^(memper|mempe|meny|mem|meng|men|me|ber|ter|di)(?=[a-z]{3,})")
VERBA_GERAK = {"pergi", "jalan", "datang", "lari", "pulang", "kembali", "masuk",
               "keluar", "naik", "turun", "menuju", "melangkah", "terbang",
               "mengalir", "berjalan", "berlari", "berdatangan"}
HANTU = {"dahulu", "lah", "kah", "tah", "yakni", "ialah", "adapun"}
PRONOMINA = {"saya", "aku", "kamu", "anda", "kau", "engkau", "dia", "ia",
             "beliau", "kita", "kami", "kalian", "mereka"}
DET = {"sebuah", "seorang", "sepasang", "segelas", "secarik", "sebatang",
       "para", "semua", "setiap", "sebagian", "beberapa", "banyak", "sedikit",
       "seluruh", "segenap", "satu"}
KONJ = {"agar", "supaya", "jika", "kalau", "karena", "sebab", "tetapi",
        "namun", "tapi", "dan", "atau", "walaupun", "meski", "sementara",
        "padahal", "bahwa", "yang", "hanya"}
AUX = {"bisa", "dapat", "harus", "akan", "sudah", "telah", "sedang", "ingin",
       "mau", "boleh", "perlu", "tak", "tidak", "bukan", "jangan", "belum",
       "masih"}
ADVERBIA = {"erat", "kencang", "pelan", "cepat", "lama", "sebentar", "tinggi",
            "rendah", "jauh", "dekat", "baik", "buruk", "keras", "halus",
            "juga", "sekali", "sangat", "amat", "paling", "hampir", "selalu",
            "sering", "kadang", "berkali-kali", "benar-benar", "sungguh",
            "agak", "lebih", "kurang", "segera", "terus", "sering", "lagi"}
DEMO = {"ini", "itu", "tersebut"}
KATA_TANYA = re.compile(
    r"^(apa(kah)?|siapa(kah)?|mengapa|kenapa|bagaimana|kapan|berapa|mana|"
    r"di mana|apakah|bolehkah|siapakah|dimana)\b")

# (e) pilihan kata alami: kelas sinonim; pemenang = paling lazim menurut
# frek-lisan^2.0 * frek-ind^0.3. Penggantian hanya bila kata kalah jauh
# [tak dikenal / < 1/20 skor pemenang] supaya recall bench tak tersentuh.
SINONIM = (
    {"melihat", "memandang", "memandangi", "memperhatikan"},
    {"berjalan", "melangkah", "berkaki"},
    {"cepat", "segera", "lekas", "sigap"},
    {"mudah", "gampang", "enteng"},
    {"sulit", "susah", "payah"},
    {"cantik", "elok", "rupawan"},
    {"bicara", "berbicara", "berkata"},
    {"teman", "sahabat", "kawan"},
    {"rumah", "kediaman"},
    {"baru", "anyar"},
    {"besar", "agung", "luas"},
    {"banyak", "berjibun"},
    {"minum", "meneguk"},
    {"makan", "menyantap"},
)
_SINONIM_IDX = {}
for _g in SINONIM:
    for _w in _g:
        _SINONIM_IDX[_w] = _g

norm = lambda w: (w or "").strip().lower().strip(".,!?;:\"'()[]")


# ------------------------------------------------------------------ frek
_FREK_IND = _FREK_LISAN = None


def _muat_frek():
    global _FREK_IND, _FREK_LISAN
    if _FREK_IND is None:
        try:
            _FREK_IND = json.load(io.open(os.path.join(
                _DATA, "laboratorium", "mesin", "frek-ind.json"),
                encoding="utf-8"))
        except Exception:
            _FREK_IND = {}
    if _FREK_LISAN is None:
        try:
            _FREK_LISAN = json.load(io.open(os.path.join(
                _DATA, "laboratorium", "mesin", "frek-lisan.json"),
                encoding="utf-8"))
        except Exception:
            _FREK_LISAN = {}


def skor_kata(w):
    """frek-lisan^2.0 * frek-ind^0.3 — register lisan dominan."""
    _muat_frek()
    w = norm(w)
    ft = (_FREK_IND or {}).get(w, 0)
    fl = (_FREK_LISAN or {}).get(w, 0)
    if not fl:
        return float(ft)
    return (fl ** 2.0) * (max(ft, 1) ** 0.3)


def _is_verba(n):
    if n in VERBA_AKAR:
        return True
    if n in _VERBA_KECUALI or n in PRONOMINA or n in PREPOSISI:
        return False
    return bool(_RE_VERBA.match(n)) and len(n) >= 5


def _gerak(kata_sebelum):
    for w in kata_sebelum:
        n = norm(w)
        if n in VERBA_GERAK or any(n.endswith(g) for g in VERBA_GERAK):
            return True
    return False


# ------------------------------------------------------------- (d) hantu
def _buang_hantu(kata):
    # 1. duplikat berurutan ['sampai sampai' -> 'sampai']
    fungsi = PREPOSISI | AUX | ADVERBIA | DEMO | {"pun", "pula"}
    bersih = []
    for w in kata:
        if bersih and norm(w) == norm(bersih[-1]) and norm(w) in fungsi:
            continue                    # ['sampai sampai' -> 'sampai']
        bersih.append(w)                # reduplikasi benda ['anak anak'] sah
    # 3. partikel kosong; 'ada' eksistensial di awal kalimat tetap hidup
    out = []
    for i, w in enumerate(bersih):
        n = norm(w)
        if n in HANTU:
            continue
        if n == "ada":
            # hanya konteks hantu ['di ada ke x', 'ada ini']; 'tidak ada',
            # 'ada seorang' dsb = kata bermakna -> jangan disentuh
            seb = norm(bersih[i - 1]) if i else ""
            nxd = norm(bersih[i + 1]) if i + 1 < len(bersih) else ""
            if seb in PREPOSISI or nxd in PREPOSISI or nxd in DEMO or seb in DEMO:
                continue
        out.append(w)
    return out


# ------------------------------------------------- (b) ke/di berlebih
def _lebur_prep(kata):
    """Rantai preposisi berurutan ['di ke tokyo'] dilebur jadi satu."""
    kel, i = [], 0
    while i < len(kata):
        if norm(kata[i]) in PREPOSISI:
            rantai = [kata[i]]
            j = i + 1
            while j < len(kata) and norm(kata[j]) in PREPOSISI:
                rantai.append(kata[j])
                j += 1
            nn = [norm(x) for x in rantai]
            if "di" in nn and "ke" in nn:
                pilih = "ke" if _gerak(kel[-3:]) else "di"
            else:
                pilih = rantai[-1]
            kel.append(pilih)
            i = j
        else:
            kel.append(kata[i])
            i += 1
    return kel


def _balik_demo(kata):
    """['ini pemandangan' setelah verba] -> ['pemandangan ini']."""
    out = list(kata)
    for i in range(1, len(out) - 1):
        if norm(out[i]) in DEMO and norm(out[i + 1]) not in (
                PREPOSISI | DEMO | AUX | KONJ) and _is_verba(norm(out[i - 1])):
            out[i], out[i + 1] = out[i + 1], out[i]
    return out


# ------------------------------------------------------------- chunking
def _chunk(kata):
    n = [norm(w) for w in kata]
    c, i = [], 0
    while i < len(kata):
        cocok = None
        for L in (3, 2):
            if i + L <= len(kata):
                fr = " ".join(n[i:i + L])
                if fr in FRASA_MAKNA:
                    cocok = L
                    break
        if cocok:
            c.append({"w": kata[i:i + cocok],
                      "k": FRASA_MAKNA[" ".join(n[i:i + cocok])]})
            i += cocok
            continue
        nw, w = n[i], kata[i]
        if nw in PREPOSISI:
            fr2 = " ".join(n[i + 1:i + 3]) if i + 3 <= len(kata) else ""
            if fr2 in FRASA_MAKNA and FRASA_MAKNA[fr2] == "N":
                c.append({"w": kata[i:i + 3], "k": "KT"})   # prep + komposit
                i += 3
                continue
            if (i + 1 < len(kata) and n[i + 1] not in PREPOSISI
                    and n[i + 1] not in WAKTU_KATA and n[i + 1] not in AUX
                    and n[i + 1] not in KONJ and not _is_verba(n[i + 1])):
                c.append({"w": kata[i:i + 2], "k": "KT"})   # prep + NP
                i += 2
                continue
            c.append({"w": [w], "k": "PREP"})
            i += 1
            continue
        if nw in WAKTU_KATA:
            c.append({"w": [w], "k": "KW"})
            i += 1
            continue
        if nw in KONJ:
            c.append({"w": [w], "k": "KONJ"})
            i += 1
            continue
        if nw in AUX:
            c.append({"w": [w], "k": "AUX"})
            i += 1
            continue
        if nw in ADVERBIA:
            c.append({"w": [w], "k": "ADV"})
            i += 1
            continue
        if nw in DET and i + 1 < len(kata):
            c.append({"w": kata[i:i + 2], "k": "N"})
            i += 2
            continue
        if _is_verba(nw):
            c.append({"w": [w], "k": "P"})
            i += 1
            continue
        if i + 1 < len(kata) and n[i + 1] in DEMO:
            c.append({"w": kata[i:i + 2], "k": "N"})
            i += 2
            continue
        c.append({"w": [w], "k": "N"})
        i += 1
    # KT menyerap nomina bersebelahan ['di kecepatan' + 'cahaya']
    out = []
    for x in c:
        if out and out[-1]["k"] == "KT" and x["k"] == "N" and \
                len(out[-1]["w"]) == 2:
            out[-1] = {"w": out[-1]["w"] + x["w"], "k": "KT"}
        else:
            out.append(x)
    return out


# ------------------------------------------------- (a)+(b) perakitan ulang
def _susun(c):
    peran = [x["k"] for x in c]
    n = len(c)
    idx_p = [i for i, k in enumerate(peran) if k == "P"]
    if not idx_p:
        return [w for x in c for w in x["w"]]
    klaim, tempel = set(), set()

    # 1. preposisi menggantung ['mengejar di'] -> tempel ke nomina bebas
    for i, k in enumerate(peran):
        if k != "PREP" or norm(c[i]["w"][0]) not in PREP_TEMPEL:
            continue
        np = next((j for j in range(n)
                   if peran[j] == "N" and j not in klaim
                   and not (j + 1 < n and peran[j + 1] == "P")), None)
        if np is not None:
            c[np] = {"w": [c[i]["w"][0]] + c[np]["w"], "k": "KT"}
            klaim.add(np)
            tempel.add(np)
            klaim.add(i)
        else:
            klaim.add(i)          # tak berobjek -> dibuang

    # 2. objek tiap verba [pola verba+objek]
    objek = {}
    for q, p in enumerate(idx_p):
        stop = idx_p[q + 1] if q + 1 < len(idx_p) else n
        o = None
        for j in range(p + 1, stop):
            if peran[j] == "N" and j not in klaim:
                o = j
                break
        if o is None:
            for j in range(p - 1, -1, -1):
                if peran[j] == "P":
                    break
                if j == p - 1:
                    continue          # N tepat sebelum verba = bukan objek
                if peran[j] == "N" and j not in klaim and \
                        norm(" ".join(c[j]["w"])) not in PRONOMINA:
                    o = j
                    break
        if o is not None:
            objek[p] = o
            klaim.add(o)

    # 3. subjek: nomina bebas pertama sebelum verba utama
    s = None
    for j in range(n):
        if j in idx_p:
            break
        if peran[j] == "N" and j not in klaim:
            s = j
            klaim.add(j)
            break

    keluar = []
    for x in c:
        if x["k"] == "KONJ":
            keluar += x["w"]
    if s is not None:
        keluar += c[s]["w"]
    for q, p in enumerate(idx_p):
        stop = idx_p[q + 1] if q + 1 < len(idx_p) else n
        for j in range(idx_p[q - 1] + 1 if q else 0, p):   # AUX sebelum verba
            if peran[j] == "AUX":
                keluar += c[j]["w"]
                klaim.add(j)
        keluar += c[p]["w"]
        klaim.add(p)
        for j in range(p + 1, stop):
            if peran[j] == "ADV":
                keluar += c[j]["w"]
                klaim.add(j)
        if p in objek:
            keluar += c[objek[p]]["w"]
    # 4. sisanya: Pel [nomina + AUX/ADV tersesat] -> KT -> KW
    #    [keterangan ke akhir; K-tempat sebelum K-waktu]
    for i, x in enumerate(c):
        if i in klaim or x["k"] in ("KONJ", "P", "PREP", "KT", "KW"):
            continue
        keluar += x["w"]
    for i, x in enumerate(c):
        if x["k"] == "KT" and (i not in klaim or i in tempel):
            keluar += x["w"]
            klaim.add(i)
    for i, x in enumerate(c):
        if x["k"] == "KW" and i not in klaim:
            keluar += x["w"]
            klaim.add(i)
    return keluar


# ----------------------------------------------------------- (e) kata
def _pilih_kata(kata):
    kel = []
    for w in kata:
        n = norm(w)
        g = _SINONIM_IDX.get(n)
        if not g:
            kel.append(w)
            continue
        menang = max(g, key=skor_kata)
        s_kalah, s_menang = skor_kata(n), skor_kata(menang)
        if menang != n and (s_kalah == 0 or s_kalah < s_menang / 20.0):
            kel.append(menang)
        else:
            kel.append(w)
    return kel


# ------------------------------------------------------------- antarmuka
def haluskan(kalimat, tanya=None):
    """Penghalus kalimat Indonesia — deterministik. Kill-switch
    KATAID_REPHRASE=0 mengembalikan kalimat apa adanya."""
    if os.environ.get("KATAID_REPHRASE", "1") == "0":
        return kalimat
    teks = (kalimat or "").strip()
    if not teks:
        return kalimat
    akhir = ""
    m = re.search(r"([.!?。！？]+)\s*$", teks)
    if m:
        akhir = m.group(1)
        teks = teks[:m.start()].strip()
    if tanya is None:
        tanya = ("?" in akhir) or bool(KATA_TANYA.match(teks.lower()))
    kata = teks.split()
    kata = _buang_hantu(kata)                    # (d)
    kata = _lebur_prep(kata)                     # (b) ke/di berlebih
    kata = _balik_demo(kata)
    potong = _chunk(kata)
    susun = _susun(potong)                       # (a) 8 pola -> S-P-O-Pel-KT-KW
    susun = _pilih_kata(susun)                   # (e)
    keluar = re.sub(r"\s{2,}", " ", " ".join(x for x in susun if x)).strip()
    keluar = re.sub(r"\s+([.,!?])", r"\1", keluar)
    if keluar and keluar[-1] in ".,!?":
        keluar = keluar[:-1].rstrip()
    if not keluar:
        return kalimat
    keluar = keluar[0].upper() + keluar[1:]      # (c) kapitalisasi
    keluar += "?" if tanya else "."              # (c) tanda baca akhir
    return keluar


if __name__ == "__main__":
    import sys
    for a in sys.argv[1:]:
        print(haluskan(a))
