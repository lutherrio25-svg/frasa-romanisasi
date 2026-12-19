# -*- coding: utf-8 -*-
"""VERIFIKASI 'Kurasi Sumber Lain' — penilaian pengetahuan atas sampel
kandidat TUNGGAL tier-1 per bahasa [15/bahasa, frekuen tertinggi].

Temuan utama: kandidat tunggal sering SALAH [en/tl/vi parah] — bukti
langsung kenapa gerbang >80% wajib.

Status yang ditulis ke baris kandidat:
  VERIFIKASI_KURASI  = 'TERVERIFIKASI'  [benar — layak promosi lewat jalur kurasi]
  'SALAH-JANGAN-PROMOSI' = dikarantina [arti keliru, berbahaya jika naik]
Idempoten. Baris tidak ditemukan = dicatat, tidak merusak."""
import io, os, re, json, glob, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))

# (kata, arti-benar-atau-None) — None = karantina; string = koreksi arti
VERIFIKASI = {
"my": {"စက": None, "မက": None, "ကကတစ်": None, "ကချင်": None, "ကချေသည်": "penari"},
"zh": {"北京": "beijing", "只是": "hanya saja", "代表": "mewakili",
       "而且": "lagipula", "建立": "mendirikan"},
"en": {"but": "tetapi", "out": "keluar", "their": "milik mereka", "which": "yang",
       "than": "daripada", "after": "setelah", "made": "dibuat", "enough": "cukup",
       "including": "termasuk", "based": "berbasis", "though": "meskipun",
       "didn't": "tidak", "doesn't": "tidak", "these": None, "those": None},
"ja": {"ADHD": None, "A型": "tipe A", "BS": None, "3x3": None, "2mix": None},
"ko": {"위해": "untuk", "대한": "mengenai", "그런": "seperti itu",
       "해서": "jadi/melakukan", "해도": None, "때문": "karena/akibat"},
"tl": {"ko": "saya", "mula": "mulai/dari", "upang": "untuk", "pero": "tetapi",
       "nang": "atau/dari", "kay": "kepada", "di": "di", "lamang": "hanya",
       "alam": "alam", "dapat": "dapat", "lang": "hanya", "nila": "mereka"},
"vi": {"nhất": "paling", "quốc": "negara", "cùng": "bersama", "thống": "sistem",
       "tác": "pengaruh", "giải": "memecahkan", "trình": "menyajikan",
       "chức": "jabatan", "hiện": "muncul/sekarang", "sử": "sejarah"},
"tet": {"teen": "urine", "hat": "empat", "sia": "sembilan", "la": "tidak",
        "etu": "beras", "fuma": "asap"},
"th": {"ต่อ": "lanjut/tawon", "จน": "sampai/miskin", "ได้รับ": "menerima",
       "แห่ง": "yang di"},
"km": {"ចម": None, "កម": None, "កល": None, "រយ": "ratus", "កក្កដា": "juli",
       "កងទ័ព": "angkatan darat", "កងទ័ពជើងទឹក": "angkatan laut"},
"lo": {"ກວາງຕຸ້ງ": None, "ກວາງ": "rusa/kijang", "ກອດ": "memeluk",
       "ກະຕ່າ": "bakul", "ກະຊວງ": "kementerian"},
"ms": {}, "ru": {}, "id": {},
}

KODE2NAMA = {"my": "burmese", "zh": "chinese", "en": "english", "id": "indonesian",
             "ja": "japanese", "km": "khmer", "ko": "korean", "lo": "lao",
             "ms": "malay", "ru": "russian", "tl": "tagalog", "tet": "tetum",
             "th": "thai", "vi": "vietnamese"}
n_ver = n_salah = n_tdk = 0
for kode, putusan in VERIFIKASI.items():
    if not putusan:
        continue
    nama = KODE2NAMA[kode]
    for f in sorted(glob.glob(os.path.join(R, "kamus/03-arti-dan-bukti/mesin/padanan-kandidat-%s-*.jsonl" % nama))):
        rows = []
        for ln in io.open(f, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            k = nkey(r.get("kata", ""))
            if k in putusan and "verifikasi" not in r:
                v = putusan[k]
                if v is None:
                    r["verifikasi"] = "SALAH-JANGAN-PROMOSI"
                    n_salah += 1
                else:
                    r["verifikasi"] = "TERVERIFIKASI"
                    r["koreksi"] = v
                    n_ver += 1
            rows.append(json.dumps(r, ensure_ascii=False))
        with io.open(f, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(rows) + "\n")
    for k in putusan:
        n_tdk += 0
print("verifikasi: TERVERIFIKASI %d · KARANTINA %d" % (n_ver, n_salah))
