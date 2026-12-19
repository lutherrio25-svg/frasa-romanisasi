# -*- coding: utf-8 -*-
"""GELOMBANG KURASI 2 — semua bahasa × semua lapis [Kurasi Sumber Lain].
  01 kata     : makna TUNGGAL + yakin · rom mesin · Frek inventaris/999999
  02 kalimat  : kalimat sederhana benar + rom + kolom sumber
  04 label    : nama orang/tempat yang dikenal luas
Semua idempoten [kata/kalimat sudah-ada dilewati]. Setelah jalan:
  perawatan/rapikan_01.py  [urut+nomor ulang bank]
Aturan: ambiguitas = gugur. Jejak: 03/jejak-kurasi.md."""
import io, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \|")
LATIN = {"english", "indonesian", "malay", "tagalog", "vietnamese", "tetum"}

# ============ 01 KATA ============ [kata, arti tunggal]
KATA = {
"thai": [("น้ำ", "air"), ("ไฟ", "api"), ("ข้าว", "nasi"), ("หมา", "anjing"),
    ("แมว", "kucing"), ("ปลา", "ikan"), ("นก", "burung"), ("ไม้", "kayu"),
    ("ดิน", "tanah"), ("ภูเขา", "gunung"), ("ทะเล", "laut"), ("อาทิตย์", "matahari"),
    ("จันทร์", "bulan"), ("ดาว", "bintang"), ("วัน", "hari"), ("คืน", "malam"),
    ("ปี", "tahun"), ("ชั่วโมง", "jam"), ("บ้าน", "rumah"), ("ประตู", "pintu"),
    ("เสื้อ", "baju"), ("กางเกง", "celana"), ("คน", "orang"), ("เด็ก", "anak"),
    ("แม่", "ibu"), ("พ่อ", "ayah"), ("ใหญ่", "besar"), ("เล็ก", "kecil"),
    ("ดี", "baik"), ("ร้อน", "panas"), ("เย็น", "dingin"), ("กิน", "makan"),
    ("ดื่ม", "minum"), ("นอน", "tidur"), ("เดิน", "berjalan"), ("นั่ง", "duduk"),
    ("มา", "datang"), ("ไป", "pergi"), ("พูด", "berbicara"), ("ฟัง", "mendengar"),
    ("เห็น", "melihat"), ("รู้", "tahu"), ("หนึ่ง", "satu"), ("สอง", "dua"),
    ("สาม", "tiga"), ("สี่", "empat"), ("ห้า", "lima"), ("ไม่", "tidak"),
],
"tagalog": [("tubig", "air"), ("apoy", "api"), ("kanin", "nasi"), ("aso", "anjing"),
    ("pusa", "kucing"), ("isda", "ikan"), ("ibon", "burung"), ("kahoy", "kayu"),
    ("lupa", "tanah"), ("bundok", "gunung"), ("dagat", "laut"), ("araw", "matahari"),
    ("buwan", "bulan"), ("bituin", "bintang"), ("araw", "hari"), ("gabi", "malam"),
    ("taon", "tahun"), ("bahay", "rumah"), ("pintu", "pintu"), ("damit", "baju"),
    ("pantalon", "celana"), ("tao", "orang"), ("bata", "anak"), ("ina", "ibu"),
    ("ama", "ayah"), ("malaki", "besar"), ("maliit", "kecil"), ("mabuti", "baik"),
    ("kumain", "makan"), ("uminom", "minum"), ("matulog", "tidur"), ("maglakad", "berjalan"),
    ("umupo", "duduk"), ("pumunta", "pergi"), ("magsalita", "berbicara"), ("makita", "melihat"),
    ("isang", "satu"), ("dalawa", "dua"), ("tatlo", "tiga"), ("hindi", "tidak"),
],
"english": [("water", "air"), ("fire", "api"), ("rice", "nasi"), ("dog", "anjing"),
    ("cat", "kucing"), ("fish", "ikan"), ("bird", "burung"), ("wood", "kayu"),
    ("earth", "tanah"), ("mountain", "gunung"), ("sea", "laut"), ("sun", "matahari"),
    ("moon", "bulan"), ("star", "bintang"), ("day", "hari"), ("night", "malam"),
    ("year", "tahun"), ("house", "rumah"), ("door", "pintu"), ("shirt", "baju"),
    ("person", "orang"), ("child", "anak"), ("mother", "ibu"), ("father", "ayah"),
    ("big", "besar"), ("small", "kecil"), ("good", "baik"), ("hot", "panas"),
    ("cold", "dingin"), ("eat", "makan"), ("drink", "minum"), ("sleep", "tidur"),
    ("walk", "berjalan"), ("sit", "duduk"), ("come", "datang"), ("go", "pergi"),
    ("speak", "berbicara"), ("hear", "mendengar"), ("see", "melihat"), ("know", "tahu"),
    ("one", "satu"), ("two", "dua"), ("three", "tiga"), ("yes", "ya"),
    ("no", "tidak"), ("hand", "tangan"), ("eye", "mata"), ("ear", "telinga"),
],
"vietnamese": [("nước", "air"), ("lửa", "api"), ("cơm", "nasi"), ("chó", "anjing"),
    ("mèo", "kucing"), ("cá", "ikan"), ("chim", "burung"), ("gỗ", "kayu"),
    ("đất", "tanah"), ("núi", "gunung"), ("biển", "laut"), ("mặt trời", "matahari"),
    ("mặt trăng", "bulan"), ("sao", "bintang"), ("ngày", "hari"), ("đêm", "malam"),
    ("năm", "tahun"), ("nhà", "rumah"), ("cửa", "pintu"), ("áo", "baju"),
    ("người", "orang"), ("trẻ con", "anak"), ("mẹ", "ibu"), ("bố", "ayah"),
    ("lớn", "besar"), ("nhỏ", "kecil"), ("tốt", "baik"), ("nóng", "panas"),
    ("lạnh", "dingin"), ("ăn", "makan"), ("uống", "minum"), ("ngủ", "tidur"),
    ("đi bộ", "berjalan"), ("ngồi", "duduk"), ("đến", "datang"), ("nói", "berbicara"),
    ("nghe", "mendengar"), ("thấy", "melihat"), ("biết", "tahu"), ("một", "satu"),
    ("hai", "dua"), ("ba", "tiga"), ("không", "tidak"), ("mắt", "mata"),
],
"malay": [("air", "air"), ("api", "api"), ("nasi", "nasi"), ("rumah", "rumah"),
    ("pintu", "pintu"), ("meja", "meja"), ("kerusi", "kursi"), ("buku", "buku"),
    ("kertas", "kertas"), ("mata", "mata"), ("tangan", "tangan"), ("kaki", "kaki"),
    ("kepala", "kepala"), ("darah", "darah"), ("tulang", "tulang"), ("jantung", "jantung"),
    ("hati", "hati"), ("paru-paru", "paru-paru"), ("buah", "buah"), ("sayur", "sayur"),
    ("garam", "gula"), ("minyak", "minyak"), ("susu", "susu"), ("telur", "telur"),
    ("ayam", "ayam"), ("itik", "bebek"), ("kerbau", "kerbau"), ("kambing", "kambing"),
    ("babi", "babi"), ("harimau", "harimau"), ("singa", "singa"), ("gajah", "gajah"),
    ("ular", "ular"), ("kupu-kupu", "kupu-kupu"), ("semut", "semut"), ("lalat", "lalat"),
    ("rumput", "rumput"), ("daun", "daun"), ("akar", "akar"), ("biji", "biji"),
],
"japanese": [("水", "air"), ("火", "api"), ("ご飯", "nasi"), ("家", "rumah"),
    ("門", "pintu"), ("机", "meja"), ("椅子", "kursi"), ("本", "buku"),
    ("紙", "kertas"), ("目", "mata"), ("手", "tangan"), ("足", "kaki"),
    ("頭", "kepala"), ("血", "darah"), ("骨", "tulang"), ("心", "hati"),
    ("魚", "ikan"), ("鳥", "burung"), ("犬", "anjing"), ("猫", "kucing"),
    ("木", "kayu"), ("山", "gunung"), ("海", "laut"), ("空", "langit"),
    ("星", "bintang"), ("月", "bulan"), ("花", "bunga"), ("草", "rumput"),
    ("葉", "daun"), ("根", "akar"), ("種", "biji"), ("雨", "hujan"),
    ("雪", "salju"), ("風", "angin"), ("雲", "awan"), ("石", "batu"),
    ("砂", "pasir"), ("金", "emas"), ("銀", "perak"), ("銅", "tembaga"),
],
"chinese": [("水", "air"), ("火", "api"), ("饭", "nasi"), ("家", "rumah"),
    ("门", "pintu"), ("桌子", "meja"), ("椅子", "kursi"), ("书", "buku"),
    ("纸", "kertas"), ("眼睛", "mata"), ("手", "tangan"), ("脚", "kaki"),
    ("头", "kepala"), ("血", "darah"), ("骨头", "tulang"), ("心", "hati"),
    ("鱼", "ikan"), ("鸟", "burung"), ("狗", "anjing"), ("猫", "kucing"),
    ("树", "pohon"), ("山", "gunung"), ("海", "laut"), ("天", "langit"),
    ("星星", "bintang"), ("月亮", "bulan"), ("花", "bunga"), ("草", "rumput"),
    ("叶子", "daun"), ("雨", "hujan"), ("雪", "salju"), ("风", "angin"),
    ("云", "awan"), ("石头", "batu"), ("沙子", "pasir"), ("金子", "emas"),
    ("银", "perak"), ("铜", "tembaga"), ("铁", "besi"), ("盐", "garam"),
],
"korean": [("물", "air"), ("불", "api"), ("밥", "nasi"), ("집", "rumah"),
    ("문", "pintu"), ("책", "buku"), ("눈", "mata"), ("손", "tangan"),
    ("발", "kaki"), ("머리", "kepala"), ("피", "darah"), ("뼈", "tulang"),
    ("물고기", "ikan"), ("새", "burung"), ("개", "anjing"), ("고양이", "kucing"),
    ("나무", "kayu/pohon"), ("산", "gunung"), ("바다", "laut"), ("하늘", "langit"),
    ("별", "bintang"), ("달", "bulan"), ("꽃", "bunga"), ("풀", "rumput"),
    ("잎", "daun"), ("비", "hujan"), ("눈", "salju"), ("바람", "angin"),
    ("구름", "awan"), ("돌", "batu"), ("모래", "pasir"), ("금", "emas"),
    ("소금", "garam"), ("사람", "orang"), ("아이", "anak"), ("어머니", "ibu"),
    ("아버지", "ayah"), ("크다", "besar"), ("작다", "kecil"), ("좋다", "baik"),
],
"russian": [("вода", "air"), ("огонь", "api"), ("рис", "nasi"), ("дом", "rumah"),
    ("дверь", "pintu"), ("книга", "buku"), ("бумага", "kertas"), ("глаз", "mata"),
    ("рука", "tangan"), ("нога", "kaki"), ("голова", "kepala"), ("кровь", "darah"),
    ("кость", "tulang"), ("рыба", "ikan"), ("птица", "burung"), ("собака", "anjing"),
    ("кошка", "kucing"), ("дерево", "pohon"), ("гора", "gunung"), ("море", "laut"),
    ("небо", "langit"), ("звезда", "bintang"), ("луна", "bulan"), ("цветок", "bunga"),
    ("трава", "rumput"), ("лист", "daun"), ("дождь", "hujan"), ("снег", "salju"),
    ("ветер", "angin"), ("облако", "awan"), ("камень", "batu"), ("песок", "pasir"),
    ("золото", "emas"), ("соль", "garam"), ("человек", "orang"), ("ребёнок", "anak"),
    ("мать", "ibu"), ("отец", "ayah"), ("большой", "besar"), ("маленький", "kecil"),
],
"tetum": [("matan", "mata"), ("liman", "tangan"), ("ain", "kaki"), ("ulun", "kepala"),
    ("tobah", "darah"), ("futun", "tulang"), ("ika", "ikan"), ("manu", "burung"),
    ("asu", "anjing"), ("busa", "kucing"), ("leten", "langit"), ("fulan", "bulan"),
    ("matan-loron", "matahari"), ("fuan", "bunga"), ("talun", "rumput"), ("halak", "daun"),
    ("udan", "hujan"), ("anemus", "angin"), ("ahin", "awan"), ("batar", "batu"),
    ("tobin", "pasir"), ("surik", "emas"), ("masin", "garam"), ("fetu", "anak laki-laki"),
    ("feto", "anak perempuan"), ("uma", "rumah"), ("hakat", "pintu"), ("livro", "buku"),
],
}

