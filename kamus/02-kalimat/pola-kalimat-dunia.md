# Pola Kalimat Dunia (struktur mentah, tanpa terjemahan)

**Pertanyaan: urutan kata kalimat tiap bahasa bagaimana?**

Dicatat sebagai **struktur** (bukan terjemahan) — padanan arti = `03-arti-dan-bukti`.
Rujukan tipologi: klasifikasi urutan kata standar (S-P-O / S-O-V / V-S-O — peta
tipologi umum linguistik; verifikasi lanjut = WALS, menyusul).

##1. Urutan kata utama (dari15 bahasa lapisan ini)

| Urutan | Bahasa (kode) | Catatan struktural |
|---|---|---|
| **S-P-O** | `id` Indonesian · `ms` Malay · `tl` Tagalog · `vi` Vietnamese · `en` English · `fr` French · `de` German · `th` Thai · `zh` Mandarin | Mandarin/ZH tanpa infleksi; `tl` bisa memakai fokus V-S |
| **S-O-V** | `ja` Japanese · `ko` Korean · `tr` Turkish · `hi` Hindi | `tr` aglutinatif (sufiks); `hi` bervariasi (SOV fleksibel) |
| **V-S-O** | `ar` Arabic | bervariasi (S-V-O juga mungkin dgn kata benda kasus) |
| **S-P-O + kasus** | `ru` Russian | urutan bebas karena kata benda berkasus (preposisi tetap P) |


##2. Klausa kedua & penegas (struktur, bukan padanan)

| Bahasa | Penanda | Fungsi struktural (catatan, bukan arti) |
|---|---|---|
| `de` German | klausa V-akhir | verba klausa kedua menempel di akhir (`…, weil … kommt`) |
| `ja` Japanese | partikel akhir kalimat | penegas/sapaan (よ/ね/さ) — penanda register, posisi akhir |
| `ko` Korean | akhiran kalimat | penanda hormat/tutur (‑요/‑지) — menempel di ujung predikat |
| `th` Thai | partikel akhir | penanda tutur (ครับ/คะ/สิ) — TANPA spasi sebelumnya |

##3. Partikel & penanda struktural (kumpulan mentah — fungsi saja)

- `ja`: は が を に で と (penanda peran kata) — urutan kalimat tetap S-O-V dgn partikel ini
- `ko`: 은/는 이/가 을/를 (penanda peran) + honorifik akhiran
- `th`: ที่/ของ/ใน (penanda relasi) — tanpa infleksi kata benda
- `id/ms`: `yang, di, ke, dari, untuk` (preposisi tetap — S-P-O polos)

## Status
- ✅ Peta urutan kata 15 bahasa + partikel struktural (2026-12-10; jv/su dihapus)
- ⏳ Verifikasi WALS (World Atlas of Language Structures) = menyusul
- ⏳ Contoh per pola (kalimat terklasifikasi per pola) → `04-tata-bahasa`


## HUKUM POLA KALIMAT (ditetapkan operator 2026-12-12)

**Prinsip: pola kalimat = milik bahasa TARGET-nya.** Input diparsing menurut pola
bahasa SUMBER; output wajib memakai pola bahasa TARGET — bukan mencetak pola
Indonesia ke semua bahasa.

### A. Pola baku Indonesia (8 variasi S-P-O-Pel-K) — rujukan wajib output `id`

| Pola | Contoh |
|---|---|
| S-P | Adik tidur. |
| S-P-O | Ibu memasak nasi. |
| S-P-Pel | Indonesia berlandaskan Pancasila. |
| S-P-K | Ayah pergi ke kantor. |
| S-P-O-Pel | Kakak membelikan adik baju baru. |
| S-P-O-K | Saya membaca buku di perpustakaan. |
| S-P-Pel-K | Dia belajar bahasa Inggris setiap malam. |
| S-P-O-Pel-K | Ayah membelikan ibu kalung emas kemarin. |

- **Pel (pelengkap)** = unsur yang tidak bisa dijadikan subjek kalimat pasif
  (mis. "Pancasila" pada "berlandaskan Pancasila")
- **K (keterangan)** = selalu urutan terakhir (tempat/waktu/cara)
- Frasa nomina utuh tak boleh terpecah ("kalung emas" tetap bersama)

### B. Pola per bahasa target (implementasi: `POLA_TARGET` di `mesin/terjemahan.py`)

