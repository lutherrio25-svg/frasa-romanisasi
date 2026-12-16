# -*- coding: utf-8 -*-
"""Perluas ground-truth bench: tarik pasangan Tatoeba ber-IND (to=ind) per bahasa.
Sumber+lisensi sama dengan 02-kalimat: Tatoeba CC BY 2.0 FR · atribusi via ID.
Keluaran: baris tabel ditambahkan ke 03/padanan-kalimat-tatoeba.md (seksi
'Tambahan ground-truth') — otomatis terbaca uji_terjemahan.py.
Pakai: python tarik_tatoeba_ind.py [--jumlah 200]"""
import io, os, sys, json, time, urllib.request, urllib.parse

K3 = "C:/Users/STAR Corps/Documents/frasa/kamus/03-arti-dan-bukti"
KODE = {"thai": "tha", "japanese": "jpn", "chinese": "cmn", "korean": "kor",
        "arabic": "ara", "vietnamese": "vie",
        "tagalog": "tgl", "malay": "zsm", "russian": "rus", "english": "eng"}
JUMLAH = 200
if "--jumlah" in sys.argv:
    JUMLAH = int(sys.argv[sys.argv.index("--jumlah") + 1])

def tarik(t3, batas):
    """(src_text, src_id, ind_text, ind_id, jarak) dari API Tatoeba."""
    keluar = []
    skip = 0
    while len(keluar) < batas:
        q = urllib.parse.urlencode({"from": t3, "to": "ind", "sort": "created",
                                    "limit": 100, "page": 1 + skip // 100})
        url = "https://tatoeba.org/en/api_v0/search?" + q
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                d = json.load(r)
        except Exception as e:
            print("   galat %s: %s" % (t3, e))
            break
        hasil = d.get("results") or []
        if not hasil:
            break
        for row in hasil:
            # FIX 2026-12-16: API Tatoeba MENGABAIKAN from=kode-tak-dikenal
            # ['msa' bukan kode Tatoeba; Malay='zsm'] sehingga SEMUA bahasa
            # lolos — wajib validasi row['lang'] == bahasa yang diminta.
            if row.get("lang") != t3:
                continue
            tr = row.get("translations") or [[], []]
            langsung = tr[0] if len(tr) > 0 else []
            tak_langsung = tr[1] if len(tr) > 1 else []
            kandidat = ([(t, 1) for t in langsung if t.get("lang") == "ind"] +
                        [(t, 2) for t in tak_langsung if t.get("lang") == "ind"])
            if kandidat:
                t, jarak = kandidat[0]
                keluar.append((row["text"], row["id"], t["text"], t["id"], jarak))
            if len(keluar) >= batas:
                break
        skip += 100
        if skip > 2000:
            break
        time.sleep(0.3)
    return keluar

baris = ["", "## 99. Tambahan ground-truth (API Tatoeba `to=ind`, 2026-12-11)",
         "", "Ditarik otomatis `laboratorium/tarik_tatoeba_ind.py` — CC BY 2.0 FR, atribusi via ID.",
         "Jarak 1 = terjemahan langsung · 2 = transitif.", ""]
total = 0
for nama, t3 in KODE.items():
    pas = tarik(t3, JUMLAH)
    if not pas:
        print("%-10s 0 pasangan" % nama, flush=True)
        continue
    baris.append("### %s (tambahan)" % nama)
    baris.append("")
    baris.append("| № | Kalimat (sumber) | ID sumber | Padanan (IND) | ID padanan | Jarak |")
    baris.append("|---|---|---|---|---|---|")
    for i, (s, sid, t, tid, j) in enumerate(pas, 1):
        baris.append("| %d | %s | `%s` | %s | `%s` | %d (ind) |" %
                     (i, s.replace("|", "/"), sid, t.replace("|", "/"), tid, j))
    baris.append("")
    total += len(pas)
    print("%-10s %d pasangan" % (nama, len(pas)), flush=True)
    time.sleep(0.5)

io.open(os.path.join(K3, "padanan-kalimat-tatoeba.md"), "a", encoding="utf-8",
        newline="\n").write("\n".join(baris) + "\n")
print("TOTAL %d pasangan ditambahkan -> padanan-kalimat-tatoeba.md" % total)
