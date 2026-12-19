# -*- coding: utf-8 -*-
"""GELOMBANG T1-80 — isi arti T1-gap th/tl/km dari glosa tersaring ketat [idempoten].

Definisi (dihitung dari disk, konsisten sebelum/sesudah):
  T1     = 10.000 kata teratas inventaris 05 per bahasa [urut frek menaik,
           `kamus/05-perluasan-frekuensi/inventaris-<lang>.txt`, 10.000 baris pertama]
  GAP    = kata T1 yang BELUM punya baris arti non-kosong di `kamus/07-terverifikasi`
  CAKUPAN= |T1 ∩ 07| / 10.000

Sumber glosa [tak mengarang — hanya memakai glosa yang sudah ada di sumber]:
  - kamus/03-arti-dan-bukti/mesin/padanan-kandidat-<lang>-*.jsonl  [glosa / terpilih / kandidat]
  - kamus/03-arti-dan-bukti/mesin/kamus-luar-<lang>.jsonl          [glosa]
    [pilihan & gloss_en = Inggris -> TIDAK dipakai; arti wajib Indonesia]

Saringan KETAT [pola terbukti gelombang-J] — satu-satu gagal = SKIP:
  1. makna TUNGGAL  : tak boleh mengandung ';' [multi-sense]
  2. panjang        : <= 4 kata [pisah spasi], >= 2 karakter
  3. bersih         : tanpa angka, tanpa tanda aneh [huruf + spasi + - ' , saja],
                     tanpa titik [abbr/meta], tanpa kurung/tanya/seru/ellipsis
  4. bukan meta     : 'spelling of' / 'plural of' / 'also known as' /
                     'misspelling' / 'alternate spelling' / 'ejaan dari' / 'jamak dari'
  5. Indonesia wajar: tak boleh memuat imbuhan fungsi Inggris
                     [the/of/and/with/from/that/this/for/his/her/their/...]
  6. ragu           : SKIP

Keluaran: baris baru di bagian 07 terakhir tiap bahasa, format
  `| № | Kata | Romanisasi | Arti | Frek |` · rom = romanisasi_baris(kata, kode) ·
  frek = inventaris 05. Idempoten: nkey sudah ada di 07 = TIDAK ditulis ulang.

Dipakai: python "laboratorium/bangun/bangun_kurasi_t1_80.py" [--kering] [--bahasa th,zh,...]
"""
import io, os, re, sys, json, glob, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris

KERING = "--kering" in sys.argv
ARG_BAHASA = None
for _i, _a in enumerate(sys.argv):
    if _a == "--bahasa" and _i + 1 < len(sys.argv):
        ARG_BAHASA = sys.argv[_i + 1]
ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
KODE2NAMA = {"th": "thai", "tl": "tagalog", "km": "khmer",
             "ru": "russian", "zh": "chinese", "ko": "korean",
             "en": "english", "ja": "japanese", "vi": "vietnamese",
             "my": "burmese", "lo": "lao", "ms": "malay",
             "tet": "tetum", "id": "indonesian"}
NAMA2KODE = {v: k for k, v in KODE2NAMA.items()}
BAHASA = ["thai", "tagalog", "khmer"]
if ARG_BAHASA:
    BAHASA = [KODE2NAMA.get(x.strip(), NAMA2KODE.get(x.strip(), x.strip()))
              for x in ARG_BAHASA.split(",") if x.strip()]
    for _n in BAHASA:
        assert _n in KODE2NAMA.values(), "bahasa tak dikenal: %s" % _n
N_T1 = 10000

META = ("spelling of", "plural of", "also known as", "misspelling",
        "alternate spelling", "ejaan dari", "jamak dari")
