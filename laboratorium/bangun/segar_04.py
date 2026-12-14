# -*- coding: utf-8 -*-
"""SEGAR 04 utk km/lo/my/tet:
1) label-<lang>.json diperkaya dari pengetahuan [nama pribadi/toponim/merek
   khas budaya — ditandai Kurasi Sumber Lain; revisi penutur dipersilakan]
2) POS tetum diganti gol ASLI dari pengetahuan [bukan sekadar turunan arti]
3) catatan <lang>.md mendapat TABEL MESIN [pronomina · negasi · angka ·
   partikel] — data yang dibaca manusia & mesin, bukan prosa."""
import io, os, re, json

R = "C:/Users/STAR Corps/Documents/frasa"
K4 = os.path.join(R, "kamus", "04-tata-bahasa")
K4M = os.path.join(K4, "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
nkey = lambda w: re.sub(r"\s+", " ", __import__("unicodedata").normalize("NFC", w.strip().lower()))

# ============ 1) LABEL dari pengetahuan ============
LABEL = {
 "tetum": {
   "nama": ["Xanana", "Gusmão", "Ramos", "Horta", "Mari", "Alkatiri", "Belo",
            "Guterres", "Soares", "Da Costa", "Domingos", "Francisco", "João",
            "Maria", "José", "António", "Taur", "Matan", "Felipe"],
   "toponim": ["Díli", "Dili", "Baucau", "Lospalos", "Suai", "Ainaro", "Ermera",
               "Aileu", "Manatuto", "Manufahi", "Oecusse", "Viqueque", "Lautém",
               "Cova Lima", "Atauro", "Ataúro", "Jaco", "Timor-Leste",
               "Timor Lorosa'e", "Dili", "Dare", "Likisá", "Liquiça", "Maliana",
               "Same", "Ainaro", "Ermera", "Baucau"],
   "merek": ["TL", "Timor Telecom", "Viettel", "BNU", "Banco Nacional Ultramarino"],
 },
 "khmer": {
   "nama": ["សៀម", "សុខ", "វណ្ណ", "ចាន់", "ប៊ុន", "រស់", "ស្រី", "ខៀវ", "សំ",
            "ពៅ", "ណាត", "សាន", "សុខា", "ច័ន្ទ", "វិច្ឆិកា", "សុភាព"],
   "toponim": ["ភ្នំពេញ", "សៀមរាប", "បាត់ដំបង", "កំពង់ចាម", "កំពត", "ព្រះសីហនុ",
               "កែប", "ពោធិ៍សាត់", "ស្ទឹងត្រែង", "រតនគីរី", "មណ្ឌលគីរី", "កំពង់ស្ពឺ",
               "តាកែវ", "ព្រៃវែង", "ស្វាយរៀង", "កណ្ដាល", "កំពង់ឆ្នាំង", "ប៉ៃលិន",
               "បន្ទាយមានជ័យ", "ឧត្តរមានជ័យ", "សៀមរាប", "អង្គរ", "ទន្លេមេគង្គ",
               "បឹងទន្លេសាប", "ខេត្ត", "ប្រទេសកម្ពុជា", "កម្ពុជា"],
   "merek": ["សែលកាត", "មិត្តហ្វូន", "ស្មាត", "Wing", "ABA", "CIMB", "Prince"],
 },
 "lao": {
   "nama": ["ສີ", "ຄຳ", "ພອນ", "ວັນ", "ນາງ", "ທອງ", "ລຳ", "ແກ້ວ", "ຈັນ",
            "ບຸນ", "ສົມ", "ໄຊ", "ອິນ", "ພິດ", "ຫຼາຍ"],
   "toponim": ["ວຽງຈັນ", "ຫຼວງພະບາງ", "ຈຳປາສັກ", "ສະຫວັນນະເຂດ", "ໄຊຍະບູລີ",
               "ອຸດົມໄຊ", "ຫົວພັນ", "ຊຽງຂວາງ", "ບໍລິຄຳໄຊ", "ຄຳມ່ວນ",
               "ສາລະວັນ", "ເຊກອງ", "ອັດຕະປື", "ໄຊສົມບູນ", "ນະຄອນຫຼວງວຽງຈັນ",
               "ແມ່ນ້ຳຂອງ", "ທ່າແຫຼ່ງ", "ວັດຊຽງທອງ", "ປະເທດລາວ"],
   "merek": ["ລາວໂທລະຄົມ", "Unitel", "ETL", "Lao Development Bank"],
 },
 "burmese": {
   "nama": ["အောင်ဆန်း", "စုစု", "ကျော်", "မောင်", "ဒေါ်", "ဦး", "သန်း",
            "ဝင်း", "ခင်", "ဇော်", "မြင့်", "နု", "သီရိ", "ကိုကို"],
   "toponim": ["ရန်ကုန်", "နေပြည်တော်", "မန္တလေး", "တောင်ကြီး", "မြစ်ကြီးနား",
               "စစ်တောင်း", "ပုသိမ်", "မကွေး", "မုံရွာ", "ပြည်", "မြိတ်",
               "ကော့သောင်း", "ဟားခါး", "ဒဂုံ", "အင်းလေး", "ပင်လယ်",
               "ဧရာဝတီ", "သံလွင်", "မြန်မာနိုင်ငံ", "ဗမာ"],
   "merek": ["MPT", "Ooredoo", "Mytel", "KBZ", "CB Bank", "AYA"],
 },
}
for nama, d in LABEL.items():
    p = os.path.join(K4, "label-%s.json" % nama)
    try:
        cur = json.load(io.open(p, encoding="utf-8"))
    except Exception:
        cur = {"aturan": {"sumber": "Kurasi Sumber Lain 2026-12-13"}, "nama": [], "toponim": [], "merek": []}
    n = 0
    for kunci in ("nama", "toponim", "merek"):
        lama = set(cur.get(kunci, []))
        for w in d.get(kunci, []):
            if w not in lama:
                lama.add(w)
                n += 1
        cur[kunci] = sorted(lama)
    cur.setdefault("aturan", {})["sumber_tambahan"] = "Kurasi Sumber Lain 2026-12-13 [revisi penutur dipersilakan]"
    io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(cur, ensure_ascii=False, indent=1))
    print("label %-8s +%d [total %d]" % (nama, n, sum(len(cur.get(k, [])) for k in ("nama", "toponim", "merek"))))

