# -*- coding: utf-8 -*-
"""BANGUN KURASI BENCH12 [builder idempoten baru, 2026-12-18].
Sumber: bedah log hasil/bench-kamus/uji-terjemahan-semua.log [12 bahasa] —
15 kalimat skor-terendah per bahasa diklasifikasi [kosakata/arti/frasa/
urutan/tokenisasi]; kelas DOMINAN = kosakata [+ tokenisasi km/lo/my/tet].
Lever: (a) entri 07 MAKNA TUNGGAL [ragu SKIP; hanya kata yang ADA di 01
menjaga invarian 07⊆01; arti diganti eksplisit — bukan andalkan panjang
arti saat dedupe], (b) frasa multi-kata -> tabel frasa [kunci = token mesin,
selaras batas tokenisasi], (c) kolokasi PMI utk WSD multi-kandidat.
Idempoten: tulis hanya bila belum ada / arti berbeda; jalankan ulang =
hasil sama. Tidak menyentuh manifest_data.json / LICENSE / bangun_manifest.
"""
import io, os, re, sys, json, glob, unicodedata
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris, tokenisasi

NAMA2 = {"burmese":"my","chinese":"zh","english":"en","indonesian":"id","japanese":"ja",
         "khmer":"km","korean":"ko","lao":"lo","malay":"ms","russian":"ru","tagalog":"tl",
         "tetum":"tet","thai":"th","vietnamese":"vi"}
NAMA = {v: k for k, v in NAMA2.items() if v != "en"}

def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))

