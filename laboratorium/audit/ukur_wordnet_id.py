# -*- coding: utf-8 -*-
"""UKUR WordNet Indonesia (OMW wn-data-ind) sebagai sumber padanan:
kata sumber -> sinset -> kata Indonesia sinset-mate, dibanding kunci 03 (arti bank).
Kaidah skill: ambang >80% utk bank SAH; sampel tangan dicetak utk validasi alat ukur.
Keluar: hasil/bench-kamus/wordnet-id.md"""
import io, os, re, json, zipfile, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OMW = R + "/laboratorium/sumber/omw"
K3 = R + "/kamus/03-arti-dan-bukti"
M3 = K3 + "/mesin"
norm = lambda w: unicodedata.normalize("NFC", w).strip().lower()

zo = zipfile.ZipFile(OMW + "/omw.zip")
def omw_lang(k3, folder):
    h = {}
    f = "omw-1.4/%s/wn-data-%s.tab" % (folder, k3)
    if f not in zo.namelist():
        return h
    for ln in zo.read(f).decode("utf-8", "ignore").splitlines():
        sel = ln.split("\t")
        if len(sel) >= 3 and sel[1].endswith("lemma"):
            h.setdefault(norm(sel[2]), []).append(sel[0])
    return h

# WordNet Indonesia: sinset -> [kata ID]
ind = {}
for ln in zo.read("omw-1.4/msa/wn-data-ind.tab").decode("utf-8", "ignore").splitlines():
    sel = ln.split("\t")
    if len(sel) >= 3 and sel[1].endswith("lemma"):
        ind.setdefault(sel[0], []).append(norm(sel[2]))

# kunci 03: kata -> arti bank
def kunci(nama_file):
    """kunci = Arti terkurasi di bank 07-terverifikasi (bukan mesin!)"""
    K1 = R + "/kamus/07-terverifikasi"
    k = {}
    for f in sorted(os.listdir(K1)):
        if re.fullmatch(re.escape(nama_file) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(K1, f), encoding="utf-8").read().splitlines():
                m = re.match(r"^\| \d+ \| ([^|]+?) \| [^|]*? \| ([^|]*?) \| \d+ \|$", ln)
                if m and m.group(2).strip() not in ("", "—"):
                    k[norm(m.group(1))] = m.group(2)
    return k


def cocok(jawab, vt):
    return any(x in jawab or jawab in x for x in vt)

lap = ["# WordNet Indonesia (OMW) sebagai sumber padanan — pengukuran vs kunci 03",
       "", "Kata sumber -> sinset -> **kata Indonesia sinset-mate** (Wordnet Bahasa),",
       "dibanding padanan benar (arti bank). Ambang promosi bank SAH: **>80%**.", "",
       "| Bahasa | sinset-mate ditemukan | tepat | akurasi | cakupan th-10k |",
       "|---|---|---|---|---|"]
sampel = ["", "## Sampel tangan (validasi alat ukur)", ""]
total_c = total_t = 0
nama_map = {"thai": "tha", "japanese": "jpn", "malay": "zsm", "chinese": "cmn"}
nama_folder = {"thai": "tha", "japanese": "jpn", "malay": "msa", "chinese": "cow"}  # folder OMW beda dari kode datanya!
for nama, folder, kode in (("thai", "tha", "thai"), ("japanese", "jpn", "japanese"),
                           ("malay", "zsm", "malay"), ("chinese", "cmn", "chinese")):
    o = omw_lang(nama_map[nama], nama_folder[nama])
    K = kunci(nama)
    ada = tepat = 0
    contoh = []
    for k, arti in sorted(K.items()):
        v = [norm(x) for x in str(arti).split(",") if norm(x) != "—"]
        if not v:
            continue
        idw = []
        for off in o.get(k, [])[:4]:
            idw += ind.get(off, [])
        if not idw:
            continue
        ada += 1
        jaw = " ".join(idw[:4])
        if cocok(jaw, v):
            tepat += 1
        if len(contoh) < 3:
            contoh.append("| %s | %s | %s | %s |" % (k, v[0], "/".join(idw[:4]), "✓" if cocok(jaw, v) else "✗"))
    akur = "%.3f" % (tepat / ada) if ada else "-"
    lap.append("| %s | %d | %d | %s | %d |" % (nama, ada, tepat, akur, len(K)))
    sampel += ["### " + nama, "", "| kata | kunci | WordNet-ID | |", "|---|---|---|---|"] + contoh + [""]
    total_c += ada
    total_t += tepat
lap += ["", "**TOTAL: %d kata punya sinset-mate, %d tepat (%.3f)**" % (total_c, total_t, total_t / max(total_c, 1)),
        "", "> Kesimpulan mengikuti ambang operator: di atas 80% = layak promosi bank SAH;",
        "> di bawah = tetap kandidat/PERLU VERIFIKASI (bahan referensi verifikator)."]
io.open(R + "/hasil/bench-kamus/wordnet-id.md", "w", encoding="utf-8", newline="\n").write("\n".join(lap + sampel))
print("\n".join(lap))
