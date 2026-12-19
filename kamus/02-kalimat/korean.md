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
| 1001 | 알카트라즈 탈출 | alkateurajeu talchul | korpus-besar |
| 1002 | 이제 배로 돌아가자 | ije baero doragaja | korpus-besar |
| 1003 | Come through here. | Come through here. | korpus-besar |
| 1004 | 옷 벗어 Strip down. | ot beoseo Strip down. | korpus-besar |
| 1005 | Welcome to Alcatraz. | Welcome to Alcatraz. | korpus-besar |
| 1006 | B열, C열 정렬 Break out! | B yeol, C yeol jeongryeol Break out! | korpus-besar |
| 1007 | Inside B and C. | Inside B and C. | korpus-besar |
| 1008 | Hey, no forks. | Hey, no forks. | korpus-besar |
| 1009 | Fresh fish, you want your pasta? | Fresh fish, you want your pasta? | korpus-besar |
| 1010 | 파스타 안 먹냐고? | paseuta an meoknyago? | korpus-besar |
| 1011 | Do you see any? | Do you see any? | korpus-besar |
| 1012 | 리트머스 시험지처럼 | riteumeoseu siheomjicheoreom | korpus-besar |
| 1013 | Like litmus paper. | Like litmus paper. | korpus-besar |
| 1014 | When it's hot, my face gets red. | When it's hot, my face gets red. | korpus-besar |
| 1015 | Warden wants to see you. | Warden wants to see you. | korpus-besar |
| 1016 | That's funny. | That's funny. | korpus-besar |
| 1017 | 사회 규범을 어기면 감옥에 보내고 | sahoe gyubeomeul eogimyeon gamoge bonaego | korpus-besar |
| 1018 | If you disobey the rules of society, they send you to prison. | If you disobey the rules of society, they send you to prison. | korpus-besar |
| 1019 | 알카트라스는 다른 감옥하고 달라 | alkateuraseuneun dareun gamokhago dalra | korpus-besar |
| 1020 | Alcatraz is not like any other prison in the United States. | Alcatraz is not like any other prison in the United States. | korpus-besar |
| 1021 | 독방을 쓴다 to an individual cell. | dokbangeul sseunda to an individual cell. | korpus-besar |
| 1022 | l don't have good conduct programs. | l don't have good conduct programs. | korpus-besar |
| 1023 | I do not have inmate councils. | I do not have inmate councils. | korpus-besar |
| 1024 | Inmates have no say in what they do. | Inmates have no say in what they do. | korpus-besar |
| 1025 | They do as they're told. | They do as they're told. | korpus-besar |
| 1026 | to have newspapers or magazines carrying news. | to have newspapers or magazines carrying news. | korpus-besar |
| 1027 | 오늘부터 From this day on, | oneulbuteo From this day on, | korpus-besar |
| 1028 | your world will be everything that happens in this building. | your world will be everything that happens in this building. | korpus-besar |
| 1029 | You will shower twice a week. | You will shower twice a week. | korpus-besar |
| 1030 | You will cut your hair once a month. | You will cut your hair once a month. | korpus-besar |
| 1031 | 특권도 있어 말할 수 있고 일할 수 있다 You can talk. | teukgwondo isseo malhal su itgo ilhal su itda You can talk. | korpus-besar |
| 1032 | You can work. | You can work. | korpus-besar |
| 1033 | Other institutions hand out work, | Other institutions hand out work, | korpus-besar |
| 1034 | I promise you it's a privilege that you'll want. | I promise you it's a privilege that you'll want. | korpus-besar |
| 1035 | Visitors - you're allowed two a month. | Visitors - you're allowed two a month. | korpus-besar |
| 1036 | 여기나 연방 감옥에 있었던 전과자는 면회 금지다 All names that you submit will be carefully checked by the FBI. | yeogina yeonbang gamoge isseotdeon jeongwajaneun myeonhoe geumji da All names that you submit will be carefully checked by the FBI. | korpus-besar |
| 1037 | What names do you have in mind? | What names do you have in mind? | korpus-besar |
| 1038 | Family members? | Family members? | korpus-besar |
| 1039 | Alcatraz is a maximum security prison | Alcatraz is a maximum security prison | korpus-besar |
| 1040 | with very few privileges. | with very few privileges. | korpus-besar |
| 1041 | but we make good prisoners. | but we make good prisoners. | korpus-besar |
| 1042 | Burglary, armed robbery, | Burglary, armed robbery, | korpus-besar |
| 1043 | You've escaped from quite a few prisons, haven't you? | You've escaped from quite a few prisons, haven't you? | korpus-besar |
| 1044 | 그래서 여기로 보내진 거야 That's why you're here. | geuraeseo yeogiro bonaejin geo ya That' s why you' re here. | korpus-besar |
| 1045 | Alcatraz was built to keep all the rotten eggs in one basket. | Alcatraz was built to keep all the rotten eggs in one basket. | korpus-besar |
| 1046 | I was specially chosen | I was specially chosen | korpus-besar |
| 1047 | to ensure that the stink from the basket does not escape. | to ensure that the stink from the basket does not escape. | korpus-besar |
| 1048 | Since l've been warden some have tried to escape. | Since l've been warden some have tried to escape. | korpus-besar |
| 1049 | Most have been recaptured. | Most have been recaptured. | korpus-besar |
| 1050 | or drowned in the bay. | or drowned in the bay. | korpus-besar |
| 1051 | 앞으로도 없을 거고 And no one ever will. | apeurodo eopseul geo go And no one ever will. | korpus-besar |
| 1052 | Even to bed together. | Even to bed together. | korpus-besar |
| 1053 | That way we sleep nice-nice together. | That way we sleep nice-nice together. | korpus-besar |
| 1054 | 좋은 곳이지, 애틀랜타 | joeun gosiji, aeteulraenta | korpus-besar |
| 1055 | 난 새 파트너를 찾고 있어 | nan sae pateuneoreul chatgo isseo | korpus-besar |
| 1056 | You don't understand. | You don't understand. | korpus-besar |
| 1057 | Why don't you show her what you can do? | Why don't you show her what you can do? | korpus-besar |
| 1058 | What you want, boy? | What you want, boy? | korpus-besar |
| 1059 | The bull sent me down here to work. | The bull sent me down here to work. | korpus-besar |
| 1060 | 영어로 쓴 거라면. | yeongeoro sseun geo ramyeon. | korpus-besar |
| 1061 | 딴 사람들도 울프처럼 대할 건가? | ttan saramdeuldo ulpeucheoreom daehal geonga? | korpus-besar |
| 1062 | You treat them all like Wolf? | You treat them all like Wolf? | korpus-besar |
| 1063 | You'll take that caft to the cells. | You'll take that caft to the cells. | korpus-besar |
| 1064 | 죄수들은 여기 못 들어오나? | joesudeureun yeogi mot deureoona? | korpus-besar |
| 1065 | You see any chairs? | You see any chairs? | korpus-besar |
| 1066 | How come? | How come? | korpus-besar |
| 1067 | 여긴 바위니까, 친구 뭐든 할 수 있어. | yeogin bawi nikka, chingu mwo deun hal su isseo. | korpus-besar |
| 1068 | They don't want you doing anything here, but time. | They don't want you doing anything here, but time. | korpus-besar |
| 1069 | 여기 오면 사람에 따라 달라져 It either brings out your strength, | yeogi omyeon sarame ttara dalrajyeo It either brings out your strength, | korpus-besar |
| 1070 | when two dudes started hassling me. | when two dudes started hassling me. | korpus-besar |
| 1071 | That was their first mistake. | That was their first mistake. | korpus-besar |
| 1072 | That was their second mistake. | That was their second mistake. | korpus-besar |
| 1073 | That was the last mistake they ever made. | That was the last mistake they ever made. | korpus-besar |
| 1074 | 정당방위로 항소했어야지 Seems like you could have pleaded self-defence. | jeongdangbangwiro hangsohaesseoyaji Seems like you could have pleaded self- defence. | korpus-besar |
| 1075 | The dudes were white, man, | The dudes were white, man, | korpus-besar |
| 1076 | When I arrived they put me in one of those dark cells in D-block. | When I arrived they put me in one of those dark cells in D-block. | korpus-besar |
| 1077 | 난 미쳐버렸고 암실에서 나오려고 아킬레스건을 잘라버렸어 After a while, I went stir crazy. | nan michyeobeoryeotgo am sireseo naoryeogo akilreseugeoneul jalrabeoryeosseo After a while, I went stir crazy. | korpus-besar |
| 1078 | Sliced my Achilles' tendon to get out. | Sliced my Achilles' tendon to get out. | korpus-besar |
| 1079 | Tell me something, you through killing white guys? | Tell me something, you through killing white guys? | korpus-besar |
| 1080 | What's your name, man? | What's your name, man? | korpus-besar |
| 1081 | See you later. | See you later. | korpus-besar |
| 1082 | Magazine? | Magazine? | korpus-besar |
| 1083 | I'm Bugsy. | I'm Bugsy. | korpus-besar |
| 1084 | I haven't seen a new guy in six months. | I haven't seen a new guy in six months. | korpus-besar |
| 1085 | How are the Brooklyn Dodgers doing? | How are the Brooklyn Dodgers doing? | korpus-besar |
| 1086 | Warden don't allow books in these cells. | Warden don't allow books in these cells. | korpus-besar |
| 1087 | Because there's no light in them. | Because there's no light in them. | korpus-besar |
| 1088 | 책을 읽을 수 있는 놈들한테나 가 | chaegeul ilgeul su itneun nomdeulhantena ga | korpus-besar |
| 1089 | What's the flower? | What's the flower? | korpus-besar |
| 1090 | That's something inside me | That's something inside me | korpus-besar |
| 1091 | 울프를 때렸잖아 가만있지 않을 거야 | ulpeureul ttaeryeotjana gamanitji aneul geo ya | korpus-besar |
| 1092 | 어딜 가나, 흰둥이? | eodil gana, huindungi? | korpus-besar |
| 1093 | Where you going, cracker? | Where you going, cracker? | korpus-besar |
| 1094 | 이 계단에 특별한 의미라도 있나? | i gyedane teukbyeolhan uimi rado itna? | korpus-besar |
| 1095 | Something special about those steps? | Something special about those steps? | korpus-besar |
| 1096 | The higher you sit, the more status you got. | The higher you sit, the more status you got. | korpus-besar |
| 1097 | 왕 놀이 게임이야 재미로 하는 게 아니지 | wang nori geimiya jaemiro haneun ge aniji | korpus-besar |
| 1098 | except here we don't play for fun, man. | except here we don't play for fun, man. | korpus-besar |
| 1099 | And you're king? | And you're king? | korpus-besar |
| 1100 | Now, I figure there's two reasons | Now, I figure there's two reasons | korpus-besar |
| 1101 | 겁쟁이거나 검둥이를 싫어하거나 Either you're too scared, | geopjaengi geona geomdungireul sireohageona Either you' re too scared, | korpus-besar |
| 1102 | or you just hate niggers. | or you just hate niggers. | korpus-besar |
| 1103 | Now, which is it, boy? | Now, which is it, boy? | korpus-besar |
| 1104 | 난 그냥 검둥이를 싫어해 I just hate niggers. | nan geunyang geomdungireul sireohae I just hate niggers. | korpus-besar |
| 1105 | 성공한 사람은 없어 No one's ever made it. | seonggonghan sarameun eopseo No one' s ever made it. | korpus-besar |
| 1106 | Everyone has looked for a way, but there ain't any. | Everyone has looked for a way, but there ain't any. | korpus-besar |
| 1107 | See those hacks? | See those hacks? | korpus-besar |
| 1108 | Most joints have one hack for every seven cons. | Most joints have one hack for every seven cons. | korpus-besar |
| 1109 | You start shitting at night instead of in the morning, | You start shitting at night instead of in the morning, | korpus-besar |
| 1110 | 그래도 어쨌든 시도해 보겠다면 Let's say you're going to try it anyway. | geuraedo eojjaetdeun sidohae bogetdamyeon Let' s say you' re going to try it anyway. | korpus-besar |
| 1111 | First, you've got to get out of the cell. | First, you've got to get out of the cell. | korpus-besar |
| 1112 | set in a steel tube with extra steel poured in. | set in a steel tube with extra steel poured in. | korpus-besar |
| 1113 | 젠장 Shit. | jenjang Shit. | korpus-besar |
| 1114 | See that water? | See that water? | korpus-besar |
| 1115 | It's over a mile swim to land. | It's over a mile swim to land. | korpus-besar |
| 1116 | And the water's so cold it will numb your arms in minutes. | And the water's so cold it will numb your arms in minutes. | korpus-besar |
| 1117 | Even if you are a good swimmer, you won't have time to make it. | Even if you are a good swimmer, you won't have time to make it. | korpus-besar |
| 1118 | 하나의 거대한 점호라고 | hanaui geodaehan jeomho rago | korpus-besar |
| 1119 | one long count. | one long count. | korpus-besar |
| 1120 | the bulls count us, and the king bulls count the counts. | the bulls count us, and the king bulls count the counts. | korpus-besar |
| 1121 | Everybody in! | Everybody in! | korpus-besar |
| 1122 | I'm assigning you a permanent job. | I'm assigning you a permanent job. | korpus-besar |
| 1123 | It's a paying job. | It's a paying job. | korpus-besar |
| 1124 | Well, I always knew crime would pay. | Well, I always knew crime would pay. | korpus-besar |
| 1125 | It passes the nights. | It passes the nights. | korpus-besar |
| 1126 | Aren't you afraid they'll shake down your cell? | Aren't you afraid they'll shake down your cell? | korpus-besar |
| 1127 | 그렇게 절실한 거라면 모험할 가치가 있지 I guess anything you want bad enough is worth the chance. | geureoke jeolsilhan geo ramyeon moheomhal gachiga itji I guess anything you want bad enough is worth the chance. | korpus-besar |
| 1128 | Including busting out? | Including busting out? | korpus-besar |
| 1129 | 어쩌면 길이 있을지도 몰라 머리 위에 Hey, maybe there's a way out. | eojjeomyeon giri isseuljido molra meori wie Hey, maybe there' s a way out. | korpus-besar |
| 1130 | It's on top of your head. | It's on top of your head. | korpus-besar |
| 1131 | The ventilator shafts on top of our block. | The ventilator shafts on top of our block. | korpus-besar |
| 1132 | Summer's coming on. | Summer's coming on. | korpus-besar |
| 1133 | Weather here is as crazy as The Rock. | Weather here is as crazy as The Rock. | korpus-besar |
| 1134 | Mark Twain wrote that the coldest winter he ever spent | Mark Twain wrote that the coldest winter he ever spent | korpus-besar |
| 1135 | was a summer in San Francisco. | was a summer in San Francisco. | korpus-besar |
| 1136 | Wolf's coming at you. | Wolf's coming at you. | korpus-besar |
| 1137 | 그만 해 Break off! | geuman hae Break off! | korpus-besar |
| 1138 | Drop it, Wolf! | Drop it, Wolf! | korpus-besar |
| 1139 | You like D-block, Wolf? | You like D-block, Wolf? | korpus-besar |
| 1140 | 좋아해야 할 거야 You better, because you're gonna rot there for a long time. | joahaeya hal geo ya You better, because you' re gonna rot there for a long time. | korpus-besar |
| 1141 | Look, he came at me. | Look, he came at me. | korpus-besar |
| 1142 | When I get out, you're dead. | When I get out, you're dead. | korpus-besar |
| 1143 | 소장님은 죄수가 싸우는 걸 싫어하신다 | sojangnimeun joesuga ssauneun geol sireohasinda | korpus-besar |
| 1144 | Don't like 'em stinking up their cells, either. | Don't like 'em stinking up their cells, either. | korpus-besar |
| 1145 | 네 방으로 돌아가 Go on back to your cell. | ne bangeuro doraga Go on back to your cell. | korpus-besar |
| 1146 | 알카트라스에 온 걸 환영한다 Welcome to Alcatraz. | alkateuraseue on geol hwanyeonghanda Welcome to Alcatraz. | korpus-besar |
| 1147 | Come out in front and say hello. | Come out in front and say hello. | korpus-besar |
| 1148 | 걱정 마, 손 씻었어 Don't worry. | geokjeong ma, son ssiseosseo Don' t worry. | korpus-besar |
| 1149 | How you doing, neighbour? | How you doing, neighbour? | korpus-besar |
| 1150 | 난 찰리 버츠야 I'm Charley Butts. | nan chalri beocheuya I' m Charley Butts. | korpus-besar |
| 1151 | Smallest cell I ever been in. | Smallest cell I ever been in. | korpus-besar |
| 1152 | 아니, 난 독방은 질색이야 I don't like living alone here. | ani, nan dokbangeun jilsaegiya I don' t like living alone here. | korpus-besar |
| 1153 | You'll get used to that, too. | You'll get used to that, too. | korpus-besar |
| 1154 | Yard time! | Yard time! | korpus-besar |
| 1155 | I got him next to me. | I got him next to me. | korpus-besar |
| 1156 | Charley's butt? | Charley's butt? | korpus-besar |
| 1157 | Charley Butts. | Charley Butts. | korpus-besar |
| 1158 | Al Capone. | Al Capone. | korpus-besar |
| 1159 | Thought you were dead. | Thought you were dead. | korpus-besar |
| 1160 | I'll never die. | I'll never die. | korpus-besar |
| 1161 | 나도 혼자 배웠어 내일 한판 하자고. | nado honja baewosseo naeil hanpan hajago. | korpus-besar |
| 1162 | I just learned myself. | I just learned myself. | korpus-besar |
| 1163 | We'll play tomorrow. | We'll play tomorrow. | korpus-besar |
| 1164 | See you later, kid. | See you later, kid. | korpus-besar |
| 1165 | I don't believe l just met Al Capone. | I don't believe l just met Al Capone. | korpus-besar |
| 1166 | 난 박사야 - I'm Doc. | nan baksa ya - I' m Doc. | korpus-besar |
| 1167 | 모두 들어가 Inside. | modu deureoga Inside. | korpus-besar |
| 1168 | Everybody in. | Everybody in. | korpus-besar |
| 1169 | Yes, sir? | Yes, sir? | korpus-besar |
| 1170 | What's the reason? | What's the reason? | korpus-besar |
| 1171 | You're deputy warden. | You're deputy warden. | korpus-besar |
| 1172 | When do you want the suspension to begin? | When do you want the suspension to begin? | korpus-besar |
| 1173 | It's not a suspension. | It's not a suspension. | korpus-besar |
| 1174 | Painting privileges have been removed. | Painting privileges have been removed. | korpus-besar |
| 1175 | 나에겐 그림뿐인데! | naegen geurimppuninde! | korpus-besar |
| 1176 | 미안합니다, 박사 I'm sorry, Doc. | mianhapnida, baksa I' m sorry, Doc. | korpus-besar |
| 1177 | I think there's something wrong with him. | I think there's something wrong with him. | korpus-besar |
| 1178 | I'd keep my eye on Doc. | I'd keep my eye on Doc. | korpus-besar |
| 1179 | He seems pretty upset. | He seems pretty upset. | korpus-besar |
| 1180 | 새 테이블을 만들려면 도끼가 필요해요 I need a hatchet. | sae teibeureul mandeulryeomyeon dokkiga piryohaeyo I need a hatchet. | korpus-besar |
| 1181 | Mr Zimmerman! | Mr Zimmerman! | korpus-besar |
| 1182 | 이 녀석을 데리고 나가! | i nyeoseogeul derigo naga! | korpus-besar |
| 1183 | 당장 끌고 나가! | dangjang kkeulgo naga! | korpus-besar |
| 1184 | 자리로 돌아가 Get back to work. | jariro doraga Get back to work. | korpus-besar |
| 1185 | 자, 보고서에 이걸 첨부하시오 Here. | ja, bogoseoe igeol cheombuhasio Here. | korpus-besar |
| 1186 | Put that in your report. | Put that in your report. | korpus-besar |
| 1187 | What were you doing back there, boy? | What were you doing back there, boy? | korpus-besar |
| 1188 | '보이스 라이프' 있어 쭉쭉빵빵한 여왕들이 나오지 | ' boiseu raipeu' isseo jjukjjukppangppanghan yeowangdeuri naoji | korpus-besar |
| 1189 | I know some queens who fight over it every month. | I know some queens who fight over it every month. | korpus-besar |
| 1190 | 박사 얘기 들었어 | baksa yaegi deureosseo | korpus-besar |
| 1191 | Somebody took away his painting privileges. | Somebody took away his painting privileges. | korpus-besar |
| 1192 | 모리스 Morris. | moriseu Morris. | korpus-besar |
| 1193 | I hear there was an accident in one of the shops. | I hear there was an accident in one of the shops. | korpus-besar |
| 1194 | Accident? | Accident? | korpus-besar |
| 1195 | Yeah, someone didn't like what he was painting, | Yeah, someone didn't like what he was painting, | korpus-besar |
| 1196 | so someone won't let him paint. | so someone won't let him paint. | korpus-besar |
| 1197 | Someone should have warned Doc to be careful what he paints. | Someone should have warned Doc to be careful what he paints. | korpus-besar |
| 1198 | I think you're absolutely right, sir. | I think you're absolutely right, sir. | korpus-besar |
| 1199 | 어떤 좀팽이가 열 받을지도 모르니까요 | eotteon jom paengiga yeol badeuljido moreunikkayo | korpus-besar |
| 1200 | that some asshole will be offended, isn't there? | that some asshole will be offended, isn't there? | korpus-besar |
| 1201 | Back in line. | Back in line. | korpus-besar |
| 1202 | 이게 누구야, 앵글린 형제 Well, well. | ige nugu ya, aenggeulrin hyeongje Well, well. | korpus-besar |
| 1203 | If it isn't the Anglins. | If it isn't the Anglins. | korpus-besar |
| 1204 | What are you guys doing, just dropping by? | What are you guys doing, just dropping by? | korpus-besar |
| 1205 | Not long. | Not long. | korpus-besar |
| 1206 | Why The Rock? | Why The Rock? | korpus-besar |
| 1207 | 애틀랜타 감옥 벽을 뛰어넘다 문제가 생겼어 | aeteulraenta gamok byeogeul ttwieoneomda munjega saenggyeosseo | korpus-besar |
| 1208 | Yeah, that do present problems. | Yeah, that do present problems. | korpus-besar |
| 1209 | They shipped us to Leavenworth. | They shipped us to Leavenworth. | korpus-besar |
| 1210 | But we didn't like their accommodations, either. | But we didn't like their accommodations, either. | korpus-besar |
| 1211 | Warden said he knew just the place for us. | Warden said he knew just the place for us. | korpus-besar |
| 1212 | Is it true no one's ever bust out of here? | Is it true no one's ever bust out of here? | korpus-besar |
| 1213 | It's opening up all kinds of new doors. | It's opening up all kinds of new doors. | korpus-besar |
| 1214 | Some birthday. | Some birthday. | korpus-besar |
| 1215 | 꿈에 그리던 샌프란시스코를 이렇게 보게 될 줄이야 I always wanted to see San Francisco. | kkume geurideon saenpeuransiseukoreul ireoke boge doel juriya I always wanted to see San Francisco. | korpus-besar |
| 1216 | Never thought it'd be like this. | Never thought it'd be like this. | korpus-besar |
| 1217 | What'd you get sent to the rock for? | What'd you get sent to the rock for? | korpus-besar |
| 1218 | 차를 분해해서 부품을 팔다가 주립 감옥에 갔어 I'd sell the parts. | chareul bunhaehaeseo bupumeul paldaga jurip gamoge gasseo I' d sell the parts. | korpus-besar |
| 1219 | Got sent to the state pen. | Got sent to the state pen. | korpus-besar |
| 1220 | Not exactly. | Not exactly. | korpus-besar |
| 1221 | So when I got out, l went back, and stole his car. | So when I got out, l went back, and stole his car. | korpus-besar |
| 1222 | Unfortunately, l drove it across the state line, | Unfortunately, l drove it across the state line, | korpus-besar |
| 1223 | Butts, you got a visitor. | Butts, you got a visitor. | korpus-besar |
| 1224 | 안녕하세요, 아버지 Hello, father. | annyeonghaseyo, abeoji Hello, father. | korpus-besar |
| 1225 | I was afraid you wouldn't let me. | I was afraid you wouldn't let me. | korpus-besar |
| 1226 | Your mama's going to die. | Your mama's going to die. | korpus-besar |
| 1227 | Charley? | Charley? | korpus-besar |
| 1228 | You cannot discuss institution rules. | You cannot discuss institution rules. | korpus-besar |
| 1229 | This is my personal life! | This is my personal life! | korpus-besar |
| 1230 | You getting a kick out of it? | You getting a kick out of it? | korpus-besar |
| 1231 | 사랑해요, 찰리 | saranghaeyo, chalri | korpus-besar |
| 1232 | Hey, Frank. | Hey, Frank. | korpus-besar |
| 1233 | If you try to get out, I want in. | If you try to get out, I want in. | korpus-besar |
| 1234 | Mystery mounds. | Mystery mounds. | korpus-besar |
| 1235 | We always have mystery mounds on Wednesday. | We always have mystery mounds on Wednesday. | korpus-besar |
| 1236 | I can't taste it. | I can't taste it. | korpus-besar |
| 1237 | 감옥 벽이 아주 낡았어 This cell block's really getting old. | gamok byeogi aju nalgasseo This cell block' s really getting old. | korpus-besar |
| 1238 | The moist air corrodes the concrete. | The moist air corrodes the concrete. | korpus-besar |
| 1239 | I took a nail clipper, and dug around the grille at the back of the cell. | I took a nail clipper, and dug around the grille at the back of the cell. | korpus-besar |
| 1240 | to the top of the cell block and maybe onto the roof. | to the top of the cell block and maybe onto the roof. | korpus-besar |
| 1241 | How will we hide the hole? | How will we hide the hole? | korpus-besar |
| 1242 | We tear the ads from magazines. | We tear the ads from magazines. | korpus-besar |
| 1243 | make cardboard, paint grilles on that, and put it in the hole, | make cardboard, paint grilles on that, and put it in the hole, | korpus-besar |
| 1244 | 수건이나 가운 같은 걸 걸어 두면 잘 안 보일 거야 | sugeonina gaun gateun geol georeo dumyeon jal an boil geo ya | korpus-besar |
| 1245 | maybe partially obscure it with a towel or whatever. | maybe partially obscure it with a towel or whatever. | korpus-besar |
| 1246 | I've ordered an accordion to put in front of my hole. | I've ordered an accordion to put in front of my hole. | korpus-besar |
| 1247 | They'll know we're gone at the next count. | They'll know we're gone at the next count. | korpus-besar |
| 1248 | We'll leave at night, so they won't know till the morning. | We'll leave at night, so they won't know till the morning. | korpus-besar |
| 1249 | make them out of plaster or cardboard or whatever. | make them out of plaster or cardboard or whatever. | korpus-besar |
| 1250 | Put them in the bunks, the guards won't know. | Put them in the bunks, the guards won't know. | korpus-besar |
| 1251 | You work in the barbershop. | You work in the barbershop. | korpus-besar |
| 1252 | How do we cross the bay? | How do we cross the bay? | korpus-besar |
| 1253 | You work in the clothing shop. | You work in the clothing shop. | korpus-besar |
| 1254 | You're gonna steal some raincoats and some contact cement. | You're gonna steal some raincoats and some contact cement. | korpus-besar |
| 1255 | I read how to do it in Popular Mechanics. | I read how to do it in Popular Mechanics. | korpus-besar |
| 1256 | They'll think we're going to Frisco. | They'll think we're going to Frisco. | korpus-besar |
| 1257 | 벽을 팔 동안 서로 보초를 서야지 | byeogeul pal dongan seoro bochoreul seoyaji | korpus-besar |
| 1258 | I'll stand guard while you dig. | I'll stand guard while you dig. | korpus-besar |
| 1259 | What are our chances? | What are our chances? | korpus-besar |
| 1260 | Keep an eye out. | Keep an eye out. | korpus-besar |
| 1261 | 누가 지었는지 바위라고 이름 한번 잘 지었어 | nuga jieotneunji bawi rago ireum hanbeon jal jieosseo | korpus-besar |
| 1262 | Whoever named this place The Rock wasn't kidding. | Whoever named this place The Rock wasn't kidding. | korpus-besar |
| 1263 | Hey, guard. | Hey, guard. | korpus-besar |
| 1264 | And I want to work in the kitchen. | And I want to work in the kitchen. | korpus-besar |
| 1265 | I'd like to join the kitchen detail. | I'd like to join the kitchen detail. | korpus-besar |
| 1266 | Can I swap this spoon for another? | Can I swap this spoon for another? | korpus-besar |
| 1267 | Damn right I can cook. | Damn right I can cook. | korpus-besar |
| 1268 | Everybody loved my meatballs. | Everybody loved my meatballs. | korpus-besar |
| 1269 | Did you quit or get fired? | Did you quit or get fired? | korpus-besar |
| 1270 | 남자가 백인이래, 너처럼 He's white. | namjaga baeginirae, neocheoreom He' s white. | korpus-besar |
| 1271 | just like you. | just like you. | korpus-besar |
| 1272 | 감방 안에서 금속 두 개를 용접하는 거 가능한가? | gambang aneseo geumsok du gaereul yongjeophaneun geo ganeunghanga? | korpus-besar |
| 1273 | 파는 도구, 찌르는 도구? | paneun dogu, jjireuneun dogu? | korpus-besar |
| 1274 | Digging. | Digging. | korpus-besar |
| 1275 | It ain't easy, but I could show you. | It ain't easy, but I could show you. | korpus-besar |
| 1276 | There hasn't been a day that l've been on this rock | There hasn't been a day that l've been on this rock | korpus-besar |
| 1277 | If l'd known, l'd have slashed my throat instead of my tendon. | If l'd known, l'd have slashed my throat instead of my tendon. | korpus-besar |
| 1278 | Hey, Litmus, can you get me a dime? | Hey, Litmus, can you get me a dime? | korpus-besar |
| 1279 | No problem. | No problem. | korpus-besar |
| 1280 | Cost you an extra five. | Cost you an extra five. | korpus-besar |
| 1281 | Hey, Frank, what's burning? | Hey, Frank, what's burning? | korpus-besar |
| 1282 | Hey, Spoof, what's for breakfast? | Hey, Spoof, what's for breakfast? | korpus-besar |
| 1283 | I smell something burning. | I smell something burning. | korpus-besar |
| 1284 | I don't smell anything. | I don't smell anything. | korpus-besar |
| 1285 | 기분 탓이겠지 철야 근무하면 몸이 축난다니까 | gibun tasigetji cheorya geunmuhamyeon momi chuknandanikka | korpus-besar |
| 1286 | 그럼 제 처지가 되어 보시죠 Try it from my side. | geureom je cheojiga doeeo bosijyo Try it from my side. | korpus-besar |
| 1287 | 철망이 철재 두 개에 용접이 되어 있다고? | cheolmangi cheoljae du gaee yongjeobi doeeo itdago? | korpus-besar |
| 1288 | The grille's welded on two-hook anchors? | The grille's welded on two-hook anchors? | korpus-besar |
| 1289 | If I get a wedge I may be able to knock those anchors loose. | If I get a wedge I may be able to knock those anchors loose. | korpus-besar |
| 1290 | This might just be what l'm looking for. | This might just be what l'm looking for. | korpus-besar |
| 1291 | But it won't get through the metal detector. | But it won't get through the metal detector. | korpus-besar |
| 1292 | Morris, hold it. | Morris, hold it. | korpus-besar |
| 1293 | 숨길 거라면 왜 그냥 갖고 탐지기를 지나가겠습니까? | sumgil geo ramyeon wae geunyang gatgo tamjigireul jinagagetseupnikka? | korpus-besar |
| 1294 | Why would l try to take metal through a detector? | Why would l try to take metal through a detector? | korpus-besar |
| 1295 | Move it. | Move it. | korpus-besar |
| 1296 | Why did you order this stuff? | Why did you order this stuff? | korpus-besar |
| 1297 | 화가 타입이 아닌데 You wouldn't know talent if it looked you in the face. | hwaga taibi aninde You wouldn' t know talent if it looked you in the face. | korpus-besar |
| 1298 | 네 얼굴은 아무리 살펴봐도 싹수가 노래 | ne eolgureun amuri salpyeobwado ssaksuga norae | korpus-besar |
| 1299 | 프랭크 Frank. | peuraengkeu Frank. | korpus-besar |
| 1300 | What are you painting? | What are you painting? | korpus-besar |
| 1301 | If you're using flesh-coloured paint, you better paint a portrait. | If you're using flesh-coloured paint, you better paint a portrait. | korpus-besar |
| 1302 | Morris go to sleep early tonight? | Morris go to sleep early tonight? | korpus-besar |
| 1303 | 깊이 잠들었나? | gipi jamdeureotna? | korpus-besar |
| 1304 | Yeah, what's up? | Yeah, what's up? | korpus-besar |
| 1305 | I saw the ventilator shart to the roof, but I can't reach it. | I saw the ventilator shart to the roof, but I can't reach it. | korpus-besar |
| 1306 | How are you all coming? | How are you all coming? | korpus-besar |
| 1307 | The hole's done, but l'm just starting the dummy. | The hole's done, but l'm just starting the dummy. | korpus-besar |
| 1308 | I ain't doing too good. | I ain't doing too good. | korpus-besar |
| 1309 | Tonight, John and I will go up. | Tonight, John and I will go up. | korpus-besar |
| 1310 | You get those raincoats, might as well start hauling them up. | You get those raincoats, might as well start hauling them up. | korpus-besar |
| 1311 | I'll wear one back from the shop each day. | I'll wear one back from the shop each day. | korpus-besar |
| 1312 | There's a different hack there in the afternoon. | There's a different hack there in the afternoon. | korpus-besar |
| 1313 | 올려 줘 Give me a boost. | olryeo jwo Give me a boost. | korpus-besar |
| 1314 | The bars feel pretty solid. | The bars feel pretty solid. | korpus-besar |
| 1315 | There seems to be a metal hood riveted onto higher uprights. | There seems to be a metal hood riveted onto higher uprights. | korpus-besar |
| 1316 | There's an electrical outlet here. | There's an electrical outlet here. | korpus-besar |
| 1317 | 모터와 드릴과 손전등만 있다면 만사 해결인데 | moteowa deurilgwa sonjeondeungman itdamyeon mansa haegyeorinde | korpus-besar |
| 1318 | 전기 코드와 드릴을 빼 줄 수 있어? | jeongi kodeuwa deurireul ppae jul su isseo? | korpus-besar |
| 1319 | Can you get me an extension cord and a drill bit from the shop? | Can you get me an extension cord and a drill bit from the shop? | korpus-besar |
| 1320 | 시간 됐다, 감방으로 돌아가 | sigan dwaetda, gambangeuro doraga | korpus-besar |
| 1321 | Back to the cells. | Back to the cells. | korpus-besar |
| 1322 | Are you crazy? | Are you crazy? | korpus-besar |
| 1323 | Hold it, Morris. | Hold it, Morris. | korpus-besar |
| 1324 | Want to look at one of those cases. | Want to look at one of those cases. | korpus-besar |
| 1325 | Try this one. | Try this one. | korpus-besar |
| 1326 | Let's open it up. | Let's open it up. | korpus-besar |
| 1327 | Give me a boost. | Give me a boost. | korpus-besar |
| 1328 | My cardboard grille keeps slipping out. | My cardboard grille keeps slipping out. | korpus-besar |
| 1329 | Put some contact cement around the edges. | Put some contact cement around the edges. | korpus-besar |
| 1330 | 뗏목하고 구명조끼는? | ttetmokhago gumyeongjokkineun? | korpus-besar |
| 1331 | 화요일 밤에 결행한다 Tuesday night, we go. | hwayoil bame gyeolhaenghanda Tuesday night, we go. | korpus-besar |
| 1332 | What's that for? | What's that for? | korpus-besar |
| 1333 | Just thinking about Doc. | Just thinking about Doc. | korpus-besar |
| 1334 | They meant a lot to Doc. | They meant a lot to Doc. | korpus-besar |
| 1335 | To me, too. | To me, too. | korpus-besar |
| 1336 | 이건 규칙 위반이다, 모리스 알고 있지? | igeon gyuchik wibanida, moriseu algo itji? | korpus-besar |
| 1337 | Get the medic. | Get the medic. | korpus-besar |
| 1338 | Goodbye. | Goodbye. | korpus-besar |
| 1339 | 감방 수색이다 Shakedown. | gambang susaegida Shakedown. | korpus-besar |
| 1340 | Take a seat. | Take a seat. | korpus-besar |
| 1341 | You'll get better. | You'll get better. | korpus-besar |
| 1342 | 실례 Excuse me. | silrye Excuse me. | korpus-besar |
| 1343 | That's one of the benefits of Alcatraz. | That's one of the benefits of Alcatraz. | korpus-besar |
| 1344 | Has Morris been doing anything unusual? | Has Morris been doing anything unusual? | korpus-besar |
| 1345 | 가끔 밤 늦게까지 버츠와 속닥거립니다 Split them up. | gakkeum bam neutgekkaji beocheuwa sokdak georipnida Split them up. | korpus-besar |
| 1346 | Move Morris. | Move Morris. | korpus-besar |
| 1347 | I missed you, Morris. | I missed you, Morris. | korpus-besar |
| 1348 | I missed you so much, l got a present for you. | I missed you so much, l got a present for you. | korpus-besar |
| 1349 | 당장 제자리로 돌아가! | dangjang jejariro doraga! | korpus-besar |
| 1350 | Get your ass back there. | Get your ass back there. | korpus-besar |
| 1351 | Well, l'm not going to give him the chance. | Well, l'm not going to give him the chance. | korpus-besar |
| 1352 | We'll meet on top as soon as the lights are out. | We'll meet on top as soon as the lights are out. | korpus-besar |
| 1353 | Where you going, Wolfie? | Where you going, Wolfie? | korpus-besar |
| 1354 | I'm just going for a walk. | I'm just going for a walk. | korpus-besar |
| 1355 | After six months in the hole, | After six months in the hole, | korpus-besar |
| 1356 | Let's go. | Let's go. | korpus-besar |
| 1357 | Butts, God damn it. | Butts, God damn it. | korpus-besar |
| 1358 | Can't risk tearing this gear, what's left of it. | Can't risk tearing this gear, what's left of it. | korpus-besar |
| 1359 | Watch the barbed wire. | Watch the barbed wire. | korpus-besar |
| 1360 | It's moving day. | It's moving day. | korpus-besar |
| 1361 | I said, get up, Morris. | I said, get up, Morris. | korpus-besar |
| 1362 | I said get. | I said get. | korpus-besar |
| 1363 | 경사, 뭘 찾았나? | gyeongsa, mwol chajatna? | korpus-besar |
| 1364 | What have you got? | What have you got? | korpus-besar |
| 1365 | Photos and a notebook of Clarence Anglin's. | Photos and a notebook of Clarence Anglin's. | korpus-besar |
| 1366 | If that was important they wouldn't have lost it. | If that was important they wouldn't have lost it. | korpus-besar |
| 1367 | Warden, I just got a message from the Director. | Warden, I just got a message from the Director. | korpus-besar |
| 1368 | He wants you in Washington. | He wants you in Washington. | korpus-besar |
| 1369 | Do chrysanthemums grow on this island? | Do chrysanthemums grow on this island? | korpus-besar |
| 1370 | 그냥 궁금해서 The tides were mild and the fog light last night. | geunyang gunggeumhaeseo The tides were mild and the fog light last night. | korpus-besar |
| 1371 | I wonder if they made it. | I wonder if they made it. | korpus-besar |
| 1372 | 알겠습니다 Yes, sir. | algetseupnida Yes, sir. | korpus-besar |
| 1373 | 수사관들은 시신을 찾을 거라고 장담했으나 찾지 못했다 | susagwandeureun sisineul chajeul geo rago jangdamhaesseuna chatji mothaetda | korpus-besar |
| 1374 | 우리말을 하는 줄은 몰랐소 존스 박사 | urimareul haneun jureun molratso jonseu baksa | korpus-besar |
| 1375 | 특별한 경우라서 | teukbyeolhan gyeongu raseo | korpus-besar |
| 1376 | 그래, 사실이오? | geurae, sasirio? | korpus-besar |
| 1377 | '누르하치'를 찾았다는 게? | ' nureuhachi'reul chajatdaneun ge? | korpus-besar |
| 1378 | 어젯밤 아들까지 보낼 정도였으면 말이오 | eojetbam adeulkkaji bonael jeongdoyeosseumyeon mario | korpus-besar |
| 1379 | 죽일 수도 있었소 | jugil sudo isseotso | korpus-besar |
| 1380 | 소개 안 시켜줘요? | sogae an sikyeojwoyo? | korpus-besar |
| 1381 | 여긴 윌리 스콧 저쪽은 인디아나 존스 | yeogin wilri seukot jeojjogeun indiana jonseu | korpus-besar |
| 1382 | 고고학자는 마라나 찾는 괴상한 사람인 줄 알았는데요 | gogohakjaneun marana chatneun goesanghan saramin jul aratneundeyo | korpus-besar |
| 1383 | 존스 박사가 찾아준 누르하치를 막 넘겨받으려던 참이었지 | jonseu baksaga chajajun nureuhachireul mak neomgyeo badeuryeodeon chamieotji | korpus-besar |
| 1384 | 누르하치가 누구? | nureuhachiga nugu? | korpus-besar |
| 1385 | 먼저 약속한 것부터 넘기시지 안 그러면. | meonjeo yaksokhan geotbuteo neomgisiji an geureomyeon. | korpus-besar |
| 1386 | 이게 아니지, 라오 다이아몬드였을 텐데? | ige aniji, ra o daiamondeuyeosseul tende? | korpus-besar |
| 1387 | 파리에서 산 건데 구멍을 두 개나 냈어요 | parieseo san geonde gumeongeul du gaena naesseoyo | korpus-besar |
| 1388 | 자, 누르하치를 넘겨 주시지 | ja, nureuhachireul neomgyeo jusiji | korpus-besar |
| 1389 | 이 작은 남자가 누르하치예요? | i jageun namjaga nureuhachi yeyo? | korpus-besar |
| 1390 | 이 안에 청나라의 초대 황제인 누르하치의 유골이 있다 | i ane cheongnaraui chodae hwangjein nureuhachiui yugori itda | korpus-besar |
| 1391 | 자, 다이아몬드를 다시 넘겨주시지 | ja, daiamondeureul dasi neomgyeojusiji | korpus-besar |
| 1392 | 농담이오, 아님 내가 잘못 들은 거요? | nongdamio, anim naega jalmot deureun geo yo? | korpus-besar |
| 1393 | 방금 독약을 마시지 않았소? | banggeum dogyageul masiji anatso? | korpus-besar |
| 1394 | 아주 약효가 좋은 거지 | aju yakhyoga joeun geo ji | korpus-besar |
| 1395 | 맘대로 하시오, 여자는 많으니까 | mamdaero hasio, yeojaneun maneunikka | korpus-besar |
| 1396 | 서비스 만점이로군 | seobiseu manjeomirogun | korpus-besar |
| 1397 | 웨이터가 아니었잖아? | weiteoga anieotjana? | korpus-besar |
| 1398 | 우한은 내 오랜 친구지 게임 안 끝났어, 이리 줘 | uhaneun nae oraen chingu ji geim an kkeutnasseo, iri jwo | korpus-besar |
| 1399 | 괜찮네, 살 수 있어 | gwaenchanne, sal su isseo | korpus-besar |
| 1400 | 함께 많은 여행을 다녔지만 이 궁극적인 여행은 | hamkke maneun yeohaengeul danyeotjiman i gunggeukjeogin yeohaengeun | korpus-besar |
| 1401 | 슬퍼 마시오, 존스 박사 곧 뒤를 따를 테니 | seulpeo masio, jonseu baksa got dwireul ttareul teni | korpus-besar |
| 1402 | 과음하셨군요, 박사님 | gwaeumhasyeotgunyo, baksanim | korpus-besar |
| 1403 | 나 죽기 싫어요 | na jukgi sireoyo | korpus-besar |
| 1404 | 정체가 뭐예요? | jeongchega mwo yeyo? | korpus-besar |
| 1405 | 와, 굉장해요 불시착했어요 | wa, goengjanghaeyo bulsichakhaesseoyo | korpus-besar |
| 1406 | 쇼티 라운드, 달려 | syo ti raundeu, dalryeo | korpus-besar |
| 1407 | 알았어요 단단히 잡으세요 | arasseoyo dandanhi jabeuseyo | korpus-besar |
| 1408 | 아이한테 차를 몰게 해요? | aihante chareul molge haeyo? | korpus-besar |
| 1409 | 사랑은 나중에 하세요 누가 쫓아와요 | sarangeun najunge haseyo nuga jjochawayo | korpus-besar |
| 1410 | 목에 콱 걸려라 | moge kwak geolryeora | korpus-besar |
| 1411 | 좋아, 정 원한다면 | joa, jeong wonhandamyeon | korpus-besar |
| 1412 | 자, 들고 있어요 | ja, deulgo isseoyo | korpus-besar |
| 1413 | 화상에, 손톱까지 부러졌어요! | hwasange, sontopkkaji bureojyeosseoyo! | korpus-besar |
| 1414 | 존스 박사님, 난 웨버라고 부탁한 대로 좌석을 확보했지만 | jonseu baksanim, nan webeo rago butakhan daero jwaseogeul hwakbohaetjiman | korpus-besar |
| 1415 | 닭들과 함께 타게 돼서 좀 불편하실 겁니다 | dakdeulgwa hamkke tage dwaeseo jom bulpyeonhasil geopnida | korpus-besar |
| 1416 | 워낙 급히 구하다 보니 | wonak geuphi guhada boni | korpus-besar |
| 1417 | 혹시 미국에서 온 가수 윌리 양 아닌가요? | hoksi migugeseo on gasu wilri yang aningayo? | korpus-besar |
| 1418 | 잘 있으시오, 라오 | jal isseusio, rao | korpus-besar |
| 1419 | 잘 가시오, 박사 | jal gasio, baksa | korpus-besar |
| 1420 | 사자 조련사라도 되는 줄 알아요? | saja joryeonsa rado doeneun jul arayo? | korpus-besar |
| 1421 | 따라오는 건 좋지만 그만 입 좀 다물겠소, 아가씨? | ttaraoneun geon jochiman geuman ip jom damulgetso, agassi? | korpus-besar |
| 1422 | 내게서 줄곧 눈을 떼지 못한 게 누군데요? | naegeseo julgot nuneul tteji mothan ge nugundeyo? | korpus-besar |
| 1423 | 이봐요, 일어나요, 어서요 | i bwayo, ireonayo, eoseoyo | korpus-besar |
| 1424 | 존스 박사님이라고 해요 | jonseu baksanimirago haeyo | korpus-besar |
| 1425 | 존스 박사님, 어서 일어나요 | jonseu baksanim, eoseo ireonayo | korpus-besar |
| 1426 | 벌써 도착한 거요? | beolsseo dochakhan geo yo? | korpus-besar |
| 1427 | 조종사가 없어요 모두 사라졌어요 | jojongsaga eopseoyo modu sarajyeosseoyo | korpus-besar |
| 1428 | 조종할 줄 알죠? | jojonghal jul aljyo? | korpus-besar |
| 1429 | 아뇨, 당신은요? | anyo, dangsineunyo? | korpus-besar |
| 1430 | 연료계, 연료, 연료 | yeonryogye, yeonryo, yeonryo | korpus-besar |
| 1431 | 쇼티, 나 좀 도와줘 | syoti, na jom dowajwo | korpus-besar |
| 1432 | 여긴 바다가 아니고 하늘이에요! | yeogin badaga anigo haneurieyo! | korpus-besar |
| 1433 | 그런대로 탈만하지? | geureondaero talmanhaji? | korpus-besar |
| 1434 | 브레이크 밟아요! | beureikeu balbayo! | korpus-besar |
| 1435 | 물은 싫어, 젖는 것도 싫고 - 당신은 정말 싫어 | mureun sireo, jeotneun geotdo silko - dangsineun jeongmal sireo | korpus-besar |
| 1436 | 그래, 쇼티, 괜찮니? | geurae, syo ti, gwaenchanni? | korpus-besar |
| 1437 | 여긴 대체 어디지? | yeogin daeche eodi ji? | korpus-besar |
| 1438 | 굶주리는 주민들에겐 일주일치 음식이에요 | gumjurineun jumindeuregen iljuilchi eumsigieyo | korpus-besar |
| 1439 | 이들을 모욕하는 거니까 난처하게 하지 말고 먹어요 | ideureul moyokhaneun geo nikka nancheohage haji malgo meogeoyo | korpus-besar |
| 1440 | 델리까지 안내를 부탁드릴까요? | delrikkaji annaereul butak deurilkkayo? | korpus-besar |
| 1441 | 대학으로 돌아가야 해서요 | daehageuro doragaya haeseoyo | korpus-besar |
| 1442 | 사즈누가 안내할 거요 | sajeu nuga annaehal geoyo | korpus-besar |
| 1443 | 가는 도중 판콧에 들러요 | ganeun dojung pankose deulreoyo | korpus-besar |
| 1444 | 판콧은 그쪽 길이 아닌데요? | pankoseun geujjok giri anindeyo? | korpus-besar |
| 1445 | 판콧 성으로 가야 돼요 | pankot seongeuro gaya dwaeyo | korpus-besar |
| 1446 | 그 성은 오래 전에. | geu seongeun orae jeone. | korpus-besar |
| 1447 | 새 국왕이 즉위했는데 어둠의 힘을 회복했어요 | sae gugwangi jeugwihaetneunde eodumui himeul hoebokhaesseoyo | korpus-besar |
| 1448 | 우리 주민들을 죽였지요 | uri jumindeureul jugyeotjiyo | korpus-besar |
| 1449 | 어떻게 말입니까? | eotteoke maripnikka? | korpus-besar |
| 1450 | 판콧에서 악의 힘이 나와 마치 우기 때처럼 | pankoseseo agui himi nawa machi ugi ttaecheoreom | korpus-besar |
| 1451 | 전 지역에 어둠을 몰고 왔습니다, 어둠을요 | jeon jiyeoge eodumeul molgo watseupnida, eodumeuryo | korpus-besar |
| 1452 | 불길하댔잖아요 오래 살려면 내 말 들어요 | bulgilhadaetjanayo orae salryeomyeon nae mal deureoyo | korpus-besar |
| 1453 | 그들이 우리 마을에서 시바링가를 훔쳐갔습니다 | geudeuri uri maeureseo sibaringgareul humchyeogatseupnida | korpus-besar |
| 1454 | 마을을 지켜주는 신성한 돌이오 | maeureul jikyeojuneun sinseonghan dorio | korpus-besar |
| 1455 | 시바께서 당신들을 보낸 거요 | sibakkeseo dangsindeureul bonaen geoyo | korpus-besar |
| 1456 | 아니오, 우린 시바께 돌을 찾아달라고 기도했소 | anio, urin sibakke doreul chajadalrago gidohaetso | korpus-besar |
| 1457 | 시바께서 당신들을 하늘에서 떨어지게 한 거요 | sibakkeseo dangsindeureul haneureseo tteoreojige han geoyo | korpus-besar |
| 1458 | 그러니 판콧 성으로 가서 | geureoni pankot seongeuro gaseo | korpus-besar |
| 1459 | 돌을 찾아 가져오시오 부탁이오 | doreul chaja gajyeo osio butagio | korpus-besar |
| 1460 | 정말 그래서 우리가 떨어졌나요? | jeongmal geuraeseo uriga tteoreojyeotnayo? | korpus-besar |
| 1461 | 저 사람들이 그렇게 믿는다는 거지 | jeo saramdeuri geureoke mitneundaneun geo ji | korpus-besar |
| 1462 | 여기서 돌을 가져갔지요 | yeogiseo doreul gajyeogatjiyo | korpus-besar |
| 1463 | 신성한 강의 돌처럼 매끄러웠죠? | sinseonghan gangui dolcheoreom maekkeureowotjyo? | korpus-besar |
| 1464 | 본 적 있어요, 그런데 왜 국왕이 그걸 훔쳐갔을까요? | bon jeok isseoyo, geureonde wae gugwangi geugeol humchyeogasseulkkayo? | korpus-besar |
| 1465 | 그들의 사악한 신을 섬기라는 거지만, 우린 못 해요 | geudeurui saakhan sineul seomgiraneun geo jiman, urin mot haeyo | korpus-besar |
| 1466 | 그까짓 돌 하나로 왜 이러죠? | geukkajit dol hanaro wae ireojyo? | korpus-besar |
| 1467 | 돌이 없으면 우물이 마르고 강물이 모래가 된대요 | dori eopseumyeon umuri mareugo gangmuri moraega doendaeyo | korpus-besar |
| 1468 | 농작물이 안 자라고 가축도 모두 죽고 | nongjakmuri an jarago gachukdo modu jukgo | korpus-besar |
| 1469 | 어느날 밤 벌판의 불을 끄고 돌아오니 여자들이 울면서. | eoneu nal bam beolpanui bureul kkeugo doraoni yeojadeuri ulmyeonseo. | korpus-besar |
| 1470 | 그들이 아이들까지 잡아갔다고 하오 | geudeuri aideulkkaji jabagatdago hao | korpus-besar |
| 1471 | 그 아이는 악마의 성에서 탈출했는데요 | geu aineun akmaui seongeseo talchulhaetneundeyo | korpus-besar |
| 1472 | 거기엔 아직 애들이 많대요 어떻게 할거죠, 박사님? | geogien ajik aedeuri mantaeyo eotteoke halgeo jyo, baksanim? | korpus-besar |
| 1473 | 아마 이 마을의 수호석을 샹카라 돌로 생각했나 보다 | ama i maeurui suhoseogeul syangka ra dolro saenggakhaetna boda | korpus-besar |
| 1474 | 샹카라가 뭐죠? | syangkaraga mwo jyo? | korpus-besar |
| 1475 | 부귀 영화란다 부귀와 영화. | bugwi yeonghwaranda bugwiwa yeonghwa. | korpus-besar |
| 1476 | 윌리, 꾸물거릴 시간 없소 | wilri, kkumulgeoril sigan eopso | korpus-besar |
| 1477 | 잠깐만요, 인디 델리까진 이렇게 못 가요 | jamkkanmanyo, indi delrikkajin ireoke mot gayo | korpus-besar |
| 1478 | 우린 델리가 아니라 판콧 성에 가는 거요 | urin delriga anira pankot seonge ganeun geo yo | korpus-besar |
| 1479 | 난 안 가요 난 가수예요, 누구 전화 없어요? | nan an gayo nan gasu yeyo, nugu jeonhwa eopseoyo? | korpus-besar |
| 1480 | 호강하는 줄 알아 비싼 거야 | hoganghaneun jul ara bissan geo ya | korpus-besar |
| 1481 | 미국에 가서 서커스를 할까? | miguge gaseo seokeoseureul halkka? | korpus-besar |
| 1482 | 미국 좋아하니? | miguk joahani? | korpus-besar |
| 1483 | 저 새들 정말 크네요 | jeo saedeul jeongmal keuneyo | korpus-besar |
| 1484 | 저건 새가 아니고 대형 흡혈박쥐요 | jeogeon saega anigo daehyeong heuphyeol bakjwiyo | korpus-besar |
| 1485 | 가만 있어, 다 좋은 거야 넌 말이지, 목욕 좀 해야겠다 | gaman isseo, da joeun geo ya neon mariji, mogyok jom haeyagetda | korpus-besar |
| 1486 | 정말 재미있어요 | jeongmal jaemiisseoyo | korpus-besar |
| 1487 | 나 상하이로 돌아갈래 그리운 내 집과 정원. | na sanghairo doragalrae geuriun nae jipgwa jeongwon. | korpus-besar |
| 1488 | 돈 많은 친구와 리무진으로 파티에도 갔는데. | don maneun chinguwa rimujineuro patiedo gatneunde. | korpus-besar |
| 1489 | 난 가수예요 이러다 목소리 버려요 | nan gasu yeyo ireoda moksori beoryeoyo | korpus-besar |
| 1490 | 오늘은 여기서 묵어야겠다 | oneureun yeogiseo mugeoyagetda | korpus-besar |
| 1491 | 에이스 쓰리 페어예요, 이겼어요 두 번만 더하면 다 따겠어요 | eiseu sseuri peeo yeyo, igyeosseoyo du beonman deo hamyeon da ttagesseoyo | korpus-besar |
| 1492 | 포커에서 장담은 금물이야 | pokeoeseo jangdameun geummuriya | korpus-besar |
| 1493 | 저 '경호원'은 어디서 알았죠? | jeo ' gyeonghowon'eun eodiseo aratjyo? | korpus-besar |
| 1494 | 거리에서 잡았소 | georieseo jabatso | korpus-besar |
| 1495 | 네 살 때 일본군의 공습으로 부모를 잃고 고아로 떠돌던 중 | ne sal ttae ilbongunui gongseubeuro bumoreul ilko goaro tteodoldeon jung | korpus-besar |
| 1496 | 내 지갑을 털다가 잡혔소 맞지? | nae jigabeul teoldaga japhyeotso matji? | korpus-besar |
| 1497 | 정말 시끄러운 여자라니까 | jeongmal sikkeureoun yeoja ranikka | korpus-besar |
| 1498 | 이건 사기예요, 박사님 카드 넉장을 뺐어요 | i geon sagi yeyo, baksanim kadeu neokjangeul ppaesseoyo | korpus-besar |
| 1499 | 잠깐, 이건 뭐지? | jamkkan, igeon mwo ji? | korpus-besar |
| 1500 | 속이려고만 해요 박사님하고는 재미없어요 | sogiryeogoman haeyo baksanimhagoneun jaemieopseoyo | korpus-besar |
| 1501 | 우리 주변으로 온갖 동물들이 득실거려요 | uri jubyeoneuro ongat dongmuldeuri deuksilgeoryeoyo | korpus-besar |
| 1502 | 윌리는 일종의 애칭 같은 거요? | wilrineun iljongui aeching gateun geoyo? | korpus-besar |
| 1503 | 예명이에요, 인디아나 | yemyeongieyo, indiana | korpus-besar |
| 1504 | 왜 이런 곳에 끌고 왔죠? | wae ireon gose kkeulgo watjyo? | korpus-besar |
| 1505 | 부귀 영화 때문에요? | bugwi yeonghwa ttaemuneyo? | korpus-besar |
| 1506 | 이 오래된 그림의 인물은 사제인 샹카라를 의미해요 | i oraedoen geurimui inmureun sajein syangkarareul uimihaeyo | korpus-besar |
| 1507 | 샹카라는 카일라사 산에서 힌두교의 신 시바를 만났죠 | syangka raneun kailrasa saneseo hindugyoui sin sibareul mannatjyo | korpus-besar |
| 1508 | 그게 시바예요? | geuge siba yeyo? | korpus-besar |
| 1509 | 뭘 주고 있는 거죠? | mwol jugo itneun geo jyo? | korpus-besar |
| 1510 | 악에 맞서도록 신비한 마법의 돌 다섯 개를 주는 거요 | age matseodorok sinbihan mabeobui dol daseot gaereul juneun geo yo | korpus-besar |
| 1511 | 우리 할아버진 마술사였어요 | uri harabeojin masulsayeosseoyo | korpus-besar |
| 1512 | 마술로 애들을 행복하게 해줬지만 죽을 땐 가난했죠 | masulro aedeureul haengbokhage haejwotjiman jugeul ttaen gananhaetjyo | korpus-besar |
| 1513 | 마법의 돌, 부귀와 영화라. | mabeobui dol, bugwiwa yeonghwa ra. | korpus-besar |
| 1514 | 나 같으면 여기서 자겠는데, 안전을 위해서요 | na gateumyeon yeogiseo jagetneunde, anjeoneul wihaeseoyo | korpus-besar |
| 1515 | 거기서 자느니 차라리 뱀과 자겠어요 | geogiseo janeuni charari baemgwa jagesseoyo | korpus-besar |
| 1516 | 코끼린 정말 싫어 | kokkirin jeongmal sireo | korpus-besar |
| 1517 | 그래, 쇼티 바로 저기가 판콧 성이다 | geurae, syoti baro jeogiga pankot seongida | korpus-besar |
| 1518 | 박사님, 그게 뭐예요? | baksanim, geuge mwo yeyo? | korpus-besar |
| 1519 | 코끼리를 다 데려갔어요 | kokkirireul da deryeogasseoyo | korpus-besar |
| 1520 | 여기부턴 걸읍시다 | yeogibuteon georeupsida | korpus-besar |
| 1521 | 그렇다고 세 분이 집을 찾는다고 보기도 그렇고 | geureotago se buni jibeul chatneundago bogido geureoko | korpus-besar |
| 1522 | 우린 델리로 가는 길이죠 이쪽은 스콧 양, 여긴 라운드 군 | urin delriro ganeun girijyo ijjogeun seukot yang, yeogin raundeu gun | korpus-besar |
| 1523 | 옥스포드에 있을 때 처음 당신 이름을 들었죠 | okseupodeue isseul ttae cheoeum dangsin ireumeul deureotjyo | korpus-besar |
| 1524 | 난 판콧 성의 국왕 폐하를 모시는 차타 랄 수상입니다 | nan pankot seongui gugwang pyehareul mosineun cha ta ral su sangipnida | korpus-besar |
| 1525 | 판콧에 온 걸 환영한다 | pankose on geol hwanyeonghanda | korpus-besar |
| 1526 | 매혹적인 분 먼저. | maehokjeogin bun meonjeo. | korpus-besar |
| 1527 | 쇼티, 내 면도기 못 봤니? | syoti, nae myeondogi mot bwatni? | korpus-besar |
| 1528 | 오늘은 예기치 않은 손님이 많죠 저쪽은. | oneureun yegichi aneun sonnimi manchyo jeojjogeun. | korpus-besar |
| 1529 | 블럼버트 대위입니다 존스 박사님이시죠? | beulreombeoteu daewiipnida jonseu baksanimisijyo? | korpus-besar |
| 1530 | 부대를 이끌고 정기 순찰을 나오셨죠 | budaereul ikkeulgo jeonggi sunchareul naosyeotjyo | korpus-besar |
| 1531 | 종종 영국의 이런 배려가 도를 지나치기도 합니다 | jongjong yeonggugui ireon baeryeoga doreul jinachigido hapnida | korpus-besar |
| 1532 | 정말 아름답군요 | jeongmal areumdapgunyo | korpus-besar |
| 1533 | 왕이 돈이 많은가 봐요. | wangi doni maneunga bwayo. | korpus-besar |
| 1534 | 고생한 보람이 있을 것 같아요 | gosaenghan borami isseul geot gatayo | korpus-besar |
| 1535 | 공주처럼 예뻐요 | gongjucheoreom yeppeoyo | korpus-besar |
| 1536 | 아직 좋은 신부감이 없었나 보죠? | ajik joeun sinbugami eopseotna bojyo? | korpus-besar |
| 1537 | 가장 고결하신 분이자 판콧 영토의 수호자인 | gajang gogyeolhasin bunija pankot yeongtoui suhojain | korpus-besar |
| 1538 | 잘림 싱 폐하가. | jalrim sing pyehaga. | korpus-besar |
| 1539 | 연상을 좋아할지도 몰라요 | yeonsangeul joahaljido molrayo | korpus-besar |
| 1540 | 대위님으로부터 이곳의 역사와 반란 때의 역할에 대해 들었습니다 | daewinimeurobuteo i gosui yeoksawa banran ttaeui yeokhare daehae deureotseupnida | korpus-besar |
| 1541 | 하지만 그 전의 다른 사건들도 흥미로웠죠 그 백년 전 '클라이브'가 통치하던 시절 말입니다 | hajiman geu jeonui dareun sageondeuldo heungmirowotjyo geu baeknyeon jeon ' keulraibeu'ga tongchihadeon sijeol maripnida | korpus-besar |
| 1542 | 어떤 사건들 말이죠? | eotteon sageondeul marijyo? | korpus-besar |
| 1543 | 제가 알기론 이 지역이 암살단의 본거지였다고 들었습니다만 | jega algiron i jiyeogi amsaldanui bongeojiyeotdago deureotseupnidaman | korpus-besar |
| 1544 | 이 뱀 요리는 놀랍죠 | i baem yorineun nolrapjyo | korpus-besar |
| 1545 | 박사님, 암살단의 활동은 이미 백년 전에 끝났습니다 | baksanim, amsal danui hwaldongeun imi baeknyeon jeone kkeutnatseupnida | korpus-besar |
| 1546 | 그 단원들은 산 사람을 제물로 바치며 칼리 신을 숭배했지요 | geu danwondeureun san sarameul jemulro bachimyeo kalri sineul sungbaehaetjiyo | korpus-besar |
| 1547 | 영국군이 뿌리를 뽑았죠 | yeonggukguni ppurireul ppobatjyo | korpus-besar |
| 1548 | 우리가 들른 한 마을에선 | uriga deulreun han maeureseon | korpus-besar |
| 1549 | 판콧 성이 악의 힘을 빌어 강성해진다는 말이 떠돌던데요 | pankot seongi agui himeul bireo gangseonghaejindaneun mari tteodoldeondeyo | korpus-besar |
| 1550 | 헛소문에 불과합니다 그런 민담은 어디에나 있죠 | heot somune bulgwahapnida geureon mindameun eodiena itjyo | korpus-besar |
| 1551 | 불안한 모양이군요, 대위님 | buranhan moyangigunyo, daewinim | korpus-besar |
| 1552 | 불안한 게 아니라 흥미로워서 이러는 겁니다 | buranhan ge anira heungmirowoseo ireoneun geopnida | korpus-besar |
| 1553 | 왜, 안 드시겠소? | wae, an deusigetso? | korpus-besar |
| 1554 | 점심 때 먹었거든요 | jeomsim ttae meogeotgeodeunyo | korpus-besar |
| 1555 | 판콧 성에서 뭔가를 훔쳐갔다고 들었습니다 | pankot seongeseo mwongareul humchyeogatdago deureotseupnida | korpus-besar |
| 1556 | 이 나라에선 손님이 주인을 모욕하는 일은 별로 없소 | i naraeseon sonnimi juineul moyokhaneun ireun byeolro eopso | korpus-besar |
| 1557 | 죄송합니다만 민담이라고 안 하셨나요? | joesonghapnidaman mindamirago an hasyeotnayo? | korpus-besar |
| 1558 | 실례지만 다른. | silrye jiman dareun. | korpus-besar |
| 1559 | 수프 같은 건 없나요? | supeu gateun geon eopnayo? | korpus-besar |
| 1560 | 도둑 맞은 게 어떤 거라고 합니까? | doduk majeun ge eotteon geo rago hapnikka? | korpus-besar |
| 1561 | 신성한 돌입니다 | sinseonghan doripnida | korpus-besar |
| 1562 | 그 마을의 돌은 샹카라의 전설과 관련돼 있습니다 | geu maeurui doreun syangkaraui jeonseolgwa gwanryeondwae itseupnida | korpus-besar |
| 1563 | 박사, 악의적인 소문은 다 그런 식이오 | baksa, aguijeogin somuneun da geureon sigio | korpus-besar |
| 1564 | 온두라스에선 고고학자가 아니라 무덤 도굴범이 된 적이 있었다죠? | onduraseue seon gogohakjaga anira mudeom dogul beomi doen jeogi isseotdajyo? | korpus-besar |
| 1565 | 신문에서 과장한 겁니다 | sinmuneseo gwajanghan geopnida | korpus-besar |
| 1566 | 마다가스카르에선 당신 목을 베려고 벼른다던데 다시 가봤나요? | madagaseukareueseon dangsin mogeul beryeogo byeoreundadeonde dasi gabwatnayo? | korpus-besar |
| 1567 | 그건 손도 아니고. | geugeon sondo anigo. | korpus-besar |
| 1568 | 그건 오해였습니다 | geugeon ohaeyeotseupnida | korpus-besar |
| 1569 | 우리도 그와 같은 경우죠 | urido geuwa gateun gyeongu jyo | korpus-besar |
| 1570 | 나도 암살단 얘긴 들었습니다 처음엔 지어낸 건 줄 알았지만 | nado amsaldan yaegin deureotseupnida cheoeumen jieonaen geon jul aratjiman | korpus-besar |
| 1571 | 그런 게 존재했고 그들은 나쁜 짓을 많이 했습니다 | geureon ge jonjaehaetgo geudeureun nappeun jiseul mani haetseupnida | korpus-besar |
| 1572 | 왕으로서 부끄러운 일이지만 이젠 그런 일은 없을 것입니다 | wangeuroseo bukkeureoun irijiman ijen geureon ireun eopseul geosipnida | korpus-besar |
| 1573 | 무례를 범했다면. | muryereul beomhaetdamyeon. | korpus-besar |
| 1574 | 디저트 시간이오 | dijeoteu siganio | korpus-besar |
| 1575 | 원숭이 골 냉채요 | wonsungi gol naengchaeyo | korpus-besar |
| 1576 | 뭘 주든 내가 필요로 하는 건 아닐걸요 | mwol judeun naega piryoro haneun geon anilgeoryo | korpus-besar |
| 1577 | 당신 정말 멋져요 시종으로 제격이에요 | dangsin jeongmal meotjyeoyo sijongeuro jegyeogieyo | korpus-besar |
| 1578 | 목걸이를 하고 잘 거요? | mokgeorireul hago jal geo yo? | korpus-besar |
| 1579 | 이것만 걸친 채로 | igeotman geolchin chaero | korpus-besar |
| 1580 | 학자라면 많은 걸 탐구하죠? | hakja ramyeon maneun geol tamguhajyo? | korpus-besar |
| 1581 | 나한테선 뭘 탐구할 거죠? | nahanteseon mwol tamguhal geo jyo? | korpus-besar |
| 1582 | 밤에 어떤 화장을 하고 어떤 자세로 자는지를요? | bame eotteon hwajangeul hago eotteon jasero janeunjireuryo? | korpus-besar |
| 1583 | 경험이라면 풍부하오 | gyeongheomiramyeon pungbuhao | korpus-besar |
| 1584 | 나 때문에 많이 피곤했죠? | na ttaemune mani pigonhaetjyo? | korpus-besar |
| 1585 | 내가 성질이 있어서요 | naega seongjiri isseoseoyo | korpus-besar |
| 1586 | 악질은 아니었소 | akjireun anieotso | korpus-besar |
| 1587 | 아마 최고라고 생각할걸요 | ama choego rago saenggakhalgeoryo | korpus-besar |
| 1588 | 글쎄, 실험에서 선입견은 금물이니 결과는 내일 알려주겠소 | geulsse, silheomeseo seonipgyeoneun geummurini gyeolgwaneun naeil alryeojugetso | korpus-besar |
| 1589 | 우쭐대는 꼴이라니 날 너무 쉽게 봤어요 | ujjuldaeneun kkorirani nal neomu swipge bwasseoyo | korpus-besar |
| 1590 | 누가 할 소리, 당신은 자기 멋대로인 게 문제요 | nuga hal sori, dangsineun jagi meotdaeroin ge munje yo | korpus-besar |
| 1591 | 그 잘난 자존심 때문에 인정 안 하는 거 다 알아요 | geu jalnan jajonsim ttaemune injeong an haneun geo da arayo | korpus-besar |
| 1592 | 야간 습성이라고? | yagan seupseongirago? | korpus-besar |
| 1593 | 내일 알려준다고? | naeil alryeojundago? | korpus-besar |
| 1594 | 내가 가야 하나. | naega gaya hana. | korpus-besar |
| 1595 | 인디아나 존스, 평생 후회할걸요 다 잡은 고기 놓친 거라구요! | indiana jonseu, pyeongsaeng huhoehalgeoryo da jabeun gogi nochin geo raguyo! | korpus-besar |
| 1596 | 어디, 푹 자면서 개꿈이나 꿔요! | eodi, puk jamyeonseo gae kkumina kkwoyo! | korpus-besar |
| 1597 | 일생일대의 모험은 물 건너 갔어요 | ilsaengildaeui moheomeun mul geonneo gasseoyo | korpus-besar |
| 1598 | 박사님, 채찍이요 | baksanim, chaejjigiyo | korpus-besar |
| 1599 | 쇼티, 스위치 꺼 | syoti, seuwichi kkeo | korpus-besar |
| 1600 | 너무 거친 건 싫어요 | neomu geochin geon sireoyo | korpus-besar |
| 1601 | 왜 그러는 거예요? | wae geureoneun geo yeyo? | korpus-besar |
| 1602 | 진짜는 여기 있다니까요 | jinjjaneun yeogi itdanikkayo | korpus-besar |
| 1603 | 발자국을 따르라' | baljagugeul ttareura' | korpus-besar |
| 1604 | '진리를 거역하지 말라' | ' jinrireul geoyeokhaji malra' | korpus-besar |
| 1605 | 쇼티, 내 뒤에 붙어서 따라와 아무것도 건드리면 안돼 | syoti, nae dwie buteoseo ttarawa amugeotdo geondeurimyeon an dwae | korpus-besar |
| 1606 | 알았어요, 이젠 아무것도 안 건드릴게요 | arasseoyo, ijen amugeotdo an geondeurilgeyo | korpus-besar |
| 1607 | 과자가 아니야 어디 보자 | gwajaga aniya eodi boja | korpus-besar |
| 1608 | 안돼, 벽에 기대고 서있어 | an dwae, byeoge gidaego seoisseo | korpus-besar |
| 1609 | 벽에 기대고 서랬잖아요 이건 내 잘못 아니에요 | byeoge gidaego seoraetjanayo igeon nae jalmot anieyo | korpus-besar |
| 1610 | 또 더러워지겠군 | tto deoreowojigetgun | korpus-besar |
| 1611 | 심각하단 말이오 | simgakhadan mario | korpus-besar |
| 1612 | 여기에 시체가 있다구요 | yeogie sichega itdaguyo | korpus-besar |
| 1613 | 빨리 안 오면 우리도 시체가 돼요 | ppalri an omyeon urido sichega dwaeyo | korpus-besar |
| 1614 | 정말 못 말린다니까 | jeongmal mot malrindanikka | korpus-besar |
| 1615 | 얘기가 기니까 나중에 해주겠소 | yaegiga ginikka najunge haejugetso | korpus-besar |
| 1616 | 맙소사, 이게 또 뭐람 | mapsosa, ige tto mworam | korpus-besar |
| 1617 | 아무것도 안 보여요 | amugeotdo an boyeoyo | korpus-besar |
| 1618 | 손톱이 부러졌어 | sontobi bureojyeosseo | korpus-besar |
| 1619 | 당신 오른쪽 말이오 당신 오른쪽 | dangsin oreunjjok mario dangsin oreunjjok | korpus-besar |
| 1620 | 뭔가 끈적거려요 못하겠어요 | mwonga kkeunjeokgeoryeoyo mot hagesseoyo | korpus-besar |
| 1621 | 윌리, 죽는단 말이오! | wilri, jukneundan mario! | korpus-besar |
| 1622 | 어서 떼어줘요, 어서 온몸에 다 붙었어요 | eoseo tteeojwoyo, eoseo on mome da buteosseoyo | korpus-besar |
| 1623 | 내가 아니라 아줌마였어요 | naega anira ajummayeosseoyo | korpus-besar |
| 1624 | 암살단의 의식이지 칼리의 숭배자들 | amsal danui uisigiji kalriui sungbaejadeul | korpus-besar |
| 1625 | 아직 살아 있어 | ajik sara isseo | korpus-besar |
| 1626 | 마을에서 훔쳐온 게 저거야 샹카라의 돌 중 하나지 | maeureseo humchyeoon ge jeogeoya syangkaraui dol jung hana ji | korpus-besar |
| 1627 | 저 돌들은 함께 모이면 안의 다이아몬드가 빛난대 | jeo doldeureun hamkke moimyeon anui daiamondeuga bitnandae | korpus-besar |
| 1628 | 두 사람은 여기 가만 있어 쇼티, 너만 믿는다 | du sarameun yeogi gaman isseo syoti, neoman mitneunda | korpus-besar |
| 1629 | 돌 때문에 여길 온 거요 | dol ttaemune yeogil on geoyo | korpus-besar |
| 1630 | 부귀 영화 때문에 죽고 말 거예요 | bugwi yeonghwa ttaemune jukgo mal geo yeyo | korpus-besar |
| 1631 | 하지만 오늘은 아니지 | hajiman oneureun aniji | korpus-besar |
| 1632 | 어딜 가는 거지? | eodil ganeun geo ji? | korpus-besar |
| 1633 | 빨리 도망가요, 빨리요! | ppalri domanggayo, ppalriyo! | korpus-besar |
| 1634 | 그것 봐요, 오래 살려면 내 말대로 했어야죠 | geugeot bwayo, orae salryeomyeon nae maldaero haesseoyajyo | korpus-besar |
| 1635 | 시바께 죽음을 빌었지만 소용 없어요 | sibakke jugeumeul bireotjiman soyong eopseoyo | korpus-besar |
| 1636 | 칼리가 날 차지할 거예요 | kalriga nal chajihal geo yeyo | korpus-besar |
| 1637 | 칼리 마의 깊은 잠에 빠져요 | kalri maui gipeun jame ppajyeoyo | korpus-besar |
| 1638 | 살아 있지만 악몽에 빠져요 피를 마시면 악몽에서 못 깨요 | sara itjiman akmonge ppajyeoyo pireul masimyeon akmongeseo mot kkaeyo | korpus-besar |
| 1639 | 너는 샹카라의 돌을 훔치려다 잡혔다 | neoneun syangkaraui doreul humchiryeoda japhyeotda | korpus-besar |
| 1640 | 다섯 개의 돌은 전쟁 중에 너 같은 도둑들에 의해 사라졌지 | daseot gaeui doreun jeonjaeng junge neo gateun dodukdeure uihae sarajyeotji | korpus-besar |
| 1641 | 내가 도둑이라고? | naega dodugirago? | korpus-besar |
| 1642 | 두 개는 못 찾은 모양이로군 | du gaeneun mot chajeun moyangirogun | korpus-besar |
| 1643 | 백년 전 영국군이 이 사원을 공격했을 때 한 사제가 그 두 개를 여기 지하묘지에 묻었다 | baeknyeon jeon yeongguk guni i sawoneul gonggyeokhaesseul ttae han sajega geu du gaereul yeogi jiha myojie mudeotda | korpus-besar |
| 1644 | 그래서 파는 거로군 아이들을 노예처럼 부리면서 | geuraeseo paneun geo rogun aideureul noyecheoreom burimyeonseo | korpus-besar |
| 1645 | 채굴되는 보석으로 자금도 마련하면서 | chaeguldoeneun boseogeuro jageumdo maryeonhamyeonseo | korpus-besar |
| 1646 | 두 개의 돌도 찾는 거지 | du gaeui doldo chatneun geo ji | korpus-besar |
| 1647 | 다섯 개의 돌이 다 모이면 아무도 우릴 막을 수 없다 | daseot gaeui dori da moimyeon amudo uril mageul su eopda | korpus-besar |
| 1648 | 꿈 한번 야무지군 | kkum hanbeon yamujigun | korpus-besar |
| 1649 | 거짓말인 줄 아나? | geojitmarin jul ana? | korpus-besar |
| 1650 | 믿게 될걸, 존스 박사 | mitge doelgeol, jonseu baksa | korpus-besar |
| 1651 | 독실한 신도가 될 테니 | doksilhan sindoga doel teni | korpus-besar |
| 1652 | 박사님, 마시면 안 돼요 나빠요, 안 돼요! | baksanim, masimyeon an dwaeyo nappayo, an dwaeyo! | korpus-besar |
| 1653 | 함부로 날뛰지 못하게 해주마 | hamburo nalttwiji mothage haejuma | korpus-besar |
| 1654 | 그 애한텐 손대지 마 | geu aehanten sondaeji ma | korpus-besar |
| 1655 | 영국군은 말살되고 이슬람교도 사라진다 | yeonggukguneun malsaldoego iseulramgyodo sarajinda | korpus-besar |
| 1656 | 유대의 신이 죽고 예수까지 잊혀지게 되면. | yudaeui sini jukgo yesukkaji ithyeojige doemyeon. | korpus-besar |
| 1657 | 칼리 마가 세상을 지배할 것이다 | kalri maga sesangeul jibaehal geosida | korpus-besar |
| 1658 | 칼리 마는 우리의 수호신 우리는 그 자녀들이다 | kalri maneun uriui suhosin urineun geu janyeodeurida | korpus-besar |
| 1659 | 영원한 섬김을 맹세하며 인간의 살과. | yeongwonhan seomgimeul maengsehamyeo inganui salgwa. | korpus-besar |
| 1660 | 저 여자는 모든 걸 보고 들었으니 입을 막아야 한다 | jeo yeojaneun modeun geol bogo deureosseuni ibeul magaya handa | korpus-besar |
| 1661 | 나가면 정말 형편 없는 곳이라고 소문 내겠어 | nagamyeon jeongmal hyeongpyeon eopneun gosirago somun naegesseo | korpus-besar |
| 1662 | 인디, 제발 도와줘요 대체 왜 그래요? | indi, jebal dowajwoyo daeche wae geuraeyo? | korpus-besar |
| 1663 | 인디아나 제발. | indiana jebal. | korpus-besar |
| 1664 | 제발, 정신 차려요 | jebal, jeongsin charyeoyo | korpus-besar |
| 1665 | 당신은 저들과 달라요 저들과는 다르다구요 | dangsineun jeodeulgwa dalrayo jeodeulgwaneun dareudaguyo | korpus-besar |
| 1666 | 정신 차려요, 제발 날 구해줘요 | jeongsin charyeoyo, jebal nal guhaejwoyo | korpus-besar |
| 1667 | 대체 왜 이래요? | daeche wae iraeyo? | korpus-besar |
| 1668 | 이건 꿈이야, 그래 깨어나기만 하면 돼 | igeon kkumiya, geurae kkaeeonagiman hamyeon dwae | korpus-besar |
| 1669 | 정신차려요, 박사님, 어서 | jeongsin charyeoyo, baksanim, eoseo | korpus-besar |
| 1670 | 인디, 미안해요 | indi, mianhaeyo | korpus-besar |
| 1671 | 정신 차려요 어서요 | jeongsin charyeoyo eoseoyo | korpus-besar |
| 1672 | 우린 친구잖아요? | urin chingu janayo? | korpus-besar |
| 1673 | 윌리, 정신 차려요 | wilri, jeongsin charyeoyo | korpus-besar |
| 1674 | 윌리, 예전의 나란 말이오 | wilri, yejeonui na ran mario | korpus-besar |
| 1675 | 어서 여길 나가요 | eoseo yeogil nagayo | korpus-besar |
| 1676 | 그래, 모두 함께 | geurae, modu hamkke | korpus-besar |
| 1677 | 그래, 안 되겠다 | geurae, an doegetda | korpus-besar |
| 1678 | 내려 놔 죽이겠어, 내려 놔 | naeryeo nwa jugigesseo, naeryeo nwa | korpus-besar |
| 1679 | 모두 악마의 꿈이었어 | modu akmaui kkumieosseo | korpus-besar |
| 1680 | 쇼티, 거기서 장난 말고 어서 내려와, 어서! | syoti, geogiseo jangnan malgo eoseo naeryeowa, eoseo! | korpus-besar |
| 1681 | 명심해, 왼쪽 터널로 나가 | myeongsimhae, oenjjok teoneolro naga | korpus-besar |
| 1682 | 왼쪽 터널이에요, 왼쪽 인디, 왼쪽으로 가야 돼요! | oenjjok teoneorieyo, oenjjok indi, oenjjogeuro gaya dwaeyo! | korpus-besar |
| 1683 | 따돌리려면 그 방법 밖에 없어 | ttadolriryeomyeon geu bangbeop bakke eopseo | korpus-besar |
| 1684 | 쇼티, 와서 브레이크 잡아 | syoti, waseo beureikeu jaba | korpus-besar |
| 1685 | 탈선 안 하게 커브에서 조심하고 | talseon an hage keobeueseo josimhago | korpus-besar |
| 1686 | 인디, 살려줘요 | indi, salryeojwoyo | korpus-besar |
| 1687 | 인디, 잡아당겨요, 어서요! | indi, jabadanggyeoyo, eoseoyo! | korpus-besar |
| 1688 | 브레이크, 속도 줄여도 돼 | beureikeu, sokdo juryeodo dwae | korpus-besar |
| 1689 | 너무 빨라요, 살려줘 이러다 충돌하겠어요 | neomu ppalrayo, salryeojwo ireoda chungdolhagesseoyo | korpus-besar |
| 1690 | 물, 물, 물 어디 있어? | mul, mul, mul eodi isseo? | korpus-besar |
| 1691 | 저런, 연기가 나요! | jeoreon, yeongiga nayo! | korpus-besar |
| 1692 | 물이다, 물 어서 피해 | murida, mul eoseo pihae | korpus-besar |
| 1693 | 다리로 가, 어서 | dariro ga, eoseo | korpus-besar |
| 1694 | 가요, 이쪽이에요 | gayo, ijjogieyo | korpus-besar |
| 1695 | 괜찮아요, 튼튼해요 가요, 튼튼하다구요 | gwaenchanayo, teunteunhaeyo gayo, teunteunhadaguyo | korpus-besar |
| 1696 | 봐요, 튼튼하다니까요, 어서요 | bwayo, teunteunhadanikkayo, eoseoyo | korpus-besar |
| 1697 | 살려줘요, 떨어지겠어요 | salryeojwoyo, tteoreojigesseoyo | korpus-besar |
| 1698 | 이건 재미없어요 | igeon jaemieopseoyo | korpus-besar |
| 1699 | 네가 명령할 처지가 아닐 텐데? | nega myeongryeonghal cheojiga anil tende? | korpus-besar |
| 1700 | 안 풀어주면 떨어뜨리겠다 | an pureojumyeon tteoreotteurigetda | korpus-besar |
| 1701 | 맘대로 해, 찾으면 되니까 너도 시체로 발견될 테지 | mamdaero hae, chajeumyeon doenikka neodo sichero balgyeondoel teji | korpus-besar |
| 1702 | 꽉 잡아요, 그네 탈 거래요 | kkwak jabayo, geune tal geo raeyo | korpus-besar |
| 1703 | 제정신으론 저렇게 못 하죠 | je jeongsineuron jeoreoke mot hajyo | korpus-besar |
| 1704 | 몰라 람, 지옥에서 칼리를 만날 준비나 해라 | molra ram, jiogeseo kalrireul mannal junbina haera | korpus-besar |
| 1705 | 인디, 심장 조심해요, 심장이요! | indi, simjang josimhaeyo, simjangiyo! | korpus-besar |
| 1706 | 돌은 내 것이다 | doreun nae geosida | korpus-besar |
| 1707 | 넌 시바를 거역했다 | neon sibareul geoyeokhaetda | korpus-besar |
| 1708 | 오는 줄 알고 있었소 마을에 생명이 돌아왔소 | oneun jul algo isseotso maeure saengmyeongi dorawatso | korpus-besar |
| 1709 | 당신이 찾아온 돌의 신비를 알겠지요? | dangsini chaja on dorui sinbireul algetjiyo? | korpus-besar |
| 1710 | 네, 그 힘을 알 것 같습니다 | ne, geu himeul al geot gatseupnida | korpus-besar |
| 1711 | 가지지 그랬어요? | gajiji geuraesseoyo? | korpus-besar |
| 1712 | 박물관에 진열돼서 먼지나 뒤집어 쓸 텐데? | bakmulgwane jinyeoldwae seo meonjina dwijibeo sseul tende? | korpus-besar |
| 1713 | 부귀 영화를 잃어버렸네요? | bugwi yeonghwareul ireobeoryeotneyo? | korpus-besar |
| 1714 | 델리로 가는 중에 생길지도 모르지 | delriro ganeun junge saenggiljido moreuji | korpus-besar |
| 1715 | 천만에요 모험은 이제 안 해요, 박사님 | cheonmane yo moheomeun ije an haeyo, baksanim | korpus-besar |
| 1716 | 하지만 재미있었잖소? | hajiman jaemiisseotjansso? | korpus-besar |
| 1717 | 내가 누구 때문에 그렇게 고생했는데 그래요? | naega nugu ttaemune geureoke gosaenghaetneunde geuraeyo? | korpus-besar |
| 1718 | 뱀을 먹거나 심장을 뽑아내지도 않는 내 좋은 고향으로 가겠어요 | baemeul meokgeona simjangeul ppobanaejido anneun nae joeun gohyangeuro gagesseoyo | korpus-besar |
| 1719 | 그쪽이나 재미 많이 봐요 실례지만 델리까지 안내. | geujjogina jaemi mani bwayo silrye jiman delrikkaji an nae. | korpus-besar |
| 1720 | 이보다 더 좋은 가격과 더 좋은 서비스는 힐 밸리에선 찾을수 없죠 | iboda deo joeun gagyeokgwa deo joeun seobiseuneun hil baelrieseon chajeulsu eopjyo | korpus-besar |
| 1721 | 세일은 이 달 말까지만 합니다 이 이슈를 오늘 의원들이 투표를 할 예정입니다 | seireun i dal malkkajiman hapnida i isyureul oneul uiwondeuri tupyoreul hal yejeongipnida | korpus-besar |
| 1722 | 부정했습니다 리비아 테러단체가 도난을 했다고 주장을 했습니다만 | bujeonghaetseupnida ribia tereo danchega donaneul haetdago jujangeul haetseupnidaman | korpus-besar |
| 1723 | 관계자들은 원인이 간단한 서류상의 문제라고 수정발표를 했습니다 | gwangyejadeureun wonini gandanhan seoryusangui munje rago sujeong balpyoreul haetseupnida | korpus-besar |
| 1724 | 아직도 도난 사건을 수사중인 FBI는 | ajikdo donan sageoneul susajungin FBIneun | korpus-besar |
| 1725 | 집에 안계세요? | jibe an gye seyo? | korpus-besar |
| 1726 | 아인슈타인, 어디 있니? | ainsyutain, eodi itni? | korpus-besar |
| 1727 | 도대체 무슨 일이지? | dodaeche museun iriji? | korpus-besar |
| 1728 | 엄청난 발명을 했고 네 도움이 필요해 | eomcheongnan balmyeongeul haetgo ne doumi piryohae | korpus-besar |
| 1729 | 박사님, 무슨 일이에요? | baksanim, museun irieyo? | korpus-besar |
| 1730 | 일주일 내내 어디 계셨어요? | iljuil naenae eodi gyesyeosseoyo? | korpus-besar |
| 1731 | 기억을 되살려 주는구나 | gieogeul doesalryeo juneunguna | korpus-besar |
| 1732 | 앰프에 기타 연결하지 마라 | aempeue gita yeongyeolhaji mara | korpus-besar |
| 1733 | 폭발할 위험이 약간 있단다 | pokbalhal wiheomi yakgan itdanda | korpus-besar |
| 1734 | 네, 명심할게요 | ne, myeongsimhalgeyo | korpus-besar |
| 1735 | 그래, 이따가 새벽에 보자 잊어먹지 마 | geurae, ittaga saebyeoge boja ijeomeokji ma | korpus-besar |
| 1736 | 내 실험이 성공했어! | nae silheomi seonggonghaesseo! | korpus-besar |
| 1737 | 젠장, 학교 지각이네 | jenjang, hakgyo jigagine | korpus-besar |
| 1738 | 됐어, 여긴 안전한것 같아 | dwaesseo, yeogin anjeonhangeot gata | korpus-besar |
| 1739 | 이번엔 내 잘못이 아니야 | ibeonen nae jalmosi aniya | korpus-besar |
| 1740 | 아직도 브라운 박사랑 어울린다는 건가, 맥플라이 군? | ajikdo beuraun baksarang eoulrindaneun geonga, maekpeulrai gun? | korpus-besar |
| 1741 | 파커 양, 지각이군 | pakeo yang, jigagigun | korpus-besar |
| 1742 | 내가 한마디 충고해 주지 | naega han madi chunggohae juji | korpus-besar |
| 1743 | 브라운 박사라 불리는 자는 위험하고 정말 미친 사람이야 | beuraun baksa ra bulrineun janeun wiheomhago jeongmal michin saramiya | korpus-besar |
| 1744 | 같이 어울려 다니면 큰일날 거야 | gati eoulryeo danimyeon keunil nal geo ya | korpus-besar |
| 1745 | 태도에 정말 문제가 있군 태만한 자식! | taedoe jeongmal munjega itgun taemanhan jasik! | korpus-besar |
| 1746 | 네 아버지 학생시절을 기억나게 하는군 | ne abeoji haksaeng sijeoreul gieoknage haneungun | korpus-besar |
| 1747 | 네 아버지도 태만했지 | ne abeojido taemanhaetji | korpus-besar |
| 1748 | 이제 가도 될까요? | ije gado doelkkayo? | korpus-besar |
| 1749 | 자네 밴드가 오늘 방과후 학교 오디션에 등록돼 있더군 | jane baendeuga oneul banggwa hu hakgyo odisyeone deungrokdwae itdeogun | korpus-besar |
| 1750 | 시간 낭비할 필요 없잖아 자넨 기회도 없을거야 | sigan nangbihal piryo eopjana janen gihoedo eopseulgeo ya | korpus-besar |
| 1751 | 네 아버지랑 꼭 닮았어 | ne abeojirang kkok dalmasseo | korpus-besar |
| 1752 | 맥플라이 집안 사람은 힐 밸리 역사상 결국 아무것도 못했어 | maekpeulrai jiban sarameun hil baelri yeoksasang gyeolguk amugeotdo mot haesseo | korpus-besar |
| 1753 | 네, 하지만 역사가 바뀔 겁니다 | ne, hajiman yeoksaga bakkwil geopnida | korpus-besar |
| 1754 | 밴드 오디션 좋아요 | baendeu odisyeon joayo | korpus-besar |
| 1755 | 저흰 핀헤드라고 합니다 | jeo huin pin hedeu rago hapnida | korpus-besar |
| 1756 | 좋아, 고마워요 고마워요 | joa, gomawoyo gomawoyo | korpus-besar |
| 1757 | 너무 시끄러운 것 같군요 | neomu sikkeureoun geot gatgunyo | korpus-besar |
| 1758 | 다음 팀 누구죠? | daeum tim nugu jyo? | korpus-besar |
| 1759 | 정직, 친절, 성실 골디 윌슨 시장을 재당선 시킵시다 | jeongjik, chinjeol, seongsil goldi wilseun sijangeul jae dangseon sikipsida | korpus-besar |
| 1760 | 윌슨 시장은 반드시 공약을 실천 합니다 | wilseun sijangeun bandeusi gongyageul silcheon hapnida | korpus-besar |
| 1761 | 말도 안돼 앞에 나서서 연주할 기회도 없을거야 | maldo an dwae ape naseoseo yeonjuhal gihoedo eopseulgeo ya | korpus-besar |
| 1762 | 마티, 한번 떨어졌다고 해서 그게 끝은 아니잖아 | mati, hanbeon tteoreojyeotdago haeseo geuge kkeuteun anijana | korpus-besar |
| 1763 | 난 음악엔 재능이 없나봐 | nan eumagen jaeneungi eopnabwa | korpus-besar |
| 1764 | 너 실력 좋아 정말로 재능 있어 | neo silryeok joa jeongmalro jaeneung isseo | korpus-besar |
| 1765 | 네 오디션 테이프 멋져 음반사에 보내봐 | ne odisyeon teipeu meotjyeo eumban sae bonaebwa | korpus-besar |
| 1766 | 만약 테이프를 보냈는데 맘에 들어하지 않으면? | manyak teipeureul bonaetneunde mame deureohaji aneumyeon? | korpus-besar |
| 1767 | 만약 난 재능 없다고 하면? | manyak nan jaeneung eopdago hamyeon? | korpus-besar |
| 1768 | 만약 미래가 보이지 않으니 저리 꺼져하면? | manyak miraega boiji aneuni jeori kkeojyeo hamyeon? | korpus-besar |
| 1769 | 그런 거절은 내가 못견딜것 같아 | geureon geojeoreun naega mot gyeondilgeot gata | korpus-besar |
| 1770 | 세상에, 내가 꼭 우리 아버지처럼 얘기하잖아 | sesange, naega kkok uri abeojicheoreom yaegihajana | korpus-besar |
| 1771 | 아버지가 그렇게 심하진 않잖아 | abeojiga geureoke simhajin anchana | korpus-besar |
| 1772 | 최소한 내일 밤을 위해 너한테 차를 쓰라고 하셨잖아 | choesohan naeil bameul wihae neohante chareul sseurago hasyeotjana | korpus-besar |
| 1773 | 저 트럭을 몰고 호수가로 가면 멋지지 않겠냐? | jeo teureogeul molgo hosu garo gamyeon meotjiji anketnya? | korpus-besar |
| 1774 | 슬리핑 백을 뒤에 펴고. | seulriping baegeul dwie pyeogo. | korpus-besar |
| 1775 | 하늘의 별을 바라보는 거야 | haneurui byeoreul baraboneun geo ya | korpus-besar |
| 1776 | 내일 밤에 대해서 엄마가 아셔? | naeil bame daehaeseo eommaga asyeo? | korpus-besar |
| 1777 | 울 엄마는 내가 친구들하고 캠핑 가는 걸로 아셔 | ul eommaneun naega chingudeulhago kaemping ganeun geolro asyeo | korpus-besar |
| 1778 | 너랑 가는거 아시면 뒤집어지실 거야 | neorang ganeungeo asimyeon dwijibeojisil geo ya | korpus-besar |
| 1779 | 엄마가 어렸을땐 그런건 상상도 못했다고 잔소리 하실거야 | eommaga eoryeosseul ttaen geureongeon sangsangdo mot haetdago jansori hasilgeo ya | korpus-besar |
| 1780 | 완전 수녀가 되려고 태어난 사람 같았다니까 | wanjeon sunyeoga doeryeogo taeeonan saram gatatdanikka | korpus-besar |
| 1781 | 널 고상하게 키우려고 하시는 거야 | neol gosanghage kiuryeogo hasineun geo ya | korpus-besar |
| 1782 | 별로 효과가 없네 | byeolro hyogwaga eopne | korpus-besar |
| 1783 | 시계탑을 보존합시다! | sigyetabeul bojonhapsida! | korpus-besar |
| 1784 | 시계탑을 보존해요! | sigyetabeul bojonhaeyo! | korpus-besar |
| 1785 | 윌슨 시장이 시계를 바꾸려고 돈을 대기로 했단다 | wilseun sijangi sigyereul bakkuryeogo doneul daegiro haetdanda | korpus-besar |
| 1786 | 우리 힐 밸리 사회보존 센터에선 우리 마을의 역사 보존을 위해 지금 모습 그대로 보존돼야 한다고 믿는단다 | uri hil baelri sahoebojon senteoeseon uri maeurui yeoksa bojoneul wihae jigeum moseup geudaero bojondwaeya handago mitneundanda | korpus-besar |
| 1787 | 어디까지 했지? | eodikkaji haetji? | korpus-besar |
| 1788 | 아빠셔, 가야 해 | appa syeo, gaya hae | korpus-besar |
| 1789 | 여기, 전화번호 줄게 | yeogi, jeonhwabeonho julge | korpus-besar |
| 1790 | 압수를 위해 견인중이다 들리면 응답하라 | ap sureul wihae gyeoninjungida deulrimyeon eungdaphara | korpus-besar |
| 1791 | 사각지대가 있는 차를 말도 안하고 빌려줬다는 게 말이 돼? | sagakjidaega itneun chareul maldo an hago bilryeojwotdaneun ge mari dwae? | korpus-besar |
| 1792 | 있었어, 저걸 어떻게 설명할래? | isseosseo, jeogeol eotteoke seolmyeonghalrae? | korpus-besar |
| 1793 | 비프, 내 생각엔. | bipeu, nae saenggagen. | korpus-besar |
| 1794 | 네 보험이 수리비를 지불하지 않을까? | ne boheomi suribireul jibulhaji aneulkka? | korpus-besar |
| 1795 | 당연히 네 보험이 지불해야지 그리고 이건 누가 보상할건데? | dangyeonhi ne boheomi jibulhaeyaji geurigo igeon nuga bosanghalgeonde? | korpus-besar |
| 1796 | 사고 났을 때 맥주를 다 쏟았단 말이야 | sago nasseul ttae maekjureul da ssodatdan mariya | korpus-besar |
| 1797 | 세탁비는 누가 낼거야? | setak bineun nuga naelgeo ya? | korpus-besar |
| 1798 | 그리고 보고서는 어디 있어? | geurigo bogoseoneun eodi isseo? | korpus-besar |
| 1799 | 아직 다 끝내지 못했지만. | ajik da kkeutnaeji mothaetjiman. | korpus-besar |
| 1800 | - 아직 마감일이 남았으니까. | - ajik magamiri namasseunikka. | korpus-besar |
| 1801 | 나도 다시 타자칠 시간이 필요해 | nado dasi taja chil sigani piryohae | korpus-besar |
| 1802 | 네 글씨체로 보고서를 제출하면 어떻게 되겠어? | ne geulssichero bogoseoreul jechulhamyeon eotteoke doegesseo? | korpus-besar |
| 1803 | 내가 해고 당하잖아 그러기를 원해? | naega haego danghajana geureogireul wonhae? | korpus-besar |
| 1804 | 당연히 그런 불상사가 생기면 안되지 | dangyeonhi geureon bulsangsaga saenggimyeon an doeji | korpus-besar |
| 1805 | 이봐, 오늘 밤 안에 보고서를 끝내고 내일 아침 일찍 전해주면 안될까? | ibwa, oneul bam ane bogoseoreul kkeutnaego naeil achim iljjik jeonhaejumyeon an doelkka? | korpus-besar |
| 1806 | 너무 일찍은 안돼 토요일엔 늦잠 자야 해 | neomu iljjigeun an dwae toyoiren neutjam jaya hae | korpus-besar |
| 1807 | 맥플라이, 신발끈 풀렸다 | maekpeulrai, sinbal kkeun pulryeotda | korpus-besar |
| 1808 | 너무 얼간이처럼 굴지마 | neomu eolganicheoreom guljima | korpus-besar |
| 1809 | 그나 저나 집 수리 잘 했네 | geuna jeona jip suri jal haetne | korpus-besar |
| 1810 | 차를 너희 집까지 견인시켜다 줬는데 기껏 맥주밖에 없냐? | chareul neohui jipkkaji gyeoninsikyeoda jwotneunde gikkeot maekjubakke eopnya? | korpus-besar |
| 1811 | 뭘 봐, 또라이 자식아! | mwol bwa, ttorai jasiga! | korpus-besar |
| 1812 | 엄마에게 안부 전해라 | eommaege anbu jeonhaera | korpus-besar |
| 1813 | 무슨 말 할지 안다 네가 무조건 옳아 | museun mal halji anda nega mujogeon ora | korpus-besar |
| 1814 | 비프가 아빠 상사이고. | bipeuga appa sangsaigo. | korpus-besar |
| 1815 | 난 대립하는 건 질색을 하잖아 | nan daeriphaneun geon jilsaegeul hajana | korpus-besar |
| 1816 | 저 사람이 차를 완전 폐차시켰잖아요 | jeo sarami chareul wanjeon pyechasikyeotjanayo | korpus-besar |
| 1817 | 내일 밤 전 차가 필요하다고요! | naeil bam jeon chaga piryohadagoyo! | korpus-besar |
| 1818 | 제게 얼마나 중요한 일인지 알기나 하세요? | jege eolmana jungyohan irinji algina haseyo? | korpus-besar |
| 1819 | 알지만 내가 해줄 수 있는 말은. | aljiman naega haejul su itneun mareun. | korpus-besar |
| 1820 | 땅콩 시리얼 내 말을 듣거라 댄스파티에서 연주하는 문제로 골치를 썩느니 안 하는 게 훨씬 낫단다 | ttangkong sirieol nae mareul deutgeora daenseu patieseo yeonjuhaneun munjero golchireul sseokneuni an haneun ge hwolssin natdanda | korpus-besar |
| 1821 | 아빠 말이 맞아 | appa mari maja | korpus-besar |
| 1822 | 골치 아픈 건 좋은게 아니야 | golchi apeun geon joeunge aniya | korpus-besar |
| 1823 | 얘들아, 케이크를 우리끼리 먹어야 할 것 같구나 | yaedeura, keikeureul urikkiri meogeoya hal geot gatguna | korpus-besar |
| 1824 | 조이 삼촌이 또 가석방이 안됐다더구나 | joi samchoni tto ga seokbangi an dwaetdadeoguna | korpus-besar |
| 1825 | 모두 삼촌에게 편지를 한 통씩 써주렴 | modu samchonege pyeonjireul han tongssik sseojuryeom | korpus-besar |
| 1826 | 상습범 조이 삼촌이요? | sangseupbeom joi samchoniyo? | korpus-besar |
| 1827 | 엄마 동생이잖아요 | eomma dongsaengijanayo | korpus-besar |
| 1828 | 삼촌이 감옥에 있는건 정말 창피한 일이에요 | samchoni gamoge itneungeon jeongmal changpihan irieyo | korpus-besar |
| 1829 | 누구나 실수는 하는 거란다 | nuguna silsuneun haneun geo randa | korpus-besar |
| 1830 | 가기 전에 와서 엄마한테 뽀뽀하고 가 | gagi jeone waseo eommahante ppoppohago ga | korpus-besar |
| 1831 | 대충 빨리 해요 버스 놓친단 말이에요 | daechung ppalri haeyo beoseu nochindan marieyo | korpus-besar |
| 1832 | 다녀올게요, 아빠 | danyeoolgeyo, appa | korpus-besar |
| 1833 | 머리 기름 다른 걸로 바꿔요 | meori gireum dareun geolro bakkwoyo | korpus-besar |
| 1834 | 내가 네 비서냐? | naega ne biseo nya? | korpus-besar |
| 1835 | 너가 밖에서 차 때문에 찡얼거릴 동안 | neoga bakkeseo cha ttaemune jjing eol georil dongan | korpus-besar |
| 1836 | 제니퍼가 두번이나 전화 했었어 | jenipeoga dubeonina jeonhwa haesseosseo | korpus-besar |
| 1837 | 남자한테 전화하는 여자애는 됨됨이가 틀린 애다 | namjahante jeonhwahaneun yeojaaeneun doemdoemiga teulrin ae da | korpus-besar |
| 1838 | 엄마, 남자한테 전화하는게 잘못된 건 아니에요 | eomma, namjahante jeonhwahaneunge jalmotdoen geon anieyo | korpus-besar |
| 1839 | 여자가 남자를 쫓아다니는 건 잘못된 거야! | yeojaga namjareul jjochadanineun geon jalmotdoen geo ya! | korpus-besar |
| 1840 | 내가 네 나이 땐 남자 뒷꽁무니를 따라다닌 적도 없고 같이 차 안에 앉아있던 적도 없었다 | naega ne nai ttaen namja dwit kkongmunireul ttara danin jeokdo eopgo gati cha ane anjaitdeon jeokdo eopseotda | korpus-besar |
| 1841 | 그럼 어떻게 남자를 만나요? | geureom eotteoke namjareul mannayo? | korpus-besar |
| 1842 | 내가 네 아빠를 만난 것처럼 | naega ne appareul mannan geotcheoreom | korpus-besar |
| 1843 | 자연스럽게 만나게 된단다 | jayeonseureopge mannage doendanda | korpus-besar |
| 1844 | 정말 바보같아요, 할아버지가 아빠를 차로 쳤잖아요 | jeongmal babo gatayo, harabeojiga appareul charo chyeotjanayo | korpus-besar |
| 1845 | 다 뜻이 있었기 때문이란다 | da tteusi isseotgi ttaemuniranda | korpus-besar |
| 1846 | 할아버지가 아빠를 치지 않았다면 너희들은 태어나지도 않았어 | harabeojiga appareul chiji anatdamyeon neohuideureun taeeonajido anasseo | korpus-besar |
| 1847 | 아빠가 길거리에서 뭘 했는지 아직도 이해가 안가요 | appaga gilgeorieseo mwol haetneunji ajikdo ihaega an gayo | korpus-besar |
| 1848 | 여보, 당신 뭘 했었지? | yeobo, dangsin mwol haesseotji? | korpus-besar |
| 1849 | 새를 보고 있었나? | saereul bogo isseotna? | korpus-besar |
| 1850 | 좌우지간 할아버지가 아빠를 차로 쳤고 집으로 데리고 들어오셨단다 | jwaujigan harabeojiga appareul charo chyeotgo jibeuro derigo deureoosyeotdanda | korpus-besar |
| 1851 | 너무 가엾어 보였어. | neomu gayeopseo boyeosseo. | korpus-besar |
| 1852 | 마치 길 잃은 강아지처럼. | machi gil ireun gangajicheoreom. | korpus-besar |
| 1853 | - 내 마음이 끌려버렸지 | - nae maeumi kkeulryeobeoryeotji | korpus-besar |
| 1854 | 귀에 못이 박히게 들었어요 불쌍해 보였다면서요 | gwie mosi bakhige deureosseoyo bulssanghae boyeotdamyeonseoyo | korpus-besar |
| 1855 | 그래서 함께 바닷속 물고기 댄스파티에 함께 갔다고요 | geuraeseo hamkke badatsok mulgogi daenseu patie hamkke gatdagoyo | korpus-besar |
| 1856 | 바닷속 마법댄스 파티였다 | badatsok mabeop daenseu patiyeotda | korpus-besar |
| 1857 | 우리 첫 데이트였어 절대 못 잊을 거다 | uri cheot deiteuyeosseo jeoldae mot ijeul geo da | korpus-besar |
| 1858 | 폭풍우가 치던 바로 그날 밤이었지, 여보, 기억나? | pokpunguga chideon baro geu nal bamieotji, yeobo, gieok na? | korpus-besar |
| 1859 | 그곳에서 아빠가 처음으로 내게 키스를 했단다 | geugoseseo appaga cheoeumeuro naege kiseureul haetdanda | korpus-besar |
| 1860 | 그리곤 그때 알 수 있었지. | geurigon geuttae al su isseotji. | korpus-besar |
| 1861 | 이 남자와 평생을 함께 할 거란 것을. | i namjawa pyeongsaengeul hamkke hal geo ran geoseul. | korpus-besar |
| 1862 | 바보 같은 말씀 마세요 | babo gateun malsseum maseyo | korpus-besar |
| 1863 | 중요하니까 잘 들어 캠코더를 깜박 안 가져 왔어 | jungyohanikka jal deureo kaemkodeoreul kkambak an gajyeo wasseo | korpus-besar |
| 1864 | 오는 길에 연구소에 들려서 가져다 줄 수 있겠니? | oneun gire yeongusoe deulryeoseo gajyeoda jul su itgetni? | korpus-besar |
| 1865 | 박사님은 어디 계시니? | baksanimeun eodi gyesini? | korpus-besar |
| 1866 | 오늘 실험에 온걸 환영한다 이 순간을 평생 기다려 왔지 | oneul silheome ongeol hwanyeonghanda i sunganeul pyeongsaeng gidaryeo watji | korpus-besar |
| 1867 | 네 모든 질문에 답해 줄거야 시작할 테니 녹화 시작해 | ne modeun jilmune daphae julgeo ya sijakhal teni nokhwa sijakhae | korpus-besar |
| 1868 | 안녕하세요, 브라운 박사입니다 트윈파인 쇼핑센터에 있습니다 | annyeonghaseyo, beuraun baksaipnida teuwinpain syoping senteoe itseupnida | korpus-besar |
| 1869 | 아인슈타인, 이리와! | ainsyutain, iri wa! | korpus-besar |
| 1870 | 차 안에 들어 가거라 | cha ane deureo gageora | korpus-besar |
| 1871 | 그래, 잘했다, 앉아 | geurae, jalhaetda, anja | korpus-besar |
| 1872 | 안전벨트를 매고 | anjeonbelteureul maego | korpus-besar |
| 1873 | 아인슈타인의 시계는 내 시계와 정확하게 일치한다는 점을 잘 기억해 둬 | ainsyutainui sigyeneun nae sigyewa jeonghwakhage ilchihandaneun jeomeul jal gieokhae dwo | korpus-besar |
| 1874 | 여행 잘 다녀 오거라 머리 조심해 | yeohaeng jal danyeo ogeora meori josimhae | korpus-besar |
| 1875 | 차에 리모콘을? | chae rimokoneul? | korpus-besar |
| 1876 | 정말 끝내주는 걸 보게 될거야 | jeongmal kkeutnaejuneun geol boge doelgeo ya | korpus-besar |
| 1877 | 세상에, 박사님! | sesange, baksanim! | korpus-besar |
| 1878 | 아인슈타인을 없앴잖아요 | ainsyutaineul eopsaetjanayo | korpus-besar |
| 1879 | 진정해라, 마티 아무것도 없애지 않았어 | jinjeonghaera, mati amugeotdo eopsaeji anasseo | korpus-besar |
| 1880 | 아인슈타인과 차의 분자는 모두 잘 붙어 있어! | ainsyutaingwa chaui bunjaneun modu jal buteo isseo! | korpus-besar |
| 1881 | 어디 있는 거죠? | eodi itneun geo jyo? | korpus-besar |
| 1882 | 정확한 질문은 현재 어디 있죠? | jeonghwakhan jilmuneun hyeonjae eodi itjyo? | korpus-besar |
| 1883 | 아인슈타인이 세계 최초의 시간여행을 한 개란다! | ainsyutaini segye choechoui siganyeohaengeul han gaeranda! | korpus-besar |
| 1884 | 미래로 보냈어! | miraero bonaesseo! | korpus-besar |
| 1885 | 타임머신과 함께 나타날 거야 | taimmeosingwa hamkke natanal geo ya | korpus-besar |
| 1886 | 잠깐만요, 박사님 | jamkkanmanyo, baksanim | korpus-besar |
| 1887 | 드로리언을 가지고 타임머신을 만드셨어요? | deurorieoneul gajigo taimmeosineul mandeusyeosseoyo? | korpus-besar |
| 1888 | 어차피 타임머신을 차의 모습으로 만들 거라면 기왕이면 멋진 차가 좋지않냐? | eochapi taim meosineul chaui moseubeuro mandeul geo ramyeon giwangimyeon meotjin chaga jochiannya? | korpus-besar |
| 1889 | 그리고, 스테인리스 몸체가 분산의 흐름을. | geurigo, seuteinriseu momchega bunsanui heureumeul. | korpus-besar |
| 1890 | 아인슈타인, 이 귀여운 녀석! | ainsyutain, i gwiyeoun nyeoseok! | korpus-besar |
| 1891 | 무슨 일이 일어 났는지도 전혀 모르고 있어 | museun iri ireo natneunjido jeonhyeo moreugo isseo | korpus-besar |
| 1892 | 아인슈타인에게 시간 여행은 순간적인 거였어 | ainsyutainege sigan yeohaengeun sunganjeogin geoyeosseo | korpus-besar |
| 1893 | 따라와봐 어떻게 하는지 보여줄게 | ttarawabwa eotteoke haneunji boyeojulge | korpus-besar |
| 1894 | 일단 시간 계기판에 전원을 켜야 해 | ildan sigan gyegipane jeonwoneul kyeoya hae | korpus-besar |
| 1895 | 이건 네가 어떤 시간으로 가고 이건 현재를 알려주고 이건 네가 있던 곳의 시간이야 | i geon nega eotteon siganeuro gago igeon hyeonjaereul alryeojugo i geon nega itdeon gosui siganiya | korpus-besar |
| 1896 | 일단 여기에 목적지 시간을 입력을 해야 해 | ildan yeogie mokjeokji siganeul ipryeogeul haeya hae | korpus-besar |
| 1897 | 만약 독립 선언문에 서명하는 것을 본다고 하자 | manyak dokrip seoneonmune seomyeonghaneun geoseul bondago haja | korpus-besar |
| 1898 | 과학 역사에 획을 그은 날짜는. | gwahak yeoksae hoegeul geueun naljjaneun. | korpus-besar |
| 1899 | 무슨 말씀이세요? | museun malsseumiseyo? | korpus-besar |
| 1900 | 그 날이 내가 타임머신을 발명한 날이야 | geu nari naega taimmeosineul balmyeonghan nariya | korpus-besar |
| 1901 | 또렷하게 기억이 난단다 | ttoryeothage gieogi nandanda | korpus-besar |
| 1902 | 변기 끝을 딛고 시계를 벽에 걸고 있었지 | byeongi kkeuteul ditgo sigyereul byeoge geolgo isseotji | korpus-besar |
| 1903 | 변기가 젖어 있어서 미끄러지고 머리를 세면대에 부딪혔지 | byeongiga jeojeo isseoseo mikkeureojigo meorireul semyeondaee budithyeotji | korpus-besar |
| 1904 | 깨어났을 땐 계시를 받았지 | kkaeeonasseul ttaen gyesireul badatji | korpus-besar |
| 1905 | 머리속에 이것의 모습이 또렷하게 보였지 | meori soge igeosui moseubi ttoryeothage boyeotji | korpus-besar |
| 1906 | 이게 시간여행을 가능하게 만드는 거야 | ige sigan yeohaengeul ganeunghage mandeuneun geo ya | korpus-besar |
| 1907 | 유동 콘덴서요? | yudong kondenseoyo? | korpus-besar |
| 1908 | 세상에, 그렇게 오래 됐나? | sesange, geureoke orae dwaetna? | korpus-besar |
| 1909 | 여기도 모든게 변했지 | yeogido modeunge byeonhaetji | korpus-besar |
| 1910 | 여긴 지평선까지 모두 밭이었는데 | yeogin jipyeongseonkkaji modu batieotneunde | korpus-besar |
| 1911 | 피보디 아저씨 집안이 전부 소유하고 있었지 | pibodi ajeossi jibani jeonbu soyuhago isseotji | korpus-besar |
| 1912 | 소나무로 여길 메우려 했지 | sonamuro yeogil meuryeo haetji | korpus-besar |
| 1913 | 튼튼하고 아주 좋네요 | teunteunhago aju jonneyo | korpus-besar |
| 1914 | 일반 휘발유로 차가 가나요? | ilban hwibaryuro chaga ganayo? | korpus-besar |
| 1915 | 불행히도 그렇진 않아 더 큰 힘을 필요로 하지 | bulhaenghido geureochin ana deo keun himeul piryoro haji | korpus-besar |
| 1916 | 잠깐만, 이게 완전 핵 폭탄이나 다름 없다는 건가요? | jamkkanman, ige wanjeon haek poktanina dareum eopdaneun geongayo? | korpus-besar |
| 1917 | 계속 찍어 이건 전기로 움직여 | gyesok jjigeo igeon jeongiro umjigyeo | korpus-besar |
| 1918 | 박사님, 그냥 가게 가서 플루토늄을 사는게 아니잖아요 | baksanim, geunyang gage gaseo peulrutonyumeul saneunge anijanayo | korpus-besar |
| 1919 | 리비안 테러 단체한테서 훔쳤어 | ribian tereo danchehanteseo humchyeosseo | korpus-besar |
| 1920 | 나한테 핵폭탄을 만들라고 해서 플루토늄을 빼내고 | nahante haekpoktaneul mandeulrago haeseo peulrutonyumeul ppaenaego | korpus-besar |
| 1921 | 오락기 부속으로 만든 가짜 폭탄을 만들어 줬지 | orakgi busogeuro mandeun gajja poktaneul mandeureo jwotji | korpus-besar |
| 1922 | 방사능 옷 줄게! | bangsaneung ot julge! | korpus-besar |
| 1923 | 다음 여행 준비를 해야지! | daeum yeohaeng junbireul haeyaji! | korpus-besar |
| 1924 | 이제 안전해 전부 납으로 보호했어 | ije anjeonhae jeonbu nabeuro bohohaesseo | korpus-besar |
| 1925 | 카메라 계속 가지고 있어 또 녹화하려면 필요해 | kamera gyesok gajigo isseo tto nokhwaharyeomyeon piryohae | korpus-besar |
| 1926 | 이거 여기 집어넣고 됐다 | igeo yeogi jibeoneoko dwaetda | korpus-besar |
| 1927 | 내 짐가방을 잊을 뻔했군 | nae jim gabangeul ijeul ppeonhaetgun | korpus-besar |
| 1928 | 미래에 면 속옷이 없을지도 모르잖아 | miraee myeon sogosi eopseuljido moreujana | korpus-besar |
| 1929 | 난 합성제품엔 알레르기가 있어 | nan hapseong jepumen alrereugiga isseo | korpus-besar |
| 1930 | 미래로 가시는 거예요? | miraero gasineun geo yeyo? | korpus-besar |
| 1931 | 가면 제가 어떤지도 봐줘요 | gamyeon jega eotteon jido bwajwoyo | korpus-besar |
| 1932 | 그럴 예정이다 촬영해 | geureol yejeongida chwaryeonghae | korpus-besar |
| 1933 | 나 에메트 브라운 박사는 역사적인 여행을 떠나려고 하고 있습니다 | na emeteu beuraun baksaneun yeoksajeogin yeohaengeul tteonaryeogo hago itseupnida | korpus-besar |
| 1934 | 무슨 생각을 하는거지? | museun saenggageul haneungeo ji? | korpus-besar |
| 1935 | 예비 플루토늄을 깜박 했잖아 | yebi peulrutonyumeul kkambak haetjana | korpus-besar |
| 1936 | 어떻게 돌아오려고 했지? | eotteoke doraoryeogo haetji? | korpus-besar |
| 1937 | 한번에 하나가 필요하지 | hanbeone hanaga piryohaji | korpus-besar |
| 1938 | 내가 미쳤었나 보군 | naega michyeosseotna bogun | korpus-besar |
| 1939 | 어떻게 했는진 몰라도 놈들이 날 찾아냈어! | eotteoke haetneunjin molrado nomdeuri nal chajanaesseo! | korpus-besar |
| 1940 | 리비아 놈들이지! | ribia nomdeuriji! | korpus-besar |
| 1941 | 내가 놈들의 시선을 끌게! | naega nomdeurui siseoneul kkeulge! | korpus-besar |
| 1942 | 박사님, 기다려요! | baksanim, gidaryeoyo! | korpus-besar |
| 1943 | 비행기가 아니에요 이거 보세요! | bihaenggiga anieyo igeo boseyo! | korpus-besar |
| 1944 | 헛간 부순 건 죄송해요 | heotgan busun geon joesonghaeyo | korpus-besar |
| 1945 | 벌써 사람모습으로 변했어요! | beolsseo saram moseubeuro byeonhaesseoyo! | korpus-besar |
| 1946 | 이거나 받아라! | igeona badara! | korpus-besar |
| 1947 | 이 외계인 자식아! | i oegyein jasiga! | korpus-besar |
| 1948 | 저 외계인 자식이 내 소나무를 죽였어! | jeo oegyein jasigi nae sonamureul jugyeosseo! | korpus-besar |
| 1949 | 정신 차리자 이건 꿈이야 | jeongsin charija igeon kkumiya | korpus-besar |
| 1950 | 그냥 좀 생생한 꿈일 뿐이야 | geunyang jom saengsaenghan kkumil ppuniya | korpus-besar |
| 1951 | 이건 말도 안돼 | igeon maldo an dwae | korpus-besar |
| 1952 | 미래는 여러분 손에 있습니다 | miraeneun yeoreobun sone itseupnida | korpus-besar |
| 1953 | 공약 실천을 바란다면 토마스 시장을 재당선 시키세요 | gongyak silcheoneul barandamyeon tomaseu sijangeul jae dangseon sikiseyo | korpus-besar |
| 1954 | 공약은 실천을 합니다 | gongyageun silcheoneul hapnida | korpus-besar |
| 1955 | 토마스 시장의 공약 내용은 더 많은 일자리 창출과 보다 나은 교육환경 시민을 위한 개발과 낮은 세금입니다 | tomaseu sijangui gongyak naeyongeun deo maneun iljari changchulgwa boda naeun gyoyuk hwangyeong simineul wihan gaebalgwa najeun segeumipnida | korpus-besar |
| 1956 | 투표일에 확인된 지도자 토마스 시장을 찍어주세요 | tupyoire hwagindoen jidoja tomaseu sijangeul jjigeojuseyo | korpus-besar |
| 1957 | 토마스 시장을 재당선 시킵시다 | tomaseu sijangeul jae dangseon sikipsida | korpus-besar |
| 1958 | 좋아, 아직 살아계시는군 | joa, ajik saragyesineungun | korpus-besar |
| 1959 | 주문 안 할거냐? | jumun an halgeo nya? | korpus-besar |
| 1960 | 해야죠 우롱차 주세요 | haeyajyo urong cha juseyo | korpus-besar |
| 1961 | 날 우롱하려 드는거냐? | nal urongharyeo deuneungeo nya? | korpus-besar |
| 1962 | 라이트 콜라 주세요 콜레라를 줘? | raiteu kolra juseyo kolrerareul jwo? | korpus-besar |
| 1963 | 그냥 설탕 없는거 아무거나 주세요 | geunyang seoltang eopneungeo amugeona juseyo | korpus-besar |
| 1964 | 설탕 없는 거라. | seoltang eopneun geo ra. | korpus-besar |
| 1965 | 이봐, 맥플라이! | ibwa, maekpeulrai! | korpus-besar |
| 1966 | 내 숙제는 다 끝냈어? | nae sukjeneun da kkeutnaesseo? | korpus-besar |
| 1967 | 월요일까지만 끝내면 되니까. | woryoilkkajiman kkeutnaemyeon doenikka. | korpus-besar |
| 1968 | 아무 생각도 없냐? | amu saenggakdo eopnya? | korpus-besar |
| 1969 | 생각을 해, 맥플라이! | saenggageul hae, maekpeulrai! | korpus-besar |
| 1970 | 나도 베낄 시간이 필요하잖아 | nado bekkil sigani piryohajana | korpus-besar |
| 1971 | 네 글씨체로 숙제를 내면 내가 어떻게 되겠어? | ne geulssichero sukjereul naemyeon naega eotteoke doegesseo? | korpus-besar |
| 1972 | 학교 짤린단 말이야 | hakgyo jjalrindan mariya | korpus-besar |
| 1973 | 그러기를 바라는 거냐? | geureogireul baraneun geo nya? | korpus-besar |
| 1974 | 비프, 이 자식 구명 조끼 입은거봐 | bipeu, i jasik gumyeong jokki ibeungeo bwa | korpus-besar |
| 1975 | 물에 빠져 죽을까봐 걱정 되나봐 | mure ppajyeo jugeulkkabwa geokjeong doenabwa | korpus-besar |
| 1976 | 내 숙제는 어떻게 할거야? | nae sukjeneun eotteoke halgeo ya? | korpus-besar |
| 1977 | 알았어, 비프 오늘 밤 안에 끝내고 | arasseo, bipeu oneul bam ane kkeutnaego | korpus-besar |
| 1978 | 내일 아침 일찍 가져 다 줄게 | naeil achim iljjik gajyeo da julge | korpus-besar |
| 1979 | 너무 일찍은 안돼, 토요일은 늦잠 자야지, 신발끈 풀렸다 | neomu iljjigeun an dwae, toyoireun neutjam jayaji, sinbal kkeun pulryeotda | korpus-besar |
| 1980 | 너무 얼간이처럼 굴지마 여기 절대 다시 오지 마 | neomu eolganicheoreom guljima yeogi jeoldae dasi oji ma | korpus-besar |
| 1981 | 알았어, 잘 있어 | arasseo, jal isseo | korpus-besar |
| 1982 | 그래, 넌 누구야? | geurae, neon nugu ya? | korpus-besar |
| 1983 | 왜 저 놈들이 괴롭히는데 가만히 있는거야? | wae jeo nomdeuri goerophineunde gamanhi itneungeo ya? | korpus-besar |
| 1984 | 저보다 크잖아요 | jeoboda keujanayo | korpus-besar |
| 1985 | 맞서 싸워야지 자신을 아낄 줄 알아야지 | matseo ssawoyaji jasineul akkil jul arayaji | korpus-besar |
| 1986 | 지금 괴롭히게 두면 평생 널 무시하고 괴롭힌단 말이야 | jigeum goerophige dumyeon pyeongsaeng neol musihago goerophindan mariya | korpus-besar |
| 1987 | 날 봐, 내가 평생 이런 가게에서 일할 것 같아? | nal bwa, naega pyeongsaeng ireon gageeseo ilhal geot gata? | korpus-besar |
| 1988 | 난 뭔가 될거야 야간학교 다니고 있어 | nan mwonga doelgeo ya yagan hakgyo danigo isseo | korpus-besar |
| 1989 | 좋은 생각이야! | joeun saenggagiya! | korpus-besar |
| 1990 | 시장이 될 수도 있겠어 | sijangi doel sudo itgesseo | korpus-besar |
| 1991 | 흑인이 시장이 된다고? | heugini sijangi doendago? | korpus-besar |
| 1992 | 세상 종말의 날이겠지 | sesang jongmarui narigetji | korpus-besar |
| 1993 | 두고 봐요, 사장님 전 시장이 될겁니다 | dugo bwayo, sajangnim jeon sijangi doelgeopnida | korpus-besar |
| 1994 | 힐 밸리에서 가장 권력자가 될 거예요 - 이 도시를 깨끗하게 만들겁니다 | hil baelrieseo gajang gwonryeokjaga doel geo yeyo - i dosireul kkaekkeuthage mandeulgeopnida | korpus-besar |
| 1995 | 골디 윌슨 시장이라. | goldi wilseun sijangira. | korpus-besar |
| 1996 | 아주 맘에 들어 | aju mame deureo | korpus-besar |
| 1997 | 자전거 탄 사람! | jajeongeo tan saram! | korpus-besar |
| 1998 | 몰래 훔쳐보고 있잖아 | molrae humchyeobogo itjana | korpus-besar |
| 1999 | 또 어떤 자식이 내 차에 뛰어 들었어! | tto eotteon jasigi nae chae ttwieo deureosseo! | korpus-besar |
| 2000 | 데리고 들어가게 도와줘! | derigo deureogage dowajwo! | korpus-besar |
| 2001 | 끔찍한 악몽을 꿨어요 | kkeumjjikhan akmongeul kkwosseoyo | korpus-besar |
| 2002 | 내가 과거로 갔던 꿈을 꿨어요 | naega gwageoro gatdeon kkumeul kkwosseoyo | korpus-besar |
| 2003 | 정말 끔찍했어요 | jeongmal kkeumjjikhaesseoyo | korpus-besar |
| 2004 | 로레인 베인스야 | rorein beinseu ya | korpus-besar |
| 2005 | 편하게 쉬어, 캘빈 머리에 큰 멍이 들었어 | pyeonhage swieo, kaelbin meorie keun meongi deureosseo | korpus-besar |
| 2006 | 캘빈, 난 보라색 속옷은 난생 처음 봤어 | kaelbin, nan borasaek sogoseun nansaeng cheoeum bwasseo | korpus-besar |
| 2007 | 왜 자꾸 날 캘빈이라 부르지? | wae jakku nal kaelbinira bureuji? | korpus-besar |
| 2008 | 그게 네 이름 아니야? | geuge ne ireum aniya? | korpus-besar |
| 2009 | 네 속옷 사방에 적혀 있더라 | ne sogot sabange jeokhyeo itdeora | korpus-besar |
| 2010 | 만나서 반가워, 캘빈. | mannaseo bangawo, kaelbin. | korpus-besar |
| 2011 | 여기 앉아도 될까? | yeogi anjado doelkka? | korpus-besar |
| 2012 | 멍이 크게 들었네 | meongi keuge deureotne | korpus-besar |
| 2013 | 로레인, 위에 있니? | rorein, wie itni? | korpus-besar |
| 2014 | 항구에는 얼마나 있었나? | hanggueneun eolmana isseotna? | korpus-besar |
| 2015 | 그래서 구명조끼 입었잖아 | geuraeseo gumyeongjokki ibeotjana | korpus-besar |
| 2016 | 여보, 당신이 차로 받은 청년 일어났는데 괜찮대요 | yeobo, dangsini charo badeun cheongnyeon ireonatneunde gwaenchantaeyo | korpus-besar |
| 2017 | 그 나이에 길거리에서 뭐하고 있었나? | geu naie gilgeorieseo mwo hago isseotna? | korpus-besar |
| 2018 | 신경 쓰지 마 기분이 안좋아서 저래 | singyeong sseuji ma gibuni an joaseo jeorae | korpus-besar |
| 2019 | 그거랑 그만 씨름하고 와서 저녁이나 먹어요 | geugeorang geuman ssireumhago waseo jeonyeogina meogeoyo | korpus-besar |
| 2020 | 어디 보자 로레인은 이미 알테고 | eodi boja roreineun imi altego | korpus-besar |
| 2021 | 이쪽은 밀튼이고 여긴 샐리, 쟤는 토비 그리고 저기 울타리 안의 아기는 조이야 | ijjogeun milteunigo yeogin saelri, jyaeneun tobi geurigo jeogi ultari anui agineun joiya | korpus-besar |
| 2022 | 삼촌 조이가 당신인가요? | samchon joiga dangsiningayo? | korpus-besar |
| 2023 | 이 철장에 지금부터 익숙해져야 할거에요 | i cheoljange jigeumbuteo iksukhaejyeoya halgeo eyo | korpus-besar |
| 2024 | 그래, 조이는 울타리 안에서 노는 것을 좋아하지 | geurae, joineun ultari aneseo noneun geoseul joahaji | korpus-besar |
| 2025 | 데리고 나오면 울어서 늘 저 안에 가두어 두지 | derigo naomyeon ureoseo neul jeo ane gadueo duji | korpus-besar |
| 2026 | 마티, 음식이 입에 맞았으면 좋겠네 | mati, eumsigi ibe majasseumyeon joketne | korpus-besar |
| 2027 | 이제 밥 먹으면서 TV 볼 수 있다 | ije bap meogeumyeonseo TV bol su itda | korpus-besar |
| 2028 | 우리 첫번째 TV야 | uri cheotbeonjjae TV ya | korpus-besar |
| 2029 | 오늘 아빠가 사오셨어 | oneul appaga sa osyeosseo | korpus-besar |
| 2030 | 너도 TV 있어? | neodo TV isseo? | korpus-besar |
| 2031 | 형네 부자인가보다 | hyeongne bujaingaboda | korpus-besar |
| 2032 | 이거 봤어요 완전 고전이죠 | igeo bwasseoyo wanjeon gojeonijyo | korpus-besar |
| 2033 | 여기서 랄프가 우주인처럼 옷을 입죠 | yeogiseo ralpeuga ujuincheoreom oseul ipjyo | korpus-besar |
| 2034 | 이미 봤다니 무슨 말이야? | imi bwatdani museun mariya? | korpus-besar |
| 2035 | 오늘 처음 하는 방송인데 | oneul cheoeum haneun bangsonginde | korpus-besar |
| 2036 | 그래, 재방송 봤어요 | geurae, jae bangsong bwasseoyo | korpus-besar |
| 2037 | 재방송이 뭐야? | jae bangsongi mwo ya? | korpus-besar |
| 2038 | 나중에 알게 될거야 | najunge alge doelgeo ya | korpus-besar |
| 2039 | 이봐, 마티 어디서 많이 본듯 한데. | ibwa, mati eodiseo mani bondeut hande. | korpus-besar |
| 2040 | 너희 엄마를 내가 아나? | neohui eommareul naega ana? | korpus-besar |
| 2041 | 네, 그런것 같네요 | ne, geureongeot gatneyo | korpus-besar |
| 2042 | 그럼 엄마께 전화를 드려야지 걱정 하시면 안되잖니 | geureom eommakke jeonhwareul deuryeoyaji geokjeong hasimyeon andoejanni | korpus-besar |
| 2043 | 집에 아무도 없어요 | jibe amudo eopseoyo | korpus-besar |
| 2044 | 혹시 리버사이드 길이 어딘지 아세요? | hoksi ribeosaideu giri eodinji aseyo? | korpus-besar |
| 2045 | 매이플 길 한블록 지나서 마을 반대편에 있어 | maeipeul gil han beulrok jinaseo maeul bandaepyeone isseo | korpus-besar |
| 2046 | 마을 동쪽 끝이야 | maeul dongjjok kkeutiya | korpus-besar |
| 2047 | 매이플 길에서 한블록이면 존 F. | maeipeul gireseo han beulrogimyeon jon F. | korpus-besar |
| 2048 | 케네디 길이잖아요 | kenedi girijanayo | korpus-besar |
| 2049 | 케네디가 누구야? | kenediga nugu ya? | korpus-besar |
| 2050 | 마티 부모님이 집에 안계시니까 오늘 밤은 여기서 자고 가라고 하는게 어때요? | mati bumonimi jibe an gyesinikka oneul bameun yeogiseo jago garago haneunge eottaeyo? | korpus-besar |
| 2051 | 아빠가 차로 거의 죽일뻔 했잖아요 | appaga charo geoui jugilppeon haetjanayo | korpus-besar |
| 2052 | 오늘은 여기서 자고 가라 우리도 책임 져야지 | oneureun yeogiseo jago gara urido chaegim jyeoyaji | korpus-besar |
| 2053 | 멋지고 고마웠어요 모두 감사하고 나중에 봐요 | meotjigo gomawosseoyo modu gamsahago najunge bwayo | korpus-besar |
| 2054 | 조금 이상한 아이구나 | jogeum isanghan ai guna | korpus-besar |
| 2055 | 아마 부모피를 받았으니 부모도 또라이겠지 | ama bumo pireul badasseuni bumodo ttorai getji | korpus-besar |
| 2056 | 로레인, 만약 나중에 네 애도 저러면 너랑 의절할거다 | rorein, manyak najunge ne aedo jeoreomyeon neorang uijeolhalgeo da | korpus-besar |
| 2057 | 아무말도 하지마 | amu maldo hajima | korpus-besar |
| 2058 | 네 이름이나 아무것도 알고싶지 않아 | ne ireumina amugeotdo algosipji ana | korpus-besar |
| 2059 | 네 생각을 읽을거야 | ne saenggageul ilgeulgeo ya | korpus-besar |
| 2060 | 어디보자, 아주 먼 곳에서 여길 왔군 | eodi boja, aju meon goseseo yeogil watgun | korpus-besar |
| 2061 | 토요일 석간신문을 구독하라고 왔군 | toyoil seokgan sinmuneul gudokharago watgun | korpus-besar |
| 2062 | 해군 예비 소년대에 기부금을 원하는군 | haegun yebi sonyeondaee gibugeumeul wonhaneungun | korpus-besar |
| 2063 | 미래에서 왔어요 | miraeeseo wasseoyo | korpus-besar |
| 2064 | 박사님이 발명한 타임머신을 타고 여기 왔어요 | baksanimi balmyeonghan taimmeosineul tago yeogi wasseoyo | korpus-besar |
| 2065 | 그게 무슨 말인지 알아? | geuge museun marinji ara? | korpus-besar |
| 2066 | 이게 실패작이란 말이지 | ige silpaejagiran mariji | korpus-besar |
| 2067 | 도와주셔야 해요, 박사님만이 타임머신 작동법을 알아요 | dowajusyeoya haeyo, baksanimmani taimmeosin jakdong beobeul arayo | korpus-besar |
| 2068 | 난 타임머신 같은 거 발명하지 않았어 | nan taimmeosin gateun geo balmyeonghaji anasseo | korpus-besar |
| 2069 | 알았어요 증명을 해드리죠 | arasseoyo jeungmyeongeul haedeurijyo | korpus-besar |
| 2070 | 제 생일을 보세요! | je saengireul boseyo! | korpus-besar |
| 2071 | 전 아직 태어나지도 않았어요 | jeon ajik taeeonajido anasseoyo | korpus-besar |
| 2072 | 이 사진을 보세요 | i sajineul boseyo | korpus-besar |
| 2073 | 제 형과 누나와 저에요 | je hyeonggwa nunawa jeo eyo | korpus-besar |
| 2074 | 네 형 머리도 잘렸구나 | ne hyeong meorido jalryeotguna | korpus-besar |
| 2075 | 사실을 말하는 거예요 절 믿으셔야 해요 | sasireul malhaneun geo yeyo jeol mideusyeoya haeyo | korpus-besar |
| 2076 | 그럼 부통령은 누구냐? | geureom butongryeongeun nugu nya? | korpus-besar |
| 2077 | 제리 루이스냐? | jeri ruiseu nya? | korpus-besar |
| 2078 | 그럼 여배우가 영부인이겠군! | geureom yeobaeuga yeongbuinigetgun! | korpus-besar |
| 2079 | 잭 베니가 그럼 재무장관이겠군 | jaek beniga geureom jaemu janggwanigetgun | korpus-besar |
| 2080 | 어떻게 생긴지 알아요 | eotteoke saengginji arayo | korpus-besar |
| 2081 | 시계를 벽에 걸려고 변기위에 계셨죠 넘어지면서 머리를 세면대에 부딪히셨잖아요 | sigyereul byeoge geolryeogo byeongi wie gyesyeotjyo neomeojimyeonseo meorireul semyeondaee budithisyeotjanayo | korpus-besar |
| 2082 | 그때 유동 콘덴서에 관한 생각이 떠오르셨고 그 덕에 시간여행이 가능하게 된거죠 | geuttae yudong kondenseoe gwanhan saenggagi tteooreusyeotgo geu deoge sigan yeohaengi ganeunghage doengeo jyo | korpus-besar |
| 2083 | 시동기에 문제가 있어서 여기 숨겨뒀어요 | si donggie munjega isseoseo yeogi sumgyeodwosseoyo | korpus-besar |
| 2084 | 변기에서 떨어진 후에. | byeongieseo tteoreojin hue. | korpus-besar |
| 2085 | 유동 콘덴서네요 | yudong kondenseoneyo | korpus-besar |
| 2086 | 드디어 작동하는 걸 발명했어! | deudieo jakdonghaneun geol balmyeonghaesseo! | korpus-besar |
| 2087 | 당연히 작동하죠 | dangyeonhi jakdonghajyo | korpus-besar |
| 2088 | 어떻게든 연구소로 몰래 가지고 들어가야 해 | eotteokedeun yeongusoro molrae gajigo deureogaya hae | korpus-besar |
| 2089 | 널 집에 보내줘야지! | neol jibe bonaejwoyaji! | korpus-besar |
| 2090 | 됐어요, 박사님 이거에요 | dwaesseoyo, baksanim igeo eyo | korpus-besar |
| 2091 | 지금은 신경 쓰지 마 지금은 아니야 | jigeumeun singyeong sseuji ma jigeumeun aniya | korpus-besar |
| 2092 | 왜 저게 나야 날 봐! | wae jeoge naya nal bwa! | korpus-besar |
| 2093 | 완전 노친네잖아! | wanjeon nochinne jana! | korpus-besar |
| 2094 | 브라운 박사입니다 트윈파인 쇼핑센터에 있습니다 | beuraun baksaipnida teuwinpain syoping senteoe itseupnida | korpus-besar |
| 2095 | 다행히 아직 머리털은 있네! | dahaenghi ajik meoriteoreun itne! | korpus-besar |
| 2096 | 내가 입고 있는게 도대체 뭐냐? | naega ipgo itneunge dodaeche mwo nya? | korpus-besar |
| 2097 | 핵전쟁의 부산물이군 | haek jeonjaengui busanmurigun | korpus-besar |
| 2098 | 이건 정말 놀라워 | igeon jeongmal nolrawo | korpus-besar |
| 2099 | 휴대 방송국이군 | hyudae bangsonggugigun | korpus-besar |
| 2100 | 배우가 대통령인게 이상하지 않아 TV에서 잘 보여야 할 테니 | baeuga daetongryeonginge isanghaji ana TVeseo jal boyeoya hal teni | korpus-besar |
| 2101 | 여기에요 이 부분이에요 | yeogi eyo i bubunieyo | korpus-besar |
| 2102 | 만들려면 핵분열이. | mandeulryeomyeon haek bunyeori. | korpus-besar |
| 2103 | 지가 와트가 뭐예요? | jiga wateuga mwo yeyo? | korpus-besar |
| 2104 | 어떻게 저렇게 무책임할 수 있지? | eotteoke jeoreoke mu chaegimhal su itji? | korpus-besar |
| 2105 | 에디슨, 어떻게 하면 그런 힘을 만들어 내지? | ediseun, eotteoke hamyeon geureon himeul mandeureo naeji? | korpus-besar |
| 2106 | 할 수 없는거 아니야? | hal su eopneungeo aniya? | korpus-besar |
| 2107 | 우리가 필요한건 약간의 플루토늄만 있으면 되요 | uriga piryohangeon yakganui peulrutonyumman isseumyeon doeyo | korpus-besar |
| 2108 | 마티, 미안하지만 여기서 평생 살아야 겠구나 | mati, mianhajiman yeogiseo pyeongsaeng saraya getguna | korpus-besar |
| 2109 | 여기서 살아요? | yeogiseo sarayo? | korpus-besar |
| 2110 | 절 많이 사랑해요 이걸 보세요 | jeol mani saranghaeyo igeol boseyo | korpus-besar |
| 2111 | 여기 쓴걸 보세요 시계탑을 보존합시다 | yeogi sseungeol boseyo sigye tabeul bojonhapsida | korpus-besar |
| 2112 | 두말이 필요없죠 | du mari piryo eopjyo | korpus-besar |
| 2113 | 박사님만이 유일한 희망이에요 | baksanimmani yuilhan huimangieyo | korpus-besar |
| 2114 | 번개밖에 없어 - 뭐라고 하셨어요? | beongaebakke eopseo - mwo rago hasyeosseoyo? | korpus-besar |
| 2115 | 불행히도 언제 번개가 칠지를 모른다는 거지 | bulhaenghido eonje beongaega chiljireul moreundaneun geo ji | korpus-besar |
| 2116 | 만약 어떻게든지 번개를 유동 콘덴서에 연결할 방법만 있다면. | manyak eotteokedeunji beongaereul yudong kondenseoe yeongyeolhal bangbeopman itdamyeon. | korpus-besar |
| 2117 | 될지도 모르겠어 | doeljido moreugesseo | korpus-besar |
| 2118 | 다음주 토요일 밤에 널 미래로 돌려보내 줄게! | daeum ju toyoil bame neol miraero dolryeo bonae julge! | korpus-besar |
| 2119 | 좋아요 토요일이면 좋죠 | joayo toyoirimyeon jochyo | korpus-besar |
| 2120 | 마티, 그건 절대 안돼 절대 집 밖을 나가지 마 | mati, geugeon jeoldae an dwae jeoldae jip bakkeul nagaji ma | korpus-besar |
| 2121 | 아무도 보거나 말해선 안돼 | amudo bogeona malhaeseon an dwae | korpus-besar |
| 2122 | 네 행동이 미래에 영향을 미칠 수 있어 | ne haengdongi miraee yeonghyangeul michil su isseo | korpus-besar |
| 2123 | 오늘 나 외에 다른 사람들과 마주친 적 있니? | oneul na oee dareun saramdeulgwa majuchin jeok itni? | korpus-besar |
| 2124 | 네, 제 부모님들과 약간 마주치긴 했죠 | ne, je bumonimdeulgwa yakgan majuchigin haetjyo | korpus-besar |
| 2125 | 네 형 사진 좀 다시 보자 | ne hyeong sajin jom dasi boja | korpus-besar |
| 2126 | 내 예상대로군 내 학설이 맞았어 | nae yesangdaero gun nae hakseori majasseo | korpus-besar |
| 2127 | 머리가 없잖아 지워져 버렸어요 | meoriga eopjana jiwojyeo beoryeosseoyo | korpus-besar |
| 2128 | 존재 자체가 지워졌어 | jonjae jachega jiwojyeosseo | korpus-besar |
| 2129 | 엄청 깨끗하네! | eomcheong kkaekkeuthane! | korpus-besar |
| 2130 | 잘 들어, 내 학설에 따르면 넌 네 부모님의 만남을 방해했어 | jal deureo, nae hakseore ttareumyeon neon ne bumonimui mannameul banghaehaesseo | korpus-besar |
| 2131 | 만약 만남이 없으면 사랑에 빠져 결혼하고 애를 낳지 않아 | manyak mannami eopseumyeon sarange ppajyeo gyeolhonhago aereul nachi ana | korpus-besar |
| 2132 | 그래서 네 형 모습이 사진에서 사라지고 누나도 그렇게 될거야 | geuraeseo ne hyeong moseubi sajineseo sarajigo nunado geureoke doelgeo ya | korpus-besar |
| 2133 | 네가 빨리 바로 잡지 않으면 다음은 너야 | nega ppalri baro japji aneumyeon daeumeun neo ya | korpus-besar |
| 2134 | 재미없어, 유치하잖아 날 차줘 | jaemieopseo, yuchihajana nal chajwo | korpus-besar |
| 2135 | 너 입양됐나 보다 | neo ibyangdwaetna boda | korpus-besar |
| 2136 | 좋아, 이 유치한 녀석들아! | joa, i yuchihan nyeoseokdeura! | korpus-besar |
| 2137 | 스트릭랜드 선생이네 머리털도 있었네요? | seuteurikraendeu seonsaengi ne meoriteoldo isseotneyo? | korpus-besar |
| 2138 | 평생 인생을 얼간이처럼 살래? | pyeongsaeng insaengeul eolganicheoreom salrae? | korpus-besar |
| 2139 | 엄마가 뭘 보고 반하셨니? | eommaga mwol bogo banhasyeotni? | korpus-besar |
| 2140 | 할아버지가 차로 받아서 동정심을 느꼈을 거예요 | harabeojiga charo badaseo dongjeongsimeul neukkyeosseul geo yeyo | korpus-besar |
| 2141 | 저를 차로 받았어요 | jeoreul charo badasseoyo | korpus-besar |
| 2142 | 나이팅게일 법칙구나 | naitinggeil beopchikguna | korpus-besar |
| 2143 | 간호사가 환자들과 사랑에 빠진다는 법칙이지, 수고해 | ganhosaga hwanjadeulgwa sarange ppajindaneun beopchigiji, sugohae | korpus-besar |
| 2144 | 사방으로 다니면서 널 찾았잖아 | sabangeuro danimyeonseo neol chajatjana | korpus-besar |
| 2145 | 며칠 전에 널 구해줬잖아 | myeochil jeone neol guhaejwotjana | korpus-besar |
| 2146 | 좋아, 소개해주고 싶은 사람이 있어 | joa, sogaehaejugo sipeun sarami isseo | korpus-besar |
| 2147 | 내 친구 조지 맥플라이를 소개해 줄게 | nae chingu joji maekpeulraireul sogaehae julge | korpus-besar |
| 2148 | 안녕, 만나서 정말 반가워 | annyeong, mannaseo jeongmal bangawo | korpus-besar |
| 2149 | 네가 간 이후로 많이 걱정했어 괜찮은 거야? | nega gan ihuro mani geokjeonghaesseo gwaenchaneun geo ya? | korpus-besar |
| 2150 | 잠깐, 엄마가 저한테 빠져있다는 말씀이세요? | jamkkan, eommaga jeohante ppajyeoitdaneun malsseumiseyo? | korpus-besar |
| 2151 | 미래엔 중력에 문제가 생겨서 모든것이 무겁니? | miraeen jungryeoge munjega saenggyeoseo modeungeosi mugeopni? | korpus-besar |
| 2152 | 둘이 사귀게 할 유일한 방법은 단 둘이 있게 만들어야 해 | duri sagwige hal yuilhan bangbeobeun dan duri itge mandeureoya hae | korpus-besar |
| 2153 | 네 아빠와 엄마를 어떻게든 사회적 만남을 이끌어야 해 | ne appawa eommareul eotteoke deun sahoejeok mannameul ikkeureoya hae | korpus-besar |
| 2154 | 네 부모님들이야 당연히 너가 알아야지 | ne bumonimdeuriya dangyeonhi neoga arayaji | korpus-besar |
| 2155 | 둘이 같은 취미가 뭐야? | duri gateun chwimiga mwo ya? | korpus-besar |
| 2156 | 뭘 같이 하시니? | mwol gati hasini? | korpus-besar |
| 2157 | 아무것도 없어요 | amugeotdo eopseoyo | korpus-besar |
| 2158 | 음악적인 행사가 곧 다가온다 물론이죠! | eumakjeogin haengsaga got dagaonda mulronijyo! | korpus-besar |
| 2159 | 원래 두분이 이 댄스파티를 함께 가서 | wonrae dubuni i daenseu patireul hamkke gaseo | korpus-besar |
| 2160 | 첫키스를 하신단 말이에요 | cheot kiseureul hasindan marieyo | korpus-besar |
| 2161 | 아빠한테 붙어서 엄마를 파티에 데려가게 만들어 | appahante buteoseo eommareul patie deryeogage mandeureo | korpus-besar |
| 2162 | 소개했던 여자애 로레인 기억나? | sogaehaetdeon yeoja ae rorein gieok na? | korpus-besar |
| 2163 | 외계에서 지구로 오는 외계인에 관한 공상과학 얘기야 | oegyeeseo jiguro oneun oegyeine gwanhan gongsang gwahak yaegi ya | korpus-besar |
| 2164 | 창조적인 것에 재능있는지 몰랐어, 읽어보자 | changjojeogin geose jaeneung itneunji molrasseo, ilgeoboja | korpus-besar |
| 2165 | 아무한테도 보여준 적 없어 | amuhantedo boyeojun jeok eopseo | korpus-besar |
| 2166 | 만약 맘에 안 들어 하면? | manyak mame an deureo hamyeon? | korpus-besar |
| 2167 | 난 재능없다고 하면? | nan jaeneung eopdago hamyeon? | korpus-besar |
| 2168 | 이런 말 하면 넌 전혀 이해가 안가겠지 | ireon mal hamyeon neon jeonhyeo ihaega an gagetji | korpus-besar |
| 2169 | 아니, 전혀 그렇지 않아 | ani, jeonhyeo geureochi ana | korpus-besar |
| 2170 | 조지, 로레인에 대한 얘기인데. | joji, roreine daehan yaegiinde. | korpus-besar |
| 2171 | 널 좋아한대 네가 댄스파티 같이 가자고 물어보게 해달라고 부탁했어 | neol joahandae nega daenseu pati gati gajago mureoboge haedalrago butakhaesseo | korpus-besar |
| 2172 | 여기 구내식당에서? | yeogi gunae sikdangeseo? | korpus-besar |
| 2173 | 만약 거절하면? | manyak geojeolhamyeon? | korpus-besar |
| 2174 | 거절 받으면 난 어쩌라고? | geojeol badeumyeon nan eojjeorago? | korpus-besar |
| 2175 | 그리고 다른 애랑 가는게 훨씬 나을 거야 | geurigo dareun aerang ganeunge hwolssin naeul geo ya | korpus-besar |
| 2176 | 너도 날 원하잖아 | neodo nal wonhajana | korpus-besar |
| 2177 | 더러운 입 닥쳐! | deoreoun ip dakchyeo! | korpus-besar |
| 2178 | 난 그런 여자 아니야! | nan geureon yeoja aniya! | korpus-besar |
| 2179 | 어쩜 그런 여자인데 아직 모르는 걸지도 몰라 | eojjeom geureon yeojainde ajik moreuneun geoljido molra | korpus-besar |
| 2180 | 더러운 손 치워! | deoreoun son chiwo! | korpus-besar |
| 2181 | 넌 또 뭐야, 이 또라이야? | neon tto mwo ya, i ttorai ya? | korpus-besar |
| 2182 | 싸움을 하고 싶어서 안달이 났군! | ssaumeul hago sipeoseo andari natgun! | korpus-besar |
| 2183 | 여기 온지 얼마 안됐으니까 오늘은. | yeogi onji eolma an dwaesseunikka oneureun. | korpus-besar |
| 2184 | 봐준다 그러니까 끽소리 하지 말고 당장 여기서 사라져! | bwajunda geureonikka kkik sori haji malgo dangjang yeogiseo sarajyeo! | korpus-besar |
| 2185 | 왜 날 계속 따라다녀? | wae nal gyesok ttaradanyeo? | korpus-besar |
| 2186 | 조지, 내 말을 들어 | joji, nae mareul deureo | korpus-besar |
| 2187 | 로레인한테 파티 같이 가자고 안하면 평생 후회할거야 | roreinhante pati gati gajago an hamyeon pyeongsaeng huhoehalgeo ya | korpus-besar |
| 2188 | 파티 못가, TV에서 과학의 세계 방송한단 말이야 | pati mot ga, TVeseo gwahagui segye bangsonghandan mariya | korpus-besar |
| 2189 | 로레인이 너랑 가고 싶어 해! | roreini neorang gago sipeo hae! | korpus-besar |
| 2190 | 소원 좀 들어줘! | sowon jom deureojwo! | korpus-besar |
| 2191 | 로레인한테 파티 같이 가자고 묻기엔 준비가 안됐어 너를 포함해서 어느 누구도 내 맘을 바꾸진 못해 | roreinhante pati gati gajago mutgien junbiga an dwaesseo neoreul pohamhaeseo eoneu nugudo nae mameul bakkujin mothae | korpus-besar |
| 2192 | 과학의 세계라. | gwahagui segye ra. | korpus-besar |
| 2193 | 내 이름은 다스 베이더다 | nae ireumeun daseu beideo da | korpus-besar |
| 2194 | 난 벌칸 행성에서 온 외계인이다 | nan beol kan haengseongeseo on oegyeinida | korpus-besar |
| 2195 | 조지, 학교에 없던데 하루종일 어디 있었어? | joji, hakgyoe eopdeonde haru jongil eodi isseosseo? | korpus-besar |
| 2196 | 도움이 필요해, 로레인한테 데이트 신청해야 하는데 모르겠어 | doumi piryohae, roreinhante deiteu sincheonghaeya haneunde moreugesseo | korpus-besar |
| 2197 | 알았어, 침착해 로레인은 식당 안에 있어 | arasseo, chimchakhae roreineun sikdang ane isseo | korpus-besar |
| 2198 | 근데 왜 맘이 바뀌었어? | geunde wae mami bakkwieosseo? | korpus-besar |
| 2199 | 어젯밤에 벌칸 행성에서 다스 베이더가 와서 데이트 신청 안하면 내 뇌를 녹여버리겠대 | eojetbame beol kan haengseongeseo daseu beideoga waseo deiteu sincheong an hamyeon nae noereul nogyeobeorigetdae | korpus-besar |
| 2200 | 그런 얘기는 우리끼리만 아는 걸로 하자, 알았지? | geureon yaegineun urikkiriman aneun geolro haja, aratji? | korpus-besar |
| 2201 | 저기 있다 - 들어가서 물어봐 | jeogi itda - deureo gaseo mureobwa | korpus-besar |
| 2202 | 머리에 떠오르는 대로 자연스럽게 말해 | meorie tteooreuneun daero jayeonseureopge malhae | korpus-besar |
| 2203 | 가서 로레인한테 운명이 둘을 만나게 했고 | gaseo roreinhante unmyeongi dureul mannage haetgo | korpus-besar |
| 2204 | 세상에서 가장 아름답다고 말해 | sesangeseo gajang areumdapdago malhae | korpus-besar |
| 2205 | 여자들은 그런거 좋아해 뭐 하는 거야? | yeojadeureun geureongeo joahae mwo haneun geo ya? | korpus-besar |
| 2206 | 받아 적고 있어 괜찮은 대사잖아 | bada jeokgo isseo gwaenchaneun daesa jana | korpus-besar |
| 2207 | 알았어, 어서 들어가봐 | arasseo, eoseo deureogabwa | korpus-besar |
| 2208 | 로레인, 팔자가 날 여기로 튀게 했어 | rorein, paljaga nal yeogiro twige haesseo | korpus-besar |
| 2209 | 내가 말하려던 것은. | naega malharyeodeon geoseun. | korpus-besar |
| 2210 | 우리 만난 적 있지 않나? | uri mannan jeok itji anna? | korpus-besar |
| 2211 | 난 조지 맥플라이야 | nan joji maekpeulrai ya | korpus-besar |
| 2212 | 네 운명적인 남자야 | ne unmyeongjeogin namja ya | korpus-besar |
| 2213 | 여기 두 번 다시 나타나지 말라고 했잖아! | yeogi du beon dasi natanaji malrago haetjana! | korpus-besar |
| 2214 | 너 혼날 줄 알아! | neo honnal jul ara! | korpus-besar |
| 2215 | 돈 얼마나 있냐? | don eolmana itnya? | korpus-besar |
| 2216 | 좋아, 이 자식아! | joa, i jasiga! | korpus-besar |
| 2217 | 이런, 비프 저게 뭐야? | ireon, bipeu jeoge mwo ya? | korpus-besar |
| 2218 | 캘빈 클라인이잖아 내 꿈속의 왕자님이야! | kaelbin keulrainijana nae kkumsogui wangjanimiya! | korpus-besar |
| 2219 | 나중에 돌려 줄게 | najunge dolryeo julge | korpus-besar |
| 2220 | 저 자식 뭉개버릴 거야 | jeo jasik munggaebeoril geo ya | korpus-besar |
| 2221 | 고맙다, 꼬마야 | gomapda, kkomaya | korpus-besar |
| 2222 | 저 자식 죽여버릴 거야 | jeo jasik jugyeobeoril geo ya | korpus-besar |
| 2223 | 몰라, 하지만 알아 낼거야 | molra, hajiman ara naelgeo ya | korpus-besar |
| 2224 | 놈들이 날 찾아냈어 | nomdeuri nal chajanaesseo | korpus-besar |
| 2225 | 어떻게 했는진 몰라도 날 찾아냈어 | eotteoke haetneunjin molrado nal chajanaesseo | korpus-besar |
| 2226 | 마티 왔구나 오는 소리도 못들었다 | mati watguna oneun sorido mot deureotda | korpus-besar |
| 2227 | 이 비디오 장치는 정말 멋진 것 같아 | i bidio jangchineun jeongmal meotjin geot gata | korpus-besar |
| 2228 | 촬영을 하던 날 생긴 얘기 못한 일이 있어요 | chwaryeongeul hadeon nal saenggin yaegi mot han iri isseoyo | korpus-besar |
| 2229 | 내 미래에 대해 너무 많이 알면 내 존재가 위험해져 너처럼 말이야 | nae miraee daehae neomu mani almyeon nae jonjaega wiheomhaejyeo neocheoreom mariya | korpus-besar |
| 2230 | 널 돌려보낼 내 계획을 보여줄게 | neol dolryeobonael nae gyehoegeul boyeojulge | korpus-besar |
| 2231 | 모델이 엉망이라 미안해 정확하게 만들 시간이 없었어 | moderi eongmangira mianhae jeonghwakhage mandeul sigani eopseosseo | korpus-besar |
| 2232 | 좋아, 공업용 전기줄을 시계탑 위에서 밑으로 연결하고 가로등 두개 사이에 연결을 할거야 | joa, gongeobyong jeongi jureul sigyetap wieseo miteuro yeongyeolhago garodeung dugae saie yeongyeoreul halgeo ya | korpus-besar |
| 2233 | 그리고 타임머신에는 유동 콘덴서에 직접 연결한 긴 쇠 장대를 연결 할거야 | geurigo taimmeosineneun yudong kondenseoe jikjeop yeongyeolhan gin soe jangdaereul yeongyeol halgeo ya | korpus-besar |
| 2234 | 계산된 순간에. | gyesandoen sungane. | korpus-besar |
| 2235 | 내가 번개 효과를 맡을게 | naega beongae hyogwareul mateulge | korpus-besar |
| 2236 | 엄청난 자신감을 보여주시는 것 같네요 | eomcheongnan jasingameul boyeojusineun geot gatneyo | korpus-besar |
| 2237 | 걱정마, 번개는 내가 알아서 할테니 넌 네 아빠나 책임져 | geokjeongma, beongaeneun naega araseo halteni neon ne appana chaegimjyeo | korpus-besar |
| 2238 | 그나저나 데이트 신청 했니? | geunajeona deiteu sincheong haetni? | korpus-besar |
| 2239 | 널 미행해 왔어 | neol mihaenghae wasseo | korpus-besar |
| 2240 | 타임머신 가리자 | taimmeosin garija | korpus-besar |
| 2241 | 내가 여기 있는 건 어떻게 알았어? | naega yeogi itneun geon eotteoke arasseo? | korpus-besar |
| 2242 | 우리 삼촌이셔 브라운 박사님이시지 | uri samchonisyeo beuraun baksanimisiji | korpus-besar |
| 2243 | 마티, 너무 앞서나가는 건 아닌지 모르겠지만 혹시 너가 나한테. | mati, neomu apseonaganeun geon aninji moreugetjiman hoksi neoga nahante. | korpus-besar |
| 2244 | 학교 댄스파티에 같이 가자고 물어봐 줬으면 좋겠어 | hakgyo daenseu patie gati gajago mureobwa jwosseumyeon jokesseo | korpus-besar |
| 2245 | 아무도 너한테 같이 가자고 안했어? | amudo neohante gati gajago an haesseo? | korpus-besar |
| 2246 | 조지 맥플라이? | joji maekpeulrai? | korpus-besar |
| 2247 | 괜찮기는 하지만. | gwaenchankineun hajiman. | korpus-besar |
| 2248 | 내 생각에 남자는 강해야 할 것 같아 그래서 스스로를 보호할 수 있고 사랑하는 여자도 보호해줘야지 | nae saenggage namjaneun ganghaeya hal geot gata geuraeseo seuseuroreul bohohal su itgo saranghaneun yeojado bohohaejwoyaji | korpus-besar |
| 2249 | 맞아 아직도 이해가 안가 | maja ajikdo ihaega an ga | korpus-besar |
| 2250 | 너랑 같이 가는데 내가 어떻게 물어볼 수 있다는 얘기야? | neorang gati ganeunde naega eotteoke mureobol su itdaneun yaegi ya? | korpus-besar |
| 2251 | 너랑 가고 싶어 하니까 | neorang gago sipeo hanikka | korpus-besar |
| 2252 | 아직 모를 뿐이야 | ajik moreul ppuniya | korpus-besar |
| 2253 | 그러니까 조지 맥플라이는 강하다는 것을 보여줘야 해 | geureonikka joji maekpeulraineun ganghadaneun geoseul boyeojwoya hae | korpus-besar |
| 2254 | 넌 자신을 보호하고 여자를 보호할 수 있는 사람이야 | neon jasineul bohohago yeojareul bohohal su itneun saramiya | korpus-besar |
| 2255 | 하지만 난 평생 싸움은 한번도 안 해봤어 | hajiman nan pyeongsaeng ssaumeun hanbeondo an haebwasseo | korpus-besar |
| 2256 | 싸움을 하는게 아니야 아빠. | ssaumeul haneunge aniya appa. | korpus-besar |
| 2257 | 아빠같이 굴지 마 | appagati gulji ma | korpus-besar |
| 2258 | 로레인을 구출하러 오는거야, 알았어? | roreineul guchulhareo oneungeo ya, arasseo? | korpus-besar |
| 2259 | 댄스파티에 있어 | daenseu patie isseo | korpus-besar |
| 2260 | 왜 화가 나있어? | wae hwaga naisseo? | korpus-besar |
| 2261 | 왜냐하면 내가 덮치려고 할테니까 화나있지 | waenyahamyeon naega deopchiryeogo haltenikka hwa naitji | korpus-besar |
| 2262 | 로레인을 만지고. | roreineul manjigo. | korpus-besar |
| 2263 | 그냥 연극이야, 알았어? | geunyang yeongeugiya, arasseo? | korpus-besar |
| 2264 | 차 안에서 싸우는 걸 발견하는 거야 | cha aneseo ssauneun geol balgyeonhaneun geo ya | korpus-besar |
| 2265 | 걸어와서 문을 열고 말을 하는 거야 | georeowaseo muneul yeolgo mareul haneun geo ya | korpus-besar |
| 2266 | 네 대사 해야지 | ne daesa haeyaji | korpus-besar |
| 2267 | 야, 이 자식아 우라지게 더러운 손 치워! | ya, i jasiga ura jige deoreoun son chiwo! | korpus-besar |
| 2268 | 욕을 해야 할까? | yogeul haeya halkka? | korpus-besar |
| 2269 | 응, 물론이지 우라질! | eung, mulroniji urajil! | korpus-besar |
| 2270 | 좋아, 너가 와서 내 배를 때려 | joa, neoga waseo nae baereul ttaeryeo | korpus-besar |
| 2271 | 난 꼬꾸라 질거야, 알았어? | nan kkokkura jilgeo ya, arasseo? | korpus-besar |
| 2272 | 그리고 로레인하고 평생 행복하게 사는거야 | geurigo roreinhago pyeongsaeng haengbokhage saneungeo ya | korpus-besar |
| 2273 | 참 말은 쉽게 한다 | cham mareun swipge handa | korpus-besar |
| 2274 | 나도 겁이 안났으면 좋겠어 | nado geobi an nasseumyeon jokesseo | korpus-besar |
| 2275 | 겁먹을 필요 없어 약간의 자신감만 있으면 돼 | geopmeogeul piryo eopseo yakganui jasingamman isseumyeon dwae | korpus-besar |
| 2276 | 하고자 하는 의지만 있으면 뭐든지 할 수 있어 | hagoja haneun uijiman isseumyeon mwo deunji hal su isseo | korpus-besar |
| 2277 | 토요일 밤 약간의 구름이 끼지만 대체로 화창하겠습니다 | toyoil bam yakganui gureumi kkijiman daechero hwachanghagetseupnida | korpus-besar |
| 2278 | 폭풍이 온다는 게 확실해? | pokpungi ondaneun ge hwaksilhae? | korpus-besar |
| 2279 | 언제 일기예보가 맞았어요? | eonje ilgi yeboga majasseoyo? | korpus-besar |
| 2280 | 미래에서 온 정보가 더 정확해요 | miraeeseo on jeongboga deo jeonghwakhaeyo | korpus-besar |
| 2281 | 네가 가면 슬플 것 같아 | nega gamyeon seulpeul geot gata | korpus-besar |
| 2282 | 내 인생에 변화를 줬어 인생의 목표를 정해줬어 | nae insaenge byeonhwareul jwosseo insaengui mokpyoreul jeonghaejwosseo | korpus-besar |
| 2283 | 이걸 성공하고! | igeol seonggonghago! | korpus-besar |
| 2284 | 시간 여행을 할 수 있게 되잖아! | sigan yeohaengeul hal su itge doejana! | korpus-besar |
| 2285 | 정말 네가 그리울 거야 | jeongmal nega geuriul geo ya | korpus-besar |
| 2286 | 저도 그리울 겁니다 | jeodo geuriul geopnida | korpus-besar |
| 2287 | 마티, 이미 동의 했잖아 미래에 대한 정보는 굉장히 위험한 거야 | mati, imi dongui haetjana miraee daehan jeongboneun goengjanghi wiheomhan geo ya | korpus-besar |
| 2288 | 네가 좋은 뜻으로 얘기를 한다 해도 미래를 엄청 바꾸어 놓을 수 있어 | nega joeun tteuseuro yaegireul handa haedo miraereul eomcheong bakkueo noeul su isseo | korpus-besar |
| 2289 | 네가 말하려는게 뭐든. | nega malharyeoneunge mwo deun. | korpus-besar |
| 2290 | 난 자연스런 시간의 흐름 속에서 알아 낼거야 | nan jayeonseureon siganui heureum sogeseo ara naelgeo ya | korpus-besar |
| 2291 | 브라운 박사님께 | beuraun baksanimkke | korpus-besar |
| 2292 | 제가 과거로 돌아가는 날 밤에 | jega gwageoro doraganeun nal bame | korpus-besar |
| 2293 | 테러범들의 총에 맞아요 | tereobeomdeurui chonge majayo | korpus-besar |
| 2294 | 테러범들에게 당하지 않기 위해서 | tereobeomdeurege danghaji anki wihaeseo | korpus-besar |
| 2295 | 안녕하세요, 브라운 박사 이 전선들은 뭡니까? | annyeonghaseyo, beuraun baksa i jeonseondeureun mwopnikka? | korpus-besar |
| 2296 | 그냥 기상 변화 실험입니다 | geunyang gisang byeonhwa silheomipnida | korpus-besar |
| 2297 | 이 밑에 있는건 뭡니까? | i mite itneungeon mwopnikka? | korpus-besar |
| 2298 | 특수 기상조사 기계예요 | teuksu gisang josa gigye yeyo | korpus-besar |
| 2299 | 허가증은 있나요? | heogajeungeun itnayo? | korpus-besar |
| 2300 | 잠시만요 찾아 볼게요 | jamsimanyo chaja bolgeyo | korpus-besar |
| 2301 | 혹시 여기 잠깐. | hoksi yeogi jamkkan. | korpus-besar |
| 2302 | 주차해도 괜찮을까? | juchahaedo gwaenchaneulkka? | korpus-besar |
| 2303 | 좋은 생각이야 주차하는 거 좋아해 | joeun saenggagiya juchahaneun geo joahae | korpus-besar |
| 2304 | 꽤 긴장한 것처럼 보여 어디 아파서 그래? | kkwae ginjanghan geotcheoreom boyeo eodi apaseo geurae? | korpus-besar |
| 2305 | 로레인, 뭐 하는 거야? | rorein, mwo haneun geo ya? | korpus-besar |
| 2306 | 엄마 술장에서 몰래 꺼내왔어 | eomma sul jangeseo molrae kkeonae wasseo | korpus-besar |
| 2307 | 나중에 살면서. | najunge salmyeonseo. | korpus-besar |
| 2308 | 너무 딱딱하게 굴지 마 | neomu ttakttakhage gulji ma | korpus-besar |
| 2309 | 전부 술 마시는데 뭐 | jeonbu sul masineunde mwo | korpus-besar |
| 2310 | 꼭 울 엄마처럼 잔소리 하네 | kkok ul eommacheoreom jansori hane | korpus-besar |
| 2311 | 잠시 휴식을 취하고 올겁니다 아무도 가지 마세요 | jamsi hyusigeul chwihago olgeopnida amudo gaji maseyo | korpus-besar |
| 2312 | 마티, 왜 이렇게 긴장해 있어? | mati, wae ireoke ginjanghae isseo? | korpus-besar |
| 2313 | 뭔가 확실하게 맘을 먹었는데 | mwonga hwaksilhage mameul meogeotneunde | korpus-besar |
| 2314 | 막상 닥치니까 자신이 없는 그런 경우 있어봤어? | maksang dakchinikka jasini eopneun geureon gyeongu isseobwasseo? | korpus-besar |
| 2315 | 첫 데이트에서 어떻게 해야 하는지 같은거? | cheot deiteueseo eotteoke haeya haneunji gateungeo? | korpus-besar |
| 2316 | 뭐 비슷한 거지 | mwo biseuthan geo ji | korpus-besar |
| 2317 | 무슨 말인지 정확히 알겠어 | museun marinji jeonghwakhi algesseo | korpus-besar |
| 2318 | 그런 상황에서 내가 뭘 해야 하는가 말이지? | geureon sanghwangeseo naega mwol haeya haneunga mariji? | korpus-besar |
| 2319 | 잘 모르겠는데. | jal moreugetneunde. | korpus-besar |
| 2320 | 마치 내가 내 남동생한테. | machi naega nae namdongsaenghante. | korpus-besar |
| 2321 | 키스하는 기분이야 | kiseuhaneun gibuniya | korpus-besar |
| 2322 | 내 말 믿어 정말 말 돼 | nae mal mideo jeongmal mal dwae | korpus-besar |
| 2323 | 너한테서 어떻게든 뽑아낼 거야 잘 잡아 | neohanteseo eotteokedeun ppobanael geo ya jal jaba | korpus-besar |
| 2324 | 세상에, 이게 누구야? | sesange, ige nugu ya? | korpus-besar |
| 2325 | 나랑 여기 있자 | narang yeogi itja | korpus-besar |
| 2326 | 나도 금방 갈 거야 | nado geumbang gal geo ya | korpus-besar |
| 2327 | 누가 훔쳐보래! | nuga humchyeoborae! | korpus-besar |
| 2328 | 내 헤어스타일을 망친 대가다! | nae heeoseutaireul mangchin daega da! | korpus-besar |
| 2329 | 내차에 뭐 하는 거야? | nae chae mwo haneun geo ya? | korpus-besar |
| 2330 | 신경 끄셔, 깜씨! | singyeong kkeusyeo, kkamssi! | korpus-besar |
| 2331 | 상관없는 일이잖아 | sanggwaneopneun irijana | korpus-besar |
| 2332 | 누굴 깜씨라고 불러? | nugul kkamssi rago bulreo? | korpus-besar |
| 2333 | 이 풋내기 자식들아! | i putnaegi jasikdeura! | korpus-besar |
| 2334 | 이봐요, 난 마약쟁이들하고 문제 일으키고 싶지 않아요 | ibwayo, nan mayakjaengideulhago munje ireukigo sipji anayo | korpus-besar |
| 2335 | 가서 엄마 젖이나 더 먹어! | gaseo eomma jeojina deo meogeo! | korpus-besar |
| 2336 | 나 좀 내보내 줘요 | na jom naebonae jwoyo | korpus-besar |
| 2337 | 우라지게 더러운 손 치워. | ura jige deoreoun son chiwo. | korpus-besar |
| 2338 | 차를 잘못 찾았어 | chareul jalmot chajasseo | korpus-besar |
| 2339 | 그냥 돌아서서. | geunyang doraseoseo. | korpus-besar |
| 2340 | 너 귀머거리냐? | neo gwimeogeori nya? | korpus-besar |
| 2341 | 안돼, 비프 손 치워 | an dwae, bipeu son chiwo | korpus-besar |
| 2342 | 좋아, 맥플라이 | joa, maekpeulrai | korpus-besar |
| 2343 | 네가 자초하는 일이야 단단히 각오해 | nega jachohaneun iriya dandanhi gagohae | korpus-besar |
| 2344 | 팔 부러뜨리겠어! | pal bureotteurigesseo! | korpus-besar |
| 2345 | 조지 맥플라이야 | joji maekpeulrai ya | korpus-besar |
| 2346 | 들어가서 댄스파티를 끝내야 해요 | deureogaseo daenseu patireul kkeutnaeya haeyo | korpus-besar |
| 2347 | 마빈 손이 이래서 연주 못해 | mabin soni iraeseo yeonju mot hae | korpus-besar |
| 2348 | 마빈, 연주 해야 해요 저기서 첫키스를 해야 해요 | mabin, yeonju haeya haeyo jeogiseo cheot kiseureul haeya haeyo | korpus-besar |
| 2349 | 만약 음악이 없으면 춤을 못추고 그럼 키스도 못해요 | manyak eumagi eopseumyeon chumeul mot chugo geureom kiseudo mot haeyo | korpus-besar |
| 2350 | 키스를 못하면 사랑도 안하고 그럼 난 사라져요 | kiseureul mot hamyeon sarangdo an hago geureom nan sarajyeoyo | korpus-besar |
| 2351 | 누가 기타를 연주하지 않으면 댄스파티는 끝난 거야 | nuga gitareul yeonjuhaji aneumyeon daenseu patineun kkeutnan geo ya | korpus-besar |
| 2352 | 이건 모든 연인 여러분을 위한 곡입니다 | i geon modeun yeonin yeoreobuneul wihan gogipnida | korpus-besar |
| 2353 | 조지, 나한테 키스 안할거야? | joji, nahante kiseu an halgeo ya? | korpus-besar |
| 2354 | 비켜, 맥플라이 나도 춤 추자 | bikyeo, maekpeulrai nado chum chuja | korpus-besar |
| 2355 | 연주를 못하겠어요 | yeonjureul mot hagesseoyo | korpus-besar |
| 2356 | 아니, 가야 해요 | ani, gaya haeyo | korpus-besar |
| 2357 | 신나는 곡 하나 더 하자 | sinnaneun gok hana deo haja | korpus-besar |
| 2358 | 신나는 곡이요. | sinnaneun gogiyo. | korpus-besar |
| 2359 | 이건 오래된 곡인데. | i geon oraedoen goginde. | korpus-besar |
| 2360 | 제가 온 데서는 오래된 곡이죠 | jega on deseoneun oraedoen gogijyo | korpus-besar |
| 2361 | 블루스 반복 악절이에요 절 잘 보고 따라와요 | beulruseu banbok ak jeorieyo jeol jal bogo ttarawayo | korpus-besar |
| 2362 | 비프를 한방에 보냈다며! | bipeureul hanbange bonaetdamyeo! | korpus-besar |
| 2363 | 학생회장 선거에 나가보지 않을래? | haksaeng hoejang seongeoe nagaboji aneulrae? | korpus-besar |
| 2364 | 척 삼촌, 저 마빈이에요 | cheok samchon, jeo ma binieyo | korpus-besar |
| 2365 | 삼촌 조카 마빈 베리요! | samchon joka mabin beriyo! | korpus-besar |
| 2366 | 새로운 음악을 찾고 있으시다고 했죠? | saeroun eumageul chatgo isseusidago haetjyo? | korpus-besar |
| 2367 | 이거 들어 보세요 | igeo deureo boseyo | korpus-besar |
| 2368 | 아직 이런 음악을 들을 준비가 안된 것 같군요 여러분 자녀들은 좋아할 겁니다 | ajik ireon eumageul deureul junbiga an doen geot gatgunyo yeoreobun janyeodeureun joahal geopnida | korpus-besar |
| 2369 | 흥미로운 연주였어 | heungmiroun yeonjuyeosseo | korpus-besar |
| 2370 | 응 조지가 날 집에까지 데려다 주겠대 | eung jojiga nal jibekkaji deryeoda jugetdae | korpus-besar |
| 2371 | 아주 잘됐다 - 둘이 잘 될 것 같은 느낌이야 | aju jal dwaetda - duri jal doel geot gateun neukkimiya | korpus-besar |
| 2372 | 이제 가야해 너희 둘을 만난건 정말. | ije gayahae neohui dureul mannangeon jeongmal. | korpus-besar |
| 2373 | 또 만날 수 있겠지? | tto mannal su itgetji? | korpus-besar |
| 2374 | 마티, 네 조언들 정말 고마워 | mati, ne joeondeul jeongmal gomawo | korpus-besar |
| 2375 | 절대 잊지 않을게 | jeoldae itji aneulge | korpus-besar |
| 2376 | 둘 다 잘 되길 바랄게 | dul da jal doegil baralge | korpus-besar |
| 2377 | 만약 둘이 결혼해 애들이 생기면. | manyak duri gyeolhonhae aedeuri saenggimyeon. | korpus-besar |
| 2378 | 사고로 거실 카페트에 불을 지르게 되면 | sagoro geosil kapeteue bureul jireuge doemyeon | korpus-besar |
| 2379 | 괜찮은 이름이네 | gwaenchaneun ireumine | korpus-besar |
| 2380 | 어디 있는 거야? | eodi itneun geo ya? | korpus-besar |
| 2381 | 시간개념도 없냐? | sigan gaenyeomdo eopnya? | korpus-besar |
| 2382 | 옷 갈아입었어요, 그런 촌스런 양복 입고 어떻게 돌아가요? | ot garaibeosseoyo, geureon chonseureon yangbok ipgo eotteoke doragayo? | korpus-besar |
| 2383 | 아빠가 해냈어요 다 잘됐어요 | appaga haenaesseoyo da jal dwaesseoyo | korpus-besar |
| 2384 | 한번도 덤빈적이 없었는데 이번에 비프를 한방에 날렸어요 | hanbeondo deombinjeogi eopseotneunde ibeone bipeureul hanbange nalryeosseoyo | korpus-besar |
| 2385 | 뭐 잘못 됐어요? | mwo jalmot dwaesseoyo? | korpus-besar |
| 2386 | 목적지 시간을 맞추자! | mokjeokji siganeul matchuja! | korpus-besar |
| 2387 | 정확히 네가 떠난 시간이야 | jeonghwakhi nega tteonan siganiya | korpus-besar |
| 2388 | 정확히 왔던 시간으로 돌려 보내줄게 | jeonghwakhi watdeon siganeuro dolryeo bonaejulge | korpus-besar |
| 2389 | 왔던 흔적도 없을거야 | watdeon heunjeokdo eopseulgeo ya | korpus-besar |
| 2390 | 길 저쪽에 하얀 선을 그어 놓았어 | gil jeojjoge hayan seoneul geueo noasseo | korpus-besar |
| 2391 | 번개가 치는 시점으로부터 차의 가속력과 맞바람의 영향을 계산을 했더니 정확하게 | beongaega chineun sijeomeurobuteo chaui gasokryeokgwa matbaramui yeonghyangeul gyesaneul haetdeoni jeonghwakhage | korpus-besar |
| 2392 | 시계가 울리면 그때 출발을 해 | sigyega ulrimyeon geuttae chulbareul hae | korpus-besar |
| 2393 | 이게 전부인 것 같구나 | ige jeonbuin geot gatguna | korpus-besar |
| 2394 | 그랬으면 좋겠네요 | geuraesseumyeon joketneyo | korpus-besar |
| 2395 | 차에 연결된 고리로 번개가 치는 순간 전선에 닿게만 하면 | chae yeongyeoldoen goriro beongaega chineun sungan jeonseone dakeman hamyeon | korpus-besar |
| 2396 | 모든게 잘 될거야 | modeunge jal doelgeo ya | korpus-besar |
| 2397 | 미래에 관한 거냐? | miraee gwanhan geo nya? | korpus-besar |
| 2398 | 이미 경고 했잖아 | imi gyeonggo haetjana | korpus-besar |
| 2399 | 결과가 재앙이 될 수도 있어! | gyeolgwaga jaeangi doel sudo isseo! | korpus-besar |
| 2400 | 그 정도 위험은 감수해야죠! | geu jeongdo wiheomeun gamsuhaeyajyo! | korpus-besar |
| 2401 | 박사님 목숨이 걸렸어요! | baksanim moksumi geolryeosseoyo! | korpus-besar |
| 2402 | 그런 건 거절할란다 | geureon geon geojeolhalranda | korpus-besar |
| 2403 | 그럼 직접 말씀 드릴게요 | geureom jikjeop malsseum deurilgeyo | korpus-besar |
| 2404 | 넌 전선을 가져와 난 위에서 밧줄을 던질게 | neon jeonseoneul gajyeowa nan wieseo batjureul deonjilge | korpus-besar |
| 2405 | 미래에 대해서 말씀 드려야 해요 | miraee daehaeseo malsseum deuryeoya haeyo | korpus-besar |
| 2406 | 제가 돌아가는 시간의 | jega doraganeun siganui | korpus-besar |
| 2407 | 젠장, 박사님은 왜. | jenjang, baksanimeun wae. | korpus-besar |
| 2408 | 왜 편지를 찢어버리신 거야? | wae pyeonjireul jjijeobeorisin geo ya? | korpus-besar |
| 2409 | 시간만 더 있었다면. | siganman deo isseotdamyeon. | korpus-besar |
| 2410 | 잠깐만, 시간은 있잖아! | jamkkanman, siganeun itjana! | korpus-besar |
| 2411 | 타임머신이 있잖아! | taimmeosini itjana! | korpus-besar |
| 2412 | 시간 장치도 켰고 | sigan jangchido kyeotgo | korpus-besar |
| 2413 | 유동 콘덴서도 돌아가고 | yudong kondenseodo doragago | korpus-besar |
| 2414 | 엔진도 돌고 다 좋군 | enjindo dolgo da jokun | korpus-besar |
| 2415 | 이번엔 안돼 제발 걸려라! | ibeonen an dwae jebal geolryeora! | korpus-besar |
| 2416 | 제발 부탁이다 시동아, 걸리자! | jebal butagida sidonga, geolrija! | korpus-besar |
| 2417 | 음주 운전이라니. | eumju unjeonirani. | korpus-besar |
| 2418 | 모두 좋아 보이네 | modu joa boine | korpus-besar |
| 2419 | 아직 시간은 있어 세상에! | ajik siganeun isseo sesange! | korpus-besar |
| 2420 | 리비아 놈들이네 | ribia nomdeurine | korpus-besar |
| 2421 | 살아 계셨네요! | sara gyesyeotneyo! | korpus-besar |
| 2422 | 방탄조끼잖아 어떻게 아셨어요? | bangtan jokki jana eotteoke asyeosseoyo? | korpus-besar |
| 2423 | 말씀 드릴 기회도 없었는데. | malsseum deuril gihoedo eopseotneunde. | korpus-besar |
| 2424 | 미래를 망친다던 말씀은 다 뭐죠? | miraereul mangchindadeon malsseumeun da mwo jyo? | korpus-besar |
| 2425 | 우주 시간 연속체 개념은요? | uju sigan yeonsokche gaenyeomeunyo? | korpus-besar |
| 2426 | 생각해 봤는데. | saenggakhae bwatneunde. | korpus-besar |
| 2427 | 얼마나 미래로 가요? | eolmana miraero gayo? | korpus-besar |
| 2428 | 네, 아인슈타인도 잘가라 | ne, ainsyutaindo jal gara | korpus-besar |
| 2429 | 미래로 갈 때 조심하세요 길이 좀 험해요 | miraero gal ttae josimhaseyo giri jom heomhaeyo | korpus-besar |
| 2430 | 폴이 전화오면 나 오늘 부티크에서 늦게까지 일한다고 해 | pori jeonhwa omyeon na oneul butikeueseo neutgekkaji ilhandago hae | korpus-besar |
| 2431 | 난 네 비서가 아니야 그리고 그레그인지 크레이그인지 전화 왔었어 | nan ne biseoga aniya geurigo geuregeuinji keureigeuinji jeonhwa wasseosseo | korpus-besar |
| 2432 | 또 옷 입고 잤냐? | tto ot ipgo jatnya? | korpus-besar |
| 2433 | 형, 양복 입은거야? | hyeong, yangbok ibeungeo ya? | korpus-besar |
| 2434 | 회사 갈 때 늘 양복 입잖아 | hoesa gal ttae neul yangbok ipjana | korpus-besar |
| 2435 | 당신 속임수 썼어? | dangsin sogimsu sseosseo? | korpus-besar |
| 2436 | 머리 부딪혔니? | meori budithyeotni? | korpus-besar |
| 2437 | 좋아 보이시네요! | joa boisineyo! | korpus-besar |
| 2438 | 엄마, 날씬해 보이세요 | eomma, nalssinhae boiseyo | korpus-besar |
| 2439 | 잘 잤니, 잠꾸러기야 | jal jatni, jamkkureogi ya | korpus-besar |
| 2440 | 마티, 제니퍼가 전화 했었다 | mati, jenipeoga jeonhwa haesseotda | korpus-besar |
| 2441 | 착해서 정말 맘에 드는 애야 데이트가 오늘 밤이던가? | chakhaeseo jeongmal mame deuneun ae ya deiteuga oneul bamideonga? | korpus-besar |
| 2442 | 오늘 밤 호수에 가지 않니? | oneul bam hosue gaji anni? | korpus-besar |
| 2443 | 말했듯 어떻게 가요? | malhaetdeut eotteoke gayo? | korpus-besar |
| 2444 | 차가 부숴졌잖아요 | chaga buswojyeotjanayo | korpus-besar |
| 2445 | 언제 그랬는데? | eonje geuraetneunde? | korpus-besar |
| 2446 | 비프가 왁스 바르고 있잖아 | bipeuga wakseu bareugo itjana | korpus-besar |
| 2447 | 비프, 왁스는 한번이 아니라 두번 발라야 해 | bipeu, wakseuneun hanbeoni anira dubeon balraya hae | korpus-besar |
| 2448 | 두 번째 왁스칠 끝나 가 나한테 덤비려 하지 마 | du beonjjae wakseu chil kkeutna ga nahante deombiryeo haji ma | korpus-besar |
| 2449 | 미안해, 맥플라이 | mianhae, maekpeulrai | korpus-besar |
| 2450 | 이제 두 번째 왁스칠을 하려던 참이란 말이지 | ije du beonjjae wakseu chireul haryeodeon chamiran mariji | korpus-besar |
| 2451 | 비프는 완전 연구 대상이라니까 | bipeuneun wanjeon yeongu daesangira nikka | korpus-besar |
| 2452 | 늘 뺀질거리려고만 하니. | neul ppaen jil georiryeogoman hani. | korpus-besar |
| 2453 | 고등학교 시절 이후론 늘 내가 한수 위였지 | godeunghakgyo sijeol ihuron neul naega han su wiyeotji | korpus-besar |
| 2454 | 그래도 비프가 아니었다면. | geuraedo bipeuga anieotdamyeon. | korpus-besar |
| 2455 | 맥플라이, 이거 막 도착했어 안녕, 마티 | maekpeulrai, igeo mak dochakhaesseo annyeong, mati | korpus-besar |
| 2456 | 새 책인 것 같아 | sae chaegin geot gata | korpus-besar |
| 2457 | 우주에서의 결투 당신 첫번째 소설이야 | ujueseoui gyeoltu dangsin cheotbeonjjae soseoriya | korpus-besar |
| 2458 | 말했듯이 하고자 하는 의지가 있다면 뭐든지 할 수 있어 | malhaetdeusi hagoja haneun uijiga itdamyeon mwo deunji hal su isseo | korpus-besar |
| 2459 | 마티, 여기 네 차 열쇠 있다 | mati, yeogi ne cha yeolsoe itda | korpus-besar |
| 2460 | 왁스칠 다 끝났어 데이트 준비 끝이야 | wakseu chil da kkeutnasseo deiteu junbi kkeutiya | korpus-besar |
| 2461 | 드라이브 갈래? | deuraibeu galrae? | korpus-besar |
| 2462 | 내 사랑스런 예쁜이! | nae sarangseureon yeppeuni! | korpus-besar |
| 2463 | 날 일주일은 못 본 사람처럼 행동하네 | nal iljuireun mot bon saramcheoreom haengdonghane | korpus-besar |
| 2464 | 전부 괜찮은거야? | jeonbu gwaenchaneungeo ya? | korpus-besar |
| 2465 | 전부 끝내주게 좋아 | jeonbu kkeutnaejuge joa | korpus-besar |
| 2466 | 마티, 나랑 돌아가야 해! | mati, narang doragaya hae! | korpus-besar |
| 2467 | 서둘러 차에 타 | seodulreo chae ta | korpus-besar |
| 2468 | 아니, 전 막 도착했어요 제니퍼도 있다고요 | ani, jeon mak dochakhaesseoyo jenipeodo itdagoyo | korpus-besar |
| 2469 | 새 트럭타고 드라이브 하기로 했어요 | sae teureok tago deuraibeu hagiro haesseoyo | korpus-besar |
| 2470 | 같이 데려가 제니퍼도 관련된 일이야 | gati deryeoga jenipeodo gwanryeondoen iriya | korpus-besar |
| 2471 | 잠깐, 무슨 말씀이세요? | jamkkan, museun malsseumiseyo? | korpus-besar |
| 2472 | 우리 미래에 무슨일이죠? | uri miraee museun irijyo? | korpus-besar |
| 2473 | 너랑 제니퍼는 괜찮은데 너희 애들이 문제야 | neorang jenipeoneun gwaenchaneunde neohui aedeuri munje ya | korpus-besar |
| 2474 | 네 아이들을 어떻게든 바로 잡아야 해 | ne aideureul eotteoke deun baro jabaya hae | korpus-besar |
| 2475 | 우리가 가는 곳엔 길이 필요 없어 | uriga ganeun gosen giri piryo eopseo | korpus-besar |
| 2476 | 내가 얘기했지? | naega yaegihaetji? | korpus-besar |
| 2477 | 빠르게 터널을 파고, 그 뒤 계단을 올라가는거야. | ppareuge teoneoreul pago, geu dwi gyedaneul olraganeungeo ya. | korpus-besar |
| 2478 | 난 여기있네, 홈즈. | nan yeogi itne, homjeu. | korpus-besar |
| 2479 | 잡히면 교수형이라고! | japhimyeon gyosuhyeongirago! | korpus-besar |
| 2480 | 저 악당들이 도망치지 못하게 하시오! | jeo akdangdeuri domangchiji mothage hasio! | korpus-besar |
| 2481 | 난 경시청의 레스트레이드 경감이다. | nan gyeongsicheongui reseuteureideu gyeonggamida. | korpus-besar |
| 2482 | 더 이상 도망칠 곳이 없다네, 친구. | deo isang domangchil gosi eopdane, chingu. | korpus-besar |
| 2483 | 내가 존 클레이에게 해줄 수 있는 말은 | naega jon keulreiege haejul su itneun mareun | korpus-besar |
| 2484 | 런던의 별 볼일 없는 도둑들 중 하나라는 것 뿐이지. | reondeonui byeol boril eopneun dodukdeul jung hana raneun geot ppuniji. | korpus-besar |
| 2485 | 여기 내가 잡았네. | yeogi naega jabatne. | korpus-besar |
| 2486 | 어떻게 된건진 모르겠지만, 어쨋든 자네가 또 한 건 올렸군. | eotteoke doengeonjin moreugetjiman, eojjaetdeun janega tto han geon olryeotgun. | korpus-besar |
| 2487 | 당신과 같은 훌륭한 수사관에게서 나온, 정말 아낌없는 찬사로군. | dangsingwa gateun hulryunghan susagwanegeseo naon, jeongmal akkimeopneun chansa rogun. | korpus-besar |
| 2488 | 그리고, 당신이 여기에 더 할 것이 없다면, | geurigo, dangsini yeogie deo hal geosi eopdamyeon, | korpus-besar |
| 2489 | 이로써 이 사건이 종결되었다고. | irosseo i sageoni jonggyeoldoeeotdago. | korpus-besar |
| 2490 | 선언 하고 싶네. | seoneon hago sipne. | korpus-besar |
| 2491 | 이제 아침으로 훈제연어를 먹을 수 있겠어. | ije achimeuro hunje yeoneoreul meogeul su itgesseo. | korpus-besar |
| 2492 | 잠시 실례하지. | jamsi silryehaji. | korpus-besar |
| 2493 | 망할 빌어먹을 자식! | manghal bireomeogeul jasik! | korpus-besar |
| 2494 | 내가 뭐라 했는데? | naega mwo ra haetneunde? | korpus-besar |
| 2495 | 왓슨, 내가 뭐 잘못 말했나? | watseun, naega mwo jalmot malhaetna? | korpus-besar |
| 2496 | 난 자네가 말한대로 했네. | nan janega malhandaero haetne. | korpus-besar |
| 2497 | 정확하게 자네가 말한대로 했다고. | jeonghwakhage janega malhandaero haetdago. | korpus-besar |
| 2498 | 그래, 나한테 화내는 이유가 뭔데? | geurae, nahante hwa naeneun iyuga mwonde? | korpus-besar |
| 2499 | 나한테 그 이유를 말해주지 않았잖아? | nahante geu iyureul malhaejuji anatjana? | korpus-besar |
| 2500 | 뭐가 잘못됬는지 알고싶단 거지? | mwoga jalmotdoetneunji algosipdan geoji? | korpus-besar |
