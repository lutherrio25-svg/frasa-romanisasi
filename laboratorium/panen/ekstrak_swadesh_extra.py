# -*- coding: utf-8 -*-
"""Ekstrak Swadesh utk en/ja/th/vi dari file wiki yang SUDAH ada
[Germanic col en · Japonic col ja · Kra-Dai col 01=Thai · Austro col 03=Viet]."""
import io, os, re, json

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW = os.path.join(R, "laboratorium", "sumber", "swadesh")

def ekstrak(path, kolom):
    out, no = {}, None
    pola = re.compile(r"^\|c=%s\| (.*)$" % re.escape(kolom))
    for ln in io.open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"^\|i=No[^|]*\| (\d+)", ln)
        if m:
            no = int(m.group(1))
            continue
        m2 = pola.match(ln.strip())
        if m2 and no:
            kata = re.findall(r"\{\{l\|[^|]*\|([^}|]+)", m2.group(1))
            kata += re.findall(r"\[\[([^|\]]+)\]\]", m2.group(1))
            kata = [k.strip() for k in kata if k.strip() and not k.startswith("various")
                    and not k.startswith("see ")]
            if kata:
                out.setdefault(no, []).extend(kata)
    return out

hasil = {
 "en": ekstrak(os.path.join(SW, "GermanicSwadeshlists.wiki"), "en"),
 "ja": ekstrak(os.path.join(SW, "JaponicSwadeshlists.wiki"), "ja"),
 "th": ekstrak(os.path.join(SW, "kradai.wiki"), "01"),
 "vi": ekstrak(os.path.join(SW, "austro.wiki"), "03"),
}
for k, v in hasil.items():
    print("%s: %d konsep · contoh %s" % (k, len(v), list(v.items())[:1]))
io.open(os.path.join(SW, "swadesh_extra.json"), "w", encoding="utf-8",
        newline="\n").write(json.dumps(hasil, ensure_ascii=False))
print("tersimpan -> swadesh_extra.json")