| Target | Pola | Catatan |
|---|---|---|
| id · en · ms · vi · ru · th · km · lo · my · tet | S-P-O-Pel-K | K terakhir |
| ja · ko | S-K-O-P | verba di akhir (S-O-V) |
| zh | S-K-P-O | frasa keterangan sebelum verba ("我在图书馆看书") |
| tl | P-S-O-K | V-S-O |

Aturan turunan yang berlaku di mesin: partikel kasus yang bermakna (ja `で/に`,
ko `에서/에`…) menjadi preposisi target (di/ke/dari) · postposisi keterangannya
di depan partikel · aturan tata bahasa MENANG atas statistik korpus (kasus
'saya air minum' vs 'saya minum air').


## Hukum pola kalimat BAHASA INGGRIS [operator, 2026-12-15]

Padanan SPOK Indonesia = **SVO** → **SVO-MPT** [Manner · Place · Time] →
umum **SVOCA** [Subject · Verb · Object · Complement · Adverbial].

Unsur: **S** pelaku [nomina/pronomina] · **V** WAJIB ada [padanan Predikat] ·
**O** penerima tindakan · **C** pelengkap [setelah linking verb is/am/are/seem] ·
**A** keterangan berurutan **Cara → Tempat → Waktu**.

5 pola dasar:
1. S+V — *She sleeps.* [Dia tidur.]
2. S+V+O — *I drink coffee.* [Saya minum kopi.]
3. S+V+C — *He is a doctor.* [Dia adalah seorang dokter.]
4. S+V+IO+DO — *Mom gave me a book.* [Ibu memberi saya sebuah buku.]
5. S+V+O+A — *They played football happily in the park yesterday.*
   [Mereka bermain sepak bola dengan gembira di taman kemarin.]

Perbedaan penting dgn SPOK Indonesia:
- **Verb wajib** — tanpa aktivitas pun ditambah `to be`: "Saya lapar" -> "I am hungry".
- **Urutan keterangan majemuk: Cara - Tempat - Waktu (MPT)**.


## Hukum pola 5 bahasa [operator, 2026-12-15] — melengkapi Indonesia & Inggris

| Bahasa | Pola dasar | Ciri khas | Contoh "Saya makan nasi" |
|---|---|---|---|
| **Malaysia** | S-P-O-K (SVO) | identik dengan Indonesia | Saya (S) makan (P) nasi (O). |
| **Cina** | S-Waktu-Tempat-P-O | waktu & tempat SEBELUM kata kerja | 今天我在家吃饭 |
| **Rusia** | S-P-O-K (SVO) | urutan fleksibel [kasus] | Я ем рис |
| **Jepang** | S-Topik-K-O-P (SOV) | **verba wajib di akhir** + partikel wa/ga/o/ni/de | 私はご飯を食べます |
| **Korea** | S-Partikel-K-O-P (SOV) | verba di akhir + partikel eun/neun, i/ga, eul/reul, eseo | 저는 밥을 먹습니다 |

Contoh lengkap: ms "Ali membaca buku di perpustakaan" · zh "今天我在家吃饭"
[tempat/waktu mendahului P] · ru "Я читаю книгу в библиотеке" · ja
"私は図書館で本を読みます" · ko "저는 도서관에서 책을 읽습니다".

Selaras dgn POLA_TARGET mesin [zh = S-K-P-O · ja/ko = S-K-O-P · ms/ru =
S-P-O-Pel-K] — hukum diuji `alat/uji_tahap5.py` & `uji_tahap3.py`.


## Hukum pola kalimat ASIA TENGGARA — 11 negara [operator, 2026-12-15]

**S-P-O-K (SVO) — 9 negara** [sama dgn Indonesia]: Indonesia · Malaysia ·
Brunei · Singapura [kecuali Tamil] · Timor-Leste [Tetun] · Thailand · Laos ·
Kamboja · Vietnam. Contoh "Saya makan nasi di rumah":
- th: *Phom kin khao thi ban* · lo: *Khony kin khao yu huean* ·
  km: *Knyom nyam bay nov pteah* · vi: *Tôi ăn cơm ở nhà* ·
  tet: *Ha'u han etu iha uma*

**P-S-O-K (VSO/VOS) — 1 negara**: Filipina [Tagalog] + penanda ang/ng/sa —
*Kumakain ako ng kanin sa bahay.* [Makan saya nasi di rumah.]

**S-K-O-P (SOV) — 1 negara**: Myanmar [Burma] + Tamil Singapura — predikat
DI AKHIR + partikel purna-nomina [mirip Jepang/Korea] —
*Kya-naw ein-hma hta-min sar-par-tal.* [Saya di rumah nasi makan.]

