# -*- coding: utf-8 -*-
"""Fix tahap 3: (a) tanda stres U+0300-036F dibuang utk Latin/Kiril di kunci
lookup [bank 'вы́пить' vs input 'выпить' tak pernah cocok]; (b) probe P1 pakai
2 token [kata tunggal bisa melewati _reorder]; (c) checker P2: K-fronting SAH
menurut hukum operator ['di tokyo dia bekerja' valid] + kata tanya 'di mana'
bukan pelanggaran."""
import io, re

# ---- (a) engine: normalisasi tanda stres ----
p = "mesin/terjemahan.py"
t = io.open(p, encoding="utf-8").read()
if "STRES_DIBUANG" not in t:
    t = t.replace("def _kunci(kode, s):",
'''STRES_DIBUANG = {"ru", "en", "id", "ms", "tl", "vi", "tet", "la", "el", "uk", "pl"}

def _kunci(kode, s):
    if s and kode in STRES_DIBUANG:
        s = __import__("unicodedata").normalize("NFD", s)
        s = "".join(c for c in s if not (0x300 <= ord(c) <= 0x36F))
        s = __import__("unicodedata").normalize("NFC", s)''')
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("OK engine: tanda stres dibuang utk Latin/Kiril")
else:
    print("engine sudah")

# ---- (b)+(c) battery ----
p2 = "alat/uji_tahap3.py"
t = io.open(p2, encoding="utf-8").read()
t = t.replace('        teks = ("1 " + w) if kode not in ("ja", "zh", "th", "km", "lo", "my") else ("หนึ่ง " + w if kode == "th" else w)\n', '')
t = t.replace('            T.terjemahkan(w, kode)', '            T.terjemahkan(w + " " + w, kode)')
t = t.replace('''        posisi = [out.find(k) for k in K_DEPAN if k in out]
        if not posisi:
            p2_ok += 1
        else:
            awal_k = min(p for p in posisi if p >= 0)
            # K boleh di awal hanya bila K-fronting [klausa] — hukum: K frasa
            # tak boleh DIIKUTI kata kerja utama setelahnya [berarti nyelip di tengah]
            sesudah = out[awal_k + 20:]
            # nilai kasar: frasa K harus berada di 40% terakhir atau jadi satu2nya frasa
            if awal_k >= len(out) * 0.5 or " " not in out[awal_k:].strip():
                p2_ok += 1
            else:
                gagal2.append((nama, out[:50]))''',
'''        posisi = [out.find(k) for k in K_DEPAN if k in out and
                  not out[max(0, out.find(k) - 0):].startswith(("di mana", "ke mana", "dari mana"))]
        posisi = [p for p in posisi if p >= 0]
        if not posisi or "di mana" in out or "ke mana" in out:
            p2_ok += 1              # kata tanya: fronting sah, bukan pelanggaran
        else:
            awal_k = min(posisi)
            # hukum operator: K di AKHIR sah · K difronting ['di tokyo dia
            # bekerja'] juga SAH · yang SALAH = K di TENGAH [menyela S-P-O]
            if awal_k >= len(out) * 0.5 or awal_k <= 3 or " " not in out[awal_k:].strip():
                p2_ok += 1
            else:
                gagal2.append((nama, out[:50]))''')
io.open(p2, "w", encoding="utf-8", newline="\n").write(t)
print("OK battery: probe 2-token + checker K-fronting")