EN_STOP = set("""the of and with from that this for his her their which when
where been was were are not but into also used meaning one two a an as at by
on in to is it its or no even though than them they our your mine ours theirs
then else just only very much many more most other some such same own all any
each every both few enough such than too above below under over out up down
off once here there how what who whom why if for nor yet so can could may
might must shall should will would do does did done have has had been being
he she i you we me him us my your his her its their our who which while about
""".split())
BOLEH = re.compile(r"^[A-Za-zÀ-ÖØ-öø-ÿ\u00C0-\u024F\u1E00-\u1EFF\s\-',]+$")


SAMP = {"entot","memek","kontol","anjg","ajg","bngst","kntl","bangsat","goblok","tolol","bego"}

def nkey(w):
    w = w.replace("\u200b", "").strip().lower()
    w = unicodedata.normalize("NFKD", w)
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


def glosa_ok(g):
    """Saringan KETAT -> (True, glosa) bila layak, (False, alasan) bila SKIP."""
    if not isinstance(g, str):
        return False, "bukan-teks"
    g = re.sub(r"\s+", " ", g).strip().strip(",").strip()
    if len(g) < 2:
        return False, "pendek"
    if ";" in g:
        return False, "multi"
    if re.search(r"\d", g):
        return False, "angka"
    if not BOLEH.match(g):
        return False, "tanda-aneh"
    kata = g.split()
    if len(kata) > 4:
        return False, ">4-kata"
    rendah = [k.lower() for k in kata]
    for m in META:
        if m in " ".join(rendah):
            return False, "meta"
    if any(k in EN_STOP for k in rendah):
        return False, "inggris"
    if any(k.isupper() and len(k) <= 4 for k in kata):
        return False, "singkatan"
    if any(k.lower().strip(",'-") in SAMP for k in kata):
        return False, "samp"
    return True, g


def muat_t1(nama):
    """10.000 kata teratas inventaris 05 [urut frek menaik] + {nkey: frek}."""
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    baris = []
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        w, _, fr = ln.rstrip("\n").rpartition("\t")
        if w and fr.isdigit():
            baris.append((w, int(fr)))
    return baris[:N_T1], dict((nkey(w), fr) for w, fr in baris)


def muat_07(nama):
    """{nkey: (baris_07, arti, frek)} + nomor maksimum + daftar bagian."""
    d07 = os.path.join(R, "kamus", "07-terverifikasi")
    bagian = sorted(f for f in os.listdir(d07)
                    if re.fullmatch(re.escape(nama) + r"-\d+\.md", f))
    ada, no_max = {}, 0
    for f in bagian:
        for ln in io.open(os.path.join(d07, f), encoding="utf-8"):
            m = ROW07.match(ln.rstrip("\n"))
            if m:
                ada[nkey(m.group(1))] = (m.group(3).strip(), int(m.group(4)))
                no = int(ln.split("|")[1])
                if no > no_max:
                    no_max = no
    return ada, no_max, bagian


def muat_glosa(nama):
    """{nkey: [glosa..]} dari padanan-kandidat + kamus-luar [urut prioritas]."""
    sumber = sorted(glob.glob(os.path.join(
        R, "kamus", "03-arti-dan-bukti", "mesin", "padanan-kandidat-%s-*.jsonl" % nama)))
    # perluasan tahap-2: omw [arti] + kandidat-online [terpilih/kandidat]
    for _pola in ("omw-%s-*.jsonl" % nama, "kandidat-online-%s-*.jsonl" % nama):
        sumber.extend(sorted(glob.glob(os.path.join(
            R, "kamus", "03-arti-dan-bukti", "mesin", _pola))))
    kl = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin", "kamus-luar-%s.jsonl" % nama)
    if os.path.isfile(kl):
        sumber.append(kl)
    out = {}
    for p in sumber:
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            ln = ln.strip()
            if not ln:
                continue
            try:
                d = json.loads(ln)
            except Exception:
                continue
            kunci = nkey(d.get("kata", ""))
            if not kunci:
                continue
            kand = []
            for f in ("terpilih", "glosa", "kandidat", "arti"):
                v = d.get(f)
                if isinstance(v, str):
                    kand.append(v)
                elif isinstance(v, list):
                    kand.extend(x for x in v if isinstance(x, str))
            if kand:
                out.setdefault(kunci, [])
                for g in kand:
                    if g not in out[kunci]:
                        out[kunci].append(g)
    return out


