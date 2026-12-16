# Korean (MENTAH, tanpa terjemahan)

**Pertanyaan: contoh kalimat asli Korea bagaimana — dan tersusunnya pola apa?**

Aturan **identik dengan lapisan karakter & kata** ([`../karakter/README.md`](../00-karakter/README.md),
[`../07-terverifikasi/README.md`](../07-terverifikasi/README.md)): MENTAH tanpa terjemahan ·
sumber+lisensi wajib · verifikasi programatik.

**Pola dasar (tipologi umum): S-O-V** — dicatat sebagai struktur; padanan
arti kalimat = lapisan `03-arti-dan-bukti` (menyusul).

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi |
|---|---|---|
| **Tatoeba** (`tatoeba.org`, API `from=<kode>&sort=created`) | **46 kalimat** — teks asli saja (kolom terjemahan TIDAK disalin) | **CC BY2.0 FR** — atribusi via ID kalimat |

> Setiap baris membawa **ID Tatoeba** → `tatoeba.org/sentences/<id>` = jejak
> asal + penulis kalimat (syarat atribusi CC BY terpenuhi lewat ID ini).

## Kalimat mentah (300)

| # | Kalimat (mentah) | Romanisasi (mesin) | ID |
|---|---|---|
| № | Kalimat | Romanisasi | Sumber |
|---|---|---|---|


## Catatan audit pola [2026-12-17] — DITANDAI, TIDAK DIHAPUS

Baris №1–25 = **kontrak tahap-2** [`alat/uji_tahap2.py`] — wajib tetap utuh.
Baris berikut berstatus **RAGU** menurut audit [tak bisa diputus aturan sederhana;
bukan pelanggaran pola] — ditandai sesuai perintah operator, tidak dihapus:

- №3 — 어떻게 도울 수 있을지 알려줘. — RAGU [akhiran predikat tak terdeteksi pada '을지 알려줘']
- №6 — 신이시여, 내가 무슨 짓을 저지른 거지! — RAGU [imperatif/seruan — pola kalimat utuh tak bisa diputus]
- №13 — 내일이 월요일이라고 생각하면 앞이 캄캄해지는 것만 같아. — RAGU [akhiran predikat tak terdeteksi pada ' 것만 같아']
- №14 — 톰이 자기는 메리가 그렇게 할거라고 확신한다고 그랬었어. — RAGU [akhiran predikat tak terdeteksi pada '고 그랬었어']
- №18 — 너가 샤워 중이었어. — RAGU [akhiran predikat tak terdeteksi pada '워 중이었어']