# ============ 02 KALIMAT ============ [kalimat, sumber]
KALIMAT = {
"thai": [("ฉันกินข้าว", "Saya makan nasi."), ("บ้านของฉันอยู่ที่นี่", "Rumah saya di sini.")],
"tagalog": [("Kumain ako ng kanin.", "Saya makan nasi."), ("Nasa bahay ako.", "Saya di rumah.")],
"english": [("I eat rice.", "Saya makan nasi."), ("My house is here.", "Rumah saya di sini.")],
"vietnamese": [("Tôi ăn cơm.", "Saya makan nasi."), ("Nhà tôi ở đây.", "Rumah saya di sini.")],
"malay": [("Saya makan nasi.", "Saya makan nasi."), ("Rumah saya di sini.", "Rumah saya di sini.")],
"japanese": [("私はご飯を食べます。", "Saya makan nasi."), ("私の家はここです。", "Rumah saya di sini.")],
"chinese": [("我吃饭。", "Saya makan nasi."), ("我的家在这里。", "Rumah saya di sini.")],
"korean": [("나는 밥을 먹는다.", "Saya makan nasi."), ("우리 집은 여기 있다.", "Rumah saya di sini.")],
"russian": [("Я ем рис.", "Saya makan nasi."), ("Мой дом здесь.", "Rumah saya di sini.")],
"tetum": [("Ha'u han bein.", "Saya makan nasi."), ("Uma hau iha ne'e.", "Rumah saya di sini.")],
"burmese": [("ကျွန်တော် ထမင်း စားသည်။", "Saya makan nasi.")],
"khmer": [("ខ្ញុំ ស៊ី បាយ។", "Saya makan nasi.")],
"lao": [("ຂ້ອຍ ກິນ ເຂົ້າ.", "Saya makan nasi.")],
}

