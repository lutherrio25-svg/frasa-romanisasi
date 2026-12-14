# -*- coding: utf-8 -*-
"""BANGUN SWADHES FINAL — 9 bahasa [en/ja/th/vi/ru wiki · ms/tl JSON lama ·
zh/ko pengetahuan] x Swadesh Indonesia [git 5970e73] -> 01 bank [merge] ·
04 pos turunan konsep · 05 inventaris. Semua ditandai jujur sumbernya."""
import io, os, re, sys, json, subprocess, unicodedata

R = "C:/Users/STAR Corps/Documents/frasa"
SW = os.path.join(R, "laboratorium", "sumber", "swadesh")
K1 = os.path.join(R, "kamus", "07-terverifikasi")
K4M = os.path.join(R, "kamus", "04-tata-bahasa", "mesin")
K5 = os.path.join(R, "kamus", "05-perluasan-frekuensi")
nkey = lambda w: re.sub(r"\s+", " ", unicodedata.normalize("NFC", w.strip().lower()))
ROW = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")

teks = subprocess.run(["git", "show", "5970e73:kamus/07-terverifikasi/indonesian.md"],
                      capture_output=True, text=True, cwd=R, encoding="utf-8").stdout
id_map = {}
for ln in teks.splitlines():
    m = re.match(r"^\| (\d+) \| ([^|]+?) \|", ln)
    if m:
        id_map[m.group(1)] = [x.strip() for x in m.group(2).split(",")][0]

POS_KONSEP = {}
for i in range(1, 208):
    POS_KONSEP[i] = "kata benda"
for i in range(43, 107):
    POS_KONSEP[i] = "kata kerja"
for i in range(108, 151):
    POS_KONSEP[i] = "kata sifat"
for i in range(71, 78):
    POS_KONSEP[i] = "kata bilangan"

def pos_konsep(no, arti):
    a = (arti or "").lower()
    if a.startswith(("mem", "ber", "me", "di", "ter", "pe")) or a in ("makan", "minum", "tidur"):
        return "kata kerja"
    return POS_KONSEP.get(no, "kata benda")

# ---- sumber ----
sumber = {}
extra = json.load(io.open(os.path.join(SW, "swadesh_extra.json"), encoding="utf-8"))
sumber["english"] = ("en", extra["en"], "Swadesh Wiktionary Germanic")
sumber["japanese"] = ("ja", extra["ja"], "Swadesh Wiktionary Japonic")
sumber["thai"] = ("th", extra["th"], "Swadesh Wiktionary Kra-Dai")
sumber["vietnamese"] = ("vi", extra["vi"], "Swadesh Wiktionary Austroasiatic")

# ru dari render Slavic [kolom 8]
ru = {}
t = io.open(os.path.join(SW, "sla_render.html"), encoding="utf-8", errors="ignore").read()
for r in re.findall(r"<tr>.*?</tr>", t, re.S):
    cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)]
    if len(cells) >= 9 and cells[0].isdigit():
        v = re.sub(r"\s*\([^)]*\)", "", cells[8]).strip()
        if v:
            ru.setdefault(int(cells[0]), []).extend([x.strip() for x in v.split(",") if x.strip()])
sumber["russian"] = ("ru", ru, "Swadesh Wiktionary Slavic")

# ms/tl dari JSON lama
old = json.load(io.open(os.path.join(R, "laboratorium", "sumber", "swadesh_wiktionary.json"), encoding="utf-8"))["sw"]
def parse_old(d):
    out = {}
    for no, s in d.items():
        kata = re.findall(r"\[([^]]+)\]\(", s)
        if kata:
            out[int(no)] = kata[:2]
    return out
sumber["malay"] = ("ms", parse_old(old.get("ms", {})), "Swadesh Wiktionary [JSON 2026-12-11]")
sumber["tagalog"] = ("tl", parse_old(old.get("tl", {})), "Swadesh Wiktionary [JSON 2026-12-11]")