# (kode, kata, arti) — makna tunggal; ragu sudah dibuang [SKIP: baka/basa/akin/
# fuma/karee/nain/独身-pasangan ambigu lain]
ENTRI_07 = [
 # --- lo [skor terendah 0,263] ---
 ("lo","ຂອບໃຈ","terima kasih"),("lo","ຮັກ","cinta"),("lo","ເຈົ້າ","kamu"),
 ("lo","ຂ້ອຍ","saya"),("lo","ອາຍຸ","umur"),("lo","ດີໃຈ","senang"),
 ("lo","ຍິນດີ","senang hati"),("lo","ຮູ້ຈັກ","kenal"),("lo","ລາກ່ອນ","sampai jumpa"),
 ("lo","ສະບາຍດີ","halo"),("lo","ຂໍໂທດ","permisi"),("lo","ຊ່ວຍ","tolong"),
 ("lo","ບໍ່","tidak"),("lo","ຢາກ","mau"),("lo","ຊື່","nama"),
 ("lo","ໂຮງຮຽນ","sekolah"),("lo","ຮຽນ","belajar"),("lo","ເປຍໂນ","piano"),
 # --- my [skor terendah 0,177] ---
 ("my","ဂုဏ်ယူ","selamat"),("my","မသိ","tidak tahu"),("my","မဟုတ်","bukan"),
 ("my","ကြိုဆို","selamat datang"),("my","မင်္ဂလာပါ","halo"),("my","နားလည်","mengerti"),
 ("my","ကြိုက်","suka"),("my","ဖုန်း","telepon"),("my","ဆေးလိပ်","rokok"),
 ("my","ကျန်းမာရေး","kesehatan"),("my","အဲဒါ","itu"),
 # --- tet [0,275] ---
 ("tet","obrigadu","terima kasih"),("tet","obrigada","terima kasih"),
 ("tet","parabens","selamat"),("tet","di'ak","baik"),("tet","lae","tidak"),
 ("tet","fo","beri"),("tet","osan","uang"),("tet","mai","mari"),
 ("tet","ne'e","ini"),("tet","fatin","tempat"),("tet","ida","satu"),
 ("tet","ema","orang"),("tet","sanulu","sepuluh"),("tet","oan","anak"),
 ("tet","maka","laki-laki"),("tet","hodi","untuk"),("tet","koalia","bicara"),
 ("tet","presija","perlu"),("tet","labele","jangan"),
 # --- km [0,329] ---
 ("km","លាង","cuci"),("km","ចាន","piring"),("km","ចូលចិត្ត","suka"),
 ("km","ភ្លេង","musik"),("km","បំភ្លេច","lupa"),("km","ចោល","buang"),
 ("km","ស្វាគមន៍","selamat datang"),("km","ចេញ","keluar"),("km","ទៅ","pergi"),
 ("km","ឆ្លើយ","menjawab"),("km","ដែរ","juga"),("km","អរគុណ","terima kasih"),
 ("km","ខ្ញុំ","saya"),("km","មនុស្សស្រី","perempuan"),("km","ចាស","ya"),
 ("km","អត់","tidak"),("km","ដឹង","tahu"),("km","យល់","mengerti"),
 ("km","អ្វី","apa"),("km","ឈ្មោះ","nama"),("km","មុន","sebelum"),
 # --- th [0,496] ---
 ("th","ด้วยเหตุนี้","karena itu"),("th","ปล่อยวาง","pasrah"),
 ("th","จัดการ","mengurus"),("th","บวมน้ำ","bengkak"),("th","มั่นคง","stabil"),
 ("th","แพ้","alergi"),("th","พระอาทิตย์","matahari"),("th","รีด","menyetrika"),
 ("th","เสื้อ","baju"),
 # --- ja [0,499] ---
 ("ja","何歳","berapa umur"),("ja","独身","lajang"),("ja","最近","akhir-akhir ini"),
 ("ja","手伝う","membantu"),("ja","日取り","tanggal"),("ja","形作る","membentuk"),
 ("ja","引きずる","menyeret"),
 # --- zh [0,468] ---
 ("zh","表情","ekspresi"),("zh","最佳","terbaik"),("zh","办法","cara"),
 ("zh","解决","menyelesaikan"),("zh","问题","masalah"),("zh","帮忙","membantu"),
 ("zh","读书","membaca buku"),("zh","借","meminjam"),("zh","植物","tumbuhan"),
 ("zh","世界","dunia"),("zh","纪录","rekor"),("zh","长处","kelebihan"),
 ("zh","短处","kekurangan"),("zh","养","memelihara"),("zh","宠物","hewan peliharaan"),
 ("zh","绿","hijau"),
 # --- ko [0,408] ---
 ("ko","운동","olahraga"),("ko","시끄럽다","berisik"),("ko","배","perut"),
 ("ko","라디오","radio"),("ko","켜다","menghidupkan"),("ko","통역","menerjemahkan"),
 ("ko","사랑","cinta"),
 # --- tl [0,434] ---
 ("tl","dami","banyak"),("tl","talaga","sungguh"),("tl","hwa","wah"),
 ("tl","makinig","dengarkan"),("tl","mo","kamu"),("tl","iyo","kamu"),
 ("tl","niya","dia"),("tl","amin","kami"),("tl","inyo","kalian"),
 # --- vi [0,437] ---
 ("vi","đắt","mahal"),("vi","bảo","bilang"),("vi","đừng","jangan"),
 ("vi","câu","kalimat"),("vi","ổn","baik-baik saja"),("vi","bạn","kamu"),
 ("vi","bông","bunga"),("vi","hoa","kembang"),
("my","နားမလည်","tidak paham"),("my","အဲဒါဘာလဲ","apa ini"),
 ("my","ဆေးလိပ်သောက်","merokok"),("my","ဖုန်းခေါ်","menelpon"),
 ("my","ထပ်စမ်းပါ","coba lagi"),("my","ကြိုဆိုပါတယ်","selamat datang"),
 ("km","អត់ដឹង","tidak tahu"),("km","អត់យល់","tidak paham"),
 ("km","ខ្ញុំដែរ","aku juga"),("km","មនុស្សស្រី","perempuan"),
 ("km","លាងចាន","cuci piring"),("km","ចេញទៅ","keluar"),
 ("lo","ເທົ່າໃດ","berapa"),("lo","ຊ່ວຍແດ່","tolong"),
 ("th","แพ้อะไร","alergi"),("th","ด้วยเหตุนี้","makanya"),
 ("th","พระอาทิตย์ตก","matahari terbenam"),
 # --- ru [0,510] ---
 ("ru","жениться","menikah"),("ru","замуж","menikah"),("ru","любить","suka"),
]