Semua baris lain di file ini **TAAT** hukum pola-kalimat-dunia.md.
| 1 | 운전 중에 어떤 음악을 즐겨 들어? | unjeon junge eotteon eumageul jeulgyeo deureo? | `14149483` |
| 2 | 나는 당신 같은 인간들을 아주 잘 압니다. | naneun dangsin gateun ingandeureul aju jal apnida. | `14149482` |
| 3 | 어떻게 도울 수 있을지 알려줘. | eotteoke doul su isseulji alryeojwo. | `14149481` |
| 4 | 오늘 아침 교통 사고가 발생했습니다. | oneul achim gyotong sagoga balsaenghaetseupnida. | `14149480` |
| 5 | 그들은 그냥 자기들이 무얼 하는건지 이해를 못 하고 있다. | geudeureun geunyang jagideuri mueol haneungeonji ihaereul mot hago itda. | `14149479` |
| 6 | 신이시여, 내가 무슨 짓을 저지른 거지! | sinisiyeo, naega museun jiseul jeojireun geoji! | `14149478` |
| 7 | 하마라는 동물은 정말인지 어마어마하고 무시무시한데다가 아름답기까지 하지 않습니까? | hamaraneun dongmureun jeongmarinji eomaeomahago musimusihandedaga areumdapgikkaji haji ansseupnikka? | `14149477` |
| 8 | 도움이 필요하시면 전화주세요. | doumi piryohasimyeon jeonhwajuseyo. | `14149475` |
| 9 | 어떤 책을 읽고 싶습니까? | eotteon chaegeul ikgo sipseupnikka? | `14140971` |
| 10 | 가능하면 지금 집에 가고 싶어요. | ganeunghamyeon jigeum jibe gago sipeoyo. | `14110587` |
| 11 | 이제 쉬셔야 해요. | ije swisyeoya haeyo. | `14110586` |
| 12 | 우리 함께 상상의 나래를 펼쳐 볼까요? | uri hamkke sangsangui naraereul pyeolchyeo bolkkayo? | `14110585` |
| 13 | 내일이 월요일이라고 생각하면 앞이 캄캄해지는 것만 같아. | naeiri woryoirirago saenggakhamyeon api kamkamhaejineun geotman gata. | `14110584` |
| 14 | 톰이 자기는 메리가 그렇게 할거라고 확신한다고 그랬었어. | tomi jagineun meriga geureoke halgeorago hwaksinhandago geuraesseosseo. | `14106411` |
| 15 | 피곤할 때는 욕조만 한 게 없다. | pigonhal ttaeneun yokjoman han ge eopda. | `14106410` |
| 16 | 길에 개가 한 마리 누워 있어요. | gire gaega han mari nuwo isseoyo. | `14106409` |
| 17 | 길에 개가 누워있어요. | gire gaega nuwoisseoyo. | `14106408` |
| 18 | 너가 샤워 중이었어. | neoga syawo jungieosseo. | `14106407` |
| 19 | 살면서 먹어본 것 중에 제일 이상한 게 뭐였어? | salmyeonseo meogeobon geot junge jeil isanghan ge mwoyeosseo? | `14106406` |
| 20 | 사포는 유명한 레즈보스의 시인이었다. | saponeun yumyeonghan rejeuboseuui siinieotda. | `14106404` |
| 21 | 네가 지난주에 보스턴에 있었어야 하는데. | nega jinanjue boseuteone isseosseoya haneunde. | `14106403` |
| 22 | 네 노트 좀 잠깐 빌릴 수 있을까? | ne noteu jom jamkkan bilril su isseulkka? | `14106402` |
| 23 | 그는 제안을 받아들이고 싶었다. | geuneun jeaneul badadeurigo sipeotda. | `14106401` |
| 24 | 보스턴에서 머무르시는 동안 즐거운 시간 보내시기 바랍니다. | boseuteoneseo meomureusineun dongan jeulgeoun sigan bonaesigi barapnida. | `14106400` |
| 25 | 안타깝게도 전화기는 고장나 있었다. | antakkapgedo jeonhwagineun gojangna isseotda. | `14106375` |
| 26 | 톰은 친구들에게 자신은 절대 고기를 먹지 않는다고 말했다. | tomeun chingudeurege jasineun jeoldae gogireul meokji anneundago malhaetda. | `14106370` |
| 27 | 그의 연설은 상황에 적절했다. | geuui yeonseoreun sanghwange jeokjeolhaetda. | `14104411` |
| 28 | 저는 유대인입니다. | jeoneun yudaeinipnida. | `14104327` |
| 29 | 그녀는 그와 함께 산책하는 것을 즐겼다. | geunyeoneun geuwa hamkke sanchaekhaneun geoseul jeulgyeotda. | `14103828` |
| 30 | 왕비가 왕 곁에 서 있었다. | wangbiga wang gyeote seo isseotda. | `14103243` |
| 31 | 타마젝은 조상들의 언어이다. | tamajegeun josangdeurui eoneoida. | `14094489` |
| 32 | 이거 책이에요. | igeo chaegieyo. | `14083646` |
| 33 | 너는 사과를 좋아합니다. | neoneun sagwareul joahapnida. | `14083617` |
| 34 | 이 책 전에 읽었어? | i chaek jeone ilgeosseo? | `14083553` |
| 35 | 이 책을 안 살 거예요. | i chaegeul an sal geoyeyo. | `14057514` |
| 36 | 재벌적인 뉴스회사들은 대부분 자본주의에 문제점을 무시했다. | jaebeoljeogin nyuseuhoesadeureun daebubun jabonjuuie munjejeomeul musihaetda. | `14040202` |
| 37 | 한류가 지금 온 세상을 횝쓸고 있씁니다. | hanryuga jigeum on sesangeul hoepsseulgo itsseupnida. | `14040199` |
| 38 | 교육에 반응성은 그들이 다양한 상황에서 신청 할수있게 만들어졌다. | gyoyuge baneungseongeun geudeuri dayanghan sanghwangeseo sincheong halsuitge mandeureojyeotda. | `14040194` |
| 39 | 우리는 매년 올리브 오일을 산다. | urineun maenyeon olribeu oireul sanda. | `14040190` |
| 40 | 국립해방군은 독립을 위해 싸우고있다. | gukriphaebangguneun dokribeul wihae ssaugoitda. | `14040189` |
| 41 | 톰이 메리에게 그걸 할거라고 말했던 걸 알았엇지? | tomi meriege geugeol halgeorago malhaetdeon geol arasseotji? | `14039158` |
| 42 | 나는 물을 마신다. | — | 1·나 150·물 92·마시다 |
| 43 | 어머니가 물을 준다. | — | 42·어머니 150·물 128·주다 |
| 44 | 개가 물고기를 먹는다. | — | 47·개 45·물고기 93·먹다 |
| 45 | 나는 해를 본다. | — | 1·나 147·해 101·보다 |
| 46 | 해는 빨갛다. | — | 147·해 172·빨갛다 |
| 47 | 밤은 검다. | — | 177·밤 176·검다 |
| 48 | 누가 옵니까? | — | 11·누구 122·오다 |
| 49 | 그는 알아요. | — | 3·그 103·알다 |
| 50 | 물이 가깝다. | — | 150·물 197·가깝다 |
| 51 | 이빨은 하얗다. | — | 77·이빨 175·하얗다 |
| 52 | 나는 밥을 먹는다. | naneun babeul meokneunda. | Kurasi Sumber Lain [Saya makan nasi.] |
| 53 | 우리 집은 여기 있다. | uri jibeun yeogi itda. | Kurasi Sumber Lain [Rumah saya di sini.] |
| 54 | 나는 물 먹는다 | naneun mul meokneunda | contoh pola turunan mesin [dari 01] |  |
| 55 | 나는 밥 먹는다 | naneun bap meokneunda | contoh pola turunan mesin [dari 01] |  |
| 56 | 나는 물 본다 | naneun mul bonda | contoh pola turunan mesin [dari 01] |  |
| 57 | 나는 밥 본다 | naneun bap bonda | contoh pola turunan mesin [dari 01] |  |
| 58 | 나는 물 만든다 | naneun mul mandeunda | contoh pola turunan mesin [dari 01] |  |
| 59 | 나는 밥 만든다 | naneun bap mandeunda | contoh pola turunan mesin [dari 01] |  |
| 60 | 나는 물 준다 | naneun mul junda | contoh pola turunan mesin [dari 01] |  |
| 61 | 나는 밥 준다 | naneun bap junda | contoh pola turunan mesin [dari 01] |  |
| 62 | 나는 물 든다 | naneun mul deunda | contoh pola turunan mesin [dari 01] |  |
| 63 | 나는 밥 든다 | naneun bap deunda | contoh pola turunan mesin [dari 01] |  |
| 64 | 실례합니다, 화장실이 어디에요? | silryehapnida ,  hwajangsiri  eodieyo ? | `13557034` |
| 65 | 바나나파이를 먹어 본 적이 있습니까? | bananapaireul  meogeo  bon  jeogi  itseupnikka ? | `13593963` |
| 66 | 그분은 “외롭다면 하나님을 당신의 생활에 모셔오라. 왜냐하면 그분은 당신의 충실한 동무이기 때문이다.”라고 말하였다. | geubuneun   “oeropdamyeon  hananimeul  dangsinui  saenghware  mosyeoora .  waenyahamyeon  geubuneun  dangsinui  chungsilhan  dongmuigi  ttaemunida . ”rago  malhayeotda . | `13814372` |
| 67 | 네, 괜찮아요. | ne ,  gwaenchanayo . | `13948191` |
| 68 | 한국에 가고 싶어요. | hanguge  gago  sipeoyo . | `1003651` |
| 69 | 이 자전거는 누구 것이지? | i  jajeongeoneun  nugu  geosiji ? | `1007995` |
| 70 | 이 우산은 누구 것이지? | i  usaneun  nugu  geosiji ? | `1007996` |
| 71 | 제 이름은 잭입니다. | je  ireumeun  jaegipnida . | `1009264` |
| 72 | 나는 너야. | naneun  neoya . | `10121661` |
| 73 | 당연하지. | dangyeonhaji . | `1013369` |
| 74 | 죄송합니다 | joesonghapnida | `10378764` |
| 75 | 어디가 아프십니까? | eodiga  apeusipnikka ? | `1051974` |
| 76 | 네. | ne . | `1054233` |
| 77 | 존 레논은 1940년에 태어났습니다. | jon  renoneun   1 9 4 0nyeone  taeeonatseupnida . | `10576518` |
| 78 | 나는 그녀를 안아주었다. | naneun  geunyeoreul  anajueotda . | `10576555` |
| 79 | 톰이 나를 실망시켰다. | tomi  nareul  silmangsikyeotda . | `10576607` |
| 80 | 그건 비밀이에요. | geugeon  bimirieyo . | `10585624` |
| 81 | 우리는 안다. | urineun  anda . | `10585668` |
| 82 | 누구야? | nuguya ? | `10587551` |
| 83 | 잠깐만요. | jamkkanmanyo . | `10603219` |
| 84 | 누가 그를 그렸습니까? | nuga  geureul  geuryeotseupnikka ? | `10603260` |
| 85 | 마음에 들어? | maeume  deureo ? | `10607013` |
| 86 | 이게 사랑인가요? | ige  sarangingayo ? | `10617669` |
| 87 | 너 좋아해? | neo  joahae ? | `10617670` |
| 88 | 안녕! 잘 지내? | annyeong !  jal  jinae ? | `10622037` |
| 89 | 잘 자요. | jal  jayo . | `10622379` |
| 90 | 안녕하세요? | annyeonghaseyo ? | `10663803` |
| 91 | 안녕히 가세요. | annyeonghi  gaseyo . | `10664881` |
| 92 | 계산서를 주세요. | gyesanseoreul  juseyo . | `1067312` |
| 93 | 그녀는 그것을 벗었다. | geunyeoneun  geugeoseul  beoseotda . | `10760058` |
| 94 | 아버지는 2년 전에 돌아가셨다. | abeojineun   2nyeon  jeone  doragasyeotda . | `10761549` |
| 95 | 나는 당신의 반과학 빈곤을 충분히 겪었습니다. | naneun  dangsinui  bangwahak  bingoneul  chungbunhi  gyeokkeotseupnida . | `10789624` |
| 96 | 베이징은 중국의 수도입니다. | beijingeun  junggugui  sudoipnida . | `10842098` |
| 97 | 어디에 가요? | eodie  gayo ? | `1084668` |
| 98 | 왕은 성에 삽니다. | wangeun  seonge  sapnida . | `10854507` |
| 99 | 이미 이사했습니다. 이제 자신은 혼자 살고 있습니다. | imi  isahaetseupnida .  ije  jasineun  honja  salgo  itseupnida . | `11060899` |
| 100 | 기름값이 올랐다. | gireumgapsi  olratda . | `11104584` |
| 101 | 그 남자를 전에 본 적이 있어? | geu  namjareul  jeone  bon  jeogi  isseo ? | `11104613` |
| 102 | 위를 보세요. | wireul  boseyo . | `11104700` |
| 103 | 위를 봐. | wireul  bwa . | `11104701` |
| 104 | 그는 달렸다. | geuneun  dalryeotda . | `11104716` |
| 105 | 그녀는 죽었다. | geunyeoneun  jugeotda . | `11104727` |
| 106 | 농담 아니에요? | nongdam  anieyo ? | `11104734` |
| 107 | 여기 뭔가가 잘못됐다. | yeogi  mwongaga  jalmotdwaetda . | `11104902` |
| 108 | 나는 수박맛이 좋다. | naneun  subakmasi  jota . | `11104911` |
| 109 | 여러분이 좋아하는 해리포터 책은 무엇인가요? | yeoreobuni  joahaneun  haeripoteo  chaegeun  mueosingayo ? | `11105101` |
| 110 | 너는 무슨 해리포터 책을 좋아해? | neoneun  museun  haeripoteo  chaegeul  joahae ? | `11105102` |
| 111 | 톰은 소리지르기 시작했다. | tomeun  sorijireugi  sijakhaetda . | `11105121` |
| 112 | 역이 꽤 멀다. | yeogi  kkwae  meolda . | `11105126` |
| 113 | 너는 수박을 샀니? | neoneun  subageul  satni ? | `11105136` |
| 114 | 당신은 수박을 샀습니까? | dangsineun  subageul  satseupnikka ? | `11105137` |
| 115 | 농담이야. | nongdamiya . | `11105196` |
| 116 | 어제는 일요일이었다. | eojeneun  iryoirieotda . | `11105205` |
| 117 | 이 연필 누구 거야? | i  yeonpil  nugu  geoya ? | `11105228` |
| 118 | 좋은 아침이에요, 여러분. | joeun  achimieyo ,  yeoreobun . | `11105249` |
| 119 | 여러분 안녕하세요. | yeoreobun  annyeonghaseyo . | `11105250` |
| 120 | 우리가 졌다. | uriga  jyeotda . | `11105288` |
| 121 | 그가 거리를 건너는 것을 보았다. | geuga  georireul  geonneoneun  geoseul  boatda . | `11105312` |
| 122 | 씹기가 힘들다. | ssipgiga  himdeulda . | `11105330` |
| 123 | 무언가를 씹는 데 어려움이 있다. | mueongareul  ssipneun  de  eoryeoumi  itda . | `11105331` |
| 124 | 당신이 가장 좋아하는 작가는 누구입니까? | dangsini  gajang  joahaneun  jakganeun  nuguipnikka ? | `11105340` |
| 125 | 네가 가장 좋아하는 작가는 누구야? | nega  gajang  joahaneun  jakganeun  nuguya ? | `11105341` |
| 126 | 나는 무성영화가 싫다. | naneun  museongyeonghwaga  silta . | `11105369` |
| 127 | 비가 내리면 집에 있을 것이다. | biga  naerimyeon  jibe  isseul  geosida . | `11105386` |
| 128 | 그게 사실이야? | geuge  sasiriya ? | `11105397` |
| 129 | 그는 3시간 내에 돌아올 것이다. | geuneun   3sigan  naee  doraol  geosida . | `11105400` |
| 130 | 나는 죽는 게 두렵다. | naneun  jukneun  ge  duryeopda . | `11105402` |
| 131 | 인터넷 연결이 끊겼다. | inteonet  yeongyeori  kkeunkyeotda . | `11105405` |
| 132 | 이해했습니다. | ihaehaetseupnida . | `11105440` |
| 133 | 알 것 같습니다. | al  geot  gatseupnida . | `11105441` |
| 134 | 나는 사람이다. | naneun  saramida . | `11105447` |
| 135 | 나는 남자다. | naneun  namjada . | `11105448` |
| 136 | 와! 이게 얼마 만이야. | wa !  ige  eolma  maniya . | `11105458` |
| 137 | 와! 오랜만이다. | wa !  oraenmanida . | `11105459` |
| 138 | 누가 기타를 연주하고 있습니까? | nuga  gitareul  yeonjuhago  itseupnikka ? | `11105474` |
| 139 | 인생은 체스 한 판과도 같다. | insaengeun  cheseu  han  pangwado  gatda . | `11105502` |
| 140 | 이 집은 내 것이지 네 것이 아니다. | i  jibeun  nae  geosiji  ne  geosi  anida . | `11105508` |
| 141 | 이거 지긋지긋하다. | igeo  jigeutjigeuthada . | `11105515` |
| 142 | 재미없는 부분은 건너뜁시다. | jaemieopneun  bubuneun  geonneottwipsida . | `11105524` |
| 143 | 그들은 발톱을 칠했다. | geudeureun  baltobeul  chilhaetda . | `11105526` |
| 144 | 톰은 예의가 바르다. | tomeun  yeuiga  bareuda . | `11105527` |
| 145 | 자식이 있으신가요? | jasigi  isseusingayo ? | `11105569` |
| 146 | 여기서 일하시는 이유가 뭔가요? | yeogiseo  ilhasineun  iyuga  mwongayo ? | `11105576` |
| 147 | 당신은 금연해야 한다. | dangsineun  geumyeonhaeya  handa . | `11105578` |
| 148 | 당신은 담배를 끊어야 한다. | dangsineun  dambaereul  kkeuneoya  handa . | `11105579` |
| 149 | 방 안에 남는 게 거의 없었다. | bang  ane  namneun  ge  geoui  eopseotda . | `11105584` |
| 150 | 나는 네 이름이 마음에 들지 않는다. | naneun  ne  ireumi  maeume  deulji  anneunda . | `11105586` |
| 151 | 저는 당신 이름이 싫어요. | jeoneun  dangsin  ireumi  sireoyo . | `11105587` |
| 152 | 말도 안 된다. | maldo  an  doenda . | `11105593` |
| 153 | 제 이름 기억하십니까? | je  ireum  gieokhasipnikka ? | `11105604` |
| 154 | 내 이름 기억해? | nae  ireum  gieokhae ? | `11105605` |
| 155 | 자리에 앉아 주시기 바랍니다. | jarie  anja  jusigi  barapnida . | `11105656` |
| 156 | 앉아 계세요. | anja  gyeseyo . | `11105657` |
| 157 | 그는 곧 올 것이다. | geuneun  got  ol  geosida . | `11105679` |
| 158 | 그는 금방 올 것이다. | geuneun  geumbang  ol  geosida . | `11105680` |
| 159 | 뭐하고 있어? | mwohago  isseo ? | `11105696` |
| 160 | 나는 텔레비전을 보지 않는다. | naneun  telrebijeoneul  boji  anneunda . | `11105720` |
| 161 | 그는 교회에 거의 가지 않는다. | geuneun  gyohoee  geoui  gaji  anneunda . | `11105722` |
| 162 | 제가 틀렸다는 것을 인정하겠습니다. | jega  teulryeotdaneun  geoseul  injeonghagetseupnida . | `11105861` |
| 163 | 고양이는 목숨이 아홉 개다. | goyangineun  moksumi  ahop  gaeda . | `11105884` |
| 164 | 고양이는 아홉 개의 목숨을 지니고 있다. | goyangineun  ahop  gaeui  moksumeul  jinigo  itda . | `11105886` |
| 165 | 겨울은 내가 제일 좋아하는 계절이다. | gyeoureun  naega  jeil  joahaneun  gyejeorida . | `11105932` |
| 166 | 체크아웃하고 싶습니다. | chekeuauthago  sipseupnida . | `11105935` |
| 167 | 나는 조금 혼란스럽다. | naneun  jogeum  honranseureopda . | `11105937` |
| 168 | 좀 헷갈리네요. | jom  hetgalrineyo . | `11105938` |
| 169 | 나는 톰을 만나러 가야 한다. | naneun  tomeul  mannareo  gaya  handa . | `11105952` |
| 170 | 톰은 물이 필요하다. | tomeun  muri  piryohada . | `11105963` |
| 171 | 얼마나 머무실 건가요? | eolmana  meomusil  geongayo ? | `11105971` |
| 172 | 나는 누구인가? | naneun  nuguinga ? | `11105975` |
| 173 | 물이 따뜻하다. | muri  ttatteuthada . | `11105978` |
| 174 | 나는 바닐라 아이스크림을 정말 좋아한다. | naneun  banilra  aiseukeurimeul  jeongmal  joahanda . | `11105979` |
| 175 | 네 입술이 파래. | ne  ipsuri  parae . | `11105984` |
| 176 | 당신의 입술이 파랗습니다. | dangsinui  ipsuri  parasseupnida . | `11105985` |
| 177 | 네 말이 맞다. | ne  mari  matda . | `11105997` |
| 178 | 당신 말이 맞아요. | dangsin  mari  majayo . | `11105998` |
| 179 | 당신의 생일은 언제인가요? | dangsinui  saengireun  eonjeingayo ? | `11106003` |
| 180 | 네 생일은 언제야? | ne  saengireun  eonjeya ? | `11106004` |
| 181 | 무섭지 않아? | museopji  ana ? | `11106013` |
| 182 | 안 무서워? | an  museowo ? | `11106014` |
| 183 | 두렵지 않아? | duryeopji  ana ? | `11106015` |
| 184 | 페이스북 계정 있으신가요? | peiseubuk  gyejeong  isseusingayo ? | `11106045` |
| 185 | 그를 깨우지 마. | geureul  kkaeuji  ma . | `11106046` |
| 186 | 그들은 신께 감사했다. | geudeureun  sinkke  gamsahaetda . | `11106117` |
| 187 | 여기 나 혼자에요? | yeogi  na  honjaeyo ? | `11106118` |
| 188 | 병원으로 갑시다. | byeongwoneuro  gapsida . | `11106130` |
| 189 | 병원에 가자. | byeongwone  gaja . | `11106131` |
| 190 | 그 개한테 가까이 가지 마. | geu  gaehante  gakkai  gaji  ma . | `11106159` |
| 191 | 나는 네가 틀렸다고 생각한다. | naneun  nega  teulryeotdago  saenggakhanda . | `11106166` |
| 192 | 나는 네가 잘못했다고 생각한다. | naneun  nega  jalmothaetdago  saenggakhanda . | `11106168` |
| 193 | 우리 어머니는 남자 형제가 넷이다. | uri  eomeonineun  namja  hyeongjega  nesida . | `11106173` |
| 194 | 너에게 키스하고 싶다. | neoege  kiseuhago  sipda . | `11106177` |
| 195 | 당신에게 키스할래요. | dangsinege  kiseuhalraeyo . | `11106179` |
| 196 | 그녀는 개 한마리와 고양이 여섯 마리를 키운다. | geunyeoneun  gae  hanmariwa  goyangi  yeoseot  marireul  kiunda . | `11106219` |
| 197 | 만 엔만 빌려주시겠습니까? | man  enman  bilryeojusigetseupnikka ? | `11106224` |
| 198 | 무슨 일인지 알고 계신가요? | museun  irinji  algo  gyesingayo ? | `11106234` |
| 199 | 저 사람은 누구인가? | jeo  sarameun  nuguinga ? | `11106259` |
| 200 | 저 사람 누구죠? | jeo  saram  nugujyo ? | `11106260` |
| 201 | 누가 먼저 대답할 지 보겠다. | nuga  meonjeo  daedaphal  ji  bogetda . | `11106373` |
| 202 | 그녀에게는 자식이 열 명 있다. | geunyeoegeneun  jasigi  yeol  myeong  itda . | `11106403` |
| 203 | 공은 둥글다. | gongeun  dunggeulda . | `11106404` |
| 204 | 그는 어디로 갔는가? | geuneun  eodiro  gatneunga ? | `11106443` |
| 205 | 나는 편지를 쓰고 있다. | naneun  pyeonjireul  sseugo  itda . | `11106467` |
| 206 | 이빨 하나가 아프다. | ippal  hanaga  apeuda . | `11106475` |
| 207 | 내가 쏜다. | naega  ssonda . | `11106479` |
| 208 | 손을 들어 보세요. | soneul  deureo  boseyo . | `11106489` |
| 209 | 확신하고 계신가요? | hwaksinhago  gyesingayo ? | `11106503` |
| 210 | 진심이에요? | jinsimieyo ? | `11106504` |
| 211 | 라이터 있어? | raiteo  isseo ? | `11106505` |
| 212 | 라이터 있으세요? | raiteo  isseuseyo ? | `11106506` |
| 213 | 너는 네 의무를 다해야 한다. | neoneun  ne  uimureul  dahaeya  handa . | `11106510` |
| 214 | 아무도 나를 도와주지 않았다. | amudo  nareul  dowajuji  anatda . | `11106511` |
| 215 | 나 너무 뚱뚱해. | na  neomu  ttungttunghae . | `11106519` |
| 216 | 그들은 채식주의자이다. | geudeureun  chaesikjuuijaida . | `11106528` |
| 217 | 마실 게 있었으면 좋겠다. | masil  ge  isseosseumyeon  joketda . | `11106569` |
| 218 | 돌아가지 않겠다. | doragaji  anketda . | `11106645` |
| 219 | 나는 케이크 세 조각을 먹었다. | naneun  keikeu  se  jogageul  meogeotda . | `11106679` |
| 220 | 모기가 날 물었다. | mogiga  nal  mureotda . | `11106682` |
| 221 | 집이 비어 있다. | jibi  bieo  itda . | `11106684` |
| 222 | 나는 이 말을 이해할 수가 없다. | naneun  i  mareul  ihaehal  suga  eopda . | `11106694` |
| 223 | 1000엔으로 충분한가요? | 1000 eneuro  chungbunhangayo ? | `11106713` |
| 224 | 우리는 아침식사로 팬케이크를 만들었다. | urineun  achimsiksaro  paenkeikeureul  mandeureotda . | `11106715` |
| 225 | 톰은 나를 미워한다. | tomeun  nareul  miwohanda . | `11106726` |
| 226 | 톰은 나를 싫어한다. | tomeun  nareul  sireohanda . | `11106727` |
| 227 | 지금 떠나야 한다. | jigeum  tteonaya  handa . | `11106730` |
| 228 | 나는 아름답다. | naneun  areumdapda . | `11106731` |
| 229 | 내 취미는 오래된 동전을 수집하는 것이다. | nae  chwimineun  oraedoen  dongjeoneul  sujiphaneun  geosida . | `11106742` |
| 230 | 우리는 전화로 대화했다. | urineun  jeonhwaro  daehwahaetda . | `11106748` |
| 231 | 톰은 지금 소설을 쓰고 있다. | tomeun  jigeum  soseoreul  sseugo  itda . | `11106763` |
| 232 | 톰, 네 도움이 필요해. | tom ,  ne  doumi  piryohae . | `11106768` |
| 233 | 톰, 도와줘. | tom ,  dowajwo . | `11106769` |
| 234 | 톰은 낯을 정말 많이 가린다. | tomeun  nacheul  jeongmal  mani  garinda . | `11106774` |
| 235 | 둘 다 너무 귀엽다. | dul  da  neomu  gwiyeopda . | `11106775` |
| 236 | 톰은 멍청하다. | tomeun  meongcheonghada . | `11106783` |
| 237 | 라즈베리는 너무 비싸다. | rajeuberineun  neomu  bissada . | `11106848` |
| 238 | 그는 항상 널 지켜봤어. 널 좋아하는 게 분명해. | geuneun  hangsang  neol  jikyeobwasseo .  neol  joahaneun  ge  bunmyeonghae . | `11106928` |
| 239 | 이것은 네 와인이야. | igeoseun  ne  wainiya . | `11106936` |
| 240 | 그는 웃었다. | geuneun  useotda . | `11106951` |
| 241 | 신이시여 감사합니다. | sinisiyeo  gamsahapnida . | `11106956` |
| 242 | 그는 뛰어간다. | geuneun  ttwieoganda . | `11106960` |
| 243 | 이 영화는 소설을 원작으로 삼았다. | i  yeonghwaneun  soseoreul  wonjageuro  samatda . | `11107523` |
| 244 | 이 영화의 원작은 소설이다. | i  yeonghwaui  wonjageun  soseorida . | `11107524` |
| 245 | 이 책상은 톰에게 너무 작다. | i  chaeksangeun  tomege  neomu  jakda . | `11107541` |
| 246 | 톰은 메리 앞에 섰다. | tomeun  meri  ape  seotda . | `11107543` |
| 247 | 다음 콘서트는 10월에 치러질 예정이다. | daeum  konseoteuneun   1 0wore  chireojil  yejeongida . | `11107608` |
| 248 | 이 프로그램은 DOS 모드에서 실행할 수 없습니다. | i  peurogeuraemeun   D O S  modeueseo  silhaenghal  su  eopseupnida . | `11110275` |
| 249 | 톰은 동물원에서 사자를 봤다. | tomeun  dongmurwoneseo  sajareul  bwatda . | `11110787` |
| 250 | 이건 양이야 염소야? | igeon  yangiya  yeomsoya ? | `11115061` |
| 251 | 여기 정말 더워졌다. | yeogi  jeongmal  deowojyeotda . | `11115067` |
| 252 | 하느님 감사합니다. | haneunim  gamsahapnida . | `11469909` |
| 253 | 죽었나? | jugeotna ? | `11597100` |
| 254 | 죽었어? | jugeosseo ? | `11597101` |
| 255 | 밀가루가 더 필요해. | milgaruga  deo  piryohae . | `11597115` |
| 256 | 우리는 밀가루가 더 필요하다. | urineun  milgaruga  deo  piryohada . | `11597116` |
| 257 | 빵은 밀가루로 만든다. | ppangeun  milgaruro  mandeunda . | `11597118` |
| 258 | 우리는 미국에서 밀가루를 수입한다. | urineun migugeseo milgarureul suiphanda. | `11597120` |
| 259 | 우리는 밀가루를 미국에서 수입한다. | urineun milgarureul migugeseo suiphanda. | `11597121` |
| 260 | 밀을 갈아 가루를 낸다. | mireul gara garureul naenda. | `11597122` |
| 261 | 밀을 갈아 밀가루로 만든다. | mireul gara milgaruro mandeunda. | `11597123` |
| 262 | 밀가루는 밀로 만든다. | milgaruneun milro mandeunda. | `11597124` |
| 263 | 밀가루와 계란 두 알을 섞으세요. | milgaruwa gyeran du areul seokkeuseyo. | `11597127` |
| 264 | 원숭이는 나무를 탄다. | wonsungineun namureul tanda. | `11597129` |
| 265 | 원숭이는 나무에 오른다. | wonsungineun namue oreunda. | `11597130` |
| 266 | 원숭이는 나무를 오른다. | wonsungineun namureul oreunda. | `11597131` |
| 267 | 원숭이는 바나나를 좋아한다. | wonsungineun bananareul joahanda. | `11597137` |
| 268 | 납은 쉽게 구부러진다. | nabeun swipge gubureojinda. | `11597153` |
| 269 | 나는 달린다. | naneun dalrinda. | `11597195` |
| 270 | 무릎을 구부리세요. | mureupeul guburiseyo. | `11597234` |
| 271 | 슈퍼맨은 철을 구부릴 수 있다. | syupeomaeneun cheoreul guburil su itda. | `11597235` |
| 272 | 너를 들을 수 있지만, 볼 수 없어요. | neoreul deureul su itjiman, bol su eopseoyo. | `1199111` |
| 273 | 물 좀 주세요. | mul jom juseyo. | `12212821` |
| 274 | 예 혹은 아니오? | ye hogeun anio? | `12213847` |
| 275 | 잘 지내요. | jal jinaeyo. | `12214334` |
| 276 | 톰은 나의 친구다. | tomeun naui chingu da. | `12215341` |
| 277 | 너가 모두는 이것을 읽어야 해요. | neoga moduneun igeoseul ilgeoya haeyo. | `1226967` |
| 278 | 가장 좋아하는 음식이 무엇입니까? | gajang joahaneun eumsigi mueosipnikka? | `12373707` |
| 279 | 포기하겠습니다. | pogihagetseupnida. | `12401416` |
| 280 | 무슨 일이야? | museun iriya? | `1240298` |
| 281 | 짐은 콘서트 앞에서 리사를 여성화하고 있습니다. | jimeun konseoteu apeseo risareul yeoseonghwahago itseupnida. | `12645445` |
| 282 | 알래스카에 살아요. | alraeseukae sarayo. | `12835316` |
| 283 | 왜 타토에바에는 톰하고 마리아가 이렇게 많을까? | wae ta toebaeneun tomhago mariaga ireoke maneulkka? | `13005483` |
| 284 | 누구세요? | nugu seyo? | `13114260` |
| 285 | 누구이십니까? | nuguisipnikka? | `13114261` |
| 286 | 누구예요? | nugu yeyo? | `13114262` |
| 287 | 그는 길을 건너갔습니다. | geuneun gireul geonneogatseupnida. | `13115734` |
| 288 | 그는 길을 건넜습니다. | geuneun gireul geonneotseupnida. | `13115735` |
| 289 | 처음 뵙겠습니다. | cheoeum boepgetseupnida. | `13117524` |
| 290 | 오래간만입니다. | oraeganmanipnida. | `13117700` |
| 291 | 오랜만이에요. | oraenmanieyo. | `13117704` |
| 292 | 나는 내가 어릴 때 수영을 잘할 수 있었다. | naneun naega eoril ttae suyeongeul jal hal su isseotda. | `13118508` |
| 293 | 알겠습니다. | algetseupnida. | `13118988` |
| 294 | 자기소개를 하겠습니다. | jagi sogaereul hagetseupnida. | `13119331` |
| 295 | 저는 돈이 없습니다. | jeoneun doni eopseupnida. | `13121239` |
| 296 | 내가 돈이 없어요. | naega doni eopseoyo. | `13121241` |
| 297 | 돈이 없습니다. | doni eopseupnida. | `13121243` |
| 298 | 돈이 없어요. | doni eopseoyo. | `13121244` |
| 299 | 이것은 누구 것입니까? | igeoseun nugu geosipnikka? | `13130025` |
| 300 | 이건 누구 거예요? | igeon nugu geo yeyo? | `13130031` |