def muat_sastra(nama):
    """{kunci: (w, frek, [glosa])} dari mesin/padanan-sastra-<lang>-*.jsonl
    [panen kosakata sastra/lirik ja 2026-12-19] — gap DI LUAR T1 utk kata
    puitis; glosa diambil dari baris itu sendiri [sudah tersaring ketat
    penulis panen: makna tunggal, <=4 kata, sumber+lisensi per entri]."""
    out = {}
    d = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
    for p in sorted(glob.glob(os.path.join(d, "padanan-sastra-%s-*.jsonl" % nama))):
        for ln in io.open(p, encoding="utf-8", errors="ignore"):
            ln = ln.strip()
            if not ln:
                continue
            try:
                d2 = json.loads(ln)
            except Exception:
                continue
            kunci = nkey(d2.get("kata", ""))
            if not kunci:
                continue
            fr = d2.get("frek", 999999)
            fr = fr if isinstance(fr, int) and 0 < fr < 999999 else 999999
            gl = [x for x in (d2.get("glosa") or []) if isinstance(x, str)]
            if gl:
                out[kunci] = (d2.get("kata", ""), fr, gl)
    return out


per_bahasa, tanpa_glosa, contoh = {}, {}, {}
for nama in BAHASA:
    kode = NAMA2KODE[nama]
    t1, frek_semua = muat_t1(nama)
    ada, no_max, bagian = muat_07(nama)
    glosa = muat_glosa(nama)
    gap = [(w, fr) for w, fr in t1 if nkey(w) not in ada or not ada.get(nkey(w), ("", 0))[0]]
    sastra = muat_sastra(nama)          # gap puitis di luar T1 [frek = frek korpus panen]
    sudah = {nkey(w) for w, _ in gap}
    for k, (w_sa, fr_sa, _gl) in sorted(sastra.items()):
        if k not in sudah and (k not in ada or not ada.get(k, ("", 0))[0]):
            gap.append((w_sa, fr_sa))
            sudah.add(k)
    n_baru = n_lewati = n_tanpa = 0
    contoh[nama] = []
    for w, fr in gap:
        k = nkey(w)
        pilih, alasan = None, "tanpa-glosa"
        for g in (sastra.get(k, (w, fr, []))[2] + glosa.get(k, [])):
            ok, res = glosa_ok(g)
            if ok:
                pilih = res
                break
            alasan = res
        if pilih is None:
            n_tanpa += 1
            continue
        if k in ada and ada[k][0]:
            n_lewati += 1
            continue
        rom = romanisasi_baris(w, kode) or ""
        baris = "| %d | %s | %s | %s | %d |" % (no_max + 1, w, rom, pilih, fr)
        if not KERING:
            with io.open(os.path.join(R, "kamus", "07-terverifikasi", bagian[-1]),
                         "a", encoding="utf-8", newline="\n") as fh:
                fh.write(baris + "\n")
        n_baru += 1
        no_max += 1
        contoh[nama].append(baris)
        per_bahasa[nama] = per_bahasa.get(nama, 0) + 1
    tanpa_glosa[nama] = n_tanpa
    print("%-8s T1-gap=%d · +07 %d · tanpa-glosa %d · lewati %d%s"
          % (nama, len(gap), n_baru, n_tanpa, n_lewati, " · KERING" if KERING else ""))

print("total +07:", sum(per_bahasa.values()), "· per bahasa:", per_bahasa)
print("gap tanpa glosa lolos saringan:", tanpa_glosa)
for nama in BAHASA:
    print("---- contoh %s" % nama)
    for b in contoh[nama][:15]:
        print("   ", b)