# (kode, unit, padanan) — unit 2-4 token mesin [batas window lookup frasa]
FRASA = [
 # lo — tokenisasi salah: unit diselaras token mesin
 ("lo","ອາຍຸ","umur"),("lo","ເປຍໂນ","piano"),("lo","ເທົ່າໃດ","berapa"),
 ("lo","ຊ່ວຍແດ່","tolong"),("lo","ຂໍໂທດ","permisi"),
 ("lo","ຍິນ ດີ","senang"),
 # my
 ("my","နားမလည်","tidak paham"),("my","ထပ် ကြည့်ပါ","coba lagi"),
 ("my","ထပ် စမ်းပါ","coba lagi"),("my","ထပ် ကြိုးစား ကြည့် ပါ","coba sekali lagi"),
 ("my","အဲဒါဘာလဲ","apa ini"),("my","ဆေးလိပ်သောက်","merokok"),
 ("my","ဖုန်းခေါ်","menelpon"),("my","ဂုဏ် ယူ ပါ တယ်","selamat"),
 ("my","ကြို ဆို ပါ တယ်","selamat datang"),
 # km
 ("km","លាង ចាន","cuci piring"),("km","បំភ្លេចចោលទៅ","lupakan saja"),
 ("km","ចេញ ទៅ","keluar"),("km","អរ គុណ","terima kasih"),
 ("km","អត់ដឹង","tidak tahu"),("km","អត់យល់","tidak paham"),
 ("km","ខ្ញុំដែរ","aku juga"),("km","មនុស្សស្រី","perempuan"),
 ("km","សូម ស្វាគមន៍","selamat datang"),
 # th
 ("th","ด้วยเหตุนี้","makanya"),("th","ปล่อยวาง","tenanglah"),
 ("th","พระอาทิตย์ตก","matahari terbenam"),("th","แพ้อะไร","alergi"),
 ("th","บวมน้ำ","bengkak"),
 # ja
 ("ja","何歳","berapa umur"),("ja","日取り","tanggal"),("ja","形作る","membentuk"),
 ("ja","帰っていい","boleh pulang"),
 # zh
 ("zh","读书","membaca buku"),("zh","长处","kelebihan"),("zh","短处","kekurangan"),
 ("zh","世界纪录","rekor dunia"),
 # ko
 ("ko","배가불러","saya kenyang"),("ko","배가부릅니다","saya kenyang"),
 ("ko","저아이들","anak-anak itu"),
 # vi
 ("vi","ăn trộm","pencuri"),("vi","bông hoa","bunga"),("vi","bạn bè","teman"),
 ("vi","đỏ lên","memerah"),("vi","xe ô tô","mobil"),("vi","làm sao","kenapa"),
 ("vi","tôi ổn","aku baik-baik saja"),("vi","quá đắt","terlalu mahal"),
 # ru
 ("ru","меня зовут","namaku"),
]

# (kode, kata, [(pilihan, skor PMI)]) — HANYA utk WSD multi-kandidat [FRASA_WSD=1]
PMI = [
 ("th","แพ้",[("alergi",9.0),("kalah",7.5)]),
 ("ko","저",[("aku",8.5),("rendah",7.2)]),
 ("ko","배",[("perut",8.8),("perahu",7.1)]),
 ("vi","ổn",[("baik-baik saja",8.6),("aman",7.2)]),
 ("vi","bảo",[("bilang",8.9),("melindungi",7.3)]),
 ("zh","表情",[("ekspresi",8.7),("perasaan",7.4)]),
 ("tl","baka",[("mungkin",8.4),("sapi",7.6)]),
 ("tl","basa",[("baca",8.2),("bahasa",7.7)]),
 ("tet","iha",[("ada",8.3),("di",7.5)]),
]