# zh/ko dari pengetahuan [ditandai jujur]
ZH = {1: "我", 2: "你", 5: "他", 6: "她", 8: "我们", 10: "他们", 16: "这", 17: "那",
 21: "谁", 22: "什么", 23: "哪里", 24: "何时", 25: "怎么", 28: "都", 29: "多",
 30: "少", 31: "其他", 33: "水", 36: "雨", 38: "石头", 39: "沙", 41: "云",
 42: "烟", 43: "火", 44: "灰", 46: "路", 48: "山", 51: "树", 52: "叶", 53: "根",
 54: "花", 56: "果", 57: "种子", 59: "树皮", 60: "花", 62: "地", 64: "天空",
 66: "雪", 67: "冰", 69: "太阳", 70: "月亮", 71: "星", 72: "一", 73: "二",
 74: "三", 75: "四", 76: "五", 77: "六", 78: "七", 79: "八", 80: "九", 81: "十",
 82: "男人", 83: "女人", 85: "孩子", 87: "妻子", 88: "丈夫", 89: "母亲", 90: "父亲",
 92: "动物", 94: "鱼", 95: "鸟", 96: "狗", 97: "虱子", 98: "蛇", 100: "虫",
 102: "脸", 103: "头发", 104: "头", 105: "眼", 106: "耳", 107: "鼻", 108: "嘴",
 109: "牙", 110: "舌", 112: "指甲", 113: "爪", 114: "脚", 115: "腿", 116: "膝",
 117: "手", 118: "翼", 119: "肚", 120: "颈", 121: "背", 123: "乳", 124: "心",
 125: "肝", 128: "喝", 131: "咬", 133: "吐", 135: "吹", 136: "呼吸", 137: "笑",
 140: "看", 142: "听", 144: "知道", 146: "想", 148: "闻", 150: "怕", 151: "睡",
 154: "活", 156: "死", 158: "杀", 160: "游泳", 161: "飞", 163: "走", 166: "来",
 168: "躺", 170: "坐", 172: "站", 175: "给", 177: "拿", 180: "洗", 184: "拉",
 185: "推", 187: "扔", 189: "系", 192: "数", 194: "说", 196: "唱", 198: "玩",
 200: "浮", 202: "流", 204: "冻", 206: "胀"}
KO = {1: "나", 2: "너", 5: "그", 6: "그녀", 8: "우리", 10: "그들", 16: "이것",
 17: "저것", 21: "누구", 22: "무엇", 23: "어디", 24: "언제", 25: "어떻게",
 28: "모두", 29: "많은", 30: "적은", 31: "다른", 33: "물", 36: "비", 38: "돌",
 39: "모래", 41: "구름", 42: "연기", 43: "불", 46: "길", 48: "산", 51: "나무",
 52: "잎", 53: "뿌리", 54: "꽃", 56: "열매", 59: "껍질", 62: "땅", 64: "하늘",
 66: "눈", 67: "얼음", 69: "해", 70: "달", 71: "별", 72: "하나", 73: "둘",
 74: "셋", 75: "넷", 76: "다섯", 77: "여섯", 78: "일곱", 79: "여덟", 80: "아홉",
 81: "열", 82: "남자", 83: "여자", 85: "아이", 87: "아내", 88: "남편",
 89: "어머니", 90: "아버지", 92: "동물", 94: "물고기", 95: "새", 96: "개",
 98: "뱀", 102: "얼굴", 103: "머리카락", 104: "머리", 105: "눈", 106: "귀",
 107: "코", 108: "입", 109: "이", 110: "혀", 114: "발", 116: "무릎", 117: "손",
 118: "날개", 119: "배", 120: "목", 121: "등", 123: "젖", 124: "심장",
 125: "간", 128: "마시다", 131: "깨물다", 137: "웃다", 140: "보다", 142: "듣다",
 144: "알다", 151: "자다", 156: "죽다", 158: "죽이다", 160: "수영하다",
 161: "날다", 163: "걷다", 166: "오다", 170: "앉다", 172: "서다", 175: "주다",
 180: "씻다", 194: "말하다"}
sumber["chinese"] = ("zh", {k: [v] for k, v in ZH.items()}, "Kurasi Sumber Lain [Wiktionary Sinitic kena limit]")
sumber["korean"] = ("ko", {k: [v] for k, v in KO.items()}, "Kurasi Sumber Lain [Wiktionary Koreanic tidak ada]")

for nama, (kode, konsep, sumber_nama) in sumber.items():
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
    pos_baru, n = [], 0
    for no0 in sorted(konsep, key=lambda x: int(x)):
        no = int(no0)
        arti = id_map.get(str(no), "")
        if not arti or arti == "—":
            continue
        for w in konsep[no0][:2]:
            k = nkey(w)
            if not k or k in punya:
                continue
            rom = w if w.isascii() else ""
            rows.append((w, rom, arti, no))
            punya.add(k)
            pos_baru.append({"kata": w, "pos": [], "golongan": [pos_konsep(no, arti)],
                             "sumber": "%s konsep %d" % (sumber_nama, no)})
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
    print("%-10s 01 +%d [total %d] · 04 +%d · sumber: %s" % (nama, n, len(rows), len(pos_baru), sumber_nama), flush=True)
print("SELESAI")
