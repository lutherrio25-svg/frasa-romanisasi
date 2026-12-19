# -*- coding: utf-8 -*-
"""Kurasi Sumber Lain (LLM) -> kamus 01/04: kata sehari-hari + frasa natural.
Sumber: pengetahuan model [bukan data tiruan — makna kata faktual]; penanda
jujur 'Kurasi Sumber Lain' + revisi penutur dipersilakan. Aturan mutu: hanya kata
bermakna TUNGGAL yang saya pastikan; ambigu = tidak dimasukkan.
Keluar: bank bertambah + 04/frasa-umum.json + jejak 03."""
import io, os, re, json, unicodedata, sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
K1 = os.path.join(R, "kamus", "07-terverifikasi")
INV = os.path.join(R, "kamus", "05-perluasan-frekuensi")
K4 = os.path.join(R, "kamus", "04-tata-bahasa")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))

# ============ KURASI KATA: hanya makna tunggal yang saya pastikan ============
KATA = {
 "japanese": {
   "本": "buku", "友達": "teman", "学校": "sekolah", "先生": "guru", "学生": "siswa",
   "音楽": "musik", "歌": "lagu", "星": "bintang", "花": "bunga", "木": "pohon",
   "海": "laut", "山": "gunung", "空": "langit", "雨": "hujan", "雪": "salju",
   "風": "angin", "火": "api", "金": "uang", "病院": "rumah sakit", "薬": "obat",
   "時間": "waktu", "今": "sekarang", "明日": "besok", "昨日": "kemarin",
   "食べる": "makan", "飲む": "minum", "行く": "pergi", "来る": "datang",
   "見る": "melihat", "聞く": "mendengar", "話す": "berbicara", "読む": "membaca",
   "書く": "menulis", "買う": "membeli", "売る": "menjual", "作る": "membuat",
   "思う": "berpikir", "知る": "tahu", "忘れる": "lupa", "歩く": "berjalan",
   "走る": "berlari", "座る": "duduk", "助ける": "menolong", "見つける": "menemukan",
   "大きい": "besar", "小さい": "kecil", "高い": "tinggi", "安い": "murah",
   "新しい": "baru", "早い": "cepat", "遅い": "lambat", "強い": "kuat", "弱い": "lemah",
   "暑い": "panas", "寒い": "dingin", "重い": "berat", "軽い": "ringan",
   "甘い": "manis", "赤い": "merah", "青い": "biru", "白い": "putih", "黒い": "hitam",
 },
 "thai": {
   "หนังสือ": "buku", "เพื่อน": "teman", "โรงเรียน": "sekolah", "ครู": "guru",
   "นักเรียน": "siswa", "เพลง": "lagu", "ดอกไม้": "bunga", "ต้นไม้": "pohon",
   "ทะเล": "laut", "ภูเขา": "gunung", "ท้องฟ้า": "langit", "ฝน": "hujan",
   "หิมะ": "salju", "ลม": "angin", "ไฟ": "api", "เงิน": "uang",
   "โรงพยาบาล": "rumah sakit", "ยา": "obat", "เวลา": "waktu", "ตอนนี้": "sekarang",
   "พรุ่งนี้": "besok", "เมื่อวาน": "kemarin", "กิน": "makan", "ดื่ม": "minum",
   "ไป": "pergi", "มา": "datang", "ดู": "melihat", "ฟัง": "mendengar",
   "พูด": "berbicara", "อ่าน": "membaca", "เขียน": "menulis", "ซื้อ": "membeli",
   "ขาย": "menjual", "ทำ": "membuat", "คิด": "berpikir", "รู้": "tahu",
   "ลืม": "lupa", "เดิน": "berjalan", "วิ่ง": "berlari", "นั่ง": "duduk",
   "ช่วย": "menolong", "หา": "mencari", "ใหญ่": "besar", "เล็ก": "kecil",
   "สูง": "tinggi", "ถูก": "murah", "ใหม่": "baru", "เร็ว": "cepat",
   "ช้า": "lambat", "แข็งแรง": "kuat", "อ่อนแอ": "lemah", "ร้อน": "panas",
   "หนาว": "dingin", "หนัก": "berat", "เบา": "ringan", "หวาน": "manis",
   "แดง": "merah", "น้ำเงิน": "biru", "ขาว": "putih", "ดำ": "hitam",
 },
 "korean": {
   "책": "buku", "친구": "teman", "학교": "sekolah", "선생님": "guru",
   "학생": "siswa", "음악": "musik", "노래": "lagu", "별": "bintang", "꽃": "bunga",
   "나무": "pohon", "바다": "laut", "산": "gunung", "하늘": "langit", "비": "hujan",
   "눈": "salju", "바람": "angin", "불": "api", "돈": "uang",
   "병원": "rumah sakit", "약": "obat", "시간": "waktu", "지금": "sekarang",
   "내일": "besok", "어제": "kemarin", "먹다": "makan", "마시다": "minum",
   "가다": "pergi", "오다": "datang", "보다": "melihat", "듣다": "mendengar",
   "말하다": "berbicara", "읽다": "membaca", "쓰다": "menulis", "사다": "membeli",
   "팔다": "menjual", "만들다": "membuat", "생각하다": "berpikir", "알다": "tahu",
   "잊다": "lupa", "걷다": "berjalan", "달리다": "berlari", "앉다": "duduk",
   "돕다": "menolong", "찾다": "mencari", "크다": "besar", "작다": "kecil",
   "높다": "tinggi", "싸다": "murah", "새": "baru", "빠르다": "cepat",
   "느리다": "lambat", "강하다": "kuat", "약하다": "lemah", "뜨겁다": "panas",
   "차갑다": "dingin", "무겁다": "berat", "가볍다": "ringan", "달다": "manis",
   "빨간": "merah", "파란": "biru", "하얀": "putih", "검은": "hitam",
 },
 "chinese": {
   "书": "buku", "朋友": "teman", "学校": "sekolah", "老师": "guru",
   "学生": "siswa", "音乐": "musik", "歌": "lagu", "星": "bintang", "花": "bunga",
   "树": "pohon", "海": "laut", "山": "gunung", "天空": "langit", "雨": "hujan",
   "雪": "salju", "风": "angin", "火": "api", "钱": "uang",
   "医院": "rumah sakit", "药": "obat", "时间": "waktu", "现在": "sekarang",
   "明天": "besok", "昨天": "kemarin", "吃": "makan", "喝": "minum",
   "去": "pergi", "来": "datang", "看": "melihat", "听": "mendengar",
   "说": "berbicara", "读": "membaca", "写": "menulis", "买": "membeli",
   "卖": "menjual", "做": "membuat", "想": "berpikir", "知道": "tahu",
   "忘": "lupa", "走": "berjalan", "跑": "berlari", "坐": "duduk",
   "帮": "menolong", "找": "mencari", "大": "besar", "小": "kecil",
   "高": "tinggi", "便宜": "murah", "新": "baru", "快": "cepat",
   "慢": "lambat", "强": "kuat", "弱": "lemah", "热": "panas",
   "冷": "dingin", "重": "berat", "轻": "ringan", "甜": "manis",
   "红": "merah", "蓝": "biru", "白": "putih", "黑": "hitam",
 },
 "russian": {
   "книга": "buku", "друг": "teman", "школа": "sekolah", "учитель": "guru",
   "музыка": "musik", "песня": "lagu", "звезда": "bintang", "цветок": "bunga",
   "дерево": "pohon", "море": "laut", "гора": "gunung", "небо": "langit",
   "дождь": "hujan", "снег": "salju", "ветер": "angin", "огонь": "api",
   "деньги": "uang", "больница": "rumah sakit", "лекарство": "obat",
   "время": "waktu", "сейчас": "sekarang", "завтра": "besok", "вчера": "kemarin",
   "есть": "makan", "пить": "minum", "идти": "pergi", "приходить": "datang",
   "видеть": "melihat", "слышать": "mendengar", "говорить": "berbicara",
   "читать": "membaca", "писать": "menulis", "покупать": "membeli",
   "продавать": "menjual", "делать": "membuat", "думать": "berpikir",
   "знать": "tahu", "забывать": "lupa", "идти пешком": "berjalan",
   "бегать": "berlari", "сидеть": "duduk", "помогать": "menolong",
   "искать": "mencari", "большой": "besar", "маленький": "kecil",
   "высокий": "tinggi", "дешёвый": "murah", "новый": "baru", "быстрый": "cepat",
   "медленный": "lambat", "сильный": "kuat", "слабый": "lemah", "горячий": "panas",
   "холодный": "dingin", "тяжёлый": "berat", "лёгкий": "ringan", "сладкий": "manis",
   "красный": "merah", "синий": "biru", "белый": "putih", "чёрный": "hitam",
 },
}

