# -*- coding: utf-8 -*-
"""uji_ab_rephrase.py — uji A/B penghalus kalimat [mesin/rephrase.py].

KATAID_REPHRASE=0 [sebelum] vs =1 [sesudah] pada 20 kalimat ja->id:
10 baris lirik [昼間の流れ星 dst] + 10 kalimat harian. 10 contoh pertama
ditampilkan sebelum/sesudah; 20 lengkap -> uji_ab_rephrase.hasil.json.
Deterministik: hasil sama tiap kali dijalankan.
Pakai: python laboratorium/uji/uji_ab_rephrase.py
"""
import io
import os
import sys
import json

os.environ["TERJEMAH_ONLINE"] = "0"
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(R, "mesin"))
import terjemahan  # noqa: E402

# 10 baris lirik [sudah diterjemahkan jalur ja] + 10 kalimat harian
KALIMAT = [
    "昼間の流れ星 電車で追いかけて",
    "この景色を見慣れている。",
    "彼女を抱き寄せた。",
    "見慣れた街角で待ち合わせ",
    "涙がこぼれる前に手を握って",
    "星が降る夜に君を思い出す",
    "光の速さで駆け抜けていく",
    "何度でもまた会えるように",
    "夕暮れ時の風に吹かれ",
    "手紙を書いた。",
    "私は毎朝コーヒーを飲む。",
    "昨日映画を見た。",
    "彼は東京に住んでいる。",
    "この本は面白いです。",
    "駅まで歩く。",
    "妹がピアノを弾く。",
    "雨が降っている。",
    "明日図書館で勉強する。",
    "母が夕食を作った。",
    "電車で会社へ行く。",
]


def jalankan(kode):
    os.environ["KATAID_REPHRASE"] = kode
    return [terjemahan.terjemahkan(s, "ja", target="id") for s in KALIMAT]


sebelum = jalankan("0")
sesudah = jalankan("1")

print("=== UJI A/B PENGHALUS KALIMAT [KATAID_REPHRASE=0 vs =1] ===")
print("kalimat uji: %d [10 lirik + 10 harian, ja->id, TERJEMAH_ONLINE=0]" % len(KALIMAT))
for i in range(10):
    print("")
    print("%2d. [%s]" % (i + 1, KALIMAT[i]))
    print("    sebelum: %s" % sebelum[i])
    print("    sesudah : %s" % sesudah[i])
berubah = sum(1 for a, b in zip(sebelum, sesudah) if a != b)
print("")
print("berubah: %d/%d" % (berubah, len(KALIMAT)))

hasil = [{"ja": KALIMAT[i], "sebelum": sebelum[i], "sesudah": sesudah[i]}
         for i in range(len(KALIMAT))]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "uji_ab_rephrase.hasil.json")
io.open(out, "w", encoding="utf-8", newline="\n").write(
    json.dumps(hasil, ensure_ascii=False, indent=1))
print("20 lengkap -> %s" % out)
