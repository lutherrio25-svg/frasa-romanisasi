"""Test inti Kamus Terjemahan Latin SEA -> Indonesia (kamus-terjemahan).

Jalankan dari mana pun:  python kamus-terjemahan/tests/test_kamus_latin_id.py
Output:  OK  (exit code 0)

Pola runner sama dgn tests/test_agent_fondasi.py (main() + traceback + OK).
Offline penuh: tanpa jaringan, tanpa LLM, tanpa dependensi eksternal.

Data dibaca dari BANK KATA bersama: frasa/bank-kata/<bahasa>/bank.json.
"""
from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent          # frasa/kamus-terjemahan
sys.path.insert(0, str(AKAR))

import kamus_latin_id as kl  # noqa: E402, RUF100

BANK = AKAR.parent / "bank-kata"                       # frasa/bank-kata
# bahasa wajib punya kamus_dasar >=200 (vi = tahap awal, boleh lebih kecil)
WAJIB_BANYAK = ("ms", "tl", "tet")
MIN_DASAR = {"ms": 200, "tl": 200, "tet": 200, "vi": 100}


def _muat(nama: str) -> dict:
    return json.loads((BANK / nama / "bank.json").read_text(encoding="utf-8"))


def test_longest_match_frasa3_kata_menang():
    """Frasa 3 kata menang atas entri 1 kata di dalamnya (bukan kata-per-kata)."""
    # "maraming salamat" (3 kata) -> "terima kasih banyak";
    # kalau kalah dgn kata-per-kata hasilnya "maraming terima kasih"
    r = kl.terjemah_latin_id("maraming salamat", "tl")
    assert r["status"] == "aktif", r
    assert r["teks"] == "terima kasih banyak", r["teks"]
    # frasa 2 kata menang atas entri satu kata "umaga" -> "pagi"
    r2 = kl.terjemah_latin_id("magandang umaga", "tl")
    assert r2["status"] == "aktif", r2
    assert r2["teks"] == "selamat pagi", r2["teks"]
    assert "magandang" not in r2["teks"], "kata di luar frasa jangan dikarang"


def test_fallback_kata_dasar():
    """Kata tunggal ada di kamus_dasar -> diterjemahkan (bukan cuma frasa)."""
    r = kl.terjemah_latin_id("kereta", "ms")
    assert r["status"] == "aktif", r
    assert r["teks"] == "mobil", r["teks"]
    # campuran: semua kata ada -> aktif, tanpa sisa
    r2 = kl.terjemah_latin_id("kereta di bandar", "ms")
    assert r2["status"] == "aktif", r2
    assert r2["teks"] == "mobil di kota", r2["teks"]
    # kata dari Swadesh (bukan seed lama) juga terjemahkan
    r3 = kl.terjemah_latin_id("tubig", "tl")
    assert r3["status"] == "aktif" and r3["teks"] == "air", r3


def test_status_tidak_ada():
    """Tak ada satupun cocok -> tidak_ada + alasan jelas, teks dijaga."""
    masukan = "zzz qqq wvv"
    r = kl.terjemah_latin_id(masukan, "ms")
    assert r["status"] == "tidak_ada", r
    assert "tidak ada di kamus" in r["alasan"], r["alasan"]
    assert r["teks"] == masukan, "input tidak boleh dipertukar/dikarang"
    assert r["cocok"] == 0, r
    assert r["entri_dipakai"] == [], r


def test_status_sebagian_sisa_dibiarkan():
    """Sebagian cocok -> sebagian; sisa kata dibiarkan utuh + ditandai."""
    r = kl.terjemah_latin_id("jom makan keldai", "ms")
    assert r["status"] == "sebagian", r
    assert r["teks"] == "ayo makan keldai", r["teks"]
    assert r["belum"] == ["keldai"], r["belum"]
    assert "keldai" in r["teks"], "sisa wajib tetap ada di keluaran"
    assert r["cocok"] == 2 and r["jumlah_kata"] == 3, r


def test_bahasa_tidak_didukung():
    """Bahasa di luar bank -> status khusus + daftar bahasa tersedia."""
    r = kl.terjemah_latin_id("hello", "fr")
    assert r["status"] == "bahasa_tidak_didukung", r
    for b in kl.daftar_bahasa():
        assert b in r["alasan"], (b, r["alasan"])
    assert "tidak didukung" in r["alasan"], r["alasan"]
    # bahasa kosong/janggal juga aman (gagal aman, bukan exception)
    assert kl.terjemah_latin_id("x", "")["status"] == "bahasa_tidak_didukung"


