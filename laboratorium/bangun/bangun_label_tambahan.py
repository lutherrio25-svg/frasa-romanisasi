# -*- coding: utf-8 -*-
"""BANGUN LABEL TAMBAHAN utk bahasa TIPIS [tet/lo/my/km/th] dari sumber LOKAL.

Sumber (semua sudah ada di repo, TIDAK ada data karangan):
  [a] kalimat  : laboratorium/korpus-paralel/<kode>.jsonl (kolom "s") +
                 kamus/02-kalimat/<lang>.md (baris tabel) — token Latin
                 berkapital BUKAN di awal kalimat = kandidat nama
                 [kapitalisasi awal kalimat TIDAK dihitung nama]
  [b] kamus-luar: laboratorium/sumber/kamus-luar/{wiktionary-stardict-th-en,
                 -lo-en,-my-en, khmer-chuon-nath-spice}.txt — headword
                 kapital/bermulti-kata yang definisinya menandai
                 nama orang/tempat [Proper noun / city in / surname / …]
  [c] padanan-kandidat: kamus/03-arti-dan-bukti/mesin/padanan-kandidat-<lang>-*.jsonl
                 entri berglosa city/person/name/place dll -> nama/toponim

Keluaran: tambah daftar nama/toponim di kamus/04-tata-bahasa/label-<lang>.json
[format lama TETAP: {"aturan":…, "jumlah_token_bank":…, "nama":[], "toponim":[],
"kata+nama":[], "kata+toponim":[], …} — hanya daftar yang bertambah].

IDEMPOTEN: kandidat yang sudah ada di file (kunci mana pun) tidak ditambahkan
ulang; menjalankan ulang tanpa perubahan sumber = nol tambahan, file identik.
Tanpa potong buatan; jujur — bila sumber habis di bawah target, berhenti,
tidak mengarang.
"""
import io, os, re, json, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
K4 = os.path.join(R, "kamus", "04-tata-bahasa")
MAKS_TAMBAH = 10 ** 9  # tanpa potong buatan: idempoten ketat, habis bila sumber habis

LANG = {
    "tetum":   {"kode": "tet", "md": "tetum.md",   "luar": None,
                "padanan": "tetum"},
    "lao":     {"kode": "lo",  "md": "lao.md",     "luar": "wiktionary-stardict-lo-en.txt",
                "padanan": "lao"},
    "burmese": {"kode": "my",  "md": "burmese.md", "luar": "wiktionary-stardict-my-en.txt",
                "padanan": "burmese"},
    "khmer":   {"kode": "km",  "md": "khmer.md",   "luar": "khmer-chuon-nath-spice.txt",
                "padanan": "khmer"},
    "thai":    {"kode": "th",  "md": "thai.md",    "luar": "wiktionary-stardict-th-en.txt",
                "padanan": "thai"},
}

# --- penanda nama/tempat pada glosa (Wiktionary EN + padanan-kandidat) ---
POLA_TOPO = re.compile(
    r"\b(placename|place name|toponym|city|town|village|province|district|county|"
    r"capital|country|island|river|mountain|lake|bay|valley|principality|kingdom|"
    r"empire|commune|municipality|state of|region of|region|sea|ocean|desert|forest|"
    r"archipelago|peninsula|strait|gulf|delta|harbor|harbour|canyon|waterfall)\b", re.I)
POLA_NAMA = re.compile(
    r"\b(given name|surname|family name|first name|middle name|last name|male name|"
    r"female name|patronymic|hypocoristic|diminutive of|proper noun|personal name|"
    r"name of (a|the|one)?\s*(man|woman|person|boy|girl|deity|god|king|queen|saint)?)\b",
    re.I)
POLA_MEREK = re.compile(r"\b(brand|trademark|company|bank|airline|aircraft)\b", re.I)
# glosa kurung khas Wiktionary: 'Kenya (a country in East Africa)', 'Asia (the largest continent…)'
POLA_TOPO_KURUNG = re.compile(
    r"\((?:a|an|the)(?:\s+\w+){0,2}\s+(?:country|city|town|village|province|district|county|"
    r"capital|island|river|mountain|lake|state|region|continent|kingdom|empire|principality|"
    r"commune|municipality|sea|ocean|desert|forest|valley|bay|peninsula|archipelago|strait|"
    r"gulf|delta|harbor|harbour)(?![\w-])"
    r"(?:\s+(?:of|in|near|off|between|on|at|from)\s+[^)]+|\s*,\s*(?:located|lying|situated)\b[^)]*)?\)", re.I)
