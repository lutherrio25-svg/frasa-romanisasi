# -*- coding: utf-8 -*-
"""Kurasi Sumber Lain batch 4 — bank km/lo/my/tet dari pengetahuan model
[ditandai jujur: Kurasi Sumber Lain; revisi penutur dipersilakan]. Makna tunggal
saja. MERGE: baris lama utuh, sort, pecah 20.000."""
import io, os, re, sys, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

KM = {
 "ផ្ទះ": "rumah", "សាលា": "sekolah", "មន្ទីរពេទ្យ": "rumah sakit", "ផ្សារ": "pasar",
 "ហាង": "toko", "ផ្លូវ": "jalan", "ស្ពាន": "jembatan", "រថយន្ត": "mobil",
 "ទូក": "perahu", "យន្តហោះ": "pesawat", "ដី": "tanah", "ថ្ម": "batu",
 "ខ្សាច់": "pasir", "ទន្លេ": "sungai", "ព្រៃ": "hutan", "ស្មៅ": "rumput",
 "ឫស": "akar", "មែក": "dahan", "ក្បាល": "kepala", "ខ្លួន": "tubuh",
 "ស្មា": "bahu", "ក": "leher", "ស្បែក": "kulit", "ឆ្អឹង": "tulang",
 "សេះ": "kuda", "គោ": "sapi", "ពពែ": "kambing", "មាន់": "ayam",
 "ជ្រូក": "babi", "សត្វ": "hewan", "ផ្លែឈើ": "buah", "បន្លែ": "sayur",
 "បាយ": "nasi", "នំ": "kue", "ទឹកដោះគោ": "susu", "ស្ករ": "gula",
 "អំបិល": "garam", "តែ": "teh", "កាហ្វេ": "kopi", "ចាន": "piring",
 "កែវ": "gelas", "ដប": "botol", "ថង់": "tas", "ស្បែកជើង": "sepatu",
 "មួក": "topi", "អាវ": "baju", "ខោ": "celana", "គ្រែ": "tempat tidur",
 "តុ": "meja", "កៅអី": "kursi", "ទ្វារ": "pintu", "បង្អួច": "jendela",
 "ជញ្ជាំង": "dinding", "ដំបូល": "atap", "ជណ្តើរ": "tangga",
 "ផ្ទះបាយ": "dapur", "បន្ទប់ទឹក": "kamar mandi", "នាឡិកា": "jam",
 "ក្រដាស": "kertas", "មាស": "emas", "ប្រាក់": "perak", "ដែក": "besi",
 "ទឹកកក": "es", "ផ្សែង": "asap", "អ័ព្ទ": "kabut", "រន្ទះ": "petir",
 "ម្លប់": "bayangan", "លិច": "barat", "កើត": "timur", "ឆ្វេង": "kiri",
 "ស្តាំ": "kanan", "ត្រង់": "lurus", "ជ្រុង": "sudut", "គែម": "tepi",
 "កណ្តាល": "tengah", "ចម្ងាយ": "jarak", "ទំងន់": "berat", "ល្បឿន": "kecepatan",
 "ស្រឡាញ់": "mencintai", "សុខ": "bahagia", "ទុក្ខ": "duka",
 "សេរីភាព": "kebebasan", "សន្តិភាព": "perdamaian", "យុត្តិធម៌": "keadilan",
 "ការពិត": "kebenaran", "ក្តីសង្ឃឹម": "harapan", "ជំនឿ": "kepercayaan",
}
LO = {
 "ຂອບໃຈ": "terima kasih", "ບໍ່ເປັນຫຍັງ": "tidak apa-apa", "ທ່ານ": "tuan",
 "ອາຍຸ": "usia", "ສາດສະໜາ": "agama", "ໝູ່ບ້ານ": "desa", "ແຂວງ": "provinsi",
 "ເງິນກີບ": "kip", "ໂດລ້າ": "dolar", "ດິນຟ້າອາກາດ": "cuaca", "ລະດູ": "musim",
 "ຕອນບ່າຍ": "sore", "ຕອນແລງ": "petang", "ເດືອນ": "bulan", "ປີ": "tahun",
 "ຫມູ່": "teman", "ແຂກ": "tamu", "ຄູ": "guru", "ນັກຮຽນ": "siswa",
 "ໝໍ": "dokter", "ຕຳຫຼວດ": "polisi", "ທະຫານ": "tentara", "ຊາວນາ": "petani",
 "ລາຄາ": "harga", "ຮ້ານ": "toko", "ຕະຫຼາດ": "pasar", "ໂຮງໝໍ": "rumah sakit",
 "ໂຮງຮຽນ": "sekolah", "ວັດ": "pura", "ທາງ": "jalan", "ຂົວ": "jembatan",
 "ລົດ": "mobil", "ເຮືອ": "perahu", "ຍົນ": "pesawat", "ມີດ": "pisau",
 "ຈອນ": "mangkuk", "ຈານ": "piring", "ຊ້ອນ": "garpu", "ບ່ວງ": "sendok",
 "ກະຕຸກ": "botol", "ຕັກ": "ember", "ກະເປົາ": "tas", "ເກີບ": "sepatu",
 "ໝວກ": "topi", "ເສື້ອ": "baju", "ໂສ້ງ": "celana", "ຜ້າກັນໜ້າ": "handuk",
 "ຫນ້າ": "muka", "ຫົວ": "kepala", "ກະດູກ": "tulang", "ງົວ": "sapi",
 "ມ້າ": "kuda", "ໄກ່": "ayam", "ໝູ": "babi", "ດິນ": "tanah",
 "ຫີນ": "batu", "ຊາຍ": "pasir", "ຄື້ນ": "ombak", "ແມ່ນ້ຳ": "sungai",
 "ພູ": "gunung", "ປ່າ": "hutan", "ຫຍ້າ": "rumput", "ຮາກ": "akar",
 "ກິ່ງ": "dahan", "ເວລາ": "waktu", "ຊົ່ວໂມງ": "jam", "ນາທີ": "menit",
 "ຈົດໝາຍ": "surat", "ຂ່າວ": "berita", "ເພງ": "lagu", "ເຕັ້ນ": "menari",
 "ຫຼິ້ນ": "bermain", "ສອນ": "mengajar", "ຈື່": "ingat", "ໂກດ": "marah",
 "ເກົ່າ": "tua", "ໜຸ່ມ": "muda", "ຕຸ້ຍ": "gemuk", "ຜອມ": "kurus",
 "ດຸ": "galak", "ນຸ່ມ": "lembut", "ໄກ": "jauh", "ໃກ້": "dekat",
 "ເທິງ": "atas", "ລຸ່ມ": "bawah", "ກາງ": "tengah", "ໜັງສື": "buku", "ຢູ່": "tinggal", "ຊື້": "membeli", "ຂາຍ": "menjual", "ຊອກຫາ": "mencari", "ລໍຖ້າ": "menunggu", "ກັບ": "kembali", "ມື້ວານນີ້": "kemarin", "ມື້ອື່ນນີ້": "besok",
}
MY = {
 "အိမ်": "rumah", "စျေး": "pasar", "လမ်း": "jalan", "တံတား": "jembatan",
 "ကား": "mobil", "သင်္ဘော": "kapal", "လေယာဉ်": "pesawat", "ဓား": "pisau",
 "ပန်းကန်": "piring", "ဇွန်း": "sendok", "ခွက်": "gelas", "ပုလင်း": "botol",
 "အိတ်": "tas", "ဖိနပ်": "sepatu", "ဦးထုပ်": "topi", "အင်္ကျီ": "baju",
 "ဘောင်းဘီ": "celana", "ကုတ်အင်္ကျီ": "jaket", "စောင်": "selimut",
 "ခေါင်းအုံး": "bantal", "ကုတင်": "tempat tidur", "စားပွဲ": "meja",
 "ကုလားထိုင်": "kursi", "တံခါး": "pintu", "ပြတင်းပေါက်": "jendela",
 "နံရံ": "dinding", "လှေကား": "tangga", "မီးဖိုချောင်": "dapur",
 "ရေချိုးခန်း": "kamar mandi", "နာရီ": "jam", "စက္ကူ": "kertas",
 "ရွှေ": "emas", "သံ": "besi", "ရေခဲ": "es", "မီးခိုး": "asap",
 "မြူ": "kabut", "လျှပ်စီး": "petir", "အရိပ်": "bayangan",
 "အရှေ့": "timur", "အနောက်": "barat", "မြောက်": "utara",
 "ဘယ်": "kiri", "ညာ": "kanan", "တည့်တည့်": "lurus", "ထောင့်": "sudut",
 "အစွန်း": "tepi", "အလယ်": "tengah", "အကွာအဝေး": "jarak",
 "အလေးချိန်": "berat", "အမြန်နှုန်း": "kecepatan", "ချစ်ခြင်း": "mencintai",
 "ပျော်ရွှင်မှု": "kebahagiaan", "ဝမ်းနည်းမှု": "kesedihan",
 "မျှော်လင့်ချက်": "harapan", "ယုံကြည်မှု": "kepercayaan",
 "တရားမျှတမှု": "keadilan", "အမှန်တရား": "kebenaran",
 "အိမ်နီးချင်း": "tetangga", "ဧည့်သည်": "tamu", "ဆရာ": "guru",
 "ကျောင်းသား": "siswa", "ဆရာဝန်": "dokter", "စျေးဝယ်": "berbelanja", "ရှာ": "mencari", "စောင့်": "menunggu", "ပြန်": "kembali", "မနေ့က": "kemarin", "ရဲ": "polisi",
 "စစ်သား": "tentara", "လယ်သမား": "petani",
}
TET = {
 "diak": "baik", "nabilan": "sembilan", "tolu": "tiga", "haat": "empat",
 "hitu": "tujuh", "ualu": "delapan", "sanulu": "sepuluh", "rihun": "ribu",
 "atus": "ratus", "dulun": "dahulu", "agora": "sekarang", "depois": "kemudian",
 "rai": "tanah", "leten": "atas", "kotuk": "bawah", "los": "benar",
 "dadi": "menjadi", "fo": "memberi", "simu": "menerima", "buka": "membuka",
 "taka": "menutup", "hahu": "tahu", "temi": "mengingat", "haluha": "lupa",
 "hasoru": "bertemu", "naran": "nama", "uma": "rumah", "eskola": "sekolah",
 "sasan": "buku", "surat": "surat", "osan": "uang", "tobos": "lurus",
 "doben": "bulat", "laran": "dalam", "hatur": "dekat", "dook": "jauh",
 "feto": "perempuan", "mane": "laki-laki", "labarik": "anak", "kraik": "sakit",
 "maten": "mati", "moris": "hidup", "tuan": "tua", "sosa": "membeli", "merkadu": "pasar", "tehin": "menjual", "lee": "membaca", "hakerek": "menulis", "hanan": "memasak", "hemu": "mencari", "fota": "menunggu", "fila": "kembali", "taka laran": "menutup", "kalan": "kemarin", "tomak": "besok",
}

BANK = {"khmer": ("km", KM), "lao": ("lo", LO), "burmese": ("my", MY), "tetum": ("tet", TET)}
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
        rom = w if kode == "tet" else romanisasi_baris(w, kode)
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