def test_normalisasi_case_dan_spasi():
    """Case-insensitive + spasi dirapatkan + tanda baca di tepi dijaga."""
    r = kl.terjemah_latin_id("  ApA   KhaBar ", "ms")
    assert r["status"] == "aktif", r
    assert r["teks"] == "apa kabar", r["teks"]
    r2 = kl.terjemah_latin_id("Apa khabar?", "ms")
    assert r2["status"] == "aktif", r2
    assert r2["teks"] == "apa kabar?", r2["teks"]  # "?" ikut, bukan hilang
    # tanda baca yang sudah ada di terjemahan tidak digandakan
    r3 = kl.terjemah_latin_id("Ita nia naran saida?", "tet")
    assert r3["status"] == "aktif", r3
    assert r3["teks"] == "siapa namamu?", r3["teks"]  # bukan "siapa namamu??"


def test_bank_terbaca_dari_folder_bersama():
    """Engine membaca frasa/bank-kata/<bahasa>/bank.json (bukan data privat)."""
    assert kl.FOLDER_BANK == BANK, (kl.FOLDER_BANK, BANK)
    assert kl.jalur_bank("ms") == BANK / "ms" / "bank.json"
    daftar = kl.daftar_bahasa()
    for b in ("ms", "tl", "tet", "vi"):
        assert b in daftar, daftar
        jalur = BANK / b / "bank.json"
        assert jalur.is_file(), f"bank {b} tidak ada: {jalur}"
        dok = json.loads(jalur.read_text(encoding="utf-8"))
        assert dok["kamus_dasar"] and dok["frasa_umum"], b
        # cache modul memakai file yang sama
        assert kl.muat_kamus(b)["meta"]["bahasa"] == b


def test_kamus_dasar_valid_dan_terurut():
    """Entri kamus_dasar: kata+arti+sumber terisi, tanpa duplikat, alfabetis."""
    for b in kl.daftar_bahasa():
        entri = _muat(b)["kamus_dasar"]
        assert entri, b
        kunci = []
        for e in entri:
            assert set(e) <= {"kata", "arti", "sumber", "catatan", "asal"}, (b, e)
            assert e["kata"].strip(), (b, e)
            assert e["arti"].strip(), f"{b}: arti kosong: {e}"
            assert e["sumber"].strip(), f"{b}: sumber kosong: {e}"
            kunci.append(e["kata"].lower())
        assert len(kunci) == len(set(kunci)), f"{b}: kata duplikat"
        urut = sorted(kunci, key=kl.kunci_urut)
        assert kunci == urut, f"{b}: kamus_dasar tidak urut alfabetis"
        for k in (kunci[0], kunci[-1]):
            assert isinstance(kl.kunci_urut(k), tuple)


def test_frasa_umum_valid_dan_terurut():
    """Entri frasa_umum: frasa+id+sumber terisi, tanpa duplikat, alfabetis."""
    for b in kl.daftar_bahasa():
        entri = _muat(b)["frasa_umum"]
        assert entri, b
        kunci = []
        for e in entri:
            assert set(e) <= {"frasa", "id", "sumber", "catatan", "asal"}, (b, e)
            assert e["frasa"].strip() and e["id"].strip(), (b, e)
            assert e["sumber"].strip(), f"{b}: sumber kosong: {e}"
            kunci.append(e["frasa"].lower())
        assert len(kunci) == len(set(kunci)), f"{b}: frasa duplikat"
        assert kunci == sorted(kunci, key=kl.kunci_urut), f"{b}: tidak urut"


def test_meta_kamus_lengkap():
    """Meta gaya buku kamus: judul, sumber+lisensi per sumber, catatan, tanggal."""
    for b in kl.daftar_bahasa():
        dok = _muat(b)
        assert str(dok.get("judul_kamus", "")).strip(), b
        assert str(dok.get("catatan_cakupan", "")).strip(), b
        assert str(dok.get("tanggal_kurasi", "")).strip(), b
        sumber = dok.get("sumber_dan_lisensi")
        assert isinstance(sumber, list) and sumber, b
        lisensi = set()
        for s in sumber:
            assert str(s.get("sumber", "")).strip(), (b, s)
            assert str(s.get("lisensi", "")).strip(), (b, s)
            lisensi.add(s["lisensi"])
        # minimal ada satu sumber berlisensi terbuka ATAU kurasi sendiri
        assert any("CC BY-SA" in x or "bebas" in x for x in lisensi), (b, lisensi)


