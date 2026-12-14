# -*- coding: utf-8 -*-
"""Kurasi Sumber Lain batch 3 — tebalkan bank lao/tagalog/thai dari pengetahuan
model [ditandai jujur: Kurasi Sumber Lain; revisi penutur dipersilakan].
Hanya makna tunggal yang pasti. MERGE: baris lama utuh, sort, pecah 20.000."""
import io, os, re, sys, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

LO = {
 "ໜ້າ": "muka", "ຫົວ": "kepala", "ກະດູກ": "tulang", "ງົວ": "sapi", "ມ້າ": "kuda",
 "ໄກ່": "ayam", "ໝູ": "babi", "ຕື່ນ": "bangun", "ເດີນ": "berjalan", "ວິ່ງ": "berlari",
 "ຄິດ": "berpikir", "ຮັກ": "mencintai", "ຊ່ວຍ": "menolong", "ຈ່າຍ": "membayar",
 "ຫາ": "mencari", "ເອົາ": "mengambil", "ວາງ": "meletakkan", "ເປີດ": "membuka",
 "ປິດ": "menutup", "ເລີ່ມ": "mulai", "ຈົບ": "selesai", "ສວຍ": "cantik",
 "ຂີ້ຮ້າຍ": "jelek", "ແຂງ": "keras", "ອ່ອນ": "lembut", "ອຸ່ນ": "hangat",
 "ຍາວ": "panjang", "ສັ້ນ": "pendek", "ຕໍ່າ": "rendah", "ກວ້າງ": "lebar",
 "ແຄບ": "sempit", "ໜາ": "tebal", "ບາງ": "tipis", "ເລິກ": "dalam", "ຕື້ນ": "dangkal",
 "ສະອາດ": "bersih", "ເປື້ອນ": "kotor", "ແຫ້ງ": "kering", "ເປັນ": "basah",
 "ເຄັມ": "asin", "ຂົມ": "pahit", "ສົ້ມ": "asam", "ເຜັດ": "pedas", "ດິນ": "tanah",
 "ຫີນ": "batu", "ຊາຍ": "pasir", "ຄື້ນ": "ombak", "ແມ່ນ້ຳ": "sungai",
 "ໜອງ": "kolam", "ພູ": "gunung", "ປ່າ": "hutan", "ຫຍ້າ": "rumput",
 "ຮາກ": "akar", "ກິ່ງ": "dahan", "ເວລາ": "waktu", "ມື້": "hari", "ອາທິດ": "Minggu",
 "ຊົ່ວໂມງ": "jam", "ນາທີ": "menit", "ວິນາທີ": "detik", "ເຊົ້າ": "pagi",
 "ແລງ": "sore", "ກາງຄືນ": "malam", "ມື້ນີ້": "hari ini", "ມື້ວານ": "kemarin",
 "ມື້ອື່ນ": "besok", "ຈົດໝາຍ": "surat", "ຂ່າວ": "berita", "ເພງ": "lagu",
 "ເຕັ້ນ": "menari", "ຫຼິ້ນ": "bermain", "ສອນ": "mengajar", "ຈື່": "ingat",
 "ລືມ": "lupa", "ໂກດ": "marah", "ເກົ່າ": "tua", "ໜຸ່ມ": "muda", "ຕຸ້ຍ": "gemuk",
 "ຜອມ": "kurus", "ແຂງແຮງ": "kuat", "ອ່ອນແອ": "lemah", "ດຸ": "galak",
 "ນຸ່ມ": "lembut", "ໄວ": "cepat", "ຊ້າ": "lambat", "ໄກ": "jauh", "ໃກ້": "dekat",
 "ເທິງ": "atas", "ລຸ່ມ": "bawah", "ຂ້າງໃນ": "dalam", "ຂ້າງນອກ": "luar",
 "ໜ້າ": "depan", "ຫຼັງ": "belakang", "ຂ້າງ": "sisi", "ກາງ": "tengah",
 "ຊື່": "nama", "ບ້ານ": "rumah", "ເມືອງ": "kota", "ປະເທດ": "negara",
 "ໂລກ": "dunia", "ຄົນ": "orang", "ໝູ່": "teman", "ແຂກ": "tamu",
 "ພໍ່": "ayah", "ແມ່": "ibu", "ລູກ": "anak", "ເດັກ": "anak kecil",
 "ຜູ້ຊາຍ": "laki-laki", "ຜູ້ຍິງ": "perempuan", "ຄູ": "guru", "ນັກຮຽນ": "siswa",
 "ໝໍ": "dokter", "ຕຳຫຼວດ": "polisi", "ທະຫານ": "tentara", "ຊາວນາ": "petani",
 "ເງິນ": "uang", "ລາຄາ": "harga", "ຮ້ານ": "toko", "ຕະຫຼາດ": "pasar",
 "ໂຮງໝໍ": "rumah sakit", "ໂຮງຮຽນ": "sekolah", "ວັດ": "pura", "ທາງ": "jalan",
 "ຂົວ": "jembatan", "ລົດ": "mobil", "ເຮືອ": "perahu", "ຍົນ": "pesawat",
 "ປືນ": "senapan", "ມີດ": "pisau", "ຈອນ": "mangkuk", "ຈານ": "piring",
 "ຊ້ອນ": "garpu", "ບ່ວງ": "sendok", "ກະຕຸກ": "botol", "ຕັກ": "ember",
 "ກະເປົາ": "tas", "ເກີບ": "sepatu", "ໝວກ": "topi", "ເສື້ອ": "baju",
 "ໂສ້ງ": "celana", "ເສື້ອກັນໜາວ": "jaket", "ຜ້າກັນໜ້າ": "handuk",
}
TL = {
 "ulo": "kepala", "katawan": "tubuh", "balikat": "bahu", "braso": "lengan",
 "tuhod": "lutut", "leeg": "leher", "balat": "kulit", "buto": "tulang",
 "bato": "batu", "buhangin": "pasir", "alon": "ombak", "ilog": "sungai",
 "dagat": "laut", "bukid": "gunung", "burol": "bukit", "gubat": "hutan",
 "damo": "rumput", "ugat": "akar", "sanga": "dahan", "ulan": "hujan",
 "hangin": "angin", "ulap": "awan", "lupa": "tanah", "kidlat": "petir",
 "kulay": "warna", "dilaw": "kuning", "berde": "hijau", "lunti": "hijau",
 "kayumanggi": "cokelat", "oras": "waktu", "umaga": "pagi", "hapon": "sore",
 "gabi": "malam", "linggo": "Minggu", "piso": "peso", "sentimo": "sen",
 "kilo": "kilo", "metro": "meter", "dosen": "lusin", "piraso": "potong",
 "pares": "pasang", "sulat": "surat", "balita": "berita", "sayaw": "tari",
 "kanta": "nyanyi", "laro": "main", "aral": "belajar", "turo": "ajar",
 "isip": "pikir", "alala": "ingat", "kalimot": "lupa", "galit": "marah",
 "tawa": "tawa", "iyak": "tangis", "tuwa": "tua", "bata": "muda",
 "taba": "gemuk", "payat": "kurus", "lakas": "kuat", "hina": "lemah",
 "bagsik": "galak", "lambot": "lembut", "tigas": "keras", "bilis": "cepat",
 "dahan": "lambat", "layo": "jauh", "lapit": "dekat", "itaas": "atas",
 "ibaba": "bawah", "loob": "dalam", "labas": "luar", "unahan": "depan",
 "likuran": "belakang", "gilid": "sisi", "gitna": "tengah", "bayan": "kota",
 "bansa": "negara", "daigdig": "dunia", "kaibigan": "teman", "bisita": "tamu",
 "ina": "ibu", "ama": "ayah", "guro": "guru", "doktor": "doktor",
 "pulis": "polisi", "sundalo": "tentara", "magsasaka": "petani",
 "nayon": "desa", "lansangan": "jalan", "tulay": "jembatan", "kotse": "mobil",
 "bangka": "perahu", "eroplano": "pesawat", "kutsilyo": "pisau",
 "pinggan": "piring", "baso": "mangkuk", "tinidor": "garpu", "kutsara": "sendok",
 "bote": "botol", "timba": "ember", "bag": "tas", "sapatos": "sepatu",
 "sombrero": "topi", "damit": "baju", "salawal": "celana", "dyaket": "jaket",
 "kumot": "selimut", "unan": "bantal", "kama": "tempat tidur", "silyo": "kursi",
 "mesa": "meja", "pinto": "pintu", "bintana": "jendela", "pader": "dinding",
 "bubong": "atap", "hagdan": "tangga", "kalan": "dapur", "banyo": "kamar mandi",
 "ilaw": "lampu", "relo": "jam", "aklat": "buku", "papel": "kertas",
 "lapis": "pensil", "gitara": "gitar", "drums": "gendang", "bolang": "bola",
 "sanglaan": "pasar", "bakal": "bahan", "bakal na asero": "besi",
 "ginto": "emas", "pilak": "perak", "yelo": "es", "apoy": "api",
 "singaw": "asap", "hamog": "kabut", "bituin": "bintang", "araw": "matahari",
}
TH = {
 "หัว": "kepala", "ร่างกาย": "tubuh", "ไหล่": "bahu", "แขน": "lengan",
 "คอ": "leher", "ผิว": "kulit", "กระดูก": "tulang", "หิน": "batu",
 "ทราย": "pasir", "คลื่น": "ombak", "แม่น้ำ": "sungai", "บึง": "kolam",
 "เนินเขา": "bukit", "ป่า": "hutan", "หญ้า": "rumput", "ราก": "akar",
 "กิ่ง": "dahan", "เมฆ": "awan", "ลม": "angin", "ฝน": "hujan", "ดิน": "tanah",
 "สี": "warna", "เหลือง": "kuning", "น้ำตาล": "cokelat", "เวลา": "waktu",
 "เช้า": "pagi", "เย็น": "sore", "คืน": "malam", "อาทิตย์": "Minggu",
 "บาท": "baht", "เซนติเมตร": "sentimeter", "เมตร": "meter",
 "กิโลกรัม": "kilogram", "ชิ้น": "potong", "คู่": "pasang",
 "จดหมาย": "surat", "ข่าว": "berita", "เพลง": "lagu", "เต้น": "menari",
 "เล่น": "bermain", "สอน": "mengajar", "คิด": "berpikir", "จำ": "ingat",
 "หัวเราะ": "tertawa", "ร้องไห้": "menangis", "แก่": "tua", "อ่อน": "muda",
 "อ้วน": "gemuk", "ผอม": "kurus", "แข็งแรง": "kuat", "อ่อนแอ": "lemah",
 "ดุ": "galak", "นุ่ม": "lembut", "แข็ง": "keras", "เร็ว": "cepat",
 "ช้า": "lambat", "ไกล": "jauh", "ใกล้": "dekat", "บน": "atas",
 "ล่าง": "bawah", "ใน": "dalam", "นอก": "luar", "ข้างหน้า": "depan",
 "ข้างหลัง": "belakang", "ข้าง": "sisi", "กลาง": "tengah", "ชื่อ": "nama",
 "บ้าน": "rumah", "เมือง": "kota", "ประเทศ": "negara", "โลก": "dunia",
 "เพื่อน": "teman", "แขก": "tamu", "พ่อ": "ayah", "แม่": "ibu",
 "ลูก": "anak", "เด็ก": "anak kecil", "ผู้ชาย": "laki-laki",
 "ผู้หญิง": "perempuan", "ครู": "guru", "นักเรียน": "siswa", "หมอ": "dokter",
 "ตำรวจ": "polisi", "ทหาร": "tentara", "ชาวนา": "petani", "เงิน": "uang",
 "ราคา": "harga", "ร้าน": "toko", "ตลาด": "pasar", "ถนน": "jalan",
 "สะพาน": "jembatan", "รถ": "mobil", "เรือ": "perahu", "เครื่องบิน": "pesawat",
 "มีด": "pisau", "จาน": "piring", "ชาม": "mangkuk", "ส้อม": "garpu",
 "ช้อน": "sendok", "ขวด": "botol", "ถัง": "ember", "กระเป๋า": "tas",
 "รองเท้า": "sepatu", "หมวก": "topi", "เสื้อ": "baju", "กางเกง": "celana",
 "เสื้อกันหนาว": "jaket", "ผ้าเช็ดตัว": "handuk", "ผ้าห่ม": "selimut",
 "หมอน": "bantal", "เตียง": "tempat tidur", "เก้าอี้": "kursi", "โต๊ะ": "meja",
 "ประตู": "pintu", "หน้าต่าง": "jendela", "กำแพง": "dinding", "หลังคา": "atap",
 "บันได": "tangga", "ห้องครัว": "dapur", "ห้องน้ำ": "kamar mandi",
 "ไฟ": "lampu", "นาฬิกา": "jam", "กระดาษ": "kertas", "ดินสอ": "pensil",
 "ทอง": "emas", "เงินตรา": "perak", "น้ำแข็ง": "es", "ควัน": "asap",
 "หมอก": "kabut", "สายฟ้า": "petir", "รุ้งกินน้ำ": "pelangi",
 "เงา": "bayangan", "ตะวันออก": "timur", "ตะวันตก": "barat",
 "เหนือ": "utara", "ใต้": "selatan", "ซ้าย": "kiri", "ขวา": "kanan",
 "ตรง": "lurus", "มุม": "sudut", "ขอบ": "tepi", "ศูนย์กลาง": "tengah",
 "ระยะทาง": "jarak", "น้ำหนัก": "berat", "ความเร็ว": "kecepatan",
 "หน่วย": "satuan", "โหล": "lusin", "หนังสือ": "buku", "เรียนหนังสือ": "membaca", "ทำอาหาร": "memasak", "ไปมา": "pergi-datang", "เรียน": "belajar", "อาหาร": "makanan", "ครัว": "dapur", "ไป": "pergi", "กลับ": "kembali", "เข้า": "masuk", "ออก": "keluar", "ซื้อ": "membeli", "ขาย": "menjual", "ขอ": "meminta", "ถาม": "bertanya", "ตอบ": "menjawab", "เรียก": "memanggil", "พบ": "bertemu", "เสีย": "kehilangan", "หา": "mencari", "ใช้": "menggunakan", "เปิด": "membuka", "ปิด": "menutup", "เริ่ม": "mulai", "จบ": "selesai", "รอ": "menunggu", "นำ": "membawa", "เอา": "mengambil", "ให้": "memberi", "ทำ": "membuat",
}

BANK = {"lao": ("lo", LO), "tagalog": ("tl", TL), "thai": ("th", TH)}
for nama, (kode, pas) in BANK.items():
    frek = {}
    p_inv = os.path.join(K5, "inventaris-%s.txt" % nama)
    if os.path.isfile(p_inv):
        for ln in io.open(p_inv, encoding="utf-8", errors="ignore"):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                try:
                    frek[nkey(w)] = int(fr)
                except ValueError:
                    pass
    punya, rows = set(), []
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    punya.add(nkey(m.group(1)))
                    rows.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    n = 0
    for w, arti in pas.items():
        if nkey(w) in punya:
            continue
        rom = romanisasi_baris(w, kode) if kode != "lo" else w
        rows.append((w, rom, arti, frek.get(nkey(w), 999999)))
        punya.add(nkey(w))
        n += 1
    rows.sort(key=lambda x: nkey(x[0]))
    idx, nf = 0, 0
    while idx < len(rows):
        potong = rows[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
               "> Format `| № | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "", "| № | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))
    print("%-8s +%d [total %d]" % (nama, n, len(rows)), flush=True)
print("SELESAI")
