"""Bangun data/<bahasa>.json bergaya BUKU KAMUS dari tiga sumber sah.

Sumber (lihat meta `sumber_dan_lisensi` di tiap file):
  1. Entri seed lama (skema lama kunci "entri") -> DIPERTAHANKAN, dipindah ke
     bagian sesuai: kata tunggal -> kamus_dasar, frasa -> frasa_umum.
  2. Daftar Swadesh Wiktionary (CC BY-SA 4.0) -> sumber/swadesh_wiktionary.json
     (mentahan hasil parse halaman Appendix per bahasa; WAJIB atribusi).
  3. Kurasi sendiri (EKSTRA di bawah) -> bebas dipakai.

Aturan jujur:
  * kata yang ragu artinya -> tidak dimasukkan (HAPUS) atau diberi `catatan`.
  * entri duplikat (kata sama) -> yang pertama menang; selisih arti dicetak
    sebagai KONFLIK untuk ditinjau.
  * semua entri diurutkan alfabetis (kunci_urut) saat disimpan.

Jalankan:  python kamus-terjemahan/bangun_kamus.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent
sys.path.insert(0, str(AKAR))
from kamus_latin_id import kunci_urut  # noqa: E402, RUF100

BANK = AKAR.parent / "bank-kata"          # DIBUANG operator 2026-12-10
# ⚠️ GUARD: bank-kata TIDAK BOLEH dibangkitkan lagi (file basi, keputusan operator).
# Bank kini = kamus/01-kata. Skrip ini dilumpuhkan sengaja.
raise SystemExit("bank-kata dibuang operator 2026-12-10 — jangan dipulihkan; bank kini = kamus/01-kata (lihat kamus/01-kata/README.md)")
SUMBER = AKAR / "sumber"
TANGGAL = "2026-12-10"

BAHASA_EN = {"ms": "Malay", "tl": "Tagalog", "tet": "Tetum", "vi": "Vietnamese"}
SUMBER_SW = {
    b: f"wiktionary:appendix:{BAHASA_EN[b].lower()}_swadesh_list (CC BY-SA 4.0)"
    for b in BAHASA_EN
}
TAUTAN_SW = {
    b: f"https://en.wiktionary.org/wiki/Appendix:{BAHASA_EN[b]}_Swadesh_list"
    for b in BAHASA_EN
}
JUDUL = {
    "ms": "Kamus Melayu-Indonesia",
    "tl": "Kamus Tagalog (Filipino)-Indonesia",
    "tet": "Kamus Tetum-Indonesia",
    "vi": "Kamus Vietnam-Indonesia",
}
# tautan yang bukan kosakata (catatan pinggir di sel Swadesh)
CATATAN_TAUTAN = re.compile(
    r"(pronoun|Swadesh|Appendix|action=edit|redlink|see )",
    re.IGNORECASE)


def tautan_pertama(sel: str, indeks: int = 0) -> str:
    """Ambil teks tautan ke-indeks dari sel markdown; lewati catatan pinggir."""
    teks = [t for t in re.findall(r"\[([^\]]*)\]\([^)]*\)", sel)
            if t.strip() and not CATATAN_TAUTAN.search(t)]
    if not teks:
        return ""
    w = teks[min(indeks, len(teks) - 1)]
    w = re.sub(r"\s*\([^)]*\)", "", w)          # buang catatan dalam tautan
    w = re.sub(r"\s+", " ", w).strip()
    return w


# ---------------------------------------------------------------- GLOSS
# Arti Indonesia untuk tiap nomor daftar Swadesh 207 (kurasi sendiri:
# gloss Inggris -> Indonesia; kata aslinya diambil dari Wiktionary).
GLOSS = {
    1: "aku", 2: "kamu", 3: "dia", 4: "kita", 5: "kalian", 6: "mereka",
    7: "ini", 8: "itu", 9: "sini", 10: "sana", 11: "siapa", 12: "apa",
    13: "mana", 14: "kapan", 15: "bagaimana", 16: "tidak", 17: "semua",
    18: "banyak", 19: "beberapa", 20: "sedikit", 21: "lain", 22: "satu",
    23: "dua", 24: "tiga", 25: "empat", 26: "lima", 27: "besar",
    28: "panjang", 29: "lebar", 30: "tebal", 31: "berat", 32: "kecil",
    33: "pendek", 34: "sempit", 35: "nipis", 36: "perempuan",
    37: "laki-laki", 38: "orang", 39: "anak", 40: "istri", 41: "suami",
    42: "ibu", 43: "ayah", 44: "hewan", 45: "ikan", 46: "burung",
    47: "anjing", 48: "kutu", 49: "ular", 50: "cacing", 51: "pohon",
    52: "hutan", 53: "batang", 54: "buah", 55: "biji", 56: "daun",
    57: "akar", 58: "kulit kayu", 59: "bunga", 60: "rumput", 61: "tali",
    62: "kulit", 63: "daging", 64: "darah", 65: "tulang", 66: "lemak",
    67: "telur", 68: "tanduk", 69: "ekor", 70: "bulu", 71: "rambut",
    72: "kepala", 73: "telinga", 74: "mata", 75: "hidung", 76: "mulut",
    77: "gigi", 78: "lidah", 79: "kuku", 80: "kaki", 81: "kaki",
    82: "lutut", 83: "tangan", 84: "sayap", 85: "perut", 86: "usus",
    87: "leher", 88: "punggung", 89: "payudara", 90: "jantung", 91: "hati",
    92: "minum", 93: "makan", 94: "menggigit", 95: "menghisap",
    96: "meludah", 97: "muntah", 98: "meniup", 99: "bernapas",
    100: "tertawa", 101: "melihat", 102: "mendengar", 103: "tahu",
    104: "berpikir", 105: "mencium", 106: "takut", 107: "tidur",
    108: "hidup", 109: "mati", 110: "membunuh", 111: "berkelahi",
    112: "berburu", 113: "memukul", 114: "memotong", 115: "membelah",
    116: "menusuk", 117: "menggaruk", 118: "menggali", 119: "berenang",
    120: "terbang", 121: "berjalan", 122: "datang", 123: "berbaring",
    124: "duduk", 125: "berdiri", 126: "berputar", 127: "jatuh",
    128: "memberi", 129: "memegang", 130: "memeras", 131: "menggosok",
    132: "mencuci", 133: "menyeka", 134: "menarik", 135: "mendorong",
    136: "melempar", 137: "mengikat", 138: "menjahit", 139: "menghitung",
    140: "mengatakan", 141: "menyanyi", 142: "bermain", 143: "mengapung",
    144: "mengalir", 145: "membeku", 146: "membengkak", 147: "matahari",
    148: "bulan", 149: "bintang", 150: "air", 151: "hujan", 152: "sungai",
    153: "danau", 154: "laut", 155: "garam", 156: "batu", 157: "pasir",
    158: "debu", 159: "tanah", 160: "awan", 161: "kabut", 162: "langit",
    163: "angin", 164: "salju", 165: "es", 166: "asap", 167: "api",
    168: "abu", 169: "membakar", 170: "jalan", 171: "gunung",
    172: "merah", 173: "hijau", 174: "kuning", 175: "putih", 176: "hitam",
    177: "malam", 178: "hari", 179: "tahun", 180: "hangat", 181: "dingin",
    182: "penuh", 183: "baru", 184: "lama", 185: "baik", 186: "buruk",
    187: "busuk", 188: "kotor", 189: "lurus", 190: "bulat", 191: "tajam",
    192: "tumpul", 193: "licin", 194: "basah", 195: "kering",
    196: "betul", 197: "dekat", 198: "jauh", 199: "kanan", 200: "kiri",
    201: "di", 202: "di", 203: "dengan", 204: "dan", 205: "kalau",
    206: "karena", 207: "nama",
}

# Pilih alternatif tautan ke-N (0 = pertama) pada sel Swadesh tertentu.
PILIH = {("ms", 180): 1}          # sel "panas hangat suam" -> hangat
# Arti khusus per (bahasa, nomor) bila padanan default tidak pas.
ARTI_TAMB = {
    ("ms", 5): "kamu", ("ms", 10): "situ", ("ms", 55): "benih",
    ("ms", 99): "nafas", ("ms", 105): "bau", ("ms", 111): "lawan",
    ("ms", 178): "siang", ("ms", 202): "di dalam",
    ("tl", 58): "kulit", ("tet", 89): "susu",
}
# Nomor yang sengaja TIDAK dimasukkan (ragu artinya -> jujur, jangan karang).
HAPUS = {
    "ms": set(),
    "tl": set(),
    "tet": {99, 124, 199},        # "dada iis", "tu'ur"=berbaring, "lo'os"=kanan
    "vi": {44},                   # "muông" terlalu puitis/ragu
}
# Catatan per entri akhir, key = (bahasa, kata huruf kecil).
CATATAN_KATA = {
    ("ms", "jalan"): "kata benda (jalan raya) sekaligus kata kerja (berjalan)",
    ("tl", "araw"): "kata sama untuk 'hari' dan 'matahari'",
    ("tl", "buto"): "kata sama untuk 'biji' dan 'tulang'",
    ("tl", "puno"): "kata sama untuk 'pohon' dan 'penuh'",
    ("tl", "balat"): "juga berarti 'kulit pohon'",
    ("tet", "loron"): "kata sama untuk 'hari' dan 'matahari'",
    ("tet", "lo'os"): "kata sama untuk 'benar', 'lurus', dan 'tepat'",
    ("tet", "toba"): "kata sama untuk 'tidur' dan 'berbaring'",
    ("tet", "fuan"): "kata sama untuk 'hati' (jantung) dan 'buah'",
    ("tet", "tu'ur"): "perlu verifikasi - padanan Swadesh 'duduk'",
    ("tet", "dada"): "perlu verifikasi - padanan Swadesh 'tarik'",
    ("tet", "dudu"): "perlu verifikasi - padanan Swadesh 'dorong'",
    ("tet", "toos"): "perlu verifikasi - padanan Swadesh 'membeku'",
    ("tl", "puso"): "kata sama untuk 'hati' (perasaan) dan 'jantung' (organ)",
    ("tl", "sa"): "preposisi serbaguna Tagalog (di/pada/untuk); default 'di'",
    ("vi", "đi"): "kata sama untuk 'berjalan' dan 'pergi'",
    ("vi", "trái"): "kata sama untuk 'kiri' dan 'buah'",
    ("vi", "phải"): "kata sama untuk 'kanan' dan 'harus/wajib'",
    ("vi", "tối"): "kata sama untuk 'malam' dan 'gelap'",
    ("vi", "năm"): "kata sama untuk 'lima' dan 'tahun'",
    ("vi", "cổ"): "kata sama untuk 'leher' dan 'lama (kuno)'",
    ("vi", "đánh"): "kata sama untuk 'memukul' dan 'berkelahi'",
    ("vi", "sao"): "kata sama untuk 'bintang' dan 'bagaimana'",
    ("tet", "kulit"): "kata sama untuk 'kulit' dan 'kulit pohon'",
}
# Perbaikan arti entri yang ternyata kurang pas (berlaku dari sumber mana pun;
# alasan tetap dicatat pada entri sebagai `catatan`).
UBAH_ARTI = {
    ("tet", "kulit"): "kulit",      # Tetum 'kulit' = kulit (badan) & kulit pohon
}

# --------------------------------------------------------------- EKSTRA
# Kurasi sendiri: kosakata umum sehari-hari di luar daftar Swadesh.
# Hanya kata yang yakin artinya (lebih sedikit tapi benar).
EKSTRA: dict[str, list[tuple[str, str]]] = {
    "ms": [
        ("rumah", "rumah"), ("pintu", "pintu"), ("tingkap", "jendela"),
        ("meja", "meja"), ("kerusi", "kursi"), ("katil", "tempat tidur"),
        ("sekolah", "sekolah"), ("buku", "buku"), ("kertas", "kertas"),
        ("pensel", "pensel"), ("cermin", "cermin"), ("lampu", "lampu"),
        ("sudu", "sendok"), ("garpu", "garpu"), ("pisau", "pisau"),
        ("cawan", "cangkir"), ("mangkuk", "mangkuk"), ("gelas", "gelas"),
        ("baju", "baju"), ("seluar", "celana"), ("kasut", "sepatu"),
        ("topi", "topi"), ("beg", "tas"), ("jam", "jam"),
        ("telefon", "telepon"), ("komputer", "komputer"),
        ("basikal", "sepeda"), ("kapal", "kapal"), ("pesawat", "pesawat"),
        ("jambatan", "jembatan"), ("pasar", "pasar"), ("kedai", "toko"),
        ("bandar", "kota"), ("kampung", "desa"), ("pejabat", "kantor"),
        ("hospital", "rumah sakit"), ("masjid", "masjid"),
        ("gereja", "gereja"), ("stesen", "stasiun"),
        ("nasi", "nasi"), ("roti", "roti"), ("mi", "mie"),
        ("ayam", "ayam"), ("lembu", "sapi"), ("kambing", "kambing"),
        ("kerbau", "kerbau"), ("gajah", "gajah"), ("harimau", "harimau"),
        ("monyet", "monyet"), ("kucing", "kucing"), ("tikus", "tikus"),
        ("kelawar", "kelelawar"), ("sayur", "sayur"), ("susu", "susu"),
        ("teh", "teh"), ("kopi", "kopi"), ("gula", "gula"),
        ("minyak", "minyak"), ("beras", "beras"), ("tepung", "tepung"),
        ("garam", "garam"), ("air", "air"), ("hujan", "hujan"),
        ("matahari", "matahari"), ("bulan", "bulan"), ("bintang", "bintang"),
        ("langit", "langit"), ("awan", "awan"), ("kabut", "kabut"),
        ("salji", "salju"), ("ais", "es"), ("asap", "asap"),
        ("api", "api"), ("batu", "batu"), ("pasir", "pasir"),
        ("tanah", "tanah"), ("debu", "debu"), ("sungai", "sungai"),
        ("laut", "laut"), ("tasik", "danau"), ("angin", "angin"),
        ("esok", "besok"), ("pagi", "pagi"), ("petang", "sore"),
        ("minggu", "minggu"), ("minit", "menit"), ("saat", "saat"),
        ("enam", "enam"), ("tujuh", "tujuh"), ("delapan", "delapan"),
        ("sembilan", "sembilan"), ("sepuluh", "sepuluh"),
        ("seratus", "seratus"), ("ribu", "ribu"), ("duit", "uang"),
        ("harga", "harga"), ("mahal", "mahal"), ("murah", "murah"),
        ("beli", "beli"), ("jual", "jual"), ("kerja", "kerja"),
        ("belajar", "belajar"), ("baca", "baca"), ("tulis", "tulis"),
        ("tanya", "tanya"), ("jawab", "jawab"), ("lari", "lari"),
        ("duduk", "duduk"), ("berdiri", "berdiri"), ("jatuh", "jatuh"),
        ("mandi", "mandi"), ("bangun", "bangun"), ("senyum", "senyum"),
        ("marah", "marah"), ("suka", "suka"), ("kawan", "teman"),
        ("guru", "guru"), ("murid", "murid"), ("doktor", "dokter"),
        ("polisi", "polisi"), ("tentera", "tentara"), ("raja", "raja"),
        ("menteri", "menteri"), ("negara", "negara"), ("dunia", "dunia"),
        ("masa", "masa"), ("lagu", "lagu"), ("gambar", "gambar"),
        ("berita", "berita"), ("surat", "surat"), ("cerita", "cerita"),
        ("kunci", "kunci"), ("hari", "hari"), ("kalian", "kalian"),
        ("sana", "sana"), ("panas", "panas"), ("hangat", "hangat"),
    ],
    "tl": [
        ("bahay", "rumah"), ("pinto", "pintu"), ("bintana", "jendela"),
        ("mesa", "meja"), ("upuan", "kursi"), ("paaralan", "sekolah"),
        ("libro", "buku"), ("papel", "kertas"), ("lapis", "pensel"),
        ("salamin", "cermin"), ("ilaw", "lampu"), ("kutsara", "sendok"),
        ("tinidor", "garpu"), ("kutsilyo", "pisau"), ("damit", "baju"),
        ("sapatos", "sepatu"), ("sombrero", "topi"), ("bag", "tas"),
        ("telepono", "telepon"), ("kompyuter", "komputer"),
        ("bisikleta", "sepeda"), ("barko", "kapal"), ("eroplano", "pesawat"),
        ("tulay", "jembatan"), ("palengke", "pasar"), ("tindahan", "toko"),
        ("lungsod", "kota"), ("bayan", "desa"), ("opisina", "kantor"),
        ("ospital", "rumah sakit"), ("simbahan", "gereja"),
        ("istasyon", "stasiun"), ("kanin", "nasi"), ("tinapay", "roti"),
        ("pansit", "mie"), ("manok", "ayam"), ("baka", "sapi"),
        ("kambing", "kambing"), ("kalabaw", "kerbau"), ("elepante", "gajah"),
        ("tigre", "harimau"), ("unggoy", "monyet"), ("daga", "tikus"),
        ("paniki", "kelelawar"), ("pusa", "kucing"), ("gulay", "sayur"),
        ("gatas", "susu"), ("tsaa", "teh"), ("kape", "kopi"),
        ("asukal", "gula"), ("mantika", "minyak"), ("bigas", "beras"),
        ("harina", "tepung"), ("bukas", "besok"), ("linggo", "minggu"),
        ("minuto", "menit"), ("segundo", "saat"), ("anim", "enam"),
        ("pito", "tujuh"), ("walo", "delapan"), ("siyam", "sembilan"),
        ("sampu", "sepuluh"), ("salapi", "uang"), ("presyo", "harga"),
        ("mahal", "mahal"), ("mura", "murah"), ("trabaho", "kerja"),
        ("guro", "guru"), ("doktor", "dokter"), ("pulis", "polisi"),
        ("sundalo", "tentara"), ("hari", "raja"), ("ministro", "menteri"),
        ("bansa", "negara"), ("mundo", "dunia"), ("regalo", "hadiah"),
        ("pista", "pesta"), ("awit", "lagu"), ("musika", "musik"),
        ("larawan", "gambar"), ("pelikula", "film"), ("balita", "berita"),
        ("sulat", "surat"), ("kwento", "cerita"), ("susi", "kunci"),
        ("payong", "payung"), ("ngipin", "gigi"),
        ("gusto", "suka"), ("kailangan", "perlu"),
    ],
    "tet": [
        ("neen", "enam"), ("hitu", "tujuh"), ("ualu", "delapan"),
        ("sia", "sembilan"), ("sanulu", "sepuluh"), ("uma", "rumah"),
        ("kadeira", "kursi"), ("livru", "buku"), ("eskola", "sekolah"),
        ("kareta", "mobil"), ("igreja", "gereja"), ("festa", "pesta"),
        ("oda", "pintu"), ("belun", "teman"), ("buat", "barang"),
        ("tempu", "waktu"), ("mundu", "dunia"), ("kuartu", "kamar"),
        ("paun", "roti"), ("fatin", "tempat"), ("tebes", "sangat"),
    ],
    "vi": [
        ("nhà", "rumah"), ("cửa", "pintu"), ("bàn", "meja"),
        ("ghế", "kursi"), ("sách", "buku"), ("giấy", "kertas"),
        ("bút", "pensel"), ("đèn", "lampu"), ("thìa", "sendok"),
        ("dao", "pisau"), ("áo", "baju"), ("quần", "celana"),
        ("giày", "sepatu"), ("mũ", "topi"), ("túi", "tas"),
        ("tàu", "kapal"), ("cầu", "jembatan"), ("chợ", "pasar"),
        ("cửa hàng", "toko"), ("thành phố", "kota"), ("làng", "desa"),
        ("văn phòng", "kantor"), ("bệnh viện", "rumah sakit"),
        ("nhà thờ", "gereja"), ("cơm", "nasi"), ("bánh mì", "roti"),
        ("gà", "ayam"), ("bò", "sapi"), ("dê", "kambing"),
        ("trâu", "kerbau"), ("voi", "gajah"), ("hổ", "harimau"),
        ("khỉ", "monyet"), ("chuột", "tikus"), ("mèo", "kucing"),
        ("rau", "sayur"), ("sữa", "susu"), ("trà", "teh"),
        ("cà phê", "kopi"), ("dầu", "minyak"), ("gạo", "beras"),
        ("bột", "tepung"), ("muối", "garam"), ("nước", "air"),
        ("mưa", "hujan"), ("mặt trời", "matahari"), ("trăng", "bulan"),
        ("trời", "langit"), ("mây", "awan"),
        ("sương", "kabut"), ("lửa", "api"), ("đá", "batu"),
        ("cát", "pasir"), ("đất", "tanah"), ("bụi", "debu"),
        ("sông", "sungai"), ("biển", "laut"), ("gió", "angin"),
        ("cũ", "lama"),
        ("ngày mai", "besok"), ("buổi sáng", "pagi"),
        ("buổi chiều", "sore"), ("tuần", "minggu"), ("phút", "menit"),
        ("giây", "saat"), ("sáu", "enam"), ("bảy", "tujuh"),
        ("tám", "delapan"), ("chín", "sembilan"), ("mười", "sepuluh"),
        ("trăm", "seratus"), ("tiền", "uang"), ("giá", "harga"),
        ("đắt", "mahal"), ("rẻ", "murah"), ("mua", "beli"),
        ("bán", "jual"), ("làm việc", "kerja"), ("học", "belajar"),
        ("đọc", "baca"), ("viết", "tulis"), ("hỏi", "tanya"),
        ("trả lời", "jawab"), ("chạy", "lari"), ("tắm", "mandi"),
        ("thức dậy", "bangun"), ("giận", "marah"), ("thích", "suka"),
        ("bạn", "kamu"), ("thầy", "guru"), ("học sinh", "murid"),
        ("bác sĩ", "dokter"), ("cảnh sát", "polisi"), ("lính", "tentara"),
        ("vua", "raja"), ("bộ trưởng", "menteri"), ("thế giới", "dunia"),
        ("thời gian", "waktu"), ("bài hát", "lagu"), ("hình", "gambar"),
        ("tin tức", "berita"), ("thư", "surat"), ("câu chuyện", "cerita"),
        ("chìa khóa", "kunci"), ("rơi", "jatuh"), ("ngồi", "duduk"),
        ("đứng", "berdiri"), ("uống", "minum"), ("ăn", "makan"),
        ("muốn", "mau"), ("có", "ada"), ("được", "dapat"),
        ("nhưng", "tetapi"), ("hoặc", "atau"), ("rất", "sangat"),
        ("cũng", "juga"), ("đã", "sudah"), ("sẽ", "akan"),
        ("đang", "sedang"), ("chưa", "belum"), ("nói", "berbicara"),
        ("cần", "perlu"), ("nơi", "tempat"), ("chỉ", "hanya"),
        ("khi", "kapan"),
    ],
}

CATATAN_CAKUPAN = {
    "ms": ("Kamus dasar + frasa umum. Kepala kata: daftar Swadesh 207 "
           "(Wiktionary, CC BY-SA 4.0) yang kosakatanya terisi + kosakata "
           "umum kurasi sendiri (rumah, sekolah, angka 6-10, waktu, "
           "makanan, pekerjaan). Frasa: sapaan, ungkapan sehari-hari, dan "
           "frasa umum lirik. Kosakata ragu sengaja tidak dimasukkan. "
           "Bukan kamus lengkap."),
    "tl": ("Kamus dasar + frasa umum. Kepala kata: daftar Swadesh 207 "
           "(Wiktionary, CC BY-SA 4.0) hampir lengkap + kosakata umum "
           "kurasi sendiri (rumah, makanan, angka 6-10, pekerjaan). Frasa: "
           "sapaan, percakapan, angka, hari, dan frasa umum lirik. Varian "
           "Filipina lain (Cebuano, Ilocano, ...) belum ada. Bukan kamus "
           "lengkap."),
    "tet": ("Kamus dasar + frasa umum. Kepala kata: kosakata inti daftar "
            "Swadesh 207 (Wiktionary, CC BY-SA 4.0) + frasa perjalanan "
            "Wikivoyage (CC BY-SA 4.0) + kosakata umum kurasi sendiri "
            "(angka 6-10, rumah, sekolah). Sebagian nomor Swadesh tidak "
            "punya padanan di sumber sehingga tidak diisi. Kosakata modern "
            "dan gaya lirik kontemporer belum lengkap. Bukan kamus lengkap."),
    "vi": ("Kamus dasar + frasa umum. Kepala kata: daftar Swadesh 207 "
           "(Wiktionary, CC BY-SA 4.0) yang kosakatanya terisi + kosakata "
           "umum kurasi sendiri (rumah, makanan, angka 6-10, pekerjaan). "
           "Bahasa Vietnam memakai aksara Latin berdiakritik; pencocokan "
           "tidak peka huruf besar/kecil. Sebagian nomor Swadesh tidak "
           "diisi. Bukan kamus lengkap."),
}


def jalur_bank(bahasa: str) -> Path:
    """frasa/bank-kata/<bahasa>/bank.json (dibuat bila belum ada)."""
    d = BANK / bahasa
    d.mkdir(parents=True, exist_ok=True)
    return d / "bank.json"


def muat_lama(bahasa: str) -> list[dict]:
    """Entri lama: skema 'entri' (lama) atau bagian kamus_dasar/frasa_umum."""
    jalur = jalur_bank(bahasa)
    if not jalur.exists():
        return []
    dok = json.loads(jalur.read_text(encoding="utf-8"))
    keluar: list[dict] = []
    if "entri" in dok:
        for e in dok["entri"]:
            keluar.append({"kunci": e["frasa"], "arti": e["id"],
                           "sumber": e["sumber"],
                           "catatan": e.get("catatan", ""),
                           "asal": e.get("asal")})
        return keluar
    for e in dok.get("kamus_dasar", []):
        keluar.append({"kunci": e["kata"], "arti": e["arti"],
                       "sumber": e["sumber"],
                       "catatan": e.get("catatan", ""),
                       "asal": e.get("asal")})
    for e in dok.get("frasa_umum", []):
        keluar.append({"kunci": e["frasa"], "arti": e["id"],
                       "sumber": e["sumber"],
                       "catatan": e.get("catatan", ""),
                       "asal": e.get("asal")})
    return keluar


def kata_swadesh(bahasa: str) -> list[tuple[str, str]]:
    """(kata, arti) hasil parse halaman Swadesh untuk satu bahasa."""
    mentah = json.loads((SUMBER / "swadesh_wiktionary.json").read_text(
        encoding="utf-8"))
    sel_per_nomor = mentah["sw"][bahasa]
    keluar = []
    for nomor in sorted(int(n) for n in sel_per_nomor):
        if nomor in HAPUS[bahasa]:
            continue
        sel = sel_per_nomor[str(nomor)]
        w = tautan_pertama(sel, PILIH.get((bahasa, nomor), 0))
        if not w or len(w) > 40:
            continue
        arti = ARTI_TAMB.get((bahasa, nomor), GLOSS[nomor])
        keluar.append((w, arti))
    return keluar


def gabung(bahasa: str) -> tuple[list[dict], list[dict]]:
    """Kembalikan (kamus_dasar, frasa_umum) terurut alfabetis."""
    entri: dict[str, dict] = {}
    konflik: list[str] = []

    def _tambah(kunci: str, arti: str, sumber: str, catatan: str = "",
                asal: str | None = None) -> None:
        k = kunci.strip()
        if not k or not arti.strip():
            return
        kunci_l = k.lower()
        if kunci_l in entri:
            if entri[kunci_l]["arti"].lower() != arti.strip().lower():
                konflik.append(f"{bahasa}: '{k}' -> '{entri[kunci_l]['arti']}' "
                               f"vs '{arti}' ({sumber}); dipertahankan yang "
                               f"pertama")
            return
        entri[kunci_l] = {"kunci": k, "arti": arti.strip(), "sumber": sumber,
                          "catatan": (catatan or "").strip(), "asal": asal}

    for e in muat_lama(bahasa):                       # 1. seed lama
        _tambah(e["kunci"], e["arti"], e["sumber"], e.get("catatan", ""),
                e.get("asal"))
    for w, a in kata_swadesh(bahasa):                 # 2. Swadesh (Wiktionary)
        _tambah(w, a, SUMBER_SW[bahasa])
    for w, a in EKSTRA.get(bahasa, []):               # 3. kurasi sendiri
        _tambah(w, a, "kurasi")

    for (b, kata), catatan in CATATAN_KATA.items():
        if b == bahasa and kata in entri:
            entri[kata]["catatan"] = catatan
    for (b, kata), arti_baru in UBAH_ARTI.items():
        if b == bahasa and kata in entri:
            entri[kata]["arti"] = arti_baru

    dasar, frasa = [], []
    for e in entri.values():
        if len(e["kunci"].split()) == 1:
            baris = {"kata": e["kunci"], "arti": e["arti"], "sumber": e["sumber"]}
        else:
            baris = {"frasa": e["kunci"], "id": e["arti"], "sumber": e["sumber"]}
        if e.get("asal"):                             # tag asal dipertahankan
            baris["asal"] = e["asal"]
        if e["catatan"]:
            baris["catatan"] = e["catatan"]
        (dasar if "kata" in baris else frasa).append(baris)
    dasar.sort(key=lambda x: kunci_urut(x["kata"]))
    frasa.sort(key=lambda x: kunci_urut(x["frasa"]))
    for k in konflik:
        print("  KONFLIK", k)
    return dasar, frasa


def meta(bahasa: str, nama: str) -> dict:
    sumber = [
        {
            "sumber": (f"Wiktionary - Appendix:{BAHASA_EN[bahasa]} Swadesh list "
                       "(en.wiktionary.org)"),
            "lisensi": "CC BY-SA 4.0",
            "tautan": TAUTAN_SW[bahasa],
            "catatan": ("Kata diambil dari daftar Swadesh 207; padanan "
                        "Inggris -> Indonesia disusun kurasi sendiri. "
                        "Bagian data mengikuti lisensi sumbernya, terpisah "
                        "dari lisensi kode."),
        },
        {
            "sumber": "Kurasi sendiri (pengetahuan umum penutur/ahli bahasa)",
            "lisensi": "bebas dipakai - kurasi sendiri",
            "tautan": "",
            "catatan": ("Entri di luar daftar Swadesh; disusun manual, tidak "
                        "disalin dari korpus mana pun."),
        },
    ]
    if bahasa == "tet":
        sumber.insert(1, {
            "sumber": "Wikivoyage - Tetum phrasebook + Wikitravel (frasa)",
            "lisensi": "CC BY-SA 4.0",
            "tautan": "https://en.wikivoyage.org/wiki/Tetum_phrasebook",
            "catatan": ("Entri frasa/angka/kendaraan berasal dari phrasebook; "
                        "gloss Inggris -> Indonesia disusun kurasi sendiri."),
        })
    return {
        "bahasa": bahasa,
        "nama": nama,
        "judul_kamus": JUDUL[bahasa],
        "sumber_dan_lisensi": sumber,
        "catatan_cakupan": CATATAN_CAKUPAN[bahasa],
        "tanggal_kurasi": TANGGAL,
    }


def main() -> int:
    for b in sorted(p.name for p in BANK.iterdir() if p.is_dir()):
        jalur = jalur_bank(b)
        if not jalur.exists():
            continue
        lama = json.loads(jalur.read_text(encoding="utf-8"))
        nama = lama.get("nama", b)
        dasar, frasa = gabung(b)
        dok = meta(b, nama)
        dok["kamus_dasar"] = dasar
        dok["frasa_umum"] = frasa
        # kunci tambahan (mis. kata_serap_*) ikut dipertahankan saat rebuild
        for kunci, nilai in lama.items():
            if kunci not in dok and kunci not in ("kamus_dasar", "frasa_umum",
                                                  "entri"):
                dok[kunci] = nilai
        jalur.write_text(json.dumps(dok, ensure_ascii=False, indent=1) + "\n",
                         encoding="utf-8")
        print(f"{b}: kamus_dasar={len(dasar)}  frasa_umum={len(frasa)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
