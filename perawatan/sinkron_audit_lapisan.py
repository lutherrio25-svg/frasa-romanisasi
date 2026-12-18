# -*- coding: utf-8 -*-
"""Sinkronisasi otomatis celah-lapisan.md dan peta-kata-silang.md dari disk."""
import datetime, json, os, re, unicodedata

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAMUS = os.path.join(_ROOT, "kamus")
KODE_FILE = {
    "ru": "russian", "id": "indonesian", "ja": "japanese", "ko": "korean",
    "vi": "vietnamese", "zh": "chinese", "ms": "malay", "km": "khmer",
    "my": "burmese", "en": "english", "th": "thai", "lo": "lao",
    "tet": "tetum", "tl": "tagalog",
}
_norm = lambda s: unicodedata.normalize("NFC", s).strip().lower()

def hitung_statistik_disk():
    stat = {}
    tot_inv_bank = tot_lab_bank = tot_kand_bank = 0

    for kode, nama in KODE_FILE.items():
        # 07-terverifikasi (bank arti)
        bank = set()
        d07 = os.path.join(KAMUS, "07-terverifikasi")
        for fn in os.listdir(d07):
            if re.fullmatch(re.escape(nama) + r"-\d+\.md", fn):
                for ln in open(os.path.join(d07, fn), encoding="utf-8"):
                    m = re.match(r"^\| \d+ \| ([^|]+?) \|", ln)
                    if m:
                        bank.add(_norm(m.group(1)))

        # 02-kalimat
        kal = 0
        d02 = os.path.join(KAMUS, "02-kalimat")
        for fn in os.listdir(d02):
            if nama in fn and fn.endswith((".md", ".txt", ".tsv", ".jsonl")):
                kal += sum(1 for ln in open(os.path.join(d02, fn), encoding="utf-8", errors="ignore")
                           if ln.strip() and not ln.startswith(("#", "| no", "|---")))

        # 03 kandidat
        kand = set()
        d03 = os.path.join(KAMUS, "03-arti-dan-bukti", "mesin")
        for fn in os.listdir(d03):
            if fn.startswith(f"padanan-kandidat-{nama}-") and fn.endswith(".jsonl"):
                for ln in open(os.path.join(d03, fn), encoding="utf-8", errors="ignore"):
                    try:
                        w = json.loads(ln).get("kata", "")
                        if w:
                            kand.add(_norm(w))
                    except Exception:
                        pass

        # 04 label & POS
        lab = set()
        p_lab = os.path.join(KAMUS, "04-tata-bahasa", f"label-{nama}.json")
        if os.path.isfile(p_lab):
            d = json.load(open(p_lab, encoding="utf-8"))
            for v in d.values():
                if isinstance(v, list):
                    lab.update(_norm(w) for w in v)

        pos_cnt = 0
        d04 = os.path.join(KAMUS, "04-tata-bahasa", "mesin")
        for fn in os.listdir(d04):
            if fn.startswith(f"pos-{nama}-") and fn.endswith(".jsonl"):
                pos_cnt += sum(1 for _ in open(os.path.join(d04, fn), encoding="utf-8", errors="ignore"))

        # 05 inventaris
        inv = set()
        p_inv = os.path.join(KAMUS, "05-perluasan-frekuensi", f"inventaris-{nama}.txt")
        if os.path.isfile(p_inv):
            for ln in open(p_inv, encoding="utf-8", errors="ignore"):
                w = ln.split("\t", 1)[0].strip()
                if w:
                    inv.add(_norm(w))

        stat[kode] = (len(bank), kal, len(kand), len(lab), pos_cnt, len(inv))
        tot_inv_bank += len(inv & bank)
        tot_lab_bank += len(lab & bank)
        tot_kand_bank += len(kand & bank)

    return stat, (tot_inv_bank, tot_lab_bank, tot_kand_bank)

def jalankan():
    tgl = datetime.date.today().isoformat()
    stat, (ir_inv, ir_lab, ir_kand) = hitung_statistik_disk()

    # 1. Perbarui kamus/celah-lapisan.md
    p_celah = os.path.join(KAMUS, "celah-lapisan.md")
    baris_md = [
        f"# Audit kekurangan lapisan 01–07 ({tgl}, angka = disk otomatis)\n",
        "\n## Tabel cakupan per bahasa × lapisan\n\n",
        "| bhs | 07 bank | 02 kalimat | 03 kandidat | 04 label | 04 pos | 05 inventaris |\n",
        "|---|---|---|---|---|---|---|\n",
    ]
    for kode, vals in sorted(stat.items(), key=lambda x: -x[1][0]):
        fmt = " | ".join(f"{v:,}".replace(",", ".") for v in vals)
        baris_md.append(f"| {kode} | {fmt} |\n")
    with open(p_celah, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(baris_md)

    # 2. Perbarui angka irisan di kamus/peta-kata-silang.md
    p_peta = os.path.join(KAMUS, "peta-kata-silang.md")
    if os.path.isfile(p_peta):
        teks = open(p_peta, encoding="utf-8").read()
        teks = re.sub(r"\[angka dihitung [^\]]+\]", f"[angka dihitung {tgl}]", teks)
        teks = re.sub(r"(\*\*inventaris ∩ bank\*\* \(05 ∩ 01\) \| )[\d.]+",
                      rf"\g<1>{ir_inv:,}".replace(",", "."), teks)
        teks = re.sub(r"(\*\*label ∩ bank\*\* \(04 ∩ 01\) \| )[\d.]+",
                      rf"\g<1>{ir_lab:,}".replace(",", "."), teks)
        teks = re.sub(r"(\*\*kandidat ∩ bank\*\* \(03/mesin ∩ 01\) \| )[\d.]+",
                      rf"\g<1>{ir_kand:,}".replace(",", "."), teks)
        with open(p_peta, "w", encoding="utf-8", newline="\n") as f:
            f.write(teks)

    print(f"Sinkronisasi selesai ({tgl}): irisan 05∩01={ir_inv}, 04∩01={ir_lab}, 03∩01={ir_kand}")

if __name__ == "__main__":
    jalankan()
