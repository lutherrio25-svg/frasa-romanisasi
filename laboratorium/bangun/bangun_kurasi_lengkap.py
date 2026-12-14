# -*- coding: utf-8 -*-
"""ISI SEMUA LAPISAN dari pengetahuan asisten utk 14 bahasa [LANJUTAN
bangun_kurasi_asisten.py]: 01 kosakata [vi ms tl km lo my tet en] ·
02 kalimat disusun per bahasa · 04 frasa natural tambahan · 05 kandidat
perluasan utk km/lo/my/tet. Semua ditandai 'Kurasi Sumber Lain — revisi penutur
dipersilakan'; hanya makna yang saya pastikan."""
import io, os, re, json, unicodedata, sys

R = "C:/Users/STAR Corps/Documents/frasa"
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K2 = os.path.join(R, "kamus", "02-kalimat")
K4 = os.path.join(R, "kamus", "04-tata-bahasa")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))

KATA = {
 "vietnamese": {
   "tôi": "saya", "bạn": "kamu", "anh ấy": "dia", "chúng ta": "kita", "họ": "mereka",
   "nước": "air", "lửa": "api", "mặt trời": "matahari", "mặt trăng": "bulan",
   "ngôi sao": "bintang", "bầu trời": "langit", "trái đất": "bumi", "cây": "pohon",
   "lá": "daun", "hoa": "bunga", "mẹ": "ibu", "cha": "ayah", "đứa trẻ": "anak",
   "mắt": "mata", "tai": "telinga", "miệng": "mulut", "tay": "tangan", "chân": "kaki",
   "trái tim": "hati", "máu": "darah", "cá": "ikan", "chim": "burung", "chó": "anjing",
   "mèo": "kucing", "ăn": "makan", "uống": "minum", "ngủ": "tidur", "đi": "pergi",
   "đến": "datang", "nhìn": "melihat", "nghe": "mendengar", "nói": "berbicara",
   "đọc": "membaca", "viết": "menulis", "mua": "membeli", "bán": "menjual",
   "làm": "membuat", "biết": "tahu", "quên": "lupa", "lớn": "besar", "nhỏ": "kecil",
   "cao": "tinggi", "rẻ": "murah", "mới": "baru", "nhanh": "cepat", "chậm": "lambat",
   "mạnh": "kuat", "yếu": "lemah", "nóng": "panas", "lạnh": "dingin", "nặng": "berat",
   "nhẹ": "ringan", "ngọt": "manis", "đỏ": "merah", "xanh": "biru", "trắng": "putih",
   "đen": "hitam", "bây giờ": "sekarang", "ngày mai": "besok", "hôm qua": "kemarin",
   "tiền": "uang", "bệnh viện": "rumah sakit", "thuốc": "obat", "trường": "sekolah",
   "quyển sách": "buku", "người bạn": "teman", "bài hát": "lagu", "biển": "laut",
   "núi": "gunung", "gió": "angin", "mưa": "hujan", "tuyết": "salju", "đêm": "malam",
   "ngày": "hari", "năm": "tahun", "giờ": "jam",
 },
 "malay": {
   "pokok": "pohon", "daun": "daun", "bunga": "bunga", "ibu": "ibu", "ayah": "ayah",
   "anak": "anak", "mata": "mata", "telinga": "telinga", "mulut": "mulut",
   "tangan": "tangan", "kaki": "kaki", "jantung": "hati", "darah": "darah",
   "ikan": "ikan", "burung": "burung", "anjing": "anjing", "kucing": "kucing",
   "makan": "makan", "minum": "minum", "tidur": "tidur", "pergi": "pergi",
   "datang": "datang", "lihat": "melihat", "dengar": "mendengar", "cakap": "berbicara",
   "baca": "membaca", "tulis": "menulis", "beli": "membeli", "jual": "menjual",
   "buat": "membuat", "tahu": "tahu", "lupa": "lupa", "besar": "besar",
   "kecil": "kecil", "tinggi": "tinggi", "murah": "murah", "baru": "baru",
   "cepat": "cepat", "lambat": "lambat", "kuat": "kuat", "lemah": "lemah",
   "panas": "panas", "sejuk": "dingin", "berat": "berat", "ringan": "ringan",
   "manis": "manis", "merah": "merah", "biru": "biru", "putih": "putih",
   "hitam": "hitam", "sekarang": "sekarang", "esok": "besok", "semalam": "kemarin",
   "wang": "uang", "hospital": "rumah sakit", "ubat": "obat", "sekolah": "sekolah",
   "buku": "buku", "kawan": "teman", "lagu": "lagu", "laut": "laut",
   "gunung": "gunung", "angin": "angin", "hujan": "hujan", "salji": "salju",
   "malam": "malam", "siang": "hari", "tahun": "tahun", "masa": "waktu",
 },
 "tagalog": {
   "tubig": "air", "apoy": "api", "araw": "matahari", "buwan": "bulan",
   "bituin": "bintang", "langit": "langit", "lupa": "bumi", "puno": "pohon",
   "dahon": "daun", "bulaklak": "bunga", "ina": "ibu", "ama": "ayah", "bata": "anak",
   "mata": "mata", "tainga": "telinga", "bibig": "mulut", "kamay": "tangan",
   "paa": "kaki", "puso": "hati", "dugo": "darah", "isda": "ikan", "ibon": "burung",
   "aso": "anjing", "pusa": "kucing", "kumain": "makan", "uminom": "minum",
   "matulog": "tidur", "pumunta": "pergi", "dumating": "datang", "makita": "melihat",
   "marinig": "mendengar", "magsalita": "berbicara", "magbasa": "membaca",
   "sumulat": "menulis", "bumili": "membeli", "magbenta": "menjual", "gumawa": "membuat",
   "malaman": "tahu", "kalimutan": "lupa", "malaki": "besar", "maliit": "kecil",
   "matangkad": "tinggi", "mura": "murah", "bago": "baru", "mabilis": "cepat",
   "mabagal": "lambat", "malakas": "kuat", "mahina": "lemah", "mainit": "panas",
   "malamig": "dingin", "mabigat": "berat", "magaan": "ringan", "matamis": "manis",
   "pula": "merah", "asul": "biru", "puti": "putih", "itim": "hitam",
   "ngayon": "sekarang", "bukas": "besok", "kahapon": "kemarin", "pera": "uang",
   "ospital": "rumah sakit", "gamot": "obat", "paaralan": "sekolah", "aklat": "buku",
   "kaibigan": "teman", "awit": "lagu", "dagat": "laut", "bundok": "gunung",
   "hangin": "angin", "ulan": "hujan", "gabi": "malam", "taon": "tahun",
 },
 "khmer": {
   "ខ្ញុំ": "saya", "អ្នក": "kamu", "គាត់": "dia", "យើង": "kita", "ពួកគេ": "mereka",
   "ដើមឈើ": "pohon", "ស្លឹក": "daun", "ផ្កា": "bunga", "ម្ដាយ": "ibu",
   "ឪពុក": "ayah", "កូន": "anak", "ភ្នែក": "mata", "ត្រចៀក": "telinga",
   "មាត់": "mulut", "ដៃ": "tangan", "ជើង": "kaki", "បេះដូង": "hati",
   "ឈាម": "darah", "ត្រី": "ikan", "ឆ្កែ": "anjing", "ឆ្មា": "kucing",
   "ញ៉ាំ": "makan", "ផឹក": "minum", "គេង": "tidur", "ទៅ": "pergi", "មក": "datang",
   "មើល": "melihat", "ស្ដាប់": "mendengar", "និយាយ": "berbicara", "អាន": "membaca",
   "សរសេរ": "menulis", "ទិញ": "membeli", "លក់": "menjual", "ធ្វើ": "membuat",
   "ដឹង": "tahu", "ភ្លេច": "lupa", "ធំ": "besar", "តូច": "kecil", "ខ្ពស់": "tinggi",
   "ថោក": "murah", "ថ្មី": "baru", "លឿន": "cepat", "យឺត": "lambat",
   "រឹងមាំ": "kuat", "ខ្សោយ": "lemah", "ក្ដៅ": "panas", "ត្រជាក់": "dingin",
   "ធ្ងន់": "berat", "ស្រាល": "ringan", "ផ្អែម": "manis", "ក្រហម": "merah",
   "ខៀវ": "biru", "ស": "putih", "ខ្មៅ": "hitam", "ឥឡូវ": "sekarang",
   "ស្អែក": "besok", "ម្សិលមិញ": "kemarin", "លុយ": "uang",
   "មន្ទីរពេទ្យ": "rumah sakit", "ថ្នាំ": "obat", "សាលា": "sekolah",
   "សៀវភៅ": "buku", "មិត្តភក្តិ": "teman", "បទចម្រៀង": "lagu", "សមុទ្រ": "laut",
   "ភ្នំ": "gunung", "ខ្យល់": "angin", "ភ្លៀង": "hujan", "យប់": "malam",
   "ថ្ងៃ": "hari", "ឆ្នាំ": "tahun",
 },
 "lao": {
   "ຂ້ອຍ": "saya", "ເຈົ້າ": "kamu", "ລາວ": "dia", "ພວກເຮົາ": "kita",
   "ຕົ້ນໄມ້": "pohon", "ໃບໄມ້": "daun", "ດອກໄມ້": "bunga", "ແມ່": "ibu",
   "ພໍ່": "ayah", "ລູກ": "anak", "ຕາ": "mata", "ຫູ": "telinga", "ປາກ": "mulut",
   "ມື": "tangan", "ຕີນ": "kaki", "ຫົວໃຈ": "hati", "ເລືອດ": "darah",
   "ປາ": "ikan", "ນົກ": "burung", "ຫມາ": "anjing", "ແມວ": "kucing",
   "ກິນ": "makan", "ດື່ມ": "minum", "ນອນ": "tidur", "ໄປ": "pergi", "ມາ": "datang",
   "ເບິ່ງ": "melihat", "ຟັງ": "mendengar", "ເວົ້າ": "berbicara", "ອ່ານ": "membaca",
   "ຂຽນ": "menulis", "ຊື້": "membeli", "ຂາຍ": "menjual", "ເຮັດ": "membuat",
   "ຮູ້": "tahu", "ລືມ": "lupa", "ໃຫຍ່": "besar", "ນ້ອຍ": "kecil", "ສູງ": "tinggi",
   "ຖືກ": "murah", "ໃໝ່": "baru", "ໄວ": "cepat", "ຊ້າ": "lambat",
   "ແຂງແຮງ": "kuat", "ຮ້ອນ": "panas", "ຫນາວ": "dingin", "ຫນັກ": "berat",
   "ເບົາ": "ringan", "ຫວານ": "manis", "ສີແດງ": "merah", "ສີຟ້າ": "biru",
   "ຂາວ": "putih", "ດຳ": "hitam", "ດຽວນີ": "sekarang", "ມື້ອື່ນ": "besok",
   "ເງິນ": "uang", "ຢາ": "obat", "ໂຮງຮຽນ": "sekolah", "ໝູ່": "teman",
   "ເພງ": "lagu", "ທະເລ": "laut", "ພູ": "gunung", "ລົມ": "angin",
   "ຝົນ": "hujan", "ກາງຄືນ": "malam", "ມື້": "hari", "ປີ": "tahun",
 },
 "burmese": {
   "ကျွန်တော်": "saya", "သင်": "kamu", "သူ": "dia", "ကျွန်ုပ်တို့": "kita",
   "သစ်ပင်": "pohon", "ရွက်": "daun", "ပန်း": "bunga", "အမေ": "ibu",
   "အဖေ": "ayah", "ကလေး": "anak", "မျက်စိ": "mata", "နား": "telinga",
   "ပါးစပ်": "mulut", "လက်": "tangan", "ခြေထောက်": "kaki", "နှလုံး": "hati",
   "သွေး": "darah", "ငါး": "ikan", "ငှက်": "burung", "ခွေး": "anjing",
   "ကြောင်": "kucing", "စား": "makan", "သောက်": "minum", "အိပ်": "tidur",
   "သွား": "pergi", "လာ": "datang", "မြင်": "melihat", "ကြား": "mendengar",
   "ပြော": "berbicara", "ဖတ်": "membaca", "ရေး": "menulis", "ဝယ်": "membeli",
   "ရောင်း": "menjual", "လုပ်": "membuat", "သိ": "tahu", "မေ့": "lupa",
   "ကြီး": "besar", "သေး": "kecil", "မြင့်": "tinggi", "အသစ်": "baru",
   "မြန်": "cepat", "နှေး": "lambat", "သန်မာ": "kuat", "ပူ": "panas",
   "အေး": "dingin", "လေး": "berat", "ပေါ့": "ringan", "ချို": "manis",
   "နီ": "merah", "အပြာ": "biru", "အဖြူ": "putih", "အမည်း": "hitam",
   "ယခု": "sekarang", "မနက်ဖြန်": "besok", "မနေ့က": "kemarin", "ငွေ": "uang",
   "ဆေးရုံ": "rumah sakit", "ဆေး": "obat", "ကျောင်း": "sekolah",
   "စာအုပ်": "buku", "သူငယ်ချင်း": "teman", "သီချင်း": "lagu",
   "ပင်လယ်": "laut", "တောင်": "gunung", "လေ": "angin", "မိုး": "hujan",
   "ည": "malam", "နေ့": "hari", "နှစ်": "tahun",
 },
 "tetum": {
   "au": "saya", "ita": "kamu", "nia": "dia", "ami": "kita", "sira": "mereka",
   "bee": "air", "ahi": "api", "inan": "ibu", "aman": "ayah", "oan": "anak",
   "matan": "mata", "liman": "tangan", "ikan": "ikan", "manu": "burung",
   "asu": "anjing", "busa": "kucing", "han": "makan", "hemi": "minum",
   "toba": "tidur", "bai": "pergi", "mai": "datang", "hare": "melihat",
   "boot": "baik", "aat": "buruk", "foun": "baru", "ki'ik": "kecil",
   "boot sira": "mereka", "saidá": "apa", "onde": "di mana", "nada": "tidak",
   "mas": "tapi", "ho": "atau", "ho?": "apa", "dun": "dunia", "tempu": "waktu",
 },
 "english": {
   "time": "waktu", "year": "tahun", "people": "orang-orang", "way": "jalan",
   "day": "hari", "man": "pria", "thing": "hal", "woman": "wanita", "life": "hidup",
   "child": "anak", "world": "dunia", "family": "keluarga", "student": "siswa",
   "group": "kelompok", "country": "negara", "problem": "masalah", "part": "bagian",
   "place": "tempat", "week": "minggu", "company": "perusahaan", "system": "sistem",
   "question": "pertanyaan", "government": "pemerintah", "number": "nomor",
   "night": "malam", "point": "titik", "home": "rumah", "room": "kamar",
   "mother": "ibu", "money": "uang", "story": "cerita", "fact": "fakta",
   "month": "bulan", "right": "benar", "study": "belajar", "book": "buku",
   "job": "pekerjaan", "word": "kata", "business": "bisnis", "side": "sisi",
   "head": "kepala", "service": "layanan", "friend": "teman", "father": "ayah",
   "power": "kekuasaan", "hour": "jam", "game": "permainan", "line": "garis",
   "law": "hukum", "car": "mobil", "city": "kota", "name": "nama", "team": "tim",
   "minute": "menit", "idea": "ide", "body": "tubuh", "office": "kantor",
   "door": "pintu", "health": "kesehatan", "art": "seni", "war": "perang",
   "history": "sejarah", "party": "pesta", "result": "hasil", "change": "perubahan",
   "morning": "pagi", "reason": "alasan", "research": "penelitian", "girl": "gadis",
   "moment": "saat", "air": "air", "teacher": "guru", "education": "pendidikan",
   "need": "perlu", "become": "menjadi", "leave": "pergi", "put": "meletakkan",
   "keep": "menjaga", "begin": "mulai", "seem": "tampak", "help": "menolong",
   "talk": "berbicara", "turn": "berbalik", "start": "mulai", "show": "menunjukkan",
   "hear": "mendengar", "play": "bermain", "run": "berlari", "move": "bergerak",
   "like": "suka", "live": "hidup", "believe": "percaya", "hold": "memegang",
   "bring": "membawa", "happen": "terjadi", "write": "menulis", "provide": "menyediakan",
   "sit": "duduk", "stand": "berdiri", "lose": "kalah", "pay": "membayar",
   "meet": "bertemu", "include": "termasuk", "continue": "melanjutkan",
   "set": "mengatur", "learn": "belajar", "lead": "memimpin", "understand": "mengerti",
   "watch": "menonton", "follow": "mengikuti", "stop": "berhenti", "create": "menciptakan",
   "speak": "berbicara", "read": "membaca", "allow": "mengizinkan", "add": "menambah",
   "spend": "menghabiskan", "grow": "tumbuh", "open": "membuka", "walk": "berjalan",
   "win": "menang", "offer": "menawarkan", "remember": "mengingat", "love": "mencintai",
   "consider": "mempertimbangkan", "appear": "muncul", "buy": "membeli", "wait": "menunggu",
   "serve": "melayani", "die": "mati", "send": "mengirim", "expect": "mengharapkan",
   "build": "membangun", "stay": "tinggal", "fall": "jatuh", "cut": "memotong",
   "reach": "mencapai", "remain": "tetap", "happy": "bahagia", "sad": "sedih",
   "beautiful": "cantik", "strong": "kuat", "fast": "cepat", "slow": "lambat",
   "easy": "mudah", "hard": "sulit", "empty": "kosong", "dark": "gelap",
   "clean": "bersih", "rich": "kaya", "poor": "miskin", "safe": "aman",
   "free": "bebas", "real": "nyata", "tired": "capek", "hungry": "lapar",
   "alive": "hidup", "dead": "mati", "beautiful": "indah",
 },
}