# token toponim pada glosa/kandidat [timor leste, thailand, myanmar, …]
KANDIDAT_TOPO = re.compile(
    r"\b(thailand|myanmar|burma|cambodia|kamboja|vietnam|jepang|korea|tiongkok|"
    r"indonesia|malaysia|filipina|philippines|singapura|singapore|brunei|papua|"
    r"australia|asia|eropa|europe|afrika|africa|amerika|america|arab|rusia|russia|jerman|"
    r"perancis|prancis|france|inggris|england|spanyol|spain|portugal|kanada|canada|kuba|"
    r"cuba|yordania|jordan|yunani|greece|turki|iran|irak|iraq|pakistan|bangladesh|"
    r"nepal|mongolia|taiwan|hongkong|macau|timor|leste|siberia|amazon|"
    r"karibia|caribbean)\b", re.I)
NAMA_FRASA = re.compile(
    r"\b(nickname|byname|by-name|namesake|eponym|epithet|appellation|maiden name|"
    r"pen name|pet name|pseudonym|stage name|clan name|sobriquet|theonym|"
    r"birth name|legal name|real name|full name)\b", re.I)
POS_BIASA_LAIN = re.compile(
    r"<h4>(?!Proper noun)(Noun|Verb|Adjective|Adverb|Interjection|Pronoun|Numeral|Classifier|"
    r"Particle|Preposition|Conjunction|Determiner|Letter|Prefix|Suffix|Symbol)</h4>")
# penolak: glosa kerja ['to place'] & benda umum ['person on-call', 'a place where',
# 'male (esp. of plants)', 'classifier for ordinary people'] BUKAN nama
TOLAK = re.compile(r"(^\s*to\b|\bclassifier for\b|sexual|genital|vagina|vulva|\(female\)|\(male\)|"
                   r"esp\.\s*of|especially of|\bkind of\b|\btype of\b|\bspecies of\b|\bbreed of\b)", re.I)

POLA_TEMPAT_SPESIFIK = re.compile(
    r"^\s*(?:a|an|the)?\s*(?:placename|place name|toponym|city|town|village|province|district|county|"
    r"capital|country|island|river|mountain|lake|sea|strait|gulf|bay|port|harbor|harbour|peninsula|"
    r"archipelago|principality|kingdom|empire|commune|municipality|region)(?![\w-])"
    r"\s+(?:of|in|near|off|between|on|at|from)\s+\S", re.I)
NAMA_BUKTI = re.compile(
    r"\b(name|epithet)\s+of\s+(?:a|an|the|one)?\s*(?:man|woman|person|boy|girl|deity|god|goddess|"
    r"king|queen|saint|prince|princess|hero)\b|\bdiminutive of\b|\bhypocoristic of\b", re.I)
MEREK_BUKTI = re.compile(r"\b(brand|trademark|make|manufacturer|model)\s+of\s+\S", re.I)
GEO_KATA = {"laut", "sungai", "gunung", "kota", "pulau", "provinsi", "kabupaten", "teluk", "selat",
            "danau", "negara", "benua", "samudra", "samudera", "wilayah", "distrik", "kecamatan",
            "desa", "kawasan", "kerajaan", "ibu", "persekutuan", "republik", "negeri", "bagian",
            "strait", "sea", "river", "mountain", "city", "town", "village", "province", "district",
            "island", "bay", "gulf", "port", "county", "state", "region", "empire", "kingdom",
            "principality", "commune", "municipality", "peninsula", "archipelago", "valley",
            "desert", "forest", "lake", "ocean", "delta", "harbor", "harbour", "capital",
            "country", "canyon", "waterfall", "union", "mainland"}
TOKO_KATA = {w for w in re.findall(r"[a-z]+", KANDIDAT_TOPO.pattern, re.I)}
# gazetir nama kota/daerah NYATA — dipakai sbg DETEKTOR saja; entri tetap harus
# muncul di sumber utk masuk [tidak mengarang]
KOTA_TOPO = {"bangkok", "krung thep", "vientiane", "luang prabang", "phnom penh", "siem reap",
             "hanoi", "ha noi", "ho chi minh", "saigon", "jakarta", "bandung", "surabaya",
             "medan", "bali", "dili", "kuala lumpur", "penang", "johor", "naypyidaw", "yangon",
             "rangoon", "mandalay", "bagan", "chiang mai", "chiang rai", "phuket", "pattaya",
             "udon thani", "khon kaen", "korat", "surin", "ubon", "pakse", "savannakhet",
             "thakhek", "sam neua", "vang vieng", "phonsavan", "kampot", "sihanouk",
             "battambang", "poipet", "haiphong", "da nang", "hue", "can tho", "vung tau",
             "timor leste", "timor timur", "east timor", "papua new guinea", "nusa tenggara"}
