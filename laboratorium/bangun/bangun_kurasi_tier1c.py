# -*- coding: utf-8 -*-
"""GELOMBANG KURASI TIER-1 C [tl · th · km · vi · zh · en] — lanjutan B.
Isi: tl/th kata fungsi+umum tier-2 · zh/en kata kerja inti · km/vi hanya
kata mandiri [gap aslinya fragmen korpus]. Makna tunggal/jelas · idempoten."""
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
"tagalog": [("upang", "untuk"), ("nito", "ini"), ("nila", "mereka"),
 ("kay", "kepada"), ("di", "tidak"), ("yung", "yang"), ("noong", "ketika"),
 ("lamang", "hanya"), ("alam", "tahu"), ("hanggang", "sampai"),
 ("ayon", "sesuai"), ("maraming", "banyak"), ("naging", "menjadi"),
 ("pagkatapos", "setelah"), ("tulad", "seperti"), ("habang", "selama"),
 ("buong", "seluruh"), ("sarili", "sendiri"), ("unang", "pertama"),
 ("kanyang", "punya dia"), ("ko", "saya"), ("pa", "masih")],
"thai": [("ระหว่าง", "antara"), ("สำหรับ", "untuk"), ("ผล", "hasil"),
 ("แสดง", "menampilkan"), ("กำลัง", "sedang"), ("กำหนด", "menetapkan"),
 ("จริง", "nyata"), ("ทำงาน", "bekerja"), ("ระบบ", "sistem"),
 ("เอง", "sendiri"), ("ที่สุด", "paling"), ("ควร", "seharusnya"),
 ("พี่", "kakak"), ("ร่วม", "bersama"), ("พัฒนา", "mengembangkan"),
 ("มาตรา", "pasal"), ("เดียว", "saja"), ("แรก", "pertama"),
 ("กรณี", "kasus"), ("ระดับ", "tingkat"), ("ตัวเอง", "sendiri"),
 ("กฎหมาย", "hukum"), ("กล่าว", "mengatakan"), ("เกี่ยวกับ", "tentang"),
 ("จัด", "mengatur"), ("ช่วง", "periode"), ("ฝ่าย", "pihak"),
 ("ท่าน", "anda"), ("ไว้", "menyimpan"), ("เรื่อง", "hal")],
"khmer": [("ជនជាតិ", "bangsa"), ("សាសនា", "agama"), ("រដ្ឋាភិបាល", "pemerintah"),
 ("ភាសា", "bahasa"), ("សម្រាក", "istirahat"), ("ធ្វើការ", "bekerja"),
 ("រៀន", "belajar"), ("បង្រៀន", "mengajar"), ("ជួយ", "membantu"),
 ("សុំ", "meminta"), ("យក", "mengambil"), ("ដាក់", "meletakkan"),
 ("បើក", "membuka"), ("បិទ", "menutup"), ("ស្វែងរក", "mencari")],
"vietnamese": [("trời", "langit"), ("cây", "pohon"), ("hoa", "bunga"),
 ("lá", "daun"), ("cỏ", "rumput"), ("đá", "batu"), ("cát", "pasir"),
 ("muối", "garam"), ("gạo", "beras"), ("thịt", "daging"), ("mưa", "hujan"),
 ("gió", "angin"), ("tuyết", "salju"), ("mây", "awan"), ("bão", "badai")],
"chinese": [("说", "berbicara"), ("听", "mendengar"), ("读", "membaca"),
 ("写", "menulis"), ("买", "membeli"), ("卖", "menjual"), ("给", "memberi"),
 ("走", "berjalan"), ("跑", "berlari"), ("坐", "duduk"), ("站", "berdiri"),
 ("睡", "tidur"), ("醒", "bangun"), ("等", "menunggu"), ("找", "mencari"),
 ("用", "memakai"), ("做", "melakukan"), ("看", "melihat"),
 ("些", "beberapa"), ("点", "sedikit"), ("次", "kali"), ("种", "jenis"),
 ("部", "bagian"), ("边", "sisi"), ("真", "sungguh")],
"english": [("tell", "memberi tahu"), ("ask", "bertanya"), ("help", "menolong"),
 ("use", "memakai"), ("want", "mau"), ("need", "perlu"), ("like", "suka"),
 ("think", "berpikir"), ("know", "tahu"), ("see", "melihat"),
 ("come", "datang"), ("take", "mengambil"), ("give", "memberi"),
 ("find", "menemukan"), ("work", "bekerja"), ("call", "memanggil"),
 ("try", "mencoba"), ("feel", "merasa"), ("keep", "menjaga"),
 ("put", "meletakkan")],
}
LATIN = {"english", "tagalog", "vietnamese"}
for nama, baris in KURASI.items():
    kode = {"tagalog":"tl","thai":"th","khmer":"km","vietnamese":"vi",
            "chinese":"zh","english":"en"}[nama]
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
