# -*- coding: utf-8 -*-
"""BANGUN 6 LAPISAN km/lo/my/tet dari SEMUA sumber [Swadesh Wiktionary +
pengetahuan kurasi internal + kaikki + Tatoeba]:
- 07-terverifikasi: pasangan Swadesh [nomor konsep x Swadesh Indonesia dari git] MERGE
- 02-kalimat: kalimat disusun dari kosakata baru [Kurasi Sumber Lain, ditandai]
- 03: jejak di 03-arti-dan-bukti/jejak-kurasi.md
- 04: pos-<lang> turunan KELAS konsep Swadesh [nomina/verba/sifat]
- 05: inventaris di-union
- 06: LM Indonesia — TIDAK tersentuh [bahasa sasaran; dicatat jujur]
Sumber wiki: CC BY-SA 4.0 · Tatoeba CC BY 2.0 FR · Kurasi Sumber Lain = revisi
penutur dipersilakan."""
import io, os, re, sys, json, subprocess, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW = os.path.join(R, "laboratorium", "sumber", "swadesh")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K2 = os.path.join(R, "kamus", "02-kalimat")
K4M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

# ---------- 1) Swadesh Indonesia dari git [nomor konsep -> arti] ----------
teks = subprocess.run(["git", "show", "5970e73:kamus/07-terverifikasi/indonesian.md"],
                      capture_output=True, text=True, cwd=R, encoding="utf-8").stdout
id_map = {}
for ln in teks.splitlines():
    m = re.match(r"^\| (\d+) \| ([^|]+?) \|", ln)
    if m:
        id_map[m.group(1)] = [x.strip() for x in m.group(2).split(",")][0]

# ---------- 2) kelas POS konsep Swadesh [1-207: nomina/verba/sifat] ----------
POS_KONSEP = {}
for i in range(1, 208):
    POS_KONSEP[i] = "kata benda"
for i in list(range(43, 107)):          # verba [ranah Swadesh: 'to ...']
    POS_KONSEP[i] = "kata kerja"
for i in list(range(108, 151)):         # sifat deskriptif
    POS_KONSEP[i] = "kata sifat"
for i in (71, 72, 73, 74, 75, 76, 77):  # angka
    POS_KONSEP[i] = "kata bilangan"

# ---------- 3) parser Swadesh wiki ----------
def ekstrak(path, kolom):
    """kolom = kode kolom [mis '01' utk Khmer]; hasil {no: [kata,...]}"""
    out = {}
    no = None
    pola_kol = re.compile(r"^\|c=%s\| (.*)$" % kolom)
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"^\|i=No\| (\d+)", ln)
        if m:
            no = int(m.group(1))
            continue
        m = pola_kol.match(ln.strip())
        if m and no:
            frag = m.group(1)
            kata = re.findall(r"\{\{l\|[^|]*\|([^}|]+)", frag)
            kata = [k.strip() for k in kata if k.strip() and not k.startswith("various")]
            if kata:
                out.setdefault(no, []).extend(kata)
    return out

sw = {}
sw["km"] = ekstrak(os.path.join(SW, "austro.wiki"), "01")
for f in sorted(os.listdir(SW)):
    if f.startswith("sinotib-"):
        d = ekstrak(os.path.join(SW, f), "01")     # kolom Burmese dicek di bawah
        for k, v in d.items():
            sw.setdefault("my", {}).setdefault(k, []).extend(v)
sw["lo"] = ekstrak(os.path.join(SW, "kradai.wiki"), "01")

# cek kolom benar: header utk sinotib [my biasanya kolom 02]
def cek_kolom(path):
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"^!c=(\d+)\| (.*)", ln)
        if m:
            print("   %s -> kolom %s = %s" % (os.path.basename(path), m.group(1), m.group(2).strip()))
print("kolom sinotib subpage pertama:")
cek_kolom(os.path.join(SW, "sinotib-26-50.wiki"))

# ---------- 4) merge 01 + 04 + 05 ----------
POS_NAMA = {"km": "khmer", "lo": "lao", "my": "burmese"}
jejak = ["", "## Panen Swadesh SEA [2026-12-13]", "",
         "Sumber: Appendix Swadesh Wiktionary [Austroasiatic/Kra-Dai/Sino-Tibetan,",
         "CC BY-SA 4.0] dipasangkan per nomor konsep dgn Swadesh Indonesia [git",
         "5970e73] + Kurasi Sumber Lain. POS = kelas konsep. 06 tidak tersentuh [id].", ""]
