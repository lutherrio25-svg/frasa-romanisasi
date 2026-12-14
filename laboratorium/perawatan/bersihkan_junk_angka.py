# -*- coding: utf-8 -*-
"""BERSIHKAN junk fallback-glosa ['one'->satu dll] di bank km/lo/my:
whitelist angka ASLI · koreksi makna yang dipastikan · HAPUS sisanya
[arti salah = racun senyap; verifikasi/kurasi bisa menambah ulang]."""
import io, os, re, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
K1 = os.path.join(R, "kamus", "07-terverifikasi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
NUM = {"satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh"}

IZIN = {
 "khmer": {"មួយ", "ពីរ", "បី", "បួន", "ប្រាំ", "ប្រាំមួយ", "ប្រាំពីរ", "ប្រាំបី",
           "ប្រាំបួន", "ដប់", "មួយរយ", "មួយពាន់", "ម៉ឺន", "មួយម៉ឺន", "កោដិ",
           "ឯក", "ទ្វេ", "ត្រៃ", "ចតុ"},
 "lao": {"ໜຶ່ງ", "ນຶ່ງ", "ສອງ", "ສາມ", "ສີ່", "ຫ້າ", "ຫົກ", "ເຈັດ", "ແປດ",
         "ເກົ້າ", "ສິບ", "ໝື່ນ", "ລ້ານ"},
 "burmese": {"သုည", "တစ်", "နှစ်", "သုံး", "လေး", "ငါး", "ခြောက်", "ခုနစ်",
             "ရှစ်", "ကိုး", "ဆယ်", "တစ်ရာ", "တစ်ထောင်", "သောင်း", "သိန်း",
             "ကုဋေ", "ဒွိ", "တြိ", "စတု", "ပဉ္စ", "သတ္တ", "နဝ"},
}
BETUL = {
 "khmer": {"មាស": "emas", "អាវ": "baju", "ទ្វារ": "pintu", "សម្លាញ់": "musuh",
           "សង្ឃ": "biksu", "រទេះ": "gerobak", "គូ": "pasangan"},
 "lao": {},
 "burmese": {"သူ": "dia", "နာရီ": "jam", "မိုးကြိုး": "petir", "ဝိညာဉ်": "roh",
             "အပတ်": "minggu", "ရာသီ": "musim", "ခရာ": "terompet",
             "ဗေဒင်": "ramalan", "တစ်ရာ": "seratus", "တစ်ထောင်": "seribu",
             "စည်သူ": "nama", "အလောင်း": "jenazah", "ထပ်": "mengulang"},
}

for nama in ("khmer", "lao", "burmese"):
    rows, n_fix, n_del = [], 0, 0
    for f in sorted(os.listdir(K1)):
        if not re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            continue
        for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
            m = ROW.match(ln)
            if not m:
                continue
            w, rom, arti, fr = m.group(1), m.group(2), m.group(3).strip(), int(m.group(4))
            if arti in NUM and w not in IZIN[nama]:
                if w in BETUL[nama]:
                    arti = BETUL[nama][w]
                    n_fix += 1
                else:
                    n_del += 1
                    continue
            rows.append((w, rom, arti, fr))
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
    print("%-8s total %d · dikoreksi %d · DIHAPUS [junk] %d" % (nama, len(rows), n_fix, n_del), flush=True)
print("SELESAI")
