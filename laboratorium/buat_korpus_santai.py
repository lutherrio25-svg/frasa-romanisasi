# -*- coding: utf-8 -*-
"""Generator korpus pemula percakapan sehari-hari & media sosial Indonesia
-> laboratorium/sumber/santai/dialog_inti.txt (100% orisinal, Apache-2.0).
"""
import itertools, os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_FILE = os.path.join(_ROOT, "laboratorium", "sumber", "santai", "dialog_inti.txt")

def bangun_dialog_inti():
    kalimat = []

    # 1. Pola Ajakan, Permintaan, & Sapaan Sehari-hari
    sapaan = [
        "halo apa kabar", "hai lagi ngapain", "lagi di mana nih", "udah makan belum",
        "mau ke mana sih", "kok belum tidur", "jangan lupa makan ya", "hati hati di jalan ya",
        "sampai ketemu besok ya", "makasih banyak ya", "makasih banget ya", "maaf banget ya",
        "nggak apa apa kok", "santuy aja lagi", "tenang aja sih", "sabar ya",
        "beneran nih", "seriusan lo", "masa sih", "yang bener aja", "kok bisa gitu sih",
        "gimana ceritanya tuh", "kasih tahu aku dong", "tolong bantuin aku dong",
        "boleh minta tolong nggak", "pinjem bentar dong", "tungguin aku bentar ya",
        "bentar lagi nyampe nih", "aku udah di depan nih", "otw ke sana ya",
        "kabar kabarin ya kalau udah nyampe", "jangan telat ya", "ayo buruan berangkat",
        "yuk kita makan bareng", "nongkrong yuk", "ngopi dulu yuk", "gas terus",
    ]
    kalimat.extend(sapaan)

    # 2. Pola Subjek + Aspek + Verba Santai + Objek/Keterangan
    subjek = ["aku", "gue", "kamu", "lo", "dia", "kita", "mereka"]
    aspek_neg = ["lagi", "udah", "belum", "bakal", "nggak", "gak", "pengen", "mau", "harus", "bisa", "nggak bisa"]
    verba_obj = [
        "beli makanan", "beli buku baru", "beli kopi", "makan siang", "makan malam",
        "minum air", "minum es teh", "baca buku", "baca pesan kamu", "nonton film",
        "dengerin lagu", "main game", "kerja lembur", "belajar bahasa", "tidur siang",
        "pulang ke rumah", "pergi ke kantor", "pergi ke kampus", "nyari barang",
        "benerin laptop", "artiin kalimat ini", "nentuin jadwal", "ngasih kabar",
        "bilang sama dia", "ketemu temen lama", "jalan jalan sore", "istirahat bentar",
    ]
    partikel_ujung = ["", "nih", "sih", "kok", "ya", "deh", "tuh", "kan", "aja"]

    for s, a, vo in itertools.product(subjek[:5], aspek_neg, verba_obj[:14]):
        kalimat.append(f"{s} {a} {vo}")
    for s, a, vo, p in itertools.islice(
        itertools.product(["aku", "gue", "kamu", "dia"], ["lagi", "udah", "nggak", "pengen"], verba_obj, partikel_ujung[1:]),
        450,
    ):
        kalimat.append(f"{s} {a} {vo} {p}")

    # 3. Pola Kata Sifat + Penguat 'banget' (Khas Percakapan & Medsos)
    topik_benda = [
        "masakan ini", "kopi ini", "lagu ini", "filmnya", "bajunya", "tempatnya",
        "cuacanya hari ini", "jalanannya", "kerjanya", "orangnya", "kucingnya",
        "harganya", "kamarnya", "hp baru kamu", "ide kamu", "ceritanya",
    ]
    sifat = [
        "enak", "mahal", "murah", "bagus", "keren", "lucu", "imut", "cantik",
        "ganteng", "ramai", "sepi", "panas", "dingin", "jauh", "deket",
        "susah", "gampang", "cepat", "lama", "capek", "ngantuk", "lapar", "kenyang",
        "seru", "membosankan", "aneh", "simpel", "ribet", "jelas", "mantap",
    ]
    for tb, sf in itertools.product(topik_benda, sifat[:15]):
        kalimat.append(f"{tb} {sf} banget")
        kalimat.append(f"{tb} {sf} banget sih")
        kalimat.append(f"kok {tb} {sf} banget ya")

    # 4. Pola Tanya Percakapan & Ekspresi Emosi Medsos
    tanya_santai = [
        "kamu lagi di mana", "dia pergi ke mana sih", "kenapa kamu nggak bilang",
        "kenapa dia telat lagi", "gimana cara pakainya", "gimana menurut kamu",
        "kapan kita ketemu lagi", "kapan acaranya mulai", "siapa yang ngasih tahu",
        "apa maksudnya tuh", "ini punya siapa sih", "berapa harganya nih",
        "udah tahu belum kabarnya", "kamu setuju nggak", "boleh ikutan nggak",
        "aku kangen banget sama kamu", "aku capek banget hari ini", "seneng banget deh",
        "kesel banget sama dia", "kaget banget pas denger kabarnya", "bikin ngakak aja",
        "nggak nyangka bakal kayak gini", "yaudah deh terserah kamu aja",
    ]
    kalimat.extend(tanya_santai)

    # Deduplikasi sambil menjaga urutan
    unik = list(dict.fromkeys(k.strip() for k in kalimat if k.strip()))
    os.makedirs(os.path.dirname(OUT_FILE), exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(unik) + "\n")

    print(f"Berhasil membuat {len(unik)} kalimat percakapan -> {OUT_FILE}")

if __name__ == "__main__":
    bangun_dialog_inti()
