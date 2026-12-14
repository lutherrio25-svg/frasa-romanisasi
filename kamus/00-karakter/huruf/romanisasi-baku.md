# Romanisasi Baku — Peta Aturan per Aksara (KEPUTUSAN + HASIL MESIN)

> **Sumber keputusan**: [`../huruf/README.md`](README.md) (keputusan standar per aksara).
> **Sumber bentuk**: probe huruf lewat mesin `../../../romanisasi.py` (frasa) — tabel di
> bawah **digenerate**, bukan tulis tangan. Kode mesin tetap pemilik implementasi; file ini
> = peta baca untuk manusia. Sinkron ulang: `python scratch/rom_tiga_lapis.py`.
> **Amandemen aturan anti-dobel (2026-12-10)**: kolom romanisasi kini DIIZINKAN terbatas —
> di `07-terverifikasi` (Swadesh 207), `03-arti-dan-bukti` (kolom Ucapan), dan file ini. Tetap dilarang
> untuk aliran penuh (3 juta baris) — mesin meromanisasi langsung.

## thai → RTGS (per kata)

| Huruf | Romanisasi (mesin) |
|---|---|
| ก | k |
| ข | kh |
| ฃ | kh |
| ค | kh |
| ฅ | kh |
| ฆ | kh |
| ง | ng |
| จ | ch |
| ฉ | ch |
| ช | ch |
| ซ | s |
| ฌ | ch |
| ญ | y |
| ฎ | d |
| ฏ | t |
| ฐ | th |
| ฑ | th |
| ฒ | th |
| ณ | n |
| ด | d |
| ต | t |
| ถ | th |
| ท | th |
| ธ | th |
| น | n |
| บ | b |
| ป | p |
| ผ | ph |
| ฝ | f |
| พ | ph |
| ฟ | f |
| ภ | ph |
| ม | m |
| ย | y |
| ร | r |
| ล | l |
| ว | w |
| ศ | s |
| ษ | s |
| ส | s |
| ห | h |
| ฬ | l |
| อ | o |
| ฮ | h |

> Catatan: vokal tergantung konteks (posisi/kombinasi) — lihat aturan di mesin.

## hindi → IAST + pasca-proses kasual

| Huruf | Romanisasi (mesin) |
|---|---|
| क | ka |
| ख | kha |
| ग | ga |
| घ | gha |
| ङ | na |
| च | cha |
| छ | chha |
| ज | ja |
| झ | jha |
| ञ | nya |
| ट | ta |
| ठ | tha |
| ड | da |
| ढ | dha |
| ण | na |
| त | ta |
| थ | tha |
| द | da |
| ध | dha |
| न | na |
| प | pa |
| फ | pha |
| ब | ba |
| भ | bha |
| म | ma |
| य | ya |
| र | ra |
| ल | la |
| व | wa |
| श | sha |
| ष | sha |
| स | sa |
| ह | ha |

> Catatan: vokal tergantung konteks (posisi/kombinasi) — lihat aturan di mesin.

## arabic → ISO 233

| Huruf | Romanisasi (mesin) |
|---|---|
| ا | ʾ |
| ب | b |
| ت | t |
| ث | ṯ |
| ج | ǧ |
| ح | ḥ |
| خ | ẖ |
| د | d |
| ذ | ḏ |
| ر | r |
| ز | z |
| س | s |
| ش | š |
| ص | ṣ |
| ض | ḍ |
| ط | ṭ |
| ظ | ẓ |
| ع | ʿ |
| غ | ġ |
| ف | f |
| ق | q |
| ك | k |
| ل | l |
| م | m |
| ن | n |
| ه | h |
| و | w |
| ي | y |

> Catatan: vokal tergantung konteks (posisi/kombinasi) — lihat aturan di mesin.

## russian → ISO 9 / GOST

| Huruf | Romanisasi (mesin) |
|---|---|
| а | a |
| б | b |
| в | v |
| г | g |
| д | d |
| е | e |
| ё | e |
| ж | zh |
| з | z |
| и | i |
| й | j |
| к | k |
| л | l |
| м | m |
| н | n |
| о | o |
| п | p |
| р | r |
| с | s |
| т | t |
| у | u |
| ф | f |
| х | h |
| ц | ts |
| ч | ch |
| ш | sh |
| щ | sch |
| ъ | ' |
| ы | y |
| ь | ' |
| э | e |
| ю | ju |
| я | ja |

> Catatan: vokal tergantung konteks (posisi/kombinasi) — lihat aturan di mesin.

## korean → Revised Romanization (RR)

| Huruf | Romanisasi (mesin) |
|---|---|
| ㄱ | g |
| ㄴ | n |
| ㄷ | d |
| ㄹ | l |
| ㅁ | m |
| ㅂ | b |
| ㅅ | s |
| ㅇ | — |
| ㅈ | j |
| ㅊ | ch |
| ㅋ | k |
| ㅌ | t |
| ㅍ | p |
| ㅎ | h |
| ㅏ | a |
| ㅓ | eo |
| ㅗ | o |
| ㅜ | u |
| ㅡ | eu |
| ㅣ | i |

> Catatan: vokal tergantung konteks (posisi/kombinasi) — lihat aturan di mesin.

## japanese → Hepburn (fugashi + tabel mesin)

| Huruf | Romanisasi (mesin) |
|---|---|
| あ | a |
| い | i |
| う | u |
| え | e |
| お | o |
| か | ka |
| き | ki |
| く | ku |
| け | ke |
| こ | ko |
| さ | sa |
| し | shi |
| す | su |
| せ | se |
| そ | so |
| た | ta |
| ち | chi |
| つ | tsu |
| て | te |
| と | to |
| な | na |
| に | ni |
| ぬ | nu |
| ね | ne |
| の | no |
| は | wa |
| ひ | hi |
| ふ | fu |
| へ | e |
| ほ | ho |
| ま | ma |
| み | mi |
| む | mu |
| め | me |
| も | mo |
| や | ya |
| ゆ | yu |
| よ | yo |
| ら | ra |
| り | ri |
| る | ru |
| れ | re |
| ろ | ro |
| わ | wa |
| を | wo |
| ん | n |

> Catatan: vokal tergantung konteks (posisi/kombinasi) — lihat aturan di mesin.

## Latin (id/ms/tl/vi/en/tr/fr/de)

Sudah beraksara Latin — **tidak ada tahap romanisasi** (kolom = `—`).
Catatan khusus **tr**: case-folding `I↔ı, i↔İ` (lihat `huruf-universal.md`).
