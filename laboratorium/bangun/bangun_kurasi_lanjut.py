# -*- coding: utf-8 -*-
"""BANGUN KURASI LANJUT — isi arti bank utk bahasa kering [tet/lo/my/km]
dari sumber pengetahuan 'Kurasi Sumber Lain' [bukan verifikasi penutur;
revisi penutur dipersilakan].

Aturan intake yang berlaku: HANYA makna TUNGGAL + yakin tinggi; ambiguitas
= gugur. Romanisasi = output mesin; Frek = peringkat inventaris bila ada,
selain itu sentinel 999999. Baris yang kata-nya sudah di bank DILEWATI
[idempoten]. Setelah jalan: file bank diurut-ulang otomatis."""
import io, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \|")

# (kata, arti tunggal) — kurasi pengetahuan 2026-12-14
KURASI = {
"tetum": [
 ("aman", "ayah"), ("inan", "ibu"), ("anak", "anak"), ("ada", "kakak laki-laki"),
 ("ade", "kakak"), ("o", "kamu"), ("ha'u", "saya"), ("ita", "kita"),
 ("nia", "dia"), ("sira", "mereka"), ("han", "makan"), ("in", "minum"),
 ("loron", "hari"), ("kalan", "malam"), ("fulan", "bulan"), ("tinan", "tahun"),
 ("ai", "kayu"), ("be", "air"), ("foho", "gunung"), ("tasi", "laut"),
 ("rai", "tanah"), ("fatin", "tempu"), ("tempu", "waktu"), ("rain", "negeri"),
 ("ida", "satu"), ("rua", "dua"), ("tolu", "tiga"), ("haat", "empat"),
 ("lima", "lima"), ("nee", "enam"), ("hitu", "tujuh"), ("walu", "delapan"),
 ("sia", "sembilan"), ("sanulu", "sepuluh"), ("diak", "baik"), ("aat", "jahat"),
 ("boot", "besar"), ("ki'ik", "kecil"), ("barak", "banyak"), ("sim", "ya"),
 ("la", "tidak"), ("hetan", "mendapat"), ("fó", "memberi"), ("mai", "datang"),
 ("hili", "pergi"), ("to'o", "sampai"), ("hala", "berjalan"), ("dudu", "duduk"),
 ("tolok", "menolong"), ("hatene", "tahu"), ("hanesan", "pikir"),
 ("haksolok", "senang"), ("husi", "dari"), ("iha", "di"), ("baa", "ke mana"),
],
"lao": [
 ("ຂ້ອຍ", "saya"), ("ເຈົ້າ", "kamu"), ("ລາວ", "dia"), ("ພວກເຮົາ", "kita"),
 ("ກິນ", "makan"), ("ດື່ມ", "minum"), ("ນອນ", "tidur"), ("ຍ່າງ", "berjalan"),
 ("ນັ່ງ", "duduk"), ("ມາ", "datang"), ("ໄປ", "pergi"), ("ເວົ້າ", "berbicara"),
 ("ຟັງ", "mendengar"), ("ເຫັນ", "melihat"), ("ຮູ້", "tahu"), ("ຄິດ", "berpikir"),
 ("ນ້ຳ", "air"), ("ເຂົ້າ", "nasi"), ("ອາຫານ", "makanan"), ("ໝາ", "anjing"),
 ("ແມວ", "kucing"), ("ປາ", "ikan"), ("ນົກ", "burung"), ("ໄມ້", "kayu"),
 ("ໄຟ", "api"), ("ດິນ", "tanah"), ("ພູ", "gunung"), ("ທະເລ", "laut"),
 ("ຕາເວັນ", "matahari"), ("ເດືອນ", "bulan"), ("ດາວ", "bintang"),
 ("ມື້", "hari"), ("ຄືນ", "malam"), ("ປີ", "tahun"), ("ຊົ່ວໂມງ", "jam"),
 ("ເຮືອນ", "rumah"), ("ປະຕູ", "pintu"), ("ຕຽງ", "tempat tidur"),
 ("ເສື້ອ", "baju"), ("ໂສ້ງ", "celana"), ("ໃຫຍ່", "besar"), ("ນ້ອຍ", "kecil"),
 ("ດີ", "baik"), ("ບໍ່ດີ", "jelek"), ("ຮ້ອນ", "panas"), ("ຫນາວ", "dingin"),
 ("ບໍ່", "tidak"), ("ແມ່ນ", "ya"), ("ໜຶ່ງ", "satu"), ("ສອງ", "dua"),
 ("ສາມ", "tiga"), ("ສີ່", "empat"), ("ຫ້າ", "lima"),
],
"burmese": [
 ("ကျွန်တော်", "saya [laki-laki]"), ("ကျွန်မ", "saya [perempuan]"),
 ("မင်း", "kamu"), ("သူ", "dia"), ("ကျွန်တော်တို့", "kami"),
 ("စား", "makan"), ("သောက်", "minum"), ("အိပ်", "tidur"), ("လျှောက်", "berjalan"),
 ("ထိုင်", "duduk"), ("လာ", "datang"), ("သွား", "pergi"), ("ပြော", "berbicara"),
 ("ကြား", "mendengar"), ("မြင်", "melihat"), ("သိ", "tahu"), ("စဉ်းစား", "berpikir"),
 ("ရေ", "air"), ("ထမင်း", "nasi"), ("အစားအစာ", "makanan"),
 ("ခွေး", "anjing"), ("ကြောင်", "kucing"), ("ငါး", "ikan"), ("ကြက်", "ayam"),
 ("မီး", "api"), ("မြေ", "tanah"), ("တောင်", "gunung"), ("ပင်လယ်", "laut"),
 ("နေ", "matahari"), ("လ", "bulan"), ("ကြယ်", "bintang"), ("နေ့", "hari"),
 ("ည", "malam"), ("နှစ်", "tahun"), ("အိမ်", "rumah"), ("တံခါး", "pintu"),
 ("လူ", "orang"), ("ကလေး", "anak"), ("အမေ", "ibu"), ("အဖေ", "ayah"),
 ("ကြီး", "besar"), ("သေး", "kecil"), ("ကောင်း", "baik"), ("ဆိုး", "jelek"),
 ("ပူ", "panas"), ("အေး", "dingin"), ("မ", "tidak"), ("တစ်", "satu"),
 ("နှစ်ခု", "dua"), ("သုံး", "tiga"),
],
"khmer": [
 ("ខ្ញុំ", "saya"), ("អ្នក", "kamu"), ("គេ", "dia"), ("យើង", "kita"),
 ("ស៊ី", "makan"), ("ផឹក", "minum"), ("ដេក", "tidur"), ("ដើរ", "berjalan"),
 ("អង្គុយ", "duduk"), ("មក", "datang"), ("ទៅ", "pergi"), ("និយាយ", "berbicara"),
 ("ឮ", "mendengar"), ("ឃើញ", "melihat"), ("ដឹង", "tahu"), ("គិត", "berpikir"),
 ("ទឹក", "air"), ("បាយ", "nasi"), ("អាហារ", "makanan"), ("ចំណី", "makanan"),
 ("ឆ្កែ", "anjing"), ("ឆ្មា", "kucing"), ("ត្រី", "ikan"), ("សត្វ", "hewan"),
 ("ភ្លើង", "api"), ("ដី", "tanah"), ("ភ្នំ", "gunung"), ("សមុទ្រ", "laut"),
 ("ថ្ងៃ", "matahari"), ("ខែ", "bulan"), ("ផ្កាយ", "bintang"), ("ថ្ងៃ", "hari"),
 ("យប់", "malam"), ("ឆ្នាំ", "tahun"), ("ផ្ទះ", "rumah"), ("ទ្វារ", "pintu"),
 ("មនុស្ស", "orang"), ("កូន", "anak"), ("ម្តាយ", "ibu"), ("ឪពុក", "ayah"),
 ("ធំ", "besar"), ("តូច", "kecil"), ("ល្អ", "baik"), ("អាក្រក់", "jelek"),
 ("ក្តៅ", "panas"), ("ត្រជាក់", "dingin"), ("ទេ", "tidak"), ("បាទ", "ya"),
 ("មួយ", "satu"), ("ពីរ", "dua"), ("បី", "tiga"),
],
}