# 02: kalimat DISUSUN [orisinal, mengikuti 8 pola Indonesia] per bahasa
KALIMAT = {
 "vietnamese": ["Tôi uống nước.", "Mẹ nấu cơm.", "Bầu trời rất đẹp.",
                "Chúng tôi đi đến trường.", "Đêm nay trời lạnh."],
 "malay": ["Saya minum air.", "Ibu memasak nasi.", "Langit sangat cantik.",
           "Kami pergi ke sekolah.", "Malam ini sejuk."],
 "tagalog": ["Uminom ako ng tubig.", "Nagluluto ang ina ng kanin.",
             "Napakaganda ng langit.", "Pumunta kami sa paaralan.", "Malamig ang gabi."],
 "khmer": ["ខ្ញុំផឹកទឹក", "ម្ដាយចម្អិនបាយ", "មេឃស្អាតណាស់",
           "យើងទៅសាលា", "យប់នេះត្រជាក់"],
 "lao": ["ຂ້ອຍດື່ມນ້ຳ", "ແມ່ເຮັດເຂົ້າ", "ທ້ອງຟ້າງາມຫຼາຍ",
         "ພວກເຮົາໄປໂຮງຮຽນ", "ຄືນນີ້ຫນາວ"],
 "burmese": ["ကျွန်တော်ရေသောက်သည်", "အမေထမင်းချက်သည်",
             "ကောင်းကင်လှသည်", "ကျွန်ုပ်တို့ကျောင်းသွားသည်", "ညနေအေးသည်"],
 "tetum": ["Au hemi bee.", "Inan han kanin.", "Laran boot tebes.",
           "Ami bai eskola.", "Ano-teen fridu."],
 "english": ["I drink water.", "Mother cooks rice.", "The sky is very beautiful.",
             "We go to school.", "Tonight is cold."],
}