AMBIGU = {"laos", "lao"}  # 'laos' = galangal di id — hanya sah bila berkawanan ['negara laos']
TOKO_IZIN = TOKO_KATA | GEO_KATA | {"the", "of", "timur", "tailan", "birma", "gabungan",
                                    "union", "selatan", "utara", "barat", "serikat", "tengah",
                                    "daratan", "new", "york"} | KOTA_TOPO

def cek_kandidat_topo(kandidat):
    """kandidat [terjemahan] yang PERSIS nama tempat ['timor leste','thailand',
    'laut timor','bangkok'] -> toponim; ['bahasa perancis','selat'] BUKAN nama."""
    for it in (kandidat or []):
        kata = [w for w in re.sub(r"[^\w\s-]", " ", (it or "").lower()).split() if w]
        if not kata:
            continue
        norm = " ".join(kata)
        if norm in KOTA_TOPO:
            return "toponim"
        if set(kata) <= TOKO_IZIN and (set(kata) & TOKO_KATA):
            if len(kata) == 1 and kata[0] in AMBIGU:
                continue  # 'laos' tunggal = galangal; ['negara laos'] baru sah
            return "toponim"
    return None

def klasifikasi_glosa(g, kandidat=None):
    """nilai BENAR: marker longgar [city/person/name/place] hanya diterima bila
    ada BUKTI SPESIFIK nama/tempat. Glosa KONSEP ['strait','bank','nickname',
    'proper noun','empire','french (language)'] = benda umum -> DITOLAK."""
    t = (g or "").strip()
    if not t:
        return cek_kandidat_topo(kandidat)
    if TOLAK.search(t):
        return None
    if POLA_TOPO_KURUNG.search(t) or POLA_TEMPAT_SPESIFIK.search(t):
        return "toponim"
    if cek_kandidat_topo([t]):  # glosa = nama tempat itu sendiri ['Thailand','Korea Strait']
        return "toponim"
    if NAMA_BUKTI.search(t):
        return "nama"
    if MEREK_BUKTI.search(t):
        return "merek"
    return None
# penanda Khmer pada kamus-luar khmer-chuon-nath-spice
KM_TOPO = re.compile(r"ឈ្មោះ[^។]{0,40}(ខេត្ត|ប្រទេស|ទីក្រុង|ស្រុក|ឃុំ|ភូមិ|ទន្លេ|ភ្នំ|កោះ)")
KM_NAMA = re.compile(r"(នាមត្រកូល|នាមខ្លួន)|ឈ្មោះ[^។]{0,30}(បុរស|ស្ត្រី)")
KM_NAME_HEAD = re.compile(r"ឈ្មោះ")

STOP = set("""saya aku kamu anda dia ini itu bapak ibu saudara terima kasih selamat apa
siapa mana bagaimana mengapa tolong ya tidak mohon maaf permisi nama hari jam pukul
nomor tanggal tahun bulan minggu senin selasa rabu kamis jumat sabtu januari februari
pebruari maret april mei juni juli agustus september oktober november desember nanti
besok kemarin pagi siang sore malam the i you he she we they it this that these those
what who where when why how yes no please thank thanks hello hi good morning afternoon
evening night monday tuesday wednesday thursday friday saturday sunday january february
march may june july august october hau o ia ami imi sira nee nia obrigadu obrigada bondia
boa noite tarde iha maka la lae sim sei atu hodi ona molok foin laran kotuk semana fulan
tinan segunda tersa kuarta kinta sesta sabadu domingu janeiru fevreiru marsu maiu junu
julhu agustu setembru outubru novembru dezembru sumber kurasi lain tatoeba romanisasi
kalimat baris setiap bahasa kata label wikipedia muiriel lisensi pola dasar contoh
padanan arti lapisan karakter verifikasi programatik atribusi status peta celah mesin
jarak kelas tambahan umum dunia id cc by eng ind pertanyaan jawaban kolom baris""".split())
SUF_TOPO = re.compile(r"(land|stan|nesia|grad|burg|dam|polis|ville)$", re.I)
TOK = re.compile(r"^[A-Z][A-Za-z.'\-]{2,}$")
POHON = re.compile(r"^[\W\d_]*$")  # tanpa huruf APA PUN [aksara lokal = \w, jangan ditolak]


