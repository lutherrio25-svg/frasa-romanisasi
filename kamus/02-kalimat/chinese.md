# Chinese — Mandarin (MENTAH, tanpa terjemahan)

**Pertanyaan: contoh kalimat asli Mandarin bagaimana — dan tersusunnya pola apa?**

Aturan **identik dengan lapisan karakter & kata** ([`../karakter/README.md`](../00-karakter/README.md),
[`../07-terverifikasi/README.md`](../07-terverifikasi/README.md)): MENTAH tanpa terjemahan ·
sumber+lisensi wajib · verifikasi programatik.

**Pola dasar (tipologi umum): S-P-O (tanpa infleksi)** — dicatat sebagai
struktur; padanan arti kalimat = lapisan `03-arti-dan-bukti` (menyusul).

## Sumber (diverifikasi2026-12-10)

| Sumber | Isi | Lisensi |
|---|---|---|
| **Tatoeba** (`tatoeba.org`, API `from=cmn&sort=created`) | **50 kalimat** — teks Hanzi saja (**1 kalimat salah-label berbahasa Portugis dibuang saat audit**) | **CC BY2.0 FR** — atribusi via ID kalimat |

> Setiap baris membawa **ID Tatoeba** → `tatoeba.org/sentences/<id>` = jejak
> asal + penulis kalimat (syarat atribusi CC BY terpenuhi lewat ID ini).
> Pinyin/romanisasi = domain engine — tidak ikut (konsisten `07-terverifikasi/chinese.md`).

## Kalimat mentah (300)

| # | Kalimat (mentah) | Romanisasi (mesin) | ID |
|---|---|---|
| № | Kalimat | Romanisasi | Sumber |
|---|---|---|---|


## Catatan audit pola [2026-12-17] — DITANDAI, TIDAK DIHAPUS

Baris №1–25 = **kontrak tahap-2** [`alat/uji_tahap2.py`] — wajib tetap utuh.
Baris berikut berstatus **RAGU** menurut audit [tak bisa diputus aturan sederhana;
bukan pelanggaran pola] — ditandai sesuai perintah operator, tidak dihapus:

- №2 — 这个庭院挺漂亮。 — RAGU [predikat tak terdeteksi (POS tak dikenal)]
- №3 — 這牆上怎麼坑坑疤疤的？ — RAGU [kalimat tanya — urutan tak bisa diputus aturan dasar]
- №4 — 信耶穌，得永生。 — RAGU [predikat tak terdeteksi (POS tak dikenal)]
- №8 — 以後跟著我，吃香喝辣，絕不讓弟兄們去當砲灰！ — RAGU [imperatif/seruan — pola kalimat utuh tak bisa diputus]
- №10 — 有点热了，我去开窗。 — RAGU [predikat tak terdeteksi (POS tak dikenal)]
- №12 — 怎么用法语说“谢谢”？ — RAGU [kalimat tanya — urutan tak bisa diputus aturan dasar]
- №15 — 为什么血尝着有铁的味道？ — RAGU [kalimat tanya — urutan tak bisa diputus aturan dasar]
- №23 — 汤姆有赢的可能性吗？ — RAGU [kalimat tanya — urutan tak bisa diputus aturan dasar]
- №25 — 我昨晚睡了八个小时。 — RAGU [predikat tak terdeteksi (POS tak dikenal)]