# ============ 2) POS tetum asli dari pengetahuan ============
TET_POS = {
 "kata kerja": {"han", "hemi", "toba", "bai", "mai", "hare", "rona", "ko'alia",
                "fo", "simu", "buka", "taka", "hahu", "temi", "haluha", "hasoru",
                "dadi", "sosa", "tehin", "lee", "hakerek", "hanan", "hemu",
                "fota", "fila", "moris", "maten", "nene'e"},
 "kata ganti": {"au", "ita", "nia", "ami", "sira", "hau"},
 "kata benda": {"bee", "ahi", "inan", "aman", "oan", "matan", "liman", "ikan",
                "manu", "asu", "busa", "uma", "eskola", "sasan", "surat",
                "osan", "naran", "rai", "dun", "tempu", "merkadu", "kalan",
                "feto", "mane", "labarik", "tuan"},
 "kata sifat": {"boot", "aat", "foun", "ki'ik", "los", "doben", "laran",
                "hatur", "dook", "diak", "kraik", "tobos", "nabilan"},
 "kata bilangan": {"ida", "ru", "tolu", "haat", "lima", "naran", "hitu",
                   "ualu", "nabilan", "sanulu", "atus", "rihun", "dulun"},
 "kata keterangan": {"agora", "depois", "dulun", "leten", "kotuk", "nada"},
 "kata sambung": {"mas", "ho", "ka"},
}
p_pos = os.path.join(K4M, "pos-tetum-1.jsonl")
rows = []
if os.path.isfile(p_pos):
    for ln in io.open(p_pos, encoding="utf-8", errors="ignore"):
        try:
            rows.append(json.loads(ln))
        except Exception:
            pass
gol_w = {}
for g, katas in TET_POS.items():
    for w in katas:
        gol_w.setdefault(w, g)
n_ubah = 0
for r in rows:
    w = r.get("kata", "")
    if w in gol_w:
        if r.get("golongan") != [gol_w[w]]:
            r["golongan"] = [gol_w[w]]
            r["sumber"] = "Kurasi Sumber Lain 2026-12-13 [gol asli, revisi penutur dipersilakan]"
            n_ubah += 1
io.open(p_pos, "w", encoding="utf-8", newline="\n").write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows))
print("pos tetum: %d gol diperbaiki dari pengetahuan" % n_ubah)

