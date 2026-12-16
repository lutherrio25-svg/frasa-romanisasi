#!/usr/bin/env python3
"""Unduh lirik LRC (bersinkron) multibahasa dari lrclib.net API publik (tanpa kunci).

Data uji INTERNAL saja — lihat README.md di folder ini untuk status hak cipta.
Dijalankan sekali untuk membangun korpus; hasil disimpan ke lrc/ + sumber.tsv.
"""
import json, os, re, time, urllib.parse, urllib.request

OUT = os.path.dirname(os.path.abspath(__file__))
API = "https://lrclib.net/api/search"
UA = {"User-Agent": "frasa-romanisasi-research/0.1 (internal test corpus)"}

ARTIS = {
    "en": ["The Beatles", "Queen", "Adele", "Ed Sheeran", "Taylor Swift",
           "Coldplay", "Bruno Mars", "Oasis"],
    "zh": ["周杰伦", "陈奕迅", "邓丽君", "林俊杰", "王菲", "五月天", "蔡依林", "李宗盛"],
    "ja": ["宇多田ヒカル", "米津玄師", "あいみょん", "YOASOBI", "中島みゆき",
           "Official髭男dism", "King Gnu", "back number"],
    "ko": ["아이유", "방탄소년단", "악동뮤지션", "TWICE", "EXO", "태연", "임영웅", "AKMU"],
    "th": ["Bodyslam", "บอดี้สแลม", "Potato", "โปเตโต้", "Slot Machine",
           "Getsunova", "Cocktail", "ดา เอ็นโดรฟิน"],
    "vi": ["Sơn Tùng M-TP", "Mỹ Tâm", "Hà Anh Tuấn", "Bích Phương", "Đen Vâu",
           "Hồ Ngọc Hà", "Phan Mạnh Quỳnh", "Hoàng Thùy Linh"],
    "ms": ["Siti Nurhaliza", "Faizal Tahir", "Hafiz Suip", "Elizabeth Tan",
           "Nabila Razali", "Dayang Nurfaizah", "Khai Bahar", "Aiman Tino"],
}
KUOTA = {"en": 30, "zh": 30, "ja": 30, "ko": 30, "th": 28, "vi": 28, "ms": 28}

SKRIP = {
    "zh": lambda t: re.search(r"[\u4e00-\u9fff]", t),
    "ja": lambda t: re.search(r"[\u3040-\u30ff]", t),
    "ko": lambda t: re.search(r"[\uac00-\ud7af]", t),
    "th": lambda t: re.search(r"[\u0e00-\u0e7f]", t),
    "en": lambda t: re.search(r"[A-Za-z]", t) and not re.search(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af\u0e00-\u0e7f]", t),
    "vi": lambda t: re.search(r"[A-Za-z]", t),
    "ms": lambda t: re.search(r"[A-Za-z]", t),
}
BARIS_LRC = re.compile(r"^\[(\d{1,2}:\d{2}(?:\.\d{1,3})?)\]")


def cari(artist):
    # catatan: parameter artist_name lrclib mengembalikan kosong; pakai q= lalu saring artis
    url = API + "?" + urllib.parse.urlencode({"q": artist, "limit": 20})
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    q = artist.lower()
    return [t for t in data
            if q in (t.get("artistName") or "").lower()
            or (t.get("artistName") or "").lower() in q]


def valid_synced(lrc):
    baris = [l for l in lrc.splitlines() if BARIS_LRC.match(l.strip())]
    teks = [BARIS_LRC.sub("", l).strip() for l in baris]
    teks = [t for t in teks if t]
    return len(teks) >= 8, teks


def main():
    os.makedirs(os.path.join(OUT, "lrc"), exist_ok=True)
    manifest = ["kode\tbahasa\tartis\tjudul\tsumber\thak-cipta"]
    total = {}
    for kode, artis in ARTIS.items():
        n, terlihat = 0, set()
        for a in artis:
            if n >= KUOTA[kode]:
                break
            try:
                hasil = cari(a)
            except Exception as e:
                print(f"  ! gagal cari {a}: {e}")
                continue
            time.sleep(0.4)
            for tr in hasil:
                if n >= KUOTA[kode]:
                    break
                lrc = (tr.get("syncedLyrics") or "").strip()
                if not lrc:
                    continue
                ok, teks = valid_synced(lrc)
                if not ok:
                    continue
                isi = "\n".join(teks)
                if not SKRIP[kode](isi):
                    continue
                kunci = (tr.get("trackName", ""), tr.get("artistName", ""))
                if kunci in terlihat:
                    continue
                terlihat.add(kunci)
                n += 1
                nama = f"{kode}-{n:03d}.lrc"
                with open(os.path.join(OUT, "lrc", nama), "w", encoding="utf-8") as f:
                    f.write(f"[ti:{tr.get('trackName','')}]\n[ar:{tr.get('artistName','')}]\n")
                    f.write(f"[al:{tr.get('albumName','')}]\n")
                    f.write(f"[by:frasa-uji-internal/lrclib]\n")
                    f.write(lrc + "\n")
                sumber = f"https://lrclib.net/api/get/{tr.get('id','')}"
                manifest.append(f"{nama}\t{kode}\t{tr.get('artistName','')}\t{tr.get('trackName','')}\t{sumber}\tuji-internal-saja-hak-cipta-pemilik")
        total[kode] = n
        print(f"{kode}: {n} lirik")
    with open(os.path.join(OUT, "sumber.tsv"), "w", encoding="utf-8") as f:
        f.write("\n".join(manifest) + "\n")
    print("TOTAL:", sum(total.values()), json.dumps(total))


if __name__ == "__main__":
    main()
