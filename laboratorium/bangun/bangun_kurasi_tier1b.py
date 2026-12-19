# -*- coding: utf-8 -*-
"""GELOMBANG KURASI TIER-1 B [vi · my · zh · en] — kelanjutan gelombang 1.
Temuan gap: vi didominasi SUKU KATA TERPISAH [morfen terikat — hanya kata
mandiri dikurasi]; my tercemar kata Indonesia [inventaris korpus] — hanya
aksara Burma asli; zh/en = kata fungsi inti [paling dibutuhkan penerjemah].
Aturan: makna tunggal/jelas · rom mesin · idempoten."""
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
"vietnamese": [("nhiệt", "panas"), ("nhập", "masuk"), ("xuất", "keluar"),
 ("in", "cetak"), ("huyện", "kecamatan"), ("tỉnh", "provinsi"),
 ("phố", "jalan"), ("chợ", "pasar"), ("cầu", "jembatan"), ("thuyền", "perahu"),
 ("vườn", "kebun"), ("rừng", "hutan"), ("sông", "sungai"), ("hồ", "danau"),
 ("đồng", "sawah"), ("làng", "desa"), ("nước", "air"), ("lửa", "api")],
"burmese": [("အခု", "sekarang"), ("မနက်ဖြန်", "besok"), ("မနေ့က", "kemarin"),
 ("ဗိုက်", "perut"), ("ခြေ", "kaki"), ("ဆံပင်", "rambut"), ("နား", "telinga"),
 ("လည်ပင်း", "leher"), ("ကျော", "punggung"), ("လေ", "angin"),
 ("နှင်း", "salju"), ("ချွေး", "keringat")],
"chinese": [("为", "untuk"), ("中", "dalam"), ("与", "dan"), ("就", "lalu"),
 ("上", "atas"), ("到", "sampai"), ("要", "mau"), ("中国", "cina"),
 ("没有", "tidak ada"), ("还", "masih"), ("后", "sesudah"), ("但", "tetapi"),
 ("于", "di"), ("将", "akan"), ("并", "juga"), ("能", "bisa"),
 ("从", "dari"), ("国家", "negara"), ("问题", "masalah"), ("时", "waktu"),
 ("现在", "sekarang"), ("时候", "waktu"), ("东西", "barang"),
 ("生活", "hidup"), ("工作", "kerja"), ("学校", "sekolah"), ("朋友", "teman"),
 ("人民", "rakyat"), ("世界", "dunia"), ("时间", "waktu")],
"english": [("of", "dari"), ("my", "punya saya"), ("your", "punya kamu"),
 ("his", "punya dia"), ("her", "punya dia"), ("our", "punya kita"),
 ("their", "punya mereka"), ("now", "sekarang"), ("than", "daripada"),
 ("after", "setelah"), ("first", "pertama"), ("into", "ke dalam"),
 ("over", "di atas"), ("him", "dia"), ("don't", "jangan"),
 ("never", "tidak pernah"), ("always", "selalu"), ("again", "lagi"),
 ("here", "sini"), ("where", "di mana")],
}
LATIN = {"english", "vietnamese"}
for nama, baris in KURASI.items():
    kode = {"vietnamese":"vi","burmese":"my","chinese":"zh","english":"en"}[nama]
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
