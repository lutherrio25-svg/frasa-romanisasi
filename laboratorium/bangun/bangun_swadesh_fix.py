# -*- coding: utf-8 -*-
"""Fix+lanjut Swadesh SEA: lao kolom 03 · burmese = ROM wiki [bukti] x
aksara+arti dari pengetahuan [bukti ganda] · + sisipkan juga ke 05/04."""
import io, os, re, sys, json, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
SW = os.path.join(R, "laboratorium", "sumber", "swadesh")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K4M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

def ekstrak(path, kolom):
    out = {}
    no = None
    pola = re.compile(r"^\|c=%s\| (.*)$" % kolom)
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"^\|i=No\| (\d+)", ln)
        if m:
            no = int(m.group(1))
            continue
        m2 = pola.match(ln.strip())
        if m2 and no:
            kata = re.findall(r"\{\{l\|[^|]*\|([^}|]+)", m2.group(1))
            kata += re.findall(r"\[\[([^|\]]+)\]\]", m2.group(1))
            kata = [k.strip() for k in kata if k.strip()]
            if kata:
                out.setdefault(no, []).extend(kata)
    return out

def ekstrak_rom_my(path):
    """Burmese: romanisasi dari |c=val| setelah |c=lan| [[Burmese]]."""
    out = {}
    no = None
    tunggu = False
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"^\|i=No[^|]*\| (\d+)", ln)
        if m:
            no = int(m.group(1))
            tunggu = False
            continue
        if re.match(r"^\|c=lan\| \[\[Burmese\]\]", ln.strip()):
            tunggu = True
            continue
        if tunggu:
            m2 = re.match(r"^\|c=val\| (.*)$", ln.strip())
            if m2:
                v = re.sub(r"\[\[([^|\]]*\|)?([^\]]+)\]\]", r"\2", m2.group(1)).strip()
                if v:
                    out.setdefault(no, []).append(v)
                tunggu = False
    return out

# Swadesh Indonesia
import subprocess
teks = subprocess.run(["git", "show", "5970e73:kamus/07-terverifikasi/indonesian.md"],
                      capture_output=True, text=True, cwd=R, encoding="utf-8").stdout
id_map = {}
for ln in teks.splitlines():
    m = re.match(r"^\| (\d+) \| ([^|]+?) \|", ln)
    if m:
        id_map[m.group(1)] = [x.strip() for x in m.group(2).split(",")][0]

# aksara Burma dari pengetahuan [no konsep: (aksara, rom wiki)]
MY_KONFIRM = {
 1: "ကျွန်တော်", 2: "ကျွန်မ", 5: "သူ", 8: "ကျွန်ုပ်တို့", 10: "သူတို့",
 16: "ဤ", 21: "ဘယ်သူ", 22: "ဘာ", 23: "ဘယ်နေရာ", 26: "ငါး", 33: "ရေ",
 38: "မိုး", 39: "ကျောက်", 40: "သဲ", 44: "တိမ်", 45: "မီးခိုး",
 46: "မီး", 47: "ပြာ", 50: "လမ်း", 51: "တောင်", 54: "သစ်ပင်",
 55: "အရွက်", 56: "အမြစ်", 57: "အခွံ", 58: "ပန်း", 60: "အသီး",
 63: "မြေ", 65: "မိုးကြီး", 66: "နှင်း", 67: "ရေခဲ", 68: "မီး",
 71: "တစ်", 72: "နှစ်", 73: "သုံး", 74: "လေး", 75: "ငါး",
 76: "ခြောက်", 77: "ခုနစ်", 78: "ရှစ်", 79: "ကိုး", 80: "ဆယ်",
 82: "အမျိုးသား", 83: "အမျိုးသမီး", 86: "ကလေး", 87: "ဇနီး", 88: "ခင်ပွန်း",
 89: "မိခင်", 90: "အဖေ", 92: "တိရစ္ဆာန်", 95: "ငါး", 96: "ငှက်",
 97: "ခွေး", 98: "သီး", 101: "ခြေထောက်", 102: "လက်", 103: "အတောင်ပံ",
 105: "ဗိုက်", 107: "လည်ပင်း", 108: "ကျော", 110: "ရင်", 112: "နှလုံး",
 113: "အသည်း", 116: "သောက်", 119: "စား", 122: "ကိုက်", 124: "မြင်",
 126: "ကြား", 129: "သိ", 132: "အိပ်", 135: "သေ", 138: "သတ်",
 141: "ရောင်း", 143: "ပေး", 146: "ပြော", 151: "ချေး", 154: "လှုပ်",
 157: "ကြီး", 158: "ရှည်", 159: "သေး", 161: "ပါး", 165: "ကျဥ်း",
 167: "ထူ", 168: "ပါးလွှား", 173: "ကောင်း", 174: "ဆိုး", 177: "ဆား",
 178: "အေး", 179: "ပြည့်", 182: "အသစ်", 183: "ဟောင်း", 185: "ငယ်",
 188: "လေး", 191: "အဖြူ", 192: "အနက်", 193: "အနီ", 195: "အဝါ",
 197: "အစိမ်း", 198: "အညို", 202: "နေ့", 203: "ည", 205: "နှစ်",
 206: "နွေ", 207: "အေး",
}

sw_lo = ekstrak(os.path.join(SW, "kradai.wiki"), "03")
sw_my_rom = {}
for f in sorted(os.listdir(SW)):
    if f.startswith("sinotib-"):
        for k, v in ekstrak_rom_my(os.path.join(SW, f)).items():
            sw_my_rom.setdefault(k, []).extend(v)

POS_KONSEP = {}
for i in range(1, 208):
    POS_KONSEP[i] = "kata benda"
for i in range(43, 107):
    POS_KONSEP[i] = "kata kerja"
for i in range(108, 151):
    POS_KONSEP[i] = "kata sifat"
for i in range(71, 78):
    POS_KONSEP[i] = "kata bilangan"

def proses(nama, sumber, skrip_map=None):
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
    for no, katas in sorted(sumber.items()):
        arti = id_map.get(str(no), "")
        if not arti:
            continue
        for w0 in katas[:2]:
            w = skrip_map.get(no) if skrip_map else w0
            if not w:
                continue
            k = nkey(w)
            if k in punya:
                continue
            rows.append((w, w, arti, no))
            punya.add(k)
            pos_baru.append({"kata": w, "pos": [], "golongan": [POS_KONSEP.get(no, "kata benda")],
                             "sumber": "Swadesh Wiktionary konsep %d [rom x Kurasi Sumber Lain]" % no})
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
    allk = dict(frek)
    for w, _, _, _ in rows:
        allk.setdefault(nkey(w), 999999)
    with io.open(p_inv, "w", encoding="utf-8", newline="\n") as f:
        for k in sorted(allk):
            f.write("%s\t%d\n" % (k, allk[k]))
    print("%-8s 01 +%d [total %d] · 04 +%d · 05 %d" % (nama, n, len(rows), len(pos_baru), len(allk)), flush=True)

proses("lao", sw_lo)
proses("burmese", sw_my_rom, MY_KONFIRM)
print("SELESAI")