def test_entri_wiktionary_punya_atribusi():
    """Anti-karang: entri CC BY-SA wajib menyebut lisensinya + ada di meta."""
    for b in kl.daftar_bahasa():
        dok = _muat(b)
        ada_cc = False
        for e in list(dok["kamus_dasar"]) + list(dok["frasa_umum"]):
            if "wiktionary" in e["sumber"] or "wikivoyage" in e["sumber"]:
                assert "CC BY-SA" in e["sumber"], (b, e)
                ada_cc = True
        if ada_cc:
            assert any("CC BY-SA" in s["lisensi"]
                       for s in dok["sumber_dan_lisensi"]), b


def test_seed_minimal_per_bahasa():
    """ms/tl/tet >=200 kepala kata; vi >=100 (tahap awal); frasa >=20."""
    for b, minimal in MIN_DASAR.items():
        dok = _muat(b)
        n = len(dok["kamus_dasar"])
        assert n >= minimal, (b, n, minimal)
        assert len(dok["frasa_umum"]) >= 20, (b, len(dok["frasa_umum"]))
    # cakupan vi ditulis jujur di meta (tahap awal, bukan kamus lengkap)
    catatan_vi = _muat("vi")["catatan_cakupan"].lower()
    assert "bukan kamus lengkap" in catatan_vi, catatan_vi


def test_entri_dipakai_transparansi():
    """Kunci entri_dipakai mencantumkan entri kamus yang benar-benar dipakai."""
    r = kl.terjemah_latin_id("maraming salamat", "tl")
    assert r["entri_dipakai"] == [
        {"kata": "maraming salamat", "arti": "terima kasih banyak"}], r
    r2 = kl.terjemah_latin_id("kereta di bandar", "ms")
    assert [x["kata"] for x in r2["entri_dipakai"]] == ["kereta", "di", "bandar"], r2
    assert all(x["arti"] for x in r2["entri_dipakai"]), r2


def test_bentuk_konsisten_terjemah_id():
    """Semua status mengembalikan kunci status/teks/alasan (kontrak bentuk)."""
    kasus = [
        ("apa khabar", "ms", "aktif"),
        ("jom makan keldai", "ms", "sebagian"),
        ("zzz qqq", "ms", "tidak_ada"),
        ("hello", "fr", "bahasa_tidak_didukung"),
        ("", "ms", "kosong"),
    ]
    for teks, bahasa, status in kasus:
        r = kl.terjemah_latin_id(teks, bahasa)
        assert r["status"] == status, (teks, bahasa, r)
        assert {"status", "teks", "alasan"} <= set(r), (status, r)
        assert isinstance(r["teks"], str) and isinstance(r["alasan"], str), r


def test_tanpa_jaringan_tanpa_dependensi():
    """Modul hanya memakai stdlib (json/re/pathlib/unicodedata)."""
    pohon = (AKAR / "kamus_latin_id.py").read_text(encoding="utf-8")
    for dilarang in ("requests", "urllib.request", "openai", "httpx", "socket"):
        assert dilarang not in pohon, dilarang
    import kamus_latin_id
    assert kamus_latin_id.FOLDER_BANK == BANK
    assert kamus_latin_id.FOLDER_DATA == BANK  # alias kompatibilitas


def test_asal_tertag_valid():
    """Tag `asal` wajib & valid di tet/tl; portugis/spanyol wajib punya arti."""
    izin = {"austronesia", "portugis", "spanyol", "campuran"}
    for b, kolonial in (("tet", "portugis"), ("tl", "spanyol")):
        dok = _muat(b)
        hitung = {"austronesia": 0, kolonial: 0, "campuran": 0}
        for e in dok["kamus_dasar"]:
            asal = e.get("asal")
            assert asal in hitung, (b, e)          # tet: tanpa spanyol, tl: tanpa portugis
            hitung[asal] += 1
            if asal == kolonial:
                arti = e["arti"].strip()
                assert arti and arti != e["kata"].strip(), (b, e)
        for e in dok["frasa_umum"]:
            assert e.get("asal") in hitung, (b, e)
        # kategori inti, kolonial, dan campuran semuanya benar-benar terisi
        assert hitung["austronesia"] >= 100, (b, hitung)
        assert hitung[kolonial] >= 30, (b, hitung)
        assert hitung["campuran"] >= 1, (b, hitung)
    # ms/vi: tag asal opsional — bila diisi harus tetap sah
    for b in ("ms", "vi"):
        for e in list(_muat(b)["kamus_dasar"]) + list(_muat(b)["frasa_umum"]):
            assert e.get("asal") in (None, *izin), (b, e)


