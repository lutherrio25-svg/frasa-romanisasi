"""Test inti Kamus Terjemahan Latin SEA -> Indonesia (kamus-terjemahan).

Jalankan dari mana pun:  python kamus-terjemahan/tests/test_kamus_latin_id.py
Output:  OK  (exit code 0)

Pola runner sama dgn tests/test_agent_fondasi.py (main() + traceback + OK).
Offline penuh: tanpa jaringan, tanpa LLM, tanpa dependensi eksternal.
"""
from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent          # frasa/kamus-terjemahan
sys.path.insert(0, str(AKAR))

import kamus_latin_id as kl  # noqa: E402

DATA = AKAR / "data"
# bahasa dengan SEED MINIMAL wajib >=100 frasa (vi = tahap awal, boleh <100)
WAJIB_BANYAK = ("ms", "tl", "tet")


def _muat(nama: str) -> dict:
    return json.loads((DATA / nama).read_text(encoding="utf-8"))


def test_longest_match_frasa3_kata_menang():
    """Frasa 3 kata menang atas entri 1 kata di dalamnya (bukan kata-per-kata)."""
    # "maraming salamat" (3 kata) -> "terima kasih banyak";
    # kalau kalah dgn kata-per-kata hasilnya "maraming terima kasih"
    r = kl.terjemah_latin_id("maraming salamat", "tl")
    assert r["status"] == "aktif", r
    assert r["teks"] == "terima kasih banyak", r["teks"]
    # frasa 2 kata menang atas entri 1 kata "umaga" -> "pagi"
    r2 = kl.terjemah_latin_id("magandang umaga", "tl")
    assert r2["status"] == "aktif", r2
    assert r2["teks"] == "selamat pagi", r2["teks"]
    assert "magandang" not in r2["teks"], "kata di luar frasa jangan dikarang"


def test_fallback_kata_per_kata():
    """Kata tunggal yang ada di entri satu kata tetap diterjemahkan."""
    r = kl.terjemah_latin_id("kereta", "ms")
    assert r["status"] == "aktif", r
    assert r["teks"] == "mobil", r["teks"]
    # campuran: semua kata ada -> aktif, tanpa sisa
    r2 = kl.terjemah_latin_id("kereta di bandar", "ms")
    assert r2["status"] == "aktif", r2
    assert r2["teks"] == "mobil di kota", r2["teks"]


def test_status_tidak_ada():
    """Tak ada satupun frasa cocok -> tidak_ada + alasan jelas, teks dijaga."""
    masukan = "zzz qqq wvv"
    r = kl.terjemah_latin_id(masukan, "ms")
    assert r["status"] == "tidak_ada", r
    assert "frasa tidak ada di kamus" in r["alasan"], r["alasan"]
    assert r["teks"] == masukan, "input tidak boleh dipertukar/dikarang"
    assert r["cocok"] == 0, r


def test_status_sebagian_sisa_dibiarkan():
    """Sebagian cocok -> sebagian; sisa kata dibiarkan utuh + ditandai."""
    r = kl.terjemah_latin_id("gutom ako sa bukas", "tl")
    assert r["status"] == "sebagian", r
    assert r["teks"] == "aku lapar sa besok", r["teks"]
    assert r["belum"] == ["sa"], r["belum"]
    assert "sa" in r["teks"], "sisa wajib tetap ada di keluaran"


def test_bahasa_tidak_didukung():
    """Bahasa di luar data -> status khusus + daftar bahasa tersedia."""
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


def test_meta_sumber_di_semua_entri():
    """Anti-karang: meta lisensi + field sumber ADA di SEMUA entri."""
    for nama in sorted(p.name for p in DATA.glob("*.json")):
        dok = _muat(nama)
        assert dok["sumber_dan_lisensi"].strip(), f"{nama}: sumber_dan_lisensi kosong"
        assert dok["catatan_cakupan"].strip(), f"{nama}: catatan_cakupan kosong"
        entri = dok["entri"]
        assert entri, f"{nama}: kosong"
        kunci = []
        for e in entri:
            assert set(e) == {"frasa", "id", "sumber"}, (nama, e)
            assert e["frasa"].strip(), (nama, e)
            assert e["id"].strip(), (nama, e)
            assert e["sumber"].strip(), f"{nama}: entri tanpa sumber: {e}"
            kunci.append(e["frasa"].strip().lower())
        assert len(kunci) == len(set(kunci)), f"{nama}: frasa duplikat"
        if dok["bahasa"] in WAJIB_BANYAK:
            assert len(entri) >= 100, (
                f"{nama}: {len(entri)} entri, minimal 100 untuk tahap awal")


def test_seed_minimal_per_bahasa():
    """ms/tl/tet >=100 entri; vi = tahap awal (boleh <100 tapi ada isi)."""
    for b in WAJIB_BANYAK:
        n = len(_muat(f"{b}.json")["entri"])
        assert n >= 100, (b, n)
    vi = _muat("vi.json")["entri"]
    assert 0 < len(vi) < 100, len(vi)
    assert "tahap awal" in _muat("vi.json")["catatan_cakupan"].lower()


def test_bentuk_konsisten_terjemah_id():
    """Semua status mengembalikan kunci status/teks/alasan (kontrak bentuk)."""
    kasus = [
        ("apa khabar", "ms", "aktif"),
        ("gutom ako sa bukas", "tl", "sebagian"),
        ("zzz qqq", "ms", "tidak_ada"),
        ("hello", "fr", "bahasa_tidak_didukung"),
        ("", "ms", "kosong"),
    ]
    for teks, bahasa, status in kasus:
        r = kl.terjemah_latin_id(teks, bahasa)
        assert r["status"] == status, (teks, bahasa, r)
        assert set(("status", "teks", "alasan")) <= set(r), (status, r)
        assert isinstance(r["teks"], str) and isinstance(r["alasan"], str), r


def test_tanpa_jaringan_tanpa_dependensi():
    """Modul hanya memakai stdlib (json/re/pathlib) — tidak ada import pihak ketiga."""
    pohon = (AKAR / "kamus_latin_id.py").read_text(encoding="utf-8")
    for dilarang in ("requests", "urllib.request", "openai", "httpx", "socket"):
        assert dilarang not in pohon, dilarang
    import kamus_latin_id
    assert kamus_latin_id.FOLDER_DATA == DATA


def main() -> int:
    try:
        test_longest_match_frasa3_kata_menang()
        test_fallback_kata_per_kata()
        test_status_tidak_ada()
        test_status_sebagian_sisa_dibiarkan()
        test_bahasa_tidak_didukung()
        test_normalisasi_case_dan_spasi()
        test_meta_sumber_di_semua_entri()
        test_seed_minimal_per_bahasa()
        test_bentuk_konsisten_terjemah_id()
        test_tanpa_jaringan_tanpa_dependensi()
    except Exception:  # laporan kegagalan jelas (traceback penuh)
        traceback.print_exc()
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
