# -*- coding: utf-8 -*-
"""BERSIH DUPLIKAT 02 + 04-label [2026-12-15, hasil laboratorium/audit/audit_duplikat.py].

  02-kalimat : buang baris kalimat dobel [nkey per file — ZWSP/kapital beda
               tapi kalimat & ID sumber sama] · nomor urut disusun ulang ·
               baris kepala tabel dipertahankan apa adanya.
  04-label   : buang entri dobel per kunci ENGINE `norm()` [NFC+strip+lower —
               persis kunci mesin/terjemahan.py::_label_set]; nkey TIDAK
               dipakai di sini karena nkey membuang tanda Mn → nama beda ejaan
               [Bình/Bính, Aasax/Aasáx] jadi satu, padahal tameng label
               membutuhkan keduanya [norm() tidak membuang Mn].
  03-mesin/*.jsonl TIDAK disentuh [Aturan operator: jangan sentuh mesin/].

Idempoten. Pakai: python laboratorium/perawatan/bersih_duplikat.py"""
import io, os, re, json, glob, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAMA = ["burmese", "chinese", "english", "indonesian", "japanese", "khmer", "korean",
        "lao", "malay", "russian", "tagalog", "tetum", "thai", "vietnamese"]
ROW = re.compile(r"^\| (\d+) \| (.*)$")


def nkey(w):
    w = str(w).replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def norm(w):
    return unicodedata.normalize("NFC", str(w)).strip().lower()


# ---------------- 02-kalimat ----------------
print("== 02 kalimat ==")
tot0 = tot1 = tot_buang = 0
for n in NAMA:
    p = os.path.join(R, "kamus", "02-kalimat", "%s.md" % n)
    if not os.path.isfile(p):
        continue
    lines = io.open(p, encoding="utf-8", errors="ignore").read().splitlines()
    out, seen, buang, urut, asal = [], set(), 0, 0, 0
    for l in lines:
        m = ROW.match(l)
        if not m:
            out.append(l)
            continue
        asal += 1
        cells = [c.strip() for c in m.group(2).split("|")]
        if cells and cells[-1] == "":
            cells = cells[:-1]
        kal = cells[0] if cells else ""
        if nkey(kal) in seen:
            buang += 1
            continue
        seen.add(nkey(kal))
        urut += 1
        out.append("| %d | %s" % (urut, m.group(2)))
    tot0 += asal
    tot1 += urut
    tot_buang += buang
    if buang:
        io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
        print("  %-11s baris %d -> %d · buang %d" % (n, asal, urut, buang))
    else:
        print("  %-11s baris %d · dobel 0" % (n, urut))
print("  TOTAL baris %d -> %d · dibuang %d" % (tot0, tot1, tot_buang))

# ---------------- 04-label-*.json ----------------
print("== 04 label ==")
tn = tk = 0
for p in sorted(glob.glob(os.path.join(R, "kamus", "04-tata-bahasa", "label-*.json"))):
    d = json.load(io.open(p, encoding="utf-8"))
    ubah = False
    for k, v in list(d.items()):
        if not isinstance(v, list):
            continue
        baru, lihat = [], set()
        for x in v:
            if not isinstance(x, str):
                continue
            kx = norm(x)
            if kx in lihat:
                tn += 1
                ubah = True
                continue
            lihat.add(kx)
            baru.append(x)
        d[k] = baru
    if ubah:
        io.open(p, "w", encoding="utf-8", newline="\n").write(
            json.dumps(d, ensure_ascii=False, indent=1))
        print("  %-26s buang %d entri norm-dobel" % (os.path.basename(p), tn))
print("  TOTAL entri label dibuang: %d" % tn)
print("SELESAI")
