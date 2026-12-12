# -*- coding: utf-8 -*-
"""KURASI ASISTEN — PERLUASAN BANK ENGLISH [pivot!] dari pengetahuan model
[ditandai jujur: kurasi asisten, revisi penutur dipersilakan]. Bank en masih
350 baris = terkecil dari semua bahasa padahal jadi pivot EN->ID. +280 kata
inti [verba berimbuhan dasar, benda keseharian, sifat, keterangan] — makna
tunggal yang pasti saja. MERGE: baris lama utuh, sort, pecah 20.000."""
import io, os, re, sys, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "01-kata")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

EN = {
 "be": "adalah", "have": "punya", "do": "melakukan", "say": "mengatakan", "get": "mendapat",
 "make": "membuat", "know": "tahu", "think": "berpikir", "take": "mengambil", "see": "melihat",
 "come": "datang", "want": "ingin", "look": "melihat", "use": "menggunakan", "find": "menemukan",
 "give": "memberi", "tell": "memberitahu", "work": "bekerja", "call": "menelepon", "ask": "bertanya",
 "feel": "merasa", "become": "menjadi", "leave": "pergi", "put": "meletakkan", "mean": "berarti",
 "keep": "menjaga", "let": "membiarkan", "begin": "mulai", "seem": "tampak", "help": "menolong",
 "talk": "berbicara", "turn": "berbelok", "start": "memulai", "show": "menunjukkan",
 "hear": "mendengar", "play": "bermain", "run": "berlari", "move": "bergerak", "like": "suka",
 "live": "hidup", "believe": "percaya", "hold": "memegang", "bring": "membawa",
 "happen": "terjadi", "provide": "menyediakan", "sit": "duduk", "stand": "berdiri",
 "lose": "kalah", "pay": "membayar", "meet": "bertemu", "include": "termasuk",
 "continue": "melanjutkan", "set": "mengatur", "learn": "belajar", "lead": "memimpin",
 "understand": "mengerti", "watch": "menonton", "follow": "mengikuti", "stop": "berhenti",
 "create": "menciptakan", "speak": "berbicara", "read": "membaca", "allow": "mengizinkan",
 "add": "menambah", "spend": "menghabiskan", "grow": "tumbuh", "open": "membuka",
 "walk": "berjalan", "win": "menang", "offer": "menawarkan", "remember": "mengingat",
 "consider": "mempertimbangkan", "appear": "muncul", "buy": "membeli", "wait": "menunggu",
 "serve": "melayani", "die": "mati", "send": "mengirim", "expect": "mengharapkan",
 "build": "membangun", "stay": "tinggal", "fall": "jatuh", "cut": "memotong",
 "reach": "mencapai", "remain": "tetap", "kill": "membunuh", "raise": "mengangkat",
 "pass": "melewati", "sell": "menjual", "decide": "memutuskan", "return": "kembali",
 "explain": "menjelaskan", "hope": "berharap", "carry": "membawa", "break": "memecah",
 "receive": "menerima", "agree": "setuju", "support": "mendukung", "hate": "membenci",
 "worry": "khawatir", "change": "berubah", "fix": "memperbaiki", "close": "menutup",
 "miss": "merindukan", "catch": "menangkap", "draw": "menggambar", "cook": "memasak",
 "wash": "mencuci", "clean": "membersihkan", "drive": "mengemudi", "fly": "terbang",
 "swim": "berenang", "sing": "bernyanyi", "dance": "menari", "laugh": "tertawa",
 "cry": "menangis", "smile": "tersenyum", "sleep": "tidur", "wake": "bangun",
 "drink": "minum", "eat": "makan", "wear": "memakai", "choose": "memilih",
 "school": "sekolah", "student": "siswa", "teacher": "guru", "class": "kelas",
 "lesson": "pelajaran", "test": "tes", "question": "pertanyaan", "answer": "jawaban",
 "music": "musik", "song": "lagu", "movie": "film", "game": "permainan", "sport": "olahraga",
 "food": "makanan", "bread": "roti", "meat": "daging", "fruit": "buah", "vegetable": "sayur",
 "sugar": "gula", "salt": "garam", "tea": "teh", "coffee": "kopi", "milk": "susu",
 "house": "rumah", "home": "rumah", "door": "pintu", "window": "jendela", "floor": "lantai",
 "roof": "atap", "wall": "dinding", "table": "meja", "chair": "kursi", "bed": "tempat tidur",
 "street": "jalan", "road": "jalan", "bridge": "jembatan", "shop": "toko", "market": "pasar",
 "hospital": "rumah sakit", "doctor": "dokter", "nurse": "perawat", "medicine": "obat",
 "police": "polisi", "soldier": "tentara", "farmer": "petani", "worker": "pekerja",
 "family": "keluarga", "friend": "teman", "neighbor": "tetangga", "guest": "tamu",
 "baby": "bayi", "boy": "anak laki-laki", "girl": "anak perempuan", "husband": "suami",
 "wife": "istri", "son": "anak laki-laki", "daughter": "anak perempuan", "brother": "saudara laki-laki",
 "sister": "saudara perempuan", "uncle": "paman", "aunt": "bibi", "cousin": "sepupu",
 "weather": "cuaca", "rain": "hujan", "snow": "salju", "wind": "angin", "cloud": "awan",
 "storm": "badai", "heat": "panas", "ice": "es", "flower": "bunga", "grass": "rumput",
 "forest": "hutan", "field": "ladang", "island": "pulau", "lake": "danau", "river": "sungai",
 "beach": "pantai", "wave": "ombak", "dust": "debu", "mud": "lumpur", "stone": "batu",
 "metal": "logam", "gold": "emas", "silver": "perak", "iron": "besi", "glass": "kaca",
 "paper": "kertas", "cloth": "kain", "leather": "kulit", "wood": "kayu", "plastic": "plastik",
 "happy": "bahagia", "sad": "sedih", "angry": "marah", "afraid": "takut", "tired": "capek",
 "hungry": "lapar", "thirsty": "haus", "sick": "sakit", "healthy": "sehat", "alive": "hidup",
 "dead": "mati", "busy": "sibuk", "free": "bebas", "ready": "siap", "sure": "yakin",
 "true": "benar", "false": "salah", "right": "benar", "wrong": "salah", "same": "sama",
 "different": "berbeda", "possible": "mungkin", "important": "penting", "necessary": "perlu",
 "difficult": "sulit", "easy": "mudah", "heavy": "berat", "light": "ringan", "thick": "tebal",
 "thin": "tipis", "deep": "dalam", "shallow": "dangkal", "wide": "lebar", "narrow": "sempit",
 "loud": "keras", "quiet": "tenang", "sweet": "manis", "bitter": "pahit", "sour": "asam",
 "spicy": "pedas", "delicious": "enak", "dirty": "kotor", "wet": "basah", "dry": "kering",
 "soft": "lembut", "hard": "keras", "sharp": "tajam", "blunt": "tumpul",
 "today": "hari ini", "tomorrow": "besok", "yesterday": "kemarin", "tonight": "malam ini",
 "soon": "segera", "later": "nanti", "already": "sudah", "still": "masih", "yet": "belum",
 "again": "lagi", "never": "tidak pernah", "always": "selalu", "often": "sering",
 "sometimes": "kadang-kadang", "usually": "biasanya", "suddenly": "tiba-tiba",
 "slowly": "perlahan", "quickly": "dengan cepat", "carefully": "hati-hati",
 "together": "bersama", "alone": "sendirian", "outside": "di luar", "inside": "di dalam",
 "above": "di atas", "below": "di bawah", "between": "di antara", "behind": "di belakang",
 "front": "depan", "middle": "tengah", "corner": "sudut", "edge": "tepi", "end": "akhir",
 "start": "awal", "top": "atas", "bottom": "bawah", "side": "sisi", "piece": "potong",
 "cat": "kucing", "dog": "anjing", "rice": "nasi", "ball": "bola", "football": "sepak bola",
 "egg": "telur", "chicken": "ayam", "water": "air", "stone": "batu", "hat": "topi",
 "shoes": "sepatu", "shirt": "baju", "money": "uang", "price": "harga", "key": "kunci",
 "letter": "surat", "story": "cerita", "dream": "mimpi", "luck": "keberuntungan", "smile": "senyuman",
}

nama = "english"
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
for w, arti in EN.items():
    if nkey(w) in punya:
        continue
    rows.append((w, w, arti, frek.get(nkey(w), 999999)))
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
print("bank english: +%d baris kurasi (total %d)" % (n, len(rows)))