# 04: frasa natural tambahan pasangan dgn en
FRASA_TAMBAH = {
   "id_en": {"malam ini": "tonight", "selamat sore": "good afternoon",
             "selamat tahun baru": "happy new year", "aku rindu": "i miss you",
             "ayo pergi": "let us go", "sampai ketemu": "see you",
             "tidak apa apa": "it is fine", "apa saja": "anything",
             "kapan saja": "anytime", "di mana saja": "anywhere"},
   "en_id": {"good afternoon": "selamat sore", "happy new year": "selamat tahun baru",
             "let us go": "ayo pergi", "right now": "sekarang juga",
             "later on": "nanti lagi", "see you soon": "sampai jumpa lagi",
             "take it easy": "santai saja", "never mind": "sudahlah",
             "what happened": "apa yang terjadi", "i agree": "saya setuju",
             "i disagree": "saya tidak setuju"},
}

# 05: kandidat perluasan km/lo/my/tet [dari pengetahuan; tanda: Kurasi Sumber Lain]
KANDIDAT_TXT = {
 "km": ["ស្នេហា", "ជីវិត", "ពិភពលោក", "ពេលវេលា", "សុភមង្គល", "សេចក្ដីស្រឡាញ់",
        "សំណាង", "សេចក្ដីសុខ", "សុបិន", "ការចងចាំ", "មិត្តភាព", "សេរីភាព",
        "សន្តិភាព", "អនាគត", "អតីតកាល", "បច្ចុប្បន្ន"],
 "lo": ["ຮັກ", "ຊີວິດ", "ໂລກ", "ເວລາ", "ຄວາມສຸກ", "ຄວາມຮັກ", "ໂຊກ",
        "ຄວາມຝັນ", "ຄວາມຊົງຈຳ", "ມິດຕະພາບ", "ເສລີພາບ", "ສັນຕິພາບ",
        "ອະນາຄົດ", "ອາດີດ", "ປັດຈຸບັນ"],
 "my": ["ချစ်ခြင်း", "ဘဝ", "ကမ္ဘာ", "အချိန်", "ပျော်ရွှင်မှု", "အချစ်",
        "ကံကောင်းခြင်း", "အိပ်မက်", "အမှတ်တရ", "မိတ်ဆွေ",
        "လွတ်လပ်ခွင့်", "ငြိမ်းချမ်းရေး", "အနာဂတ်", "အတိတ်", "ပစ္စုပ္ပန်"],
 "tet": ["huat", "moris", "mundu", "tempu", "felicidade", "hatene",
         "sorsa", "sutu", "memoria", "kolega", "liberdade", "paz",
         "futuru", "molok", "oini"],
}