LATIN = {"tetum"}
for nama, baris in KURASI.items():
    kode = {"tetum": "tet", "lao": "lo", "burmese": "my", "khmer": "km"}[nama]
    # frek dari inventaris [peringkat nyata] bila ada
    frek = {}
    p_inv = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    if os.path.isfile(p_inv):
        for i, ln in enumerate(io.open(p_inv, encoding="utf-8", errors="ignore"), 1):
            if ln.strip():
                w, _, fr = ln.rstrip("\n").rpartition("\t")
                frek[nkey(w)] = int(fr) if fr.isdigit() else 999999
    # kata yang sudah ada di bank
    sudah = set()
    bagian = sorted(f for f in os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))
                    if re.fullmatch(re.escape(nama) + r"-\d+\.md", f))
    for f in bagian:
        for ln in io.open(os.path.join(R, "kamus", "07-terverifikasi", f), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if m:
                sudah.add(nkey(m.group(1)))
    baru = []
    for w, arti in baris:
        if nkey(w) in sudah:
            continue
        rom = w if nama in LATIN else romanisasi_baris(w, kode)
        baru.append((w, rom, arti, frek.get(nkey(w), 999999)))
    if not baru:
        print("%-8s 0 baris baru" % nama, flush=True)
        continue
    # tulis ke bagian TERAKHIR [nanti dirapikan urut oleh rapikan_01]
    tujuan = os.path.join(R, "kamus", "07-terverifikasi", bagian[-1])
    n0 = sum(1 for ln in io.open(tujuan, encoding="utf-8", errors="ignore") if ROW.match(ln))
    with io.open(tujuan, "a", encoding="utf-8", newline="\n") as fh:
        for i, (w, rom, arti, fr) in enumerate(baru, n0 + 1):
            fh.write("| %d | %s | %s | %s | %d |\n" % (i, w, rom, arti, fr))
    print("%-8s +%d baris kurasi [%d dilewati sudah-ada]" % (nama, len(baru), len(baris) - len(baru)), flush=True)
print("SELESAI — jalankan perawatan/rapikan_01.py untuk urut+nomor ulang")