def test_kata_serap_dipakai_engine():
    """Bagian kata_serap_* terbaca engine & dipakai sebelum 'tidak diterjemahkan'."""
    serap_tet = kl.muat_kamus("tet")["serap"]
    assert serap_tet["governu"] == "pemerintah", serap_tet
    assert kl.muat_kamus("tl")["serap"]["halimbawa"] == "misalnya"
    # kata campur PT -> diterjemahkan, ditandai sumber kata_serap
    r = kl.terjemah_latin_id("de governu igreja", "tet")
    assert r["status"] == "aktif", r
    assert r["teks"] == "dari pemerintah gereja", r["teks"]
    assert r["entri_dipakai"][0] == {"kata": "de", "arti": "dari",
                                     "sumber": "kata_serap"}, r
    # kata yang benar-benar tak ada -> tetap dibiarkan (jangan mengarang)
    r2 = kl.terjemah_latin_id("governu zzzq", "tet")
    assert r2["status"] == "sebagian" and r2["belum"] == ["zzzq"], r2
    # kata_serap TIDAK menimpa kamus_dasar: igreja tetap entri kamus biasa
    r3 = kl.terjemah_latin_id("igreja", "tet")
    assert r3["entri_dipakai"] == [{"kata": "igreja", "arti": "gereja"}], r3
    # campuran Spanyol/Tagalog
    r4 = kl.terjemah_latin_id("halimbawa porbisa", "tl")
    assert r4["status"] == "aktif" and r4["teks"] == "misalnya mungkin", r4
    # bahasa tanpa kata_serap (ms) tetap perilaku lamanya
    r5 = kl.terjemah_latin_id("keldai", "ms")
    assert r5["status"] == "tidak_ada", r5


def test_daftar_verifikasi_berisi_entri_ragu():
    """Antrean verifikasi: semua entri ber-flag + asal campuran terkumpul."""
    import daftar_verifikasi as dv

    dok = dv.bangun()
    assert dok["jumlah"] == len(dok["entri"]), dok["jumlah"]
    kunci = {(e["bahasa"], e.get("kata", e.get("frasa", "")))
             for e in dok["entri"]}
    for kata in ("dada", "dudu", "toos", "tu'ur"):      # entri ber-flag lama
        assert ("tet", kata) in kunci, kata
    assert any(e["asal"] == "campuran" for e in dok["entri"]), "asal campuran ikut"
    assert any(e["alasan"] == "perlu verifikasi" for e in dok["entri"])
    for e in dok["entri"]:                              # konteks lengkap
        assert e["bahasa"] in ("tet", "tl"), e
        assert e["bagian"] and e["alasan"] and e["sumber"], e
        assert (e.get("kata") or e.get("frasa")), e
        assert "arti_saat_ini" in e, e
    # file ekspor yang tertulis = isi bangun() (wajib re-run setelah ubah bank)
    file = json.loads((BANK / "daftar_verifikasi.json").read_text(encoding="utf-8"))
    assert file["entri"] == dok["entri"], "daftar_verifikasi.json basi — jalankan daftar_verifikasi.py"


def main() -> int:
    try:
        test_longest_match_frasa3_kata_menang()
        test_fallback_kata_dasar()
        test_status_tidak_ada()
        test_status_sebagian_sisa_dibiarkan()
        test_bahasa_tidak_didukung()
        test_normalisasi_case_dan_spasi()
        test_bank_terbaca_dari_folder_bersama()
        test_kamus_dasar_valid_dan_terurut()
        test_frasa_umum_valid_dan_terurut()
        test_meta_kamus_lengkap()
        test_entri_wiktionary_punya_atribusi()
        test_seed_minimal_per_bahasa()
        test_entri_dipakai_transparansi()
        test_bentuk_konsisten_terjemah_id()
        test_tanpa_jaringan_tanpa_dependensi()
        test_asal_tertag_valid()
        test_kata_serap_dipakai_engine()
        test_daftar_verifikasi_berisi_entri_ragu()
    except Exception:  # noqa: BLE001 — laporan kegagalan jelas
        traceback.print_exc()
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
