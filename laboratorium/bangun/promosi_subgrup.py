# -*- coding: utf-8 -*-
"""PROMOSI SUB-GRUP TERUKUR dari kandidat PERLU VERIFIKASI [03/mesin]:
sub-grup = (bahasa x sumber aliran kandidat). Diukur lewat OVERLAP dgn bank
[kata yang sudah punya arti terpercaya = kunci jawaban]: akurasi = kandidat[0]
cocok dgn arti bank. Sub-grup dgn akurasi >80% & overlap >=30 -> baris yang
BELUM di bank naik [arti=kandidat[0] bila tunggal/dominan]. Yang <80% TETAP
ditahan [jujur]. Jejak ditulis ke 03/jejak-kurasi.md."""
import io, os, re, json, unicodedata
from collections import defaultdict

R = "C:/Users/STAR Corps/Documents/frasa"
M = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
AMBANG = 0.80
MIN_OVERLAP = 30
KODE2NAMA = {"ja": "japanese", "th": "thai", "ko": "korean", "zh": "chinese",
             "ru": "russian", "tl": "tagalog", "ms": "malay", "vi": "vietnamese",
             "km": "khmer", "lo": "lao", "my": "burmese", "tet": "tetum",
             "en": "english", "id": "indonesian"}

laporan = ["# Promosi sub-grup terukur — 2026-12-13", "",
           "> Sub-grup = bahasa x aliran kandidat. Diukur lewat overlap dgn bank",
           "> [arti terpercaya = kunci]. Ambang operator: >80%. Yang lolos -> bank.",
           "", "| Bahasa | Aliran | Overlap | Cocok | Akurasi | Keputusan |", "|---|---|---|---|---|---|"]

total_promosi = 0
for kode, nama in KODE2NAMA.items():
    # bank
    bank = {}
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                m = ROW.match(ln)
                if m:
                    bank[nkey(m.group(1))] = m.group(3).strip().lower()
    if not bank:
        continue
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
    # kandidat per aliran [sumber]
    aliran = defaultdict(dict)   # sumber -> {kata: kandidat_list}
    for f in sorted(os.listdir(M)):
        if not (f.startswith("padanan-kandidat-%s-" % nama) and f.endswith(".jsonl")):
            continue
        for ln in io.open(os.path.join(M, f), encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            w = nkey(r.get("kata", ""))
            kand = [nkey(x) for x in (r.get("kandidat") or []) if x]
            if not w or not kand:
                continue
            sumber = r.get("sumber", "?")
            aliran[sumber].setdefault(w, kand)
    for sumber, rows in sorted(aliran.items()):
        # ukur di overlap dgn bank
        benar = n_ov = 0
        for w, kand in rows.items():
            if w in bank:
                n_ov += 1
                ar = bank[w]
                ar0 = re.sub(r"\s*\([^)]*\)", "", ar).split(",")[0].strip()
                if kand[0] and (kand[0] == ar0 or kand[0] in ar or ar0 in kand[0]):
                    benar += 1
        akurasi = benar / n_ov if n_ov else 0
        lolos = akurasi > AMBANG and n_ov >= MIN_OVERLAP
        # promosi baris baru [tunggal/dominan saja]
        n_pro = 0
        if lolos:
            baru = []
            for w, kand in rows.items():
                if w in bank:
                    continue
                if len(kand) == 1 or (len(kand) > 1 and kand[0] != kand[1]):
                    baru.append((w, kand[0]))
            # tulis ke bank [merge]
            rows_bank = []
            punya = set(bank)
            for f in sorted(os.listdir(K1)):
                if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
                    for ln in io.open(os.path.join(K1, f), encoding="utf-8", errors="ignore"):
                        m = ROW.match(ln)
                        if m:
                            rows_bank.append((m.group(1), m.group(2), m.group(3), int(m.group(4))))
            for w, ar in baru:
                if w in punya:
                    continue
                rows_bank.append((w, w if w.isascii() else "", ar, frek.get(w, 999999)))
                punya.add(w)
                n_pro += 1
            rows_bank.sort(key=lambda x: nkey(x[0]))
            idx, nf = 0, 0
            while idx < len(rows_bank):
                potong = rows_bank[idx:idx + 20000]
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
        total_promosi += n_pro
        laporan.append("| %s | %s | %d | %d | %.1f%% | %s |" %
                       (kode, sumber[:44], n_ov, benar, akurasi * 100,
                        "PROMOSI +%d" % n_pro if lolos else "TAHAN"))
        print("%-3s %-40s ov %4d ok %4d = %5.1f%% -> %s" %
              (kode, sumber[:40], n_ov, benar, akurasi * 100,
               "promosi +%d" % n_pro if lolos else "TAHAN"), flush=True)

laporan += ["", "TOTAL dipromosikan: **%d baris**" % total_promosi]
io.open(os.path.join(R, "hasil", "bench-kamus", "promosi-subgrup-2026-12-13.md"),
        "w", encoding="utf-8", newline="\n").write("\n".join(laporan) + "\n")
print("TOTAL PROMOSI:", total_promosi)