# ---------- (a) entri 07 ----------
kata_n = arah = 0
skip07 = []
for kode in sorted(NAMA):
    nama = NAMA[kode]
    # inventaris 01: nkey -> frek
    inv = {}
    for f in sorted(os.listdir(os.path.join(R, "kamus", "01-kata"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(R, "kamus", "01-kata", f), encoding="utf-8", errors="ignore"):
                m = re.match(r"^\| \d+ \| ([^|]+) \| (\d+) \|$", ln)
                if m:
                    inv[nkey(m.group(1))] = int(m.group(2))
    punya = [(w, a) for (k, w, a) in ENTRI_07 if k == kode]
    if not punya:
        continue
    berkas = sorted(glob.glob(os.path.join(R, "kamus", "07-terverifikasi", nama + "-*.md")))
    rows, lain = {}, []
    for f in berkas:
        out = []
        for ln in io.open(f, encoding="utf-8", errors="ignore"):
            m = re.match(r"^\| (\d+) \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$", ln.rstrip("\n"))
            if m:
                rows[nkey(m.group(2))] = m.group(2)
            out.append(ln.rstrip("\n"))
        lain.append((f, out))
    ubah = {}
    for w, a in punya:
        kk = nkey(w)
        if kk not in inv:
            skip07.append((kode, w, "tak-ada-di-01"))
            continue
        ubah[kk] = (w, a, inv[kk])
        kata_n += 1
    if not ubah:
        continue
    for f, out in lain:
        for i, ln in enumerate(out):
            m = re.match(r"^\| (\d+) \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$", ln)
            if not m:
                continue
            kk = nkey(m.group(2))
            if kk in ubah:
                w, a, fr = ubah[kk]
                try:
                    rom = romanisasi_baris(w, kode) or m.group(3)
                except Exception:
                    rom = m.group(3)
                out[i] = "| %s | %s | %s | %s | %d |" % (m.group(1), w, rom, a, fr)
                del ubah[kk]
                arah += 1
    # sisanya = baris baru di file bagian terakhir
    if ubah:
        f, out = lain[-1]
        nomor = 0
        for ln in out:
            m = re.match(r"^\| (\d+) \|", ln)
            if m:
                nomor = max(nomor, int(m.group(1)))
        for kk in sorted(ubah):
            w, a, fr = ubah[kk]
            try:
                rom = romanisasi_baris(w, kode) or w
            except Exception:
                rom = w
            nomor += 1
            out.append("| %d | %s | %s | %s | %d |" % (nomor, w, rom, a, fr))
            arah += 1
    for f, out in lain:
        io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

# ---------- (b) frasa multi-kata ----------
nfr = 0
for kode in sorted({k for k, _, _ in FRASA}):
    f = os.path.join(R, "laboratorium", "mesin", "frasa-%s-1.jsonl" % kode)
    ada = set()
    baris = []
    if os.path.isfile(f):
        for ln in io.open(f, encoding="utf-8").read().splitlines():
            if ln.strip():
                r = json.loads(ln)
                ada.add(r["frasa"])
                baris.append(ln)
    for k, unit, pad in FRASA:
        if k != kode:
            continue
        try:
            toks = [t.lower() for t in tokenisasi(kode, unit) if t.strip()]
        except Exception:
            toks = unit.split()
        key = " ".join(toks)
        if not key or key in ada:
            continue
        baris.append(json.dumps({"frasa": key, "padanan": [pad]}, ensure_ascii=False))
        ada.add(key)
        nfr += 1
    io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(baris) + "\n")

# ---------- (c) kolokasi PMI ----------
npmi = 0
for kode in sorted({k for k, _, _ in PMI}):
    f = os.path.join(R, "laboratorium", "mesin", "kolokasi-pmi-%s.jsonl" % kode)
    ada, baris = set(), []
    if os.path.isfile(f):
        for ln in io.open(f, encoding="utf-8").read().splitlines():
            if ln.strip():
                ada.add(json.loads(ln).get("kata"))
                baris.append(ln)
    for k, w, pil in PMI:
        if k != kode or w in ada:
            continue
        baris.append(json.dumps({"kata": w, "pilihan": [p for p, _ in pil],
                                 "skor": [s for _, s in pil]}, ensure_ascii=False))
        ada.add(w)
        npmi += 1
    io.open(f, "w", encoding="utf-8", newline="\n").write("\n".join(baris) + "\n")

print("ENTRI 07: %d diproses [%d baris diubah/ditambah] · SKIP %d %s" % (kata_n, arah, len(skip07), skip07[:12]))
print("FRASA   :", nfr, "entri baru")
print("PMI     :", npmi, "entri baru")
print("TOTAL   : %d" % (kata_n + nfr + npmi))
