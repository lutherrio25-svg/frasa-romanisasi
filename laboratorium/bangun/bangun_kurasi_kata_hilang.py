# -*- coding: utf-8 -*-
"""KURASI KATA HILANG 2026-12-16 -> 07-terverifikasi [idempoten].

Mengisi KATA HILANG SEJATI dari hasil/bench-kamus/kata-hilang-2026-12-16.tsv
(109 kata unik: ko 46 · zh 31 · ja 15 · ms 8 · th 6 · tl 2 · ru 1) dengan arti
BENAR & TUNGGAL dari pengetahuan kurator. ATURAN: ragu = jangan masuk
[6 token fragmen label-shield / karakter transliterasi sengaja dilewati:
クー ナルド ラー ロ (robekan クーラー/ロナルド), 亲大, 萨 — lihat rekap skip].

Aturan lama TETAP: Arti = makna tunggal (tanpa `;`) · rom = romanisasi_baris ·
frek = inventaris 05 (999999 bila tak berfrekensi) · nkey sudah ada di 07 ->
dilewati · nomor lanjut dari baris terakhir file tujuan · cap 49.999 baris/file.

Keluar: baris `| № | Kata | Romanisasi | Arti | Frek |` ke
kamus/07-terverifikasi/<nama>-<bagian>.md · rekap +N & skip ke stdout.
Dipakai: python "laboratorium/bangun/bangun_kurasi_kata_hilang.py" [--kering]
"""
import io, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
CAP = 49999
KODE2NAMA = {"ja": "japanese", "ko": "korean", "ms": "malay", "ru": "russian",
             "th": "thai", "tl": "tagalog", "zh": "chinese"}
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

# (kata, kode, arti) — urut seperti TSV sumber; arti tunggal & benar
ENTRI = [
    # ---- ms [8] ----
    ("dikatakannya", "ms", "katanya"),
    ("hincut", "ms", "pincang"),
    ("kepadanya", "ms", "padanya"),
    ("petah", "ms", "fasih"),
    ("terhincut", "ms", "pincang"),
    ("terjadi", "ms", "berlaku"),
    ("menentukan", "ms", "menetapkan"),
    ("ronald", "ms", "ronald"),
    # ---- ko [46] ----
    ("다", "ko", "semua"),
    ("거예요", "ko", "adalah"),
    ("상들의", "ko", "milik para raja"),
    ("있으면", "ko", "jika ada"),
    ("타마젝", "ko", "tamazight"),
    ("가죽으로", "ko", "dengan kulit"),
    ("같", "ko", "sama"),
    ("걷고", "ko", "berjalan dan"),
    ("날짜를", "ko", "tanggal"),
    ("다닌다", "ko", "berpergian"),
    ("드시", "ko", "makan"),
    ("라", "ko", "kata"),
    ("라는", "ko", "yang bernama"),
    ("래할래", "ko", "mau"),
    ("력해", "ko", "riwayat"),
    ("만들어져서", "ko", "menjadi sehingga"),
    ("많", "ko", "banyak"),
    ("말하였다", "ko", "berkata"),
    ("면서", "ko", "sementara"),
    ("못합니다", "ko", "tidak bisa"),
    ("못해", "ko", "tidak bisa"),
    ("못해요", "ko", "tidak bisa"),
    ("밀쳐질", "ko", "akan terserempet"),
    ("받아야", "ko", "harus menerima"),
    ("밧", "ko", "tali"),
    ("부종", "ko", "pembengkakan"),
    ("블", "ko", "biru"),
    ("사라졌다", "ko", "menghilang"),
    ("사람들에게", "ko", "kepada orang-orang"),
    ("사를", "ko", "kehidupan"),
    ("생활에", "ko", "dalam kehidupan"),
    ("셔", "ko", "pergi"),
    ("아", "ko", "anak"),
    ("않", "ko", "tidak"),
    ("알았습니다", "ko", "mengetahui"),
    ("외롭다면", "ko", "jika kesepian"),
    ("있었어요", "ko", "ada"),
    ("잡으려고", "ko", "untuk menangkap"),
    ("절뚝거리며", "ko", "sambil pincang"),
    ("치료를", "ko", "pengobatan"),
    ("칼을", "ko", "pisau"),
    ("통역해", "ko", "menerjemahkan"),
    ("튼튼하다", "ko", "kuat"),
    ("하시나요", "ko", "melakukan"),
    ("합니까", "ko", "melakukan"),
    ("휘두르지", "ko", "mengayunkan"),
    # ---- ja [15] (6 fragmen dilewati) ----
    ("lgbtq", "ja", "lgbtq"),
    ("むくみ", "ja", "bengkak"),
    ("会える", "ja", "bisa bertemu"),
    ("夢見", "ja", "mimpi"),
    ("失くし", "ja", "kehilangan"),
    ("室", "ja", "ruangan"),
    ("寝よう", "ja", "akan tidur"),
    ("引きずっ", "ja", "menyeret"),
    ("振り回さ", "ja", "mengayun-ayunkan"),
    ("訳し", "ja", "menerjemahkan"),
    ("る", "ja", "berbuat"),
    # ---- ms sudah di atas; th [6] ----
    ("10", "th", "sepuluh"),
    ("2", "th", "dua"),
    ("นอนไม่หลับ", "th", "sulit tidur"),
    ("สังเกตว่า", "th", "mengamati bahwa"),
    ("แลนด์", "th", "tanah"),
    ("้", "th", "tanda nada"),
    # ---- tl [2] ----
    ("lumalakad", "tl", "berjalan"),
    ("nagbilin", "tl", "memerintah"),
    # ---- ru [1] ----
    ("девяностые", "ru", "sembilan puluhan"),
    # ---- zh [31] (2 fragmen dilewati) ----
    ("八个", "zh", "delapan"),
    ("學", "zh", "belajar"),
    ("这本", "zh", "ini penunjuk buku"),
    ("3", "zh", "tiga"),
    ("俺", "zh", "aku"),
    ("借", "zh", "meminjam"),
    ("半价", "zh", "setengah harga"),
    ("只用", "zh", "hanya perlu"),
    ("品", "zh", "barang"),
    ("嘞", "zh", "partikel"),
    ("多亏", "zh", "berkat"),
    ("女", "zh", "wanita"),
    ("妳", "zh", "kamu perempuan"),
    ("學法語", "zh", "belajar bahasa prancis"),
    ("容", "zh", "mudah"),
    ("寿司", "zh", "sushi"),
    ("岁", "zh", "usia"),
    ("打開門", "zh", "buka pintu"),
    ("披", "zh", "mengenakan"),
    ("早点", "zh", "sarapan"),
    ("易", "zh", "mudah"),
    ("矮", "zh", "pendek"),
    ("美", "zh", "indah"),
    ("衣", "zh", "pakaian"),
    ("见鬼", "zh", "sialan"),
    ("語", "zh", "bahasa"),
    ("贵", "zh", "mahal"),
    ("这套", "zh", "set ini"),
    ("送达", "zh", "mengantar"),
]