# ============ 3) TABEL MESIN di catatan <lang>.md ============
TABEL = {
 "khmer": ("km", {
   "pronomina": {"saya": "ខ្ញុំ/អញ", "kamu": "អ្នក", "dia": "គាត់/វា", "kita": "យើង",
                 "mereka": "ពួកគេ", "ini": "នេះ", "itu": "នោះ"},
   "negasi": {"tidak": "មិន/អត់", "bukan": "មិនមែន", "belum": "មិនទាន់", "jangan": "កុំ"},
   "partikel": {"penegas": "ហ្នឹង", "tanya": "ទេ/ឬ", "hormat": "បាទ/ចាស"},
   "angka": {"1": "មួយ", "2": "ពីរ", "3": "បី", "4": "បួន", "5": "ប្រាំ",
             "6": "ប្រាំមួយ", "7": "ប្រាំពីរ", "8": "ប្រាំបី", "9": "ប្រាំបួន", "10": "ដប់"},
 }),
 "lao": ("lo", {
   "pronomina": {"saya": "ຂ້ອຍ/ກູ", "kamu": "ເຈົ້າ/ມຶງ", "dia": "ລາວ/ເພິ່ນ",
                 "kita": "ພວກເຮົາ", "mereka": "ພວກເຂົາ", "ini": "ນີ້", "itu": "ນັ້ນ"},
   "negasi": {"tidak": "ບໍ່", "belum": "ຍັງບໍ່", "jangan": "ຢ່າ"},
   "partikel": {"penegas": "ແດ່", "tanya": "ບໍ່/ຈຶ່ງ", "hormat": "ຂ້າພະເຈົ້າ"},
   "angka": {"1": "ໜຶ່ງ", "2": "ສອງ", "3": "ສາມ", "4": "ສີ່", "5": "ຫ້າ",
             "6": "ຫົກ", "7": "ເຈັດ", "8": "ແປດ", "9": "ເກົ້າ", "10": "ສິບ"},
 }),
 "burmese": ("my", {
   "pronomina": {"saya": "ကျွန်တော်/ကျွန်မ", "kamu": "ခင်ဗျာ/မမ",
                 "dia": "သူ/သူမ", "kita": "ကျွန်ုပ်တို့", "mereka": "သူတို့"},
   "negasi": {"tidak": "မ", "bukan": "မဟုတ်", "belum": "မသေး", "jangan": "မလုပ်နဲ့"},
   "partikel": {"penegas": "ပါ", "tanya": "လား/လဲ", "hormat": "ရှင်/ဒေါ်/ဦး"},
   "angka": {"1": "တစ်", "2": "နှစ်", "3": "သုံး", "4": "လေး", "5": "ငါး",
             "6": "ခြောက်", "7": "ခုနစ်", "8": "ရှစ်", "9": "ကိုး", "10": "ဆယ်"},
 }),
 "tetum": ("tet", {
   "pronomina": {"saya": "au/hau", "kamu": "ita/itaboot", "dia": "nia",
                 "kita": "ami/itadori", "mereka": "sira"},
   "negasi": {"tidak": "lae/la", "bukan": "lae", "belum": "la iha", "jangan": "lahada"},
   "partikel": {"fokus": "ida", "kopula": "mak", "tanya": "ka"},
   "angka": {"1": "ida", "2": "ru", "3": "tolu", "4": "haat", "5": "lima",
             "6": "nees", "7": "hitu", "8": "ualu", "9": "nabilan", "10": "sanulu"},
 }),
}
for nama, (kode, tabel) in TABEL.items():
    p = os.path.join(K4, "%s.md" % nama)
    t = io.open(p, encoding="utf-8").read() if os.path.isfile(p) else "# %s\n" % nama
    if "## Tabel mesin" not in t:
        blok = ["", "## Tabel mesin [2026-12-13 · Kurasi Sumber Lain, revisi penutur dipersilakan]", ""]
        for kunci, isi in tabel.items():
            blok.append("**%s**" % kunci)
            blok.append("")
            blok.append("| | | | | | | | | | |")
            # tabel 2 baris: kunci -> padanan
            kunci_list = list(isi.items())
            hdr = "| " + " | ".join(k for k, _ in kunci_list) + " |"
            val = "| " + " | ".join(v for _, v in kunci_list) + " |"
            blok += [hdr, "|---" * len(kunci_list) + "|", val, ""]
        t = t.rstrip("\n") + "\n" + "\n".join(blok) + "\n"
        io.open(p, "w", encoding="utf-8", newline="\n").write(t)
        print("catatan %-8s +tabel mesin [%d kelompok]" % (nama, len(tabel)))
print("SELESAI")