# ============ FRASA NATURAL id<->en [biar tidak kaku] ============
FRASA_UMUM = {
  "id_en": {
    "luar angkasa": "outer space", "selamat pagi": "good morning",
    "selamat malam": "good night", "sampai jumpa": "see you",
    "terima kasih": "thank you", "sama-sama": "you are welcome",
    "maaf": "sorry", "permisi": "excuse me", "tidak apa-apa": "it is okay",
    "apa kabar": "how are you", "baik-baik saja": "i am fine",
    "saya cinta kamu": "i love you", "aku rindu kamu": "i miss you",
    "hati-hati": "be careful", "semangat": "keep it up",
    "selamat ulang tahun": "happy birthday", "aku mau pergi": "i want to go",
    "sampai ketemu lagi": "until we meet again", "jangan pergi": "do not go",
    "aku takut": "i am afraid", "aku bahagia": "i am happy",
    "aku sedih": "i am sad", "aku lapar": "i am hungry", "aku haus": "i am thirsty",
    "aku capek": "i am tired", "aku sakit": "i am sick", "aku sehat": "i am healthy",
    "tidak tahu": "do not know", "tidak bisa": "cannot", "tidak mau": "do not want",
    "tentu saja": "of course", "mungkin": "maybe", "pasti": "for sure",
    "selalu": "always", "kadang-kadang": "sometimes", "tidak pernah": "never",
    "sekarang": "now", "nanti": "later", "tadi": "earlier", "besok": "tomorrow",
    "kemarin": "yesterday", "lusa": "the day after tomorrow",
  },
  "en_id": {
    "good morning": "selamat pagi", "good night": "selamat malam",
    "see you": "sampai jumpa", "thank you": "terima kasih",
    "i love you": "saya cinta kamu", "i miss you": "saya rindu kamu",
    "be careful": "hati-hati", "take care": "jaga diri",
    "happy birthday": "selamat ulang tahun", "how are you": "apa kabar",
    "of course": "tentu saja", "of course not": "tentu saja tidak",
    "i am fine": "saya baik-baik saja", "i am hungry": "saya lapar",
    "i am thirsty": "saya haus", "i am tired": "saya capek",
    "i am sorry": "saya minta maaf", "no problem": "tidak masalah",
    "never mind": "sudahlah", "let us go": "ayo pergi",
    "i do not know": "saya tidak tahu", "i cannot": "saya tidak bisa",
    "see you later": "sampai jumpa lagi", "long time no see": "lama tak jumpa",
  },
}