# Raguan DISENGAJA TIDAK MASUK [6]: fragmen label-shield / karakter transliterasi
# tanpa arti mandiri: クー・ナルド・ラー・ロ (robekan クーラー/ロナルド),
# 亲大 (robekan tak bermakna), 萨 (aksara transliterasi).
SKIP_RAGU = ["クー", "ナルド", "ラー", "ロ", "亲大", "萨"]


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def bersih(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", " ").replace("\u200b", "")).strip()


d7 = os.path.join(R, "kamus", "07-terverifikasi")
total_baru, rekap, skip = 0, {}, {"sudah-ada-07": 0, "duplikat-sumber": 0}
for kode in sorted({e[1] for e in ENTRI}):
    nama = KODE2NAMA[kode]
    frek = {}
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    if os.path.exists(p):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            if not ln.strip():
                continue
            w, _, fr = ln.rstrip("\n").rpartition("\t")
            if w and fr.isdigit():
                frek[nkey(w)] = int(fr)
    ada, bagian = set(), []
    for f in sorted(os.listdir(d7)):
        m = re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
        if m:
            bagian.append(int(m.group(1)))
            for ln in io.open(os.path.join(d7, f), encoding="utf-8", errors="ignore"):
                mm = ROW07.match(ln.rstrip("\n"))
                if mm:
                    ada.add(nkey(mm.group(1)))
    baru, terlihat = [], set()
    for w, kd, a in ENTRI:
        if kd != kode:
            continue
        k = nkey(bersih(w)) or bersih(w)   # nkey buang tanda Mn — '้' jangan kosong
        if not k or k in terlihat:
            skip["duplikat-sumber"] += 1
            continue
        terlihat.add(k)
        if k in ada:
            skip["sudah-ada-07"] += 1
            continue
        fr = frek.get(k, 999999)
        rom = bersih(romanisasi_baris(bersih(w), kode)) or bersih(w)
        baru.append((bersih(w), rom, bersih(a), fr))
    if not baru:
        print("%-9s : 0 baris baru" % nama)
        rekap[nama] = 0
        continue
    rekap[nama] = len(baru)
    total_baru += len(baru)
    if not KERING:
        tujuan = bagian[-1] if bagian else 1
        dst = os.path.join(d7, "%s-%d.md" % (nama, tujuan))
        isi = io.open(dst, encoding="utf-8", errors="ignore").read() if os.path.exists(dst) else ""
        no = max([int(x.group(1)) for x in re.finditer(r"^\| (\d+) \|", isi, re.M)] or [0])
        baris_file = len(re.findall(r"^\| \d+ \|", isi, re.M))
        out = []
        for w, rom, a, fr in baru:
            if baris_file >= CAP:
                tujuan += 1
                dst = os.path.join(d7, "%s-%d.md" % (nama, tujuan))
                isi, no, baris_file = "", 0, 0
            no += 1
            baris_file += 1
            out.append((dst, "| %d | %s | %s | %s | %d |" % (no, w, rom, a, fr)))
        per_dst = {}
        for dst, baris in out:
            per_dst.setdefault(dst, []).append(baris)
        for dst, baris2 in per_dst.items():
            if not os.path.exists(dst):
                io.open(dst, "w", encoding="utf-8").write(
                    "# %s — arti terverifikasi [kunci jawaban], bagian %s\n\n"
                    "> Format `| № | Kata | Romanisasi | Arti | Frek |` · MAKNA TUNGGAL.\n\n"
                    "| № | Kata | Romanisasi | Arti | Frek |\n|---|---|---|---|---|\n"
                    % (nama, os.path.basename(dst).rsplit("-", 1)[1][:-3]))
            with io.open(dst, "a", encoding="utf-8") as f:
                f.write("\n".join(baris2) + "\n")
    print("%-9s : +%d baris" % (nama, len(baru)))

print("---")
print("total_baru:", total_baru, "| skip:", skip, "| ragu-dilewati:", len(SKIP_RAGU), SKIP_RAGU)
print("rekap:", rekap)