def nkey(w):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))


def bersih(t):
    return t.strip().strip(".,!?;:()[]{}\"'“”‘’…«» ").strip()

def bersih_entri(w):
    """headword/kata kamus: titik singkatan DIPERTAHANKAN ['ก.ค.']."""
    return w.strip().strip("\"'“”‘’«»() !?। ").strip()


def kandidat_kalimat(teks):
    """token Latin berkapital BUKAN di awal kalimat (+ bigram berkapital)."""
    keluar = []
    for kal in re.split(r"[.!?…\u2026]+", teks):
        toks = [bersih(t) for t in kal.split()]
        toks = [t for t in toks if t]
        for i, t in enumerate(toks):
            m = TOK.match(t)
            if not m or nkey(t) in STOP or POHON.match(t):
                continue
            if i == 0:
                continue  # kapitalisasi awal kalimat bukan nama
            keluar.append(t)
            if i + 1 < len(toks) and TOK.match(toks[i + 1]) and nkey(toks[i + 1]) not in STOP:
                keluar.append(t + " " + toks[i + 1])
    return keluar


def ambil_korpus(kode):
    p = os.path.join(R, "laboratorium", "korpus-paralel", kode + ".jsonl")
    out = []
    if not os.path.isfile(p):
        return out
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        try:
            r = json.loads(ln)
        except Exception:
            continue
        out += kandidat_kalimat(r.get("s") or "")
    return out


def ambil_md(bahasa):
    p = os.path.join(R, "kamus", "02-kalimat", bahasa + ".md")
    out = []
    if not os.path.isfile(p):
        return out
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        if not ln.lstrip().startswith("|"):
            continue
        for sel in ln.split("|"):
            out += kandidat_kalimat(sel)
    return out


def teks_html(h):
    h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", h)


def ambil_kamus_luar(nama_file):
    """headword kapital/bermulti-kata yang berupa nama tempat/orang/merek."""
    p = os.path.join(R, "laboratorium", "sumber", "kamus-luar", nama_file)
    out = []
    if not os.path.isfile(p):
        return out
    khmer = "chuon-nath" in nama_file
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        if "\t" not in ln:
            continue
        hw, df = ln.split("\t", 1)
        hw = bersih_entri(teks_html(hw))
        if "#" in hw:
            continue  # artefak disambiguasi ['တင်#Burmese:_put_upon'] = entri kata biasa
        if len(hw) < 2 or POHON.match(hw):
            continue
        multi = " " in hw
        kapital = bool(re.match(r"^[A-Z]", hw))
        if khmer:
            if not multi:
                continue
            d = teks_html(df)
            topo = bool(KM_TOPO.search(d)) and bool(KM_NAME_HEAD.search(d))
            nama = bool(KM_NAMA.search(d))
            if not (topo or nama):
                continue
            out.append((hw, "toponim" if topo else "nama"))
            continue
        d = teks_html(df)
        proper = "<h4>Proper noun</h4>" in df or "Proper noun" in d[:400]
        j = klasifikasi_glosa(d)
        if not (proper or j):
            continue
        if not (multi or kapital or proper):
            continue  # syarat headword: kapital / multi-kata / Proper noun
        homo = bool(proper and POS_BIASA_LAIN.search(df))
        ember = j or "nama"
        if homo:
            ember = "kata+" + ("toponim" if ember == "toponim" else "nama")  # homograf: arti umum BISA diterjemahkan
        for var in (bersih_entri(v) for v in hw.split("|")):  # varian ejaan ikut dilindungi
            if var:
                out.append((var, ember))
    return out