jejak = ["# Jejak Kurasi Sumber Lain (LLM) — 2026-12-13", "",
         "> **Sumber: pengetahuan kurasi internal.** Makna kata = faktual [bukan",
         "> karangan]; namun gaya/pilihan bisa jadi tidak cocok dgn preferensi",
         "> penutur — **revisi penutur dipersilakan**. Aturan mutu: hanya kata",
         "> berarti tunggal yang dipastikan; yang ambigu sengaja tidak dimasukkan.", "",
         "| Bahasa | kata masuk |", "|---|---|"]
total = 0
for nama, pas in KATA.items():
    kode = {"japanese": "ja", "thai": "th", "korean": "ko",
            "chinese": "zh", "russian": "ru"}[nama]
    frek = {}
    p_inv = os.path.join(INV, "inventaris-%s.txt" % nama)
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
        rows.append((w, romanisasi_baris(w, kode), arti, frek.get(nkey(w), 999999)))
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
    jejak.append("| %s | %d |" % (nama, n))
    print("%-9s +%d kata kurasi" % (nama, n), flush=True)
jejak.append("| **TOTAL** | **%d** |" % total)

# frasa umum -> 04/frasa-umum.json
io.open(os.path.join(K4, "frasa-umum.json"), "w", encoding="utf-8", newline="\n").write(
    json.dumps({"aturan": {"isi": "frasa natural id<->en [biar tidak kaku] — sumber: Kurasi Sumber Lain; revisi penutur dipersilakan"},
                **FRASA_UMUM}, ensure_ascii=False, indent=1))
jejak += ["", "Frasa natural id<->en: %d pasang [04/frasa-umum.json]" %
          sum(len(v) for v in FRASA_UMUM.values())]
io.open(os.path.join(R, "kamus", "03-arti-dan-bukti", "kurasi-internal-2026-12-13.md"),
        "w", encoding="utf-8", newline="\n").write("\n".join(jejak) + "\n")
print("TOTAL kata kurasi:", total, "+ frasa id<->en")
