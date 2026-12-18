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
| 301 | 월요일, 화요일, 수요일, 목요일, 금요일, 토요일, 일요일. | woryoil ,  hwayoil ,  suyoil ,  mogyoil ,  geumyoil ,  toyoil ,  iryoil . | `13658265` |
| 302 | 그는 왔어! | geuneun  wasseo ! | `1054278` |
| 303 | 상관없어. | sanggwan eopseo . | `10572252` |
| 304 | 쉬어. | swieo . | `10573840` |
| 305 | 거짓. | geojit . | `10585423` |
| 306 | 만세! | manse ! | `10585438` |
| 307 | 응. | eung . | `10622072` |
| 308 | 하이! | hai ! | `10622085` |
| 309 | 빠이! | ppai ! | `10622091` |
| 310 | 아니. | ani . | `10622097` |
| 311 | 오케이. | okei . | `10622098` |
| 312 | 오키. | oki . | `10622099` |
| 313 | 아니! | ani ! | `10622146` |
| 314 | 잘 자요! | jal  jayo ! | `10622389` |
| 315 | 안녕하세요세계 | annyeonghaseyo segye | `1078300` |
| 316 | 나 내일 집에 없어. | na  naeil  jibe  eopseo . | `10788984` |
| 317 | 내가 낼게. | naega  naelge . | `11072596` |
| 318 | 맞아. | maja . | `11074151` |
| 319 | "누구야?" "나다" | " nugu ya ? "   "nada " | `11104626` |
| 320 | 행복한 부활절 되세요! | haengbokhan  buhwaljeol  doeseyo ! | `11104686` |
| 321 | 부활절 잘 보내세요! | buhwaljeol  jal  bonaeseyo ! | `11104687` |
| 322 | 잠깐 있어 봐! | jamkkan  isseo  bwa ! | `11104705` |
| 323 | 잠깐만! | jamkkanman ! | `11104706` |
| 324 | 그것을 잡고 있어! | geugeoseul  japgo  isseo ! | `11104707` |
| 325 | 키스해줘. | kiseuhaejwo . | `11104712` |
| 326 | 뽀뽀해줘. | ppoppohaejwo . | `11104713` |
| 327 | 제발 그만해! | jebal  geuman hae ! | `11104790` |
| 328 | 네 손이 얼음처럼 차가워. | ne  soni  eoreumcheoreom  chagawo . | `11105187` |
| 329 | 이 소설 재미 없어. | i  soseol  jaemi  eopseo . | `11105313` |
| 330 | 허튼 소리. | heoteun  sori . | `11105594` |
| 331 | 손들어! | sondeureo ! | `11105645` |
| 332 | 잠깐만 기다려. | jamkkanman  gidaryeo . | `11106226` |
| 333 | 손 들어. | son  deureo . | `11106490` |
| 334 | 숙여! | sugyeo ! | `11106942` |
| 335 | 피자는 됐어. 배고프지 않아. | pijaneun  dwaesseo .  baegopeuji  ana . | `11107548` |
| 336 | 나 걔 알아. | na  gyae  ara . | `11153312` |
| 337 | 이거 갖고 싶어. | igeo  gatgo  sipeo . | `11161800` |
| 338 | 배고파. | baegopa . | `1122148` |
| 339 | 전화 좀 받아. | jeonhwa  jom  bada . | `11597182` |
| 340 | 공부 해! | gongbu  hae ! | `1169267` |
| 341 | 난 계란이 싫어. | nan  gyerani  sireo . | `1197805` |
| 342 | 난 그에게 동의하지 않아. | nan  geuege  donguihaji  ana . | `1197900` |
| 343 | 예. | ye . | `12213650` |
| 344 | 가고 싶어. | gago  sipeo . | `1225850` |
| 345 | 꺼져 버려! | kkeojyeo  beoryeo ! | `1257614` |
| 346 | 하나, 둘, 셋, 넷, 다섯. | hana ,  dul ,  set ,  net ,  daseot . | `12993391` |
| 347 | 말해봐 | malhaebwa | `13095560` |
| 348 | 예! | ye ! | `13111664` |
| 349 | 좋아요! | joayo ! | `13111665` |
| 350 | 어서 오세요! | eoseo  oseyo ! | `13117403` |
| 351 | 어서 오십시오! | eoseo  osipsio ! | `13117405` |
| 352 | 울지 마세요. | ulji  maseyo . | `13134895` |
| 353 | 소년은 돌을 던졌습니다. | sonyeoneun  doreul  deonjyeotseupnida . | `1313526` |
| 354 | 배고프다 | baegopeuda | `13135966` |
| 355 | 그 사람을 모릅니다. | geu  sarameul  moreupnida . | `13138435` |
| 356 | 그 사람을 몰라요. | geu  sarameul  molrayo . | `13138439` |
| 357 | 신을 믿습니까? | sineul  mitseupnikka ? | `13141782` |
| 358 | 신을 믿어요? | sineul  mideoyo ? | `13141783` |
| 359 | 하나님을 믿습니까? | hananimeul  mitseupnikka ? | `13141787` |
| 360 | 하나님을 믿어요? | hananimeul  mideoyo ? | `13141788` |
| 361 | 편지에 답장하는 것을 잊지 않도록. | pyeonjie  dapjanghaneun  geoseul  itji  antorok . | `13143773` |
| 362 | 톰을 왜 도와줘야 하는데? | tomeul  wae  dowajwoya  haneunde ? | `13146414` |
| 363 | 잠시만 기다려 주세요. | jamsiman  gidaryeo  juseyo . | `13146489` |
| 364 | 잠깐만 기다리세요. | jamkkanman  gidariseyo . | `13146490` |
| 365 | 잠깐만 기다리십시오. | jamkkanman  gidarisipsio . | `13146492` |
| 366 | 잠시만 기다려 주시겠습니까? | jamsiman  gidaryeo  jusigetseupnikka ? | `13146493` |
| 367 | 잠깐만요! | jamkkanmanyo ! | `13146499` |
| 368 | 톰이 가장 강해. | tomi  gajang  ganghae . | `13148481` |
| 369 | 당신의 차를 빌려주세요. | dangsinui  chareul  bilryeojuseyo . | `13148728` |
| 370 | 오전 9시부터 오후 6시까지 일해요. | ojeon   9sibuteo  ohu   6sikkaji  ilhaeyo . | `13149772` |
| 371 | 지루해요. | jiruhaeyo . | `13150915` |
| 372 | 지루해. | jiruhae . | `13150916` |
| 373 | 심심해요. | simsimhaeyo . | `13150917` |
| 374 | 심심해. | simsimhae . | `13150918` |
| 375 | 호주 출신이에요. | hoju  chulsinieyo . | `13151091` |
| 376 | 호주에서 왔습니다. | hojueseo  watseupnida . | `13151094` |
| 377 | 호주에서 왔어요. | hojueseo  wasseoyo . | `13151096` |
| 378 | 호주 출신입니다. | hoju  chulsinipnida . | `13151106` |
| 379 | 어디에서 오셨어요? | eodieseo  osyeosseoyo ? | `13151143` |
| 380 | 누가 그렇게 말했어? | nuga  geureoke  malhaesseo ? | `13151244` |
| 381 | 톰은 테니스를 못 친다. | tomeun  teniseureul  mot  chinda . | `13151251` |
| 382 | 얼마나 걸리나요? | eolmana  geolrinayo ? | `13152193` |
| 383 | 몇 시에 떠나요? | myeot  sie  tteonayo ? | `13152215` |
| 384 | 몇 시에 출발해요? | myeot  sie  chulbalhaeyo ? | `13152222` |
| 385 | 몇 시에 외출해요? | myeot  sie  oechulhaeyo ? | `13152254` |
| 386 | 오른쪽으로 돌아주세요. | oreunjjogeuro  dorajuseyo . | `13152294` |
| 387 | 이 거리가 좋아. | i  georiga  joa . | `13153599` |
| 388 | 그는 아직 여기 있어요. | geuneun  ajik  yeogi  isseoyo . | `13160104` |
| 389 | 확신해요. | hwaksinhaeyo . | `13160120` |
| 390 | 왜 여기 있어요? | wae  yeogi  isseoyo ? | `13162794` |
| 391 | 왜 여기 있어? | wae  yeogi  isseo ? | `13162795` |
| 392 | 들어와요. | deureowayo . | `13162840` |
| 393 | 앉으세요. | anjeuseyo . | `13162865` |
| 394 | 창문을 열어주세요. | changmuneul  yeoreojuseyo . | `13163022` |
| 395 | 문을 닫아! | muneul  dada ! | `13163030` |
| 396 | 문을 닫아요! | muneul  dadayo ! | `13163032` |
| 397 | 그는 모자를 샀다. | geuneun  mojareul  satda . | `13163043` |
| 398 | 그 사람은 모자를 샀습니다. | geu  sarameun  mojareul  satseupnida . | `13163066` |
| 399 | 기억이 안 나요. | gieogi  an  nayo . | `13164906` |
| 400 | 기억이 나지 않아요. | gieogi  naji  anayo . | `13164914` |
| 401 | 담배를 피우지 않아요. | dambaereul  piuji  anayo . | `13166578` |
| 402 | 저도 그래요. | jeodo  geuraeyo . | `13166601` |
| 403 | 나도 그래요. | nado  geuraeyo . | `13166606` |
| 404 | 나도 그래. | nado  geurae . | `13166608` |
| 405 | 저도 그렇습니다. | jeodo  geureosseupnida . | `13166610` |
| 406 | 손을 들어! | soneul  deureo ! | `13166862` |
| 407 | 두 손 들어! | du  son  deureo ! | `13166863` |
| 408 | 뒈져 버려! | dwejyeo  beoryeo ! | `13167253` |
| 409 | 용서해 주십시오. | yongseohae  jusipsio . | `13167409` |
| 410 | 잘 됐네요! | jal  dwaetneyo ! | `13167472` |
| 411 | 아뿔싸! | appulssa ! | `13168035` |
| 412 | 제미! | jemi ! | `13168062` |
| 413 | 기다릴께요. | gidarilkkeyo . | `13168103` |
| 414 | 배고파요. | baegopayo . | `13170200` |
| 415 | 배가 고픕니다. | baega  gopeupnida . | `13170202` |
| 416 | 배고픕니다. | baegopeupnida . | `13170215` |
| 417 | 목이 마릅니다. | mogi  mareupnida . | `13170237` |
| 418 | 목말라요. | mokmalrayo . | `13170239` |
| 419 | 목말라. | mokmalra . | `13170241` |
| 420 | 바빠요. | bappayo . | `13170260` |
| 421 | 바쁩니다. | bappeupnida . | `13170262` |
| 422 | 바빠. | bappa . | `13170264` |
| 423 | 세상에! | sesange ! | `13170761` |
| 424 | 맙소사! | mapsosa ! | `13170762` |
| 425 | 대만은 태국이 아닙니다. | daemaneun  taegugi  anipnida . | `13170815` |
| 426 | 대만은 태국이 아니에요. | daemaneun  taegugi  anieyo . | `13170816` |
| 427 | 대만은 태국이 아니야. | daemaneun  taegugi  aniya . | `13170817` |
| 428 | 피곤합니다. | pigonhapnida . | `13171791` |
| 429 | 피곤해. | pigonhae . | `13171794` |
| 430 | 저는 한국 사람입니다. | jeoneun  hanguk  saramipnida . | `13172058` |
| 431 | 직업이 뭐예요? | jigeobi  mwo yeyo ? | `13172398` |
| 432 | 직업이 뭐야? | jigeobi  mwo ya ? | `13172400` |
| 433 | 뭐 하고 있어요? | mwo  hago  isseoyo ? | `13172420` |
| 434 | 뭐 하고 있어? | mwo  hago  isseo ? | `13172422` |
| 435 | 무엇을 하십니까? | mueoseul  hasipnikka ? | `13172424` |
| 436 | 비가 옵니다. | biga  opnida . | `13172462` |
| 437 | 비가 온다. | biga  onda . | `13172463` |
| 438 | 비가 오고 있어요. | biga  ogo  isseoyo . | `13172492` |
| 439 | 비가 내리고 있습니다. | biga  naerigo  itseupnida . | `13172495` |
| 440 | 무슨 일이에요? | museun  irieyo ? | `13174332` |
| 441 | 이해합니다. | ihaehapnida . | `13174605` |
| 442 | 이해해요. | ihaehaeyo . | `13174606` |
| 443 | 이해한다. | ihaehanda . | `13174608` |
| 444 | 알아요. | arayo . | `13174613` |
| 445 | 알았어요. | arasseoyo . | `13174615` |
| 446 | 잘 지내세요? | jal  jinaeseyo ? | `13174755` |
| 447 | 어떻게 지내요? | eotteoke  jinaeyo ? | `13174756` |
| 448 | 어떻게 지내? | eotteoke  jinae ? | `13174757` |
| 449 | 어떻게 지내십니까? | eotteoke  jinaesipnikka ? | `13174758` |
| 450 | 잘 지내십니까? | jal  jinaesipnikka ? | `13174759` |
| 451 | 안녕하십니까? | annyeonghasipnikka ? | `13174764` |
| 452 | 안녕? | annyeong ? | `13174783` |
| 453 | 잘 자! | jal  ja ! | `13174788` |
| 454 | 잘 가요! | jal  gayo ! | `13174803` |
| 455 | 잘 가! | jal  ga ! | `13174804` |
| 456 | 안녕히 가십시오! | annyeonghi  gasipsio ! | `13174809` |
| 457 | 안녕히 계십시오! | annyeonghi  gyesipsio ! | `13174811` |
| 458 | 잘 있어! | jal  isseo ! | `13174812` |
| 459 | 제발 제 말 좀 믿어 주세요. | jebal  je  mal  jom  mideo  juseyo . | `13174880` |
| 460 | 죄송합니다! | joesonghapnida ! | `13174932` |
| 461 | 죄송해요! | joesonghaeyo ! | `13174933` |
| 462 | 미안해요! | mianhaeyo ! | `13174935` |
| 463 | 미안해! | mianhae ! | `13174936` |
| 464 | 저어... | jeoeo . . . | `13175031` |
| 465 | 저기요! | jeogiyo ! | `13175039` |
| 466 | 이봐요! | i bwayo ! | `13175047` |
| 467 | 여기요! | yeogiyo ! | `13175053` |
| 468 | 사과해야 해요. | sagwahaeya  haeyo . | `13177640` |
| 469 | 주차 금지! | jucha  geumji ! | `13177731` |
| 470 | 주차금지! | jucha geumji ! | `13177733` |
| 471 | 왜 울어? | wae  ureo ? | `13180008` |
| 472 | 왜 울고 있어? | wae  ulgo  isseo ? | `13180009` |
| 473 | 왜 웁니까? | wae  upnikka ? | `13180010` |
| 474 | 왜 울고 있습니까? | wae  ulgo  itseupnikka ? | `13180011` |
| 475 | 왜 울어요? | wae  ureoyo ? | `13180012` |
| 476 | 왜 울고 있어요? | wae  ulgo  isseoyo ? | `13180013` |
| 477 | 뭐 찾으세요? | mwo  chajeuseyo ? | `13183367` |
| 478 | 무엇을 찾고 계십니까? | mueoseul  chatgo  gyesipnikka ? | `13183374` |
| 479 | 무엇을 찾고 계신가요? | mueoseul  chatgo  gyesingayo ? | `13183378` |
| 480 | 뭐 찾고 있느냐? | mwo  chatgo  itneunya ? | `13183380` |
| 481 | 뭘 원해요? | mwol  wonhaeyo ? | `13185558` |
| 482 | 뭐 원해? | mwo  wonhae ? | `13185559` |
| 483 | 뭐 하니? | mwo  hani ? | `13185674` |
| 484 | 뭐하고 있어요? | mwo hago  isseoyo ? | `13185676` |
| 485 | 계산서 주세요. | gyesanseo  juseyo . | `13188071` |
| 486 | 계산서를 주십시오. | gyesanseoreul  jusipsio . | `13188081` |
| 487 | 버스 요금은 얼마입니까? | beoseu  yogeumeun  eolmaipnikka ? | `13188432` |
| 488 | 버스 요금은 얼마예요? | beoseu  yogeumeun  eolma yeyo ? | `13188436` |
| 489 | 버스 요금은 얼마인가요? | beoseu  yogeumeun  eolmaingayo ? | `13188439` |
| 490 | 천만에요. | cheonmaneyo . | `13188617` |
| 491 | 별말씀을요. | byeol malsseumeuryo . | `13188621` |
| 492 | 괜찮아요! | gwaenchanayo ! | `13189511` |
| 493 | 괜찮아! | gwaenchana ! | `13189515` |
| 494 | 괜찮습니다! | gwaenchansseupnida ! | `13189516` |
| 495 | 문제 없어요! | munje  eopseoyo ! | `13189523` |
| 496 | 문제 없습니다! | munje  eopseupnida ! | `13189524` |
| 497 | 한국 사람이에요. | hanguk  saramieyo . | `13189755` |
| 498 | 한국에서 태어났어요. | hangugeseo  taeeonasseoyo . | `13189759` |
| 499 | 한국에서 태어났습니다. | hangugeseo  taeeonatseupnida . | `13189760` |
| 500 | 천만의 말씀입니다. | cheonmanui  malsseumipnida . | `13189811` |
| 501 | 두통이 있어요. | dutongi  isseoyo . | `13192203` |
| 502 | 두통이 있습니다. | dutongi  itseupnida . | `13192205` |
| 503 | 머리가 아파. | meoriga  apa . | `13192210` |
| 504 | 두통이 있어. | dutongi  isseo . | `13192211` |
| 505 | 머리가 아픕니다. | meoriga  apeupnida . | `13192215` |
| 506 | 어디가 아프세요? | eodi ga  apeuseyo ? | `13192219` |
| 507 | 어디가 아파요? | eodi ga  apayo ? | `13192220` |
| 508 | 어디가 아파? | eodi ga  apa ? | `13192222` |
| 509 | 어디가 아픈가요? | eodi ga  apeungayo ? | `13192223` |
| 510 | 어디 아프니? | eodi  apeuni ? | `13192226` |
| 511 | 어디 아프냐? | eodi  apeunya ? | `13192227` |
| 512 | 도쿄는 일본의 수도입니다. | dokyoneun  ilbonui  sudoipnida . | `13192342` |
| 513 | 도쿄는 일본의 수도예요. | dokyoneun  ilbonui  sudo yeyo . | `13192354` |
| 514 | 도쿄는 일본의 수도다. | dokyoneun  ilbonui  sudo da . | `13192355` |
| 515 | 도쿄는 일본의 수도야. | dokyoneun  ilbonui  sudo ya . | `13192357` |
| 516 | 맛있게 드세요. | masitge  deuseyo . | `13192781` |
| 517 | 잘 먹어. | jal  meogeo . | `13192783` |
| 518 | 입 닥쳐! | ip  dakchyeo ! | `13192861` |
| 519 | 입 다물어! | ip  damureo ! | `13192864` |
| 520 | 무서워요. | museowoyo . | `13193955` |
| 521 | 무서워. | museowo . | `13193988` |
| 522 | 무섭습니다. | museopseupnida . | `13194094` |
| 523 | 사전을 가지고 있나요? | sajeoneul  gajigo  itnayo ? | `13194811` |
| 524 | 사전이 있나요? | sajeoni  itnayo ? | `13194812` |
| 525 | 톰은 신문을 읽고 있어요. | tomeun  sinmuneul  ikgo  isseoyo . | `13195160` |
| 526 | 톰은 신문을 읽고 있어. | tomeun  sinmuneul  ikgo  isseo . | `13195161` |
| 527 | 톰은 신문을 읽고 있습니다. | tomeun  sinmuneul  ikgo  itseupnida . | `13195162` |
| 528 | 맞습니다. | matseupnida . | `13195762` |
| 529 | 그렇습니다. | geureosseupnida . | `13196970` |
| 530 | 그래요. | geuraeyo . | `13196975` |
| 531 | 그래. | geurae . | `13196976` |
| 532 | 누구인가요? | nuguingayo ? | `13197321` |
| 533 | 누구니? | nugu ni ? | `13197333` |
| 534 | 누구입니까? | nuguipnikka ? | `13197341` |
| 535 | 성은 무엇입니까? | seongeun  mueosipnikka ? | `13198935` |
| 536 | 성이 뭐죠? | seongi  mwo jyo ? | `13198936` |
| 537 | 성은 뭐예요? | seongeun  mwo yeyo ? | `13198940` |
| 538 | 오늘 아침 TV에서 뉴스를 봤어요. | oneul  achim   T Veseo  nyuseureul  bwasseoyo . | `13202206` |
| 539 | 신경 안 써. | singyeong  an  sseo . | `13202264` |
| 540 | 상관 안 해. | sanggwan  an  hae . | `13202265` |
| 541 | 민주주의가 뭐예요? | minjujuuiga  mwo yeyo ? | `13203664` |
| 542 | 민주주의가 무엇입니까? | minjujuuiga  mueosipnikka ? | `13203665` |
| 543 | 이것을 번역해 주세요. | igeoseul  beonyeokhae  juseyo . | `13203780` |
| 544 | 이것을 번역해 주십시오. | igeoseul  beonyeokhae  jusipsio . | `13203797` |
| 545 | 왜요? | waeyo ? | `13205058` |
| 546 | 농담이지? | nongdamiji ? | `13205080` |
| 547 | 농담 아니야. | nongdam  aniya . | `13205083` |
| 548 | 말도 안 돼! | maldo  an  dwae ! | `13205118` |
| 549 | 안 돼요! | an  dwaeyo ! | `13205170` |
| 550 | 안 돼! | an  dwae ! | `13205171` |
| 551 | 안 됩니다! | an  doepnida ! | `13205172` |
| 552 | 어떻게 지냈어요? | eotteoke  jinaesseoyo ? | `13205186` |
| 553 | 어떻게 지냈어? | eotteoke  jinaesseo ? | `13205189` |
| 554 | 어떻게 지내셨습니까? | eotteoke  jinaesyeotseupnikka ? | `13205192` |
| 555 | 어떻게 지냅니까? | eotteoke  jinaepnikka ? | `13205193` |
| 556 | 아니요! | aniyo ! | `13205951` |
| 557 | 빠이빠이! | ppai ppai ! | `13209322` |
| 558 | 앞으로는 저를 톰이라고 불러 주세요. | apeuroneun  jeoreul  tomirago  bulreo  juseyo . | `13209515` |
| 559 | 앞으로는 톰이라고 불러 주세요. | apeuroneun  tomirago  bulreo  juseyo . | `13209516` |
| 560 | 이제부터 나를 톰이라고 부르세요. | ijebuteo  nareul  tomirago  bureuseyo . | `13209549` |
| 561 | 존 레논은 1940년에 태어났다. | jon  renoneun   1 9 4 0nyeone  taeeonatda . | `13210803` |
| 562 | 몰라요. | molrayo . | `13211586` |
| 563 | 아니야. | aniya . | `13211650` |
| 564 | 아뇨. | anyo . | `13211652` |
| 565 | 아니요. | aniyo . | `13211661` |
| 566 | 어떤 언어를 배우고 있습니까? | eotteon  eoneoreul  baeugo  itseupnikka ? | `13215097` |
| 567 | 어떤 언어를 배우고 있어요? | eotteon  eoneoreul  baeugo  isseoyo ? | `13215099` |
| 568 | 어떤 언어를 배우고 있어? | eotteon  eoneoreul  baeugo  isseo ? | `13215100` |
| 569 | 학교에 가야 해요. | hakgyoe  gaya  haeyo . | `13215163` |
| 570 | 학교에 가야 해. | hakgyoe  gaya  hae . | `13215166` |
| 571 | 학교에 가야 돼요. | hakgyoe  gaya  dwaeyo . | `13215168` |
| 572 | 학교에 가야 돼. | hakgyoe  gaya  dwae . | `13215169` |
| 573 | 학교에 가야 합니다. | hakgyoe  gaya  hapnida . | `13215179` |
| 574 | 학교에 가야 됩니다. | hakgyoe  gaya  doepnida . | `13215180` |
| 575 | 쉽지 않아요. | swipji  anayo . | `13216832` |
| 576 | 쉽지 않습니다. | swipji  ansseupnida . | `13216836` |
| 577 | 쉽지 않아. | swipji  ana . | `13216840` |
| 578 | 몇 시예요? | myeot  si yeyo ? | `13216955` |
| 579 | 몇 시야? | myeot  siya ? | `13216957` |
| 580 | 몇 시입니까? | myeot  siipnikka ? | `13216962` |
| 581 | 밥 먹었어요? | bap  meogeosseoyo ? | `13218448` |
| 582 | 밥 먹었어? | bap  meogeosseo ? | `13218449` |
| 583 | 식사하셨어요? | siksahasyeosseoyo ? | `13218453` |
| 584 | 식사하셨습니까? | siksahasyeotseupnikka ? | `13218455` |
| 585 | 밥 먹었습니까? | bap  meogeotseupnikka ? | `13218457` |
| 586 | 진지 드셨습니까? | jinji  deusyeotseupnikka ? | `13218489` |
| 587 | 진지 드셨어요? | jinji  deusyeosseoyo ? | `13218490` |
| 588 | 진지 잡수셨습니까? | jinji  japsusyeotseupnikka ? | `13218491` |
| 589 | 진지 잡수셨어요? | jinji  japsusyeosseoyo ? | `13218494` |
| 590 | 좋아해요? | joahaeyo ? | `13220227` |
| 591 | 좋아합니까? | joahapnikka ? | `13220228` |
| 592 | 좋아해? | joahae ? | `13220229` |
| 593 | 좋아하세요? | joahaseyo ? | `13220230` |
| 594 | 좋아하십니까? | joahasipnikka ? | `13220231` |
| 595 | 마음에 들어요? | maeume  deureoyo ? | `13220232` |
| 596 | 마음에 듭니까? | maeume  deupnikka ? | `13220233` |
| 597 | 마음에 드십니까? | maeume  deusipnikka ? | `13220234` |
| 598 | 마음에 드세요? | maeume  deuseyo ? | `13220235` |
| 599 | 화재! | hwajae ! | `13220309` |
| 600 | 불이야! | buriya ! | `13220312` |
| 601 | 사격 개시! | sagyeok  gaesi ! | `13220353` |
| 602 | 이해가 안 됩니다. | ihaega  an  doepnida . | `13220992` |
| 603 | 이해가 안 돼요. | ihaega  an  dwaeyo . | `13220993` |
| 604 | 이해가 안 돼. | ihaega  an  dwae . | `13220995` |
| 605 | 생일은 언제예요? | saengireun  eonje yeyo ? | `13222108` |
| 606 | 생일은 언제입니까? | saengireun  eonjeipnikka ? | `13222110` |
| 607 | 생신은 언제세요? | saengsineun  eonje seyo ? | `13222123` |
| 608 | 생신은 언제입니까? | saengsineun  eonjeipnikka ? | `13222135` |
| 609 | 생신은 언제이세요? | saengsineun  eonjeiseyo ? | `13222137` |
| 610 | 생일은 언제인가요? | saengireun  eonjeingayo ? | `13222147` |
| 611 | 제 생일은 10월 20일이에요. | je  saengireun   1 0wol   2 0irieyo . | `13222154` |
| 612 | 내 생일은 10월 20일이에요. | nae  saengireun   1 0wol   2 0irieyo . | `13222162` |
| 613 | 내 생일은 10월 20일이다. | nae  saengireun   1 0wol   2 0irida . | `13222164` |
| 614 | 제 생일은 10월 20일입니다. | je  saengireun   1 0wol   2 0iripnida . | `13222165` |
| 615 | 정말? | jeongmal ? | `13222466` |
| 616 | 정말입니까? | jeongmaripnikka ? | `13222468` |
| 617 | 얼마예요? | eolma yeyo ? | `13228221` |
| 618 | 그분은 제 선생님입니다. | geubuneun  je  seonsaengnimipnida . | `13228580` |
| 619 | 그분은 제 선생님이에요. | geubuneun  je  seonsaengnimieyo . | `13228581` |
| 620 | 저 사람 내 선생님이야. | jeo  saram  nae  seonsaengnimiya . | `13228583` |
| 621 | 그는 잘생겼어요. | geuneun  jal saenggyeosseoyo . | `13231270` |
| 622 | 그는 잘생겼어. | geuneun  jalsaenggyeosseo . | `13231271` |
| 623 | 그는 잘생겼다. | geuneun  jalsaenggyeotda . | `13231272` |
| 624 | 그는 잘생겼습니다. | geuneun  jal saenggyeotseupnida . | `13231273` |
| 625 | 예뻐요. | yeppeoyo . | `13231318` |
| 626 | 일본어를 배워야 해요. | ilboneoreul  baewoya  haeyo . | `13235969` |
| 627 | 일본어를 배워야 합니다. | ilboneoreul  baewoya  hapnida . | `13235973` |
| 628 | 아랍어 문법은 이해하기 어렵습니다. | arabeo  munbeobeun  ihaehagi  eoryeopseupnida . | `13236117` |
| 629 | 아랍어 문법은 이해하기 정말 어려워요. | arabeo  munbeobeun  ihaehagi  jeongmal  eoryeowoyo . | `13236118` |
| 630 | 극장에 가자. | geukjange  gaja . | `13236456` |
| 631 | 영화관에 가요. | yeonghwagwane  gayo . | `13236484` |
| 632 | 영화관에 갑시다. | yeonghwagwane  gapsida . | `13236494` |
| 633 | 영화 보러 가요. | yeonghwa  boreo  gayo . | `13236514` |
| 634 | 영화 보러 가자. | yeonghwa  boreo  gaja . | `13236515` |
| 635 | 영화를 보러 갑시다. | yeonghwareul  boreo  gapsida . | `13236516` |
| 636 | 영화관에 가시죠. | yeonghwagwane  gasijyo . | `13236523` |
| 637 | 영화 보러 가시죠. | yeonghwa  boreo  gasijyo . | `13236528` |
| 638 | 그녀는 공항에서 일해요. | geunyeoneun  gonghangeseo  ilhaeyo . | `13237582` |
| 639 | 어머님께서 댁에 계십니까? | eomeonimkkeseo  daege  gyesipnikka ? | `13237598` |
| 640 | 어머니 집에 계세요? | eomeoni  jibe  gyeseyo ? | `13237599` |
| 641 | 엄마 집에 있어? | eomma  jibe  isseo ? | `13237601` |
| 642 | 미쳤어요? | michyeosseoyo ? | `13238522` |
| 643 | 미쳤어? | michyeosseo ? | `13238523` |
| 644 | 너 미쳤어? | neo  michyeosseo ? | `13238526` |
| 645 | 가고 싶습니다. | gago  sipseupnida . | `13243137` |
| 646 | 가고 싶어요. | gago  sipeoyo . | `13243139` |
| 647 | 안타깝다! | antakkapda ! | `13243183` |
| 648 | 아깝다! | akkapda ! | `13243185` |
| 649 | 어머 가엾어라. | eomeo  gayeopseora . | `13243216` |
| 650 | 애석한 일이다! | aeseokhan  irida ! | `13243218` |
| 651 | 성함이 어떻게 되세요? | seonghami  eotteoke  doeseyo ? | `13243904` |
| 652 | 이름이 무엇입니까? | ireumi  mueosipnikka ? | `13243906` |
| 653 | 너 이름이 뭐니? | neo  ireumi  mwo ni ? | `13243909` |
| 654 | 시골에는 오락이 없다. | sigoreneun  oragi  eopda . | `13248456` |
| 655 | 커피 한 잔 더 마시겠습니까? | keopi  han  jan  deo  masigetseupnikka ? | `13250279` |
| 656 | 그는 많은 돈을 가지고 있다. | geuneun  maneun  doneul  gajigo  itda . | `13250345` |
| 657 | 이 만화 아세요? | i  manhwa  aseyo ? | `13250367` |
| 658 | 기꺼이 오겠습니다. | gikkeoi  ogetseupnida . | `13250488` |
| 659 | 보기에도 뻔해. | bogiedo  ppeonhae . | `13250500` |
| 660 | 공부는 매일 하고 있어? | gongbuneun  maeil  hago  isseo ? | `13250521` |
| 661 | 그들은 지하철을 타고 갔다. | geudeureun  jihacheoreul  tago  gatda . | `13252176` |
| 662 | 그들은 지하철을 타고 갔습니다. | geudeureun  jihacheoreul  tago  gatseupnida . | `13252177` |
| 663 | 그들은 지하철을 타고 갔어요. | geudeureun  jihacheoreul  tago  gasseoyo . | `13252178` |
| 664 | 추워요. | chuwoyo . | `13252696` |
| 665 | 춥습니다. | chupseupnida . | `13252697` |
| 666 | 추워. | chuwo . | `13252705` |
| 667 | 날씨가 더워요. | nalssiga  deowoyo . | `13252717` |
| 668 | 날씨가 더워. | nalssiga  deowo . | `13252718` |
| 669 | 날씨가 덥습니다. | nalssiga  deopseupnida . | `13252720` |
| 670 | 덥습니다. | deopseupnida . | `13252721` |
| 671 | 더워요. | deowoyo . | `13252722` |
| 672 | 더워. | deowo . | `13252723` |
| 673 | 베른은 스위스의 수도입니다. | bereuneun  seuwiseuui  sudoipnida . | `13940418` |
| 674 | 프랑스는 서유럽에 있습니다. | peurangseuneun  seoyureobe  itseupnida . | `1518725` |
| 675 | 부르즈 할리파는 현재 세계에서 가장 높은 고층건물이다. | bureujeu  halri paneun  hyeonjae  segyeeseo  gajang  nopeun  gocheung geonmurida . | `1524257` |
| 676 | "감사합니다." "천만에요." | " gamsahapnida . "   " cheonmaneyo . " | `1531868` |
| 677 | 아이들은 들어올 수 없습니다. | aideureun  deureool  su  eopseupnida . | `1533085` |
| 678 | 그 남자는 자가용이 있다. | geu  namjaneun  jagayongi  itda . | `1533272` |
| 679 | 이 방은 적당히 크다. | i  bangeun  jeokdanghi  keuda . | `1533364` |
| 680 | 그녀가 돌아오면 나는 떠날거야. | geunyeoga  doraomyeon  naneun  tteonalgeo ya . | `1533398` |
| 681 | 그 책상에는 먼지가 많이 쌓여 있다. | geu  chaeksangeneun  meonjiga  mani  ssayeo  itda . | `1533440` |
| 682 | 너 그 사람에게 아무말도 안했지? | neo  geu  saramege  amu maldo  an haetji ? | `1535342` |
| 683 | 나는 그녀를 미치도록 다시 보고 싶다. | naneun  geunyeoreul  michidorok  dasi  bogo  sipda . | `1583312` |
| 684 | 나는 그녀를 다시 보고 싶어 미치겠다. | naneun  geunyeoreul  dasi  bogo  sipeo  michigetda . | `1583317` |
| 685 | 달걀이 아직 뜨겁다. | dalgyari  ajik  tteugeopda . | `1587077` |
| 686 | 그날 밤은 추웠어. | geu nal  bameun  chuwosseo . | `1587189` |
| 687 | 그녀는 꽃을 좋아한다고 말했다. | geunyeoneun  kkocheul  joahandago  malhaetda . | `1587232` |
| 688 | 절대 아니야. | jeoldae  aniya . | `1587276` |
| 689 | 그럴리가! | geureolriga ! | `1587277` |
| 690 | 잭은 우표를 모은다. | jaegeun  upyoreul  moeunda . | `1637169` |
| 691 | 난민들은 여러 교회 기구로부터 지원을 받는다. | nanmindeureun  yeoreo  gyohoe  gigurobuteo  jiwoneul  batneunda . | `1637178` |
| 692 | 내 호버크라프트는 장어로 가득 차 있어요。 | nae  hobeokeurapeuteuneun  jangeoro  gadeuk  cha  isseoyo 。 | `1643628` |
| 693 | 따라오지 마세요. | ttara oji  maseyo . | `1797733` |
| 694 | 무엇을 원하세요? | mueoseul  wonhaseyo ? | `1797737` |
| 695 | 새로운 재봉틀을 샀다. | saeroun  jaebongteureul  satda . | `1878264` |
| 696 | 나는 요코하마에 살고 있다. | naneun  yokohamae  salgo  itda . | `1882090` |
| 697 | 하지마! | hajima ! | `2059475` |
| 698 | 화장실이 어디죠? | hwajangsiri  eodi jyo ? | `2076351` |
| 699 | 얼마에요? | eolma eyo ? | `2242579` |
| 700 | 이 책은 테이블에. | i  chaegeun  teibeure . | `2345988` |
| 701 | 이건 저의 컴퓨터예요. | igeon  jeoui  keompyuteo yeyo . | `2346871` |
| 702 | 그 일은 많은 힘이 필요하다. | geu  ireun  maneun  himi  piryohada . | `2386325` |
| 703 | 나는 이러한 조건에서 일하고 싶지 않다. | naneun  ireohan  jogeoneseo  ilhago  sipji  anta . | `2439276` |
| 704 | 공부해요. | gongbuhaeyo . | `2499810` |
| 705 | 나는 생각한다. 그러므로 나는 존재한다. | naneun  saenggakhanda .  geureomeuro  naneun  jonjaehanda . | `2577850` |
| 706 | 뭐 해요? | mwo  haeyo ? | `2652643` |
| 707 | 모르겠어. | moreugesseo . | `2652663` |
| 708 | 몰라. | molra . | `2652664` |
| 709 | 모릅니다. | moreupnida . | `2652667` |
| 710 | 정말이야? | jeongmariya ? | `2652678` |
| 711 | 정말 서운해요. | jeongmal  seounhaeyo . | `2654583` |
| 712 | 나는 의사가 아닙니다. | naneun  uisaga  anipnida . | `2661369` |
| 713 | 내 남자친구가 되어줄래? | nae  namja chinguga  doeeojulrae ? | `2730490` |
| 714 | 우린 서로 첫눈에 반했어요. | urin  seoro  cheotnune  banhaesseoyo . | `2730494` |
| 715 | 사랑합니다. | saranghapnida . | `2730507` |
| 716 | 밴드는 아주 잘 연주해요. | baendeuneun  aju  jal  yeonjuhaeyo . | `2754618` |
| 717 | 사자는 정글의 왕이다. | sajaneun  jeonggeurui  wangida . | `2788645` |
| 718 | 저는 학생이 아닙니다. | jeoneun  haksaengi  anipnida . | `2812855` |
| 719 | 뻥이야. | ppeongiya . | `2846029` |
| 720 | 부끄러워하지 마세요. | bukkeureowohaji  maseyo . | `2864084` |
| 721 | 그녀가 마음을 바꿀 것 같다. | geunyeoga  maeumeul  bakkul  geot  gatda . | `2881451` |
| 722 | 나에겐 경치 좋은 산이 보이는 방이 있었다. | naegen  gyeongchi  joeun  sani  boineun  bangi  isseotda . | `2884305` |
| 723 | 톰은 충격을 받은 것 같다. | tomeun  chunggyeogeul  badeun  geot  gatda . | `2941397` |
| 724 | 나는 고양이 두 마리를 가지고 있다. | naneun  goyangi  du  marireul  gajigo  itda . | `3081414` |
| 725 | 하나, 둘, 셋, 넷, 다섯, 여섯, 일곱, 여덟, 아홉, 열. | hana ,  dul ,  set ,  net ,  daseot ,  yeoseot ,  ilgop ,  yeodeol ,  ahop ,  yeol . | `3160195` |
| 726 | 아니에요. | anieyo . | `3189869` |
| 727 | 아냐. | anya . | `3189870` |
| 728 | 아닙니다. | anipnida . | `3189871` |
| 729 | 안녕, 톰. | annyeong ,  tom . | `330711` |
| 730 | 넌 가야 해요. | neon  gaya  haeyo . | `330714` |
| 731 | 사랑해요. | saranghaeyo . | `330719` |
| 732 | 내가 학교에 간다. | naega  hakgyoe  ganda . | `3407091` |
| 733 | 하늘은푸른이에요. | haneureun pureunieyo . | `342113` |
| 734 | 어디 가고싶어요? | eodi  gagosipeoyo ? | `3421775` |
| 735 | 나는 사과를 먹고 있어요. | naneun  sagwareul  meokgo  isseoyo . | `3581318` |
| 736 | 나 기대하고 있어. | na  gidaehago  isseo . | `3610758` |
| 737 | 난 경찰관이야. | nan  gyeongchalgwaniya . | `3624494` |
| 738 | 나는 화장실에 가야 합니다. | naneun  hwajangsire  gaya  hapnida . | `3626685` |
| 739 | 난 학교에 가기 싫어. | nan  hakgyoe  gagi  sireo . | `3633465` |
| 740 | 난 시간이 없다. | nan  sigani  eopda . | `3681023` |
| 741 | 우리의 의무는 도와주는 것이다. | uriui  uimuneun  dowajuneun  geosida . | `3681035` |
| 742 | 언제든지 우리 집에 와. | eonjedeunji  uri  jibe  wa . | `3681044` |
| 743 | 이 히터는 가스를 사용한다. | i  hiteoneun  gaseureul  sayonghanda . | `3681053` |
| 744 | 그 타이어 공장은 250명을 고용한다. | geu  taieo  gongjangeun   2 5 0myeongeul  goyonghanda . | `3681056` |
| 745 | 톰은 전기기사다. | tomeun  jeongi gisa da . | `3681058` |
| 746 | 그는 우리를 반년 동안 지도해왔다. | geuneun  urireul  bannyeon  dongan  jidohaewatda . | `3681097` |
| 747 | 톰은 손을 뻗어서 지팡이를 잡았다. | tomeun  soneul  ppeodeoseo  jipangireul  jabatda . | `3684941` |
| 748 | 제일 가까운 병원이 어디에요? | jeil  gakkaun  byeongwoni  eodi eyo ? | `3684994` |
| 749 | 이게 무슨 뜻이에요? | ige  museun  tteusieyo ? | `3695235` |
| 750 | 조심해! | josimhae ! | `3709077` |
| 751 | 바다에는 섬들이 있다. | badaeneun  seomdeuri  itda . | `3714896` |
| 752 | 부르즈 칼리파는 현재 세계에서 가장 큰 고층건물이다. | bureujeu  kalripaneun  hyeonjae  segyeeseo  gajang  keun  gocheung geonmurida . | `3714897` |
| 753 | 바다에는 섬이 있다. | badaeneun  seomi  itda . | `3715312` |
| 754 | 산타는 북극에 산다. | santaneun  bukgeuge  sanda . | `3716037` |
| 755 | 내가 할 수 있길 바라. | naega  hal  su  itgil  bara . | `3716054` |
| 756 | 새해 복 많이 받으세요. | saehae  bok  mani  badeuseyo . | `373236` |
| 757 | 모르겠습니다. | moreugetseupnida . | `373275` |
| 758 | 1, 3, 5는 홀수이다. | 1, 3, 5 neun  holsuida . | `3752914` |
| 759 | 연필을 입에 넣지 마세요, 실수로 입천장을 찌를 수 있습니다. | yeonpireul  ibe  neochi  maseyo ,  silsuro  ipcheonjangeul  jjireul  su  itseupnida . | `3790725` |
| 760 | 안녕하세요. | annyeonghaseyo . | `392055` |
| 761 | 그리스는 오래된 나라이다. | geuriseuneun  oraedoen  naraida . | `3935491` |
| 762 | 제가 좀 도와 드릴까요? | jega  jom  dowa  deurilkkayo ? | `3944937` |
| 763 | 우리는 완전한 문장을 원합니다. | urineun  wanjeonhan  munjangeul  wonhapnida . | `3944956` |
| 764 | 당신이 번역할 문장에 충실하게 번역하십시오. 다른 언어로 번역된 문장의 영향을 받지 마십시오. | dangsini  beonyeokhal  munjange  chungsilhage  beonyeokhasipsio .  dareun  eoneoro  beonyeokdoen  munjangui  yeonghyangeul  batji  masipsio . | `3945145` |
| 765 | 이것은 누구의 책입니까? | igeoseun  nuguui  chaegipnikka ? | `3948403` |
| 766 | 나는 열여섯 살입니다. | naneun  yeoryeoseot  saripnida . | `4002432` |
| 767 | 언어 공부하는 것을 좋아합니다. | eoneo  gongbuhaneun  geoseul  joahapnida . | `4002435` |
| 768 | 너는 표준영어를 배워야 한다. | neoneun  pyojun yeongeoreul  baewoya  handa . | `4032493` |
| 769 | 그가 문을 열려고 하였다. | geuga  muneul  yeolryeogo  hayeotda . | `4032528` |
| 770 | 라디오를 켜주세요. | radioreul  kyeojuseyo . | `4032537` |
| 771 | 왜? | wae ? | `4038386` |
| 772 | 왜 나야? | wae  na ya ? | `4038390` |
| 773 | 나는 몰라요. | naneun  molrayo . | `4038403` |
| 774 | 네? | ne ? | `4430112` |
| 775 | 뭐? | mwo ? | `4430113` |
| 776 | 더필요한거 있으세요? | deo piryohangeo  isseuseyo ? | `4440419` |
| 777 | 잘자. | jal ja . | `4440446` |
| 778 | 좋은꿈꿔. | joeun kkum kkwo . | `4440448` |
| 779 | 나는 김밥을 먹고 싶어요. | naneun  gimbabeul  meokgo  sipeoyo . | `447683` |
| 780 | 그냥 악몽이었어. | geunyang  akmongieosseo . | `4568779` |
| 781 | 스포츠는 누구나 좋아한다. | seupocheuneun  nuguna  joahanda . | `4568849` |
| 782 | 언제 일어났어? | eonje  ireonasseo ? | `4576248` |
| 783 | 무엇을 마십니까? | mueoseul  masipnikka ? | `4587813` |
| 784 | 그만 해! | geuman  hae ! | `4708182` |
| 785 | 멈춰! | meomchwo ! | `4708183` |
| 786 | 이해가 안돼. | ihaega  an dwae . | `4708191` |
| 787 | 나는 영어를 못합니다. | naneun  yeongeoreul  mot hapnida . | `4708193` |
| 788 | 늦어서 미안해. | neujeoseo  mianhae . | `4708227` |
| 789 | 자고 있어? | jago  isseo ? | `4710363` |
| 790 | 비와? | bi wa ? | `4710375` |
| 791 | 신만이 아실 것입니다. | sinmani  asil  geosipnida . | `4719747` |
| 792 | 신께서 당신을 축복하시길. | sinkkeseo  dangsineul  chukbokhasigil . | `4719888` |
| 793 | 나는 학교에 가요. | naneun  hakgyoe  gayo . | `472088` |
| 794 | 공원은 글을 쓰기 딱 좋은 곳이야. | gongwoneun  geureul  sseugi  ttak  joeun  gosiya . | `4739067` |
| 795 | 아름다우시네요. | areumdausineyo . | `4739152` |
| 796 | 저건 뭐야? | jeogeon  mwo ya ? | `4739155` |
| 797 | 가자! | gaja ! | `4739157` |
| 798 | 이것 좀 보여주실래요? | igeot  jom  boyeojusilraeyo ? | `4748065` |
| 799 | 오 곱하기 오는 이십오야. | o  gophagi  oneun  isibo ya . | `4749585` |
| 800 | 톰은 너무 늙었어. | tomeun  neomu  neulgeosseo . | `4785992` |
| 801 | 난 당신이 웃는 걸 보고 싶어요. | nan  dangsini  utneun  geol  bogo  sipeoyo . | `4846821` |
| 802 | 반짝이는 것이 모두 금은 아니다. | banjjagineun  geosi  modu  geumeun  anida . | `4948583` |
| 803 | 죄송하지만, 무슨 말인지 모르겠어요. | joesonghajiman ,  museun  marinji  moreugesseoyo . | `4948584` |
| 804 | 죄송하지만, 이해하지 못하겠어요. | joesonghajiman ,  ihaehaji  mot hagesseoyo . | `4948585` |
| 805 | 미안하지만, 모르겠어. | mianhajiman ,  moreugesseo . | `4948589` |
| 806 | 내가 좋아하는 가수는 카일리 미노그야. | naega  joahaneun  gasuneun  kailri  minogeu ya . | `4950383` |
| 807 | 내가 좋아하는 가수는 카일리 미노그입니다. | naega  joahaneun  gasuneun  kailri  minogeuipnida . | `4950384` |
| 808 | 이 책 읽어. | i  chaek  ilgeo . | `4950447` |
| 809 | 이 책을 읽으세요. | i  chaegeul  ilgeuseyo . | `4950448` |
| 810 | 톰은 정말 세게 공을 찼다. | tomeun  jeongmal  sege  gongeul  chatda . | `4952649` |
| 811 | 톰은 정말 세게 공을 찼습니다. | tomeun  jeongmal  sege  gongeul  chatseupnida . | `4952652` |
| 812 | 세계 여성의 날을 축하합니다. | segye  yeoseongui  nareul  chukhahapnida . | `4960669` |
| 813 | 파리는 프랑스의 수도다. | parineun  peurangseuui  sudo da . | `4963126` |
| 814 | 요즘 딸기가 제철입니다. | yojeum  ttalgiga  jecheoripnida . | `4963153` |
| 815 | 이 근처에 약국 있어요? | i  geuncheoe  yakguk  isseoyo ? | `4965205` |
| 816 | 머리가 아파요. | meoriga  apayo . | `4965773` |
| 817 | 바쁘세요? | bappeuseyo ? | `500823` |
| 818 | 죽어! | jugeo ! | `500829` |
| 819 | 타토에바에 오신 것을 환영합니다! | ta toebae  osin  geoseul  hwanyeonghapnida ! | `5020798` |
| 820 | 사랑은 사랑을 사랑해요. | sarangeun  sarangeul  saranghaeyo . | `503815` |
| 821 | 그는 의사예요. | geuneun  uisa yeyo . | `505456` |
| 822 | 실례합니다. | silryehapnida . | `507550` |
| 823 | 사냥개들은 여우 냄새의 흔적을 추적했다. | sanyanggaedeureun  yeou  naemsaeui  heunjeogeul  chujeokhaetda . | `5103262` |
| 824 | 내게 거짓말 하지 마. | naege  geojitmal  haji  ma . | `5254837` |
| 825 | 제게 거짓말 하지 마세요. | jege  geojitmal  haji  maseyo . | `5254838` |
| 826 | 건배! | geonbae ! | `5269435` |
| 827 | 모든 인간은 태어날 때부터 자유로우며 그 존엄과 권리에 있어 동등하다. 인간은 천부적으로 이성과 양심을 부여받았으며 서로 형제애의 정신으로 행동하여야 한다. | modeun  inganeun  taeeonal  ttaebuteo  jayuroumyeo  geu  joneomgwa  gwonrie  isseo  dongdeunghada .  inganeun  cheonbujeogeuro  iseonggwa  yangsimeul  buyeo badasseumyeo  seoro  hyeongjeaeui  jeongsineuro  haengdonghayeoya  handa . | `532207` |
| 828 | 뭔가 해보자! | mwonga  haeboja ! | `5350` |
| 829 | 자야 합니다. | jaya  hapnida . | `5351` |
| 830 | 뭐해? | mwo hae ? | `5352` |
| 831 | 오늘은 6월 18일, Muiriel의 생일입니다! | oneureun   6wol   1 8il ,   M u i r i e lui  saengiripnida ! | `5354` |
| 832 | 생일 축하해 Muiriel! | saengil  chukhahae   M u i r i e l ! | `5355` |
| 833 | Muiriel은 지금 20살입니다. | Muiriel eun  jigeum   2 0saripnida . | `5356` |
| 834 | 비밀번호는 "Muiriel" 입니다. | bimil beonhoneun   " M u i r i e l "  ipnida . | `5357` |
| 835 | 곧 돌아올께요. | got  doraolkkeyo . | `5358` |
| 836 | 모르겠어요. | moreugesseoyo . | `5359` |
| 837 | 이건 절대 끝나지 않을거야. | igeon  jeoldae  kkeut naji  aneulgeo ya . | `5360` |
| 838 | 뭐라고 말해야 할지 정말 모르겠어... | mwo rago  malhaeya  halji  jeongmal  moreugesseo . . . | `5361` |
| 839 | 나는 산에 있었어. | naneun  sane  isseosseo . | `5362` |
| 840 | 이 사진 최근 거에요? | i  sajin  choegeun  geo eyo ? | `5363` |
| 841 | 이 세상의 교육이 나를 실망시켜요. | i  sesangui  gyoyugi  nareul  silmangsikyeoyo . | `5365` |
| 842 | 보고 싶어. | bogo  sipeo . | `5368` |
| 843 | 당신 좀 자야겠어요. | dangsin  jom  jayagesseoyo . | `5369` |
| 844 | 나는 갈 거에요. | naneun  gal  geo eyo . | `5370` |
| 845 | 유감스럽게도 사실이네요. | yugamseureopgedo  sasirineyo . | `5371` |
| 846 | 정말이에요? | jeongmarieyo ? | `5372` |
| 847 | 무엇이 문제입니까? | mueosi  munjeipnikka ? | `5383` |
| 848 | 생선 좋아해요? | saengseon  joahaeyo ? | `5383168` |
| 849 | 생선 좋아해? | saengseon  joahae ? | `5383169` |
| 850 | 물고기 좋아하나요? | mulgogi  joahanayo ? | `5383170` |
| 851 | 물고기 좋아해? | mulgogi  joahae ? | `5383171` |
| 852 | 왜 안되는지 설명할려면 시간 너무 많이 걸리겠다. | wae  an doeneunji  seolmyeonghalryeomyeon  sigan  neomu  mani  geolrigetda . | `5388` |
| 853 | 이탈리아는 아주 아름다운 나라입니다. | italrianeun  aju  areumdaun  naraipnida . | `5402` |
| 854 | 나 머리 아파. | na  meori  apa . | `5405` |
| 855 | 거북이는 이빨이 없습니다. | geobugineun  ippari  eopseupnida . | `5488282` |
| 856 | 몇시 입니까? | myeotsi  ipnikka ? | `5499104` |
| 857 | 내가 그것에 대한 너의 말을 믿어도 되겠니? | naega  geugeose  daehan  neoui  mareul  mideodo  doegetni ? | `5526105` |
| 858 | 세 사람이 약간 다쳤다. | se  sarami  yakgan  dachyeotda . | `5526649` |
| 859 | 어서오세요. | eoseo oseyo . | `5548644` |
| 860 | 환영합니다. | hwanyeonghapnida . | `5548645` |
| 861 | 안녕! | annyeong ! | `5548647` |
| 862 | 맞아요. | majayo . | `5548648` |
| 863 | 가! | ga ! | `5548650` |
| 864 | 진심이야? | jinsimiya ? | `5548651` |
| 865 | 좋은 아침이예요. | joeun  achimiyeyo . | `5548652` |
| 866 | 좋은 아침 ! | joeun  achim   ! | `5548653` |
| 867 | 아니오. | anio . | `5548654` |
| 868 | 물론이죠. | mulronijyo . | `5548660` |
| 869 | 비가 와요. | biga  wayo . | `5568820` |
| 870 | 어떻세요? | eotteo seyo ? | `5951652` |
| 871 | 무슨 일입니까? | museun  iripnikka ? | `5951653` |
| 872 | 확실합니까? | hwaksilhapnikka ? | `5951654` |
| 873 | 안녕히 가십시오 | annyeonghi  gasipsio | `5951659` |
| 874 | 안녕히 주무십시오 | annyeonghi  jumusipsio | `5951660` |
| 875 | 매리 크리쓰마쓰 | maeri  keurisseumasseu | `5951661` |
| 876 | 성탄을 축하합니다 | seongtaneul  chukhahapnida | `5951662` |
| 877 | 내일 만납시다. | naeil  mannapsida . | `5951665` |
| 878 | 영어를 할 줄 아세요? | yeongeoreul  hal  jul  aseyo ? | `5951670` |
| 879 | 상관없어요. | sanggwaneopseoyo . | `5951675` |
| 880 | 안녕히 계세요! | annyeonghi  gyeseyo ! | `5951676` |
| 881 | 안녕히 가세요! | annyeonghi  gaseyo ! | `5951677` |
| 882 | 네 | ne | `5951679` |
| 883 | 아니요 | aniyo | `5951680` |
| 884 | 당신은 그분들을 아십니까? | dangsineun  geubundeureul  asipnikka ? | `5951771` |
| 885 | 당산이 잘못했읍니다 | dangsani  jalmothaesseupnida | `5951772` |
| 886 | 무엇을 원하십니까? | mueoseul  wonhasipnikka ? | `5951773` |
| 887 | 그분은 어디에 겨십니까? | geubuneun  eodie  gyeo sipnikka ? | `5951775` |
| 888 | 나는 준비됐읍니다 | naneun  junbidwaesseupnida | `5951777` |
| 889 | 이 나라에는 일자리가 없다. | i  naraeneun  iljariga  eopda . | `5989187` |
| 890 | Tom이 "Happy Birthday" 노래를 부르기 시작했다. | Tom i   " H a p p y   B i r t h d a y "  noraereul  bureugi  sijakhaetda . | `5989197` |
| 891 | 어떤 나라든 역사가 있다. | eotteon  naradeun  yeoksaga  itda . | `6304263` |
| 892 | 그는 자살했다. | geuneun  jasalhaetda . | `6304883` |
| 893 | 그녀는 자살을 시도했다. | geunyeoneun  jasareul  sidohaetda . | `6304884` |
| 894 | 톰은 자살했다. | tomeun  jasalhaetda . | `6304897` |
| 895 | 날 죽여. | nal  jugyeo . | `6304911` |
| 896 | 피는 붉다. | pineun  bukda . | `6304943` |
| 897 | 헌혈해 본 적이 있니? | heonhyeolhae  bon  jeogi  itni ? | `6304952` |
| 898 | 톰은 저혈압이다. | tomeun  jeo hyeorabida . | `6304953` |
| 899 | 톰은 고혈압이다. | tomeun  go hyeorabida . | `6304955` |
| 900 | 저는 라자냐를 좋아해요. | jeoneun  rajanyareul  joahaeyo . | `6304974` |
| 901 | 모두 그녀를 사랑한다. | modu  geunyeoreul  saranghanda . | `6304976` |
| 902 | 그는 열차를 좋아한다. | geuneun  yeolchareul  joahanda . | `6304977` |
| 903 | 저를 내버려 두세요! | jeoreul  naebeoryeo  duseyo ! | `6305002` |
| 904 | 문화가 언어를 망친다. | munhwaga  eoneoreul  mangchinda . | `6305012` |
| 905 | 언어를 공부하는 게 좋아요. | eoneoreul  gongbuhaneun  ge  joayo . | `6305017` |
| 906 | 왜 왔어요? | wae  wasseoyo ? | `6305027` |
| 907 | 어제 내 컴퓨터는 고장났어요. | eoje  nae  keompyuteoneun  gojang nasseoyo . | `6305034` |
| 908 | 돈이 필요해요. | doni  piryohaeyo . | `6305060` |
| 909 | 죽고 싶어요. | jukgo  sipeoyo . | `6305062` |
| 910 | 죽고 싶어. | jukgo  sipeo . | `6305064` |
| 911 | 슬퍼. | seulpeo . | `6305066` |
| 912 | 고마워! | gomawo ! | `6305129` |
| 913 | 그만해. | geuman hae . | `6305159` |
| 914 | 시끄러워! | sikkeureowo ! | `6305163` |
| 915 | 그 누구도 완벽하지 않는다. | geu  nugudo  wanbyeokhaji  anneunda . | `6305188` |
| 916 | 그 아빠에 그 아들. | geu  appae  geu  adeul . | `6305189` |
| 917 | 그건 네 책임이야. | geugeon  ne  chaegimiya . | `6305224` |
| 918 | 장례식은 어제였다. | jangryesigeun  eojeyeotda . | `6305227` |
| 919 | 우리 모두가 같은 한 배를 탔다는 걸 기억해라. | uri  moduga  gateun  han  baereul  tatdaneun  geol  gieokhaera . | `6305274` |
| 920 | 씨발! | ssibal ! | `6305326` |
| 921 | 씨발놈아! | ssibalnoma ! | `6305328` |
| 922 | 엿 먹어! | yeot  meogeo ! | `6305329` |
| 923 | 다 망해라. | da  manghaera . | `6305341` |
| 924 | 씨발놈아. | ssibalnoma . | `6305343` |
| 925 | 안녕, 세계야! | annyeong ,  segye ya ! | `6305421` |
| 926 | 세계는 너를 중심으로 돌아가지 않는다. | segyeneun  neoreul  jungsimeuro  doragaji  anneunda . | `6305432` |
| 927 | 톰과 마리는 다른 인생 철학을 가지고 있다. | tomgwa  marineun  dareun  insaeng  cheolhageul  gajigo  itda . | `6327810` |
| 928 | 나는 당신의 질문에 답할 수 없어요. | naneun  dangsinui  jilmune  daphal  su  eopseoyo . | `6688577` |
| 929 | 나는 네 질문에 답할 수 없어. | naneun  ne  jilmune  daphal  su  eopseo . | `6688578` |
| 930 | 더 빨리할수록 좋다. | deo  ppalri halsurok  jota . | `6820032` |
| 931 | 비가 올 것 같네요. | biga  ol  geot  gatneyo . | `6820038` |
| 932 | 누구? | nugu ? | `6820074` |
| 933 | 너 없인 못 살아. | neo  eopsin  mot  sara . | `6820076` |
| 934 | 완벽해! | wanbyeokhae ! | `6820077` |
| 935 | 나도. | nado . | `6820078` |
| 936 | 더 크게. | deo  keuge . | `6821995` |
| 937 | 에취! | echwi ! | `6821997` |
| 938 | 그는 상사의 사무실로 들어가기 전에 심호흡을 했다. | geuneun  sangsaui  samusilro  deureogagi  jeone  simhoheubeul  haetda . | `6829691` |
| 939 | 저는 그리스 사람입니다. | jeoneun  geuriseu  saramipnida . | `6845314` |
| 940 | 아직 저녁을 안 드셨나요? | ajik  jeonyeogeul  an  deusyeotnayo ? | `6845340` |
| 941 | 그건 몰랐어요. | geugeon  molrasseoyo . | `6845341` |
| 942 | 취미가 뭡니까? | chwimiga  mwopnikka ? | `6963567` |
| 943 | 뭐 먹고 싶어? | mwo  meokgo  sipeo ? | `7166421` |
| 944 | 너 어디 가고 싶니? | neo  eodi  gago  sipni ? | `7166507` |
| 945 | 나는 사나이다. | naneun  sanai da . | `727741` |
| 946 | 그는 아프리카에서 태어났다. | geuneun  apeurikaeseo  taeeonatda . | `7337904` |
| 947 | 이것은 내 사전이다. | igeoseun  nae  sajeonida . | `7342921` |
| 948 | 나에게 사전이 있다. | naege  sajeoni  itda . | `7342929` |
| 949 | 놀고 싶어요. | nolgo  sipeoyo . | `7347548` |
| 950 | 놀고 싶다. | nolgo  sipda . | `7347549` |
| 951 | 이것은 중국의 부채입니다. | igeoseun  junggugui  buchaeipnida . | `778591` |
| 952 | 잠깐 실례합니다. | jamkkan  silryehapnida . | `7802525` |
| 953 | 언제쯤 올거야? | eonjejjeum  olgeo ya ? | `7965174` |
| 954 | 나는 부득이하게 갔다. | naneun  budeugihage  gatda . | `7999634` |
| 955 | 그래! | geurae ! | `8013126` |
| 956 | 맞아! | maja ! | `8013129` |
| 957 | 누가 읽고 있습니까? | nuga  ikgo  itseupnikka ? | `8061821` |
| 958 | 저는 7년 동안 한국에서 살았어요. | jeoneun   7nyeon  dongan  hangugeseo  sarasseoyo . | `8119468` |
| 959 | 어떻게 지내세요? | eotteoke  jinaeseyo ? | `8119491` |
| 960 | 이름은 무엇입니까? | ireumeun  mueosipnikka ? | `8119494` |
| 961 | 성함이 어떻게 되십니까? | seonghami  eotteoke  doesipnikka ? | `8119495` |
| 962 | 어디서 오셨어요? | eodiseo  osyeosseoyo ? | `8119496` |
| 963 | 미안합니다! | mianhapnida ! | `8119503` |
| 964 | 잘 지내? | jal  jinae ? | `8119509` |
| 965 | 잘 가요. | jal  gayo . | `8119510` |
| 966 | 이름이 뭐예요? | ireumi  mwo yeyo ? | `8119519` |
| 967 | 한국 사람입니다. | hanguk  saramipnida . | `8119522` |
| 968 | 교사입니다. | gyosaipnida . | `8119527` |
| 969 | 어디 출신이세요? | eodi  chulsiniseyo ? | `8119553` |
| 970 | 생일이 언제예요? | saengiri  eonje yeyo ? | `8119559` |
| 971 | 얼마입니까? | eolmaipnikka ? | `8119568` |
| 972 | 고마워요. | gomawoyo . | `8119569` |
| 973 | 이 방이 우리가 지난 주 금요일에 회의를 열었다 방이다. | i  bangi  uriga  jinan  ju  geumyoire  hoeuireul  yeoreotda  bangida . | `8216875` |
| 974 | 네가 없어지면 정말 외로워있을거야. | nega  eopseojimyeon  jeongmal  oerowoisseulgeo ya . | `8223065` |
| 975 | 가고시마에 한 번도 가본 적이 없지만, 올 여름 갈거야. | gagosimae  han  beondo  gabon  jeogi  eopjiman ,  ol  yeoreum  galgeo ya . | `8223076` |
| 976 | 왜 나를 좋아해? | wae  nareul  joahae ? | `8225806` |
| 977 | 아무도 그를 믿지 않았지만. | amudo  geureul  mitji  anatjiman . | `8248403` |
| 978 | 부모님은 외출하기 전에 항상 숙제를하게 해주 십니다. | bumonimeun  oechulhagi  jeone  hangsang  sukjereul hage  haeju  sipnida . | `8258408` |
| 979 | 가장 좋아하는 TV 프로그램은 무엇입니까? | gajang  joahaneun   T V  peurogeuraemeun  mueosipnikka ? | `8269786` |
| 980 | 그는 어제 죽었어 | geuneun  eoje  jugeosseo | `8306572` |
| 981 | 대부분의 사람들은 내가 미쳤다고 생각해 | daebubunui  saramdeureun  naega  michyeotdago  saenggakhae | `8311617` |
| 982 | 나는 탐을 감옥에 넣고 싶어. | naneun  tameul  gamoge  neoko  sipeo . | `8345603` |
| 983 | 나는 초콜렛을 좋아하지 않아. | naneun  chokolreseul  joahaji  ana . | `8355844` |
| 984 | 우와! | uwa ! | `8355878` |
| 985 | 설마! | seolma ! | `8355879` |
| 986 | 멋져! | meotjyeo ! | `8355880` |
| 987 | 끝내주네! | kkeutnaejune ! | `8355882` |
| 988 | 굉장해! | goengjanghae ! | `8355884` |
| 989 | 도와줘! | dowajwo ! | `8355885` |
| 990 | 안녕. | annyeong . | `8355888` |
| 991 | 점프해. | jeompeuhae . | `8355890` |
| 992 | 뛰어! | ttwieo ! | `8355891` |
| 993 | 점프! | jeompeu ! | `8355893` |
| 994 | 진정해. | jinjeonghae . | `8355894` |
| 995 | 기다려! | gidaryeo ! | `8355896` |
| 996 | 잠깐! | jamkkan ! | `8355897` |
| 997 | 쏴! | sswa ! | `8355899` |
| 998 | 들어. | deureo . | `8355900` |
| 999 | 공격! | gonggyeok ! | `8355901` |
| 1000 | 공격해! | gonggyeokhae ! | `8355903` |
