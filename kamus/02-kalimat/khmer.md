# Khmer (Kamboja) (MENTAH + Romanisasi mesin)

**Pertanyaan: contoh kalimat asli bagaimana — dan tersusunnya pola apa?**

Aturan identik dengan lapisan karakter & kata: sumber+lisensi wajib ·
verifikasi programatik · atribusi via ID Tatoeba.

**Pola dasar (tipologi umum): S-P-O** — padanan arti kalimat = lapisan `03-arti-dan-bukti`.

## Sumber (diverifikasi 2026-12-12)

| Sumber | Isi | Lisensi |
|---|---|---|
| **Tatoeba** (`tatoeba.org`, pasangan `ind-khm` + pivot eng) | **50 kalimat** (langsung 106) | **CC BY 2.0 FR** — atribusi via ID |

> Setiap baris membawa **ID Tatoeba** -> `tatoeba.org/sentences/<id>` = jejak asal +
> penulis kalimat. ID yang sudah jadi ground-truth bench dikecualikan (anti bocor).

| № | Kalimat | Romanisasi (mesin) | ID |
|---|---|---|---|
| № | Kalimat | Romanisasi | Sumber |
|---|---|---|---|


## Catatan audit pola [2026-12-17] — DITANDAI, TIDAK DIHAPUS

Baris №1–25 = **kontrak tahap-2** [`alat/uji_tahap2.py`] — wajib tetap utuh.
Baris berikut berstatus **RAGU** menurut audit [tak bisa diputus aturan sederhana;
bukan pelanggaran pola] — ditandai sesuai perintah operator, tidak dihapus:

- №4 — ខ្ញុំមានពេល ។ — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №6 — ខ្ញុំមិនមានលុយទេ ។ — RAGU [keterangan 'មាន' tampak sbg modifikator frasa nomina, bukan K klausa — tak bisa diputus]
- №8 — ខ្ញុំអត់មានលុយទេ។ — RAGU [keterangan 'មាន' tampak sbg modifikator frasa nomina, bukan K klausa — tak bisa diputus]
- №10 — ថ្ងៃនេះអាកាសធាតុក្តៅ។ — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №12 — ភ្នែករបស់នាងពណ៌ខៀវ ។ — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №13 — ហេតុអី ? — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №14 — សូមស្វាគមន៏! — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]
- №18 — កញ្ចក់ងាយនឹងបែក។ — RAGU [verba tak terdeteksi (POS tak dikenal) — pola tak bisa diputus]