**Dua ciri umum SEA:**
1. **Hukum D-M**: kata sifat SETELAH kata benda [kecuali Mandarin & Tamil]:
   *kopi panas*, bukan *panas kopi*.
2. **Efisiensi waktu**: verba TIDAK berkonjugasi — waktu lewat keterangan
   [kemarin · sedang · akan].


## Hukum detail BURMESE (Myanmar) [operator, 2026-12-15]

Pola **S-K-O-P [SOV]** — predikat SELALU di akhir; partikel purna-nomina
[seperti Jepang/Korea].

**Susunan unsur:**
- S + partikel subjek [-ka/က, opsional dalam santai]
- **K: WAKTU dahulu, TEMPAT kemudian** [-hma/မှာ 'di', -ko/ကို 'ke']
- O + partikel objek [-ko/ကို; sering gugur utk benda mati]
- P + **akhiran kalimat WAJIB**: -tal [တယ် = pernyataan] · -mal [မယ် = akan]

**Contoh kanonik "Saya makan nasi di rumah":**
ကျွန်တော် [S] အိမ်မှာ [K] ထမင်း [O] စားပါတယ် [P] =
*Kya-naw ein-hma hta-min sar-par-tal.* [Saya di rumah nasi makan.]

**Ciri khas:**
1. Akhiran predikat = penanda waktu TANPA konjugasi: စားတယ် [kini/lampau] ·
   စားမယ် [akan] · မစားဘူး [negatif].
2. Hukum D-M: sifat purna-nomina — ein kyi = rumah besar.
3. Subjek sering GUGUR bila konteks jelas.


## Hukum detail MALAYSIA — Bahasa Melayu [operator, 2026-12-15]

Pola **S-P-O-K** [identik Indonesia] + kerangka **FN + FK** [Frasa Nama +
Frasa Kerja, Tatabahasa Dewan].

**4 ayat dasar:** FN+FN [Abang saya (S) guru (P)] · FN+FK [Adik (S) sedang
tidur (P)] · FN+FA [Rumah itu (S) sangat besar (P)] · FN+FS [Mereka (S) ke
sekolah (P)].

**Contoh kanonik:** *Ibu (S) membeli (P) ikan (O) di pasar pada waktu pagi (K).*

**Diksi & partikel [baku / percakapan]:**
- waktu: sedang|tengah · sudah|dah|telah · akan|nak
- negasi: **tak/tidak** sebelum verba/adjektiva · **bukan** sebelum nomina/sendi
  [Saya tak faham · Itu bukan kereta saya]
- pronomina: saya|aku · awak|kamu|anda · dia|beliau · kami|kita · mereka|diorang
- Hukum D-M: penjelas purna-inti [kereta baharu]

Pilihan baku [formal] = default mesin; varian percakapan didukung lewat
sinonim 04 [tengah/dah/nak/diorang].


## Hukum detail THAILAND [operator, 2026-12-15]

Pola **S-P-O-K [SVO]** — sangat mirip Indonesia; verba TANPA konjugasi
[waktu/jamak]. Adjektiva bisa langsung jadi predikat tanpa 'to be'.

Unsur: S [pronomina sopan: ผม lk / ฉัน pr] · P [verba/adjektiva] · O ·
**K di akhir** [tempat; waktu boleh di depan utk penekanan] + partikel sopan
[ครับ lk / ค่ะ pr].

**Contoh kanonik "Saya makan nasi di rumah":**
ผม (S) กิน (P) ข้าว (O) ที่บ้าน (K) ครับ = *Phom kin khao thi ban khrap.*

**Aturan operasional:**
1. Penanda waktu TANPA konjugasi: **กำลัง** [sedang] sebelum verba · **จะ**
   [akan] sebelum verba · **แล้ว** [sudah] di AKHIR kalimat.
2. Hukum D-M: sifat purna-nomina — บ้านใหญ่ = rumah besar; น้ำร้อน = air panas.
3. Negasi: **ไม่** tepat sebelum verba/adjektiva — *Phom mai kin khao.*
4. Tanya: partikel **ไหม** di UJUNG tanpa mengubah urutan — *Khun kin khao mai?*

## Hukum detail VIETNAM [operator, 2026-12-14]
S-P-O-K [analitik, tanpa konjugasi]. Penanda waktu DI DEPAN verba: sudah
**đã** · sedang **đang** · akan **sẽ**. Negasi **không** sebelum verba;
**không phải là** sebelum nomina. Tanya: **không?** di ujung. D-M [nhà lớn].
K: tempat purna-objek; waktu di akhir/awal [penekanan]. Contoh kanonik:
*Tôi ăn cơm ở nhà hôm nay.* [Hôm nay tôi ăn cơm ở nhà.]

