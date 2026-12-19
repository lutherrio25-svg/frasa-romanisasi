# -*- coding: utf-8 -*-
"""GELOMBANG M — kurasi padanan-kandidat/frasa/kamus-luar bahasa lemah
[th/tl/km/zh/ko] -> 07 [idempoten].

Sumber kandidat: kamus/03-arti-dan-bukti/mesin/padanan-kandidat-*.jsonl
(+ kamus-luar-*.jsonl, frasa-*.jsonl). Disaring dgn penilaian kurator:
arti BENAR + makna tunggal -> tulis ke 07 [format `| № | Kata | Romanisasi | Arti | Frek |`].
RAGU = SKIP [contoh salah: made->belatung].

Idempoten: baris dgn (nkey Kata, Arti) yg sudah ada TIDAK ditulis ulang.
Dipakai: python "laboratorium/bangun/bangun_kurasi_gelombang_m.py" [--kering]
"""
import io, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
KODE2NAMA = {"th": "thai", "tl": "tagalog", "km": "khmer", "zh": "chinese", "ko": "korean"}

ENTRI = [('th', 'กรดซิตริก', 'asam sitrat'), ('th', 'กรดมะนาว', 'asam sitrat'), ('th', 'กรดนิวคลีอิก', 'asam nukleat'), ('th', 'กรดน้ำนม', 'asam laktat'), ('th', 'กรดฟอสฟอริก', 'asam fosfat'), ('th', 'กรดยูริก', 'asam urat'), ('th', 'กรดเกลือ', 'asam klorida'), ('th', 'กรดแล็กติก', 'asam laktat'), ('th', 'กรดไขมัน', 'asam lemak'), ('th', 'กรดไนตริก', 'asam nitrat'), ('th', 'กรดไฮโดรคลอริก', 'asam klorida'), ('th', 'กรดกระเพาะอาหาร', 'asam lambung'), ('th', 'กรรไกรตัดเล็บ', 'gunting kuku'), ('th', 'กระจ่างแจ้ง', 'jelas'), ('th', 'กระจุกดาวลูกไก่', 'kartika'), ('th', 'กระดานข่าว', 'papan pengumuman'), ('th', 'กระดานหมากรุก', 'papan catur'), ('th', 'กระดาษชำระ', 'tisu toilet'), ('th', 'กระดาษทิชชู', 'tisu toilet'), ('th', 'กระดาษหนัง', 'perkamen'), ('th', 'กระดิ่งลม', 'genta angin'), ('th', 'กระดูกต้นขา', 'tulang paha'), ('th', 'กระดูกทั่ง', 'tulang landasan'), ('th', 'กระดูกสะบัก', 'tulang belikat'), ('th', 'กระดูกหัก', 'patah tulang'), ('th', 'กระดูกแข้ง', 'tulang kering'), ('th', 'กระดูกไหปลาร้า', 'tulang selangka'), ('th', 'กระติกน้ำร้อน', 'termos'), ('th', 'กระต่ายป่า', 'terwelu'), ('th', 'กระถางดอกไม้', 'pot bunga'), ('th', 'กระถางต้นไม้', 'pot bunga'), ('th', 'กระทรวงการต่างประเทศ', 'kementerian luar negeri'), ('th', 'กระบะทราย', 'bak pasir'), ('th', 'กระปุกหมู', 'celengan'), ('th', 'กระวานเทศ', 'kapulaga'), ('th', 'กระเจี๊ยบเปรี้ยว', 'rosela'), ('th', 'กระเจี๊ยบแดง', 'rosela'), ('th', 'กระเทียมต้น', 'prei'), ('th', 'กระเป๋าตังค์', 'dompet'), ('th', 'กระเป๋าสตางค์', 'dompet'), ('th', 'กระเป๋าเงิน', 'dompet'), ('th', 'กระเป๋าหิ้ว', 'tas tangan'), ('th', 'กระเป๋าเดินทาง', 'koper'), ('th', 'กระเป๋าเป้สะพายหลัง', 'ransel'), ('th', 'กระเพาะปัสสาวะ', 'kandung kemih'), ('th', 'กระเพาะพัก', 'tembolok'), ('th', 'กระเพาะอาหาร', 'lambung'), ('th', 'กระแตหางขนนก', 'tupai ekor bulu'), ('th', 'กระแป๋ง', 'ember'), ('th', 'กราฟิกส์', 'grafika'), ('th', 'กริยาช่วย', 'kata kerja bantu'), ('th', 'กริยานุเคราะห์', 'kata kerja bantu'), ('th', 'กรีซโบราณ', 'yunani kuno'), ('th', 'กรุงเทพมหานคร', 'bangkok'), ('th', 'กรุงเทพฯ', 'bangkok'), ('th', 'กรุงเฮก', 'den haag'), ('th', 'กฎหมายปกครอง', 'hukum administrasi'), ('th', 'กรณาฏกะ', 'karnataka'), ('th', 'กรวยแห่งความอุดมสมบูรณ์', 'kornukopia'), ('tl', 'abako', 'abakus'), ('tl', 'abaniko', 'kipas'), ('tl', 'abano', 'cerutu'), ('tl', 'abikultura', 'avikultur'), ('tl', 'abkasya', 'abkhazia'), ('tl', 'abo ng bulkan', 'abu vulkanik'), ('tl', 'abogadrong bilang', 'bilangan avogadro'), ('tl', 'abokado', 'alpukat'), ('tl', 'abot-tanaw', 'cakrawala'), ('tl', 'abseso', 'abses'), ('tl', 'abu dhabi', 'abu dhabi'), ('tl', 'abuhan', 'asbak'), ('tl', 'abwela', 'nenek'), ('tl', 'abwelo', 'kakek'), ('tl', 'abyasyon', 'penerbangan'), ('tl', 'accra', 'accra'), ('tl', 'adan at eba', 'adam dan hawa'), ('tl', 'adbertisment', 'iklan'), ('tl', 'adbiyento', 'adven'), ('tl', 'adopsiyon', 'adopsi'), ('tl', 'adrenalina', 'adrenalin'), ('tl', 'aerograma', 'aerogram'), ('tl', 'afrikaans', 'afrikans'), ('tl', 'agalya', 'insang'), ('tl', 'agapay', 'paralel'), ('tl', 'agata', 'akik'), ('tl', 'agaw-lihi', 'kontrasepsi'), ('tl', 'agaw-pansin', 'mencolok'), ('tl', 'agbarugan', 'arsitektur'), ('tl', 'agham panlipunan', 'ilmu sosial'), ('tl', 'agham panpanuos', 'ilmu komputer'), ('tl', 'agham-wika', 'linguistik'), ('tl', 'aghamlipunan', 'ilmu sosial'), ('tl', 'aghimuan', 'teknologi'), ('tl', 'aghimuin', 'teknis'), ('tl', 'agimatan', 'ekonomi'), ('tl', 'aglipunan', 'ilmu sosial'), ('tl', 'agnas', 'dekomposisi'), ('tl', 'agnos', 'relikui'), ('tl', 'agronomiya', 'agronomi'), ('tl', 'agsikapan', 'perekayasaan'), ('tl', 'aguhon', 'jangka'), ('tl', 'aguy', 'aduh'), ('tl', 'agwa destilada', 'air suling'), ('tl', 'agwa-bendita', 'air suci'), ('tl', 'agwaras', 'terpentin'), ('tl', 'ahedres', 'catur'), ('tl', 'ahedresan', 'papan catur'), ('tl', 'ahensya ng paglalakbay', 'biro perjalanan'), ('tl', 'ahente ng seguro', 'agen asuransi'), ('tl', 'akasya', 'akasia'), ('tl', 'akdang-buhay', 'novel'), ('tl', 'akdang-guro', 'mahakarya'), ('tl', 'aklasan', 'mogok'), ('tl', 'aklat ng mga hukom', 'kitab hakim-hakim'), ('tl', 'aklat ni mormon', 'kitab mormon'), ('tl', 'aklat-aralin', 'buku pelajaran'), ('tl', 'aklat-pampaaralan', 'buku pelajaran'), ('tl', 'akolito', 'akolit'), ('tl', 'akorde', 'akor'), ('tl', 'akordeyon', 'akordeon'), ('tl', 'agridulse', 'pahit manis'), ('km', 'មីនា', 'maret'), ('km', 'មិថុនា', 'juni'), ('km', 'លាវ', 'laos'), ('km', 'ភក់', 'lumpur'), ('km', 'ស្វាគមន៍', 'menyambut'), ('km', 'ទទួល', 'menerima'), ('km', 'ដាវ', 'pedang'), ('km', 'ផ្សិត', 'jamur'), ('km', 'ជីវិត', 'hidup'), ('km', 'និយមន័យ', 'definisi'), ('km', 'ចម្រៀង', 'lagu'), ('km', 'ព័ត៌មាន', 'berita'), ('km', 'ក្រពើ', 'buaya'), ('km', 'វាសនា', 'nasib'), ('km', 'វៀតណាម', 'vietnam'), ('km', 'ខេត្ត', 'propinsi'), ('km', 'អាស៊ីអាគ្នេយ៍', 'asia tenggara'), ('km', 'ភ្លែត', 'segera'), ('km', 'អូស្ត្រាលី', 'australia'), ('km', 'ការកំណត់', 'determinasi'), ('km', 'ឧស្ម័ន', 'gas'), ('km', 'ឧបទ្វីប', 'semenanjung'), ('km', 'ច្បាប់', 'hukum'), ('km', 'ឦសាន', 'timur laut'), ('km', 'សម្បត្តិ', 'kekayaan'), ('km', 'គ្រឿង', 'perangkat'), ('km', 'ស្រីញី', 'gundik'), ('km', 'ប្រហែល', 'barangkali'), ('km', 'កម្ពុជា', 'kamboja'), ('km', 'អក្សរ', 'huruf'), ('km', 'កូរ៉េ', 'korea'), ('km', 'អ៊ីតាលី', 'itali'), ('km', 'រុស្ស៊ី', 'rusia'), ('km', 'ក្រុង', 'kota'), ('km', 'សៀម', 'thailand'), ('km', 'ប្រាសាទ', 'candi'), ('km', 'ក្ដាម', 'kepiting'), ('km', 'គ្នា', 'kawan'), ('km', 'ស្មើ', 'sama'), ('km', 'ពាក្យ', 'kata'), ('km', 'អាកាស', 'langit'), ('km', 'ទិន្នន័យ', 'data'), ('zh', 'автобус', 'bus'), ('zh', 'амбар', 'gudang'), ('zh', 'базар', 'pasar'), ('zh', 'байүә', 'agustus'), ('zh', 'банфонзы', 'penjara'), ('zh', 'банхэдо', 'semenanjung'), ('zh', 'банҗядо', 'semenanjung'), ('zh', 'баҗё', 'pisang'), ('zh', 'бе', 'penyu'), ('zh', 'бегэ', 'penyu'), ('zh', 'бемар', 'penyakit'), ('zh', 'бензин', 'bensin'), ('zh', 'бизы', 'hidung'), ('zh', 'билүн', 'misalnya'), ('zh', 'бими', 'rahasia'), ('zh', 'бин', 'penyakit'), ('zh', 'бинйүан', 'rumah sakit'), ('zh', 'бинщён', 'kulkas'), ('zh', 'бинҗи', 'penyakit'), ('zh', 'бинҗилин', 'es krim'), ('zh', 'бисэ', 'persaingan'), ('zh', 'бишыкэкә', 'bishkek'), ('zh', 'богў', 'jagung'), ('zh', 'борми', 'jagung'), ('zh', 'бу', 'tidak'), ('zh', 'буфын', 'bagian'), ('zh', 'быйбо', 'ransel'), ('zh', 'быйми', 'beras'), ('zh', 'быйфон', 'utara'), ('zh', 'бынлу', 'dahi'), ('zh', 'бэ', 'bendungan'), ('zh', 'бэпинҗир', 'kalkun'), ('zh', 'бэшанҗир', 'kalkun'), ('zh', 'бә', 'tipis'), ('zh', 'бәвугуан', 'museum'), ('zh', 'бәли', 'kaca'), ('zh', 'бәлуә', 'nanas'), ('zh', 'ва', 'bayi'), ('zh', 'вава', 'bayi'), ('zh', 'ванванзы', 'cangkir'), ('zh', 'ванвар', 'cangkir'), ('zh', 'ванйир', 'mainan'), ('zh', 'ванщи', 'malam'), ('zh', 'видо', 'bau'), ('zh', 'виса', 'mengapa'), ('zh', 'вичүнзы', 'celemek'), ('zh', 'вондё', 'lupa'), ('zh', 'ву', 'lima'), ('zh', 'вуйүә', 'mei'), ('zh', 'вурус', 'rusia'), ('zh', 'ба', 'delapan'), ('zh', 'бонзы', 'sayap'), ('zh', 'бонцу', 'bantuan'), ('zh', 'адан', 'adam'), ('zh', 'аети', 'ayat'), ('zh', 'азия', 'asia'), ('zh', 'анла', 'allah'), ('zh', 'анлахў', 'allah'), ('zh', 'араб', 'arab'), ('zh', 'арабжын', 'bahasa arab'), ('zh', 'асмон', 'langit'), ('zh', 'ахун', 'imam'), ('zh', 'cычуан', 'sichuan'), ('zh', 'xыйлунҗён', 'heilongjiang'), ('zh', 'xынан', 'henan'), ('zh', 'xәбый', 'hebei'), ('zh', 'hыймынгў', 'mongolia dalam'), ('ko', '소쩍새', 'burung hantu'), ('ko', '물어뜯다', 'menggigit'), ('ko', '참빗', 'sisir'), ('ko', '무산쇠족제비', 'cerpelai'), ('ko', '반달가슴곰', 'beruang hitam'), ('ko', '불곰', 'beruang cokelat'), ('ko', '큰바다사자', 'singa laut'), ('ko', '바다사자', 'singa laut'), ('ko', '점박이물범', 'anjing laut'), ('ko', '띠무늬물범', 'anjing laut'), ('ko', '고리무늬물범', 'anjing laut'), ('ko', '잔점박이물범', 'anjing laut'), ('ko', '북방긴수염고래', 'ikan paus'), ('ko', '귀신고래', 'ikan paus'), ('ko', '혹등고래', 'ikan paus'), ('ko', '참고래', 'ikan paus'), ('ko', '브라이드고래', 'ikan paus'), ('ko', '보리고래', 'ikan paus'), ('ko', '밍크고래', 'ikan paus'), ('ko', '하늘다람쥐', 'tupai terbang'), ('ko', '흰고래', 'ikan paus beluga'), ('ko', '짧은부리참돌고래', 'lumba-lumba'), ('ko', '큰머리돌고래', 'lumba-lumba'), ('ko', '낫돌고래', 'lumba-lumba'), ('ko', '멧토끼', 'kelinci'), ('ko', '북방토끼', 'kelinci'), ('ko', '숲들쥐', 'tikus padang'), ('ko', '큰귀박쥐', 'kelelawar'), ('ko', '머루', 'anggur'), ('ko', '발갛다', 'merah'), ('ko', '인후', 'tenggorokan'), ('ko', '조선글', 'abjad korea'), ('ko', '후천성면역결핍증', 'aids'), ('ko', '토착어', 'bahasa daerah'), ('ko', '압하스어', 'bahasa abkhaz'), ('ko', '토오쿄', 'tokyo'), ('ko', '염소 수염', 'janggut'), ('ko', '잉걸', 'bara api')]


