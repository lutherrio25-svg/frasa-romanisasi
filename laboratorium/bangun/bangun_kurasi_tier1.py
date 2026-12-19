# -*- coding: utf-8 -*-
"""GELOMBANG KURASI TIER-1 [Kurasi Sumber Lain] — menyasar kata FREKUEN
TINGGI yang bolong di bank [tl · th · en · km]. Aturan: makna tunggal/jelas
saja; ambiguitas digugurkan. Rom mesin; Frek inventaris/999999; idempoten.

Temuan yang melatarinya: cakupan tier-1 tl 5% · th 6% · en 8% · km 8%;
antrean kandidat sering keliru ['the'->'dahulu'] jadi tak bisa dipakai
langsung; gap km tercemar kata Indonesia [artefak korpus] — hanya kata
aksara Khmer yang dikurasi."""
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
"tagalog": [("lang", "hanya"), ("pero", "tetapi"), ("kapag", "ketika"),
 ("kahit", "meskipun"), ("maaaring", "mungkin"), ("walang", "tanpa"),
 ("ilang", "hilang"), ("taong", "orang"), ("kanilang", "mereka"),
 ("ibang", "lain"), ("po", "penanda hormat"), ("ngayon", "sekarang"),
 ("dito", "sini"), ("doon", "sana"), ("alin", "mana"), ("bakit", "kenapa"),
 ("kailan", "kapan"), ("sino", "siapa"), ("ano", "apa"), ("paano", "bagaimana")],
"thai": [("จะ", "akan"), ("ว่า", "bahwa"), ("หรือ", "atau"), ("อีก", "lagi"),
 ("ทำให้", "menyebabkan"), ("กว่า", "daripada"), ("ลง", "turun"),
 ("อาจ", "mungkin"), ("แบบ", "jenis"), ("ทุก", "setiap"), ("ก่อน", "sebelum"),
 ("เช่น", "seperti"), ("ครั้ง", "kali"), ("งาน", "pekerjaan"),
 ("ได้รับ", "menerima"), ("ปัญหา", "masalah"), ("สังคม", "masyarakat"),
 ("อยาก", "ingin"), ("มอง", "melihat"), ("เหมือน", "mirip"),
 ("ตาม", "mengikuti"), ("จึง", "maka"), ("ทั้ง", "seluruh"), ("เคย", "pernah"),
 ("ด้าน", "sisi")],
"english": [("or", "atau"), ("but", "tetapi"), ("also", "juga"),
 ("just", "hanya"), ("about", "tentang"), ("more", "lebih"), ("up", "naik"),
 ("out", "keluar"), ("can", "bisa"), ("will", "akan"), ("from", "dari"),
 ("them", "mereka"), ("so", "jadi"), ("only", "hanya"), ("very", "sangat"),
 ("well", "baik"), ("back", "kembali"), ("still", "masih"),
 ("here", "sini"), ("there", "sana")],
"khmer": [("ស្រី", "perempuan"), ("ប្រុស", "laki-laki"), ("លឿន", "cepat"),
 ("យឺត", "lambat"), ("ថោក", "murah"), ("ថ្លៃ", "mahal"), ("ស្អាត", "bersih"),
 ("កខ្វក់", "kotor"), ("ពិសេស", "khusus"), ("សាមញ្ញ", "sederhana"),
 ("មិត្តភក្តិ", "teman"), ("គ្រូ", "guru"), ("សិស្ស", "murid"),
 ("វេជ្ជបណ្ឌិត", "dokter"), ("ប៉ូលីស", "polisi"), ("ទាហាន", "tentara"),
 ("ប្រាក់", "uang"), ("មាស", "emas"), ("ដែក", "besi"), ("ឈើ", "kayu"),
 ("ផ្កា", "bunga"), ("ស្មៅ", "rumput")],
}
LATIN = {"english", "tagalog"}
for nama, baris in KURASI.items():
    kode = {"tagalog":"tl","thai":"th","english":"en","khmer":"km"}[nama]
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