Semua baris lain di file ini **TAAT** hukum pola-kalimat-dunia.md.
| 1 | ខ្ញុំកំពុងហូបបាយថ្ងៃត្រង់ | khnhoamkamponghoubbaythngaitrnga | `9125652` |
| 2 | នេះមិនមែនជាការសរសេរដោយដៃរបស់គាត់ទេ។ | neahmenmaenchakarsrserdaoydairbsakatate. | `8530714` |
| 3 | អាហ្វ្រិក គឺជាទ្វីបមួយ។ | 'ahvrek keuchatveibmuoy. | `6992365` |
| 4 | ខ្ញុំមានពេល ។ | khnhoammanpel . | `4859592` |
| 5 | រីករាយថ្ងៃខួបកំណើត ! | reikraythngaikhuobkamnaeut ! | `3490511` |
| 6 | ខ្ញុំមិនមានលុយទេ ។ | khnhoammenmanloyte . | `4568072` |
| 7 | ខ្ញុំអត់លុយទេ ។ | khnhoam'taloyte . | `4568073` |
| 8 | ខ្ញុំអត់មានលុយទេ។ | khnhoam'tamanloyte. | `5669467` |
| 9 | អត់យល់ ។ | 'tayla . | `4567994` |
| 10 | ថ្ងៃនេះអាកាសធាតុក្តៅ។ | thngaineah'akasthatoktau. | `4423200` |
| 11 | ខ្ញុំគឺជាមនុស្សស្រី ។ | khnhoamkeuchamnosssrei . | `3763369` |
| 12 | ភ្នែករបស់នាងពណ៌ខៀវ ។ | phnaekrbsanangpnrkhiev . | `4506099` |
| 13 | ហេតុអី ? | heto'ei ? | `5668830` |
| 14 | សូមស្វាគមន៏! | soumsvakmn! | `5668943` |
| 15 | ខ្ញុំ អត់ដឹង ។ | khnhoam 'tadoeng . | `4567952` |
| 16 | នេះជា CD ដែលខ្ញុំកំពុងស្វែងរក។ | neahcha CD daelkhnhoamkampongsvaengrk. | `11467401` |
| 17 | ហ្វេសប៊ុកពិតជាគួរឲ្យធុញ។ | hvesbokpetchakuoraoythonh. | `11467512` |
| 18 | កញ្ចក់ងាយនឹងបែក។ | knhchkangaynoengbaek. | `11472341` |
| 19 | មើលខាងលើ។ | maeulkhanglaeu. | `11472378` |
| 20 | កាតព្វកិច្ចជាចំបង។ | katpvkechchchachambng. | `11472386` |
| 21 | សំខាន់ជាងគេ ត្រូវអត់ធ្មត់។ | samkhanachangke trouv'tathmta. | `11472390` |
| 22 | ចុះហត្ថលេខានៅខាងលើបន្ទាត់នេះ។ | choahhtthlekhanaukhanglaeubntataneah. | `11472409` |
| 23 | មើលលើអគារនោះ។ | maeullaeu'karnaoah. | `11472410` |
| 24 | សុខភាពសំខាន់ជាងភាពមានបាន។ | sokhphapsamkhanachangphapmanban. | `11472412` |
| 25 | ចាបមួយហោះនៅលើ។ | chabmuoyhaoahnaulaeu. | `11472414` |
| 26 | ភ្លើង! រត់! | phlaeung! rta! | `11475001` |
| 27 | ខ្ញុំរត់។ | khnhoamrta. | `11475002` |
| 28 | គាត់រត់។ | katarta. | `11475008` |
| 29 | នាងរត់។ | nangrta. | `11475009` |
| 30 | ចាប់ផ្តើមរត់។ | chabaphtaeumrta. | `11475012` |
| 31 | រកឆ្មា។ | rkchhma. | `11475083` |
| 32 | ស្វែងរកឆ្មា។ | svaengrkchhma. | `11475085` |
| 33 | ស្លឹកឈើកំពុងធ្លាក់ចុះ។ | sloekchhaeukampongthlakachoah. | `11475138` |
| 34 | ស្លឹកឈើកំពុងធ្លាក់។ | sloekchhaeukampongthlaka. | `11475139` |
| 35 | ខ្ញុំបានទៅដែរ។ | khnhoambantaudaer. | `11475161` |
| 36 | ខ្ញុំក៏បានទៅដែរ។ | khnhoamkbantaudaer. | `11475167` |
| 37 | អ្នកក៏អាចធ្វើវាដូច្នោះដែរ។ | 'nkk'achthvaeuvadouchnaoahdaer. | `11475193` |
| 38 | ឯងក៏អាចធ្វើវាដូច្នោះដែរ។ | aengk'achthvaeuvadouchnaoahdaer. | `11475194` |
| 39 | ផឹកទឹក។ | phoektoek. | `11475253` |
| 40 | ញ៉ាំទឹក។ | nhaamtoek. | `11475254` |
| 41 | ពិសាទឹក។ | pesatoek. | `11475256` |
| 42 | ចាំបន្តិច! | chaambntech! | `11476831` |
| 43 | កាន់វា! | kanava! | `11476832` |
| 44 | កាន់! | kana! | `11476833` |
| 45 | ចាំបន្តិច។ | chaambntech. | `11476834` |
| 46 | នាងដើរ។ | nangdaeur. | `11478357` |
| 47 | ខ្ញុំផឹកទឹក | khnhoamphoektoek | `Kurasi Sumber Lain` |
| 48 | ម្ដាយចម្អិនបាយ | mdaychm'enbay | `Kurasi Sumber Lain` |
| 49 | យើងទៅសាលា | yaeungtausala | `Kurasi Sumber Lain` |
| 50 | យប់នេះត្រជាក់ | ybaneahtrchaka | `Kurasi Sumber Lain` |
| 51 | ខ្ញុំញ៉ាំបាយ | khnhoamnhaambay | `Kurasi Sumber Lain swadesh` |
| 52 | គាត់ផឹកទឹក | kataphoektoek | `Kurasi Sumber Lain swadesh` |
| 53 | ខ្ញុំ ស៊ី បាយ។ | khnhoam sei bay. | Kurasi Sumber Lain [Saya makan nasi.] |
| 54 | ខ្ញុំ ស៊ី ទឹក | khnhoam sei toek | contoh pola turunan mesin [dari 01] |
| 55 | ខ្ញុំ ស៊ី បាយ | khnhoam sei bay | contoh pola turunan mesin [dari 01] |
| 56 | ខ្ញុំ មើល ទឹក | khnhoam maeul toek | contoh pola turunan mesin [dari 01] |
| 57 | ខ្ញុំ មើល បាយ | khnhoam maeul bay | contoh pola turunan mesin [dari 01] |
| 58 | ខ្ញុំ ធ្វើ ទឹក | khnhoam thvaeu toek | contoh pola turunan mesin [dari 01] |
| 59 | ខ្ញុំ ធ្វើ បាយ | khnhoam thvaeu bay | contoh pola turunan mesin [dari 01] |
| 60 | ខ្ញុំ លើក ទឹក | khnhoam laeuk toek | contoh pola turunan mesin [dari 01] |
| 61 | ខ្ញុំ លើក បាយ | khnhoam laeuk bay | contoh pola turunan mesin [dari 01] |
| 62 | សុខ​សប្បាយ​? | sokh sbbay ​ ? | `2847327` |
| 63 | អាឡូ សុខ​សប្បាយ​? | 'alou  sokh sbbay ​ ? | `2847338` |
| 64 | តោះ! ចាប់ផ្តើមញ៉ាំបាយទៅ ។ | taoah !  chabaphtaeumnhaambaytau  ។ | `4526888` |
| 65 | ខ្ញុំស្រលាញ់ឆ្មា ។ | khnhoamsrlanhachhma  ។ | `4504437` |
| 66 | តើអ្នកជួយខ្ញុំបានទេ? | taeu'nkchuoykhnhoambante ? | `3742029` |
| 67 | ម្ហូបស្រស់ៗ គឺ គួរឱ្យឆ្ងាញ់ណាស់ ។ | mhoubsrsa-  keu  kuoraoychhnganhanasa  ។ | `4526993` |
| 68 | លាង​ចាន ។ | lang chan  ។ | `3942341` |
| 69 | មកញ៉ាំបាយជាមួយខ្ញុំ ។ | mknhaambaychamuoykhnhoam  ។ | `3742304` |
| 70 | អ្នក​ចូលចិត្ត​ភ្លេង​ទេ​? | 'nk choulchett phleng te ​ ? | `2831889` |
| 71 | បំភ្លេច​ចោល​ទៅ​! | bamphlech chaol tau ​ ! | `2831838` |
| 72 | ខ្ញុំរាគអាចម៍ដាក់ខោ​ ។ | khnhoamrak'achmdakakhao ​  ។ | `4283778` |
| 73 | តើសប្បាយទេ ? | taeusbbayte   ? | `4568086` |
| 74 | ចង់ញ៉ាំអី? | chnganhaam'ei ? | `5670463` |
| 75 | នេះជាអ្វី? | neahcha'vei ? | `11480985` |
| 76 | កុំស្លាប់អី។ | koamslaba'ei. | `11486669` |
| 77 | ខ្ញុំចូលចិត្តឆ្មា ។ | khnhoamchoulchettchhma  ។ | `4504429` |
| 78 | ខ្ញុំចង់ទិញកាតទូរស័ព្ទ។ | khnhoamchngatenhkattoursapt. | `6986581` |
| 79 | ពួកគេបានចាកចេញម្តងមួយៗ។ | puokkebanchakchenhmtngmuoy-. | `12144552` |
| 80 | វ៉ាលីស៍ខ្ញុំនៅណា? | valeiskhnhoamnauna ? | `6986585` |
| 81 | ចង់ទៅមើលកុនអត់? | chngataumaeulkon'ta ? | `6986593` |
| 82 | សៀវភៅ​ខ្ញុំ​នៅ​ទី​នេះ​។ | sievphau khnhoam nau tei neah ​។ | `3165831` |
| 83 | យប់ជ្រៅហើយ ចូលគេងទៅ។ | ybachrauhaeuy  choulkengtau. | `12478105` |
| 84 | ខ្ញុំញ៉ាំបាយថ្ងៃត្រង់ជាមួយនាងរាល់ថ្ងៃ។ | khnhoamnhaambaythngaitrngachamuoynangralathngai. | `6987349` |
| 85 | អ្នកមិនមែនជាម្ដាយខ្ញុំទេ ។ | 'nkmenmaenchamdaykhnhoamte  ។ | `4486590` |
| 86 | ខ្ញុំមិនមែនជា គ្រូពេទ្យទេ ។ | khnhoammenmaencha  kroupetyte  ។ | `4567973` |
| 87 | ខ្ញុំ​មិន​ចង់​ទៅ​សាលារៀន​ទេ ។ | khnhoam men chnga tau salarien te  ។ | `3693644` |
| 88 | ខ្ញុំចង់រស់។ | khnhoamchngarsa. | `2439261` |
| 89 | ខ្ញុំចូលចិត្តទីក្រុងនេះ។ | khnhoamchoulchettteikrongneah. | `8864787` |
| 90 | ម្ហូបពណ៍ក្រហមនេះ ឈ្មោះអី ? | mhoubpnkrhmneah  chhmaoah'ei   ? | `4524862` |
| 91 | ភាសាអេស្ប៉ាញ ស្រួលរៀនណាស់ ។ | phasa'esbanh  sruolriennasa  ។ | `12477996` |
| 92 | ខ្ញុំជិះម៉ូតូខ្លួនឯង។ | khnhoamcheahmoutoukhluonaeng. | `6986632` |
| 93 | ខ្ញុំចូលចិត្តម្ហូបម៉ិចស៊ិកូ។ | khnhoamchoulchettmhoubmechsekou. | `6986602` |
| 94 | ចេញទៅ ! | chenhtau   ! | `4567998` |
| 95 | ឆ្លើយមក។ | chhlaeuymk. | `11481265` |
| 96 | ហេតុ​អ្វី​បង​មិន​មក ? | heto 'vei bng men mk   ? | `3695367` |
| 97 | ខ្ញុំចង់ទៅលេងប្រាសាទអង្គរវត្ត នៅក្នុងប្រទេសកម្ពុជា ។ | khnhoamchngataulengbrasat'ngkrvtt  nauknongbrteskmpocha  ។ | `13368114` |
| 98 | ខ្ញុំមិនដឹងថាខ្ញុំត្រូវការធ្វើវាដោយខ្លួនឯងទេ។ | khnhoammendoengthakhnhoamtrouvkarthvaeuvadaoykhluonaengte. | `13073441` |
| 99 | មួយ ពីរ បី បួន ប្រាំ ប្រាំមួយ ប្រាំពីរ ប្រាំបី ប្រាំបួន ដប់។ | muoy  peir  bei  buon  braam  braammuoy  braampeir  braambei  braambuon  dba. | `3160193` |
| 100 | ផ្ទះនៅណា? | phtahnauna ? | `6987339` |
| 101 | ខ្ញុំគិត, ដូច្នោះខ្ញុំនៅ ។ | khnhoamket ,  douchnaoahkhnhoamnau  ។ | `4568084` |
| 102 | ពួកម៉ាក​របស់​អ្នក​នៅ​ទីនេះ​។ | puokmak rbsa 'nk nau teineah ​។ | `3192874` |
| 103 | ក្មេងប្រុស​បោះ​ថ្ម​។ | kmengbros baoah thm ​។ | `2831792` |
| 104 | នេះជាសៀវភៅរបស់អ្នកណាគេ? | neahchasievphaurbsa'nknake ? | `11486590` |
| 105 | ក្មេងៗ ភាគច្រើន ចូលចិត្ត ការ៉េមណាស់។ | kmeng-  phakchraeun  choulchett  karemnasa. | `12478070` |
| 106 | មុនពេលញ៉ាំអី? | monpelnhaam'ei ? | `11481054` |
| 107 | ខ្ញុំឈឺក្បាល ។ | khnhoamchheukbal  ។ | `4568026` |
| 108 | គាត់ជា DJ។ | katacha   D J។ | `11486655` |
| 109 | ខ្ញុំឈឺ ។ | khnhoamchheu  ។ | `4743174` |
| 110 | ពួកគាត់បានចាកចេញម្តងមួយៗ។ | puokkatabanchakchenhmtngmuoy-. | `12144553` |
| 111 | ដឹងមុននឹងទៅ។ | doengmonnoengtau. | `11481068` |
| 112 | ដឹងមុននឹងចេញទៅ។ | doengmonnoengchenhtau. | `11481069` |
| 113 | អូនស្រលាញ់បង។ | 'ounsrlanhabng. | `5670301` |
| 114 | បងស្រលាញ់អូន។ | bngsrlanha'oun. | `5670300` |
| 115 | តើខ្ញុំអាចជួយអ្នកបានអត់ ? | taeukhnhoam'achchuoy'nkban'ta   ? | `4568045` |
| 116 | តើខ្ញុំអាចជួយអីបានទេ ? | taeukhnhoam'achchuoy'eibante   ? | `4568047` |
| 117 | ខ្ញុំជួយអីបានអត់ ? | khnhoamchuoy'eiban'ta   ? | `4568048` |
| 118 | ចប់ហើយ ! | chbahaeuy   ! | `4568089` |
| 119 | ខ្ញុំឈឺធ្មេញ ។ | khnhoamchheuthmenh  ។ | `4583353` |
| 120 | ខ្ញុំ មិនដឹងអីទេ ។ | khnhoam  mendoeng'eite  ។ | `4567953` |
| 121 | បច្ចុប្បន្ននេះ បឹច ខាលីហ្វា គឺជាអគារដែលខ្ពស់ជាងគេនៅលើពិភពលោក ។ | bchchobbnnneah  boech  khaleihva  keucha'kardaelkhpsachangkenaulaeupephplaok  ។ | `4382882` |
| 122 | អូនស្រលាញ់បង ! | 'ounsrlanhabng   ! | `5046809` |
| 123 | ខ្ញុំគិត, អញ្ជឹងខ្ញុំនៅ ។ | khnhoamket ,  'nhchoengkhnhoamnau  ។ | `4568083` |
| 124 | ខ្ញុំចង់ទៅ។ | khnhoamchngatau. | `4484417` |
| 125 | ខ្ញុំ​ចង់​ទៅ​ជាមួយ​អ្នក​។ | khnhoam chnga tau chamuoy 'nk ​។ | `2844431` |
| 126 | ខ្ញុំ​មិន​ចង់​ធ្វើ​ឱ្យ ថម អាម៉ាស់​មុខ​ទេ​។ | khnhoam men chnga thvaeu aoy  thm  'amasa mokh te ​។ | `2871734` |
| 127 | អ្នក​ចូលចិត្ត​លេង​បោះប៊ូល​ទេ​? | 'nk choulchett leng baoahboul te ​ ? | `3160383` |
| 128 | កំពុងមើលអីហ្នឹង? | kampongmaeul'eihnoeng ? | `6986636` |
| 129 | តើអ្នករស់នៅទីនេះ ? | taeu'nkrsanauteineah   ? | `4568055` |
| 130 | តើលោករស់នៅនេះ ? | taeulaokrsanauneah   ? | `4568056` |
| 131 | រស់នៅទីនេះមែន ? | rsanauteineahmaen   ? | `4568057` |
| 132 | ខ្ញុំឈឺឡាតែត ។ | khnhoamchheulataet  ។ | `4566517` |
| 133 | ខ្ញុំស្រេកទឺក ។ | khnhoamsrekteuk  ។ | `4568042` |
| 134 | តើអ្នកចង់បានអ្វី ? | taeu'nkchngaban'vei   ? | `4567978` |
| 135 | តើចង់បានអីហ្នឹង ? | taeuchngaban'eihnoeng   ? | `4567979` |
| 136 | តើឯងចង់បានអី ? | taeuaengchngaban'ei   ? | `4567980` |
| 137 | ចង់បានអី ? | chngaban'ei   ? | `4567981` |
| 138 | ពាក្យសម្ងាត់ គឺ « មុយរាល » ។ | pakysmngata  keu   «  moyral   »  ។ | `4568063` |
| 139 | ពាក្យសំងាត់ គឺ « មុយរាល » ។ | pakysamngata  keu   «  moyral   »  ។ | `4568064` |
| 140 | លេខសម្ងាត់ គឺ « មុយរាល » ។ | lekhsmngata  keu   «  moyral   »  ។ | `4568065` |
| 141 | លេខសំងាត់ គឺ « មុយរាល » ។ | lekhsamngata  keu   «  moyral   »  ។ | `4568066` |
| 142 | ខ្ញុំ នឹងមកវិញលឿន ។ | khnhoam  noengmkvenhloean  ។ | `4567975` |
| 143 | ខ្ញុំ នឹងមកវិញឆាប់ៗនេះ ។ | khnhoam  noengmkvenhchhaba-neah  ។ | `4567976` |
| 144 | ខ្ញុំ នឹងត្រលប់មកឆាប់ៗនេះ ។ | khnhoam  noengtrlbamkchhaba-neah  ។ | `4567977` |
| 145 | បក្សី​នៅ​លើ​មេឃ ។ | bksei nau laeu mekh  ។ | `3840128` |
| 146 | តើអ្នកកំពុងនិយាយអំពីអ្វី ? | taeu'nkkampongneyay'ampei'vei   ? | `4568038` |
| 147 | និយាយរឿងអី ? | neyayroeang'ei   ? | `4568039` |
| 148 | បន្ទប់ទឹកនៅណា? | bntbatoeknauna ? | `6986586` |
| 149 | បង្គន់​នៅ​ណា​? | bngkna nau na ​ ? | `3189053` |
| 150 | តើឯងគិតយ៉ាងណា ? | taeuaengketyangna   ? | `4662016` |
| 151 | ម្សៅត្រូវបានធ្វើទៅជានំប៉័ង។ | msautrouvbanthvaeutauchanambang. | `11485978` |
| 152 | តាម​ចិត្ត​អ្នក​។ | tam chett 'nk ​។ | `2846281` |
| 153 | ខ្ញុំនៅទីក្រុងឡុងដ៍ ។ | khnhoamnauteikronglongd  ។ | `4429624` |
| 154 | តើអ្នកបានស្នាក់នៅរយៈពេលប៉ុន្មាន ? | taeu'nkbansnakanauryakpelbonman   ? | `4568062` |
| 155 | វាមើលទៅដូចជិត។ | vamaeultaudouchchet. | `11517134` |
| 156 | ដែលវានៅជិត។ | daelvanauchet. | `11517140` |
| 157 | តើកីឡាអីដែលឯងចូលចិត្ត ? | taeukeila'eidaelaengchoulchett   ? | `4527932` |
| 158 | តើអ្នកអស់កម្លាំង ? | taeu'nk'sakmlaamng   ? | `4568034` |
| 159 | អ្នកសុខសប្បាយទេ? | 'nksokhsbbayte ? | `1897915` |
| 160 | សុខសប្បាយអត់ ? | sokhsbbay'ta   ? | `4580125` |
| 161 | ច្បាស់ជាអញ្ចឹងហើយ! | chbasacha'nhchoenghaeuy ! | `5668965` |
| 162 | សូមចាំបន្តិច ។ | soumchaambntech  ។ | `3742148` |
| 163 | លា​សិន​ហើយ​។ | la sen haeuy ​។ | `1897917` |
| 164 | លា​ហើយ​! | la haeuy ​ ! | `2847406` |
| 165 | រត់! | rta ! | `11474994` |
| 166 | ទៅ! | tau ! | `4484382` |
| 167 | ចូរ​ស្ដាប់​។ | chour sdaba ​។ | `2850902` |
| 168 | សូម​ស្ដាប់​។ | soum sdaba ​។ | `2850904` |
| 169 | ឆ្លើយ! | chhlaeuy ! | `11481100` |
| 170 | យល់អត់? | yla'ta ? | `6986743` |
| 171 | ខ្ញុំហេវ ! | khnhoamhev   ! | `4568059` |
| 172 | ហេវបាយ ! | hevbay   ! | `4568061` |
| 173 | តើលោកត្រូវការទៅណា ? | taeulaoktrouvkartauna   ? | `4567955` |
| 174 | តើឯងទៅណាហ្នឹង ? | taeuaengtaunahnoeng   ? | `4567956` |
| 175 | តើអ្នកទៅកន្លែងណា ? | taeu'nktauknlaengna   ? | `4567958` |
| 176 | តើលោកត្រូវទៅណា ? | taeulaoktrouvtauna   ? | `4567959` |
| 177 | តើអូនចង់ញ៉ាំអី ? | taeu'ounchnganhaam'ei   ? | `4527189` |
| 178 | ទៅក្រៅទៅ ! | taukrautau   ! | `4567999` |
| 179 | ថាម៉េច? | thamech ? | `5668881` |
| 180 | ជល់មួយ ! | chlamuoy   ! | `3767566` |
| 181 | ញ៉ាំ ! | nhaam   ! | `4965206` |
| 182 | ឈប់! | chhba ! | `5669420` |
| 183 | ងើបឈរឡើង! | ngaeubchhrlaeung ! | `11513239` |
| 184 | អានតទៀត។ | 'anttiet. | `11486104` |
| 185 | បន្តការអាន។ | bntkar'an. | `11486105` |
| 186 | ចង់ញ៉ាំអីអត់ ? | chnganhaam'ei'ta   ? | `4568032` |
| 187 | ស្បើយ! | sbaeuy ! | `3767560` |
| 188 | យល់​ហើយ ។ | yla haeuy  ។ | `3783027` |
| 189 | ​រីករាយទិវាសិទ្ធិនារីអន្តរជាតិ ! | ​ reikraytevasetthenarei'ntrchate   ! | `4960602` |
| 190 | សូមស្វាគមន៍មកចូលរួម តាតូអេបា ! | soumsvakmnmkchoulruom  tatou'eba   ! | `5021522` |
| 191 | តើ​អ្នក​ចេះ​និយាយ​ភាសា​អង់គ្លេស​ទេ ? | taeu 'nk cheah neyay phasa 'ngakles te   ? | `3780587` |
| 192 | តើអ្នកសប្បាយចិត្តទេ ? | taeu'nksbbaychettte   ? | `4568085` |
| 193 | សប្បាយអត់ ? | sbbay'ta   ? | `4568087` |
| 194 | តោះយើងចាប់ផ្តើមធ្វើការ ។ | taoahyaeungchabaphtaeumthvaeukar  ។ | `4427546` |
| 195 | ខ្ញុំវាយថម។ | khnhoamvaythm. | `11498871` |
| 196 | ស្នាក់នៅណា? | snakanauna ? | `6987340` |
| 197 | ខ្ញុំឮចម្រៀង។ | khnhoamlueuchmrieng. | `11517267` |
| 198 | ខ្ញុំឮអ្នក។ | khnhoamlueu'nk. | `11517270` |
| 199 | ខ្ញុំឮអ្វីមួយ។ | khnhoamlueu'veimuoy. | `11517269` |
| 200 | ទុកខ្ញុំនៅម្នាក់ឯងបានហើយ ! | tokkhnhoamnaumnakaaengbanhaeuy   ! | `4568067` |
| 201 | ឱ្យខ្ញុំនៅម្នាក់់ឯង ! | aoykhnhoamnaumnakaaaeng   ! | `4568068` |
| 202 | ទុកខ្ញុំនៅស្ងាត់សិន ! | tokkhnhoamnausngatasen   ! | `4568069` |
| 203 | នេះគឺជា អាហារ ។ | neahkeucha  'ahar  ។ | `4524854` |
| 204 | ឆ្មាស្អប់ទឹក ។ | chhmas'batoek  ។ | `4504434` |
| 205 | ខ្ញុំ គឺ ហត់ ។ | khnhoam  keu  hta  ។ | `4568094` |
| 206 | ខ្ញុំអស់កម្លាំង ។ | khnhoam'sakmlaamng  ។ | `4568095` |
| 207 | អស់កម្លាំងណាស់ ។ | 'sakmlaamngnasa  ។ | `4568096` |
| 208 | ខ្ញុំ​គឺជា​មនុស្ស​ស្រី ។ | khnhoam keucha mnoss srei  ។ | `3763369` |
| 209 | រីករាយ​ថ្ងៃ​ខួប​កំណើត ! | reikray thngai khuob kamnaeut   ! | `3490511` |
| 210 | ចុយម៉ែវា ! | choymaeva ! | `4566782` |
| 211 | ខ្ញុំ​គឺ​និស្សិត​។ | khnhoamkeunesset. | `2831769` |
| 212 | នៅផ្ទះ។ | nauphtah. | `8626634` |
| 213 | សូមមេត្តនៅផ្ទះ | soummettnauphtah | `8642725` |
| 214 | ខ្ញុំ​ចង់​ស្លាប់​ជាង​។ | khnhoamchngaslabachang. | `2871731` |
| 215 | យើងចង់បានប្រយោគពេញលេញ។ | yaeungchngabanbryaokpenhlenh. | `9549053` |
| 216 | នេះមិនមែនជាការសរសេររបស់គាត់ទេ។ | neahmenmaenchakarsrserrbsakatate. | `8530713` |
| 217 | នំប៉័ងត្រូវបានធ្វើឡើងពីម្សៅ។ | nambangtrouvbanthvaeulaeungpeimsau. | `11485853` |
| 218 | សត្វស្វាស្រឡាញ់ចេក។ | stvsvasrlanhachek. | `11486130` |
| 219 | សត្វស្វាចូលចិត្តផ្លែចេក។ | stvsvachoulchettphlaechek. | `11486131` |
| 220 | បាទ​! យល់ព្រម​ ។ | bat! ylaprm . | `2849557` |
| 221 | ចា៎​! យល់ព្រម ​។ | cha!! ylaprm . | `2849559` |
| 222 | រីករាយ ឆ្នាំថ្មី ! | reikray chhnaamthmei ! | `4568006` |
| 223 | អបអរសាទរ ចូលឆ្នាំថ្មី ! | 'b'rsatr choulchhnaamthmei ! | `4568007` |
| 224 | ខ្ញុំ​ដឹង​ថា អ្នក​ចូលចិត្ត​គាត់​។ | khnhoamdoengtha 'nkchoulchettkata. | `3160368` |
| 225 | តើអ្នកនៅកន្លែងណា ? | taeu'nknauknlaengna ? | `4568021` |
| 226 | តើនៅកន្លែងណា ? | taeunauknlaengna ? | `4568022` |
| 227 | តើឯងនៅណា ? | taeuaengnauna ? | `4568023` |
| 228 | តើនៅណាហ្នឹង ? | taeunaunahnoeng ? | `4568024` |
| 229 | នៅណាហ្នឹង ? | naunahnoeng ? | `4568025` |
| 230 | មើល​ខាងលើ។ | maeulkhanglaeu. | `11472378` |
| 231 | យើងត្រូវការម្សៅទៀត។ | yaeungtrouvkarmsautiet. | `11485851` |
| 232 | ថមត្រូវការម្សៅខ្លះ។ | thmtrouvkarmsaukhlah. | `11485852` |
| 233 | យើងនាំចូលម្សៅពីអាមេរិក។ | yaeungnaamchoulmsaupei'amerek. | `11485854` |
| 234 | យើងកិនស្រូវឲ្យទៅជាម្សៅ។ | yaeungkensrouvaoytauchamsau. | `11485973` |
| 235 | ម្សៅត្រូវបានធ្វើពីស្រូវសាលី។ | msautrouvbanthvaeupeisrouvsalei. | `11485980` |
| 236 | ពួកគេកិនស្រូវសាលីឲ្យទៅជាម្សៅ។ | puokkekensrouvsaleiaoytauchamsau. | `11485990` |
| 237 | លាយម្សៅជាមួយពងទាពីរ។ | laymsauchamuoypngtapeir. | `11485991` |
| 238 | ឈប់វាយខ្ញុំទៅ! | chhbavaykhnhoamtau! | `11498868` |
| 239 | ឈប់វៃខ្ញុំទៅ! | chhbavaikhnhoamtau! | `11498870` |
| 240 | ទៅមុនទៅ ។ | taumontau . | `4484390` |
| 241 | តោះទៅ ! | taoahtau ! | `4568077` |
| 242 | តោះយើងទៅ ! | taoahyaeungtau ! | `4568079` |
| 243 | បិទសៀវភៅ។ | betsievphau. | `11517131` |
| 244 | បិទសៀវភៅអ្នក។ | betsievphau'nk. | `11517132` |
| 245 | ខ្ញុំ​ចុះចាញ់​ហើយ​។ | khnhoamchoahchanhahaeuy. | `2847287` |
| 246 | គាត់​និយាយ​ប្រាំ​ភាសា ។ | kataneyaybraamphasa . | `3773483` |
| 247 | បាញ់! | banha! | `5673716` |
| 248 | រកឆ្មាមើល ។ | rkchhmamaeul . | `4504451` |
| 249 | រាត្រី​សួស្តី ! | ratreisuostei ! | `3802077` |
| 250 | ទៅទៅ ! | tautau ! | `4568000` |
| 251 | ទៅឱ្យឆ្ងាយ ! | tauaoychhngay ! | `4568001` |
| 252 | រត់។ | rta. | `11474995` |
| 253 | ពួកគេបានទៅស្ទូចត្រី។ | puokkebantaustouchtrei. | `11486070` |
| 254 | វាយខ្ញុំ។ | vaykhnhoam. | `11498833` |
| 255 | វាយខ្ញុំមក។ | vaykhnhoammk. | `11498834` |
| 256 | វៃខ្ញុំមក។ | vaikhnhoammk. | `11498836` |
| 257 | បិទទ្វារ។ | bettvar. | `11517125` |
| 258 | ឈប់វៃ! | chhbavai! | `11479481` |
| 259 | ឈប់វៃគ្នា! | chhbavaikna! | `11479482` |
| 260 | លាងមុខ។ | langmokh. | `11517079` |
| 261 | លាងមុខអ្នក។ | langmokh'nk. | `11517082` |
| 262 | គាត់ស្រឡាញ់ការស្ទូចត្រី។ | katasrlanhakarstouchtrei. | `11486069` |
| 263 | គាត់ដើរ។ | katadaeur. | `11478359` |
| 264 | ស្ដាប់! | sdaba! | `5673548` |
| 265 | ចូលចិត្តវាអត់ ? | choulchettva'ta ? | `4484365` |
| 266 | ខ្ញុំសុខសប្បាយ ។ | khnhoamsokhsbbay . | `4580236` |
| 267 | ជួយខ្ញុំផង ។ | chuoykhnhoamphng . | `3742088` |
| 268 | តើហេតុអី្វអ្នកយំ ? | taeuheto'eiv'nkyam ? | `4568015` |
| 269 | តើហេតុអីអូនយំ ? | taeuheto'ei'ounyam ? | `4568016` |
| 270 | តើមូលហេតុអីជាអ្នកយំ ? | taeumoulheto'eicha'nkyam ? | `4568018` |
| 271 | ហេតុអីបានជាអូនយំ ? | heto'eibancha'ounyam ? | `4568019` |
| 272 | ហេតុអីបានយំ ? | heto'eibanyam ? | `4568020` |
| 273 | ខ្ញុំ គេងអត់លក់ ។ | khnhoam keng'talka . | `4567942` |
| 274 | សៀវភៅ គឺនៅលើតុ ។ | sievphau keunaulaeuto . | `4568049` |
| 275 | សៀវភៅនៅលើតុ ។ | sievphaunaulaeuto . | `4568050` |
| 276 | សៀវភៅទុកលើតុ ។ | sievphautoklaeuto . | `4568051` |
| 277 | តើអ្នកស្រលាញ់ខ្ញុំទេ ? | taeu'nksrlanhakhnhoamte ? | `4568052` |
| 278 | តើអូនស្រលាញ់បងហេ៎ ? | taeu'ounsrlanhabnghe! ? | `4568053` |
| 279 | តើបងស្រលាញ់អូនអត់ ? | taeubngsrlanha'oun'ta ? | `4568054` |
| 280 | ចូលគេង។ | choulkeng. | `11517235` |
| 281 | ខ្ញុំ ត្រូវការដេក ។ | khnhoam trouvkardek . | `4552987` |
| 282 | កុំទៅ។ | koamtau. | `4484392` |
| 283 | វានៅជិត។ | vanauchet. | `11517152` |
| 284 | ខ្ញុំស្តាប់បាន។ | khnhoamstababan. | `11517303` |
| 285 | ខ្ញុំអាចឮ។ | khnhoam'achlueu. | `11517304` |
| 286 | តើអ្នកជានណា? | taeu'nkchanna? | `3742078` |
| 287 | ញ៉ាំបាយហើយនៅ? | nhaambayhaeuynau? | `6986635` |
| 288 | ខ្ញុំរាគនោមដាក់ខោ ។ | khnhoamraknaomdakakhao . | `4584799` |
| 289 | គាត់និយាយចិនញាប់ ។ | kataneyaychennhaba . | `4595376` |
| 290 | មនុស្សទាំងអស់សុទ្ធតែ ស្រលាញ់ កីឡា ។ | mnosstaamng'sasotthtae srlanha keila . | `4527383` |
| 291 | សុំទោសដែលខ្ញុំមកយឺត ។ | soamtaosdaelkhnhoammkyeut . | `4553112` |
| 292 | ខ្ញុំ ស្រលាញ់កីឡាហែលទឹក ។ | khnhoam srlanhakeilahaeltoek . | `4527272` |
| 293 | មុនពេលបរិភោគ? | monpelbrephaok? | `11481055` |
| 294 | អ្នក​ធ្វើ​អ្វី​? | 'nkthvaeu'vei? | `2852178` |
| 295 | ខ្ញុំសន្យា។ | khnhoamsnya. | `11491070` |
| 296 | សូមងើបឈរ។ | soumngaeubchhr. | `11491072` |
| 297 | ត្រជាក់ចិត្ត។ | trchakachett. | `11486646` |
| 298 | ឥតគិតថ្លៃ។ | etketthlai. | `11486564` |
| 299 | ងងុយគេង! | ngngoykeng! | `11467546` |
| 300 | ខ្ញុំកំពុងរវល់។ | khnhoamkampongrvla. | `11486649` |