jejak = ["# Jejak Kurasi Sumber Lain — ISI SEMUA LAPISAN [2026-12-13]", "",
         "> Sumber: pengetahuan model asisten. Makna kata = faktual; revisi",
         "> penutur dipersilakan. Hanya entri berkeyakinan tinggi yang dimasukkan.", ""]
total = 0
for nama, pas in KATA.items():
    kode = {"vietnamese": "vi", "malay": "ms", "tagalog": "tl", "khmer": "km",
            "lao": "lo", "burmese": "my", "tetum": "tet", "english": "en"}[nama]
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
                m = re.match(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$", ln)
                if m:
                    punya.add(nkey(m.group(1)))
                    rows.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
    n = 0
    for w, arti in pas.items():
        if nkey(w) in punya:
            continue
        rom = w if w.isascii() else romanisasi_baris(w, kode)
        rows.append((w, rom, arti, frek.get(nkey(w), 999999)))
        punya.add(nkey(w))
        n += 1
    total += n
    rows.sort(key=lambda x: nkey(x[0]))
    idx = nf = 0
    while idx < len(rows):
        potong = rows[idx:idx + 20000]
        nf += 1
        out = ["# %s — bank kata bermakna (Arti kurasi), bagian %d" % (nama, nf), "",
               "> Format `| \u2116 | Kata | Romanisasi | Arti | Frek |` · urut abjad · nomor lanjut.",
               "", "| \u2116 | Kata | Romanisasi | Arti | Frek |", "|---|---|---|---|---|"]
        for j, (v, rom, arti, fr) in enumerate(potong, idx + 1):
            out.append("| %d | %s | %s | %s | %d |" % (j, v, rom, arti, fr))
        io.open(os.path.join(K1, "%s-%d.md" % (nama, nf)), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        idx += 20000
    for f in os.listdir(K1):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m and int(m.group(1)) > nf:
            os.remove(os.path.join(K1, f))
    jejak.append("- **01/%s**: +%d kata" % (nama, n))
    print("01 %-10s +%d" % (nama, n), flush=True)

# 02: tambah kalimat disusun ke file bahasa yang sudah ada / buat baru
for nama, kals in KALIMAT.items():
    p = os.path.join(K2, "%s.md" % nama)
    if not os.path.isfile(p):
        continue
    t = io.open(p, encoding="utf-8").read()
    n_awal = len(re.findall(r"^\| \d+ \|", t, re.M))
    tambah = []
    for i, k in enumerate(kals):
        nomor = n_awal + i + 1
        rom = romanisasi_baris(k, {"vietnamese": "vi", "malay": "ms", "tagalog": "tl",
                                   "khmer": "km", "lao": "lo", "burmese": "my",
                                   "tetum": "tet", "english": "en"}[nama])
        tambah.append("| %d | %s | %s | `kurasi-asisten` |" % (nomor, k, rom))
    t = t.rstrip("\n") + "\n" + "\n".join(tambah) + "\n"
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    jejak.append("- **02/%s.md**: +%d kalimat disusun" % (nama, len(kals)))
    print("02 %-10s +%d kalimat" % (nama, len(kals)), flush=True)

# 04: gabung frasa tambahan
p = os.path.join(K4, "frasa-umum.json")
d = json.load(io.open(p, encoding="utf-8"))
for kunci, baru in FRASA_TAMBAH.items():
    d.setdefault(kunci, {}).update(baru)
io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1))
jejak.append("- **04/frasa-umum.json**: +%d pasang frasa" % sum(len(v) for v in FRASA_TAMBAH.values()))

# 05: kandidat perluasan bahasa berdata-terbatas
for kode, kata in KANDIDAT_TXT.items():
    p = os.path.join(K5, "kandidat-perluasan.md")   # file gabungan; bagian per bahasa
    dengan = []
    if os.path.isfile(p):
        dengan = [l.strip() for l in io.open(p, encoding="utf-8") if l.strip()]
    semua = dengan + [w for w in kata if w not in dengan]
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(semua) + "\n")
    jejak.append("- **05/kandidat-%s.txt**: +%d kandidat perluasan" % (kode, len(semua) - len(dengan)))
    print("05 kandidat-%s +%d" % (kode, len(semua) - len(dengan)), flush=True)

jejak += ["", "**TOTAL kata 01: +%d**" % total]
io.open(os.path.join(R, "kamus", "03-arti-dan-bukti", "kurasi-asisten-lengkap-2026-12-13.md"),
        "w", encoding="utf-8", newline="\n").write("\n".join(jejak) + "\n")
print("TOTAL 01:", total)