## Hukum detail TETUN [operator, 2026-12-14]
S-P-O-K [hampir identik Indonesia; minim imbuhan, tanpa konjugasi].
Penanda waktu: **hela** [sedang] & **ona** [sudah] SETELAH verba/akhir ·
**sei** [akan] SEBELUM verba. Negasi **la** sebelum verba; **la'ós** sebelum
nomina. D-M [uma boot]. Contoh: *Ha'u han etu iha uma ohin.* [Ohin ha'u
han etu iha uma.] Serapan Portugis [obrigadu, servisu] lumrah.

## Hukum detail FILIPINA [operator, 2026-12-14]
P-S-O-K [VSO] — predikat DI DEPAN + penanda: S+**ang/si**, O+**ng/ni**,
K+**sa/kay**. Contoh: *Kumakain ako ng kanin sa bahay.*
- Pola alternatif S-P-O-K dengan partikel **ay** [formal/kaku].
- Aspek lewat afiks: kain [dasar] · kumain [lampau] · kumakain [kini] ·
  kakain [akan].
- Sifat: linker **-ng/na** [Malaking bahay / Bahay na malaki].
- Negasi **hindi** di awal sebelum predikat.

## Hukum detail LAO [operator, 2026-12-14]
S-P-O-K [analitik tonal, mirip Thailand, tanpa konjugasi]. Penanda waktu:
**kamlang** [sedang] / **si/ja** [akan] sebelum verba · **laeo** [sudah]
di AKHIR. Negasi **bo** [ບໍ່] sebelum verba · tanya **bo?** di ujung.
D-M [huean nyai]. Contoh: *Khony kin khao yu huean mue ni.*

## Hukum detail KHMER [operator, 2026-12-14]
S-P-O-K [analitik non-tonal, tanpa konjugasi]. Penanda waktu: **kompung**
[sedang] / **neung** [akan] sebelum verba · **haey** [sudah] di AKHIR.
Negasi **min ... te** [pengapit predikat-objek] · tanya **te?** di ujung.
Partikel sopan baat/chaah. D-M [pteah thom]. Contoh:
*Knyom nyam bay nov pteah thngai nih.*

## Hukum detail RUSIA [operator, 2026-12-14]
Standar S-P-O-K [SVO] tapi **urutan fleksibel** [kasus!]. S=Nominativus ·
P terkonjugasi [tanpa 'to be' kini] · O=Akusativus · K=Preposisional.
- Topic-Comment: info baru di AKHIR [Knigu chitayu ya = Sayalah pembacanya].
- **Hukum M-D: sifat SEBELUM nomina + berkesesuaian gender/jumlah**
  [Bolshoy dom] — KEBALIKAN SEA!
- Negasi **ne** sebelum kata disangkal · tanya = intonasi, urutan sama.
Contoh: *Ya chitayu knigu v biblioteke segodnya.*

## Hukum detail MANDARIN [operator, 2026-12-14]
**S - Waktu - Tempat - P - O** [aturan K ketat: waktu & tempat SEBELUM
predikat; kesalahan umum = meniru posisi Indonesia]. Sifat = predikat
dgn **很** [hěn] pendahulu; 'adalah/shì' jarang utk predikat adjektiva.
Contoh: *我今天在家吃饭* [Wǒ jīntiān zài jiā chī fàn].

## Hukum detail JEPANG [operator, 2026-12-14]
**S + は/が - K[ waktu+に · tempat+で/に ] - O + を - P [WAJIB di akhir]**
= SOV. Konjugasi predikat: -masu [kini/akan] · -masen [negasi] ·
-mashita [lampau] · -masendeshita. **Hukum M-D: penjelas SEBELUM nomina**
[大きい家 · 私の本]. Subjek sering gugur. Tanya: **か** di akhir.
Contoh: *私は今日家でご飯を食べます.*

## Hukum detail KOREA [operator, 2026-12-14]
**S + 은/는|이/가 - K[ waktu+에 · tempat+에서/에 ] - O + 을/를 - P
[WAJIB di akhir]** = SOV [kembar Jepang]. Konjugasi: 먹어요 [kini] ·
먹었어요 [lampau] · 먹을 거예요 [akan]. Sifat = predikat [크다 langsung].
**Hukum M-D** [큰 집]. Negasi **안** sebelum predikat. Tanya: intonasi
[atau -ㅂ니까 utk formal].
Contoh: *저는 오늘 집에서 밥을 먹어요.*