def nkey(w):
    w = w.replace("\u200b", "").strip().lower()
    w = unicodedata.normalize("NFKD", w)
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def frek_inv(nama, kata):
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    try:
        for ln in io.open(p, encoding="utf-8"):
            if "\t" in ln:
                w, fr = ln.rstrip("\n").rsplit("\t", 1)
                if nkey(w) == nkey(kata) and fr.isdigit():
                    return int(fr)
    except Exception:
        pass
    return 999999


per_bahasa = {}
n_baru = n_lewati = 0
for kode, kata, arti in ENTRI:
    nama = KODE2NAMA[kode]
    d07 = os.path.join(R, "kamus", "07-terverifikasi")
    bagian = sorted(f for f in os.listdir(d07)
                    if re.fullmatch(re.escape(nama) + r"-\d+\.md", f))
    if not bagian:
        raise SystemExit("07 bagian tak ada utk %s" % nama)
    ada = set()
    for f in bagian:
        for ln in io.open(os.path.join(d07, f), encoding="utf-8"):
            m = ROW07.match(ln.rstrip("\n"))
            if m:
                ada.add((nkey(m.group(1)), m.group(3).strip()))
    if (nkey(kata), arti) in ada:
        n_lewati += 1
        continue
    rom_out = romanisasi_baris(kata, kode) or ""
    frek = frek_inv(nama, kata)
    baris = "| %d | %s | %s | %s | %d |" % (
        max([int(l.split("|")[1]) for f in bagian
             for l in io.open(os.path.join(d07, f), encoding="utf-8")
             if ROW07.match(l.rstrip("\n"))] or [0]) + 1,
        kata, rom_out, arti, frek)
    if not KERING:
        with io.open(os.path.join(d07, bagian[-1]), "a", encoding="utf-8", newline="\n") as fh:
            fh.write(baris + "\n")
    print("+ 07 %s: %s" % (nama, baris))
    per_bahasa[nama] = per_bahasa.get(nama, 0) + 1
    n_baru += 1

print("gelombang M: 07 +%d baris [%d lewat sudah ada]%s"
      % (n_baru, n_lewati, " · KERING" if KERING else ""))
print("per bahasa:", per_bahasa)