Semua baris lain di file ini **TAAT** hukum pola-kalimat-dunia.md.
| 1 | 这很容易让人误会。 | zhe hen rong yi rang ren wu hui rongyi wuhui。 | `14152403` |
| 2 | 这个庭院挺漂亮。 | zhe ge ting yuan ting piao liang zhege tingyuan piaoliang。 | `14152391` |
| 3 | 這牆上怎麼坑坑疤疤的？ | zhe qiang shang zen me keng keng ba ba de zheqiang zenme kengkeng baba? | `14151515` |
| 4 | 信耶穌，得永生。 | xin ye su xinyesu xin yesu xinye su,de yong sheng yongsheng。 | `14151016` |
| 5 | 光腳的不怕穿鞋的。 | guang jiao de bu pa chuan xie de guangjiao bupa chuanxie。 | `14148845` |
| 6 | 人在江湖，身不由己。 | ren zai jiang hu renzaijianghu ren zaijianghu renzai jianghu renzaijiang hu,shen bu you ji shenbuyouji shen buyouji shenbu youji shenbuyou ji。 | `14148734` |
| 7 | 有槍便是草頭王。 | you qiang bian shi cao tou wang youqiang bianshi caotou。 | `14147851` |
| 8 | 以後跟著我，吃香喝辣，絕不讓弟兄們去當砲灰！ | yi hou gen zhu wo,chi xiang he la chixianghela chi xianghela chixiang hela chixianghe la,jue bu rang di xiong men qu dang pao hui jueburang dixiong qudang jue burang juebu rang! | `14147850` |
| 9 | 这本字典不太好。 | zhe ben zi dian bu tai hao zheben zidian butaihao bu taihao butai hao。 | `14143428` |
| 10 | 有点热了，我去开窗。 | you dian re le youdian,wo qu kai chuang kaichuang。 | `14143426` |
| 11 | 我不是来这里吵架的。 | wo bu shi lai zhe li chao jia de bushi zheli chaojia。 | `14143421` |
| 12 | 怎么用法语说“谢谢”？ | zen me yong fa yu shuo zenme fayu“xie xie xiexie”? | `14143417` |
| 13 | 信息技术使我们的生活变得更加便利和丰富。 | xin xi ji shu shi wo men de sheng huo bian de geng jia bian li he feng fu xinxijishu women shenghuo biande gengjia bianli fengfu xin xijishu xinxi jishu xinxiji shu。 | `14143410` |
| 14 | IT技术使我们的生活变得更加便利和丰富。 | ITji shu shi wo men de sheng huo bian de geng jia bian li he feng fu jishu women shenghuo biande gengjia bianli fengfu。 | `14143409` |
| 15 | 为什么血尝着有铁的味道？ | wei shen me xue chang zhe you tie de wei dao weishenme xuechang weidao wei shenme weishen me? | `14143404` |
| 16 | 愛美不怕流鼻水。 | ai mei bu pa liu bi shui aimei bupa bishui。 | `14141045` |
| 17 | 我不想追究这是谁的责任。 | wo bu xiang zhui jiu zhe shi shui de ze ren buxiang zhuijiu zeren。 | `14135632` |
| 18 | 办公室搬到4楼了。 | ban gong shi ban dao bangongshi bandao ban gongshi bangong shi4lou le。 | `14135629` |
| 19 | 我打着三份兼职。 | wo da zhe san fen jian zhi dazhe sanfen jianzhi。 | `14135628` |
| 20 | 她简直就是天使。 | ta jian zhi jiu shi tian shi jianzhi jiushi tianshi。 | `14135266` |
| 21 | 我试着写过小说。 | wo shi zhe xie guo xiao shuo woshi xiaoshuo。 | `14135265` |
| 22 | 我看见了一只老鼠。 | wo kan jian le yi zhi lao shu kanjian yizhi laoshu。 | `14135263` |
| 23 | 汤姆有赢的可能性吗？ | tang mu you ying de ke neng xing ma tangmu kenengxing ke nengxing keneng xing? | `14135262` |
| 24 | 规矩就是用来打破的。 | gui ju jiu shi yong lai da po de guiju jiushi yonglai dapo。 | `14135261` |
| 25 | 我昨晚睡了八个小时。 | wo zuo wan shui le ba ge xiao shi zuowan bage xiaoshi。 | `14135258` |
| 26 | 汤姆认识玛丽的父亲。 | tang mu ren shi ma li de fu qin tangmu renshi mali fuqin。 | `14135257` |
| 27 | 我的表姐给我寄了一条围巾。 | wo de biao jie gei wo ji le yi tiao wei jin biaojie yitiao weijin。 | `14133969` |
| 28 | 请大家听听我的想法。 | qing da jia ting ting wo de xiang fa dajia tingting xiangfa。 | `14133800` |
| 29 | 我在找一些有标振假名的简单的漫画。 | wo zai zhao yi xie you biao zhen jia ming de jian dan de man hua yixie biaozhen jiaming jiandan manhua。 | `14133799` |
| 30 | 那真是美好的一天。 | na zhen shi mei hao de yi tian zhenshi meihao yitian。 | `14133798` |
| 31 | 我有必要学一下怎么用法语点菜了。 | wo you bi yao xue yi xia zen me yong fa yu dian cai le biyao yixia zenme fayu diancai。 | `14132506` |
| 32 | 3乘5等于15。 | 3cheng5deng yu dengyu15。 | `14132505` |
| 33 | 把美好的回忆留在心中。 | ba mei hao de hui yi liu zai xin zhong meihao huiyi liuzai xinzhong。 | `14132062` |
| 34 | 或許你可能喜歡看女孩子睡覺。 | huo xu ni ke neng xi huan kan nv hai zi shui jue huoxu keneng xihuan nvhaizi shuijue nv haizi nvhai zi。 | `14132059` |
| 35 | 我们在不同的城市工作。 | wo men zai bu tong de cheng shi gong zuo women butong chengshi gongzuo。 | `14123686` |
| 36 | 我喝水。 | — | 1·我 92·喝 150·水 |
| 37 | 妈妈给我水。 | — | 42·妈妈 128·给 1·我 150·水 |
| 38 | 我看太阳。 | — | 1·我 101·看 147·太阳 |
| 39 | 他知道。 | — | 3·他 103·知道 |
| 40 | 我 看 水 | wo kan shui | contoh pola turunan mesin [dari 01] |
| 41 | 我 看 饭 | wo kan fan | contoh pola turunan mesin [dari 01] |
| 42 | 我 给 水 | wo gei shui | contoh pola turunan mesin [dari 01] |
| 43 | 我 给 饭 | wo gei fan | contoh pola turunan mesin [dari 01] |
| 44 | 我今天有空。 | waga ima ten yuu kuu 。 | `333310` |
| 45 | 我吃豆腐。 | waga toufu 。 | `3380557` |
| 46 | 祝你生日快樂。 | shuku hi kairaku 。 | `13511810` |
| 47 | 這工作很困難 | saku nan | `6388887` |
| 48 | 海嘯襲擊日本。 | kai shiyoo ka sa ne nippon 。 | `13519472` |
| 49 | 放在外头的几个空纸箱被人捡走了。 | houzai gai tsukue hi hito ryou 。 | `13913368` |
| 50 | 我還有問題。 | waga mondai 。 | `10538064` |
| 51 | 我不知道。 | waga fuchi dou 。 | `10` |
| 52 | 我一天到晚看电视。 | waga itten itaru 。 | `10019658` |
| 53 | 他们什么都不给。 | ta fu 。 | `10019763` |
| 54 | 您无法添加这个句子，因为以下句子已经存在。 | hou tenka kushi moto shimo no ku ko sonzai 。 | `10056007` |
| 55 | 我非常喜欢跳舞。 | waga hijouki mai 。 | `10062417` |
| 56 | 我们有一些令人鼓舞的消息。 | waga ichi sarei nin kobuteki shouso ku 。 | `10099066` |
| 57 | 我们在下周的这个时候要做些什么呢。 | waga shita shuuteki you 。 | `10157008` |
| 58 | 把我的钱给我。 | wa ga teki ware 。 | `10182745` |
| 59 | 台湾不是泰国。 | tai wanfu ze tai koku 。 | `10188039` |
| 60 | 给我老公打电话。 | roukou da 。 | `10199327` |
| 61 | 钱不是万能的。 | ze bannouteki 。 | `1021007` |
| 62 | 箭头表示行进方向。 | ya hyouji gyou houkou 。 | `10245928` |
| 63 | 我不知道，我也不想知道。 | waga fuchi dou ware nari fu sou to mo michi 。 | `10258117` |
| 64 | 他不能来了。 | ta funou rai ryou 。 | `10260734` |
| 65 | 我不讨厌你。 | waga fu 。 | `10260741` |
| 66 | 湯姆被逮捕了。 | yu tai ho ryou 。 | `10263760` |
| 67 | 我這段時間在東京工作。 | waga jikanzai toukyou kousaku 。 | `10268542` |
| 68 | 我的母親想讓我去瑞士上學。 | wareteki haha oya omoeru yuzuru ware saruzu ishi jougaku 。 | `10268733` |
| 69 | 和你的朋友們玩兒去。 | wa hou yuu 。 | `10270534` |
| 70 | 我出生不久之後我的爺爺就去世了。 | waga shusshiyoo fuhisa yukigo ga te ki ji i ji i sei ryou 。 | `10272601` |
| 71 | 我出生不久之後我的外公就去世了。 | waga shusshiyoo fuhisa yukigo ga teki ga i kou sei ryou 。 | `10272602` |
| 72 | 我母親在高中教書。 | waga haha oya ari da ka chuu kyou sho 。 | `10280080` |
| 73 | 有人把我的錢都偷了。 | yuu ji n wa ga teki sen to 。 | `10280089` |
| 74 | 你們可以在這兒學習。 | ka motsu zai gaku 。 | `10283285` |
| 75 | 雨剛停了，我們走吧。 | ame goutei ryou waga 。 | `10283400` |
| 76 | 他從不睡覺。 | ta nemui satoru 。 | `10299648` |
| 77 | 你不用著急。 | you chokyuu 。 | `10301540` |
| 78 | 我1977年在大阪市出生。 | ware 1 9 7 nenzai oosaka shi shusshou 。 | `10301555` |
| 79 | 別癡心幻想了。 | betsu chi shinge n sou ryou 。 | `10325725` |
| 80 | 我昨晚做了個很奇怪的夢。 | waga saku ryouko kaite ki yume 。 | `10325748` |
| 81 | 我昨晚做了個奇怪的夢。 | waga saku ryouko kikkaiteki yume 。 | `10326058` |
| 82 | 我們認得這首歌。 | waga toku uta 。 | `10329367` |
| 83 | 我們越早開始做就會越早做完。 | waga haya ka ishi kai koshi wa ya 。 | `10332882` |
| 84 | 我不認識他。 | waga fu nin shiki hoka 。 | `10332956` |
| 85 | 那不是我的車。 | na fuze ga teki kuruma 。 | `10334408` |
| 86 | 那不是我在找的東西。 | na fu ze waga zai to uzai 。 | `10335029` |
| 87 | 沒人知道她的名字。 | tomo michi myouji 。 | `10358847` |
| 88 | 原諒她。 | hara ryou 。 | `10360673` |
| 89 | 我們坐地鐵去吧。 | waga chi tetsu saru 。 | `10362492` |
| 90 | 湯姆在外頭玩兒呢。 | yu so to atama 。 | `10362524` |
| 91 | 我的膝蓋疼。 | ware tekishi tsugai 。 | `10368432` |
| 92 | 我朋友的父親是位有名的作家。 | waga hou yuuteki chichi oya ze kurai yuumeiteki sakka 。 | `10368479` |
| 93 | 你会跳多高，就跳多高。 | toberu ooi da ka ooi da ka 。 | `1039696` |
| 94 | 好像挺有趣。 | kou zou chou yuu omomuki 。 | `1039974` |
| 95 | 行，你赢了。 | kou ryou 。 | `10449478` |
| 96 | 好吧，你赢了。 | kou ryou 。 | `10449481` |
| 97 | 完成你的工作。 | kansei kousaku 。 | `10457866` |
| 98 | 世上有三種人：會數數的和不會數數的。 | se jouu mitane nin kai suu suute ki wa fu kai suu suute ki 。 | `10478499` |
| 99 | 我會把它拿回來的。 | waga kai wa ka i 。 | `10481698` |
| 100 | 我父親剛回到日本。 | waga chichi oya gou kai itaru nippon 。 | `10484886` |
| 101 | 妳是世上最美的姑娘。 | se jousaibiteki ku nyan 。 | `10484897` |
| 102 | 我一無所有。 | waga ichi mushoyuu 。 | `10485475` |
| 103 | 汤姆可能受伤了。 | kanou ju 。 | `10491167` |
| 104 | 他出生在俄羅斯。 | ta shutsu seizai ni wakara koko 。 | `10495862` |
| 105 | 他不是我的男朋友，他是我的哥哥。 | ta fuze ga teki otoko hou yuu ta ze ga teki ka ka 。 | `10495869` |
| 106 | 他不是我男友，他是我弟。 | ta fu ze waga otoko to mo ta ze waga otouto 。 | `10495870` |
| 107 | 你們可以把車停到旅館背後。 | ka i wa shatei itaru ryokan wa i go 。 | `10510970` |
| 108 | 我不相信黑貓與厄運有關係。 | waga fu sou shi n kuro ya ku un yuu kankei 。 | `10526741` |
| 109 | 但願我會游泳啊。 | tadashi gan waga ka i yuu e i 。 | `10530641` |
| 110 | 別對他有太高的期望。 | betsu tai hoka yuuta da ka tekiki mochi 。 | `10531116` |
| 111 | 我咀嚼困難。 | waga soshaku konnan 。 | `10540056` |
| 112 | 好，算你贏。 | yoshimi san 。 | `10540064` |
| 113 | 我們管我們的狗叫Johnnie。 | waga ga inu sakebi J o h n n i e 。 | `10547942` |
| 114 | 別讓我笑出來。 | betsu yuzuru waga warai dekiru 。 | `10569124` |
| 115 | 她不想要小孩兒。 | sou you shou 。 | `10579601` |
| 116 | 我受不了了。 | ware ukefu ryou ryou 。 | `10600450` |
| 117 | 我们觉得他一会儿就会回来。 | waga tokuta ichie kai kai rai 。 | `10606777` |
| 118 | 告訴她們我不喝酒。 | koku so waga fu katsu shu 。 | `10645554` |
| 119 | 我看电视时睡着了。 | wo kan dian shi shi shui zhao le。 | `10696071` |
| 120 | 你是安全的。 | ni shi an quan de。 | `10699370` |
| 121 | 汤姆，谢谢你。 | tang mu,xie xie ni。 | `10704615` |
| 122 | 这本笔记本不是你的，是他的。 | zhe ben bi ji ben bu shi ni de,shi ta de。 | `10707389` |
| 123 | 湯姆睡得不夠。 | tang mu shui de bu gou。 | `10715272` |
| 124 | 我和汤姆说了，我觉得这个主意很好。 | wo he tang mu shuo le,wo jue de zhe ge zhu yi hen hao。 | `10731126` |
| 125 | 完成了。 | wan cheng le。 | `10981488` |
| 126 | 你必须在两点半之前完成它。 | ni bi xu zai liang dian ban zhi qian wan cheng ta。 | `10982825` |
| 127 | 抱歉... | bao qian... | `10983687` |
| 128 | 回答。 | hui da。 | `10983902` |
| 129 | 我的汉语不太好。 | wo de han yu bu tai hao。 | `1105572` |
| 130 | 我已經搬出去了。 現在我自己一個人住。 | wo yi jing ban chu qu le。 xian zai wo zi ji yi ge ren zhu。 | `11060891` |
| 131 | 這個程式無法在DOS模式下執行。 | zhe ge cheng shi wu fa zaiDOSmo shi xia zhi xing。 | `11110227` |
| 132 | 明天是我的生日，而我將會17歲。 | ming tian shi wo de sheng ri,er wo jiang hui17sui。 | `1112832` |
| 133 | 我一次也没见过他。 | wo yi ci ye mei jian guo ta。 | `11236323` |
| 134 | 我不看报纸。 | wo bu kan bao zhi。 | `11239872` |
| 135 | 禁止吐痰。 | jin zhi tu tan。 | `11239888` |
| 136 | 请原谅我吧。 | qing yuan liang wo ba。 | `11243419` |
| 137 | 我還沒有準備好。 | wo hai mei you zhun bei hao。 | `1132275` |
| 138 | 如果我把這件事告訴媽媽，她會很擔心的，所以我想還是不說比較好。 | ru guo wo ba zhe jian shi gao su ma ma,ta hui hen dan xin de,suo yi wo xiang hai shi bu shuo bi jiao hao。 | `1132287` |
| 139 | 人們對語言的起源作出過許多猜想，但是真實的情況其實根本沒有人知道。 | ren men dui yu yan de qi yuan zuo chu guo xu duo cai xiang,dan shi zhen shi de qing kuang qi shi gen ben mei you ren zhi dao。 | `1132295` |
| 140 | 他们在聊天。 | ta men zai liao tian。 | `11510522` |
| 141 | 他把包放在桌子下面。 | ta ba bao fang zai zhuo zi xia mian。 | `11524950` |
| 142 | 我想要永远活下去。 | wo xiang yao yong yuan huo xia qu。 | `1171203` |
| 143 | 我弟弟在看電視。 | wo di di zai kan dian shi。 | `1178261` |
| 144 | 閉眼睡覺。 | bi yan shui jue。 | `1178956` |
| 145 | 這件事很重要。 | zhe jian shi hen zhong yao。 | `1178969` |
| 146 | 他們一個一個死亡。 | ta men yi ge yi ge si wang。 | `1179156` |
| 147 | 世界上有超過一百五十個國家。 | shi jie shang you chao guo yi bai wu shi ge guo jia。 | `1180689` |
| 148 | 到底發生了什麽事。 | dao di fa sheng le shen mo shi。 | `1180717` |
| 149 | 上帝就是造物主。天空，土地以及人类，一切都出自上帝之手，除了上帝自身以外。 | shang di jiu shi zao wu zhu。tian kong,tu di yi ji ren lei,yi qie dou chu zi shang di zhi shou,chu le shang di zi shen yi wai。 | `1185688` |
| 150 | 你最好把烟戒掉。 | ni zui hao ba yan jie diao。 | `1190255` |
| 151 | 這個永遠完不了了。 | zhe ge yong yuan wan bu liao le。 | `12` |
| 152 | 如果一個人在成人前沒有機會習得目標語言，他對該語言的認識達到母語者程度的機會是相當小的。 | ru guo yi ge ren zai cheng ren qian mei you ji hui xi de mu biao yu yan,ta dui gai yu yan de ren shi da dao mu yu zhe cheng du de ji hui shi xiang dang xiao de。 | `1205914` |
| 153 | 我動不了。 | wo dong bu liao。 | `12162573` |
| 154 | 他們在下棋。 | ta men zai xia qi。 | `1219096` |
| 155 | 每個人都應該做自己命運的主人。 | mei ge ren dou ying gai zuo zi ji ming yun de zhu ren。 | `1221042` |
| 156 | 說的比做的簡單。 | shuo de bi zuo de jian dan。 | `1221259` |
| 157 | 在夏天的晚上，我們睡得不是很好。 | zai xia tian de wan shang,wo men shui de bu shi hen hao。 | `1225672` |
| 158 | 我在等他。 | wo zai deng ta。 | `1227093` |
| 159 | 我的眼睛疼。 | wo de yan jing teng。 | `12278115` |
| 160 | 不知道他什麼時候才回來。 | bu zhi dao ta shen me shi hou cai hui lai。 | `12278141` |
| 161 | 明白。 | ming bai。 | `12278487` |
| 162 | 你可以回家。 | ni ke yi hui jia。 | `1228436` |
| 163 | 站起來。 | zhan qi lai。 | `1231042` |
| 164 | 我覺得湯姆說謊。 | wo jue de tang mu shuo huang。 | `12336154` |
| 165 | 此事故发生在周日3点左右。 | ci shi gu fa sheng zai zhou ri3dian zuo you。 | `1235425` |
| 166 | 為了健康，我不再抽菸。 | wei le jian kang,wo bu zai chou yan。 | `1239324` |
| 167 | 他为了孩子的幸福，拼命的工作。 | ta wei le hai zi de xing fu,pin ming de gong zuo。 | `12422336` |
| 168 | 無人准翻譯此句。 | wu ren zhun fan yi ci ju。 | `12433893` |
| 169 | 我作業做完了，想睡覺了，可是又到得去上學的時候了。 | wo zuo ye zuo wan le,xiang shui jue le,ke shi you dao de qu shang xue de shi hou le。 | `12435658` |
| 170 | 所有人的作品，不管是文學、音樂、畫作、建築或者任何載體的，都是他自己的肖像。 | suo you ren de zuo pin,bu guan shi wen xue、yin le、hua zuo、jian zhu huo zhe ren he zai ti de,dou shi ta zi ji de xiao xiang。 | `12487887` |
| 171 | 我们相信上帝。 | wo men xiang xin shang di。 | `12615504` |
| 172 | 我爬山。 | wo pa shan。 | `1266522` |
| 173 | 我在战争中失去了手臂。 | wo zai zhan zheng zhong shi qu le shou bi。 | `12686213` |
| 174 | 希望你喜欢黎巴嫩菜肴。 | xi wang ni xi huan li ba nen cai yao。 | `12686314` |
| 175 | 他在一家工廠工作。 | ta zai yi jia gong chang gong zuo。 | `1278566` |
| 176 | 禁止越過白線。 | jin zhi yue guo bai xian。 | `12838586` |
| 177 | 湯姆試著克制笑容。 | tang mu shi zhu ke zhi xiao rong。 | `12850468` |
| 178 | 我不會打麻將。 | wo bu hui da ma jiang。 | `12963949` |
| 179 | 我只是不知道應該說什麼而已…… | wo zhi shi bu zhi dao ying gai shuo shen me er yi...... | `13` |
| 180 | 他被車撞了之後便過世了。 | ta bei che zhuang le zhi hou bian guo shi le。 | `1304158` |
| 181 | 這隻腕表需要修理。 | zhe zhi wan biao xu yao xiu li。 | `13108738` |
| 182 | 她強迫他坐下。 | ta qiang po ta zuo xia。 | `13108753` |
| 183 | 那些人一見面就吵架。 | na xie ren yi jian mian jiu chao jia。 | `13109154` |
| 184 | 初次見面。 | chu ci jian mian。 | `13117522` |
| 185 | 認識他的人都愛慕他。 | ren shi ta de ren dou ai mu ta。 | `13119407` |
| 186 | 我沒想要讓你難堪。 | wo mei xiang yao rang ni nan kan。 | `13138228` |
| 187 | 沒人能理解。 | mei ren neng li jie。 | `13138832` |
| 188 | 待在家裡。 | dai zai jia li。 | `13138840` |
| 189 | 以姓名搜尋。 | yi xing ming sou xun。 | `13138986` |
| 190 | 我從九點工作到六點。 | wo cong jiu dian gong zuo dao liu dian。 | `13150721` |
| 191 | 控制住自己。 | kong zhi zhu zi ji。 | `13153758` |
| 192 | 所有蘋果都是紅色的。 | suo you ping guo dou shi hong se de。 | `13167233` |
| 193 | 我出生在韓國。 | wo chu sheng zai han guo。 | `13189765` |
| 194 | 我很害怕。 | wo hen hai pa。 | `13194090` |
| 195 | 湯姆在看報紙。 | tang mu zai kan bao zhi。 | `13195171` |
| 196 | 湯姆在看報。 | tang mu zai kan bao。 | `13195172` |
| 197 | 瑪格準備早餐。 | ma ge zhun bei zao can。 | `13199768` |
| 198 | 我今天早上在電視上看到新聞了。 | wo jin tian zao shang zai dian shi shang kan dao xin wen le。 | `13202203` |
| 199 | 請翻譯這個。 | qing fan yi zhe ge。 | `13203790` |
| 200 | 我不是在開玩笑。 | wo bu shi zai kai wan xiao。 | `13205094` |
| 201 | 他的脾氣不受控制。 | ta de pi qi bu shou kong zhi。 | `13206405` |
| 202 | 從現在開始，請叫我湯姆。 | cong xian zai kai shi,qing jiao wo tang mu。 | `13209513` |
| 203 | 她好想知道。 | ta hao xiang zhi dao。 | `13210554` |
| 204 | 她想知道。 | ta xiang zhi dao。 | `13210555` |
| 205 | 她想要知道。 | ta xiang yao zhi dao。 | `13210556` |
| 206 | 你必須去上學。 | ni bi xu qu shang xue。 | `13215148` |
| 207 | 我的生日是十月二十號。 | wo de sheng ri shi shi yue er shi hao。 | `13222152` |
| 208 | 一口气吹灭生日蛋糕上所有的蜡烛。 | yi kou qi chui mie sheng ri dan gao shang suo you de la zhu。 | `1323477` |
| 209 | 別擔心，一切都會好轉。 | bie dan xin,yi qie dou hui hao zhuan。 | `13235732` |
| 210 | 我應該學習日語。 | wo ying gai xue xi ri yu。 | `13236016` |
| 211 | 我必須學習日語。 | wo bi xu xue xi ri yu。 | `13236018` |
| 212 | 阿拉伯語的語法很難理解。 | a la bo yu de yu fa hen nan li jie。 | `13236120` |
| 213 | 我們去看電影吧。 | wo men qu kan dian ying ba。 | `13236502` |
| 214 | 她在機場工作。 | ta zai ji chang gong zuo。 | `13237584` |
| 215 | 我知道他会接受的。 | wo zhi dao ta hui jie shou de。 | `1323983` |
| 216 | 母親是唯一一個真正理解我的人。 | mu qin shi wei yi yi ge zhen zheng li jie wo de ren。 | `1324918` |
| 217 | 他强迫她坐下。 | ta qiang po ta zuo xia。 | `1325243` |
| 218 | 他們將會幫忙。 | ta men jiang hui bang mang。 | `13261939` |
| 219 | 不要放棄。 | bu yao fang qi。 | `13263289` |
| 220 | 我很晚上床睡覺。 | wo hen wan shang chuang shui jue。 | `13264858` |
| 221 | 我很晚起床。 | wo hen wan qi chuang。 | `13264859` |
| 222 | 跑。 | pao。 | `13276165` |
| 223 | 如果他当时再小心一点点，事故就不会发生了。 | ru guo ta dang shi zai xiao xin yi dian dian,shi gu jiu bu hui fa sheng le。 | `1328064` |
| 224 | 我肯定你会成功。 | wo ken ding ni hui cheng gong。 | `1328174` |
| 225 | 我聽不到你。 | wo ting bu dao ni。 | `13319053` |
| 226 | 我聽不到你喔。 | wo ting bu dao ni o。 | `13319054` |
| 227 | 人不吃東西就會死。 | ren bu chi dong xi jiu hui si。 | `1343283` |
| 228 | 無關緊要。 | wu guan jin yao。 | `13502089` |
| 229 | 我在讀書。 | wo zai du shu。 | `13524061` |
| 230 | 我告訴警察了。 | wo gao su jing cha le。 | `13524181` |
| 231 | 從這裡開始。 | cong zhe li kai shi。 | `13531819` |
| 232 | 湯姆叫了起來。 | tang mu jiao le qi lai。 | `13532031` |
| 233 | 我不太知道從哪裡開始。 | wo bu tai zhi dao cong na li kai shi。 | `13532042` |
| 234 | 湯姆唱起「生日快樂」來。 | tang mu chang qi「sheng ri kuai le」lai。 | `13532045` |
| 235 | 對不起，我遲到了。 | dui bu qi,wo chi dao le。 | `13549431` |
| 236 | 那把刀太鈍了，根本切不動肉，我只好拿出我的小刀。 | na ba dao tai dun le,gen ben qie bu dong rou,wo zhi hao na chu wo de xiao dao。 | `13549536` |
| 237 | 我希望我們的教室有冷氣。 | wo xi wang wo men de jiao shi you leng qi。 | `13573511` |
| 238 | 他下個月要去那裡。 | ta xia ge yue yao qu na li。 | `13575543` |
| 239 | 湯姆不是馬。 | tang mu bu shi ma。 | `13578803` |
| 240 | 让我们开始吧。 | rang wo men kai shi ba。 | `1358651` |
| 241 | 我知道這是你的主意。 | wo zhi dao zhe shi ni de zhu yi。 | `13600252` |
| 242 | 他的头撞倒了一块岩石。 | ta de tou zhuang dao le yi kuai yan shi。 | `1361954` |
| 243 | 他们一个接着一个地离开了。 | ta men yi ge jie zhe yi ge di li kai le。 | `1361969` |
| 244 | 你可以选择任何你想要的。 | ni ke yi xuan ze ren he ni xiang yao de。 | `1361976` |
| 245 | 等你。 | deng ni。 | `13631148` |
| 246 | 他們把湯姆銬起來了。 | ta men ba tang mu kao qi lai le。 | `13656783` |
| 247 | 歷史自會重演。 | li shi zi hui chong yan。 | `1365924` |
| 248 | 我现在还没有吃过午饭。 | wo xian zai hai mei you chi guo wu fan。 | `1366179` |
| 249 | 他給我們看了一些照片。 | ta gei wo men kan le yi xie zhao pian。 | `13671134` |
| 250 | 我無法回答你的問題。 | wo wu fa hui da ni de wen ti。 | `1368309` |
| 251 | 我正在给妈妈写信。 | wo zheng zai gei ma ma xie xin。 | `13717742` |
| 252 | Tom没有找到他要找到东西。 | Tommei you zhao dao ta yao zhao dao dong xi。 | `13717749` |
| 253 | 你明天應該給湯姆打電話。 | ni ming tian ying gai gei tang mu da dian hua。 | `13736372` |
| 254 | 這張圖片經過數位修改。 | zhe zhang tu pian jing guo shu wei xiu gai。 | `13736377` |
| 255 | 問題是我們錢不夠。 | wen ti shi wo men qian bu gou。 | `13738277` |
| 256 | 我们必须找出问题的根源。 | wo men bi xu zhao chu wen ti de gen yuan。 | `13748480` |
| 257 | 我觉得邮局还没开门。 | wo jue de you ju hai mei kai men。 | `13749874` |
| 258 | 没人问你这个。 | mei ren wen ni zhe ge。 | `13751977` |
| 259 | 我只認識一百來個國字。 | wo zhi ren shi yi bai lai ge guo zi。 | `13837444` |
| 260 | 還有誰有問題？就你吧，穿白色上衣的那位。 | hai you shui you wen ti?jiu ni ba,chuan bai se shang yi de na wei。 | `13838901` |
| 261 | 我做了蘑菇汤。 | wo zuo le mo gu tang。 | `13839306` |
| 262 | 我們決定延長申請截止日期。 | wo men jue ding yan zhang shen qing jie zhi ri qi。 | `13847476` |
| 263 | 我看到湯姆推著嬰兒車走在人行道上。 | wo kan dao tang mu tui zhu ying er che zou zai ren xing dao shang。 | `13854216` |
| 264 | 此公式對所有實部大於零的複數 z 均成立。 | ci gong shi dui suo you shi bu da yu ling de fu shu z jun cheng li。 | `13857121` |
| 265 | 不要閉上眼睛。 | bu yao bi shang yan jing。 | `1387312` |
| 266 | 那你就可以反駁他。 | na ni jiu ke yi fan bo ta。 | `13876586` |
| 267 | 我們開始吧。 | wo men kai shi ba。 | `13882153` |
| 268 | 你不想去的話不必去。 | ni bu xiang qu de hua bu bi qu。 | `1388516` |
| 269 | 杨不是很喜欢我的朋友。 | yang bu shi hen xi huan wo de peng you。 | `13890317` |
| 270 | 已经开始下雨了。 | yi jing kai shi xia yu le。 | `13893352` |
| 271 | 我必须走了。 | wo bi xu zou le。 | `13897396` |
| 272 | 这句话虽然语法没错，但我认为现实中几乎没人会这么说。 | zhe ju hua sui ran yu fa mei cuo,dan wo ren wei xian shi zhong ji hu mei ren hui zhe me shuo。 | `13901046` |
| 273 | 我不會傷害你。 | wo bu hui shang hai ni。 | `1393487` |
| 274 | 需要我的時候就打給我吧。 | xu yao wo de shi hou jiu da gei wo ba。 | `1398678` |
| 275 | 他的新小說將會在下個月出版。 | ta de xin xiao shuo jiang hui zai xia ge yue chu ban。 | `1398680` |
| 276 | 我們應該好好照顧父母。 | wo men ying gai hao hao zhao gu fu mu。 | `1399778` |
| 277 | 希望她會幫我吧。 | xi wang ta hui bang wo ba。 | `1401688` |
| 278 | 汤姆的吃相象只猪. | tang mu de chi xiang xiang zhi zhu. | `1401825` |
| 279 | 汤姆踢了玛丽。 | tang mu ti le ma li。 | `1405441` |
| 280 | 汤姆掉进了池塘。 | tang mu diao jin le chi tang。 | `1408023` |
| 281 | 这将永远继续下去。 | zhe jiang yong yuan ji xu xia qu。 | `1411602` |
| 282 | 疼痛消失了。 | teng tong xiao shi le。 | `1411730` |
| 283 | 我记得见过他。 | wo ji de jian guo ta。 | `1415766` |
| 284 | 她开始哭泣。 | ta kai shi ku qi。 | `1416086` |
| 285 | 她在银行工作。 | ta zai yin hang gong zuo。 | `1419300` |
| 286 | 日本的新學年在四月開始。 | ri ben de xin xue nian zai si yue kai shi。 | `1423383` |
| 287 | 沒有人知道未來會發生什麼事。 | mei you ren zhi dao wei lai hui fa sheng shen me shi。 | `1423385` |
| 288 | 我不是加拿大人。 | wo bu shi jia na da ren。 | `1423388` |
| 289 | 是史密斯先生教我使用那台机器的。 | shi shi mi si xian sheng jiao wo shi yong na tai ji qi de。 | `1426525` |
| 290 | 这是一个你必须自己解决的问题。 | zhe shi yi ge ni bi xu zi ji jie jue de wen ti。 | `1426531` |
| 291 | 他将他的成功归功于好运。 | ta jiang ta de cheng gong gui gong yu hao yun。 | `1438327` |
| 292 | 看起来像个苹果。 | kan qi lai xiang ge ping guo。 | `1438409` |
| 293 | 不知是谁在敲门。 | bu zhi shi shui zai qiao men。 | `1438471` |
| 294 | 我没有其他更好的事情去做。 | wo mei you qi ta geng hao de shi qing qu zuo。 | `1446800` |
| 295 | 我将考虑考虑。 | wo jiang kao lv kao lv。 | `1446908` |
| 296 | 我打算向她求婚。 | wo da suan xiang ta qiu hun。 | `1446918` |
| 297 | 我永遠不會離開你。 | wo yong yuan bu hui li kai ni。 | `1449866` |
| 298 | 我感到房子在搖動。 | wo gan dao fang zi zai yao dong。 | `1452247` |
| 299 | 語言一定要自學才會學得好。 | yu yan yi ding yao zi xue cai hui xue de hao。 | `1452301` |
| 300 | 你是唯一一個能夠幫我的人。 | ni shi wei yi yi ge neng gou bang wo de ren。 | `1455148` |
