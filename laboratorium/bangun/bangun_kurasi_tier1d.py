# -*- coding: utf-8 -*-
"""GELOMBANG KURASI TIER-1 D [ko · ms] — sesuai permintaan operator
['jalankan D tapi hanya ko dan ms aja']. ko: kata penuh dari pengetahuan
[gap aslinya morfen korpus hasil tokenisasi]; ms: kognat Melayu-Indonesia.
Makna tunggal/jelas · idempoten · rom mesin."""
import io, os, re, sys, unicodedata
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
def nkey(w):
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \|")

KURASI = {
"korean": [("시간", "waktu"), ("날씨", "cuaca"), ("마음", "hati"),
 ("몸", "tubuh"), ("귀", "telinga"), ("코", "hidung"), ("입", "mulut"),
 ("어깨", "bahu"), ("등", "punggung"), ("피부", "kulit"), ("여행", "perjalanan"),
 ("병원", "rumah sakit"), ("약", "obat"), ("경찰", "polisi"),
 ("우체국", "kantor pos"), ("시장", "pasar"), ("은행", "bank"),
 ("회사", "perusahaan"), ("공장", "pabrik"), ("도서관", "perpustakaan"),
 ("공원", "taman"), ("길", "jalan"), ("강", "sungai"), ("호수", "danau"),
 ("섬", "pulau"), ("언덕", "bukit"), ("사막", "gurun"), ("좋다", "baik"),
 ("같다", "sama"), ("아니다", "bukan"), ("없다", "tidak ada"), ("있다", "ada"),
 ("싶다", "ingin")],
"malay": [("nak", "mau"), ("dah", "sudah"), ("jadi", "jadi"),
 ("telah", "telah"), ("jangan", "jangan"), ("rasa", "rasa"), ("ni", "ini"),
 ("seorang", "seorang"), ("seperti", "seperti"), ("menjadi", "menjadi"),
 ("tempat", "tempat"), ("pun", "juga"), ("masuk", "masuk"), ("kena", "kena"),
 ("mempunyai", "mempunyai"), ("memang", "memang"), ("kawasan", "kawasan"),
 ("bahawa", "bahwa"), ("ya", "ya"), ("oleh", "oleh"), ("jika", "jika"),
 ("tolong", "tolong"), ("sebagai", "sebagai"), ("sekali", "sekali"),
 ("cari", "cari"), ("tuhan", "tuhan"), ("dulu", "dulu"), ("ketika", "ketika"),
 ("manusia", "manusia"), ("kemudian", "kemudian"), ("nampak", "tampak"),
 ("pertama", "pertama"), ("dapat", "dapat"), ("tanpa", "tanpa"),
 ("terima", "terima"), ("nanti", "nanti"), ("masalah", "masalah")],
}
LATIN = {"malay"}
for nama, baris in KURASI.items():
    kode = {"korean":"ko","malay":"ms"}[nama]
    frek = {}
    p_inv = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
        if ln.strip():
            w, _, fr = ln.rstrip("\n").rpartition("\t")
            try: frek[nkey(w)] = int(fr)
            except ValueError: pass
    sudah, bagian = set(), []
    for f in sorted(os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            bagian.append(f)
            for ln in io.open(os.path.join(R, "kamus", "07-terverifikasi", f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m: sudah.add(nkey(m.group(1)))
    baru = []
    for w, a in baris:
        if nkey(w) in sudah: continue
        rom = w if nama in LATIN else romanisasi_baris(w, kode)
        baru.append((w, rom, a, frek.get(nkey(w), 999999)))
    if baru:
        tujuan = os.path.join(R, "kamus", "07-terverifikasi", bagian[-1])
        n0 = 0
        for ln in io.open(tujuan, encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if m: n0 = int(ln.split("|")[1])
        with io.open(tujuan, "a", encoding="utf-8", newline="\n") as fh:
            for i, (w, rom, a, fr) in enumerate(baru, n0 + 1):
                fh.write("| %d | %s | %s | %s | %d |\n" % (i, w, rom, a, fr))
    print("%-9s +%d [%d dilewati]" % (nama, len(baru), len(baris) - len(baru)), flush=True)
print("SELESAI — jalankan perawatan/rapikan_01.py")