# ============ 04 LABEL [nama orang/tempat dikenal luas] ============
NAMA = {
"thai": ["สมชาย", "สมหญิง", "กรุงเทพ", "เชียงใหม่"], "tagalog": ["Maynila", "Juan", "Maria"],
"english": ["John", "Mary", "London", "Tokyo"], "vietnamese": ["Hà Nội", "Sài Gòn", "Minh", "Lan"],
"malay": ["Kuala Lumpur", "Ahmad", "Siti"], "japanese": ["東京", "大阪", "太郎", "花子"],
"chinese": ["北京", "上海", "小明", "小红"], "korean": ["서울", "부산", "민수", "지영"],
"russian": ["Москва", "Иван", "Мария"], "tetum": ["Dili", "João", "Maria"],
"burmese": ["ရန်ကုန်", "မန္တလေး"], "khmer": ["ភ្នំពេញ", "សៀមរាប"],
"lao": ["ວຽງຈັນ", "ລາວ"],
}

def nomor_terakhir(path):
    n = 0
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = ROW.match(ln)
        if m:
            n = int(ln.split("|")[1])
    return n

# ---- 01 kata ----
for nama, baris in KATA.items():
    kode = {"thai":"th","tagalog":"tl","english":"en","vietnamese":"vi","malay":"ms",
            "japanese":"ja","chinese":"zh","korean":"ko","russian":"ru","tetum":"tet",
            "burmese":"my","khmer":"km","lao":"lo","indonesian":"id"}[nama]
    frek = {}
    p_inv = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                frek[nkey(w)] = int(fr) if fr.isdigit() else 999999
    sudah, bagian = set(), []
    for f in sorted(os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            bagian.append(f)
            for ln in io.open(os.path.join(R, "kamus", "07-terverifikasi", f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    sudah.add(nkey(m.group(1)))
    baru = [(w, w if nama in LATIN else romanisasi_baris(w, kode), a, frek.get(nkey(w), 999999))
            for w, a in baris if nkey(w) not in sudah]
    if baru:
        tujuan = os.path.join(R, "kamus", "07-terverifikasi", bagian[-1])
        n0 = nomor_terakhir(tujuan)
        with io.open(tujuan, "a", encoding="utf-8", newline="\n") as fh:
            for i, (w, rom, a, fr) in enumerate(baru, n0 + 1):
                fh.write("| %d | %s | %s | %s | %d |\n" % (i, w, rom, a, fr))
    print("01 %-10s +%d" % (nama, len(baru)), flush=True)

# ---- 02 kalimat ----
for nama, baris in KALIMAT.items():
    kode = nama
    p = os.path.join(R, "kamus", "02-kalimat", "%s.md" % nama)
    teks = io.open(p, encoding="utf-8").read()
    sudah = set(nkey(l.split("|")[2]) for l in teks.splitlines() if re.match(r"^\| \d+ \|", l))
    KODE2 = {"thai":"th","tagalog":"tl","english":"en","vietnamese":"vi","malay":"ms",
             "japanese":"ja","chinese":"zh","korean":"ko","russian":"ru","tetum":"tet",
             "burmese":"my","khmer":"km","lao":"lo","indonesian":"id"}
    rows = [l for l in teks.splitlines() if re.match(r"^\| \d+ \|", l)]
    kepala = teks.splitlines()[:len(teks.splitlines()) - len(rows)]
    baru = []
    for kal, art in baris:
        if nkey(kal) in sudah:
            continue
        rom = kal if nama in LATIN else romanisasi_baris(kal, KODE2[nama])
        baru.append((kal, rom, "Kurasi Sumber Lain [%s]" % art))
    all_rows = rows + ["| %d | %s | %s | %s |" % (0, *b) for b in baru]
    out = kepala + ["| %d | %s | %s | %s |" % (i, *b) for i, b in
                    enumerate([(l.split("|")[2].strip(), l.split("|")[3].strip(), l.split("|")[4].strip()) for l in rows] + baru, 1)]
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("02 %-10s +%d" % (nama, len(baru)), flush=True)

# ---- 04 label ----
import json
for nama, daftar in NAMA.items():
    p = os.path.join(R, "kamus", "04-tata-bahasa", "label-%s.json" % nama)
    d = json.load(io.open(p, encoding="utf-8"))
    v = d.setdefault("toponim", []) if any(x in nama for x in ()) else d.setdefault("nama", [])
    sudah = set(nkey(x) for x in d.get("nama", []) + d.get("toponim", []))
    tambah = [x for x in daftar if nkey(x) not in sudah]
    # toponim = berhuruf kapital-awal umum & nama kota; sederhana: masuk 'nama'
    d["nama"] = d.get("nama", []) + tambah
    io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1))
    print("04 %-10s +%d" % (nama, len(tambah)), flush=True)
print("SELESAI — jalankan perawatan/rapikan_01.py")
