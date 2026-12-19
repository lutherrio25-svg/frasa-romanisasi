# Aturan lemmatisasi [aturan morfologi mesin]

> Zona: turunan `mesin/lemmatizer.py`. Aturan di bawah dipakai lewat
> `lemmatize_token(token, lang, ada)`; `ada` = pengecek bank 07
> [anti over-stemming: kandidat akar harus ada di bank].

## Nusantara [id + ms] — mesin `_nusantara()`

| Jenis | Aturan | Contoh |
|---|---|---|
| meN- | mem+p / men+t / meny+s / menc+c / menj+j / meng+k [simbol nasal diambil kembali], meng+g/h/vokal, me+l/r/w/y | memukul→pukul, menulis→tulis, menyapu→sapu, mencari→cari, mengirim→kirim, mengambil→ambil, melihat→lihat |
| peN- | peng/pem/pen/peny/penc/penj + restorasi simbol | penulis→tulis, pemukul→pukul, pengarang→karang, penyapu→sapu |
| ber- | ber-/bel-/be- | berjalan→jalan, belajar→ajar, bekerja→kerja |
| ter-/di- | awalan pasif/accidental [prefix_id "di"] | dipukul→pukul, terjatuh→jatuh |
| Akhiran | -kan/-an/-in/-i [min. panjang batang 3/4/4/4] | lakukan→laku, makanan→makan, makanin→makan |
| Klitik | -nya/-lah/-kah/-pun/-ku/-mu | bukunya→buku, tulisanlah→tulisan |
| Reduplikasi | penuh `X-X` → `X` | buku-buku→buku, makan-makan→makan |
| Kombinasi | klitik→akhiran→awalan, kandidat divalidasi di bank | memukulkan→pukul, penulisannya→tulis |

* Kandidat akar dicoba dari dua tingkat [dengan & di luar akhiran] dan dari
  semua awalan yang cocok, panjang dulu; bentuk yang kurang dikupas ikut
  kandidat terakhir sehingga kata dasar utuh tetap menang
  [`taman`→`taman`, bukan `tam`].
* **Daftar pengecualian** `PENGECUALIAN_NUSANTARA`: kata yang tampak
  berimbuhan tapi akar utuh — menteri, melati, menara, mentari, mercusuar,
  memang, berita, berlian, belanja, belantara, betina, betis, sepatu,
  semata, sekolah, selamat, segala, sempat, mentega, mentimun, mentah,
  materi, tangga, ramai, taman, ikan, dokter, tertawa, terjun, ternak,
  terong, terung.

## Thai — mesin `_th()`

* Reduplikasi `Xๆ` → `X`; partikel aspek di belakang [แล้ว/ได้] dan di
  depan [ไม่/กำลัง/จะ/อย่า]; awalan derivasi ความ-/การ-/อย่าง-/ผู้-/นัก-/
  เจ้า-/ประ-/แม่-/คน- → akar [ความสุข→สุข, การงาน→งาน].

## Vietnam — mesin `_vi()`

* Partikel di depan kata [đã/đang/sẽ/không/chưa/sắp/vừa/bị/được],
  pencocokan **tanpa dấu** [đã ≈ da, không ≈ khong] via normalisasi NFD.
* Reduplikasi `X X` → `X` [nhà nhà→nhà].
* Awalan siêu-/phi-/vô-/bất-/tự-/bị-/đồng-/đa-/thuộc-/nửa- dan akhiran
  -hóa/-viên/-gia/-tử/-cơ/-học/-nhân/-trưởng/-viện/-thế/-giả → akar.

## Lain-lain

* ja: batang a-row→u-row [書か→書く], い-row→く/ぐ [書い→書く], っ→う/つ/る
  [かえっ→かえる], morfem bantu ます.
* ko: tambahan akhiran 아요/어요/해요/네요/지않.
* ru: akhiran kini -ешь/-ет/-ют/-ут/-ят/-ат → infinitif -ть/-ти.
* zh: reduplikasi `XX` → `X` [令令→令].
* tl: sisipan -um-/-in- juga pada kata berawal vokal [aumgos→agos].

## Uji

* Harness terpisah: `laboratorium/mesin/lematisasi_uji.py` — 200 kata
  berimbuhan per bahasa, lemma emas = entri bank `kamus/07-terverifikasi`,
  memanggil `lemmatizer.lemmatize_token` langsung [bukan lewat
  `mesin/terjemahan.py`].
* Hasil: `lematisasi_hasil_sebelum.json` / `lematisasi_hasil_sesudah.json`.
* Uji asap modul: `python mesin/lemmatizer.py`.
