"""Hindi/Devanagari — pipeline: anyascii (bukan IAST/ITRANS baku).
Musik Bollywood + Punjabi modern sangat populer."""
from common import jalankan, simpan

BAHASA = {
    "kode": "hi",
    "nama": "Hindi (Devanagari)",
    "aksara": "Devanagari",
    "catatan": "TERPASANG: aksharamukha IAST + PASCA-PROSES gaya kasual lirik — menang besar 0.465 -> 0.884",
    "pelajaran": [
        "2026-12-10: PASCA-PROSES GAYA MENANG — hipotesis 'diakritik' TERBUKTI "
        "SEBAGIAN SALAH: output lama anyascii memang polos tapi RUSAK (isk', rmg, "
        "maim, kesriya, Cmda), bukan IAST. Kini IAST (aksharamukha) dulu lalu "
        "pasca-proses gaya: buang schwa bawaan (jalatI->jalti, fikra->fikr, "
        "kAjala->kajal), vokal panjang kata-awal -> aa/ee HANYA bila kata berakhir "
        "vokal (bIte->beete, jAne->jaane, sArI->saari, jAUm̐->jaaun; supaya "
        "hAth->hath tetap 'hath'), ṃ/m̐->n, meṃ->mein, c->ch, v->w. "
        "Bench: recall MANUSIA 0.465 -> 0.884, precision 0.875 -> 0.988 "
        "(pasangan Kesariya, plafon pasangan = 0.884). Varian ejaan Indian-Lyrics-"
        "Romanizer (ā->aa, ī->ee, ū->oo SELALU -> kesariyaa/lagaaoon) DITOLAK "
        "bench: 0.558 vs 0.884. Sisa miss murni ejaan manusia (chhakoriyan, siyahi) "
        "dan artefak teks ref ('tеri' beraksara Kiril -> token t, ri).",
        "2026-12-09: PASANGAN BENCH DIPERBAIKI — fallback cari_entri lama "
        "(relevansi>=0.5) menerima original yang tak nyambung (judul 'Valeti "
        "Daaru (Romanized)' -> lagu lain) sehingga diff vs lagu salah; kini "
        "wajib >=1 kata judul ATAU relevansi>=0.75 + kata dicek tanpa "
        "diakritik. Dampak: recall MANUSIA hi0.266 ->0.465; sisa gap = gaya "
        "(ishq×27, da×8).",
        "2026-12-07: bench recall0.266/prec0.332 (2 lagu) — IAST sudah DITOLAK benchmark; anyascii dipakai (ishq×27 hilang = gaya lirik vs IAST); LLM poles DITOLAK guardrail (325→228)",
    ],
    "seeds": [
        "Arijit Singh तुम ही हो",
        "AP Dhillon Excuses",
        "Diljit Dosanjh Do You Know",
        "Neha Kakkar Karvaan",
        "Shreya Ghoshal Deewani Mastani",
        "Sidhu Moose Wala So High",
        "Arijit Singh Kesariya",
    ],
}

if __name__ == "__main__":
    h = jalankan(BAHASA)
    simpan(h)
    print(h.get("agregat"))
