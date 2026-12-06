# FRASA — Belajar romanisasi per bahasa (1 bahasa = 1 file)

Mengukur seberapa dekat **romanisasi lokal pipeline kita** (`Documents\song-id`)
terhadap **romanisasi buatan manusia** (Genius Romanizations), per bahasa populer
di musik modern.

## Bahasa (persis10 aksara yang sudah terdeteksi pipeline `deteksi_bahasa`)

| File | Bahasa | Status di pipeline |
|---|---|---|
| `ja.py` | Jepang | **penuh** (fugashi+POS+Hepburn) — baseline |
| `zh.py` | Tionghoa | **penuh** (jieba+pinyin per-kata) — baseline |
| `ko.py` | Korea (Hangul) | anyascii saja |
| `ru.py` | Rusia (Cyrillic) | anyascii saja |
| `ar.py` | Arab | anyascii saja |
| `hi.py` | Hindi (Devanagari) | anyascii saja |
| `th.py` | Thailand | anyascii saja |
| `vi.py` | Vietnam (Latin+diakritik) | anyascii membuang diakritik |
| `tr.py` | Turki (dizi populer di ID; Latin+diakritik) | anyascii membuang diakritik |

Catatan: Ibrani & Yunani **dihapus** — tidak populer di Indonesia.
(Malay/Filipino/Portugis dll sudah alfabet Latin murni → tidak butuh romanisasi.)

## Cara pakai

```bash
cd Documents\frasa
python run_all.py              # semua bahasa -> hasil/
python run_all.py ja zh        # sebagian
python ja.py                   # satu bahasa saja
```

Butuh `Documents\song-id` (dipakai via `common.py`) + library di
`song-id` (fugashi, pypinyin, jieba, anyascii, pykakasi).

## Metrik

- **recall** = kata romanisasi MANUSIA yang berhasil ditulis ulang oleh kita
- **precision** = kata kita yang juga ada di teks manusia
- Token dinormalkan (diakritik dibuang) — pinyin bertanda nada tetap terukur

Hasil per bahasa: `hasil/<kode>.json` · gabungan: `hasil/ringkasan.json` +
`hasil/ringkasan.md`.

## Strategi

1. `ja`/`zh` = patokan (aturan penuh) — recall tinggi diharapkan.
2. Bahasa `anyascii` → kalau recall rendah, **itulah bukti** bahwa bahasa itu
   butuh aturan khusus (mis. Hangul→RR, Arab→fonetik) — daftar kata hilang
   jadi bahan desain aturannya.
3. Setiap aturan baru diuji ulang lewat `run_all.py` + regresi song-id.