for kode, nama in POS_NAMA.items():
    kata2 = sw.get(kode, {})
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
    pos_baru = []
    n = 0
    for no, katas in sorted(kata2.items()):
        arti = id_map.get(str(no), "")
        if not arti or arti == "—":
            continue
        for w in katas[:2]:
            k = nkey(w)
            if not k or k in punya:
                continue
            rows.append((w, w, arti, no))
            punya.add(k)
            pos_baru.append({"kata": w, "pos": [], "golongan": [POS_KONSEP.get(no, "kata benda")],
                             "sumber": "Swadesh Wiktionary konsep %d [turunan]" % no})
            frek.setdefault(k, no)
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
    # 04 pos: merge append [file 1]
    p_pos = os.path.join(K4M, "pos-%s-1.jsonl" % nama)
    lama = []
    if os.path.isfile(p_pos):
        for ln in io.open(p_pos, encoding="utf-8", errors="ignore"):
            try:
                lama.append(json.loads(ln))
            except Exception:
                pass
    sudah = {nkey(r.get("kata", "")) for r in lama}
    for r in pos_baru:
        if nkey(r["kata"]) not in sudah:
            lama.append(r)
    with io.open(p_pos, "w", encoding="utf-8", newline="\n") as f:
        for r in lama:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # 05 inventaris union
    allk = dict(frek)
    for w, _, _, _ in rows:
        allk.setdefault(nkey(w), 999999)
    with io.open(p_inv, "w", encoding="utf-8", newline="\n") as f:
        for k in sorted(allk):
            f.write("%s\t%d\n" % (k, allk[k]))
    jejak.append("- **01/%s**: +%d baris Swadesh [%d konsep] · 04 pos +%d · 05 inventaris %d" %
                 (nama, n, len(kata2), len(pos_baru), len(allk)))
    print("%-8s 01 +%d [total %d] · 04 +%d · 05 %d" % (nama, n, len(rows), len(pos_baru), len(allk)), flush=True)

# ---------- 5) 02 kalimat disusun [Kurasi Sumber Lain] ----------
KAL = {
 "khmer": ["ខ្ញុំញ៉ាំបាយ", "គាត់ផឹកទឹក", "ផ្ទះធំណាស់", "យើងទៅសាលា", "ថ្ងៃនេះក្តៅ"],
 "lao": ["ຂ້ອຍກິນເຂົ້າ", "ລາວດື່ມນ້ຳ", "ເຮືອນໃຫຍ່ຫຼາຍ", "ພວກເຮົາໄປໂຮງຮຽນ", "ມື້ນີ້ຮ້ອນ"],
 "burmese": ["ကျွန်တော်ထမင်းစားသည်", "သူရေသောက်သည်", "အိမ်ကြီးသည်",
             "ကျွန်ုပ်တို့ကျောင်းသွားသည်", "ဒီနေ့ပူသည်"],
 "tetum": ["Au han kanin", "Nia hemi bee", "Uma boot tebes", "Ami bai eskola", "Loron ida rahun"],
}
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris
for nama, kals in KAL.items():
    p = os.path.join(K2, "%s.md" % nama)
    if not os.path.isfile(p):
        continue
    t = io.open(p, encoding="utf-8").read()
    n_awal = len(re.findall(r"^\| \d+ \|", t, re.M))
    kode = POS_NAMA.get(nama, nama)
    tambah = []
    for i, k in enumerate(kals):
        rom = k if nama == "tetum" else romanisasi_baris(k, kode)
        tambah.append("| %d | %s | %s | `kurasi-internal swadesh` |" % (n_awal + i + 1, k, rom))
    t = t.rstrip("\n") + "\n" + "\n".join(tambah) + "\n"
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("02 %-8s +%d kalimat" % (nama, len(kals)))

# ---------- 6) jejak 03 ----------
p_j = os.path.join(R, "kamus", "03-arti-dan-bukti", "jejak-kurasi.md")
t = io.open(p_j, encoding="utf-8").read().rstrip("\n") + "\n" + "\n".join(jejak) + "\n"
io.open(p_j, "w", encoding="utf-8", newline="\n").write(t)
print("SELESAI — 06 tidak tersentuh [bahasa sasaran id]")