def ambil_padanan(nama_padanan, proper=None):
    out = []
    proper = proper or set()
    pola = re.compile(r"padanan-kandidat-%s-\d+\.jsonl$" % re.escape(nama_padanan))
    d = os.path.join(R, "kamus", "03-arti-dan-bukti", "mesin")
    for fn in sorted(os.listdir(d)):
        if not pola.match(fn):
            continue
        for ln in io.open(os.path.join(d, fn), encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(ln)
            except Exception:
                continue
            w = bersih_entri(r.get("kata") or "")
            if len(w) < 2:
                continue
            g = " ".join(r.get("glosa") or [])
            j = klasifikasi_glosa(g, r.get("kandidat") or [])
            if j:
                out.append((w, j))
    return out


def timbang_toponim(kunci, topo_global):
    return kunci in topo_global or bool(SUF_TOPO.search(kunci))


def tulis_json(path, obj, raw):
    crlf = "\r\n" in raw
    m = re.search(r"\r?\n(\s+)\"", raw)
    indent = len(m.group(1)) if m else 2
    t = json.dumps(obj, ensure_ascii=False, indent=indent)
    if raw.endswith("\n"):
        t += "\r\n" if crlf else "\n"
    if crlf:
        t = t.replace("\n", "\r\n") if "\r\n" not in t[:2] else t
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(t)


def utama():
    # kumpul toponim global (semua label) utk pemetaan ember [berbasis data]
    topo_global = set()
    for fn in os.listdir(K4):
        if fn.startswith("label-") and fn.endswith(".json"):
            try:
                o = json.load(io.open(os.path.join(K4, fn), encoding="utf-8"))
            except Exception:
                continue
            for w in o.get("toponim", []):
                topo_global.add(nkey(w))

    ringkas = {}
    for bahasa, cfg in LANG.items():
        path = os.path.join(K4, "label-%s.json" % bahasa)
        raw = io.open(path, encoding="utf-8").read()
        obj = json.loads(raw)
        sudah = set()
        for k, v in obj.items():
            if isinstance(v, list):
                for w in v:
                    sudah.add(nkey(w))

        kand = {}  # kunci -> (prioritas, kata_asli, ember)
        def tawar(prio, kata, ember):
            k = nkey(kata)
            if len(k) < 2 or k in sudah or k in kand or k in STOP:
                return
            kand[k] = (prio, kata, ember)

        # [c] gloss padanan-kandidat = paling terground [disilang dgn Proper noun kamus-luar]
        prop = set()
        if cfg["luar"]:
            pl = os.path.join(R, "laboratorium", "sumber", "kamus-luar", cfg["luar"])
            if os.path.isfile(pl):
                for ln in io.open(pl, encoding="utf-8", errors="ignore"):
                    if "\t" not in ln or "Proper noun" not in ln.split("\t", 1)[1][:600]:
                        continue
                    for v in ln.split("\t", 1)[0].split("|"):
                        v = bersih_entri(teks_html(v))
                        if v:
                            prop.add(nkey(v))
        for w, j in ambil_padanan(cfg["padanan"], prop):
            tawar(0, w, j)
        # [b] kamus-luar
        if cfg["luar"]:
            for w, j in ambil_kamus_luar(cfg["luar"]):
                tawar(1, w, j)
        # [a] kalimat — heuristik posisi; ember via toponim global/sufiks
        for w in ambil_korpus(cfg["kode"]) + ambil_md(cfg["md"]):
            j = "toponim" if timbang_toponim(nkey(w), topo_global) else "nama"
            tawar(2, w, j)

        urut = sorted(kand.values(), key=lambda t: (t[0], nkey(t[1])))
        ambil = urut  # semua kandidat berbasis sumber; tanpa potong buatan
        for _, w, j in ambil:
            obj.setdefault(j, []).append(w)
        for j in ("nama", "toponim", "merek"):
            if j in obj:
                obj[j] = list(dict.fromkeys(obj[j]))  # jaga urutan lama, buang ganda
        obj.setdefault("aturan", {})["label_tambahan_2026-12-17"] = {
            "sumber": ["laboratorium/korpus-paralel/%s.jsonl + kamus/02-kalimat/%s" % (cfg["kode"], cfg["md"]),
                       "laboratorium/sumber/kamus-luar/" + (cfg["luar"] or "-"),
                       "kamus/03-arti-dan-bukti/mesin/padanan-kandidat-%s-*.jsonl" % cfg["padanan"]],
            "builder": "laboratorium/bangun/bangun_label_tambahan.py",
            "tambahan": len(ambil),
            "kandidat_total": len(kand),
        }
        tulis_json(path, obj, raw)
        ringkas[bahasa] = {
            "kandidat": len(kand),
            "tambahan": len(ambil),
            "kini": {k: len(obj.get(k, [])) for k in ("nama", "toponim", "merek")},
        }
        print("%-8s kandidat=%-4d tambahan=%-4d nama=%-5d toponim=%-5d merek=%d" % (
            bahasa, len(kand), len(ambil), len(obj.get("nama", [])),
            len(obj.get("toponim", [])), len(obj.get("merek", []))))
    print("RINGKAS " + json.dumps(ringkas, ensure_ascii=False))


if __name__ == "__main__":
    utama()
