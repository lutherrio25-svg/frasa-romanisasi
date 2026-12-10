# Laporan — Kamus Terjemahan SEA-Latin → Indonesia (2026-12-10)

**Status: SELESAI** — inti kamus (data + modul + test) jadi dan lulus test mandiri.
**Path subfolder final:** `frasa/kamus-terjemahan/` (proyek mandiri, subfolder dari frasa).
**Commit:** `45ffb06` `feat(kamus): inti kamus terjemahan Latin SEA -> Indonesia (ms/tl/tet/vi)` (repo frasa).

> Koreksi arah operator (2026-12-10): semua isi proyek dipindah ke SATU subfolder
> `frasa/kamus-terjemahan/`; pembatalan total terhadap song-id. Saya belum pernah
> menulis apa pun ke song-id sebelum koreksi — `git status` song-id bersih, `run.bat`
> tidak pernah disentuh, test TIDAK lewat run.bat (dijalankan mandiri dari subfolder).

## 1. Jumlah entri per bahasa

| file | bahasa | entri | sumber + lisensi |
|---|---|---|---|
| `data/ms.json` | Melayu (ms) | **179** | kurasi asli, bebas dipakai (pengetahuan umum penutur; tidak disalin dari korpus mana pun) |
| `data/tl.json` | Filipino/Tagalog (tl) | **226** | kurasi asli, bebas dipakai |
| `data/tet.json` | Tetum (tet) | **194** | frasa/angka/kendaraan: Wikivoyage "Tetum phrasebook" + Wikitravel (**CC BY-SA 4.0**); kosakata: Wiktionary "Appendix:Tetum Swadesh list" (**CC BY-SA 4.0**); terjemahan gloss EN→ID kurasi sendiri. Bagian data mengikuti lisensi CC BY-SA 4.0 sumbernya, terpisah dari lisensi kode repo. |
| `data/vi.json` | Vietnam (vi) | **99** | kurasi asli, bebas dipakai — **TAHAP AWAL** (boleh <100) |

Total 698 entri. Setiap entri berformat `{"frasa", "id", "sumber"}`; setiap file punya
meta `sumber_dan_lisensi` + `catatan_cakupan` (jujur: cakupan awal, bukan kamus lengkap).
Tidak ada sumber tanpa lisensi yang disalin. Frasa yang diragukan tidak dimasukkan.

## 2. Contoh 5 frasa per bahasa

**ms (Melayu)** — kurasi:
| frasa | id |
|---|---|
| apa khabar | apa kabar |
| selamat petang | selamat sore |
| jangan risau | jangan khawatir |
| di mana tandas | di mana kamar mandi |
| kereta | mobil |

**tl (Filipino/Tagalog)** — kurasi:
| frasa | id |
|---|---|
| salamat umaga | selamat pagi |
| maraming salamat | terima kasih banyak |
| gutom ako | aku lapar |
| magkano ito | berapa harganya |
| pag-ibig | cinta |

**tet (Tetum)** — sumber tercantum per entri:
| frasa | id | sumber |
|---|---|---|
| Bondia | selamat pagi | wikivoyage:tetum_phrasebook (CC BY-SA 4.0) |
| Obrigadu barak | terima kasih banyak | wikivoyage:tetum_phrasebook (CC BY-SA 4.0) |
| ha'u la komprende | saya tidak mengerti | wikivoyage:tetum_phrasebook (CC BY-SA 4.0) |
| boot | besar | wiktionary:appendix:tetum_swadesh_list (CC BY-SA 4.0) |
| iha ne'ebé | di mana | wiktionary:appendix:tetum_swadesh_list (CC BY-SA 4.0) |

**vi (Vietnam)** — kurasi, tahap awal:
| frasa | id |
|---|---|
| xin chào | halo |
| cảm ơn | terima kasih |
| tôi đói | saya lapar |
| ngày mai | besok |
| cà phê | kopi |

## 3. Mekanisme lookup (`kamus_latin_id.py`)

API: `terjemah_latin_id(teks: str, bahasa: str) -> dict` — bentuk konsisten dgn
`lirik.terjemah_id()`: kunci `status` / `teks` / `alasan`.

1. **Normalisasi**: huruf kecil, spasi dirapatkan, tanda baca di tepi kata dipisahkan
   (`Apa khabar?` ≡ `apa khabar`).
2. **Longest-match dulu**: frasa terpanjang (≥2 kata) pada tiap posisi menang atas
   frasa lebih pendek — `maraming salamat` → `terima kasih banyak` (bukan `maraming terima kasih`).
3. **Fallback kata-per-kata** terhadap entri satu kata.
4. **Sisa dibiarkan utuh** (tidak dikarang) + ditandai di `belum` saat status `sebagian`.

Status: `aktif` (semua ketemu) · `sebagian` (sebagian ketemu, sisanya ditandai) ·
`tidak_ada` (alasan tepat: "frasa tidak ada di kamus") · `bahasa_tidak_didukung`
(alasan memuat daftar bahasa tersedia: ms, tet, tl, vi) · `kosong`.
Tanpa dependensi eksternal, tanpa jaringan (divalidasi test), tanpa LLM.

## 4. Output test (MANDIRI — bukan lewat run.bat song-id)

```
C:\Users\STAR Corps\Documents\frasa> python kamus-terjemahan/tests/test_kamus_latin_id.py
OK          (exit code 0)

C:\Users\STAR Corps\Documents\frasa> python -m ruff check --select F,E9 kamus-terjemahan/
All checks passed!
```

10 tes: longest-match (3 kata > 1 kata), fallback kata, status `tidak_ada`,
status `sebagian` (sisa ditandai), `bahasa_tidak_didukung`, normalisasi case+spasi,
meta `sumber` di SEMUA entri (anti-karang), seed ≥100 utk ms/tl/tet + vi <100 tahap awal,
bentuk konsisten, modul bebas dependensi/jaringan.

`run.bat` song-id: **tidak disentuh** (tidak ada yang perlu direvert — tidak pernah diubah).

## 5. Yang belum (fase terpisah, menunggu perintah)

- Wiring ke UI (lirik.py / gui_tk.py / MainActivity.kt) — **dilarang** pada fase ini.
- Perluasan vi (tahap awal 99 entri) + varian Filipina lain (Cebuano, Ilocano).
