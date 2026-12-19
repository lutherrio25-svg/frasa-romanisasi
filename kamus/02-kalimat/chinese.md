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
| 301 | 我叫Tom。 | waga sakebi T o m 。 | `1850476` |
| 302 | 热死了！ | ryou ! | `4515027` |
| 303 | 我叫湯姆。 | waga sakebi yu 。 | `6292456` |
| 304 | 土星是太陽系中的第二大行星。 | do sei ze taiyou keichuuteki da i ni tai kou sei 。 | `13605119` |
| 305 | 你的衬衫脏了。 | ni de chen shan zang le 。 | `13911124` |
| 306 | 我們試試看！ | waga miru miru ! | `1` |
| 307 | 我没买面包。 | waga bo tsu tsutsumi 。 | `10002066` |
| 308 | 我没钱了。 | waga bo tsu 。 | `10019726` |
| 309 | 你认真的？ | shinteki ? | `10024445` |
| 310 | 你睡着了吗？ | gi ryou ? | `10024485` |
| 311 | 我比你聪明。 | waga hi mei 。 | `1004691` |
| 312 | 这个几块？ | tsukue ? | `10052320` |
| 313 | 这个多少钱？ | ta shou ? | `10052325` |
| 314 | 我懂。 | waga 。 | `10052400` |
| 315 | 你说英语吗？ | ei ? | `10052415` |
| 316 | 我很疲惫。 | waga 。 | `10058468` |
| 317 | 托马斯小姐教我们历史。 | taku shao jekyou wagashi 。 | `10059326` |
| 318 | 无意冒犯！ | bou han ! | `10064220` |
| 319 | 随便！ | sui bian ! | `10064230` |
| 320 | 祝贺！ | shuku ! | `10066362` |
| 321 | 你喜欢阅读吗？ | ni xi huan yue du ma ? | `10073076` |
| 322 | 还在等什么呢！ | tou ! | `10083987` |
| 323 | 我是你。 | waga ze 。 | `10121659` |
| 324 | 我们测量了这条河的深度。 | waga ryou ryou kawateki shindo 。 | `10160409` |
| 325 | 他是我的老朋友。 | ta ze ga teki rou hou yuu 。 | `10182749` |
| 326 | 突然间，玛丽和我孤身一人。 | totsuzen waga komihitori 。 | `10184252` |
| 327 | 加拿大毗邻阿拉斯加州。 | ka da daia heshageru kaku ka shuu 。 | `10188619` |
| 328 | 欢迎来到维基百科。 | rai itaru hyakka 。 | `10188662` |
| 329 | 新加坡是城邦。 | shin ka wa ze joukuni 。 | `10189714` |
| 330 | 我身上没有钱。 | waga shinjou bo tsu yuu 。 | `10192320` |
| 331 | 世界语语法很简单。 | sekai hou 。 | `10192360` |
| 332 | 柴门霍夫是世界语的创造者。 | shibaotto ze sekaisha 。 | `10192374` |
| 333 | 我哭了整个晚上。 | waga sei ue 。 | `1019302` |
| 334 | 我是个会计师。 | waga ze 。 | `10193684` |
| 335 | 联合国的正式语文是阿拉伯文，中文，英文，法文，俄文，和西班牙文。 | kokuteki seishiki zea heshageru haku bun chuu bun e i bun hou bun niwakabun wa su pe in bun 。 | `10194160` |
| 336 | 我！ | ware ! | `10194940` |
| 337 | 我在街上遇到他。 | waga zai ga ijou hoka 。 | `1019864` |
| 338 | 很高興再次見到你。 | kyou sai tsugi miru itaru 。 | `1020002` |
| 339 | 你昨晚在哪里？ | ni zuo wan zai na li ? | `1020100` |
| 340 | 他们是演员。 | ta 。 | `1020113` |
| 341 | 你疯了吗？ | ryou ? | `1020119` |
| 342 | 我想当医生。 | waga sou atari i sei 。 | `10227809` |
| 343 | 所以你来自另外一个星球？ | yuenji ichi tama ? | `10230462` |
| 344 | 這是湯姆的手套。 | yu shutou 。 | `10256221` |
| 345 | 別把我的電話號碼給湯姆。 | betsu wa ga teki denwa kyuutou 。 | `10256754` |
| 346 | 你相信上帝嗎？ | shinjoutei ? | `10256763` |
| 347 | 湯姆很嚴格。 | yu 。 | `10256957` |
| 348 | 我不恨你。 | waga fuhan 。 | `10260742` |
| 349 | 这是一座房子，那是一座清真寺。 | ichiza fusako na ze ichiza seishinji 。 | `10260756` |
| 350 | 我怀疑他的故事。 | waga tateki koji 。 | `10260785` |
| 351 | 这是本有趣的书，不是吗？ | ho n yuu omomukiteki fu ze ? | `10262024` |
| 352 | 痛！ | itai ! | `10271702` |
| 353 | 我幹了什麼？ | waga kan ryou in mo ? | `10272105` |
| 354 | 我們聽點音樂吧。 | wagaten onraku 。 | `10275082` |
| 355 | 我們七點鐘吃早飯。 | waga nanaten shiyoohan 。 | `10275083` |
| 356 | 到我家来吧。 | itaru waga kerai 。 | `10275185` |
| 357 | 那頂帽子很配湯姆。 | na chou boushi yu 。 | `10280122` |
| 358 | 這句不對。 | futai 。 | `10280138` |
| 359 | 我的兒子！ | ware teki ! | `10287435` |
| 360 | 別再打我了！ | betsu sai da waga ryou ! | `10299642` |
| 361 | 你想要些茶嗎？ | yousa cha ? | `10301349` |
| 362 | 我們放學以後做吧。 | waga gaku i go 。 | `10303606` |
| 363 | 這是我的電郵地址。 | gateki denshi 。 | `1030368` |
| 364 | 你們是什麼時候開始戴隱形眼鏡的呀？ | ze in mo ji kou kai shitai megane teki ? | `10304820` |
| 365 | 湯姆太老了。 | yu rou ryou 。 | `10305689` |
| 366 | 我的車昨晚被偷了。 | waga matoshasaku 。 | `10305692` |
| 367 | 您要去哪兒？ | saru ? | `10305949` |
| 368 | 你臉色看起來好蒼白。你沒事吧？ | iro miruki souhaku koto ? | `10308334` |
| 369 | 您喜歡巧克力嗎？ | katsu ri yoku ? | `10308988` |
| 370 | 雨一連下了一星期。 | ame ichi ren ka ryoui chi sei ki 。 | `10311633` |
| 371 | 她住在鄉下。 | zai 。 | `10311934` |
| 372 | 湯姆怕啥呀？ | yu ? | `10314045` |
| 373 | 湯姆是左撇子。 | yu hidari 。 | `10314319` |
| 374 | 週日見！ | shuuji tsu mi ! | `10314792` |
| 375 | 我已經不像從前那樣健康了。 | waga fuzou na kou ryou 。 | `10317613` |
| 376 | 我来自泰国。 | waga rai jitai koku 。 | `10320036` |
| 377 | 他現在在寫一本書。 | ta genzaizai honsho 。 | `10320534` |
| 378 | 瑪麗在機場。 | zai kijou 。 | `10320604` |
| 379 | 他曉得你做了什麼嗎？ | ta akatsuki toku ryou in mo ? | `10324243` |
| 380 | 貓會做夢嗎？ | mao hui zuo meng ma ? | `10325708` |
| 381 | 別做夢了。 | betsu ryou 。 | `10325722` |
| 382 | 這是場夢嗎？ | ba yume ? | `10325726` |
| 383 | 我在我的夢裡見到了你們。 | waga zai ga teki muri miru itaru ryou 。 | `10326062` |
| 384 | 我在我的夢裡見到了你。 | waga zai ga teki muri miru itaru ryou 。 | `10326065` |
| 385 | 您還年輕。 | nen 。 | `10329791` |
| 386 | 你們怎麼就是沒相信我呢？ | shin waga ? | `10329955` |
| 387 | 你是什麼時候搬到柏林的呀？ | in mo ji kou hakurinteki ? | `10329963` |
| 388 | 你吃夠了嗎？ | ni chi gou le ma ? | `10335138` |
| 389 | 我教生物和法語。 | waga kyou sei bu tsu wa hou go 。 | `10339557` |
| 390 | 我喜欢地理学和历史。 | waga kiri gaku wa 。 | `10342269` |
| 391 | 你們還年輕。 | ni men hai nian qing 。 | `10349192` |
| 392 | 您的鞋帶散了。 | kutsu ryou 。 | `10350390` |
| 393 | 在印度，牛是一種神聖的動物。 | zai indo ushi ze i shushinseiteki doubutsu 。 | `10355206` |
| 394 | 湯姆在聽。 | yu 。 | `10360605` |
| 395 | 我才剛開始。 | waga sai gou kaishi 。 | `10360662` |
| 396 | 他不喜歡寫作。 | ta fuki saku 。 | `10360663` |
| 397 | 請將按鈕按下。 | ukechuu a n shita 。 | `10368457` |
| 398 | 我喜歡那件紫色的上衣。 | waga kiken murasaki irote ki uwa gi 。 | `10368487` |
| 399 | 她開了門。 | ryou mon 。 | `10368491` |
| 400 | 把這扇門打開。 | wa monda ka i 。 | `10368751` |
| 401 | 我有兩條紅魚。 | waga yuu kurenai sakana 。 | `10369277` |
| 402 | 你去過澳大利亞嗎？ | sugiri a ? | `10369282` |
| 403 | 我喜歡藝術。 | waga ki jutsu 。 | `10371714` |
| 404 | 我也同樣不喜歡。 | ware nari dou you fuki 。 | `10400648` |
| 405 | 你非常美丽。 | tsune bi 。 | `1041661` |
| 406 | 我打了湯姆。 | ga da ryou yu 。 | `10450949` |
| 407 | 她剛生了孩子。 | sei ryou gaishi 。 | `10457378` |
| 408 | 我們已經付了錢了。 | waga tsuke ryou sen ryou 。 | `10464509` |
| 409 | 你为什么不吃？ | fu ? | `10471312` |
| 410 | 慢慢吃。 | ma n ma n 。 | `10483588` |
| 411 | 振奋起来！ | buri rai ! | `10484061` |
| 412 | 本住在新加坡。 | honjuu zai shin ka wa 。 | `10484069` |
| 413 | 垃圾桶空了。 | oke sora ryou 。 | `10484073` |
| 414 | 他在吃蘋果。 | ta zai hin ka 。 | `10485557` |
| 415 | 您有駕照嗎？ | ga terashi ? | `10495871` |
| 416 | 牆上有隻蜘蛛。 | yuuseki kumo 。 | `10503992` |
| 417 | 那無關緊要。 | na mu kinyou 。 | `10504032` |
| 418 | 你养宠物吗？ | ni yang chong wu ma ? | `1050428` |
| 419 | 我是老师。 | waga ze rou 。 | `1050441` |
| 420 | 他没有很多钱。 | ta bo tsu yuu 。 | `1050443` |
| 421 | 汤姆不喜欢猫。 | fuki 。 | `1051807` |
| 422 | 您把文件存在哪個文件夾裡了呀？ | bun ken sonzai bun ken ryou ? | `10522529` |
| 423 | 您何時開始的？ | ji kai shite ki ? | `10523912` |
| 424 | 他怕他老婆。 | hoka kowaita rou ba 。 | `10536285` |
| 425 | 沒壞。 | mei huai 。 | `10538072` |
| 426 | 你知道这部漫画吗？ | michi manga ? | `10538257` |
| 427 | 她還未成年。 | miseinen 。 | `10541697` |
| 428 | 湯姆很聰明。 | yu soumei 。 | `10543825` |
| 429 | 湯姆對數學感興趣。 | yu suu gaku kan kyou shu 。 | `10546756` |
| 430 | 汤姆爱慕玛丽。 | tang mu ai mu ma li 。 | `10548822` |
| 431 | 你好啊！早上好！ | ni hao a haya ue yoshimi ! | `10552179` |
| 432 | 不對。 | futai 。 | `10555758` |
| 433 | 湯姆還在醫院。 | yuzai 。 | `10557610` |
| 434 | 若有火警，撥打119。 | wakai yuu ka kei bachi da 1 1 9 。 | `10557618` |
| 435 | 你要是在這兒就好了。 | zezai ryou 。 | `10559122` |
| 436 | 她給我打了很多次電話。 | ga da ryou tsugi denwa 。 | `10559325` |
| 437 | 因為我母親今天病了，會由我父親做飯。 | moto tame waga haha oya konten byou ryou ka i yu wa ga chichi oya 。 | `10560000` |
| 438 | 她們撒了謊。 | ta men sa le huang 。 | `10579616` |
| 439 | 「你一天到晚都幹些什麼？」「吃。」 | 「 te n itaru mikisa in mo ? 」 「chi 。 」 | `10580115` |
| 440 | 怎麼了？ | ryou ? | `1059238` |
| 441 | 我們去海邊吧。 | waga umi 。 | `10609046` |
| 442 | 她有兩千本書。 | hon sho 。 | `10610500` |
| 443 | 這東西怎麼吃啊？ | ni shi ? | `10617194` |
| 444 | 在下雨吗？ | zaige u ? | `10617221` |
| 445 | 嗯。 | n 。 | `10624583` |
| 446 | 我覺得你的裙子太短了。 | waga satoruto ku kun su futo shita n ryou 。 | `10637257` |
| 447 | 你為什麼去了東京？ | in mo saru ryou toukyou ? | `10637263` |
| 448 | 謝天謝地。 | shatakashi shachi 。 | `10645538` |
| 449 | 这杯咖啡是甜的。 | ze 。 | `10648989` |
| 450 | 玛丽的妻子是双性恋。 | teki saishi ze sou sei koi 。 | `10649004` |
| 451 | 和你无关。 | wa 。 | `10649048` |
| 452 | 我发烧了。 | waga ryou 。 | `1065847` |
| 453 | 我不確定這個單詞該怎麼讀。 | waga fu kakute ita n shigai 。 | `10664970` |
| 454 | 我没洗头发。 | waga bo tsu arai 。 | `1066752` |
| 455 | 那隻貓很可愛。 | na seki kawai 。 | `10668635` |
| 456 | 搞什么 | gao shen me | `1067336` |
| 457 | 你同意吗? | i ? | `1067453` |
| 458 | 我弟弟们是海豚。 | waga otouto o touto iru ka 。 | `10685583` |
| 459 | 這在學校是不教的。 | gakkouzefu kyou teki 。 | `10691427` |
| 460 | 他全世界都有朋友。 | ta zen sekai to yuu hou yuu 。 | `10695289` |
| 461 | 你看得見嗎？ | toku mi ? | `10695680` |
| 462 | 我父亲是老师。 | waga chichi rou 。 | `10696075` |
| 463 | 我受伤了。 | waga ju 。 | `10699406` |
| 464 | 我的孩子病了。 | wareteki gaishibyou ryou 。 | `10699407` |
| 465 | 他们发现了一具长颈鹿的尸体。 | ta ichigu shika teki shikabane kara da 。 | `10713944` |
| 466 | 不错。 | fu 。 | `1073169` |
| 467 | 按下按钮。 | an ka an 。 | `10733635` |
| 468 | 我是一个奴隶。 | waga ze ichi 。 | `10737544` |
| 469 | 他们知道什么呢？ | ta michi ? | `10740621` |
| 470 | 我在这个网站上能找到什么？ | waga zaijou nou ? | `10741986` |
| 471 | 肏！ | cao ! | `10751186` |
| 472 | 是Edward。 | ze E d w a r d 。 | `1076010` |
| 473 | 有什么区别吗？ | yuu ku ? | `10783785` |
| 474 | 我受够了你的反科学贫穷。 | waga juwan kagaku 。 | `10789641` |
| 475 | 我喜歡這塊手錶。 | waga ki ka i shu 。 | `10852438` |
| 476 | 國王住在城堡裡。 | kuni o u juuza ijou ho ri 。 | `10854501` |
| 477 | 可爱~ | ka ~ | `10890920` |
| 478 | 你是乌克兰人吗？ | ni shi wu ke lan ren ma ? | `10895483` |
| 479 | 不对。 | fu 。 | `10961087` |
| 480 | 对, 他住在这里。 | dui , ta juuzai 。 | `10961154` |
| 481 | 明天见！ | minten ! | `10966735` |
| 482 | 你叫什么？ | ni jiao shen me ? | `10966808` |
| 483 | 你们吃饭了吗？ | ryou ? | `10966821` |
| 484 | 你们去哪里？ | ni men qu na li ? | `10966827` |
| 485 | 你们认识吗？ | ni men ren shi ma ? | `10966828` |
| 486 | 你们在这里做什么？ | zai ? | `10966836` |
| 487 | 市場很大。 | shijou 。 | `1098130` |
| 488 | 恶心！ | e xin ! | `10981485` |
| 489 | 试一试！ | shi yi shi ! | `10981489` |
| 490 | 喵！ | miao ! | `10981490` |
| 491 | 天哪！ | ten ! | `10981492` |
| 492 | 错误！ | cuo wu ! | `10981493` |
| 493 | 再来！ | sa irai ! | `10981498` |
| 494 | 你没事吧？ | koto ? | `10981515` |
| 495 | 推！ | sui ! | `10983856` |
| 496 | 认真的？ | teki ? | `10983988` |
| 497 | 老婆怀孕没了性欲我该怎么办？ | rou ba botsuri you sei yokuga ? | `1102438` |
| 498 | 你為什麼不去上學？ | in mo fu saru ue gaku ? | `11071772` |
| 499 | 八点多了。 | hachiten oono ryou 。 | `11077429` |
| 500 | 她會說卡達山語，也會說廣東話。 | tatsuya ma go nari kai higashi wa nashi 。 | `11077625` |
| 501 | 小心! | shiao shin ! | `11207038` |
| 502 | 是吗？ | ze ? | `1120775` |
| 503 | 这是猫吗？ | neko ? | `1123530` |
| 504 | 欢迎！ | huan ying ! | `11241265` |
| 505 | 我今年十九歲。 | waga kotoshijuu kyuu 。 | `1130532` |
| 506 | 這種動物日語叫甚麼名字？ | doubutsu ni chigo sakebi in mo myouji ? | `1135066` |
| 507 | 恐龙好久以前就灭绝了。 | osore yoshi hisa izen 。 | `1138994` |
| 508 | 我不会游泳。 | waga fue yuu e i 。 | `1140349` |
| 509 | 湯姆這人不錯。 | yu nin fusaku 。 | `11404831` |
| 510 | 我在吃面。 | waga zai 。 | `1140695` |
| 511 | 这个橙子味道鲜美。 | daidai koaji dou 。 | `1148284` |
| 512 | 她决定搬到比利时。 | te i hiri 。 | `11491771` |
| 513 | 你什么时候来？ | kou rai ? | `11502926` |
| 514 | 他写了一本关于俄语动词的书。 | ta utsushi ryou ippon niwaka 。 | `11508265` |
| 515 | 你想出去吗？ | deru saru ? | `11508746` |
| 516 | 你喜欢我的T恤吗？ | teki T恤ma ? | `11509045` |
| 517 | 你使用Skype吗？ | you S k y p ema ? | `11509155` |
| 518 | 我告诉她我会帮忙。 | waga tsuge waga kai 。 | `11509736` |
| 519 | 你学习荷兰语有多久了？ | yuutaku ryou ? | `11510338` |
| 520 | 你为什么想学习荷兰语？ | sou gaku ? | `11510354` |
| 521 | 我不喜欢打棒球。 | waga fuki bou da ma 。 | `11510456` |
| 522 | 我们完成了! | waga sei ryou ! | `11512595` |
| 523 | 她正在学习。 | zai gaku 。 | `11512603` |
| 524 | 汤姆比你更帅。 | hi 。 | `11514709` |
| 525 | 她有一头红发。 | ichi 。 | `11515684` |
| 526 | 你给他买了什么？ | ta ? | `11521704` |
| 527 | 再拿一把椅子。 | sai da ichiwa isu 。 | `11524931` |
| 528 | 我喜欢德国。 | waga kikoku 。 | `11524934` |
| 529 | 我喜欢教法语。 | waga ki hou 。 | `11538994` |
| 530 | 绳子在哪里？ | zai ? | `11541431` |
| 531 | 这是我奶奶的假牙。 | waga nai naite ki 。 | `11571977` |
| 532 | 这是我外婆的假牙。 | waga soto baa teki 。 | `11589189` |
| 533 | 吃饭了没有？ | ryou bo tsu u ? | `1164718` |
| 534 | 我想活着。 | waga sou ka chaku 。 | `1166894` |
| 535 | 大点儿声。 | daiten 。 | `11698262` |
| 536 | 当然哪！ | touzen ! | `11698263` |
| 537 | 在这个房间里我很舒服。 | zaiban ga fuku 。 | `11698415` |
| 538 | 汤姆不用脸书。 | fuyou 。 | `11698433` |
| 539 | 你在那里待了多久？ | doko materu ryou taku ? | `11698448` |
| 540 | 她是我的初恋女友。 | ga tekihatsu koi joyuu 。 | `11702353` |
| 541 | 我肚子非常饿。 | waga hara kohijou 。 | `1174610` |
| 542 | 这把雨伞是你的吗？ | ame ? | `11763680` |
| 543 | 湯姆不愛吃蔬菜。 | yu a i na 。 | `1176905` |
| 544 | 他們住在機場附近。 | ta zai ki joufukin 。 | `1178178` |
| 545 | 誰把這個弄壞了？ | dare wa ryou ? | `1178239` |
| 546 | 今天是星期日。 | kon ten ze sei ki jitsu 。 | `1178260` |
| 547 | 你會開車嗎？ | ka i sha ? | `1178266` |
| 548 | 安靜！ | a n shizu ! | `1180720` |
| 549 | 那个人是谁？ | na ze ? | `11837669` |
| 550 | 天氣很冷。 | te n ki 。 | `1184105` |
| 551 | 谋事在人，成事在天。 | zai hito sei jizai ten 。 | `1185709` |
| 552 | 你信仰上帝么？ | shin kou joutei ? | `1185713` |
| 553 | 上帝在六天内创造了世界。 | jouteizai rokuten nai ryou sekai 。 | `1185715` |
| 554 | 上帝保佑您！ | joutei ho yuu ! | `1185716` |
| 555 | 上帝保佑你们！ | joutei ho yuu ! | `1185717` |
| 556 | 老天爷啊！ | routen ! | `1185718` |
| 557 | 他的眼里涌动着泪花。 | tate kime sa to yuu namida wa na 。 | `1186910` |
| 558 | 你想去哪儿？ | saru ? | `1186923` |
| 559 | 你们在找什么？ | zai ? | `1188965` |
| 560 | 我在吃饭。 | waga zai 。 | `1189717` |
| 561 | 誰在喝啤酒？ | dare zai katsu ? | `11978147` |
| 562 | 他留長頭髮嗎？ | ta to me chou tou ? | `12019452` |
| 563 | 你明天在哪裡吃？ | tenzai ? | `12024748` |
| 564 | 你困吗？ | ni kun ma ? | `1202543` |
| 565 | 這是冰塊。 | zhe shi bing kuai 。 | `1205944` |
| 566 | 房子裏沒有桌子。 | fusako ura 。 | `12080567` |
| 567 | 理念没有道理。 | ri nen bo tsu yuu douri 。 | `1208512` |
| 568 | 湯姆很會做飯。 | yu ka i 。 | `12088483` |
| 569 | 我不爱你。 | waga fu 。 | `1211987` |
| 570 | 你的名字叫什么？ | myouji sakebi ? | `1212007` |
| 571 | 第二個吧。 | dai ni ko 。 | `12124680` |
| 572 | 欢迎您来！ | huan ying nin lai ! | `1216122` |
| 573 | 辛苦啦！ | shin ku ! | `1216142` |
| 574 | 哪儿的话！ | teki ! | `1216145` |
| 575 | 她比我高得多。 | ware da ka toku sa wa 。 | `1218190` |
| 576 | 大自然已充满了谜团。 | daishizen 。 | `1218193` |
| 577 | 讀！ | du ! | `1219097` |
| 578 | 我從車站搭了一班到旅館的計程車。 | waga tan ichi wan itaru ryokanteki kei hodo kuruma 。 | `1221048` |
| 579 | 這本小說太乏味了。 | shou toboshii aji ryou 。 | `12248531` |
| 580 | 我喜歡吃。 | waga ki 。 | `1225693` |
| 581 | 因為我有點頭疼，所以我早早上床睡覺。 | moto tame waga yuuten atama yuen waga sousou jouyuka nemui satoru 。 | `1227107` |
| 582 | 來玩捉迷藏吧！ | kura ! | `1227109` |
| 583 | 我也是這麼想的。 | ware nari ze sou teki 。 | `1227132` |
| 584 | 你去哪裏呀？ | ni qu na li ya ? | `12278128` |
| 585 | 廁所在哪裏呀？ | kawaya shozai ? | `12278189` |
| 586 | 死！ | shi ! | `12278366` |
| 587 | 對。 | tai 。 | `12278370` |
| 588 | 為什麼？ | tame in mo ? | `12278373` |
| 589 | 看看！ | kankan ! | `12278377` |
| 590 | 哪裏？ | na li ? | `12278381` |
| 591 | 騙人！ | pian ren ! | `12278383` |
| 592 | 什麼？ | in mo ? | `12278393` |
| 593 | 起立！ | kiri tsu ! | `12278399` |
| 594 | 什麼時候？ | in mo ji kou ? | `12278403` |
| 595 | 終於！ | shuu o ! | `12278407` |
| 596 | 謝了！ | sharyou ! | `12278412` |
| 597 | 謝謝。 | shie shi e 。 | `12278413` |
| 598 | 別動。 | betsu dou 。 | `12278415` |
| 599 | 對的。 | taite ki 。 | `12278435` |
| 600 | 這是對的。 | taite ki 。 | `12278436` |
| 601 | 對呀。 | tai 。 | `12278437` |
| 602 | 快點啦！ | kaiten ! | `12278451` |
| 603 | 安靜啦！ | a n shizu ! | `12278452` |
| 604 | 睏了嗎？ | kun le ma ? | `12278459` |
| 605 | 累了嗎？ | rui ryou ? | `12278460` |
| 606 | 怎麼呀？ | zen me ya ? | `12278467` |
| 607 | 很冷。 | hen leng 。 | `12278472` |
| 608 | 救命呀！ | kyuu mei ! | `12278478` |
| 609 | 很大呀！ | hen da ya ! | `12278481` |
| 610 | 危險！ | kiken ! | `12278482` |
| 611 | 為什麼呀？ | tame in mo ? | `12278494` |
| 612 | 弄什麼呀？ | in mo ? | `12278496` |
| 613 | 請問票在哪兒買呀？ | uke mon hyouzai ka i ? | `12282209` |
| 614 | 我最好。 | waga sai kou 。 | `12283024` |
| 615 | 你累了，我也累了。 | ryou warenarirui ryou 。 | `1228438` |
| 616 | 他睡得像个宝贝似的。 | hoka nemuitoku zou teki 。 | `1228439` |
| 617 | 我要餓死了！我兩天兩夜没吃了。 | waga you gashi ryou waga bo tsu 。 | `12338893` |
| 618 | 「你幾歲？」「我十六歲。」 | 「 ni ji sui ? 」 waga juu roku 。 」 | `1233907` |
| 619 | 你甚麼看法呢？ | ma kanhou ? | `12346825` |
| 620 | 這棟房裡佈滿了蛛網。 | ban ri ryou kumo mou 。 | `12349473` |
| 621 | 它是什麼什麼時候蓋的？ | in mo in mo ji kou ga ite ki ? | `1236365` |
| 622 | 天空是藍色的。 | tenkuu ze aishikiteki 。 | `1240131` |
| 623 | 蛋糕別吃多了啊。 | betsu ryou 。 | `12403453` |
| 624 | 你忙嗎？ | ni mang ma ? | `1241266` |
| 625 | 我想听日本的音乐。 | waga sou kin nipponteki on 。 | `12420164` |
| 626 | 你吃面条。 | menjou 。 | `1242069` |
| 627 | 你在想啥呢？ | sou ? | `12422344` |
| 628 | 你爲甚麼不親我了呢？ | in mo fuoya waga ryou ? | `12450587` |
| 629 | 孔子是誰？ | kou shi ze dare ? | `12451740` |
| 630 | 管他呢！ | kanta ! | `12506606` |
| 631 | ‘年龄’ ‘16岁’ | ‘ nen ’   ‘ 1 6sui ’ | `1251191` |
| 632 | 全世界无产者，联合起来！ | zen sekaisha ki rai ! | `1251547` |
| 633 | 是我最喜歡的書之一。 | ze waga sai kishono ichi 。 | `12538453` |
| 634 | 我喜欢他的猫。 | waga kiteki neko 。 | `12554579` |
| 635 | 誰發現了鐳? | dare ryou ? | `1255479` |
| 636 | 健康是甚麼？ | kenkou ze in mo ? | `12554791` |
| 637 | 看着我 | miru gi ware | `12615453` |
| 638 | 是的，这是我的。 | ze teki ga teki 。 | `12618526` |
| 639 | 路上小心喔！ | rojou shi a oshin ! | `12624133` |
| 640 | 世界语是一门简单的语言。 | sekai ichi 。 | `12628045` |
| 641 | 纽约的天气怎么样？ | teki ten ? | `1265259` |
| 642 | 我丈夫也是老师。 | waga joubu nari ze rou 。 | `12686310` |
| 643 | 你害怕我？ | kowai ware ? | `12686311` |
| 644 | 我对国际象棋不感兴趣。 | waga kan 。 | `12686313` |
| 645 | 我喝了太多咖啡。 | waga katsu ryou taita 。 | `12686316` |
| 646 | 大学四月开学。 | daigaku yon gatsu 。 | `12686379` |
| 647 | 这只铅笔是你的吗？ | ze ? | `12686381` |
| 648 | 长大后你想作什么？ | kou saku ? | `12687085` |
| 649 | 我家在這裡。 | waga ya zai shari 。 | `1275340` |
| 650 | 我还没有结婚。 | waga yuu 。 | `12804042` |
| 651 | 想賺錢的話就學英語，但想交朋友的話就該學世界語。 | sou teki wa nashi eigo tadashi sou kou hou yuute kihanashi gaku sekaigo 。 | `12838587` |
| 652 | 「怎麼没跟我們說呢？」「你們又没問。」 | 「 bo tsu ? 」 mata bo tsu mon 。 」 | `12872720` |
| 653 | 我爱千层面。 | waga 。 | `12880273` |
| 654 | 你会不会泡巧克力牛奶？ | fue hou takumi katsu ri yoku u shinai ? | `12884247` |
| 655 | 你知道巧克力牛奶怎么做吗？ | michi takumi katsu ri yoku u shinai ? | `12884250` |
| 656 | 下雨吗？ | shita ame ? | `1289086` |
| 657 | 你会说哪些语言？ | sa ? | `1290275` |
| 658 | 在宇宙中有很多星系。 | zai uchuuchuu u seikei 。 | `1291328` |
| 659 | 她將寫一本關於生物學的書。 | hon seibutsu ga kute kisho 。 | `12930945` |
| 660 | 我喜欢学习语言。 | waga ki ge n 。 | `12957432` |
| 661 | 一，二，三，四，五。 | ichi ni san yon go 。 | `12993361` |
| 662 | 他有一只白猫。 | hoka yuuichi tada shiro neko 。 | `1300402` |
| 663 | 你通常甚麼時候上床睡覺？ | tsune in mo ji kou jouyuka nemui satoru ? | `1304764` |
| 664 | 汤姆，你有多饿？ | tang mu ta ? | `13107409` |
| 665 | 愛是文明的奇蹟。 | ai ze bummeiteki ki seki 。 | `13108725` |
| 666 | 朋友們再也不和我說話了。 | hou yuunarifu waga ryou 。 | `13108960` |
| 667 | 忙嗎？ | mang ma ? | `13109172` |
| 668 | 我不喜歡他的帽子。 | waga fukiteki boushi 。 | `13109173` |
| 669 | 還住在波士頓嗎？ | genjuuzai wa shi tomi ? | `13109270` |
| 670 | 背癢。 | se 。 | `13109272` |
| 671 | 可惡！ | ka aku ! | `13111512` |
| 672 | 聽！ | ting ! | `13111525` |
| 673 | 當然了。 | touzen ryou 。 | `13111562` |
| 674 | 好！ | yoshimi ! | `13111592` |
| 675 | 絕對！ | jue dui ! | `13111608` |
| 676 | 聰明！ | toshiaki ! | `13111612` |
| 677 | 休息！ | kyuusoku ! | `13111617` |
| 678 | 是！ | ze ! | `13111625` |
| 679 | 停！ | tei ! | `13111628` |
| 680 | 聽著！ | ting zhu ! | `13111718` |
| 681 | 哎！ | ai ! | `13111723` |
| 682 | 瑪撒拉！ | heshageru ! | `13112069` |
| 683 | 集結！ | shuu ketsu ! | `13112645` |
| 684 | 汤姆比玛丽大三岁。 | hi oomi 。 | `1311377` |
| 685 | 晚了！牆上雜誌就要發布了！ | wan le zasshi wa pu ryou ! | `13117563` |
| 686 | 我能聽到湯姆哭。 | waga nou yu 。 | `13119017` |
| 687 | 你去哪我都跟。 | to 。 | `13119386` |
| 688 | 我想，你的答案對。 | waga sou tou an tai 。 | `13119396` |
| 689 | 對不起…… | tai fuki ... ... | `13119418` |
| 690 | 男孩拋出一塊石頭。 | otoko de ikkai ishi atama 。 | `1313558` |
| 691 | 我喜歡企鵝。 | waga ki 。 | `13138807` |
| 692 | 我喜歡洋蔥。 | waga ki 。 | `13138816` |
| 693 | 我能理解！ | waga nou ri ka i ! | `13138829` |
| 694 | 怎么你昨晚没有给我打电话？ | yuu da ? | `1313885` |
| 695 | 她找到了什麼？ | itaru ryou in mo ? | `13138863` |
| 696 | 繼續談論！ | kei zoku da n ro n ! | `13138886` |
| 697 | 全都好嗎？ | zen to kou ? | `13138905` |
| 698 | 搜尋！ | sou xun ! | `13138978` |
| 699 | 蠢。 | chun 。 | `13142058` |
| 700 | 汤姆！ | tang mu ! | `13142065` |
| 701 | 搞定！ | gao ding ! | `13142069` |
| 702 | 这是谁的？ | zhe shi shui de ? | `1314463` |
| 703 | 走！ | sou ! | `13150952` |
| 704 | 控制住自己！ | hikae seijuu jiko ! | `13153756` |
| 705 | 你為什麼在這裡？ | in mo zai shari ? | `13162786` |
| 706 | 你為什麼在這兒？ | in mo zai ? | `13162788` |
| 707 | 他買了一頂帽子。 | hoka kai ryoui chi chou boushi 。 | `13163045` |
| 708 | 他買了帽子。 | hoka kai ryou boushi 。 | `13163052` |
| 709 | 將蘋果削皮。 | hin ka 。 | `13166875` |
| 710 | 蘋果屬於水果。 | hin ka mizu ka 。 | `13166876` |
| 711 | 我們吃蘋果。 | waga hin ka 。 | `13166880` |
| 712 | 蘋果掉了！ | hin ka tou ryou ! | `13166889` |
| 713 | 這些蘋果很小。 | hin ka 。 | `13166903` |
| 714 | 湯姆點了蘋果汁。 | yu ryou hin ka shiru 。 | `13166918` |
| 715 | 這顆蘋果很好吃。 | hin ka 。 | `13166921` |
| 716 | 那顆蘋果是黃色的。 | na hi n ka ze teki 。 | `13166963` |
| 717 | 這顆蘋果是黃色的。 | hin ka ze teki 。 | `13166964` |
| 718 | 這顆蘋果是黃的嗎？ | hin ka ze ? | `13167033` |
| 719 | 這個箱子裡裝有蘋果。 | hako kori hin ka 。 | `13167246` |
| 720 | 這裡有一顆蘋果。 | shari yuuichi hin ka 。 | `13167256` |
| 721 | 托尼克吃了一顆紅蘋果。 | taku ni katsu ichi hin ka 。 | `13167257` |
| 722 | 他媽的！ | ta ka ka teki ! | `13168053` |
| 723 | 媽的！ | kaka teki ! | `13168075` |
| 724 | 幹你媽！ | miki ! | `13168087` |
| 725 | 这只是个假设。 | ze 。 | `1316987` |
| 726 | 我不像你想的那么傻。 | waga fuzouteki na 。 | `1317035` |
| 727 | 您好！ | nin hao ! | `13174770` |
| 728 | 再會！ | sai ka i ! | `13174798` |
| 729 | 對不起！ | tai fuki ! | `13174910` |
| 730 | 我 16 歲。 | ware   1 6  sui 。 | `13175402` |
| 731 | 喂！ | wei ! | `13175461` |
| 732 | 禁止停車！ | kin shite isha ! | `13177722` |
| 733 | 你要什麼？ | in mo ? | `13185562` |
| 734 | 沒問題！ | mondai ! | `13189526` |
| 735 | 沒問題啊！ | mondai ! | `13189527` |
| 736 | 沒關係！ | kakari ! | `13189528` |
| 737 | 哪裡哪裡！ | na li na li ! | `13189784` |
| 738 | 不謝！ | fusha ! | `13189795` |
| 739 | 不用謝。 | fuyousha 。 | `13189798` |
| 740 | 公車票價多少？ | kou shahyou a taita shou ? | `13190542` |
| 741 | 哪兒疼啊？ | na er teng a ? | `13192231` |
| 742 | 哪兒痛？ | tsuu ? | `13192235` |
| 743 | 哪兒疼？ | na er teng ? | `13192237` |
| 744 | 萬歲！ | yorozu ! | `13193200` |
| 745 | 湯姆正在讀報紙。 | yuzai shi 。 | `13195173` |
| 746 | 少來了！ | shou ! | `13201792` |
| 747 | 什麼是民主？ | in mo ze mi n shu ? | `13202215` |
| 748 | 嗯 。 | n   。 | `13205161` |
| 749 | 不行！ | fugyou ! | `13205173` |
| 750 | 亞歷克斯說：「五！」 | a kaku : go ! 」 | `13206625` |
| 751 | 天啊！ | ten ! | `13210539` |
| 752 | 他的歌聲出乎意料之外地好聽。 | tateki utagoe de kai ryou no ga ichi kou 。 | `1321389` |
| 753 | 你在學習什麼語言？ | ga ku in mo gogen ? | `13215131` |
| 754 | 這並不容易。 | fuyoui 。 | `13216860` |
| 755 | 這並不簡單。 | fukantan 。 | `13216866` |
| 756 | 開火! | hirakeru hi ! | `13220315` |
| 757 | 你的生日是什麼時候？ | u mare bi ze in mo ji kou ? | `13222143` |
| 758 | 她是我的老師。 | ga teki rou shi 。 | `13228561` |
| 759 | 他是我的老師。 | ta ze ga teki rou shi 。 | `13228692` |
| 760 | 他很帥。 | ta 。 | `13231268` |
| 761 | 你捐過血嗎？ | sugi chi ? | `1323325` |
| 762 | 办公桌的抽屉是开着的。 | ze teki 。 | `1323334` |
| 763 | 那隻兔子有惡意。 | na seki usagi ko yuu a ku i 。 | `13233748` |
| 764 | 義大利是很美麗的國家。 | gi dairi ze bireiteki kokka 。 | `13233789` |
| 765 | 你每天都学习吗？ | tento gaku ? | `1323411` |
| 766 | 聊胜于无。 | u 。 | `1323641` |
| 767 | 你喜欢苹果吗？ | ringo ? | `1323682` |
| 768 | 你真的一点没变。 | teki ichiten bo tsu 。 | `1323775` |
| 769 | 他每个月挣多少？ | hokagoto ta shou ? | `1323989` |
| 770 | 我也愛妳。 | ware nariai 。 | `13239924` |
| 771 | 衝啊！ | shou ! | `13241906` |
| 772 | 我想去。 | ware omoeru saru 。 | `13243127` |
| 773 | 她睡了一整天。 | ryou ichi seiten 。 | `13244314` |
| 774 | 這座城堡是甚麼時候建成的？ | jouho ze in mo ji kou ken seiteki ? | `1324911` |
| 775 | 台北是台灣的首都。 | taiho ku ze tai wan tekishuto 。 | `13249685` |
| 776 | 每个国家都有自己的习俗。 | goto kokka to yuu jikoteki 。 | `1325039` |
| 777 | 他們搭地鐵去的。 | ta chi tetsu saru mato 。 | `13252182` |
| 778 | 讓我們開始吧！ | yuzuru ga kaishi ! | `13252525` |
| 779 | 天氣很熱。 | te n ki 。 | `13252715` |
| 780 | 天很熱。 | ten 。 | `13252716` |
| 781 | 很熱。 | hen re 。 | `13252734` |
| 782 | 歡迎來到維基詞典。 | shiten 。 | `13254761` |
| 783 | 親我。 | oya ware 。 | `13258759` |
| 784 | 我能幫你嗎 ? | waga nou   ? | `13261720` |
| 785 | 我可以幫你嗎 ? | waga ka i   ? | `13261721` |
| 786 | 我可以坐在這裡嗎 ? | waga kai zazai shari   ? | `13264856` |
| 787 | 波士頓離這裡不遠。 | nami shi to mirishari fuen 。 | `13264857` |
| 788 | 我要一些新的。 | waga you ichi sashi n teki 。 | `13264860` |
| 789 | 他還在生病嗎 ? | ta seibyou   ? | `13267005` |
| 790 | 誰？ | dare ? | `13274578` |
| 791 | 欸？ | ai ? | `13274579` |
| 792 | 看！ | kan ! | `13274588` |
| 793 | 白癡！ | tawake ! | `13274595` |
| 794 | 開火！ | hirakeru hi ! | `13274596` |
| 795 | 怎麼？ | zen me ? | `13274598` |
| 796 | 哇！ | wa ! | `13274606` |
| 797 | 睏了。 | kun le 。 | `13274634` |
| 798 | 錯！ | saku ! | `13274665` |
| 799 | 來嗎？ | lai ma ? | `13275098` |
| 800 | 啊啊！ | a a ! | `13275099` |
| 801 | 在嗎？ | zai ? | `13275103` |
| 802 | 可惜！ | atara ! | `13275104` |
| 803 | 冷嗎？ | rei ? | `13275119` |
| 804 | 食物！ | shoku motsu ! | `13275128` |
| 805 | 停。 | tei 。 | `13275225` |
| 806 | 不對？ | futai ? | `13276144` |
| 807 | 錯了？ | saku ryou ? | `13276145` |
| 808 | 正確！ | seikaku ! | `13276146` |
| 809 | 不要！ | fuyou ! | `13276147` |
| 810 | 好睏！ | kou ! | `13276148` |
| 811 | 好困！ | kou kon ! | `13276149` |
| 812 | 好大！ | kou da i ! | `13276179` |
| 813 | 为什么我要帮汤姆？ | you ? | `13277853` |
| 814 | 这不关你的事。 | teki koto 。 | `1327882` |
| 815 | 这支铅笔是谁的？ | ze ? | `1328157` |
| 816 | 喔喔喔！ | o o o ! | `13301801` |
| 817 | 你準備好了嗎？ | junbi kou ryou ? | `13319042` |
| 818 | 準備好了嗎？ | junbi kou ryou ? | `13319043` |
| 819 | 明天我去巴黎。 | minten ware saru tomoe wa ji mu 。 | `1334026` |
| 820 | 你吃饭了没有？ | bo tsu u ? | `1335295` |
| 821 | 附近有酒店吗？ | fukin yuu shuten ? | `1335409` |
| 822 | 进来 | jin lai | `13410532` |
| 823 | 今天的天气怎么样？ | kontente kiten ? | `1345235` |
| 824 | 我最棒。 | waga sai bou 。 | `13511688` |
| 825 | 我喜歡貓咪。 | waga ki 。 | `13511695` |
| 826 | 我的朋友在哪裡？ | wareteki hou yuuzai ? | `13511777` |
| 827 | 一般來說，狼不會攻擊人。 | ippan ookamifu kai kou 。 | `1351276` |
| 828 | 現在十點半。 | genzai juutenhan 。 | `13513731` |
| 829 | 幾點出門？ | ikuten shutsumon ? | `13519631` |
| 830 | 火啊！ | hi ! | `13519736` |
| 831 | 無聊。 | buryou 。 | `13521821` |
| 832 | 冰箱是空的。 | ze kuu teki 。 | `13524024` |
| 833 | 你不記得問題嗎？ | fukitoku mondai ? | `13524153` |
| 834 | 你一般幾點睡覺？ | ippan ikuten nemui satoru ? | `13525768` |
| 835 | 你什麼意思？ | in mo ishi ? | `13533588` |
| 836 | 大象鼻子長。 | daizou bi shichou 。 | `13537962` |
| 837 | 她的皮肤白得像雪。 | kawa toku zou yuki 。 | `1353898` |
| 838 | 蘋果通常是綠色、黃色或紅色。 | hin ka tsuujou ze midori iro aru koushoku 。 | `13539405` |
| 839 | 這是我的書。 | gateki sho 。 | `13543588` |
| 840 | 一個月兩次。 | ichi ko ga tsu 。 | `13543850` |
| 841 | 我不喜歡冷咖啡。 | waga fuki 。 | `13544332` |
| 842 | 牛奶的沸點比水高。 | u shinaite ki nie te n hi mizu da ka 。 | `13544335` |
| 843 | 我的茶在哪裡？ | wareteki chazai ? | `13544366` |
| 844 | 歡迎！ | huan ying ! | `13549384` |
| 845 | 歡迎來到地獄。 | ji go ku 。 | `13549388` |
| 846 | 歡迎來到日本。 | nippon 。 | `13549389` |
| 847 | 歡迎來到舊金山。 | kyuu ka nayama 。 | `13549395` |
| 848 | 湯姆也說法文。 | yu bun 。 | `13549447` |
| 849 | 我對西洋棋沒興趣。 | waga tai seiyou kyou shu 。 | `13549468` |
| 850 | 我對西洋棋沒有興趣。 | waga tai seiyou yuu kyou shu 。 | `13549469` |
| 851 | 我對西洋棋不感興趣。 | waga tai seiyou kan kyou shu 。 | `13549470` |
| 852 | 來點冰飲怎麼樣？ | lai dian bing yin zen me yang ? | `13549648` |
| 853 | 他會說中文。 | ta kai bun 。 | `13551020` |
| 854 | 外面風很大。 | ga i menfuu 。 | `13552173` |
| 855 | 你已經吃過飯了。 | han ryou 。 | `1355351` |
| 856 | 您已經吃過飯了。 | han ryou 。 | `1355356` |
| 857 | 我的自行車的後輪爆胎了。 | wareteki ji kou shateki kou rin baku hara ryou 。 | `13558861` |
| 858 | 祝相葉小姐生日快樂！ | shuku a i ba shao jeu mare bi kairaku ! | `13561221` |
| 859 | 這確實。 | minoru 。 | `13563765` |
| 860 | 你爬過富士山嗎？ | sugi fuji yama ? | `13575865` |
| 861 | 哪裡有餐具啊？ | yuu ? | `13576067` |
| 862 | 我困了。 | ga kon ryou 。 | `1358461` |
| 863 | 汤姆拥抱了玛丽。 | ryou 。 | `1358683` |
| 864 | 我听说你弹钢琴。 | waga kin koto 。 | `1358716` |
| 865 | 噁！ | e ! | `13598198` |
| 866 | 再見。 | tsu aitsu en 。 | `13598220` |
| 867 | 你來吧。 | ni lai ba 。 | `13598240` |
| 868 | 阿嚏! | a kushami ! | `1360054` |
| 869 | 我很快乐。 | waga 。 | `1361961` |
| 870 | 他们并不总是服从父母。 | ta fufukujuu fu bo 。 | `1361977` |
| 871 | 你知不知道他们是谁? | fuchi dou ta ? | `136201` |
| 872 | 他們銬住了湯姆。 | ta juu ryou yu 。 | `13656781` |
| 873 | 他們給湯姆戴上了手銬。 | ta yu u e ryou te 。 | `13656782` |
| 874 | 火车站在哪里? | hizai ? | `136613` |
| 875 | 你的书在书桌上。 | ue 。 | `1366204` |
| 876 | 那栋房子很大。 | na ko 。 | `1366211` |
| 877 | 冰箱空了。 | sora ryou 。 | `13663144` |
| 878 | 我們不蠢。 | waga 。 | `13663158` |
| 879 | 我們不笨。 | waga 。 | `13663159` |
| 880 | 我們並不傻。 | waga fu 。 | `13663160` |
| 881 | 我們並不蠢。 | waga fu 。 | `13663161` |
| 882 | 我們並不愚笨。 | waga fugu 。 | `13663162` |
| 883 | 我說的話讓你生氣了嗎？ | waga hanashi yuzuruki ryou ? | `13663164` |
| 884 | 我說的話惹到你了嗎？ | waga hanashi jaku i taru ? | `13663165` |
| 885 | 这是我最喜欢的菜其中之一。 | waga sai ki sai sono naka no ichi 。 | `13693216` |
| 886 | 我可以試穿這件嗎？ | waga ka motsushi ken ? | `13724917` |
| 887 | 狗吃了我的鞋子。 | inu ga teki kutsu 。 | `13738272` |
| 888 | 這是他唯一的機會。 | hoka yui itsuteki ki ka i 。 | `13738285` |
| 889 | 来我的派对吧。 | rai ga teki wa 。 | `13750260` |
| 890 | 你喜欢这个颜色吗? | iro ? | `13750285` |
| 891 | 我要这个。 | waga you 。 | `13751775` |
| 892 | 你和瑪麗還在一起嗎？ | kazuki ? | `13753069` |
| 893 | 你還看到了什麼？ | miru itaru ryou in mo ? | `13753105` |
| 894 | 別問這個問題。 | betsu mon mondai 。 | `13760845` |
| 895 | 德國有加拿大冷嗎？ | yuka da dairei ? | `13762728` |
| 896 | 我最喜歡這個。 | waga sai ki ko 。 | `13778475` |
| 897 | 東京是哪個國家的首都? | toukyou ze kokka tekishuto ? | `13778769` |
| 898 | 冰箱裡有優格。 | ri yuu yuu kaku 。 | `13826841` |
| 899 | 我不難過。 | waga fu nansugi 。 | `13832469` |
| 900 | 這需要加免責聲明嗎？ | you ka menseki ? | `13833972` |
| 901 | 天啊，省省吧。 | ten shou shiyoo 。 | `13860124` |
| 902 | 湯姆，你有手機嗎？ | yu shuki ? | `13861331` |
| 903 | 这些鸟是红的。 | zhe xie niao shi hong de 。 | `13880571` |
| 904 | 你是在甚麼時候到達的？ | zai in mo ji kou tou tatsute ki ? | `1388523` |
| 905 | 那个男人想喝点东西。 | na nin sou katsu ten 。 | `13890618` |
| 906 | 放过我吧。 | hou 。 | `13897284` |
| 907 | 先谢谢您了。 | saki 。 | `13901017` |
| 908 | 这个岛屿位于日本的西边。 | i u nipponteki ni shi 。 | `1394838` |
| 909 | 我爱你。 | waga 。 | `139673` |
| 910 | 他们忘了锁门。 | ta ryou 。 | `1397012` |
| 911 | 玛丽是汤姆的秘书。 | ze te ki hi 。 | `1397101` |
| 912 | 我们还剩很多食物。 | waga ta shokubutsu 。 | `1397107` |
| 913 | 简而言之，你恨我，是吧？ | gen no ware ze ? | `1397138` |
| 914 | 真的？ | shinteki ? | `1397360` |
| 915 | 你们做饭用天然气还是用电？ | you tennenzeyou ? | `1397363` |
| 916 | 球是圆的。 | kyuu ze 。 | `1397373` |
| 917 | 那是一隻有惡意的兔子。 | na ze ichiseki yuu a ku iteki usagiko 。 | `14` |
| 918 | 你在看什麽？ | miru ? | `1401780` |
| 919 | 那人饿着呢. | na nin . | `1401826` |
| 920 | 我正拿着书. | waga sei dachaku . | `1406494` |
| 921 | 下次再说吧。 | ka ji sai 。 | `1408027` |
| 922 | 够了。 | gou le 。 | `1408101` |
| 923 | 行了。 | gyou ryou 。 | `1408110` |
| 924 | 操！ | misao ! | `1409057` |
| 925 | 把瓶子打开。 | wa heishi da 。 | `1411634` |
| 926 | 我以为这是真的。 | ga i ze shinteki 。 | `1415728` |
| 927 | 日本在亚洲。 | nipponzai 。 | `1415769` |
| 928 | 够了！ | gou le ! | `1415895` |
| 929 | 我们一日三餐。 | waga ni san 。 | `1416068` |
| 930 | 他疯了。 | ta 。 | `1417582` |
| 931 | 空气有点冷。 | sora ten rei 。 | `1420669` |
| 932 | 她的皮肤比雪还白。 | kawa yuki 。 | `1422180` |
| 933 | 難以置信! | nan motsu okeru shin ! | `1423421` |
| 934 | 我24岁了。 | ware 2 4sui le 。 | `1424245` |
| 935 | 我身体不适。 | waga shintai fu 。 | `1424250` |
| 936 | 他写长信。 | ta utsushi 。 | `1424270` |
| 937 | 哪个比较贵？ | hi ? | `1424312` |
| 938 | 我喜欢你。 | waga ki 。 | `1424394` |
| 939 | 你為什麼懲罰他們？ | in mo chou ba tsuta ? | `1426337` |
| 940 | 我不懂你什么意思。 | waga fu ishi 。 | `1426499` |
| 941 | 她也喜欢巧克力。 | ki katsu ri yoku 。 | `1428135` |
| 942 | 张开嘴巴闭上眼睛。 | kuchibashi to moe gan sei 。 | `1438441` |
| 943 | 你已经吃晚饭了吗？ | ryou ? | `1438552` |
| 944 | 汤姆不喜欢我。 | fuki 。 | `1438558` |
| 945 | 我要一把剑！ | waga you ichiwa ! | `1441201` |
| 946 | 暑假過得如何？ | atsui toku ikaga ? | `1442715` |
| 947 | 我将6点回来。 | waga shou te n kai rai 。 | `1446899` |
| 948 | 桌子上有只猫吗？ | jou aru tada neko ? | `1446967` |
| 949 | 这事发生在很多年以前。 | zai nen izen 。 | `1446972` |
| 950 | 他是我的一位老朋友。 | ta ze ga teki ichi i rou hou yuu 。 | `1450532` |
| 951 | 他不适合当老师。 | ta fuatari rou 。 | `1450537` |
| 952 | 天空变得越来越暗了。 | tenkuu koshi rai e tsu an ryou 。 | `1456457` |
| 953 | 你妻子遇上麻煩，你怎麼還一副事不關己，己不勞心的樣子？ | saishi asa wan fuku kotofu onore futeki yousu ? | `1458917` |
| 954 | 恋爱使人盲目。 | koi nin mou moku 。 | `1471530` |
| 955 | 请你不要再哭啦。 | fuyou sai 。 | `1472065` |
| 956 | 她是俄羅斯人。 | niwakara kaku hito 。 | `1472385` |
| 957 | 下星期见. | shita sei ki . | `1476736` |
| 958 | 我住在提比里斯。 | waga juuzai hisage hi sa to koko 。 | `1482174` |
| 959 | 盒子裡面沒有東西。 | ri men to uzai 。 | `1490457` |
| 960 | 我祝你生日快乐。 | waga shuku hi ka i 。 | `1490466` |
| 961 | 你的钱够吗？ | ni de qian gou ma ? | `1490467` |
| 962 | 他们停下不说话了。 | ta shita furyou 。 | `1494028` |
| 963 | 我以前在山里。 | waga izen zai yamaza to 。 | `15` |
| 964 | 我希望你在我身边。 | waga kibou waga mi 。 | `1501737` |
| 965 | 数千人失业。 | suu sen nin shitsu 。 | `1501742` |
| 966 | 加油！ | ka yu ! | `1501769` |
| 967 | 你们学校有多少学生？ | gakkou yuuta shou ga ku sei ? | `1502337` |
| 968 | 她爱她的孩子。 | gaishi 。 | `1502338` |
| 969 | 您好，我跟總經理有約十點見面，這是我的面試通知。 | nin hao waga furi yuu yakujuu ten mimen ga teki men shi tsuuchi 。 | `1502687` |
| 970 | 忍一時,風平浪靜. 讓一步, 海闊天空. | shinobu ichiji fuu taira rou shizu . yuzuru ichi , ka ikatsu tenkuu . | `1502718` |
| 971 | 人要從狗猛酒酸的典故中吸取教訓。 | hitoyou takeshishusan te kiten kochuu suitori kyou kun 。 | `1502720` |
| 972 | 寬宏大量是個寶; 與人無爭結緣好 放下名利不煩惱; 心生歡喜不覺老. | tairyou ze ko ; tomo nin mu e n yoshimi houka myourifu wan ; kokoro seifu satoru rou . | `1502721` |
| 973 | 不思就說等於無的放矢。 | fuo mou tou o mutekippanashi ya 。 | `1502737` |
| 974 | 我不知道该说什么。 | waga fuchi dou 。 | `1504001` |
| 975 | 我去商店。 | ware saru shouten 。 | `1504028` |
| 976 | 那很可笑。 | na warai 。 | `1504989` |
| 977 | 我有点儿感动。 | waga yuuten 。 | `1504990` |
| 978 | 我爱娜塔莎。 | waga tou 。 | `1504996` |
| 979 | 我得好好儿地学习 | waga toku koukou chi gaku | `1505020` |
| 980 | 为什么你送给他这个礼物？ | ta rei motsu ? | `1505022` |
| 981 | 别来烦我。 | bie lai fan wo 。 | `1505477` |
| 982 | 让我们回家吧。 | ka 。 | `1506916` |
| 983 | 你們每天都讀書嗎？ | goto tento ? | `1507026` |
| 984 | 您每天都讀書嗎？ | tento ? | `1507027` |
| 985 | 他是个万事通。 | ta ze ban ji toori 。 | `1513420` |
| 986 | 喔，好像是有這麼回事，你稍等，我查一查。 | o kou zou ze yuu ka i ji tou waga 。 | `1513422` |
| 987 | 他早就到了。 | hoka hayai ryou 。 | `1513424` |
| 988 | 守宫砂是中国古代用来验证女人贞操的方法. | mamoru ze chuugoku kodai you rai nyonin teki houhou . | `1513430` |
| 989 | 不客气 | fukyaku | `1513716` |
| 990 | 我已经看完这本书了。 | waga miru kan 。 | `1516091` |
| 991 | 我的驾校老师说我应该更耐心一点。 | wareteki rou ga sarataishin itten 。 | `1516094` |
| 992 | 我还没有洗头。 | waga yuu arai 。 | `1516097` |
| 993 | 如果你的妻子离开了你，你会怎么想？ | joka saishi ryou sou ? | `1516100` |
| 994 | 天气预报说明天下午会下雨。 | te n mei tenka u ma e ge u 。 | `1516102` |
| 995 | 你最喜欢的电视节目是什么？ | ki ze ? | `1516103` |
| 996 | 教室里没剩下几个学生了。 | kyoushitsu sa to bo tsu tsu ku e sei ryou 。 | `1516104` |
| 997 | 世界语的创始人柴门霍夫是一个眼科医生。 | sekai nin shibaotto ze i chi ka i sei 。 | `1516184` |
| 998 | 请务必确认门是锁着的。 | teki 。 | `1516209` |
| 999 | 你会拉小提琴吗？ | heshageru shiyoote ikin ? | `1517747` |
| 1000 | 汤姆很紧张。 | tang mu hen jin zhang 。 | `1517754` |
| 1001 | 连日来，湖南建工集团积极做好资金、劳务队伍等准备，一批批项目陆续复工复产。 | lian ri lai,hu nan jian gong ji tuan ji ji zuo hao zi jin、lao wu dui wu deng zhun bei,yi pi pi xiang mu lu xu fu gong fu chan。 | korpus-besar |
| 1002 | ”在偌大水库边，裁判在认真地计数，侦察兵们在泥水中进行着俯卧撑强化训练。 | ”zai ruo da shui ku bian,cai pan zai ren zhen di ji shu,zhen cha bing men zai ni shui zhong jin xing zhe fu wo cheng qiang hua xun lian。 | korpus-besar |
| 1003 | 近年来，“湖南智造”硕果累累，厚积薄发。 | jin nian lai,“hu nan zhi zao”shuo guo lei lei,hou ji bo fa。 | korpus-besar |
| 1004 | 习近平说，基层公共服务关键看实效，要提高针对性，老百姓需要什么，我们就做什么。 | xi jin ping shuo,ji ceng gong gong fu wu guan jian kan shi xiao,yao ti gao zhen dui xing,lao bai xing xu yao shen me,wo men jiu zuo shen me。 | korpus-besar |
| 1005 | 必须个个人要效法越王勾践的‘卧薪尝胆’的精神和‘生聚教训’的方法来救国，然后国家才能救转，民族才可复兴！ | bi xu ge ge ren yao xiao fa yue wang gou jian de‘wo xin chang dan’de jing shen he‘sheng ju jiao xun’de fang fa lai jiu guo,ran hou guo jia cai neng jiu zhuan,min zu cai ke fu xing! | korpus-besar |
| 1006 | ”在平江县人大代表、县交通建设质量和造价服务站站长李呼龙的值班日记本上，密密麻麻记满了疫情期间每天的工作事项。 | ”zai ping jiang xian ren da dai biao、xian jiao tong jian she zhi liang he zao jia fu wu zhan zhan zhang li hu long de zhi ban ri ji ben shang,mi mi ma ma ji man le yi qing qi jian mei tian de gong zuo shi xiang。 | korpus-besar |
| 1007 | 我们的病例数量正在大幅下降，而不是上升。 | wo men de bing li shu liang zheng zai da fu xia jiang,er bu shi shang sheng。 | korpus-besar |
| 1008 | 不少市民在店里选购，一名消费者告诉记者，疫情期间只能在线上下单，现在终于可以走出家门，自己还是更喜欢在线下买菜，可以看到食材的新鲜程度。 | bu shao shi min zai dian li xuan gou,yi ming xiao fei zhe gao su ji zhe,yi qing qi jian zhi neng zai xian shang xia dan,xian zai zhong yu ke yi zou chu jia men,zi ji hai shi geng xi huan zai xian xia mai cai,ke yi kan dao shi cai de xin xian cheng du。 | korpus-besar |
| 1009 | ABC主播斯蒂芬諾普洛斯（George Stephanopoulous）主持了與拜登（Biden）在費城的市政廳節目，而NBC的格思裡（Savannah Guthrie）則主持了與特朗普的市政廳節目。 | ABCzhu bo si di fen nuo pu luo si(George Stephanopoulous)zhu chi le yu bai deng(Biden)zai fei cheng de shi zheng ting jie mu,erNBCde ge si li(Savannah Guthrie)ze zhu chi le yu te lang pu de shi zheng ting jie mu。 | korpus-besar |
| 1010 | ABC新闻网援引澳大利亚政府消息人士称，这是“中国对澳大利亚支持新冠疫情国际调查的报复”。 | ABCxin wen wang yuan yin ao da li ya zheng fu xiao xi ren shi cheng,zhe shi“zhong guo dui ao da li ya zhi chi xin guan yi qing guo ji diao cha de bao fu”。 | korpus-besar |
| 1011 | 「ABC猜想」最初於一九八五年由兩位歐洲數學家提出，是一個關於互質整數關係的難題。 | 「ABCcai xiang」zui chu yu yi jiu ba wu nian you liang wei ou zhou shu xue jia ti chu,shi yi ge guan yu hu zhi zheng shu guan xi de nan ti。 | korpus-besar |
| 1012 | Abercrombie & Fitch店員正在消毒使用過的試衣間。 | Abercrombie & Fitchdian yuan zheng zai xiao du shi yong guo de shi yi jian。 | korpus-besar |
| 1013 | AB Mauri 是世界上最大的酵母生产商之一，该公司位于蒙特利尔市 LaSalle 区，出产北美知名的 Fleischmann’s Yeast。 | AB Mauri shi shi jie shang zui da de jiao mu sheng chan shang zhi yi,gai gong si wei yu meng te li er shi LaSalle qu,chu chan bei mei zhi ming de Fleischmann’s Yeast。 | korpus-besar |
| 1014 | ABS-CBN曾对菲律宾造成数千人死亡的残酷“禁毒运动”进行广泛报道，激怒了杜特地。 | ABS-CBNceng dui fei lv bin zao cheng shu qian ren si wang de can ku“jin du yun dong”jin xing guang fan bao dao,ji nu le du te di。 | korpus-besar |
| 1015 | ABS是什么对于从事汽车方面的人员的人来说不是很陌生，但是对于没有接触过汽车方面知识的人可能就不会知道ABS是什么了，下面就由我来为大家讲解一下他的作用及怎么维修的吧。 | ABSshi shen me dui yu cong shi qi che fang mian de ren yuan de ren lai shuo bu shi hen mo sheng,dan shi dui yu mei you jie chu guo qi che fang mian zhi shi de ren ke neng jiu bu hui zhi daoABSshi shen me le,xia mian jiu you wo lai wei da jia jiang jie yi xia ta de zuo yong ji zen me wei xiu de ba。 | korpus-besar |
| 1016 | ACC自适应巡航 ，自动跟车，自动加减速保持安全距离，详细如下： | ACCzi shi ying xun hang ,zi dong gen che,zi dong jia jian su bao chi an quan ju li,xiang xi ru xia: | korpus-besar |
| 1017 | Adam亦指，香港要向前行，需要多點愛心、多點關愛，無分你我，人人都可以多走一步。 | Adamyi zhi,xiang gang yao xiang qian xing,xu yao duo dian ai xin、duo dian guan ai,wu fen ni wo,ren ren dou ke yi duo zou yi bu。 | korpus-besar |
| 1018 | 」Adam為湯漢斯（Tom Hanks）主演的電影《那一天傳奇》及曉格蘭特（Hugh Grant）主演的《冧歌有情人》創作主題曲，並憑《那一天傳奇》同名主題曲獲提名奧斯卡及金球獎最佳原創歌曲。 | 」Adamwei tang han si(Tom Hanks)zhu yan de dian ying《na yi tian chuan qi》ji xiao ge lan te(Hugh Grant)zhu yan de《lin ge you qing ren》chuang zuo zhu ti qu,bing ping《na yi tian chuan qi》tong ming zhu ti qu huo ti ming ao si ka ji jin qiu jiang zui jia yuan chuang ge qu。 | korpus-besar |
| 1019 | Temple St. | Temple St. | korpus-besar |
| 1020 | Aeroplan 现行的规定是，一个会员可以把自己积攒的里程数转给家人，但这位家人必须也是会员。 | Aeroplan xian xing de gui ding shi,yi ge hui yuan ke yi ba zi ji ji zan de li cheng shu zhuan gei jia ren,dan zhe wei jia ren bi xu ye shi hui yuan。 | korpus-besar |
| 1021 | AGA坦言自己是一個浪漫派的人，這點不難從她的作品中看出，今次大碟名稱《So Called Love Songs》，從字面來看就是「所謂的情歌」，在大碟中林林總總的愛情作品當中，樂迷總會找到屬於自己的那一首Love song。 | AGAtan yan zi ji shi yi ge lang man pai de ren,zhe dian bu nan cong ta de zuo pin zhong kan chu,jin ci da die ming cheng《So Called Love Songs》,cong zi mian lai kan jiu shi「suo wei de qing ge」,zai da die zhong lin lin zong zong de ai qing zuo pin dang zhong,le mi zong hui zhao dao shu yu zi ji de na yi shouLove song。 | korpus-besar |
| 1022 | Agnico Eagle 公司加拿大东部地区的业务副总裁 Daniel Paré 表示，其金矿现在的产量与疫情之前的差不多。 | Agnico Eagle gong si jia na da dong bu di qu de ye wu fu zong cai Daniel Paré biao shi,qi jin kuang xian zai de chan liang yu yi qing zhi qian de cha bu duo。 | korpus-besar |
| 1023 | Airbnb 也强烈建议所有的顾客仔细考量风险，并且在必要时尽早做退房的决定喔。 | Airbnb ye qiang lie jian yi suo you de gu ke zi xi kao liang feng xian,bing qie zai bi yao shi jin zao zuo tui fang de jue ding o。 | korpus-besar |
| 1024 | AI（人工智能）應用層面廣泛，將來觀賞足球比賽時，有機會聽到AI粵語旁述員的生動演繹。 | AI(ren gong zhi neng)ying yong ceng mian guang fan,jiang lai guan shang zu qiu bi sai shi,you ji hui ting daoAIyue yu pang shu yuan de sheng dong yan yi。 | korpus-besar |
| 1025 | Manaloco帶著全家一同來體驗，三歲的女兒被嚇哭了好幾次，但當他跟女兒道歉時，小女孩卻又哭又笑地說其實很喜歡，車外眾鬼一點都不可怕。 | Manalocodai zhu quan jia yi tong lai ti yan,san sui de nv er bei xia ku le hao ji ci,dan dang ta gen nv er dao qian shi,xiao nv hai que you ku you xiao di shuo qi shi hen xi huan,che wai zhong gui yi dian dou bu ke pa。 | korpus-besar |
| 1026 | Aka坦言當時自己的危機處理感極低，腦海一片空白只懂哭，幸幾位好友鎮定送她入院治療，她亦表示狗狗是人類最好朋友，會學習怎跟牠們好好相處。 | Akatan yan dang shi zi ji de wei ji chu li gan ji di,nao hai yi pian kong bai zhi dong ku,xing ji wei hao you zhen ding song ta ru yuan zhi liao,ta yi biao shi gou gou shi ren lei zui hao peng you,hui xue xi zen gen ta men hao hao xiang chu。 | korpus-besar |
| 1027 | Alain Delaquérière自纽约对本文有研究贡献。 | Alain Delaquérièrezi niu yue dui ben wen you yan jiu gong xian。 | korpus-besar |
| 1028 | 」Alan仔仲約埋一班落選戰友開心gathering，飲完靚湯再食盆菜，明年Alan開音樂會仲預埋佢哋玩。 | 」Alanzai zhong yue mai yi ban luo xuan zhan you kai xingathering,yin wan jing tang zai shi pen cai,ming nianAlankai yin le hui zhong yu mai qu die wan。 | korpus-besar |
| 1029 | Alan多謝導師出心出力幫參賽者，更發現原來入行多年都仲有好多進步空間，「導師都會鼓勵我話：『畀啲信心自己啦，好多參賽者會問你意見，你都會影響到人㗎。 | Alanduo xie dao shi chu xin chu li bang can sai zhe,geng fa xian yuan lai ru hang duo nian dou zhong you hao duo jin bu kong jian,「dao shi dou hui gu li wo hua:『bi di xin xin zi ji la,hao duo can sai zhe hui wen ni yi jian,ni dou hui ying xiang dao ren㗎。 | korpus-besar |
| 1030 | Alan說：「幸好現在限聚令放寬了已開始有演出，（可有開騷計畫？ | Alanshuo:「xing hao xian zai xian ju ling fang kuan le yi kai shi you yan chu,(ke you kai sao ji hua? | korpus-besar |
| 1031 | Albee Zhang、 Liu Yi和Coral Yang对本文有研究贡献。 | Albee Zhang、 Liu YiheCoral Yangdui ben wen you yan jiu gong xian。 | korpus-besar |
| 1032 | Albee Zhang自北京、Elsie Chen自武汉对本文有研究贡献。 | Albee Zhangzi bei jing、Elsie Chenzi wu han dui ben wen you yan jiu gong xian。 | korpus-besar |
| 1033 | 、Alchemy Guarantor LLC、Celeri Network，Inc. | 、Alchemy Guarantor LLC、Celeri Network,Inc. | korpus-besar |
| 1034 | Alethea Arnaquq-Baril指出，居住在北极圈内边远地区的许多因纽特家庭没有电脑也没有好的互联网服务，而电视节目就成了比较容易获取的资讯渠道；但加拿大广播公司CBC和加拿大土著人电视网APTN的现有电视节目缺乏因纽特语言内容。 | Alethea Arnaquq-Barilzhi chu,ju zhu zai bei ji quan nei bian yuan di qu de xu duo yin niu te jia ting mei you dian nao ye mei you hao de hu lian wang fu wu,er dian shi jie mu jiu cheng le bi jiao rong yi huo qu de zi xun qu dao;dan jia na da guang bo gong siCBChe jia na da tu zhu ren dian shi wangAPTNde xian you dian shi jie mu que fa yin niu te yu yan nei rong。 | korpus-besar |
| 1035 | Alexander Kueng）、利恩（Thomas Lane）、陶投（Tou Thao，音譯），則維持原有控罪。 | Alexander Kueng)、li en(Thomas Lane)、tao tou(Tou Thao,yin yi),ze wei chi yuan you kong zui。 | korpus-besar |
| 1036 | Alexander Kueng)被加控協助和教唆二級謀殺。 | Alexander Kueng)bei jia kong xie zhu he jiao suo er ji mou sha。 | korpus-besar |
| 1037 | Alex Halderman）表示，當中可能涉及人為錯誤，但暫時似乎是軟件設計時出現漏洞所致。 | Alex Halderman)biao shi,dang zhong ke neng she ji ren wei cuo wu,dan zan shi si hu shi ruan jian she ji shi chu xian lou dong suo zhi。 | korpus-besar |
| 1038 | Alicia Keys、John Legend、珍妮花赫遜（Jennifer Hudson）等有份演出，並提到黑人示威運動及警暴問題，Alicia在空無一人的大街彈鋼琴獻唱《Perfect Way to Die》，片段最後背景出現五年前被警員逼死的黑人女性Sandra Bland的肖像，以及顯示那些被警察殺害的黑人男性及女性的名字。 | Alicia Keys、John Legend、zhen ni hua he xun(Jennifer Hudson)deng you fen yan chu,bing ti dao hei ren shi wei yun dong ji jing bao wen ti,Aliciazai kong wu yi ren de da jie dan gang qin xian chang《Perfect Way to Die》,pian duan zui hou bei jing chu xian wu nian qian bei jing yuan bi si de hei ren nv xingSandra Blandde xiao xiang,yi ji xian shi na xie bei jing cha sha hai de hei ren nan xing ji nv xing de ming zi。 | korpus-besar |
| 1039 | Al Sharpton）和加納的母親卡爾（Carr Garner），皇后區州參議員劉醇逸也遠道而來參加。 | Al Sharpton)he jia na de mu qin ka er(Carr Garner),huang hou qu zhou can yi yuan liu chun yi ye yuan dao er lai can jia。 | korpus-besar |
| 1040 | Amber Wang、Claire Fu对本文有研究贡献。 | Amber Wang、Claire Fudui ben wen you yan jiu gong xian。 | korpus-besar |
| 1041 | Amber Wang对本文有研究贡献。 | Amber Wangdui ben wen you yan jiu gong xian。 | korpus-besar |
| 1042 | AMD在去年推出的标压处理器在游戏本市场的表现并不算好，仅有很少的厂商所采用，而今年比肩高端桌面级产品的新一代标压处理器能否为AMD在游戏本市场取得突破也十分值得期待。 | AMDzai qu nian tui chu de biao ya chu li qi zai you xi ben shi chang de biao xian bing bu suan hao,jin you hen shao de chang shang suo cai yong,er jin nian bi jian gao duan zhuo mian ji chan pin de xin yi dai biao ya chu li qi neng fou weiAMDzai you xi ben shi chang qu de tu po ye shi fen zhi de qi dai。 | korpus-besar |
| 1043 | Amy Chang Chien对本文有研究贡献。 | Amy Chang Chiendui ben wen you yan jiu gong xian。 | korpus-besar |
| 1044 | Amy Qin是《纽约时报》国际记者，报道中国文化、政治和社会之间的交叉领域。 | Amy Qinshi《niu yue shi bao》guo ji ji zhe,bao dao zhong guo wen hua、zheng zhi he she hui zhi jian de jiao cha ling yu。 | korpus-besar |
| 1045 | Amy大讚兩人冇架子好nice，既漂亮而且好瘦，喜歡她們的電影和唱歌… | Amyda zan liang ren mao jia zi haonice,ji piao liang er qie hao shou,xi huan ta men de dian ying he chang ge... | korpus-besar |
| 1046 | 將繼續成為兩人嘅粉絲。 | jiang ji xu cheng wei liang ren kai fen si。 | korpus-besar |
| 1047 | Ana Swanson、Maggie Haberman、Michael J. | Ana Swanson、Maggie Haberman、Michael J. | korpus-besar |
| 1048 | de la Merced、Raymond Zhong和Alan Rappeport对本文有报道贡献。 | de la Merced、Raymond ZhongheAlan Rappeportdui ben wen you bao dao gong xian。 | korpus-besar |
| 1049 | Andrew Griffith认为，由于加拿大勋章的发放对象是那些在各自领域做出杰出贡献的人士，是对过去几十年专业和社会活动的评估，所以从与时俱进的社会平等角度来看有迟滞效应问题。 | Andrew Griffithren wei,you yu jia na da xun zhang de fa fang dui xiang shi na xie zai ge zi ling yu zuo chu jie chu gong xian de ren shi,shi dui guo qu ji shi nian zhuan ye he she hui huo dong de ping gu,suo yi cong yu shi ju jin de she hui ping deng jiao du lai kan you chi zhi xiao ying wen ti。 | korpus-besar |
| 1050 | Andrews表示，現在已有太多病例必須追溯與追蹤，「我們禁不起這麼高的確診數目，沒有人希望情況變成這樣。 | Andrewsbiao shi,xian zai yi you tai duo bing li bi xu zhui su yu zhui zong,「wo men jin bu qi zhe me gao de que zhen shu mu,mei you ren xi wang qing kuang bian cheng zhe yang。 | korpus-besar |
| 1051 | Android Police 的 就曾表示，有消息说 LG 会主力以 V 系列来与 Samsung Galaxy S 系列对撼，G 系列就会淡出。 | Android Police de jiu ceng biao shi,you xiao xi shuo LG hui zhu li yi V xi lie lai yu Samsung Galaxy S xi lie dui han,G xi lie jiu hui dan chu。 | korpus-besar |
| 1052 | 」Angus the Beef直言會像Juno一樣嘗試不同創作，引導觀眾聽不同風格的音樂，不會因為一次不好便縮沙，屢敗屢戰！ | 」Angus the Beefzhi yan hui xiangJunoyi yang chang shi bu tong chuang zuo,yin dao guan zhong ting bu tong feng ge de yin le,bu hui yin wei yi ci bu hao bian suo sha,lv bai lv zhan! | korpus-besar |
| 1053 | Ani-Safe 計劃為家庭暴力受害者的寵物提供臨時的安置。 | Ani-Safe ji hua wei jia ting bao li shou hai zhe de chong wu ti gong lin shi de an zhi。 | korpus-besar |
| 1054 | Annamie Paul的主要竞争对手是代表自由党出马竞选的前电视主播Marci Ien，她也是黑人女性。 | Annamie Paulde zhu yao jing zheng dui shou shi dai biao zi you dang chu ma jing xuan de qian dian shi zhu boMarci Ien,ta ye shi hei ren nv xing。 | korpus-besar |
| 1055 | Anna介紹，需要購買個人保險的民眾可以使用EDD的收入作為收入證明，以降低保費，或者使用公司的團體保險斷保證明信來購買個人健康保險。 | Annajie shao,xu yao gou mai ge ren bao xian de min zhong ke yi shi yongEDDde shou ru zuo wei shou ru zheng ming,yi jiang di bao fei,huo zhe shi yong gong si de tuan ti bao xian duan bao zheng ming xin lai gou mai ge ren jian kang bao xian。 | korpus-besar |
| 1056 | Anna呼籲民眾在疫情期間多多使用Tela-doc以獲得遠程治療，民眾只需要在網上注冊申請之後，就會有醫生和你進行遠程視頻通話，並為你開藥，將藥方寄到民眾住址附近的藥房。 | Annahu yu min zhong zai yi qing qi jian duo duo shi yongTela-docyi huo de yuan cheng zhi liao,min zhong zhi xu yao zai wang shang zhu ce shen qing zhi hou,jiu hui you yi sheng he ni jin xing yuan cheng shi pin tong hua,bing wei ni kai yao,jiang yao fang ji dao min zhong zhu zhi fu jin de yao fang。 | korpus-besar |
| 1057 | Annie馬上報警，並把拍攝到的視頻傳給警方。 | Anniema shang bao jing,bing ba pai she dao de shi pin chuan gei jing fang。 | korpus-besar |
| 1058 | Ansonbean笑說：「都可能啦！ | Ansonbeanxiao shuo:「dou ke neng la! | korpus-besar |
| 1059 | Anthem 提供各種 Medicare Advantage 計劃，包括專為有資格同時享受 Medicare 和 Medicaid 的人設計的 HMO 計劃；Dual Special Needs 計劃（DNSP）；以及針對患有慢性疾病（例如糖尿病和心臟病）的個人的長期特殊需求計劃（CSNP）。 | Anthem ti gong ge zhong Medicare Advantage ji hua,bao kuo zhuan wei you zi ge tong shi xiang shou Medicare he Medicaid de ren she ji de HMO ji hua;Dual Special Needs ji hua(DNSP);yi ji zhen dui huan you man xing ji bing(li ru tang niao bing he xin zang bing)de ge ren de zhang qi te shu xu qiu ji hua(CSNP)。 | korpus-besar |
| 1060 | Anthony Fauci）CBS说，这艘游轮的传播程度基本上类似于在疫情爆发的中心热点区域。 | Anthony Fauci)CBSshuo,zhe sou you lun de chuan bo cheng du ji ben shang lei si yu zai yi qing bao fa de zhong xin re dian qu yu。 | korpus-besar |
| 1061 | Anthony Phan已準備競選連任市議員，如果他能當選，將會致力完成以下工作： | Anthony Phanyi zhun bei jing xuan lian ren shi yi yuan,ru guo ta neng dang xuan,jiang hui zhi li wan cheng yi xia gong zuo: | korpus-besar |
| 1062 | Aokbab覺得故事很吸引：「我睇劇本時被角色迷倒，阿靜在大掃除時丟東西，但其實你會感受到她丟東西其實是在逃避過去，那些物件代表女主角和其它人的關係，東西丟了，過去發生的事情不會消失，當中的情感衝突很有趣，我想很多現代人都會有共鳴！ | Aokbabjue de gu shi hen xi yin:「wo di ju ben shi bei jue se mi dao,a jing zai da sao chu shi diu dong xi,dan qi shi ni hui gan shou dao ta diu dong xi qi shi shi zai tao bi guo qu,na xie wu jian dai biao nv zhu jue he qi ta ren de guan xi,dong xi diu le,guo qu fa sheng de shi qing bu hui xiao shi,dang zhong de qing gan chong tu hen you qu,wo xiang hen duo xian dai ren dou hui you gong ming! | korpus-besar |
| 1063 | Aria-body可以像寄生虫一样附着在各种类型的文件上，因此它没有固定的活动模式。 | Aria-bodyke yi xiang ji sheng chong yi yang fu zhuo zai ge zhong lei xing de wen jian shang,yin ci ta mei you gu ding de huo dong mo shi。 | korpus-besar |
| 1064 | Ariana Grande Snoop Dogg坐鎮 Mariah Carey主理《瑪莉亞卡里的奇幻聖誕》 | Ariana Grande Snoop Doggzuo zhen Mariah Careyzhu li《ma li ya ka li de qi huan sheng dan》 | korpus-besar |
| 1065 | Arie形容是出道以來最貼近自己作品，更自爆多得師父林家棟做幕後推手，令她可以好似歌名的「哈菲」一樣，夠膽展露狂嘢另一面。 | Ariexing rong shi chu dao yi lai zui tie jin zi ji zuo pin,geng zi bao duo de shi fu lin jia dong zuo mu hou tui shou,ling ta ke yi hao si ge ming de「ha fei」yi yang,gou dan zhan lu kuang ye ling yi mian。 | korpus-besar |
| 1066 | Arktika号破冰船将加入俄罗斯北冰洋破冰船队序列，成为主力破冰船。 | Arktikahao po bing chuan jiang jia ru e luo si bei bing yang po bing chuan dui xu lie,cheng wei zhu li po bing chuan。 | korpus-besar |
| 1067 | AR眼鏡研發的下一階段，是研究員將與海軍特別部隊建立樣板眼鏡，於他們的軍犬上進行測試。 | ARyan jing yan fa de xia yi jie duan,shi yan jiu yuan jiang yu hai jun te bie bu dui jian li yang ban yan jing,yu ta men de jun quan shang jin xing ce shi。 | korpus-besar |
| 1068 | Avenir艾维亚版车型独享四驱系统，其它车型则均采用前驱形式。 | Avenirai wei ya ban che xing du xiang si qu xi tong,qi ta che xing ze jun cai yong qian qu xing shi。 | korpus-besar |
| 1069 | AWS當機影響不少客戶，包括影音串流機上盒業者Roku、軟件商Adobe的Spark平台、雲端相簿Flickr、亞馬遜智能安全子公司Ring、金融科技業者Affrim、目標百貨(Target)的送貨服務、紐約市運輸局的地鐵狀態網站等。 | AWSdang ji ying xiang bu shao ke hu,bao kuo ying yin chuan liu ji shang he ye zheRoku、ruan jian shangAdobedeSparkping tai、yun duan xiang buFlickr、ya ma xun zhi neng an quan zi gong siRing、jin rong ke ji ye zheAffrim、mu biao bai huo(Target)de song huo fu wu、niu yue shi yun shu ju de di tie zhuang tai wang zhan deng。 | korpus-besar |
| 1070 | AxiCorp的亚洲分析师Stephen Innes认为，虽然国际金融市场到目前为止还没有对中国武汉肺炎做出激烈反应，但如果武汉肺炎疫情继续恶化，其对世界经济会起到的拉后腿作用是惊人的。 | AxiCorpde ya zhou fen xi shiStephen Innesren wei,sui ran guo ji jin rong shi chang dao mu qian wei zhi hai mei you dui zhong guo wu han fei yan zuo chu ji lie fan ying,dan ru guo wu han fei yan yi qing ji xu e hua,qi dui shi jie jing ji hui qi dao de la hou tui zuo yong shi jing ren de。 | korpus-besar |
| 1071 | AYC的新理事在本周三的典禮上宣誓就職。 | AYCde xin li shi zai ben zhou san de dian li shang xuan shi jiu zhi。 | korpus-besar |
| 1072 | A事後求醫，發現右臉和左手有瘀傷，左耳出現紅斑，全身亦有多處擦傷。 | Ashi hou qiu yi,fa xian you lian he zuo shou you yu shang,zuo er chu xian hong ban,quan shen yi you duo chu ca shang。 | korpus-besar |
| 1073 | A：像我们常见的自然灾害和意外事故所导致损失，保险公司基本上都是负责赔偿的，当然具体条款是各地有所不同。 | A:xiang wo men chang jian de zi ran zai hai he yi wai shi gu suo dao zhi sun shi,bao xian gong si ji ben shang dou shi fu ze pei chang de,dang ran ju ti tiao kuan shi ge di you suo bu tong。 | korpus-besar |
| 1074 | A，在地球上就不同了，地壳下面的岩浆也在不停息的对流运动着，密度小的炽热岩浆在做上升运动。 | A,zai di qiu shang jiu bu tong le,di qiao xia mian de yan jiang ye zai bu ting xi de dui liu yun dong zhe,mi du xiao de chi re yan jiang zai zuo shang sheng yun dong。 | korpus-besar |
| 1075 | A女稱當時曾作出反抗，而事發後當晚就收到田蕤的微信問道：「你喜歡我嗎？ | Anv cheng dang shi ceng zuo chu fan kang,er shi fa hou dang wan jiu shou dao tian rui de wei xin wen dao:「ni xi huan wo ma? | korpus-besar |
| 1076 | a，宇宙尺度太大，都是以光年计算距离的，地球没有外星人光顾的价值。 | a,yu zhou chi du tai da,dou shi yi guang nian ji suan ju li de,di qiu mei you wai xing ren guang gu de jia zhi。 | korpus-besar |
| 1077 | 破釜沉舟——《史记·项羽本纪》 | po fu chen zhou——《shi ji·xiang yu ben ji》 | korpus-besar |
| 1078 | A级“网格纹套装”为此次新款时装里的潮款，网纹罩衫将身材遮盖得若隐若现，相信稍加染色之后，将会呈现不同的效果哦! | Aji“wang ge wen tao zhuang”wei ci ci xin kuan shi zhuang li de chao kuan,wang wen zhao shan jiang shen cai zhe gai de ruo yin ruo xian,xiang xin shao jia ran se zhi hou,jiang hui cheng xian bu tong de xiao guo o! | korpus-besar |
| 1079 | A股顯著走強，帶動內地券商股表現省鏡。 | A股xian zhu zou qiang,dai dong nei di quan shang gu biao xian sheng jing。 | korpus-besar |
| 1080 | 青衣属于京剧行当中的“净” | qing yi shu yu jing ju hang dang zhong de“jing” | korpus-besar |
| 1081 | A面采用了材质，表面进行了磨砂处理，金色龙盾标志熠熠生辉。 | Amian cai yong le cai zhi,biao mian jin xing le mo sha chu li,jin se long dun biao zhi yi yi sheng hui。 | korpus-besar |
| 1082 | A 项错误：《自叙帖》是怀素的作品。 | A xiang cuo wu:《zi xu tie》shi huai su de zuo pin。 | korpus-besar |
| 1083 | Babie 表示，這個觀念對同樣有僱用外傭姐姐的家庭來說是相當重要，小朋友不會被寵壞變王子公主，有些事情知道自己要去處理。 | Babie biao shi,zhe ge guan nian dui tong yang you gu yong wai yong jie jie de jia ting lai shuo shi xiang dang zhong yao,xiao peng you bu hui bei chong huai bian wang zi gong zhu,you xie shi qing zhi dao zi ji yao qu chu li。 | korpus-besar |
| 1084 | BACP委員羅莎．埃斯卡雷諾（Rosa Escareno）表示，芝市目前正處於抗擊疫情的關鍵時刻。 | BACPwei yuan luo sha.ai si ka lei nuo(Rosa Escareno)biao shi,zhi shi mu qian zheng chu yu kang ji yi qing de guan jian shi ke。 | korpus-besar |
| 1085 | Ballinger說，當時他們都以為這次攀爬又不成功，要半途而廢了，但是在包紮了傷口、休息了一個小時之後，哈靈頓決定繼續，最終成功。 | Ballingershuo,dang shi ta men dou yi wei zhe ci pan pa you bu cheng gong,yao ban tu er fei le,dan shi zai bao za le shang kou、xiu xi le yi ge xiao shi zhi hou,ha ling dun jue ding ji xu,zui zhong cheng gong。 | korpus-besar |
| 1086 | Barbados Welcome Stamp” 的项目，这是一种为期一年的工作签证，使外国人有权在疫情期间，到巴巴多斯来居住和工作。 | Barbados Welcome Stamp” de xiang mu,zhe shi yi zhong wei qi yi nian de gong zuo qian zheng,shi wai guo ren you quan zai yi qing qi jian,dao ba ba duo si lai ju zhu he gong zuo。 | korpus-besar |
| 1087 | Bartholomew’s Church and Community House）附近的外部環境和花園。 | Bartholomew’s Church and Community House)fu jin de wai bu huan jing he hua yuan。 | korpus-besar |
| 1088 | Battery Dance藝術總監Jonathan Hollander表示，此次會議顯然是為了提供社區對監獄項目設計投入的證據。 | Battery Danceyi shu zong jianJonathan Hollanderbiao shi,ci ci hui yi xian ran shi wei le ti gong she qu dui jian yu xiang mu she ji tou ru de zheng ju。 | korpus-besar |
| 1089 | BBC地区电视和数字在线团队也将合并，英国广播公司英国部主任海伦·托马斯表示，目前的媒体组织结构并没有反映出观众的需求。 | BBCdi qu dian shi he shu zi zai xian tuan dui ye jiang he bing,ying guo guang bo gong si ying guo bu zhu ren hai lun·tuo ma si biao shi,mu qian de mei ti zu zhi jie gou bing mei you fan ying chu guan zhong de xu qiu。 | korpus-besar |
| 1090 | BBC報道指出，全球目前共有數百組疫苗研發正在進行，速度最快的例如牛津大學已進入最後測試階段。 | BBCbao dao zhi chu,quan qiu mu qian gong you shu bai zu yi miao yan fa zheng zai jin xing,su du zui kuai de li ru niu jin da xue yi jin ru zui hou ce shi jie duan。 | korpus-besar |
| 1091 | BBC已就偽造的文件進行道歉，但BBC堅持表示，他們「在她參與採訪的決定中沒有起到任何作用」。 | BBCyi jiu wei zao de wen jian jin xing dao qian,danBBCjian chi biao shi,ta men「zai ta can yu cai fang de jue ding zhong mei you qi dao ren he zuo yong」。 | korpus-besar |
| 1092 | BBC詢問專家，特朗普試圖動用國家安全部隊非法執政是否可行。 | BBCxun wen zhuan jia,te lang pu shi tu dong yong guo jia an quan bu dui fei fa zhi zheng shi fou ke xing。 | korpus-besar |
| 1093 | BBI生命科學公布，要約人LJ Future Ltd. | BBIsheng ming ke xue gong bu,yao yue renLJ Future Ltd. | korpus-besar |
| 1094 | BB同各位哥哥姐姐打招呼啦，『Hello哥哥姐姐』… | BBtong ge wei ge ge jie jie da zhao hu la,『Helloge ge jie jie』... | korpus-besar |
| 1095 | 」只見穿上熊仔衫的B女背影，其間媽咪才開口講了幾句，已經嘈到V. | 」zhi jian chuan shang xiong zai shan deBnv bei ying,qi jian ma mi cai kai kou jiang le ji ju,yi jing cao daoV. | korpus-besar |
| 1096 | BC 省从上周日开始遭遇北极寒流，许多地区先是遭遇罕见大雪，之后又遭遇大风。 | BC sheng cong shang zhou ri kai shi zao yu bei ji han liu,xu duo di qu xian shi zao yu han jian da xue,zhi hou you zao yu da feng。 | korpus-besar |
| 1097 | BC 省卫生官邦妮·亨利（Bonnie Henry）医生说，去世者是一名男性，是林恩谷养老院 （Lynn Valley care home）的居民。 | BC sheng wei sheng guan bang ni·heng li(Bonnie Henry)yi sheng shuo,qu shi zhe shi yi ming nan xing,shi lin en gu yang lao yuan (Lynn Valley care home)de ju min。 | korpus-besar |
| 1098 | BC 省卫生官邦妮·亨利医生指出，华盛顿州的大多数病例集中在老人长期护理院，她说，现在任何人若想去探望自己年迈的亲人，都要三思而后行。 | BC sheng wei sheng guan bang ni·heng li yi sheng zhi chu,hua sheng dun zhou de da duo shu bing li ji zhong zai lao ren chang qi hu li yuan,ta shuo,xian zai ren he ren ruo xiang qu tan wang zi ji nian mai de qin ren,dou yao san si er hou xing。 | korpus-besar |
| 1099 | BC 省卫生官邦妮·亨利医生还对上周温哥华反种族歧视示威的规模之大表示失望。 | BC sheng wei sheng guan bang ni·heng li yi sheng hai dui shang zhou wen ge hua fan zhong zu qi shi shi wei de gui mo zhi da biao shi shi wang。 | korpus-besar |
| 1100 | BC 省官员说，只要参加的人没有任何新冠症状，就可以举行小型聚会，如后院烧烤。 | BC sheng guan yuan shuo,zhi yao can jia de ren mei you ren he xin guan zheng zhuang,jiu ke yi ju xing xiao xing ju hui,ru hou yuan shao kao。 | korpus-besar |
| 1101 | B C省当地卫生官员已经把对这名妇女的化验测试结果送到位于温尼伯市的加拿大国家微生物实验室 （ National Microbiology Lab）进行确认。 | B Csheng dang di wei sheng guan yuan yi jing ba dui zhe ming fu nv de hua yan ce shi jie guo song dao wei yu wen ni bo shi de jia na da guo jia wei sheng wu shi yan shi ( National Microbiology Lab)jin xing que ren。 | korpus-besar |
| 1102 | BC 省疾病控制中心（BCCDC）表示，对这名妇女的病毒检测为阳性，这一测试必须由位于温尼伯市的国家微生物实验室 （ National Microbiology Laboratory）确认。 | BC sheng ji bing kong zhi zhong xin(BCCDC)biao shi,dui zhe ming fu nv de bing du jian ce wei yang xing,zhe yi ce shi bi xu you wei yu wen ni bo shi de guo jia wei sheng wu shi yan shi ( National Microbiology Laboratory)que ren。 | korpus-besar |
| 1103 | BC 省的新冠病毒感染率是怎么被控制住的？ | BC sheng de xin guan bing du gan ran lv shi zen me bei kong zhi zhu de? | korpus-besar |
| 1104 | BC 省要求学校的教职工、家长和学生每天对健康状况进行自我评估，BC 省将不在学校中采取强制口罩措施，但在无法保持距离的情况下，则建议使用并会提供口罩。 | BC sheng yao qiu xue xiao de jiao zhi gong、jia zhang he xue sheng mei tian dui jian kang zhuang kuang jin xing zi wo ping gu,BC sheng jiang bu zai xue xiao zhong cai qu qiang zhi kou zhao cuo shi,dan zai wu fa bao chi ju li de qing kuang xia,ze jian yi shi yong bing hui ti gong kou zhao。 | korpus-besar |
| 1105 | BC 省首席公共卫生官邦妮·亨利（Bonnie Henry）医生说，新数据带来了 “希望”，但我们需要坚持下去。 | BC sheng shou xi gong gong wei sheng guan bang ni·heng li(Bonnie Henry)yi sheng shuo,xin shu ju dai lai le “xi wang”,dan wo men xu yao jian chi xia qu。 | korpus-besar |
| 1106 | BC省首席卫生官亨利（CP/Chad Hipolito） | BCsheng shou xi wei sheng guan heng li(CP/Chad Hipolito) | korpus-besar |
| 1107 | B、D 项正确：甲骨文最早，写在甲骨上；殷商时期出现了书写在青铜器上的金文；春秋战国时期同时出现了写在竹子上的竹简与写在布料上的帛 书；东汉时期蔡伦改进造纸术，让纸比较廉价，可以大规模应用，于是写在了纸上。 | B、D xiang zheng que:jia gu wen zui zao,xie zai jia gu shang;yin shang shi qi chu xian le shu xie zai qing tong qi shang de jin wen;chun qiu zhan guo shi qi tong shi chu xian le xie zai zhu zi shang de zhu jian yu xie zai bu liao shang de bo shu;dong han shi qi cai lun gai jin zao zhi shu,rang zhi bi jiao lian jia,ke yi da gui mo ying yong,yu shi xie zai le zhi shang。 | korpus-besar |
| 1108 | 」Be Chinatown行政主任勞微笑在昨天的一個探討振興華埠小商業的小組會議上道出業界的苦楚。 | 」Be Chinatownxing zheng zhu ren lao wei xiao zai zuo tian de yi ge tan tao zhen xing hua bu xiao shang ye de xiao zu hui yi shang dao chu ye jie de ku chu。 | korpus-besar |
| 1109 | Bella Huang对本文有研究贡献。 | Bella Huangdui ben wen you yan jiu gong xian。 | korpus-besar |
| 1110 | Bella今日分享生日派對的相片，留言：「其實在進入九月之前我的心情一直處於在一個緊繃狀態，不知道要怎麼面對這意義非凡的九月。 | Bellajin ri fen xiang sheng ri pai dui de xiang pian,liu yan:「qi shi zai jin ru jiu yue zhi qian wo de xin qing yi zhi chu yu zai yi ge jin beng zhuang tai,bu zhi dao yao zen me mian dui zhe yi yi fei fan de jiu yue。 | korpus-besar |
| 1111 | Ben Dooley报道日本商业和经济，对社会议题和商业与政治的交叉议题尤感兴趣。 | Ben Dooleybao dao ri ben shang ye he jing ji,dui she hui yi ti he shang ye yu zheng zhi de jiao cha yi ti you gan xing qu。 | korpus-besar |
| 1112 | Benny在他的Facebook页面上这样回答那些出现得最频繁的提问。 | Bennyzai ta deFacebookye mian shang zhe yang hui da na xie chu xian de zui pin fan de ti wen。 | korpus-besar |
| 1113 | Betty Louie眼含熱淚地表示，康年對她意義重大，因為她「在這裡長大，華埠沒有人沒來過這家餐館，如果你想知道誰去了那裡，只要走進來，這裡的人就會告訴你，你要找的人是在這裡開會或吃飯，還是在其他地方。 | Betty Louieyan han re lei di biao shi,kang nian dui ta yi yi zhong da,yin wei ta「zai zhe li zhang da,hua bu mei you ren mei lai guo zhe jia can guan,ru guo ni xiang zhi dao shui qu le na li,zhi yao zou jin lai,zhe li de ren jiu hui gao su ni,ni yao zhao de ren shi zai zhe li kai hui huo chi fan,hai shi zai qi ta di fang。 | korpus-besar |
| 1114 | Beyond Meat稱，無法預測新冠肺炎的持續影響，並繼續暫停發布營收指引。 | Beyond Meatcheng,wu fa yu ce xin guan fei yan de chi xu ying xiang,bing ji xu zan ting fa bu ying shou zhi yin。 | korpus-besar |
| 1115 | Bianca Andreescu家住加拿大多伦多郊区Mississauga市，她在世界女子网球界排名第六。 | Bianca Andreescujia zhu jia na da duo lun duo jiao quMississaugashi,ta zai shi jie nv zi wang qiu jie pai ming di liu。 | korpus-besar |
| 1116 | Bic Camera係日本最大型電器店，同場更有藥妝、食品，只有有限時間的旅客可以一站式買齊熱門手信。 | Bic Cameraxi ri ben zui da xing dian qi dian,tong chang geng you yao zhuang、shi pin,zhi you you xian shi jian de lv ke ke yi yi zhan shi mai qi re men shou xin。 | korpus-besar |
| 1117 | Bidle稱，病毒不會在水中存活很長時間，或甚至會在水中迅速地稀釋，故此，不大可能會以這種方式被感染；危險反而來自與別人的接觸或緊密接近。 | Bidlecheng,bing du bu hui zai shui zhong cun huo hen zhang shi jian,huo shen zhi hui zai shui zhong xun su di xi shi,gu ci,bu da ke neng hui yi zhe zhong fang shi bei gan ran;wei xian fan er lai zi yu bie ren de jie chu huo jin mi jie jin。 | korpus-besar |
| 1118 | Big Cat Rescue的聲明中，強調女義工伸手入老虎籠中的行為違反了園方規則，而佛州魚類與野生動物保護委員會表示，案件正在調查中。 | Big Cat Rescuede sheng ming zhong,qiang diao nv yi gong shen shou ru lao hu long zhong de xing wei wei fan le yuan fang gui ze,er fu zhou yu lei yu ye sheng dong wu bao hu wei yuan hui biao shi,an jian zheng zai diao cha zhong。 | korpus-besar |
| 1119 | B Nature Classroom、滴惜仔Water Save Dave、匿獅Lion、香港天文台HKO度天隊長、香港消防處Hong Kong Fire Services Department任何仁『食晏』？ | B Nature Classroom、di xi zaiWater Save Dave、ni shiLion、xiang gang tian wen taiHKOdu tian dui zhang、xiang gang xiao fang chuHong Kong Fire Services Departmentren he ren『shi yan』? | korpus-besar |
| 1120 | Bokota補充，老師們目前正在對學年核心知識進行加強，以確保學生可以順利步入下一學期，同時老師們也在盡量尋求線上課程和家庭作業的平衡點，希望學生在家仍然可以做出優秀的專題研究，因此上課時間也會略有縮短。 | Bokotabu chong,lao shi men mu qian zheng zai dui xue nian he xin zhi shi jin xing jia qiang,yi que bao xue sheng ke yi shun li bu ru xia yi xue qi,tong shi lao shi men ye zai jin liang xun qiu xian shang ke cheng he jia ting zuo ye de ping heng dian,xi wang xue sheng zai jia reng ran ke yi zuo chu you xiu de zhuan ti yan jiu,yin ci shang ke shi jian ye hui lve you suo duan。 | korpus-besar |
| 1121 | Boss直聘越来越流氓，早就卸载了！ | Bosszhi pin yue lai yue liu mang,zao jiu xie zai le! | korpus-besar |
| 1122 | Brian X. | Brian X. | korpus-besar |
| 1123 | Chen是时报首席消费科技作者。 | Chenshi shi bao shou xi xiao fei ke ji zuo zhe。 | korpus-besar |
| 1124 | Brittany和父親下午在機場接機口翹首以盼，他們手舉一張藍色「大字報」，寫著「歡迎從『監獄』回家」。 | Brittanyhe fu qin xia wu zai ji chang jie ji kou qiao shou yi pan,ta men shou ju yi zhang lan se「da zi bao」,xie zhu「huan ying cong『jian yu』hui jia」。 | korpus-besar |
| 1125 | B：“你咬吕洞宾，你急跳墙，鸡飞你跳，你改不了吃他！ | B:“ni yao lv dong bin,ni ji tiao qiang,ji fei ni tiao,ni gai bu liao chi ta! | korpus-besar |
| 1126 | B．有条件的单位一定要频繁为电梯间消毒，特别是按钮区。 | B.you tiao jian de dan wei yi ding yao pin fan wei dian ti jian xiao du,te bie shi an niu qu。 | korpus-besar |
| 1127 | B站大V“敬汉卿”的名字被企业抢注，抢注者还说，若你还自称“敬汉卿”，就联系各大平台封号。 | Bzhan daV“jing han qing”de ming zi bei qi ye qiang zhu,qiang zhu zhe hai shuo,ruo ni hai zi cheng“jing han qing”,jiu lian xi ge da ping tai feng hao。 | korpus-besar |
| 1128 | B组的第二场比赛,SLS马不停蹄对决Magma,双方都选择出了偏团战的阵容。 | Bzu de di er chang bi sai,SLSma bu ting ti dui jueMagma,shuang fang dou xuan ze chu le pian tuan zhan de zhen rong。 | korpus-besar |
| 1129 | B细胞增殖并产生与其表面蛋白形状相同的抗体。 | Bxi bao zeng zhi bing chan sheng yu qi biao mian dan bai xing zhuang xiang tong de kang ti。 | korpus-besar |
| 1130 | B 项正确：“颠张”指张旭，代表作《自言帖》。 | B xiang zheng que:“dian zhang”zhi zhang xu,dai biao zuo《zi yan tie》。 | korpus-besar |
| 1131 | Cactus Jack也特地為麥當勞員工設計了量身打造的制服。 | Cactus Jackye te di wei mai dang lao yuan gong she ji le liang shen da zao de zhi fu。 | korpus-besar |
| 1132 | Cameron Kaiser)表示，學校病毒傳播預測指標主要來自於社區，儘管目前仍出現新病例，但該縣病例率已經下降至可考慮豁免小學開放的程度。 | Cameron Kaiser)biao shi,xue xiao bing du chuan bo yu ce zhi biao zhu yao lai zi yu she qu,jin guan mu qian reng chu xian xin bing li,dan gai xian bing li lv yi jing xia jiang zhi ke kao lv huo mian xiao xue kai fang de cheng du。 | korpus-besar |
| 1133 | Campaign」開始相關的救濟工作，為家庭護理人員籌集、購買和分發口罩和手套。 | Campaign」kai shi xiang guan de jiu ji gong zuo,wei jia ting hu li ren yuan chou ji、gou mai he fen fa kou zhao he shou tao。 | korpus-besar |
| 1134 | CANON多合一打印機功能包括彩色打印、彩色掃描同彩色影印，備有SELPHY智能手機應用程式，可以直接打印相片、掃描同埋作雲端打印。 | CANONduo he yi da yin ji gong neng bao kuo cai se da yin、cai se sao miao tong cai se ying yin,bei youSELPHYzhi neng shou ji ying yong cheng shi,ke yi zhi jie da yin xiang pian、sao miao tong mai zuo yun duan da yin。 | korpus-besar |
| 1135 | Carolann Harris捐了一个肾脏给给丈夫， 两人已不再担心。 | Carolann Harrisjuan le yi ge shen zang gei gei zhang fu, liang ren yi bu zai dan xin。 | korpus-besar |
| 1136 | Catherine Kane法官说，在审核了有关的机密文件和听取了各方的论证后她得出的结论是，加拿大政府对提交给孟晚舟律师团有关美加警方、情报机构电讯联络秘密文件进行的删节并不构成“关键信息的迷失”，孟晚舟律师团要求解密的信息与其要达到的辩护目的没有关系。 | Catherine Kanefa guan shuo,zai shen he le you guan de ji mi wen jian he ting qu le ge fang de lun zheng hou ta de chu de jie lun shi,jia na da zheng fu dui ti jiao gei meng wan zhou lv shi tuan you guan mei jia jing fang、qing bao ji gou dian xun lian luo mi mi wen jian jin xing de shan jie bing bu gou cheng“guan jian xin xi de mi shi”,meng wan zhou lv shi tuan yao qiu jie mi de xin xi yu qi yao da dao de bian hu mu di mei you guan xi。 | korpus-besar |
| 1137 | CBC 派往美国几个关键地点的记者会发来现场报道，专家们将进行现场分析。 | CBC pai wang mei guo ji ge guan jian di dian de ji zhe hui fa lai xian chang bao dao,zhuan jia men jiang jin xing xian chang fen xi。 | korpus-besar |
| 1138 | CBC记者就此了斯坦福大学医学院教授王智弘和几位加拿大有关专业人士。 | CBCji zhe jiu ci le si tan fu da xue yi xue yuan jiao shou wang zhi hong he ji wei jia na da you guan zhuan ye ren shi。 | korpus-besar |
| 1139 | CBP洛杉磯現場運營總監馬特爾(Clos Martel)強調，假冒品嚴重侵犯美國工人、製造商和創新競爭力，對美國經濟產生巨大影響，該局將會持續投入大量資源偵查、攔截和扣押任何侵犯知識產權法商品。 | CBPluo shan ji xian chang yun ying zong jian ma te er(Clos Martel)qiang diao,jia mao pin yan zhong qin fan mei guo gong ren、zhi zao shang he chuang xin jing zheng li,dui mei guo jing ji chan sheng ju da ying xiang,gai ju jiang hui chi xu tou ru da liang zi yuan zhen cha、lan jie he kou ya ren he qin fan zhi shi chan quan fa shang pin。 | korpus-besar |
| 1140 | CBS 原定於周日晚才播出這個訪問節目。 | CBS yuan ding yu zhou ri wan cai bo chu zhe ge fang wen jie mu。 | korpus-besar |
| 1141 | CCACC與慈濟基金會有多年的合作，包括為社區提供免費報稅服務，關懷患病會員和無子女照顧的獨居老人等。 | CCACCyu ci ji ji jin hui you duo nian de he zuo,bao kuo wei she qu ti gong mian fei bao shui fu wu,guan huai huan bing hui yuan he wu zi nv zhao gu de du ju lao ren deng。 | korpus-besar |
| 1142 | CCF也已獲得加州州政府指定為該地區以社區為根據的行政組織（ Administrative Community Based Organization ，簡稱ACBO）。 | CCFye yi huo de jia zhou zhou zheng fu zhi ding wei gai di qu yi she qu wei gen ju de xing zheng zu zhi( Administrative Community Based Organization ,jian chengACBO)。 | korpus-besar |
| 1143 | CCPA研究助理羅茲沃斯基（Michal Rozworski）在一份新聞稿中說，在這場大流行中，我們被告知「大家都在一條船上」，但是研究表明，事實並非如此。 | CCPAyan jiu zhu li luo zi wo si ji(Michal Rozworski)zai yi fen xin wen gao zhong shuo,zai zhe chang da liu xing zhong,wo men bei gao zhi「da jia dou zai yi tiao chuan shang」,dan shi yan jiu biao ming,shi shi bing fei ru ci。 | korpus-besar |
| 1144 | CDC已敦促全美各高校考慮取消學生的出國交流和其他國際旅行計劃。 | CDCyi dun cu quan mei ge gao xiao kao lv qu xiao xue sheng de chu guo jiao liu he qi ta guo ji lv xing ji hua。 | korpus-besar |
| 1145 | CDC指出，其他國家的郵輪持續出現疫情爆發，即使郵輪有衛生和安全指引亦無法阻止病毒擴散。 | CDCzhi chu,qi ta guo jia de you lun chi xu chu xian yi qing bao fa,ji shi you lun you wei sheng he an quan zhi yin yi wu fa zu zhi bing du kuo san。 | korpus-besar |
| 1146 | CDC的預測表明，未來四個星期內，亞利桑那州，阿拉巴馬州，佛羅裡達州，愛達荷州，蒙大拿州，北達科他州，內華達州，俄亥俄州，南卡羅來納州，田納西州，德州，美屬維京群島和西弗吉尼亞州的新死亡人數可能會比過去週四增加。 | CDCde yu ce biao ming,wei lai si ge xing qi nei,ya li sang na zhou,a la ba ma zhou,fu luo li da zhou,ai da he zhou,meng da na zhou,bei da ke ta zhou,nei hua da zhou,e hai e zhou,nan ka luo lai na zhou,tian na xi zhou,de zhou,mei shu wei jing qun dao he xi fu ji ni ya zhou de xin si wang ren shu ke neng hui bi guo qu zhou si zeng jia。 | korpus-besar |
| 1147 | CDC表示，現象反映其他原因的求醫個案減少，兒童受虐和疏忽照顧的情況也可能惡化，而兒童的傷勢也變得嚴重。 | CDCbiao shi,xian xiang fan ying qi ta yuan yin de qiu yi ge an jian shao,er tong shou nve he shu hu zhao gu de qing kuang ye ke neng e hua,er er tong de shang shi ye bian de yan zhong。 | korpus-besar |
| 1148 | CDC資深官員梅索尼爾（Nancy Messonnier）表示，他們將會與FDA、國防部對醫護行業人員、長期護理機構居民進行密切觀察，評估疫苗的免疫效果。 | CDCzi shen guan yuan mei suo ni er(Nancy Messonnier)biao shi,ta men jiang hui yuFDA、guo fang bu dui yi hu xing ye ren yuan、zhang qi hu li ji gou ju min jin xing mi qie guan cha,ping gu yi miao de mian yi xiao guo。 | korpus-besar |
| 1149 | ＊CDPAP親人照顧計劃（病人的家庭成員可為患者當護理員）； | *CDPAPqin ren zhao gu ji hua(bing ren de jia ting cheng yuan ke wei huan zhe dang hu li yuan); | korpus-besar |
| 1150 | Cecilia Kang负责报道华盛顿的技术和监管政策。 | Cecilia Kangfu ze bao dao hua sheng dun de ji shu he jian guan zheng ce。 | korpus-besar |
| 1151 | Celine/Loewe/Chloe小手袋合集（持續. | Celine/Loewe/Chloexiao shou dai he ji(chi xu. | korpus-besar |
| 1152 | Central Quebec School Board 学校董事会的所有学校，只有 MacLean Memorial School、 Riverside Regional Elementary School、 Riverside Regional High School 和 Jimmy Sandy Memorial School 正常开课； | Central Quebec School Board xue xiao dong shi hui de suo you xue xiao,zhi you MacLean Memorial School、 Riverside Regional Elementary School、 Riverside Regional High School he Jimmy Sandy Memorial School zheng chang kai ke; | korpus-besar |
| 1153 | CGTN前日又放出數段採訪視頻，高福表示，開發疫苗或藥物需要時間，疫苗將用於健康人群，因此要確保開發的疫苗是安全和有效的。 | CGTNqian ri you fang chu shu duan cai fang shi pin,gao fu biao shi,kai fa yi miao huo yao wu xu yao shi jian,yi miao jiang yong yu jian kang ren qun,yin ci yao que bao kai fa de yi miao shi an quan he you xiao de。 | korpus-besar |
| 1154 | Chadwick的工作人員在其社交網公開死訊，並上載一張黑白照，稱他在妻子以及家人陪同之下，在住所去世。 | Chadwickde gong zuo ren yuan zai qi she jiao wang gong kai si xun,bing shang zai yi zhang hei bai zhao,cheng ta zai qi zi yi ji jia ren pei tong zhi xia,zai zhu suo qu shi。 | korpus-besar |
| 1155 | Charlene 經過再三考慮，及得到先生的頂力支持下，決心投身選戰，爭取為庫巿服務的機會，用實際行動回饋社區。 | Charlene jing guo zai san kao lv,ji de dao xian sheng de ding li zhi chi xia,jue xin tou shen xuan zhan,zheng qu wei ku fu fu wu de ji hui,yong shi ji xing dong hui kui she qu。 | korpus-besar |
| 1156 | Charles張專精各種貸款疑難，通通沒問題！ | Charleszhang zhuan jing ge zhong dai kuan yi nan,tong tong mei wen ti! | korpus-besar |
| 1157 | Charles 張專精真正不查收入，不查稅表，不查薪水貸款。 | Charles zhang zhuan jing zhen zheng bu cha shou ru,bu cha shui biao,bu cha xin shui dai kuan。 | korpus-besar |
| 1158 | Charles認為這一改動會讓投資客的資金變得更靈活，貸了再買，買了再貸，更多詳情歡迎讀者查詢。 | Charlesren wei zhe yi gai dong hui rang tou zi ke de zi jin bian de geng ling huo,dai le zai mai,mai le zai dai,geng duo xiang qing huan ying du zhe cha xun。 | korpus-besar |
| 1159 | CheckCheckCin米水茶飲可以幫助趕走暑氣同濕氣，最適合夏天消暑解渴同時養生！ | CheckCheckCinmi shui cha yin ke yi bang zhu gan zou shu qi tong shi qi,zui shi he xia tian xiao shu jie ke tong shi yang sheng! | korpus-besar |
| 1160 | China Mac是華裔二代，母親是香港人，他出生和成長都在紐約。 | China Macshi hua yi er dai,mu qin shi xiang gang ren,ta chu sheng he cheng zhang dou zai niu yue。 | korpus-besar |
| 1161 | China Mac等人在林則徐廣場向民眾派發食物。 | China Macdeng ren zai lin ze xu guang chang xiang min zhong pai fa shi wu。 | korpus-besar |
| 1162 | Chinatown 意見為主，不加建不土改，儘量保留歷史性的外牆，內部全為非牟利組織的社區服務。 | Chinatown yi jian wei zhu,bu jia jian bu tu gai,jin liang bao liu li shi xing de wai qiang,nei bu quan wei fei mou li zu zhi de she qu fu wu。 | korpus-besar |
| 1163 | Choe Sang-Hun自韩国首尔、黄瑞黎(Sui-Lee Wee)自新加坡报道。 | Choe Sang-Hunzi han guo shou er、huang rui li(Sui-Lee Wee)zi xin jia po bao dao。 | korpus-besar |
| 1164 | CHP並未說明認定原因或其他相關細節。 | CHPbing wei shuo ming ren ding yuan yin huo qi ta xiang guan xi jie。 | korpus-besar |
| 1165 | CHP官員Ryann Grimes表示，目前可見越來越多「roll racing」的活動，賽車手們在高速公路極速奔馳，由於多數加州居民認真在家避疫，比賽越來越肆無忌憚。 | CHPguan yuanRyann Grimesbiao shi,mu qian ke jian yue lai yue duo「roll racing」de huo dong,sai che shou men zai gao su gong lu ji su ben chi,you yu duo shu jia zhou ju min ren zhen zai jia bi yi,bi sai yue lai yue si wu ji dan。 | korpus-besar |
| 1166 | 」Chris Haynes報道。 | 」Chris Haynesbao dao。 | korpus-besar |
| 1167 | Chroma Labs先前开发的Chroma Stories app可以让您填写时尚和视觉丰富的布局模板和框架，以便向Instagram Stories、Snapchat等发布视觉故事和更多内容。 | Chroma Labsxian qian kai fa deChroma Stories appke yi rang nin tian xie shi shang he shi jue feng fu de bu ju mu ban he kuang jia,yi bian xiangInstagram Stories、Snapchatdeng fa bu shi jue gu shi he geng duo nei rong。 | korpus-besar |
| 1168 | Chrome OS甚至直接重新導向某類Windows檔案類型到Parallels，使更容易開啟平常要用桌面應用程式開啟的檔案。 | Chrome OSshen zhi zhi jie chong xin dao xiang mou leiWindowsdang an lei xing daoParallels,shi geng rong yi kai qi ping chang yao yong zhuo mian ying yong cheng shi kai qi de dang an。 | korpus-besar |
| 1169 | Citizen Lab形容是次為歷來最大規模、專門針對一個機構內人員的黑客襲擊行動。 | Citizen Labxing rong shi ci wei li lai zui da gui mo、zhuan men zhen dui yi ge ji gou nei ren yuan de hei ke xi ji xing dong。 | korpus-besar |
| 1170 | Claire Fu、Tiffany May、Zoe Mou、Amy Qin和Li Yuan对本文有报道和研究贡献。 | Claire Fu、Tiffany May、Zoe Mou、Amy QinheLi Yuandui ben wen you bao dao he yan jiu gong xian。 | korpus-besar |
| 1171 | Claire Fu有研究贡献。 | Claire Fuyou yan jiu gong xian。 | korpus-besar |
| 1172 | Claire Fu自北京、Lin Qiqing自上海及Motoko Rich自东京对本文有报道和研究贡献。 | Claire Fuzi bei jing、Lin Qiqingzi shang hai jiMotoko Richzi dong jing dui ben wen you bao dao he yan jiu gong xian。 | korpus-besar |
| 1173 | ClassicNeo】 和 【L. | ClassicNeo】 he 【L. | korpus-besar |
| 1174 | CMS局長承諾很快再派員進行另一次調查。 | CMSju zhang cheng nuo hen kuai zai pai yuan jin xing ling yi ci diao cha。 | korpus-besar |
| 1175 | CNBC報道，梅多斯是在「空軍一號」上對隨行記者說的這番話，但他沒有談到具體有哪些應用程序會被禁。 | CNBCbao dao,mei duo si shi zai「kong jun yi hao」shang dui sui xing ji zhe shuo de zhe fan hua,dan ta mei you tan dao ju ti you na xie ying yong cheng xu hui bei jin。 | korpus-besar |
| 1176 | CNBC報道，統計局稱該錯誤源於統計人員在調查中將許多「暫時停薪留職（furloughed）」的人員計入「由於休假等其他原因缺勤」人員這一類別，因此有大批人雖然失業，但並未計入在失業率內。 | CNBCbao dao,tong ji ju cheng gai cuo wu yuan yu tong ji ren yuan zai diao cha zhong jiang xu duo「zan shi ting xin liu zhi(furloughed)」de ren yuan ji ru「you yu xiu jia deng qi ta yuan yin que qin」ren yuan zhe yi lei bie,yin ci you da pi ren sui ran shi ye,dan bing wei ji ru zai shi ye lv nei。 | korpus-besar |
| 1177 | CNN上周五晚引述消息人士報道，特朗普女兒伊萬卡的一名私人助理確診感染。 | CNNshang zhou wu wan yin shu xiao xi ren shi bao dao,te lang pu nv er yi wan ka de yi ming si ren zhu li que zhen gan ran。 | korpus-besar |
| 1178 | CNN上月的一项民调发现，有三分之一的美国人表示，就算市面上有充足的平价疫苗，他们也不会尝试接种。 | CNNshang yue de yi xiang min diao fa xian,you san fen zhi yi de mei guo ren biao shi,jiu suan shi mian shang you chong zu de ping jia yi miao,ta men ye bu hui chang shi jie zhong。 | korpus-besar |
| 1179 | CNN報道，賓州、密州、威州和全國一樣，今年的郵寄選票數目創下紀錄，但當地並沒有提前點算選票，加上郵寄選票大多投向拜登，所以出現了最終的局面。 | CNNbao dao,bin zhou、mi zhou、wei zhou he quan guo yi yang,jin nian de you ji xuan piao shu mu chuang xia ji lu,dan dang di bing mei you ti qian dian suan xuan piao,jia shang you ji xuan piao da duo tou xiang bai deng,suo yi chu xian le zui zhong de ju mian。 | korpus-besar |
| 1180 | CNN报道称，白宫记者团没有被提前告知总统的此次活动。 | CNNbao dao cheng,bai gong ji zhe tuan mei you bei ti qian gao zhi zong tong de ci ci huo dong。 | korpus-besar |
| 1181 | CNN的报道给特朗普泼冷水说，福克斯的领导层或许会保持沉默，但他们相信“自己的媒体帝国比特朗普的更大”。 | CNNde bao dao gei te lang pu po leng shui shuo,fu ke si de ling dao ceng huo xu hui bao chi chen mo,dan ta men xiang xin“zi ji de mei ti di guo bi te lang pu de geng da”。 | korpus-besar |
| 1182 | CNN称，特朗普和梅拉尼娅默默地在金斯伯格的灵柩后站了一会儿，随后两人一同乘车回到了白宫。 | CNNcheng,te lang pu he mei la ni ya mo mo di zai jin si bo ge de ling jiu hou zhan le yi hui er,sui hou liang ren yi tong cheng che hui dao le bai gong。 | korpus-besar |
| 1183 | CNN称，特朗普拒绝戴口罩的原因是，在他试图让美国人民相信危机正在解除的当口，他担心自己戴着口罩的形象会传递出负面的信息。 | CNNcheng,te lang pu ju jue dai kou zhao de yuan yin shi,zai ta shi tu rang mei guo ren min xiang xin wei ji zheng zai jie chu de dang kou,ta dan xin zi ji dai zhe kou zhao de xing xiang hui chuan di chu fu mian de xin xi。 | korpus-besar |
| 1184 | CNN认为，这场辩论使中国成为大赢家，因为特朗普对规则的蔑视是“给民主批评者的一份礼物”。 | CNNren wei,zhe chang bian lun shi zhong guo cheng wei da ying jia,yin wei te lang pu dui gui ze de mie shi shi“gei min zhu pi ping zhe de yi fen li wu”。 | korpus-besar |
| 1185 | 」CoCo又和大家分享用氣炸鍋整的果仁，笑指本來打算在網上出售，但因疫情關係擱置，加上親手整的產量不高，所以要再作考慮，蔣怡曾於法國藍帶學院學廚，最近就在中華廚藝學院學習中菜，希望多了解中菜的原理和傳統，笑言不少朋友都提議她拍片放上網教煮餸，不過她忙於照顧小朋友，只有半夜才有時間專心拍片。 | 」CoCoyou he da jia fen xiang yong qi zha guo zheng de guo ren,xiao zhi ben lai da suan zai wang shang chu shou,dan yin yi qing guan xi ge zhi,jia shang qin shou zheng de chan liang bu gao,suo yi yao zai zuo kao lv,jiang yi ceng yu fa guo lan dai xue yuan xue chu,zui jin jiu zai zhong hua chu yi xue yuan xue xi zhong cai,xi wang duo liao jie zhong cai de yuan li he chuan tong,xiao yan bu shao peng you dou ti yi ta pai pian fang shang wang jiao zhu song,bu guo ta mang yu zhao gu xiao peng you,zhi you ban ye cai you shi jian zhuan xin pai pian。 | korpus-besar |
| 1186 | Cool max纖維針織面料能夠迅速將汗水和濕氣導離皮膚表面，時刻保持皮膚乾爽舒適。 | Cool maxxian wei zhen zhi mian liao neng gou xun su jiang han shui he shi qi dao li pi fu biao mian,shi ke bao chi pi fu qian shuang shu shi。 | korpus-besar |
| 1187 | Costco收銀處顧客均保持安全距離。 | Costcoshou yin chu gu ke jun bao chi an quan ju li。 | korpus-besar |
| 1188 | Penney正與富國、美銀及摩通等債權人商討，如何在破產保護期間繼續有限度運作。 | Penneyzheng yu fu guo、mei yin ji mo tong deng zhai quan ren shang tao,ru he zai po chan bao hu qi jian ji xu you xian du yun zuo。 | korpus-besar |
| 1189 | Crew的約十六億五千萬美元債務轉換為股權，公司控制權將移交給主要債權人，包括對沖基金Anchorage Capital、黑石集團旗下信貸公司GSO Capital Partners等。 | Crewde yue shi liu yi wu qian wan mei yuan zhai wu zhuan huan wei gu quan,gong si kong zhi quan jiang yi jiao gei zhu yao zhai quan ren,bao kuo dui chong ji jinAnchorage Capital、hei shi ji tuan qi xia xin dai gong siGSO Capital Partnersdeng。 | korpus-besar |
| 1190 | Crew門市、一百七十二家工廠直銷店及旗下一百三十二家休閒服飾品牌Madewell門市，年銷售總額為二十五億美元（約一百九十四億港元）。 | Crewmen shi、yi bai qi shi er jia gong chang zhi xiao dian ji qi xia yi bai san shi er jia xiu xian fu shi pin paiMadewellmen shi,nian xiao shou zong e wei er shi wu yi mei yuan(yue yi bai jiu shi si yi gang yuan)。 | korpus-besar |
| 1191 | CRISPR的英文全稱是Clustered Regularly Interspaced Short Palindromic Repeats，中文翻譯為規律成簇的間隔短回文重複。 | CRISPRde ying wen quan cheng shiClustered Regularly Interspaced Short Palindromic Repeats,zhong wen fan yi wei gui lv cheng cu de jian ge duan hui wen zhong fu。 | korpus-besar |
| 1192 | CTU部門的工作人員通過不斷和孩子建立親密的友好關係，而感化孩子們，讓他們勇於承認或指控和案件相關的信息。 | CTUbu men de gong zuo ren yuan tong guo bu duan he hai zi jian li qin mi de you hao guan xi,er gan hua hai zi men,rang ta men yong yu cheng ren huo zhi kong he an jian xiang guan de xin xi。 | korpus-besar |
| 1193 | CVS則表示，過往曾遭破壞的店舖會受保護，店鋪將在安全情況下繼續服務顧客。 | CVSze biao shi,guo wang ceng zao po huai de dian pu hui shou bao hu,dian pu jiang zai an quan qing kuang xia ji xu fu wu gu ke。 | korpus-besar |
| 1194 | Yan的说唱歌手陈广仁说。 | Yande shuo chang ge shou chen guang ren shuo。 | korpus-besar |
| 1195 | Cyberquad ATV 也一同亮相。 | Cyberquad ATV ye yi tong liang xiang。 | korpus-besar |
| 1196 | CY在演唱完《如果我是陳奕迅》後，評判金廣誠指他的聲音很像初期的陳奕迅，希望他能有屬於自己的style，CY聞言竟說：「但呢個是我平時把聲，我平時把聲都係咁架喎。 | CYzai yan chang wan《ru guo wo shi chen yi xun》hou,ping pan jin guang cheng zhi ta de sheng yin hen xiang chu qi de chen yi xun,xi wang ta neng you shu yu zi ji destyle,CYwen yan jing shuo:「dan ne ge shi wo ping shi ba sheng,wo ping shi ba sheng dou xi gan jia wai。 | korpus-besar |
| 1197 | 」CY諗都冇諗就答：「但係呢個係我把聲嚟喎，我平時講嘢都係咁過喎！ | 」CYshen dou mao shen jiu da:「dan xi ne ge xi wo ba sheng li wai,wo ping shi jiang ye dou xi gan guo wai! | korpus-besar |
| 1198 | 」C君：「嘉賓愈年輕愈有趣，好似江嘉敏、劉穎鏇，喺外國返嚟嘅陳豪，完全唔識答，會亂咁答，但好好笑，視帝黎耀祥就最勁，佢睇晒每一集，所以好識玩，憑經驗、智慧、知識上嚟攞你啲錢咁，有晒攻略，唔係單靠運氣。 | 」Cjun:「jia bin yu nian qing yu you qu,hao si jiang jia min、liu ying xuan,xi wai guo fan li kai chen hao,wan quan wu shi da,hui luan gan da,dan hao hao xiao,shi di li yao xiang jiu zui jin,qu di shai mei yi ji,suo yi hao shi wan,ping jing yan、zhi hui、zhi shi shang li luo ni di qian gan,you shai gong lve,wu xi dan kao yun qi。 | korpus-besar |
| 1199 | 《海国图志》是中国近代史上最早的一部介绍世界地理、历史的巨著D. | 《hai guo tu zhi》shi zhong guo jin dai shi shang zui zao de yi bu jie shao shi jie di li、li shi de ju zhuD. | korpus-besar |
| 1200 | C题中给出了有NaCl晶体存在，但并没有说NaCl晶体的质量不再减少，故C不正确。 | Cti zhong gei chu le youNaCljing ti cun zai,dan bing mei you shuoNaCljing ti de zhi liang bu zai jian shao,guCbu zheng que。 | korpus-besar |
| 1201 | DACA所保護的對象完全是非法移民，應該說是很有政治傾向的議題。 | DACAsuo bao hu de dui xiang wan quan shi fei fa yi min,ying gai shuo shi hen you zheng zhi qing xiang de yi ti。 | korpus-besar |
| 1202 | DaDa和朱仔都承認拍完這套戲，對揀對象會更清楚自己要求，DaDa說：「我本身要求都係要貼近我，小朋友唔可以係我一個責任，係兩人都要畀時間，思想要一致，有共同認識。 | DaDahe zhu zai dou cheng ren pai wan zhe tao xi,dui jian dui xiang hui geng qing chu zi ji yao qiu,DaDashuo:「wo ben shen yao qiu dou xi yao tie jin wo,xiao peng you wu ke yi xi wo yi ge ze ren,xi liang ren dou yao bi shi jian,si xiang yao yi zhi,you gong tong ren shi。 | korpus-besar |
| 1203 | DAIGO與北川隨後分別發聲明，向Fans及傳媒正式公佈喜訊，北川指：「我已懷有身孕，身體很好，以後仍然會工作。 | DAIGOyu bei chuan sui hou fen bie fa sheng ming,xiangFansji chuan mei zheng shi gong bu xi xun,bei chuan zhi:「wo yi huai you shen yun,shen ti hen hao,yi hou reng ran hui gong zuo。 | korpus-besar |
| 1204 | Daisy坦言，直覺告訴不要拔走插頭，相信孩子可以度過難關，Daisy拒絕醫生放棄搶救的要求，祈求孩子可以康復。 | Daisytan yan,zhi jue gao su bu yao ba zou cha tou,xiang xin hai zi ke yi du guo nan guan,Daisyju jue yi sheng fang qi qiang jiu de yao qiu,qi qiu hai zi ke yi kang fu。 | korpus-besar |
| 1205 | Daniel Turner表示，特朗普當局的「公共負擔」政策是對民眾和此次疫情的一大隱患。 | Daniel Turnerbiao shi,te lang pu dang ju de「gong gong fu dan」zheng ce shi dui min zhong he ci ci yi qing de yi da yin huan。 | korpus-besar |
| 1206 | Daniel Victor是时报驻香港记者，报道领域广泛，主要关注突发新闻。 | Daniel Victorshi shi bao zhu xiang gang ji zhe,bao dao ling yu guang fan,zhu yao guan zhu tu fa xin wen。 | korpus-besar |
| 1207 | David E. | David E. | korpus-besar |
| 1208 | Sanger是时报国家安全记者。 | Sangershi shi bao guo jia an quan ji zhe。 | korpus-besar |
| 1209 | David M. | David M. | korpus-besar |
| 1210 | Halbfinger自耶路撒冷、Adam Rasgon自以色列荷兹利亚报道。 | Halbfingerzi ye lu sa leng、Adam Rasgonzi yi se lie he zi li ya bao dao。 | korpus-besar |
| 1211 | David Naylor认为加拿大应该继续保持与世界卫生组织的合作关系。 | David Naylorren wei jia na da ying gai ji xu bao chi yu shi jie wei sheng zu zhi de he zuo guan xi。 | korpus-besar |
| 1212 | David Paltiel）說：「疫苗不能挽救生命，但疫苗（發放）計劃可以。 | David Paltiel)shuo:「yi miao bu neng wan jiu sheng ming,dan yi miao(fa fang)ji hua ke yi。 | korpus-besar |
| 1213 | D&A將做夢也想不到的超現實場景搬到你的眼前，將生活裏有關餃子的一切：叮當作響的瓶瓶罐罐、蒜醋糖鹽，都精心選取、提煉、用藝術的手法無限放大，一本正經地創作了這場讓你用眼睛鼻子觸覺和心去吃餃子的沈浸式體驗。 | D&Ajiang zuo meng ye xiang bu dao de chao xian shi chang jing ban dao ni de yan qian,jiang sheng huo li you guan jiao zi de yi qie:ding dang zuo xiang de ping ping guan guan、suan cu tang yan,dou jing xin xuan qu、ti lian、yong yi shu de shou fa wu xian fang da,yi ben zheng jing di chuang zuo le zhe chang rang ni yong yan jing bi zi chu jue he xin qu chi jiao zi de shen jin shi ti yan。 | korpus-besar |
| 1214 | DBX的内饰秉承传统、复古理念，细节突出现代元素，典雅与精致达到了完美平衡。 | DBXde nei shi bing cheng chuan tong、fu gu li nian,xi jie tu chu xian dai yuan su,dian ya yu jing zhi da dao le wan mei ping heng。 | korpus-besar |
| 1215 | 《DC巅峰战场》是由DC正版授权的多英雄对战手游。 | 《DCdian feng zhan chang》shi youDCzheng ban shou quan de duo ying xiong dui zhan shou you。 | korpus-besar |
| 1216 | Dear Jane的《銀河修理員》獲網民拉票支持，他們稱是講述大愛的歌，特別在疫境下，大家很辛苦和大壓力，需要關心。 | Dear Janede《yin he xiu li yuan》huo wang min la piao zhi chi,ta men cheng shi jiang shu da ai de ge,te bie zai yi jing xia,da jia hen xin ku he da ya li,xu yao guan xin。 | korpus-besar |
| 1217 | Deferred一般在早申请阶段，即学校将你的申请推迟到常规申请季去决策，以便进一步了解你是否有更优秀的材料可补充，不少学校喜欢发defer信，跟申请者保持一种暧昧不明的关系。 | Deferredyi ban zai zao shen qing jie duan,ji xue xiao jiang ni de shen qing tui chi dao chang gui shen qing ji qu jue ce,yi bian jin yi bu liao jie ni shi fou you geng you xiu de cai liao ke bu chong,bu shao xue xiao xi huan fadeferxin,gen shen qing zhe bao chi yi zhong ai mei bu ming de guan xi。 | korpus-besar |
| 1218 | Delgado 说道：" 分散囤积的松鼠用嗅觉寻找食物的同时，它们也记得当时存放的地点。 | Delgado shuo dao:" fen san tun ji de song shu yong xiu jue xun zhao shi wu de tong shi,ta men ye ji de dang shi cun fang de di dian。 | korpus-besar |
| 1219 | Demetri Terzopoulos教授也尝试使用深度卷积神经网络，进行肺结节的探测，在AI人工智能时代通过数据驱动的机器学习对成像技术作出了突出贡献。 | Demetri Terzopoulosjiao shou ye chang shi shi yong shen du juan ji shen jing wang luo,jin xing fei jie jie de tan ce,zaiAIren gong zhi neng shi dai tong guo shu ju qu dong de ji qi xue xi dui cheng xiang ji shu zuo chu le tu chu gong xian。 | korpus-besar |
| 1220 | Deyvion 表示，「當見到救自己一命的消防員一起去接他時，幾乎哭了出來。 | Deyvion biao shi,「dang jian dao jiu zi ji yi ming de xiao fang yuan yi qi qu jie ta shi,ji hu ku le chu lai。 | korpus-besar |
| 1221 | DMV仍然建議顧客使用網上服務和虛擬服務以及其他服務管道來完成手續，包括符合資格的駕照和車輛登記續期等等。 | DMVreng ran jian yi gu ke shi yong wang shang fu wu he xu ni fu wu yi ji qi ta fu wu guan dao lai wan cheng shou xu,bao kuo fu he zi ge de jia zhao he che liang deng ji xu qi deng deng。 | korpus-besar |
| 1222 | DMV 局長史蒂夫·高登（Steve Gordon）表示：「這種非接觸式的服務，讓我們在疫情期間照常運作，繼續服務居民。 | DMV ju zhang shi di fu·gao deng(Steve Gordon)biao shi:「zhe zhong fei jie chu shi de fu wu,rang wo men zai yi qing qi jian zhao chang yun zuo,ji xu fu wu ju min。 | korpus-besar |
| 1223 | DMV預計，完成以前取消的路考預約需要幾周時間。 | DMVyu ji,wan cheng yi qian qu xiao de lu kao yu yue xu yao ji zhou shi jian。 | korpus-besar |
| 1224 | Dolores Huerta（多洛雷斯·韋爾塔）畢生為受壓迫、被剝權的人民爭取公民權和人權。 | Dolores Huerta(duo luo lei si·wei er ta)bi sheng wei shou ya po、bei bo quan de ren min zheng qu gong min quan he ren quan。 | korpus-besar |
| 1225 | DoorDash公司的服务模式是网上收集餐饮外卖订单、把订单发送给快递小哥、快递员把餐饮外卖送货上门。 | DoorDashgong si de fu wu mo shi shi wang shang shou ji can yin wai mai ding dan、ba ding dan fa song gei kuai di xiao ge、kuai di yuan ba can yin wai mai song huo shang men。 | korpus-besar |
| 1226 | DOT強制汽車不准行駛緬街，汽車由狹窄擁擠的街道左轉 或右轉行駛，製造人為塞車，長期困擾法拉盛交通的問題雪上加霜。 | DOTqiang zhi qi che bu zhun xing shi mian jie,qi che you xia zhai yong ji de jie dao zuo zhuan huo you zhuan xing shi,zhi zao ren wei sai che,zhang qi kun rao fa la sheng jiao tong de wen ti xue shang jia shuang。 | korpus-besar |
| 1227 | Doug Perez和他的狗Chubby。 | Doug Perezhe ta de gouChubby。 | korpus-besar |
| 1228 | Do姐問現在二人關係是否已昇華？ | Dojie wen xian zai er ren guan xi shi fou yi sheng hua? | korpus-besar |
| 1229 | Power汽車質量副總裁Dave Sargent對此表示。 | Powerqi che zhi liang fu zong caiDave Sargentdui ci biao shi。 | korpus-besar |
| 1230 | Duck四款式三層口罩開售（即日起至售完止） | Ducksi kuan shi san ceng kou zhao kai shou(ji ri qi zhi shou wan zhi) | korpus-besar |
| 1231 | Duo Security 能核准用戶存取應用前，除了用戶名稱和密碼，再加上二次認證登入，透過手機裝置驗證用戶身分，登入時手機會收到確認訊息，但毋須再輸入密碼，確認就能登入，以零信任模式（Zero-trust Model），減少遺失密碼的攻擊。 | Duo Security neng he zhun yong hu cun qu ying yong qian,chu le yong hu ming cheng he mi ma,zai jia shang er ci ren zheng deng ru,tou guo shou ji zhuang zhi yan zheng yong hu shen fen,deng ru shi shou ji hui shou dao que ren xun xi,dan wu xu zai shu ru mi ma,que ren jiu neng deng ru,yi ling xin ren mo shi(Zero-trust Model),jian shao yi shi mi ma de gong ji。 | korpus-besar |
| 1232 | D)、加州河濱縣東谷市副市長尤煜琳(Jocelyn Yow)；大會主持人是華美博物館董事何欣晏、華中科技大學南加州校友會會長王檑。 | D)、jia zhou he bin xian dong gu shi fu shi zhang you yu lin(Jocelyn Yow);da hui zhu chi ren shi hua mei bo wu guan dong shi he xin yan、hua zhong ke ji da xue nan jia zhou xiao you hui hui zhang wang lei。 | korpus-besar |
| 1233 | D口粮在研发伊始，就确定其“应急口粮”的定位，追求高热量、易保存和口味差。 | Dkou liang zai yan fa yi shi,jiu que ding qi“ying ji kou liang”de ding wei,zhui qiu gao re liang、yi bao cun he kou wei cha。 | korpus-besar |
| 1234 | 山药蛋派——赵树理——《吕梁英雄传》 | shan yao dan pai——zhao shu li——《lv liang ying xiong zhuan》 | korpus-besar |
| 1235 | 纸上谈兵——《史记·廉颇蔺相如列传》 | zhi shang tan bing——《shi ji·lian po lin xiang ru lie zhuan》 | korpus-besar |
| 1236 | D 项正确：四库指经、史、子、集。 | D xiang zheng que:si ku zhi jing、shi、zi、ji。 | korpus-besar |
| 1237 | D 项错误：古文运动是唐宋时期，没到元朝，到宋代就已经结束了。 | D xiang cuo wu:gu wen yun dong shi tang song shi qi,mei dao yuan chao,dao song dai jiu yi jing jie shu le。 | korpus-besar |
| 1238 | EA 与动视暴雪同时要求所有北美的员工在家工作。 | EA yu dong shi bao xue tong shi yao qiu suo you bei mei de yuan gong zai jia gong zuo。 | korpus-besar |
| 1239 | eBay賣旗下分類廣告業務，吸引大批企業爭奪，包括德國出版商Axel Springer與私募基金KKR合組的財團、黑石集團牽頭的財團等，而挪威網絡廣告公司Adevinta ASA亦於截標前出手。 | eBaymai qi xia fen lei guang gao ye wu,xi yin da pi qi ye zheng duo,bao kuo de guo chu ban shangAxel Springeryu si mu ji jinKKRhe zu de cai tuan、hei shi ji tuan qian tou de cai tuan deng,er nuo wei wang luo guang gao gong siAdevinta ASAyi yu jie biao qian chu shou。 | korpus-besar |
| 1240 | ECMO俗称“人工肺”，它能暂时替代患者不堪重负的肺部功能。 | ECMOsu cheng“ren gong fei”,ta neng zan shi ti dai huan zhe bu kan zhong fu de fei bu gong neng。 | korpus-besar |
| 1241 | ECMO和气管支架两台手术，术前准备完毕。 | ECMOhe qi guan zhi jia liang tai shou shu,shu qian zhun bei wan bi。 | korpus-besar |
| 1242 | ECMO团队整装待发，刘述来确认救护车载医疗设备完好后，一路向北。 | ECMOtuan dui zheng zhuang dai fa,liu shu lai que ren jiu hu che zai yi liao she bei wan hao hou,yi lu xiang bei。 | korpus-besar |
| 1243 | ECMO替代肺部功能时，将原本流经患者肺部进行氧合的血液转移到ECMO进行，然后再回输到患者体内，以保证全身的氧气供应，需要科学精准控制血液、空气流量、流速。 | ECMOti dai fei bu gong neng shi,jiang yuan ben liu jing huan zhe fei bu jin xing yang he de xue ye zhuan yi daoECMOjin xing,ran hou zai hui shu dao huan zhe ti nei,yi bao zheng quan shen de yang qi gong ying,xu yao ke xue jing zhun kong zhi xue ye、kong qi liu liang、liu su。 | korpus-besar |
| 1244 | EDD強調，該工具將能改善失業救濟金申請過程，有效驗證領取救濟金者身份並阻止詐騙犯罪行為。 | EDDqiang diao,gai gong ju jiang neng gai shan shi ye jiu ji jin shen qing guo cheng,you xiao yan zheng ling qu jiu ji jin zhe shen fen bing zu zhi zha pian fan zui xing wei。 | korpus-besar |
| 1245 | EDG这边怎么一楼秒选了个石头人？ | EDGzhe bian zen me yi lou miao xuan le ge shi tou ren? | korpus-besar |
| 1246 | Eimi Yamamitsu、Makiko Inoue、Hisako Ueno自东京，Ben Dooley、Edward Wong自华盛顿，Elaine Yu自香港对本文有报道贡献。 | Eimi Yamamitsu、Makiko Inoue、Hisako Uenozi dong jing,Ben Dooley、Edward Wongzi hua sheng dun,Elaine Yuzi xiang gang dui ben wen you bao dao gong xian。 | korpus-besar |
| 1247 | Elantra車主可以為每個共享的數位鑰匙定制不同的車輛功能，並且能設定每個共享數位鑰匙的使用時間。 | Elantrache zhu ke yi wei mei ge gong xiang de shu wei yao shi ding zhi bu tong de che liang gong neng,bing qie neng she ding mei ge gong xiang shu wei yao shi de shi yong shi jian。 | korpus-besar |
| 1248 | Elisabeth Bik博士因多次揭露中國科研人員涉嫌「學術不端和造假」，而在國內聲名鵲起。 | Elisabeth Bikbo shi yin duo ci jie lu zhong guo ke yan ren yuan she xian「xue shu bu duan he zao jia」,er zai guo nei sheng ming que qi。 | korpus-besar |
| 1249 | Elisabeth Rosenthal曾是一名急诊室医生，并在担任《纽约时报》驻华记者期间报道了SARS的暴发。 | Elisabeth Rosenthalceng shi yi ming ji zhen shi yi sheng,bing zai dan ren《niu yue shi bao》zhu hua ji zhe qi jian bao dao leSARSde bao fa。 | korpus-besar |
| 1250 | Ellis的媽媽Lauta表示，這是兒子人生最後的一個聖誕節，所以要把一生的慶祝活動一次過做完。 | Ellisde ma maLautabiao shi,zhe shi er zi ren sheng zui hou de yi ge sheng dan jie,suo yi yao ba yi sheng de qing zhu huo dong yi ci guo zuo wan。 | korpus-besar |
| 1251 | M鄧紫棋，但她的奮鬥目標卻是薛凱琪，「佢識做戲又可以唱歌，形象正面又靚。 | Mdeng zi qi,dan ta de fen dou mu biao que shi xue kai qi,「qu shi zuo xi you ke yi chang ge,xing xiang zheng mian you jing。 | korpus-besar |
| 1252 | 」講到上位，Mangie坦言為家人而努力，「我覺得對自己影響冇乜特別，反而想我屋企喺其他人面前會proud of有我呢個女。 | 」jiang dao shang wei,Mangietan yan wei jia ren er nu li,「wo jue de dui zi ji ying xiang mao mie te bie,fan er xiang wo wu qi xi qi ta ren mian qian huiproud ofyou wo ne ge nv。 | korpus-besar |
| 1253 | Eric Buschow表示，事發地點位於馬裡布Leo Carrillo州立公園和文杜拉縣穆谷岬（Point Mugu）州立公園的中間，並不屬於二者之一，因此該地區沒有張貼任何警告表示，但是從視屏中可以看到，該海岸岩石林立，而且峭壁高聳，隨時都會有滑坡的可能。 | Eric Buschowbiao shi,shi fa di dian wei yu ma li buLeo Carrillozhou li gong yuan he wen du la xian mu gu jia(Point Mugu)zhou li gong yuan de zhong jian,bing bu shu yu er zhe zhi yi,yin ci gai di qu mei you zhang tie ren he jing gao biao shi,dan shi cong shi ping zhong ke yi kan dao,gai hai an yan shi lin li,er qie qiao bi gao song,sui shi dou hui you hua po de ke neng。 | korpus-besar |
| 1254 | ERROR四位成員到電台為新歌《我們很帥》宣傳。 | ERRORsi wei cheng yuan dao dian tai wei xin ge《wo men hen shuai》xuan chuan。 | korpus-besar |
| 1255 | ESPN一篇报道称，NBA中国学校中的教练殴打球员，运动员居住条件恶劣，还被剥夺了学校与NBA合作之初承诺的文化课教育。 | ESPNyi pian bao dao cheng,NBAzhong guo xue xiao zhong de jiao lian ou da qiu yuan,yun dong yuan ju zhu tiao jian e lie,hai bei bo duo le xue xiao yuNBAhe zuo zhi chu cheng nuo de wen hua ke jiao yu。 | korpus-besar |
| 1256 | ESPN名記報道，獨行俠助理教練斯蒂芬．塞拉斯即將成為火箭的下一任主教練；然後補充報道火箭最終聘用塞拉斯的原因：「火箭對塞拉斯在進攻戰術方面的獨特見解，他與卡萊爾，柯利弗德，以及他的父親，保羅．塞拉斯的共事經歷感到非常滿意。 | ESPNming ji bao dao,du xing xia zhu li jiao lian si di fen.sai la si ji jiang cheng wei huo jian de xia yi ren zhu jiao lian;ran hou bu chong bao dao huo jian zui zhong pin yong sai la si de yuan yin:「huo jian dui sai la si zai jin gong zhan shu fang mian de du te jian jie,ta yu ka lai er,ke li fu de,yi ji ta de fu qin,bao luo.sai la si de gong shi jing li gan dao fei chang man yi。 | korpus-besar |
| 1257 | ESPN記者文霍斯特透露說，「我聽說已經有一筆交易達成了，就是不知道是真還是假。 | ESPNji zhe wen huo si te tou lu shuo,「wo ting shuo yi jing you yi bi jiao yi da cheng le,jiu shi bu zhi dao shi zhen hai shi jia。 | korpus-besar |
| 1258 | Eucalyptus）成分的精油能夠防蚊，效果約等同於濃度百分之十五至二十的避蚊胺，除此以外的精油則未必有效防蚊。 | Eucalyptus)cheng fen de jing you neng gou fang wen,xiao guo yue deng tong yu nong du bai fen zhi shi wu zhi er shi de bi wen an,chu ci yi wai de jing you ze wei bi you xiao fang wen。 | korpus-besar |
| 1259 | Ezra Cheung、Katherine Li、Jamie Tarabay自香港，Chris Buckley自北京对本文有报道贡献。 | Ezra Cheung、Katherine Li、Jamie Tarabayzi xiang gang,Chris Buckleyzi bei jing dui ben wen you bao dao gong xian。 | korpus-besar |
| 1260 | E號地鐵更換路軌期間，大都會捷運局將在Jamaica-Van Wyck車站加派巴士免費接載乘客往來停駛的Sutphin Boulevard和Parsons Boulevard F站與Sutphin-JFK和Jamaica Center E站。 | Ehao di tie geng huan lu gui qi jian,da du hui jie yun ju jiang zaiJamaica-Van Wyckche zhan jia pai ba shi mian fei jie zai cheng ke wang lai ting shi deSutphin BoulevardheParsons Boulevard Fzhan yuSutphin-JFKheJamaica Center Ezhan。 | korpus-besar |
| 1261 | Facebook上的记录显示，该页面由“希望之声”网络运营，其Facebook页面上的一篇永久置顶的帖子里是法轮功的宣传视频。 | Facebookshang de ji lu xian shi,gai ye mian you“xi wang zhi sheng”wang luo yun ying,qiFacebookye mian shang de yi pian yong jiu zhi ding de tie zi li shi fa lun gong de xuan chuan shi pin。 | korpus-besar |
| 1262 | Facebook从中国抄了多少东西？ | Facebookcong zhong guo chao le duo shao dong xi? | korpus-besar |
| 1263 | facebook及Google強力反對任何強制他們分享廣告收益的舉措。 | facebookjiGoogleqiang li fan dui ren he qiang zhi ta men fen xiang guang gao shou yi de ju cuo。 | korpus-besar |
| 1264 | Zuckberg 认为，就算政府要解除禁足令，也应该要以缓慢、渐进的方式进行，以确保疫情持续受控，保护返回工作岗位的员工的安全，同时卫生专家也建议在很长一段时间内，都不该有大团民众聚集的活动。 | Zuckberg ren wei,jiu suan zheng fu yao jie chu jin zu ling,ye ying gai yao yi huan man、jian jin de fang shi jin xing,yi que bao yi qing chi xu shou kong,bao hu fan hui gong zuo gang wei de yuan gong de an quan,tong shi wei sheng zhuan jia ye jian yi zai hen zhang yi duan shi jian nei,dou bu gai you da tuan min zhong ju ji de huo dong。 | korpus-besar |
| 1265 | Facebook和Google已经取代了数百家公司，他们缩小了世界对互联网的定义”。 | FacebookheGoogleyi jing qu dai le shu bai jia gong si,ta men suo xiao le shi jie dui hu lian wang de ding yi”。 | korpus-besar |
| 1266 | Facebook和扎克伯格做了什么？ | Facebookhe zha ke bo ge zuo le shen me? | korpus-besar |
| 1267 | Facebook在博客表示，GIPHY将作为Instagram团队的一员加入了脸书。 | Facebookzai bo ke biao shi,GIPHYjiang zuo weiInstagramtuan dui de yi yuan jia ru le lian shu。 | korpus-besar |
| 1268 | Facebook在某些情况下会根据地域限制言论。 | Facebookzai mou xie qing kuang xia hui gen ju di yu xian zhi yan lun。 | korpus-besar |
| 1269 | Facebook專頁「香港山女 Mountain Girl HK」晚上發文指，近日看到不少口罩被丟棄於山中，但不敢上前檢起。 | Facebookzhuan ye「xiang gang shan nv Mountain Girl HK」wan shang fa wen zhi,jin ri kan dao bu shao kou zhao bei diu qi yu shan zhong,dan bu gan shang qian jian qi。 | korpus-besar |
| 1270 | Facebook把自己的行为伪装成爱国主义，旨在结束我们在美国市场的存在。 | Facebookba zi ji de xing wei wei zhuang cheng ai guo zhu yi,zhi zai jie shu wo men zai mei guo shi chang de cun zai。 | korpus-besar |
| 1271 | Facebook正在旗下的Instagram上推出一个名为Reels的类似TikTok的功能。 | Facebookzheng zai qi xia deInstagramshang tui chu yi ge ming weiReelsde lei siTikTokde gong neng。 | korpus-besar |
| 1272 | Facebook此前曾因拒绝删除与佩洛西相关的“深伪”视频而广受批评。 | Facebookci qian ceng yin ju jue shan chu yu pei luo xi xiang guan de“shen wei”shi pin er guang shou pi ping。 | korpus-besar |
| 1273 | Facebook還開始限制外界對其辦公室的訪問，並與Twitter都取消了參加即將在得克薩斯州奧斯汀舉行的音樂節。 | Facebookhai kai shi xian zhi wai jie dui qi ban gong shi de fang wen,bing yuTwitterdou qu xiao le can jia ji jiang zai de ke sa si zhou ao si ting ju xing de yin le jie。 | korpus-besar |
| 1274 | Facebook首席执行官马克·扎克伯格。 | Facebookshou xi zhi xing guan ma ke·zha ke bo ge。 | korpus-besar |
| 1275 | Facebook高管和員工紛紛譴責稱「容忍暴力和錯誤信息擴散的行為令人無法接受」、「在這裡工作是一種恥辱」。 | Facebookgao guan he yuan gong fen fen qian ze cheng「rong ren bao li he cuo wu xin xi kuo san de xing wei ling ren wu fa jie shou」、「zai zhe li gong zuo shi yi zhong chi ru」。 | korpus-besar |
| 1276 | Farida Sohrabji）說，疫情暴露美國社會的長期問題，其中包括老年歧視。 | Farida Sohrabji)shuo,yi qing bao lu mei guo she hui de zhang qi wen ti,qi zhong bao kuo lao nian qi shi。 | korpus-besar |
| 1277 | Farout（最新），如它的昵称的意思，是由卡内基科学研究所的天文学家斯科特·谢泼德、以及他在夏威夷大学和北亚利桑那大学的同事们最新发现的。 | Farout(zui xin),ru ta de ni cheng de yi si,shi you ka nei ji ke xue yan jiu suo de tian wen xue jia si ke te·xie po de、yi ji ta zai xia wei yi da xue he bei ya li sang na da xue de tong shi men zui xin fa xian de。 | korpus-besar |
| 1278 | FBI官員Omer Meisel也表示，將持續針對醫學專業人士的虛假兜售進行調查。 | FBIguan yuanOmer Meiselye biao shi,jiang chi xu zhen dui yi xue zhuan ye ren shi de xu jia dou shou jin xing diao cha。 | korpus-besar |
| 1279 | FBI调查人员撒谎认罪，此前司法部一直在寻求撤回这一案件。 | FBIdiao cha ren yuan sa huang ren zui,ci qian si fa bu yi zhi zai xun qiu che hui zhe yi an jian。 | korpus-besar |
| 1280 | FB放眼長期獲利潛力，將旗下的社群網站和訊息服務打造成讓商家和客戶進行線上對話和交易的平台。 | FBfang yan zhang qi huo li qian li,jiang qi xia de she qun wang zhan he xun xi fu wu da zao cheng rang shang jia he ke hu jin xing xian shang dui hua he jiao yi de ping tai。 | korpus-besar |
| 1281 | FB表示：「從今天開始，在巴西各地的用戶可以使用WhatsApp支付功能，隨著業務向前推展，我們期盼未來能普及到所有人。 | FBbiao shi:「cong jin tian kai shi,zai ba xi ge di de yong hu ke yi shi yongWhatsAppzhi fu gong neng,sui zhu ye wu xiang qian tui zhan,wo men qi pan wei lai neng pu ji dao suo you ren。 | korpus-besar |
| 1282 | “FCC在和网络运营商密切合作，确保这些网络的持续运行，”主席阿吉特·帕伊(Ajit Pai)在一份声明中说。 | “FCCzai he wang luo yun ying shang mi qie he zuo,que bao zhe xie wang luo de chi xu yun xing,”zhu xi a ji te·pa yi(Ajit Pai)zai yi fen sheng ming zhong shuo。 | korpus-besar |
| 1283 | FCC最後一項建議是可在其官網上fcc. | FCCzui hou yi xiang jian yi shi ke zai qi guan wang shangfcc. | korpus-besar |
| 1284 | FDA因此警告民眾謹慎使用消毒類產品，以防損害身體健康。 | FDAyin ci jing gao min zhong jin shen shi yong xiao du lei chan pin,yi fang sun hai shen ti jian kang。 | korpus-besar |
| 1285 | FDA局長哈恩（Stephen Hahn）表示，FDA的批准獲得來自FDA認真評估的多個臨床試驗的支持，稱瑞德西韋獲得批准，標誌著對抗新冠疫情的重要里程碑。 | FDAju zhang ha en(Stephen Hahn)biao shi,FDAde pi zhun huo de lai ziFDAren zhen ping gu de duo ge lin chuang shi yan de zhi chi,cheng rui de xi wei huo de pi zhun,biao zhi zhu dui kang xin guan yi qing de zhong yao li cheng bei。 | korpus-besar |
| 1286 | FDA局長哈恩(Stephen Hahn)表示：「我們非常感謝這些製造商願意配合市場需求增加產量，但在製造過程中要讓產品變難吃，避免使用者誤食，尤其是兒童，這點是非常重要的。 | FDAju zhang ha en(Stephen Hahn)biao shi:「wo men fei chang gan xie zhe xie zhi zao shang yuan yi pei he shi chang xu qiu zeng jia chan liang,dan zai zhi zao guo cheng zhong yao rang chan pin bian nan chi,bi mian shi yong zhe wu shi,you qi shi er tong,zhe dian shi fei chang zhong yao de。 | korpus-besar |
| 1287 | FDA的分析還發現，莫德納的疫苗在所有年齡、性別、族裔組群，以及有多個健康問題的試驗參與者身上均有效。 | FDAde fen xi hai fa xian,mo de na de yi miao zai suo you nian ling、xing bie、zu yi zu qun,yi ji you duo ge jian kang wen ti de shi yan can yu zhe shen shang jun you xiao。 | korpus-besar |
| 1288 | FDA表示，沒有發現會阻止授權的具體安全關注，但文件中透露的內容顯示，有人可能在接種疫苗出現嚴重副作用。 | FDAbiao shi,mei you fa xian hui zu zhi shou quan de ju ti an quan guan zhu,dan wen jian zhong tou lu de nei rong xian shi,you ren ke neng zai jie zhong yi miao chu xian yan zhong fu zuo yong。 | korpus-besar |
| 1289 | FDA设备和放射卫生主管杰弗里·舒伦告诉疾控中心，如果受到与私营实验室同样的审查，“我会让你关门。 | FDAshe bei he fang she wei sheng zhu guan jie fu li·shu lun gao su ji kong zhong xin,ru guo shou dao yu si ying shi yan shi tong yang de shen cha,“wo hui rang ni guan men。 | korpus-besar |
| 1290 | FDA還考慮了另外兩個報告：一個報告顯示該藥有輕微好處；另一個研究顯示這種藥的藥效沒有太大差別。 | FDAhai kao lv le ling wai liang ge bao gao:yi ge bao gao xian shi gai yao you qing wei hao chu;ling yi ge yan jiu xian shi zhe zhong yao de yao xiao mei you tai da cha bie。 | korpus-besar |
| 1291 | FedEx行銷長卡瑞爾（Brie Carere）受訪時表示，「快遞業在假期旺季期間將出現承載過重的情況。 | FedExxing xiao zhang ka rui er(Brie Carere)shou fang shi biao shi,「kuai di ye zai jia qi wang ji qi jian jiang chu xian cheng zai guo zhong de qing kuang。 | korpus-besar |
| 1292 | FILA FUSION，如果有心水產品想買，當然去返朗豪坊分店shopping最著數！ | FILA FUSION,ru guo you xin shui chan pin xiang mai,dang ran qu fan lang hao fang fen dianshoppingzui zhu shu! | korpus-besar |
| 1293 | Finally I am home after the quarantine life at the hotel。 | Finally I am home after the quarantine life at the hotel。 | korpus-besar |
| 1294 | Fire TV增加新的免提功能，和Echo智能揚聲器配對更為便利。 | Fire TVzeng jia xin de mian ti gong neng,heEchozhi neng yang sheng qi pei dui geng wei bian li。 | korpus-besar |
| 1295 | Fitch Ratings，穆迪和S&P Global Ratings是美国三大信用评级公司。 | Fitch Ratings,mu di heS&P Global Ratingsshi mei guo san da xin yong ping ji gong si。 | korpus-besar |
| 1296 | Flood说，“它们情不自禁地‘触摸’彼此。 | Floodshuo,“ta men qing bu zi jin di‘chu mo’bi ci。 | korpus-besar |
| 1297 | Flood说：“这些材料是全新的，所以我们不知道它们的哪些固有特性能够提供更好的功能。 | Floodshuo:“zhe xie cai liao shi quan xin de,suo yi wo men bu zhi dao ta men de na xie gu you te xing neng gou ti gong geng hao de gong neng。 | korpus-besar |
| 1298 | François Legault领导的魁北克省政府在对待非常规渠道难民申请者方面一直持比前任自由党政府要强硬的立场，并反对魁北克省多接收常规移民、上台执政后已经削减了每年接收的移民数额。 | François Legaultling dao de kui bei ke sheng zheng fu zai dui dai fei chang gui qu dao nan min shen qing zhe fang mian yi zhi chi bi qian ren zi you dang zheng fu yao qiang ying de li chang,bing fan dui kui bei ke sheng duo jie shou chang gui yi min、shang tai zhi zheng hou yi jing xue jian le mei nian jie shou de yi min shu e。 | korpus-besar |
| 1299 | FrankSysyn（PeterJacyk乌克兰研究中心主任）：克里米亚汗国是一个建立在奴隶贸易之上的国家，曾多次进攻俄国、波兰。 | FrankSysyn(PeterJacykwu ke lan yan jiu zhong xin zhu ren):ke li mi ya han guo shi yi ge jian li zai nu li mao yi zhi shang de guo jia,ceng duo ci jin gong e guo、bo lan。 | korpus-besar |
| 1300 | Fred走來房門外跟我揮手，我就忍唔住喊，佢叫我唔使擔心。 | Fredzou lai fang men wai gen wo hui shou,wo jiu ren wu zhu han,qu jiao wo wu shi dan xin。 | korpus-besar |
| 1301 | Free Now曾以MyTaxi的名稱進行運營，並已整合了包括法國Kapten、希臘Beat和羅馬尼亞Clever Taxi在內的叫車應用。 | Free Nowceng yiMyTaxide ming cheng jin xing yun ying,bing yi zheng he le bao kuo fa guoKapten、xi laBeathe luo ma ni yaClever Taxizai nei de jiao che ying yong。 | korpus-besar |
| 1302 | Gaga隨後回應被特朗普炮轟一事，笑言很高興可以免費在他腦裏留下印象。 | Gagasui hou hui ying bei te lang pu pao hong yi shi,xiao yan hen gao xing ke yi mian fei zai ta nao li liu xia yin xiang。 | korpus-besar |
| 1303 | Gap說，這些改革有助公司明年重返「獲利成長」軌道。 | Gapshuo,zhe xie gai ge you zhu gong si ming nian chong fan「huo li cheng zhang」gui dao。 | korpus-besar |
| 1304 | Gene Munster相信，傳統汽車廠商與特斯拉競爭的「船已經開走了」，只有大眾和通用汽車有一點點機會在技術前沿跟上。 | Gene Munsterxiang xin,chuan tong qi che chang shang yu te si la jing zheng de「chuan yi jing kai zou le」,zhi you da zhong he tong yong qi che you yi dian dian ji hui zai ji shu qian yan gen shang。 | korpus-besar |
| 1305 | GE中國總裁兼首席執行官向偉明表示，目前海南省穩步推進各項對外開放政策，GE將發揮技術專長和運營經驗，深入參與海南建設世界一流自貿港的進程中。 | GEzhong guo zong cai jian shou xi zhi xing guan xiang wei ming biao shi,mu qian hai nan sheng wen bu tui jin ge xiang dui wai kai fang zheng ce,GEjiang fa hui ji shu zhuan zhang he yun ying jing yan,shen ru can yu hai nan jian she shi jie yi liu zi mao gang de jin cheng zhong。 | korpus-besar |
| 1306 | Gilbert 對於庫巿Foothill和De Anza兩家社區大學感到非常自豪，Gilbert 認為這兩家不單只在加州，甚至放眼全美均可稱得上是最優良的社區學院。 | Gilbert dui yu ku fuFoothillheDe Anzaliang jia she qu da xue gan dao fei chang zi hao,Gilbert ren wei zhe liang jia bu dan zhi zai jia zhou,shen zhi fang yan quan mei jun ke cheng de shang shi zui you liang de she qu xue yuan。 | korpus-besar |
| 1307 | Gin Lee（李幸倪）全新廣東作品《幸福門》MV即將推出，這次她在四日內，除了拍《幸福門》MV外，接下來的另外兩首派台歌MV，也在同一時間完成拍攝。 | Gin Lee(li xing ni)quan xin guang dong zuo pin《xing fu men》MVji jiang tui chu,zhe ci ta zai si ri nei,chu le pai《xing fu men》MVwai,jie xia lai de ling wai liang shou pai tai geMV,ye zai tong yi shi jian wan cheng pai she。 | korpus-besar |
| 1308 | Gin Lee表示今次很多平台進行直播，希望大家聽得開心，一齊慢慢欣賞哥哥的歌曲。 | Gin Leebiao shi jin ci hen duo ping tai jin xing zhi bo,xi wang da jia ting de kai xin,yi qi man man xin shang ge ge de ge qu。 | korpus-besar |
| 1309 | Gin表示音樂會的構思與新碟呼應，新碟主題是家，探索關於家、內心秘密和回憶。 | Ginbiao shi yin le hui de gou si yu xin die hu ying,xin die zhu ti shi jia,tan suo guan yu jia、nei xin mi mi he hui yi。 | korpus-besar |
| 1310 | Giphy预计将保留自己的品牌。 | Giphyyu ji jiang bao liu zi ji de pin pai。 | korpus-besar |
| 1311 | Gland Pharma境外上市尚須取得香港聯交所以及印度相關監管部門批准，並考慮市場情況以其他因素，方可作實。 | Gland Pharmajing wai shang shi shang xu qu de xiang gang lian jiao suo yi ji yin du xiang guan jian guan bu men pi zhun,bing kao lv shi chang qing kuang yi qi ta yin su,fang ke zuo shi。 | korpus-besar |
| 1312 | 」Godwin不時在社交網大晒健身成果，透露比賽當日會騷少少肌肉，希望讓大家看到他有活力和陽光的一面。 | 」Godwinbu shi zai she jiao wang da shai jian shen cheng guo,tou lu bi sai dang ri hui sao shao shao ji rou,xi wang rang da jia kan dao ta you huo li he yang guang de yi mian。 | korpus-besar |
| 1313 | Goemans Appliances家电商店的老板Jason Goemans说，他做了这么长家电生意从来没有见过缺货这么严重的情况，现在的家电市场是谁有存库谁就是老大，而且大件家电市场的缺货问题会一直持续到明年第一季度、甚至是第二季度。 | Goemans Appliancesjia dian shang dian de lao banJason Goemansshuo,ta zuo le zhe me zhang jia dian sheng yi cong lai mei you jian guo que huo zhe me yan zhong de qing kuang,xian zai de jia dian shi chang shi shui you cun ku shui jiu shi lao da,er qie da jian jia dian shi chang de que huo wen ti hui yi zhi chi xu dao ming nian di yi ji du、shen zhi shi di er ji du。 | korpus-besar |
| 1314 | Google Arts & Culture 的收藏包括大英博物館（British Museum）、梵高博物館（Van Gogh Museum）、古根海姆博物館（Guggenheim Museum）與及數百家有關藝術、歷史與科學知識的景點。 | Google Arts & Culture de shou cang bao kuo da ying bo wu guan(British Museum)、fan gao bo wu guan(Van Gogh Museum)、gu gen hai mu bo wu guan(Guggenheim Museum)yu ji shu bai jia you guan yi shu、li shi yu ke xue zhi shi de jing dian。 | korpus-besar |
| 1315 | Google宁愿退出中国市场也不接受中国法律法规的监管，为什么tik tok不能退出美国？ | Googlening yuan tui chu zhong guo shi chang ye bu jie shou zhong guo fa lv fa gui de jian guan,wei shen metik tokbu neng tui chu mei guo? | korpus-besar |
| 1316 | Google 日前宣布会在加州普拉亚维斯塔开设一间，以求为自己的游戏串流服务提供更多原创助力。 | Google ri qian xuan bu hui zai jia zhou pu la ya wei si ta kai she yi jian,yi qiu wei zi ji de you xi chuan liu fu wu ti gong geng duo yuan chuang zhu li。 | korpus-besar |
| 1317 | Gopher表示：“这是一切开始的地方，猎人与采集者社会的共同本能减少了，不平等现象加剧了，有人在幕后主导这一切。 | Gopherbiao shi:“zhe shi yi qie kai shi de di fang,lie ren yu cai ji zhe she hui de gong tong ben neng jian shao le,bu ping deng xian xiang jia ju le,you ren zai mu hou zhu dao zhe yi qie。 | korpus-besar |
| 1318 | GOV视频认证课程的第三期开始招募学员了! | GOVshi pin ren zheng ke cheng de di san qi kai shi zhao mu xue yuan le! | korpus-besar |
| 1319 | GPS可以告訴我們所處的位置並幫助我們到達目的地，但該技術的一個核心是萬千種事物的時機：它在金融交易和股票交易、預測天氣、監控地震以及維持電網等方面，發揮著至關重要的作用。 | GPSke yi gao su wo men suo chu de wei zhi bing bang zhu wo men dao da mu di di,dan gai ji shu de yi ge he xin shi wan qian zhong shi wu de shi ji:ta zai jin rong jiao yi he gu piao jiao yi、yu ce tian qi、jian kong di zhen yi ji wei chi dian wang deng fang mian,fa hui zhu zhi guan zhong yao de zuo yong。 | korpus-besar |
| 1320 | Grace Hong的律師在量刑陳訴中將他的當事人形容為「慈愛的母親、善良守法的人」，律師表示Grace Hong只是做了一個糟糕的決定，在整個詐騙案中她並沒有獲得大家所想像的那麼多好處。 | Grace Hongde lv shi zai liang xing chen su zhong jiang ta de dang shi ren xing rong wei「ci ai de mu qin、shan liang shou fa de ren」,lv shi biao shiGrace Hongzhi shi zuo le yi ge zao gao de jue ding,zai zheng ge zha pian an zhong ta bing mei you huo de da jia suo xiang xiang de na me duo hao chu。 | korpus-besar |
| 1321 | Grace只表示：「已一半有多，不想講確切懷了幾個月，但今次陀得好穩好健康，第一胎時頭尾段比較辛苦。 | Gracezhi biao shi:「yi yi ban you duo,bu xiang jiang que qie huai le ji ge yue,dan jin ci tuo de hao wen hao jian kang,di yi tai shi tou wei duan bi jiao xin ku。 | korpus-besar |
| 1322 | Grace與經理人男友馬天樂之間早前爆出第三者，該名同公司女助手更為男方私下誕子，早前被影到手臂有傷的她，今日刻意遮掩。 | Graceyu jing li ren nan you ma tian le zhi jian zao qian bao chu di san zhe,gai ming tong gong si nv zhu shou geng wei nan fang si xia dan zi,zao qian bei ying dao shou bi you shang de ta,jin ri ke yi zhe yan。 | korpus-besar |
| 1323 | Gram系列笔记本在行业市场上可能算是小众但广受粉丝喜爱，相信今年的Gram系列依旧能够成为轻薄本市场上的明星产品。 | Gramxi lie bi ji ben zai hang ye shi chang shang ke neng suan shi xiao zhong dan guang shou fen si xi ai,xiang xin jin nian deGramxi lie yi jiu neng gou cheng wei qing bo ben shi chang shang de ming xing chan pin。 | korpus-besar |
| 1324 | Great Barrington Declaration)的建议也就不足为奇了。 | Great Barrington Declaration)de jian yi ye jiu bu zu wei qi le。 | korpus-besar |
| 1325 | Grindr發聲明說：「資料保護情況不斷變動，我們致力於維護用戶隱私則始終如一。 | Grindrfa sheng ming shuo:「zi liao bao hu qing kuang bu duan bian dong,wo men zhi li yu wei hu yong hu yin si ze shi zhong ru yi。 | korpus-besar |
| 1326 | Sulzberger)决定，不能再让贝内特担任评论版负责人，因为该版面一再出现激怒编辑部的失误。 | Sulzberger)jue ding,bu neng zai rang bei nei te dan ren ping lun ban fu ze ren,yin wei gai ban mian yi zai chu xian ji nu bian ji bu de shi wu。 | korpus-besar |
| 1327 | GTV Media發布聲明說，私募活動是在律師指導下進行，公司將配合相關調查。 | GTV Mediafa bu sheng ming shuo,si mu huo dong shi zai lv shi zhi dao xia jin xing,gong si jiang pei he xiang guan diao cha。 | korpus-besar |
| 1328 | 」Hailey Cheng表示，她在去年就向警方報案了，但是警方沒有採取任何行動。 | 」Hailey Chengbiao shi,ta zai qu nian jiu xiang jing fang bao an le,dan shi jing fang mei you cai qu ren he xing dong。 | korpus-besar |
| 1329 | Haley Willis是时报视频团队的视觉调查记者。 | Haley Willisshi shi bao shi pin tuan dui de shi jue diao cha ji zhe。 | korpus-besar |
| 1330 | Hana說：「我冇攞過金曲金獎，（是否恨攞？ | Hanashuo:「wo mao luo guo jin qu jin jiang,(shi fou hen luo? | korpus-besar |
| 1331 | HBO紀錄片《Stockton on My Mind》中士德頓市長托布斯向高中生講話的畫面。 | HBOji lu pian《Stockton on My Mind》zhong shi de dun shi zhang tuo bu si xiang gao zhong sheng jiang hua de hua mian。 | korpus-besar |
| 1332 | Helena)和摩根谷(Morgan Valley)、東灣近魔鬼山(Mount Diablo)地區、匹蒙(Piedmont)以東屋崙山和苗必達(Milpitas)以東高海拔地區。 | Helena)he mo gen gu(Morgan Valley)、dong wan jin mo gui shan(Mount Diablo)di qu、pi meng(Piedmont)yi dong wu lun shan he miao bi da(Milpitas)yi dong gao hai ba di qu。 | korpus-besar |
| 1333 | Helen Lau表示：「大多數顧客都很興奮。 | Helen Laubiao shi:「da duo shu gu ke dou hen xing fen。 | korpus-besar |
| 1334 | Helicopter parent指的是对过分介入、过度保护儿女的家长，因为类似直升机一般不停盘旋在孩子身边，而被称为“直升机父母”。 | Helicopter parentzhi de shi dui guo fen jie ru、guo du bao hu er nv de jia zhang,yin wei lei si zhi sheng ji yi ban bu ting pan xuan zai hai zi shen bian,er bei cheng wei“zhi sheng ji fu mu”。 | korpus-besar |
| 1335 | Hello大家好，侠客行系列游记又和大家见面了。 | Helloda jia hao,xia ke xing xi lie you ji you he da jia jian mian le。 | korpus-besar |
| 1336 | Hera已在網上設立眾籌賬戶，盼有心人捐款支持。 | Herayi zai wang shang she li zhong chou zhang hu,pan you xin ren juan kuan zhi chi。 | korpus-besar |
| 1337 | HKTVmall在社交網站解釋，口罩印少了字不會影響功能，公眾對此似乎暫時收貨。 | HKTVmallzai she jiao wang zhan jie shi,kou zhao yin shao le zi bu hui ying xiang gong neng,gong zhong dui ci si hu zan shi shou huo。 | korpus-besar |
| 1338 | Hoberman）專文「《不散》：在台北的最後一場電影」，介紹台灣導演蔡明亮的作品。 | Hoberman)zhuan wen「《bu san》:zai tai bei de zui hou yi chang dian ying」,jie shao tai wan dao yan cai ming liang de zuo pin。 | korpus-besar |
| 1339 | Hubert拍該劇時一度受傷入院，但因失憶未有留下陰影，不過馬明亦提醒他注意安全。 | Hubertpai gai ju shi yi du shou shang ru yuan,dan yin shi yi wei you liu xia yin ying,bu guo ma ming yi ti xing ta zhu yi an quan。 | korpus-besar |
| 1340 | HubHaus是一家由風險投資支持的初創公司，業務是近年蓬勃發展的「共同生活」住所，不過公司最近破產了，令數百名房客和屋主陷入困境，其中大部分人都在北加州三藩市灣區。 | HubHausshi yi jia you feng xian tou zi zhi chi de chu chuang gong si,ye wu shi jin nian peng bo fa zhan de「gong tong sheng huo」zhu suo,bu guo gong si zui jin po chan le,ling shu bai ming fang ke he wu zhu xian ru kun jing,qi zhong da bu fen ren dou zai bei jia zhou san fan shi wan qu。 | korpus-besar |
| 1341 | Hyperboom 同样可以连接 UE 的 app，除了定制化音色外，也可以和其他 Boom 或 Megaboom 喇叭通过「Party Up」功能组合，让声音能传到更广的范围。 | Hyperboom tong yang ke yi lian jie UE de app,chu le ding zhi hua yin se wai,ye ke yi he qi ta Boom huo Megaboom la ba tong guo「Party Up」gong neng zu he,rang sheng yin neng chuan dao geng guang de fan wei。 | korpus-besar |
| 1342 | IBM全球商業服務事業部高級副總裁兼首席運營官約翰．格蘭傑在一份聲明中表示：「IBM收購Nordcloud將強化我們的專業知識，將推動我們客戶的數字化轉型，並支持進一步採用IBM的混合雲平台。 | IBMquan qiu shang ye fu wu shi ye bu gao ji fu zong cai jian shou xi yun ying guan yue han.ge lan jie zai yi fen sheng ming zhong biao shi:「IBMshou gouNordcloudjiang qiang hua wo men de zhuan ye zhi shi,jiang tui dong wo men ke hu de shu zi hua zhuan xing,bing zhi chi jin yi bu cai yongIBMde hun he yun ping tai。 | korpus-besar |
| 1343 | ICE國際留學生簽證新規出台引眾怒，華裔留學生面臨去留兩難境地。 | ICEguo ji liu xue sheng qian zheng xin gui chu tai yin zhong nu,hua yi liu xue sheng mian lin qu liu liang nan jing di。 | korpus-besar |
| 1344 | ICE特工上星期假扮成紐約市警察局官員，在布碌崙中木區(Inwood)逮捕了一名男子。 | ICEte gong shang xing qi jia ban cheng niu yue shi jing cha ju guan yuan,zai bu lu lun zhong mu qu(Inwood)dai bu le yi ming nan zi。 | korpus-besar |
| 1345 | ICE 衛生服務部總監瑞維拉（Ada Rivera）近日在一份聲明中表示，舉報信引起當局高度重視，已經迅速進行調查，「如果這些指控被證實是真的，我會立即做出必要的改正，確保被拘留者的健康和福利被放在首位，這是我的承諾。 | ICE wei sheng fu wu bu zong jian rui wei la(Ada Rivera)jin ri zai yi fen sheng ming zhong biao shi,ju bao xin yin qi dang ju gao du zhong shi,yi jing xun su jin xing diao cha,「ru guo zhe xie zhi kong bei zheng shi shi zhen de,wo hui li ji zuo chu bi yao de gai zheng,que bao bei ju liu zhe de jian kang he fu li bei fang zai shou wei,zhe shi wo de cheng nuo。 | korpus-besar |
| 1346 | ICE非但沒有維護紐約市的安全，反而嚇壞社區。 | ICEfei dan mei you wei hu niu yue shi de an quan,fan er xia huai she qu。 | korpus-besar |
| 1347 | IES作為校評之一，連鎮邦相信即使與筆試成績脫鈎，仍會按現有機制以筆試成績調分，以維持公平性，故大專院校未必因IES是校評而有所質疑，反而看重IES對科系有否必然關係與相關能力，料學生決心報讀指定科系，仍會參與IES。 | IESzuo wei xiao ping zhi yi,lian zhen bang xiang xin ji shi yu bi shi cheng ji tuo gou,reng hui an xian you ji zhi yi bi shi cheng ji diao fen,yi wei chi gong ping xing,gu da zhuan yuan xiao wei bi yinIESshi xiao ping er you suo zhi yi,fan er kan zhongIESdui ke xi you fou bi ran guan xi yu xiang guan neng li,liao xue sheng jue xin bao du zhi ding ke xi,reng hui can yuIES。 | korpus-besar |
| 1348 | Ifeanyi Emesih是从英国来新斯科舍省Mount Saint Vincent University大学学习的国际学生，他大学毕业后选择留在新斯科舍省省会哈利法克斯市，并选择自己创业、成立了营销公司My East Coast Experience。 | Ifeanyi Emesihshi cong ying guo lai xin si ke she shengMount Saint Vincent Universityda xue xue xi de guo ji xue sheng,ta da xue bi ye hou xuan ze liu zai xin si ke she sheng sheng hui ha li fa ke si shi,bing xuan ze zi ji chuang ye、cheng li le ying xiao gong siMy East Coast Experience。 | korpus-besar |
| 1349 | IG的宁王在看到李霸的英雄后，直接是笑道。 | IGde ning wang zai kan dao li ba de ying xiong hou,zhi jie shi xiao dao。 | korpus-besar |
| 1350 | (ii) 該人戴上、佩戴或除下口罩，會對該人帶來嚴重困擾； | (ii) gai ren dai shang、pei dai huo chu xia kou zhao,hui dui gai ren dai lai yan zhong kun rao; | korpus-besar |
| 1351 | IMF預測稱，新冠肺炎將在今年第二季度在大多數國家達到高峰，並在下半年逐漸消退，商業領域的停業和其他遏制措施也將逐步取消。 | IMFyu ce cheng,xin guan fei yan jiang zai jin nian di er ji du zai da duo shu guo jia da dao gao feng,bing zai xia ban nian zhu jian xiao tui,shang ye ling yu de ting ye he qi ta e zhi cuo shi ye jiang zhu bu qu xiao。 | korpus-besar |
| 1352 | Impossible Foods在加州奥克兰的工厂。 | Impossible Foodszai jia zhou ao ke lan de gong chang。 | korpus-besar |
| 1353 | Inn指出，根據金斯伯格的家人表示，大法官生前曾對家人明確表示希望新的聯邦大法官人選在新總統選出來之後再確認，然而，「就在大法官去世三小時後，米奇（指聯邦參議院多數黨領袖米奇·麥康奈爾）已經在談論填補她大法官席位人選之事。 | Innzhi chu,gen ju jin si bo ge de jia ren biao shi,da fa guan sheng qian ceng dui jia ren ming que biao shi xi wang xin de lian bang da fa guan ren xuan zai xin zong tong xuan chu lai zhi hou zai que ren,ran er,「jiu zai da fa guan qu shi san xiao shi hou,mi qi(zhi lian bang can yi yuan duo shu dang ling xiu mi qi·mai kang nai er)yi jing zai tan lun tian bu ta da fa guan xi wei ren xuan zhi shi。 | korpus-besar |
| 1354 | Inrix分析師里德說，現時紐約市內大多數道路正處於幾乎完全無擁擠的情況，但稱目前已達「最佳化」，預料不會再有改善空間。 | Inrixfen xi shi li de shuo,xian shi niu yue shi nei da duo shu dao lu zheng chu yu ji hu wan quan wu yong ji de qing kuang,dan cheng mu qian yi da「zui jia hua」,yu liao bu hui zai you gai shan kong jian。 | korpus-besar |
| 1355 | INRIX研究人員指出，死亡率上升是因為駕駛者在空曠馬路上更傾向開快車。 | INRIXyan jiu ren yuan zhi chu,si wang lv shang sheng shi yin wei jia shi zhe zai kong kuang ma lu shang geng qing xiang kai kuai che。 | korpus-besar |
| 1356 | Instagram在一份聲明中說：「這些新警告讓人們緩一下反思自己，並說明他們繼續這麼做可能帶來的後果。 | Instagramzai yi fen sheng ming zhong shuo:「zhe xie xin jing gao rang ren men huan yi xia fan si zi ji,bing shuo ming ta men ji xu zhe me zuo ke neng dai lai de hou guo。 | korpus-besar |
| 1357 | Instagram迅速推出Reels来替代抖音TikTok（Instagram Reels） | Instagramxun su tui chuReelslai ti dai dou yinTikTok(Instagram Reels) | korpus-besar |
| 1358 | Irina意識事態嚴重，不能就此罷休，決定把偷拍片段曝光，引起大眾關注。 | Irinayi shi shi tai yan zhong,bu neng jiu ci ba xiu,jue ding ba tou pai pian duan bao guang,yin qi da zhong guan zhu。 | korpus-besar |
| 1359 | Ivory表示，「從上海落地後，除了等的時間有點久，但工作人員指示很明確，工作也很熟練。 | Ivorybiao shi,「cong shang hai luo di hou,chu le deng de shi jian you dian jiu,dan gong zuo ren yuan zhi shi hen ming que,gong zuo ye hen shu lian。 | korpus-besar |
| 1360 | Ivy表示，最希望為動物尋家，若未能成功都不會放棄牠們，會照顧終老。 | Ivybiao shi,zui xi wang wei dong wu xun jia,ruo wei neng cheng gong dou bu hui fang qi ta men,hui zhao gu zhong lao。 | korpus-besar |
| 1361 | 」Jace見證老友拍片過程：「最難忘佢嗰時好有壓力，好忙，因為好專注工作個人都瘦咗，冇平時咁開朗，所以我一直唔敢打擾佢。 | 」Jacejian zheng lao you pai pian guo cheng:「zui nan wang qu ge shi hao you ya li,hao mang,yin wei hao zhuan zhu gong zuo ge ren dou shou zuo,mao ping shi gan kai lang,suo yi wo yi zhi wu gan da rao qu。 | korpus-besar |
| 1362 | Jaishankar）作代為出席得知。 | Jaishankar)zuo dai wei chu xi de zhi。 | korpus-besar |
| 1363 | Jason Farago是《纽约时报》艺术评论家。 | Jason Faragoshi《niu yue shi bao》yi shu ping lun jia。 | korpus-besar |
| 1364 | Jason戲言自己沒資格成為太太身上的紋身，Leanne打算將女兒的名字紋在前臂。 | Jasonxi yan zi ji mei zi ge cheng wei tai tai shen shang de wen shen,Leanneda suan jiang nv er de ming zi wen zai qian bi。 | korpus-besar |
| 1365 | Javier Hernandez和Claire Fu对本文有报道和研究贡献。 | Javier HernandezheClaire Fudui ben wen you bao dao he yan jiu gong xian。 | korpus-besar |
| 1366 | Jeana在社交網分享在拍攝現場跟陳導一起食雪條的照片悼念，留言：「今天收到了一個很悲痛的消息，最敬仰的陳木勝導演不幸離世，去年有幸參與了《怒火》能與導演有一片之緣，相處了數月時間，感受到他的敬業和實力。 | Jeanazai she jiao wang fen xiang zai pai she xian chang gen chen dao yi qi shi xue tiao de zhao pian dao nian,liu yan:「jin tian shou dao le yi ge hen bei tong de xiao xi,zui jing yang de chen mu sheng dao yan bu xing li shi,qu nian you xing can yu le《nu huo》neng yu dao yan you yi pian zhi yuan,xiang chu le shu yue shi jian,gan shou dao ta de jing ye he shi li。 | korpus-besar |
| 1367 | Jeremy Ma表示，就在被捕幾日前，王曾在Facebook上發帖表示他可以幫助保護店鋪免受砸搶，可並沒有得到太多的回應，因此Jeremy Ma分析他可能有一些沮喪。 | Jeremy Mabiao shi,jiu zai bei bu ji ri qian,wang ceng zaiFacebookshang fa tie biao shi ta ke yi bang zhu bao hu dian pu mian shou za qiang,ke bing mei you de dao tai duo de hui ying,yin ciJeremy Mafen xi ta ke neng you yi xie ju sang。 | korpus-besar |
| 1368 | Jeremy專誠與另一隊友呂爵安（Edan）到巴士站「打卡」，更在IG發文。 | Jeremyzhuan cheng yu ling yi dui you lv jue an(Edan)dao ba shi zhan「da ka」,geng zaiIGfa wen。 | korpus-besar |
| 1369 | Jim Tankersley主要关注经济和税收政策。 | Jim Tankersleyzhu yao guan zhu jing ji he shui shou zheng ce。 | korpus-besar |
| 1370 | Maxx都發生扒竊案，受害者沒有看顧好隨身物品，竊賊趁機下手。 | Maxxdou fa sheng ba qie an,shou hai zhe mei you kan gu hao sui shen wu pin,qie zei chen ji xia shou。 | korpus-besar |
| 1371 | Joan Roch 也是位摄影爱好者，他说，跑步能让你看到开车和乘地铁看不到的绝美景色。 | Joan Roch ye shi wei she ying ai hao zhe,ta shuo,pao bu neng rang ni kan dao kai che he cheng di tie kan bu dao de jue mei jing se。 | korpus-besar |
| 1372 | Jobina Patino讓她的孩子接受遠程輔導課程，對該計劃讚譽有加，認為一對一的針對性指導幫助孩子建立信心。 | Jobina Patinorang ta de hai zi jie shou yuan cheng fu dao ke cheng,dui gai ji hua zan yu you jia,ren wei yi dui yi de zhen dui xing zhi dao bang zhu hai zi jian li xin xin。 | korpus-besar |
| 1373 | Jocy 初來港時，在煮食上沒有太多經驗，媽媽教她煮洋葱豬扒時，講解醃法和刀背大力捶可令肉質變得鬆身。 | Jocy chu lai gang shi,zai zhu shi shang mei you tai duo jing yan,ma ma jiao ta zhu yang cong zhu ba shi,jiang jie yan fa he dao bei da li chui ke ling rou zhi bian de song shen。 | korpus-besar |
| 1374 | John Baptist Church為社區居民舉辦免費流感疫苗不下車（Drive-through）接種服務。 | John Baptist Churchwei she qu ju min ju ban mian fei liu gan yi miao bu xia che(Drive-through)jie zhong fu wu。 | korpus-besar |
| 1375 | John Bolton指出，美国司法部的推迟起诉协议一般只针对公司而不用于个人案例，华尔街日报的文章来源可能是代表孟晚舟的人向美国司法部提出的建议方案。 | John Boltonzhi chu,mei guo si fa bu de tui chi qi su xie yi yi ban zhi zhen dui gong si er bu yong yu ge ren an li,hua er jie ri bao de wen zhang lai yuan ke neng shi dai biao meng wan zhou de ren xiang mei guo si fa bu ti chu de jian yi fang an。 | korpus-besar |
| 1376 | John Bolton说，目前孟晚舟事件的发展既不像是谈判、也不像是在走向解决方案，现有的信息并没有显示在近期会由什么重大的进展会发生。 | John Boltonshuo,mu qian meng wan zhou shi jian de fa zhan ji bu xiang shi tan pan、ye bu xiang shi zai zou xiang jie jue fang an,xian you de xin xi bing mei you xian shi zai jin qi hui you shen me zhong da de jin zhan hui fa sheng。 | korpus-besar |
| 1377 | John’s University)法學院畢業，曾效力於州眾議員辦公室。 | John’s University)fa xue yuan bi ye,ceng xiao li yu zhou zhong yi yuan ban gong shi。 | korpus-besar |
| 1378 | Joseph最欣慰的，是兩位同學仍十分留意和關心香港的公共政策和經濟發展，特別對香港在創新科技的未來發展、香港作為國際金融中心的長遠定位，以及中美摩擦對香港的影響，都把握機會與Joseph討論，反映兩位同學有廣闊及長遠的視野。 | Josephzui xin wei de,shi liang wei tong xue reng shi fen liu yi he guan xin xiang gang de gong gong zheng ce he jing ji fa zhan,te bie dui xiang gang zai chuang xin ke ji de wei lai fa zhan、xiang gang zuo wei guo ji jin rong zhong xin de zhang yuan ding wei,yi ji zhong mei mo ca dui xiang gang de ying xiang,dou ba wo ji hui yuJosephtao lun,fan ying liang wei tong xue you guang kuo ji zhang yuan de shi ye。 | korpus-besar |
| 1379 | Joseph相信，兩位同學繼續裝備及提升自己，未來必可在事業上幹出一番成績，貢獻香港社會。 | Josephxiang xin,liang wei tong xue ji xu zhuang bei ji ti sheng zi ji,wei lai bi ke zai shi ye shang gan chu yi fan cheng ji,gong xian xiang gang she hui。 | korpus-besar |
| 1380 | Joy Capital與潛在買方有意於未來數周內落實並訂立正式買賣協議。 | Joy Capitalyu qian zai mai fang you yi yu wei lai shu zhou nei luo shi bing ding li zheng shi mai mai xie yi。 | korpus-besar |
| 1381 | Judy White拒绝了房东的性索求，房东的这种性骚扰行为让Judy White不胜其烦。 | Judy Whiteju jue le fang dong de xing suo qiu,fang dong de zhe zhong xing sao rao xing wei rangJudy Whitebu sheng qi fan。 | korpus-besar |
| 1382 | JuJu得到「武打影星傑出表現獎」後坦言有美劇及兩部片約喺手，但未知幾時可以復工：「有獎對我係有幫助嘅，但冇話要加價，價錢唔係大問題，最想主演嘅功夫片成為代表作，得到認同經已好開心。 | JuJude dao「wu da ying xing jie chu biao xian jiang」hou tan yan you mei ju ji liang bu pian yue xi shou,dan wei zhi ji shi ke yi fu gong:「you jiang dui wo xi you bang zhu kai,dan mao hua yao jia jia,jia qian wu xi da wen ti,zui xiang zhu yan kai gong fu pian cheng wei dai biao zuo,de dao ren tong jing yi hao kai xin。 | korpus-besar |
| 1383 | 」JuJu未來最想同偶像發哥(周潤發)合作，「佢喺電影《卧虎藏龍》都有少少動作戲，我好欣賞佢，或者有機會嘅話，由我嚟保護呢位『賭神』！ | 」JuJuwei lai zui xiang tong ou xiang fa ge(zhou run fa)he zuo,「qu xi dian ying《wo hu cang long》dou you shao shao dong zuo xi,wo hao xin shang qu,huo zhe you ji hui kai hua,you wo li bao hu ne wei『du shen』! | korpus-besar |
| 1384 | Julian E. | Julian E. | korpus-besar |
| 1385 | Barnes是《纽约时报》驻华盛顿的国家安全记者，报道情报机构的新闻。 | Barnesshi《niu yue shi bao》zhu hua sheng dun de guo jia an quan ji zhe,bao dao qing bao ji gou de xin wen。 | korpus-besar |
| 1386 | Barnes是《纽约时报》驻华盛顿的国家安全记者，负责报道情报机构的新闻。 | Barnesshi《niu yue shi bao》zhu hua sheng dun de guo jia an quan ji zhe,fu ze bao dao qing bao ji gou de xin wen。 | korpus-besar |
| 1387 | JW直言：「之前的公司藝人都不多人，首次加入大家庭，但沒想太多，覺得專心工作做好自己便可，（有指可趁機取代正養胎中的吳若希位置？ | JWzhi yan:「zhi qian de gong si yi ren dou bu duo ren,shou ci jia ru da jia ting,dan mei xiang tai duo,jue de zhuan xin gong zuo zuo hao zi ji bian ke,(you zhi ke chen ji qu dai zheng yang tai zhong de wu ruo xi wei zhi? | korpus-besar |
| 1388 | J 提案將幫助支付教育工作者應得的報酬。 | J ti an jiang bang zhu zhi fu jiao yu gong zuo zhe ying de de bao chou。 | korpus-besar |
| 1389 | 但比起這兩項個人榮譽，拉馬爾．傑克遜的團隊榮耀更彰顯不易和偉大。 | dan bi qi zhe liang xiang ge ren rong yu,la ma er.jie ke xun de tuan dui rong yao geng zhang xian bu yi he wei da。 | korpus-besar |
| 1390 | Karen Zraick是突发新闻及综合报道记者。 | Karen Zraickshi tu fa xin wen ji zong he bao dao ji zhe。 | korpus-besar |
| 1391 | Karina Gould说她相信世界卫生组织向国际社会及时、准确地提供了其能够获得的有关新冠病毒肺炎疫情的数据和信息，世界卫生组织要依靠其成员国提供疫情信息，而各成员国统计疫情数字的标准各有不同。 | Karina Gouldshuo ta xiang xin shi jie wei sheng zu zhi xiang guo ji she hui ji shi、zhun que di ti gong le qi neng gou huo de de you guan xin guan bing du fei yan yi qing de shu ju he xin xi,shi jie wei sheng zu zhi yao yi kao qi cheng yuan guo ti gong yi qing xin xi,er ge cheng yuan guo tong ji yi qing shu zi de biao zhun ge you bu tong。 | korpus-besar |
| 1392 | Kathleen Kingsbury是时报社论版执行主编。 | Kathleen Kingsburyshi shi bao she lun ban zhi xing zhu bian。 | korpus-besar |
| 1393 | Katy Perry就戴上寫有「I Voted」（已投票）的牌，並走在路邊及入便利店呼籲選民投票，Katy之前曾發聲支持拜登挑選賀錦麗做副手。 | Katy Perryjiu dai shang xie you「I Voted」(yi tou piao)de pai,bing zou zai lu bian ji ru bian li dian hu yu xuan min tou piao,Katyzhi qian ceng fa sheng zhi chi bai deng tiao xuan he jin li zuo fu shou。 | korpus-besar |
| 1394 | KCAL-TV的報道指出，抗議事件當下，疑似還有煙霧彈以及煙火被點燃。 | KCAL-TVde bao dao zhi chu,kang yi shi jian dang xia,yi si hai you yan wu dan yi ji yan huo bei dian ran。 | korpus-besar |
| 1395 | Keith Bradsher自北京、 Steven Lee Myers自首尔报道。 | Keith Bradsherzi bei jing、 Steven Lee Myerszi shou er bao dao。 | korpus-besar |
| 1396 | Keith Bradsher自北京对本文有报道贡献。 | Keith Bradsherzi bei jing dui ben wen you bao dao gong xian。 | korpus-besar |
| 1397 | Kelly聽聞，保良局一年一度的大型慈善籌款活動《星光熠熠耀保良》都險被擱置，最後如期於三月十四日晚舉行。 | Kellyting wen,bao liang ju yi nian yi du de da xing ci shan chou kuan huo dong《xing guang yi yi yao bao liang》dou xian bei ge zhi,zui hou ru qi yu san yue shi si ri wan ju xing。 | korpus-besar |
| 1398 | Kendal Gemmiti 一家和一位朋友的一家人，一起在 Sandbanks 公园进行户外活动，还准备参观这里的葡萄园。 | Kendal Gemmiti yi jia he yi wei peng you de yi jia ren,yi qi zai Sandbanks gong yuan jin xing hu wai huo dong,hai zhun bei can guan zhe li de pu tao yuan。 | korpus-besar |
| 1399 | Kenneth Chang对报道亦有贡献。 | Kenneth Changdui bao dao yi you gong xian。 | korpus-besar |
| 1400 | Kenny直言一向演出的角色都比較乖，或是白馬王子型，但今次就飾演一個變態角色，事前都花了一段時間去摸索，幸好導演和溫碧霞在現場時很用心幫他，最後順利完成，事後看試片覺得很有張力，效果很好，問到在戲院看自己演出的情慾戲有沒有覺得尷尬？ | Kennyzhi yan yi xiang yan chu de jue se dou bi jiao guai,huo shi bai ma wang zi xing,dan jin ci jiu shi yan yi ge bian tai jue se,shi qian dou hua le yi duan shi jian qu mo suo,xing hao dao yan he wen bi xia zai xian chang shi hen yong xin bang ta,zui hou shun li wan cheng,shi hou kan shi pian jue de hen you zhang li,xiao guo hen hao,wen dao zai xi yuan kan zi ji yan chu de qing yu xi you mei you jue de gan ga? | korpus-besar |
| 1401 | 」 Kia汽車美國公司市場營銷總監 Russell Wager表示，「當前許多汽車製造商都給汽車搭載了相同或相似的功能，而「The Features Film」則是一種獨特、有趣且賞心悅目的方式，使Kia脫穎而出，通過優質創意來吸引消費者。 | 」 Kiaqi che mei guo gong si shi chang ying xiao zong jian Russell Wagerbiao shi,「dang qian xu duo qi che zhi zao shang dou gei qi che da zai le xiang tong huo xiang si de gong neng,er「The Features Film」ze shi yi zhong du te、you qu qie shang xin yue mu di fang shi,shiKiatuo ying er chu,tong guo you zhi chuang yi lai xi yin xiao fei zhe。 | korpus-besar |
| 1402 | 」KID也幫口：「小鬼跟楊丞琳很公開講這件事。 | 」KIDye bang kou:「xiao gui gen yang cheng lin hen gong kai jiang zhe jian shi。 | korpus-besar |
| 1403 | Kirsten Hillman说，她在与美国特朗普政府高级官员和美国国会众参两院议员的会晤中，不但每一次都谈及两位加拿大公民Michael Spavor和Michael Kovrig被中国司法机关监禁的问题，而且每次都得到美国方面的坚定支持；她相信下一届美国政府也会同样地积极帮助两位加拿大公民获得释放。 | Kirsten Hillmanshuo,ta zai yu mei guo te lang pu zheng fu gao ji guan yuan he mei guo guo hui zhong can liang yuan yi yuan de hui wu zhong,bu dan mei yi ci dou tan ji liang wei jia na da gong minMichael SpavorheMichael Kovrigbei zhong guo si fa ji guan jian jin de wen ti,er qie mei ci dou de dao mei guo fang mian de jian ding zhi chi;ta xiang xin xia yi jie mei guo zheng fu ye hui tong yang di ji ji bang zhu liang wei jia na da gong min huo de shi fang。 | korpus-besar |
| 1404 | KIS笑說：「因為我一直有好多天馬行空構思，佢哋聽完覺得好啱用，好欣賞我嘅勇氣同創意，就邀請我做導演。 | KISxiao shuo:「yin wei wo yi zhi you hao duo tian ma xing kong gou si,qu die ting wan jue de hao yan yong,hao xin shang wo kai yong qi tong chuang yi,jiu yao qing wo zuo dao yan。 | korpus-besar |
| 1405 | Cheng指出，公共卫生领域的一个基本原则是预防为主，要想方设法避免在污染源前暴露、避免病毒上身；在超市、地铁、公交车等人多的地方戴口罩就是一个很好的防疫措施。 | Chengzhi chu,gong gong wei sheng ling yu de yi ge ji ben yuan ze shi yu fang wei zhu,yao xiang fang she fa bi mian zai wu ran yuan qian bao lu、bi mian bing du shang shen;zai chao shi、di tie、gong jiao che deng ren duo de di fang dai kou zhao jiu shi yi ge hen hao de fang yi cuo shi。 | korpus-besar |
| 1406 | K Kwong引述中國一個案例，曾有人在密封環境中，使用防水噴霧噴大量衣服鞋襪，結果肺部吸入噴霧，最終導致纖維化。 | K Kwongyin shu zhong guo yi ge an li,ceng you ren zai mi feng huan jing zhong,shi yong fang shui pen wu pen da liang yi fu xie wa,jie guo fei bu xi ru pen wu,zui zhong dao zhi xian wei hua。 | korpus-besar |
| 1407 | Rowling）上周三發表長文，自爆她是家暴的倖存者，從她與葡萄牙籍電視記者前夫阿蘭特斯的「暴力婚姻」中逃脫。 | Rowling)shang zhou san fa biao zhang wen,zi bao ta shi jia bao de xing cun zhe,cong ta yu pu tao ya ji dian shi ji zhe qian fu a lan te si de「bao li hun yin」zhong tao tuo。 | korpus-besar |
| 1408 | Simmons、Cherry Jone 等。 | Simmons、Cherry Jone deng。 | korpus-besar |
| 1409 | 《Defending Jacob》由 Paramount Television Studios 與 Anonymous Content 聯合製作，Mark Bomback 擔任編劇、執行監製及節目統籌。 | 《Defending Jacob》you Paramount Television Studios yu Anonymous Content lian he zhi zuo,Mark Bomback dan ren bian ju、zhi xing jian zhi ji jie mu tong chou。 | korpus-besar |
| 1410 | KTLA的報道則指出，最近在南加大（USC）爆發的疫情經調查，與該校的三個兄弟會有關。 | KTLAde bao dao ze zhi chu,zui jin zai nan jia da(USC)bao fa de yi qing jing diao cha,yu gai xiao de san ge xiong di hui you guan。 | korpus-besar |
| 1411 | KTVU新聞報道，該公司將所有美味佳餚包裝成一份外帶餐點，內有感恩節必備的火雞、肉汁、薯蓉和火雞餡料。 | KTVUxin wen bao dao,gai gong si jiang suo you mei wei jia yao bao zhuang cheng yi fen wai dai can dian,nei you gan en jie bi bei de huo ji、rou zhi、shu rong he huo ji xian liao。 | korpus-besar |
| 1412 | K粉主要成分是氯胺酮，使人产生幻觉。 | Kfen zhu yao cheng fen shi lv an tong,shi ren chan sheng huan jue。 | korpus-besar |
| 1413 | K粉混在饮料里没有颜色，有点苦味。 | Kfen hun zai yin liao li mei you yan se,you dian ku wei。 | korpus-besar |
| 1414 | 邁特卡夫各完成一次達陣接球，讓最終比分看起來相對沒有那麼不堪。 | mai te ka fu ge wan cheng yi ci da zhen jie qiu,rang zui zhong bi fen kan qi lai xiang dui mei you na me bu kan。 | korpus-besar |
| 1415 | LABA董事會主席Sharon Amezcua 當天表示，“雖然是疫情當前，但是LABA藝術展的籌備活動絲毫未受影響。 | LABAdong shi hui zhu xiSharon Amezcua dang tian biao shi,“sui ran shi yi qing dang qian,dan shiLABAyi shu zhan de chou bei huo dong si hao wei shou ying xiang。 | korpus-besar |
| 1416 | Larry Diamond是胡佛研究所(Hoover Institution)和斯坦福大学(Stanford University) Freeman Spogli国际问题研究所(Freeman Spogli Institute for International Studies)的高级研究员。 | Larry Diamondshi hu fu yan jiu suo(Hoover Institution)he si tan fu da xue(Stanford University) Freeman Spogliguo ji wen ti yan jiu suo(Freeman Spogli Institute for International Studies)de gao ji yan jiu yuan。 | korpus-besar |
| 1417 | LAX執行長厄爾巴奇說：「流程簡化將讓訪客留下好的第一印象，同時令他們感到安心，發揮巨大作用，居民也認為機場比以往其他時候都更加強大。 | LAXzhi xing zhang e er ba qi shuo:「liu cheng jian hua jiang rang fang ke liu xia hao de di yi yin xiang,tong shi ling ta men gan dao an xin,fa hui ju da zuo yong,ju min ye ren wei ji chang bi yi wang qi ta shi hou dou geng jia qiang da。 | korpus-besar |
| 1418 | LAX此次安裝的自動販賣機提供了口罩、洗手液、數字溫度計、手機消毒燈等等產品。 | LAXci ci an zhuang de zi dong fan mai ji ti gong le kou zhao、xi shou ye、shu zi wen du ji、shou ji xiao du deng deng deng chan pin。 | korpus-besar |
| 1419 | 」Leach將擔任合併後公司的執行副總兼美國業務總裁。 | 」Leachjiang dan ren he bing hou gong si de zhi xing fu zong jian mei guo ye wu zong cai。 | korpus-besar |
| 1420 | Le Conseil du patronat du Québec 的主席 Karl Blackburn 说，自从疫情爆发以来，事实证明，远程办公在技术上是可行的，人们能够在家里完成全职工作，但是，并不是每个人都能在家里全职工作，有的是因为家里有孩子，太吵，还有的是因为家里房子太小、空间不够等等。 | Le Conseil du patronat du Québec de zhu xi Karl Blackburn shuo,zi cong yi qing bao fa yi lai,shi shi zheng ming,yuan cheng ban gong zai ji shu shang shi ke xing de,ren men neng gou zai jia li wan cheng quan zhi gong zuo,dan shi,bing bu shi mei ge ren dou neng zai jia li quan zhi gong zuo,you de shi yin wei jia li you hai zi,tai chao,hai you de shi yin wei jia li fang zi tai xiao、kong jian bu gou deng deng。 | korpus-besar |
| 1421 | Lee專利提取技術而得的靈芝萃取粉，富含全靈芝實體及高濃縮純粹提取精華，其活性成份靈芝酸、多醣體得以完整保存及發揮作用，既可全方位的提升免疫，又能幫您與新冠病毒和平共存，是補益五臟之氣、扶正固本的保健珍品。 | Leezhuan li ti qu ji shu er de de ling zhi cui qu fen,fu han quan ling zhi shi ti ji gao nong suo chun cui ti qu jing hua,qi huo xing cheng fen ling zhi suan、duo tang ti de yi wan zheng bao cun ji fa hui zuo yong,ji ke quan fang wei de ti sheng mian yi,you neng bang nin yu xin guan bing du he ping gong cun,shi bu yi wu zang zhi qi、fu zheng gu ben de bao jian zhen pin。 | korpus-besar |
| 1422 | Lesley說：「原本希望在夏天進行，但以目前情況並不太樂觀，應該要再遲一點了。 | Lesleyshuo:「yuan ben xi wang zai xia tian jin xing,dan yi mu qian qing kuang bing bu tai le guan,ying gai yao zai chi yi dian le。 | korpus-besar |
| 1423 | LINE的目標是擴充娛樂類數字內容，松竹則希望運用LINE的數位技術，雙方的想法一致。 | LINEde mu biao shi kuo chong yu le lei shu zi nei rong,song zhu ze xi wang yun yongLINEde shu wei ji shu,shuang fang de xiang fa yi zhi。 | korpus-besar |
| 1424 | LINE與松竹合作的目的是擴充在線內容，增加直播觀眾。 | LINEyu song zhu he zuo de mu di shi kuo chong zai xian nei rong,zeng jia zhi bo guan zhong。 | korpus-besar |
| 1425 | Lisa Hy還介紹說，為更好讓該項基金援助深入社區居民，波士頓華埠主街積極與波士頓市政府聯系，最終在唐人街首次實施了Boston Resiliency Fund基金援助活動。 | Lisa Hyhai jie shao shuo,wei geng hao rang gai xiang ji jin yuan zhu shen ru she qu ju min,bo shi dun hua bu zhu jie ji ji yu bo shi dun shi zheng fu lian xi,zui zhong zai tang ren jie shou ci shi shi leBoston Resiliency Fundji jin yuan zhu huo dong。 | korpus-besar |
| 1426 | Livia Albeck-Ripka、Isabella Kwai对本文有报道贡献。 | Livia Albeck-Ripka、Isabella Kwaidui ben wen you bao dao gong xian。 | korpus-besar |
| 1427 | Logan表示，洛杉磯是一個多元化選區，選民必須意識到自己應該參與並主動申請對自己有利的母語選票。 | Loganbiao shi,luo shan ji shi yi ge duo yuan hua xuan qu,xuan min bi xu yi shi dao zi ji ying gai can yu bing zhu dong shen qing dui zi ji you li de mu yu xuan piao。 | korpus-besar |
| 1428 | Lot, Stock and Barrel 曾與各品牌合作，包括Levi’s、Madewell、Asos、Nordstrom 以及 Barneys。 | Lot, Stock and Barrel ceng yu ge pin pai he zuo,bao kuoLevi’s、Madewell、Asos、Nordstrom yi ji Barneys。 | korpus-besar |
| 1429 | Lucira Health公司目前已經在準備上市。 | Lucira Healthgong si mu qian yi jing zai zhun bei shang shi。 | korpus-besar |
| 1430 | Luke’s Hospital）接受救治。 | Luke’s Hospital)jie shou jiu zhi。 | korpus-besar |
| 1431 | 兴斯（Donald L. | xing si(Donald L. | korpus-besar |
| 1432 | Hings）和阿弗莱德J. | Hings)he a fu lai deJ. | korpus-besar |
| 1433 | 格罗斯（Alfred J. | ge luo si(Alfred J. | korpus-besar |
| 1434 | Gross）发明。 | Gross)fa ming。 | korpus-besar |
| 1435 | Mac和Apple TV年度最佳遊戲都是未必為玩家所熟悉的遊戲。 | MacheApple TVnian du zui jia you xi dou shi wei bi wei wan jia suo shu xi de you xi。 | korpus-besar |
| 1436 | Mac表示，事實上，這場名字為「我們不會全部被『燒死』」的反歧視亞裔活動靈感來源於「黑人命也是命」（BLM），計劃在全美興起這場遊行。 | Macbiao shi,shi shi shang,zhe chang ming zi wei「wo men bu hui quan bu bei『shao si』」de fan qi shi ya yi huo dong ling gan lai yuan yu「hei ren ming ye shi ming」(BLM),ji hua zai quan mei xing qi zhe chang you xing。 | korpus-besar |
| 1437 | Mallette多次向工作要求合理解釋，但都沒有成功，最終他找到老闆並詢問是否自己是因為性取向問題丟了工作，他的老闆卻「立刻道歉」。 | Malletteduo ci xiang gong zuo yao qiu he li jie shi,dan dou mei you cheng gong,zui zhong ta zhao dao lao ban bing xun wen shi fou zi ji shi yin wei xing qu xiang wen ti diu le gong zuo,ta de lao ban que「li ke dao qian」。 | korpus-besar |
| 1438 | 」Mandy又指相信秀惠修身不難，即使陀B依然纖瘦，一點都看不出來，山聰笑言有看秀惠在月初拍下手語宣傳片段，笑言是「毫無動靜」，他又指太太陀得很好，也沒有很明顯的變化。 | 」Mandyyou zhi xiang xin xiu hui xiu shen bu nan,ji shi tuoByi ran xian shou,yi dian dou kan bu chu lai,shan cong xiao yan you kan xiu hui zai yue chu pai xia shou yu xuan chuan pian duan,xiao yan shi「hao wu dong jing」,ta you zhi tai tai tuo de hen hao,ye mei you hen ming xian de bian hua。 | korpus-besar |
| 1439 | Marie稱本已打算開始復工，但疫情影響下，很多工作都要停下來，因為現時仍未能到北京、上海或深圳。 | Mariecheng ben yi da suan kai shi fu gong,dan yi qing ying xiang xia,hen duo gong zuo dou yao ting xia lai,yin wei xian shi reng wei neng dao bei jing、shang hai huo shen zhen。 | korpus-besar |
| 1440 | Marie表示兒子派發愛心包給市民時很開心，但他也有問，為甚麼他們會住在街上? | Mariebiao shi er zi pai fa ai xin bao gei shi min shi hen kai xin,dan ta ye you wen,wei shen me ta men hui zhu zai jie shang? | korpus-besar |
| 1441 | Mario Diaz-Balart在一份声明中说，他于上周六开始出现症状，此后一直在华盛顿的公寓自我隔离。 | Mario Diaz-Balartzai yi fen sheng ming zhong shuo,ta yu shang zhou liu kai shi chu xian zheng zhuang,ci hou yi zhi zai hua sheng dun de gong yu zi wo ge li。 | korpus-besar |
| 1442 | Mark Farrant指出，刑事案件的积压不但会影响加拿大司法系统对刑事案件的审理、还会严重影响民事案件的审理，因为不论是刑事案件还是民事案件都在使用同样的法庭资源。 | Mark Farrantzhi chu,xing shi an jian de ji ya bu dan hui ying xiang jia na da si fa xi tong dui xing shi an jian de shen li、hai hui yan zhong ying xiang min shi an jian de shen li,yin wei bu lun shi xing shi an jian hai shi min shi an jian dou zai shi yong tong yang de fa ting zi yuan。 | korpus-besar |
| 1443 | Mark Fonte說：「小企業正遭受痛苦，且現在是時候消除這種痛苦並提起訴訟的時候了。 | Mark Fonteshuo:「xiao qi ye zheng zao shou tong ku,qie xian zai shi shi hou xiao chu zhe zhong tong ku bing ti qi su song de shi hou le。 | korpus-besar |
| 1444 | Mark McCarthy在加拿大纽芬兰省省会城市圣约翰斯市经营一家旅游公司，主要在夏季旅游旺季运营，游客以加拿大人为主。 | Mark McCarthyzai jia na da niu fen lan sheng sheng hui cheng shi sheng yue han si shi jing ying yi jia lv you gong si,zhu yao zai xia ji lv you wang ji yun ying,you ke yi jia na da ren wei zhu。 | korpus-besar |
| 1445 | Marlise Simons对本文有报道贡献。 | Marlise Simonsdui ben wen you bao dao gong xian。 | korpus-besar |
| 1446 | Maron稱這種病毒為「以前不知道的潛在疾病」，當他明確指出並不是新冠肺炎，他表示儘管醫生拼命搶救，最終還是沒能救回謝爾頓。 | Maroncheng zhe zhong bing du wei「yi qian bu zhi dao de qian zai ji bing」,dang ta ming que zhi chu bing bu shi xin guan fei yan,ta biao shi jin guan yi sheng pin ming qiang jiu,zui zhong hai shi mei neng jiu hui xie er dun。 | korpus-besar |
| 1447 | Marvel劇集《WandaVision》（溫黛與幻視）預計今年底上映，然而近日有外媒透露，萬達集團（Wanda Group）或向美國政府提告迪士尼侵犯其商標版權。 | Marvelju ji《WandaVision》(wen dai yu huan shi)yu ji jin nian di shang ying,ran er jin ri you wai mei tou lu,wan da ji tuan(Wanda Group)huo xiang mei guo zheng fu ti gao di shi ni qin fan qi shang biao ban quan。 | korpus-besar |
| 1448 | Mask Maker口罩現時於發售，成人及兒童口罩都有貨，同時仲有眼罩、面罩、手套等防疫用品任你揀！ | Mask Makerkou zhao xian shi yu fa shou,cheng ren ji er tong kou zhao dou you huo,tong shi zhong you yan zhao、mian zhao、shou tao deng fang yi yong pin ren ni jian! | korpus-besar |
| 1449 | Mask X一次性三層過濾防護幼童口罩規格： | Mask Xyi ci xing san ceng guo lv fang hu you tong kou zhao gui ge: | korpus-besar |
| 1450 | Mask X強調毋須鬥快，中籤者只需在指定時段內，到網站選購即可，首輪未能中籤的會員將自動撥入下輪抽籤，不需要重新登記。 | Mask Xqiang diao wu xu dou kuai,zhong qian zhe zhi xu zai zhi ding shi duan nei,dao wang zhan xuan gou ji ke,shou lun wei neng zhong qian de hui yuan jiang zi dong bo ru xia lun chou qian,bu xu yao chong xin deng ji。 | korpus-besar |
| 1451 | MateBook系列一出便因特立独行的屏幕而闻名于世。 | MateBookxi lie yi chu bian yin te li du xing de ping mu er wen ming yu shi。 | korpus-besar |
| 1452 | Matt Flegenheimer是一名报道国内政治的记者。 | Matt Flegenheimershi yi ming bao dao guo nei zheng zhi de ji zhe。 | korpus-besar |
| 1453 | Matthew D’Emic說：「我們在看是否有必要進一步行動。 | Matthew D’Emicshuo:「wo men zai kan shi fou you bi yao jin yi bu xing dong。 | korpus-besar |
| 1454 | Matthews Asia今年次季已沽出近四分之三的阿里ADS，當中大部分換成港股，或流向旗下基金。 | Matthews Asiajin nian ci ji yi gu chu jin si fen zhi san de a liADS,dang zhong da bu fen huan cheng gang gu,huo liu xiang qi xia ji jin。 | korpus-besar |
| 1455 | Max Fisher自纽约、Emma Bubola自米兰报道。 | Max Fisherzi niu yue、Emma Bubolazi mi lan bao dao。 | korpus-besar |
| 1456 | Maxine和Jake感到非常高興，因為簽了收養文件之後，他們終於成為一家七口，大家庭的願望也算達成了。 | MaxineheJakegan dao fei chang gao xing,yin wei qian le shou yang wen jian zhi hou,ta men zhong yu cheng wei yi jia qi kou,da jia ting de yuan wang ye suan da cheng le。 | korpus-besar |
| 1457 | MCAS舊系統被指是造成兩宗空難的部分原因，系統誤判致機頭向下，機師難以重新控制。 | MCASjiu xi tong bei zhi shi zao cheng liang zong kong nan de bu fen yuan yin,xi tong wu pan zhi ji tou xiang xia,ji shi nan yi chong xin kong zhi。 | korpus-besar |
| 1458 | Mercato是由一名布碌崙居民創建的在線市場，他在父親的獨立雜貨店裡長大。 | Mercatoshi you yi ming bu lu lun ju min chuang jian de zai xian shi chang,ta zai fu qin de du li za huo dian li zhang da。 | korpus-besar |
| 1459 | Merced Heights遊樂場重新設置了大型的木材遊樂設施，如旋轉器和鞦韆等。 | Merced Heightsyou le chang chong xin she zhi le da xing de mu cai you le she shi,ru xuan zhuan qi he qiu qian deng。 | korpus-besar |
| 1460 | Messenger已讓用戶與友人共同收看視頻，而臉書正在做更多將用戶進一步聯繫。 | Messengeryi rang yong hu yu you ren gong tong shou kan shi pin,er lian shu zheng zai zuo geng duo jiang yong hu jin yi bu lian xi。 | korpus-besar |
| 1461 | Metro公司旗下有Food Basics, Jean Coutu, Metro等品牌的超市连锁店和药店，其采取的在疫情期间为一线雇员涨工资的措施与Loblaw公司相同。 | Metrogong si qi xia youFood Basics, Jean Coutu, Metrodeng pin pai de chao shi lian suo dian he yao dian,qi cai qu de zai yi qing qi jian wei yi xian gu yuan zhang gong zi de cuo shi yuLoblawgong si xiang tong。 | korpus-besar |
| 1462 | Michael Bray擁有豐富劇院、電影和電視節目等演出經驗，於十六年前開始執教，加盟浸大前曾於倫敦藝術教育學院開辦英國首個「電影及電視演技學士學位」課程，後於倫敦藝術大學中央聖馬丁藝術與設計學院（CSM）戲劇中心擔任研究生電影課程負責人。 | Michael Brayyong you feng fu ju yuan、dian ying he dian shi jie mu deng yan chu jing yan,yu shi liu nian qian kai shi zhi jiao,jia meng jin da qian ceng yu lun dun yi shu jiao yu xue yuan kai ban ying guo shou ge「dian ying ji dian shi yan ji xue shi xue wei」ke cheng,hou yu lun dun yi shu da xue zhong yang sheng ma ding yi shu yu she ji xue yuan(CSM)xi ju zhong xin dan ren yan jiu sheng dian ying ke cheng fu ze ren。 | korpus-besar |
| 1463 | Michael Keilty並指被告若獲得保釋在外，有可能走進使館尋求庇護，再拘控他就不是容易的事了。 | Michael Keiltybing zhi bei gao ruo huo de bao shi zai wai,you ke neng zou jin shi guan xun qiu bi hu,zai ju kong ta jiu bu shi rong yi de shi le。 | korpus-besar |
| 1464 | Michael M. | Michael M. | korpus-besar |
| 1465 | Grynbaum是时报媒体记者，负责报道商业、文化和政治之间的交叉议题。 | Grynbaumshi shi bao mei ti ji zhe,fu ze bao dao shang ye、wen hua he zheng zhi zhi jian de jiao cha yi ti。 | korpus-besar |
| 1466 | Middlemount是一個位於昆士蘭的露天礦。 | Middlemountshi yi ge wei yu kun shi lan de lu tian kuang。 | korpus-besar |
| 1467 | Mina說，疫情對她一家最大的影響是，本身因工作在日本香港兩邊走的丈夫，為方便一家人在疫境中互相照應，專程飛回福岡，親子相處機會因而增加。 | Minashuo,yi qing dui ta yi jia zui da de ying xiang shi,ben shen yin gong zuo zai ri ben xiang gang liang bian zou de zhang fu,wei fang bian yi jia ren zai yi jing zhong hu xiang zhao ying,zhuan cheng fei hui fu gang,qin zi xiang chu ji hui yin er zeng jia。 | korpus-besar |
| 1468 | MIRROR成員Anson Lo（盧瀚霆）、Jer（柳應廷）、Edan（呂爵安）和Tiger（邱傲然）最近在ViuTV劇集《男排女將》飾演熱血排球運動員。 | MIRRORcheng yuanAnson Lo(lu han ting)、Jer(liu ying ting)、Edan(lv jue an)heTiger(qiu ao ran)zui jin zaiViuTVju ji《nan pai nv jiang》shi yan re xue pai qiu yun dong yuan。 | korpus-besar |
| 1469 | 」MissChanChan就坦言覺得音樂會有意義而幫手，「因為舊年佢哋搵過我，但個期配合唔到，所以旦哥打畀我嘅時候，我知呢件事，對首音樂又有啲印象，我覺得好有意思就答應。 | 」MissChanChanjiu tan yan jue de yin le hui you yi yi er bang shou,「yin wei jiu nian qu die wen guo wo,dan ge qi pei he wu dao,suo yi dan ge da bi wo kai shi hou,wo zhi ne jian shi,dui shou yin le you you di yin xiang,wo jue de hao you yi si jiu da ying。 | korpus-besar |
| 1470 | Miss的职业生涯早期，当时所在的公司拖延薪水，倔强又好面子的她在花完身上所有钱的情况下，生生断粮两天。 | Missde zhi ye sheng ya zao qi,dang shi suo zai de gong si tuo yan xin shui,jue jiang you hao mian zi de ta zai hua wan shen shang suo you qian de qing kuang xia,sheng sheng duan liang liang tian。 | korpus-besar |
| 1471 | MIT，同样被称做为CS的巨牛，该校的数据流计算机、AI方面有突出的成就；CMU卡耐基梅隆大学的CS不是一个系，而是一个学院，其规模之大，远非一般院校所能及。 | MIT,tong yang bei cheng zuo weiCSde ju niu,gai xiao de shu ju liu ji suan ji、AIfang mian you tu chu de cheng jiu;CMUka nai ji mei long da xue deCSbu shi yi ge xi,er shi yi ge xue yuan,qi gui mo zhi da,yuan fei yi ban yuan xiao suo neng ji。 | korpus-besar |
| 1472 | MLB在聲明中表示：「根據明年夏天的公共衛生狀況，計劃可能會發生改變，因此關於售票的相關問題我們將在未來幾個月再做決定。 | MLBzai sheng ming zhong biao shi:「gen ju ming nian xia tian de gong gong wei sheng zhuang kuang,ji hua ke neng hui fa sheng gai bian,yin ci guan yu shou piao de xiang guan wen ti wo men jiang zai wei lai ji ge yue zai zuo jue ding。 | korpus-besar |
| 1473 | Moderna 公司的疫苗更适合长途运输，将很快提供给加拿大偏远地区的居民接种。 | Moderna gong si de yi miao geng shi he chang tu yun shu,jiang hen kuai ti gong gei jia na da pian yuan di qu de ju min jie zhong。 | korpus-besar |
| 1474 | Moderna隨即向美國食品及藥物管理局(FDA)申請許可，並會向歐洲藥品管理局(EMA)申請，是繼輝瑞後，第二間向歐美申請許可的藥廠。 | Modernasui ji xiang mei guo shi pin ji yao wu guan li ju(FDA)shen qing xu ke,bing hui xiang ou zhou yao pin guan li ju(EMA)shen qing,shi ji hui rui hou,di er jian xiang ou mei shen qing xu ke de yao chang。 | korpus-besar |
| 1475 | Morandi認為，那些無法獨自在家待兩周的人「太荒謬」，他在島上讀了很多書，然後思考。 | Morandiren wei,na xie wu fa du zi zai jia dai liang zhou de ren「tai huang miu」,ta zai dao shang du le hen duo shu,ran hou si kao。 | korpus-besar |
| 1476 | MTA為了保護巴士司機的安全，暫時停止收費。 | MTAwei le bao hu ba shi si ji de an quan,zan shi ting zhi shou fei。 | korpus-besar |
| 1477 | MV中，Jason一身經典西裝歌手造型，加上復古風金屬咪，以音樂作旁白，以歌聲說故事。 | MVzhong,Jasonyi shen jing dian xi zhuang ge shou zao xing,jia shang fu gu feng jin shu mi,yi yin le zuo pang bai,yi ge sheng shuo gu shi。 | korpus-besar |
| 1478 | MV有不少跳舞場面，一向舞蹈實力強勁的泰民再次帶給大家精彩的舞蹈，相信不論任何人都會明白他對歌曲的詮釋。 | MVyou bu shao tiao wu chang mian,yi xiang wu dao shi li qiang jin de tai min zai ci dai gei da jia jing cai de wu dao,xiang xin bu lun ren he ren dou hui ming bai ta dui ge qu de quan shi。 | korpus-besar |
| 1479 | MV男主角手上出現的一支手槍，象徵每段感情製造的創傷，不論是否足以致命，但總有一發子彈，代表你的痛，至於那一槍有沒有開，留待給觀眾詮釋。 | MVnan zhu jue shou shang chu xian de yi zhi shou qiang,xiang zheng mei duan gan qing zhi zao de chuang shang,bu lun shi fou zu yi zhi ming,dan zong you yi fa zi dan,dai biao ni de tong,zhi yu na yi qiang you mei you kai,liu dai gei guan zhong quan shi。 | korpus-besar |
| 1480 | MWYO 青年辦公室總監劉鳴煒表示，在新冠肺炎的疫情下，青年的就業情況令人關注，並指失業、放無薪假、削減福利及薪金亦有惡化跡象，政府的政策未能讓大部分在職青年受惠，並指如果更多政策措施能越早推出成效會越大。 | MWYO qing nian ban gong shi zong jian liu ming wei biao shi,zai xin guan fei yan de yi qing xia,qing nian de jiu ye qing kuang ling ren guan zhu,bing zhi shi ye、fang wu xin jia、xue jian fu li ji xin jin yi you e hua ji xiang,zheng fu de zheng ce wei neng rang da bu fen zai zhi qing nian shou hui,bing zhi ru guo geng duo zheng ce cuo shi neng yue zao tui chu cheng xiao hui yue da。 | korpus-besar |
| 1481 | Naing對Michael Zeng 及華裔社區的愛心表示感謝。 | NaingduiMichael Zeng ji hua yi she qu de ai xin biao shi gan xie。 | korpus-besar |
| 1482 | Nanox並不打算以醫院和大型醫保公司為對象，而是希望將其產品投放到服務不足的地區，商業模式也有所不同。 | Nanoxbing bu da suan yi yi yuan he da xing yi bao gong si wei dui xiang,er shi xi wang jiang qi chan pin tou fang dao fu wu bu zu de di qu,shang ye mo shi ye you suo bu tong。 | korpus-besar |
| 1483 | Nanox稱，其受科幻電視劇集《星際迷航》啟發而開發的數碼X光機Nanox Arc，使用起來更便宜，更易於維護並且不需要在大型醫院設施中安裝。 | Nanoxcheng,qi shou ke huan dian shi ju ji《xing ji mi hang》qi fa er kai fa de shu maX光jiNanox Arc,shi yong qi lai geng pian yi,geng yi yu wei hu bing qie bu xu yao zai da xing yi yuan she shi zhong an zhuang。 | korpus-besar |
| 1484 | Narvaez表示，大火沒有蔓延到周圍其它居民的住所，但是對鄰近的教堂造成了一些破壞。 | Narvaezbiao shi,da huo mei you man yan dao zhou wei qi ta ju min de zhu suo,dan shi dui lin jin de jiao tang zao cheng le yi xie po huai。 | korpus-besar |
| 1485 | NASA在南极找到平行宇宙的证据？ | NASAzai nan ji zhao dao ping xing yu zhou de zheng ju? | korpus-besar |
| 1486 | Natalie與家人的親情，沒有因為疫情而停歇，卻反而因互相鼓勵、支持，而變得深厚了。 | Natalieyu jia ren de qin qing,mei you yin wei yi qing er ting xie,que fan er yin hu xiang gu li、zhi chi,er bian de shen hou le。 | korpus-besar |
| 1487 | NBA之前雖然禁止服用大麻，但也只是在一名球員三次檢測呈陽性後，才會對其處以五場禁賽的處罰。 | NBAzhi qian sui ran jin zhi fu yong da ma,dan ye zhi shi zai yi ming qiu yuan san ci jian ce cheng yang xing hou,cai hui dui qi chu yi wu chang jin sai de chu fa。 | korpus-besar |
| 1488 | NBA可能會成為北美第一個廣泛在球員和教練中使用新冠疫苗的職業體育聯盟。 | NBAke neng hui cheng wei bei mei di yi ge guang fan zai qiu yuan he jiao lian zhong shi yong xin guan yi miao de zhi ye ti yu lian meng。 | korpus-besar |
| 1489 | NBA的中國市場幾乎完全被他一手葬送。 | NBAde zhong guo shi chang ji hu wan quan bei ta yi shou zang song。 | korpus-besar |
| 1490 | NBC報道，根據規定，票站職員如發現選民的投票資格有問題，便會改發臨時選票，官方需要核實相關選民的資格後，臨時選票才會列入計算，確認選民資格的過程需時，而且結果有機會遭受法律挑戰。 | NBCbao dao,gen ju gui ding,piao zhan zhi yuan ru fa xian xuan min de tou piao zi ge you wen ti,bian hui gai fa lin shi xuan piao,guan fang xu yao he shi xiang guan xuan min de zi ge hou,lin shi xuan piao cai hui lie ru ji suan,que ren xuan min zi ge de guo cheng xu shi,er qie jie guo you ji hui zao shou fa lv tiao zhan。 | korpus-besar |
| 1491 | NBC引述兩名特朗普的顧問報道，特朗普最終可能發表「（選舉）結果令人無法信服，但他不會再追究」之類的言論，當法律訴訟與重新點票均告一段落後，特朗普也會接受結果，但仍會宣稱，無人能夠知道選舉是否準確。 | NBCyin shu liang ming te lang pu de gu wen bao dao,te lang pu zui zhong ke neng fa biao「(xuan ju)jie guo ling ren wu fa xin fu,dan ta bu hui zai zhui jiu」zhi lei de yan lun,dang fa lv su song yu chong xin dian piao jun gao yi duan luo hou,te lang pu ye hui jie shou jie guo,dan reng hui xuan cheng,wu ren neng gou zhi dao xuan ju shi fou zhun que。 | korpus-besar |
| 1492 | NBC資深媒體人李若表示，雖然目前拜登贏面更大，但選前各種民調判斷兩位數以上的領先數據，完全沒有反映選舉結果，民調再次失去公信力。 | NBCzi shen mei ti ren li ruo biao shi,sui ran mu qian bai deng ying mian geng da,dan xuan qian ge zhong min diao pan duan liang wei shu yi shang de ling xian shu ju,wan quan mei you fan ying xuan ju jie guo,min diao zai ci shi qu gong xin li。 | korpus-besar |
| 1493 | NetflixCEO里德．赫斯廷斯（Reed Hasting）與歐盟工業政策專員蒂埃里．布雷頓（Thierry Breton ）進行了會談，後者在一天前敦促這家流媒體視頻服務公司降低其視頻品質以免互聯網癱瘓。 | NetflixCEOli de.he si ting si(Reed Hasting)yu ou meng gong ye zheng ce zhuan yuan di ai li.bu lei dun(Thierry Breton )jin xing le hui tan,hou zhe zai yi tian qian dun cu zhe jia liu mei ti shi pin fu wu gong si jiang di qi shi pin pin zhi yi mian hu lian wang tan huan。 | korpus-besar |
| 1494 | Netflix-网飞目前没有对这个发现表态。 | Netflix-wang fei mu qian mei you dui zhe ge fa xian biao tai。 | korpus-besar |
| 1495 | Neway及REDMR昨午分別在網上公布最新防疫安排，Neway表示，每個房間提供充足空間予客人，每張枱之間保持一點五米距離。 | NewayjiREDMRzuo wu fen bie zai wang shang gong bu zui xin fang yi an pai,Newaybiao shi,mei ge fang jian ti gong chong zu kong jian yu ke ren,mei zhang tai zhi jian bao chi yi dian wu mi ju li。 | korpus-besar |
| 1496 | Newfoundland and Labrador） 遭遇了世纪暴风雪，星期一，省会城市圣约翰斯市 （ | Newfoundland and Labrador) zao yu le shi ji bao feng xue,xing qi yi,sheng hui cheng shi sheng yue han si shi ( | korpus-besar |
| 1497 | NFL在一份聲明中表示：「做出這個決定是經過了謹慎考慮，以確保球員、教練和比賽日工作人員的健康和安全，我們諮詢了相關的醫療專家。 | NFLzai yi fen sheng ming zhong biao shi:「zuo chu zhe ge jue ding shi jing guo le jin shen kao lv,yi que bao qiu yuan、jiao lian he bi sai ri gong zuo ren yuan de jian kang he an quan,wo men zi xun le xiang guan de yi liao zhuan jia。 | korpus-besar |
| 1498 | NFL最近一周因為佛洛伊德事件一直處於風口浪尖之中，聯盟總裁羅傑．古德爾親自發聲，體現了NFL官方希望積極發展的態度。 | NFLzui jin yi zhou yin wei fu luo yi de shi jian yi zhi chu yu feng kou lang jian zhi zhong,lian meng zong cai luo jie.gu de er qin zi fa sheng,ti xian leNFLguan fang xi wang ji ji fa zhan de tai du。 | korpus-besar |
| 1499 | NFL電視網記者詹姆斯．帕爾默確認當他問過多名德州人球員奧布萊恩是否已經失去了更衣室，他們各自都給出了肯定的回答。 | NFLdian shi wang ji zhe zhan mu si.pa er mo que ren dang ta wen guo duo ming de zhou ren qiu yuan ao bu lai en shi fou yi jing shi qu le geng yi shi,ta men ge zi dou gei chu le ken ding de hui da。 | korpus-besar |
| 1500 | Nick Yphantides、西方老齡計畫醫療主任（Gary and Mary West PACE）Dr. | Nick Yphantides、xi fang lao ling ji hua yi liao zhu ren(Gary and Mary West PACE)Dr. | korpus-besar |
| 1501 | Nicole Hong报道纽约的执法和法院。 | Nicole Hongbao dao niu yue de zhi fa he fa yuan。 | korpus-besar |
| 1502 | Nishika Jardine的前任Craig Dalton今年早些时候突然宣布辞去联邦退伍军人申诉专员的职务。 | Nishika Jardinede qian renCraig Daltonjin nian zao xie shi hou tu ran xuan bu ci qu lian bang tui wu jun ren shen su zhuan yuan de zhi wu。 | korpus-besar |
| 1503 | Northwestel公司表示正在向其它网络服务商开放其宽带网络。 | Northwestelgong si biao shi zheng zai xiang qi ta wang luo fu wu shang kai fang qi kuan dai wang luo。 | korpus-besar |
| 1504 | NPA說，兩人分別是英國公民艾特金森（Stephen “Luke” Atkinson）及澳洲公民川特．李（Trent Lee）。 | NPAshuo,liang ren fen bie shi ying guo gong min ai te jin sen(Stephen “Luke” Atkinson)ji ao zhou gong min chuan te.li(Trent Lee)。 | korpus-besar |
| 1505 | NUBC認為博物館作為社區一部分，須解釋為何接受市府這筆巨款，有沒有打算公開讓社區參與，為什麼MOCA從未與鄰居和長期社區成員一起對監獄這種建築，給老年人帶來的危險。 | NUBCren wei bo wu guan zuo wei she qu yi bu fen,xu jie shi wei he jie shou shi fu zhe bi ju kuan,you mei you da suan gong kai rang she qu can yu,wei shen meMOCAcong wei yu lin ju he zhang qi she qu cheng yuan yi qi dui jian yu zhe zhong jian zhu,gei lao nian ren dai lai de wei xian。 | korpus-besar |
| 1506 | NVIDIA创始人兼首席执行官黄仁勋表示，NVIDIA加速计算业务实现了出色的业绩，数据中心收入创下了记录。 | NVIDIAchuang shi ren jian shou xi zhi xing guan huang ren xun biao shi,NVIDIAjia su ji suan ye wu shi xian le chu se de ye ji,shu ju zhong xin shou ru chuang xia le ji lu。 | korpus-besar |
| 1507 | NYPD提供冠肺炎檢測的民眾，擠爆皇后區最大的公立醫院。 | NYPDti gong guan fei yan jian ce de min zhong,ji bao huang hou qu zui da de gong li yi yuan。 | korpus-besar |
| 1508 | NZ国学诗词艺术协会嵇春生会长（新西兰）。 | NZguo xue shi ci yi shu xie hui ji chun sheng hui zhang(xin xi lan)。 | korpus-besar |
| 1509 | N年前，訪問一位權威經濟學者C教授，佢話：「阿碌，睇一個政府的財金官員及一個大集團的CEO有冇料到，簡單，前者要睇佢有乜招數刺激經濟，後者則睇佢點為集團追求最高利潤！ | N年qian,fang wen yi wei quan wei jing ji xue zheCjiao shou,qu hua:「a lu,di yi ge zheng fu de cai jin guan yuan ji yi ge da ji tuan deCEOyou mao liao dao,jian dan,qian zhe yao di qu you mie zhao shu ci ji jing ji,hou zhe ze di qu dian wei ji tuan zhui qiu zui gao li run! | korpus-besar |
| 1510 | OK便利店推出新一輪激筍推介，各款飲品同雪糕都係夏日消暑必備！ | OKbian li dian tui chu xin yi lun ji sun tui jie,ge kuan yin pin tong xue gao dou xi xia ri xiao shu bi bei! | korpus-besar |
| 1511 | OK便利店推出新一輪激筍推介，零食、凍飲繼續送放！ | OKbian li dian tui chu xin yi lun ji sun tui jie,ling shi、dong yin ji xu song fang! | korpus-besar |
| 1512 | OK便利店推出新一輪激筍推介，零食、凍飲、雪糕繼續送放！ | OKbian li dian tui chu xin yi lun ji sun tui jie,ling shi、dong yin、xue gao ji xu song fang! | korpus-besar |
| 1513 | “OMG不是我一惊一乍，好吃到舌头都要融化，买它买它就买它，脆皮烤鸭，货到付款，包邮到家。 | “OMGbu shi wo yi jing yi zha,hao chi dao she tou dou yao rong hua,mai ta mai ta jiu mai ta,cui pi kao ya,huo dao fu kuan,bao you dao jia。 | korpus-besar |
| 1514 | P、太陽和大聲於退伍後，亦齊齊跟東家YG娛樂續約。 | P、tai yang he da sheng yu tui wu hou,yi qi qi gen dong jiaYGyu le xu yue。 | korpus-besar |
| 1515 | Oscar de la Renta的鸡尾酒裙。 | Oscar de la Rentade ji wei jiu qun。 | korpus-besar |
| 1516 | 將直接結束兵役，無需重返部隊。 | jiang zhi jie jie shu bing yi,wu xu chong fan bu dui。 | korpus-besar |
| 1517 | O酒瓶的工匠完成，因此效果超乎理想。 | Ojiu ping de gong jiang wan cheng,yin ci xiao guo chao hu li xiang。 | korpus-besar |
| 1518 | Panos Panay执掌全新部门意味着微软未来的产品在软硬件协同方面将更为值得期待。 | Panos Panayzhi zhang quan xin bu men yi wei zhe wei ruan wei lai de chan pin zai ruan ying jian xie tong fang mian jiang geng wei zhi de qi dai。 | korpus-besar |
| 1519 | Parallels和谷歌已一起合作啟動部份功能，如共用剪貼板、共用用戶檔案和自訂資料夾。 | Parallelshe gu ge yi yi qi he zuo qi dong bu fen gong neng,ru gong yong jian tie ban、gong yong yong hu dang an he zi ding zi liao jia。 | korpus-besar |
| 1520 | Parler執行長馬茲（John Matze）也形容，平台的技術問題可謂一波未平、一波又起，而且會接二連三發生。 | Parlerzhi xing zhang ma zi(John Matze)ye xing rong,ping tai de ji shu wen ti ke wei yi bo wei ping、yi bo you qi,er qie hui jie er lian san fa sheng。 | korpus-besar |
| 1521 | Patrick Sir更主動跟家燕姐提到，懂得用手指跳十字步並即場示範。 | Patrick Sirgeng zhu dong gen jia yan jie ti dao,dong de yong shou zhi tiao shi zi bu bing ji chang shi fan。 | korpus-besar |
| 1522 | Patty Hajdu表示，加拿大人可以放心联邦政府卫生当局是在充分研究了辉瑞公司新冠病毒疫苗的安全性和有效性之后才发布了使用许可证，也应该放心联邦政府会为那些在极少数情况下出现不良反应的人提供支持和帮助。 | Patty Hajdubiao shi,jia na da ren ke yi fang xin lian bang zheng fu wei sheng dang ju shi zai chong fen yan jiu le hui rui gong si xin guan bing du yi miao de an quan xing he you xiao xing zhi hou cai fa bu le shi yong xu ke zheng,ye ying gai fang xin lian bang zheng fu hui wei na xie zai ji shao shu qing kuang xia chu xian bu liang fan ying de ren ti gong zhi chi he bang zhu。 | korpus-besar |
| 1523 | PC出货量上涨与远程教育、在家办公等应用需求激增密不可分。 | PCchu huo liang shang zhang yu yuan cheng jiao yu、zai jia ban gong deng ying yong xu qiu ji zeng mi bu ke fen。 | korpus-besar |
| 1524 | Perfetta成人口罩於莎莎再度返貨，有需要嘅朋友要快d去搶購！ | Perfettacheng ren kou zhao yu sha sha zai du fan huo,you xu yao kai peng you yao kuaidqu qiang gou! | korpus-besar |
| 1525 | PERLA公寓正在定義百老匯生活的新篇章。 | PERLAgong yu zheng zai ding yi bai lao hui sheng huo de xin pian zhang。 | korpus-besar |
| 1526 | Perry说，“认为昆虫能做到这一点是非同寻常的，因此需要非常确凿的证据。 | Perryshuo,“ren wei kun chong neng zuo dao zhe yi dian shi fei tong xun chang de,yin ci xu yao fei chang que zao de zheng ju。 | korpus-besar |
| 1527 | PETA在聲明中寫道，「成功了！ | PETAzai sheng ming zhong xie dao,「cheng gong le! | korpus-besar |
| 1528 | PETA指出幾乎所有泰國出產的椰子均用猴子採摘，因此PETA副總裁Jason Baker表示：「如購買含有泰國椰子的產品，你也間接支持了這類虐猴行為。 | PETAzhi chu ji hu suo you tai guo chu chan de ye zi jun yong hou zi cai zhai,yin ciPETAfu zong caiJason Bakerbiao shi:「ru gou mai han you tai guo ye zi de chan pin,ni ye jian jie zhi chi le zhe lei nve hou xing wei。 | korpus-besar |
| 1529 | Peter Chin-Hong)強調，種族主義是公共衛生危機，希望能在此悲傷時刻支持群眾的心聲。 | Peter Chin-Hong)qiang diao,zhong zu zhu yi shi gong gong wei sheng wei ji,xi wang neng zai ci bei shang shi ke zhi chi qun zhong de xin sheng。 | korpus-besar |
| 1530 | Peter Eavis是驻纽约记者，负责报道公司和市场新闻。 | Peter Eavisshi zhu niu yue ji zhe,fu ze bao dao gong si he shi chang xin wen。 | korpus-besar |
| 1531 | Pet Smart在新冠肺炎爆發初期取消了店內的寵物美容服務，想幫毛孩購買生活用品也只能在網上訂購後到路邊取貨。 | Pet Smartzai xin guan fei yan bao fa chu qi qu xiao le dian nei de chong wu mei rong fu wu,xiang bang mao hai gou mai sheng huo yong pin ye zhi neng zai wang shang ding gou hou dao lu bian qu huo。 | korpus-besar |
| 1532 | PG&E表示，他們沒有存取州消防局所蒐集的證物。 | PG&Ebiao shi,ta men mei you cun qu zhou xiao fang ju suo sou ji de zheng wu。 | korpus-besar |
| 1533 | PG作为场上组织者，不仅相当于球队的大脑，在关键时候还能一锤定音。 | PGzuo wei chang shang zu zhi zhe,bu jin xiang dang yu qiu dui de da nao,zai guan jian shi hou hai neng yi chui ding yin。 | korpus-besar |
| 1534 | PHEV 版的 Ghibli 可能在北京车展上亮相。 | PHEV ban de Ghibli ke neng zai bei jing che zhan shang liang xiang。 | korpus-besar |
| 1535 | Phillips 表示，他與 PACE 往來的經驗與先前大型機構完全不同，「老實說，我很驚訝能夠得到這麼多幫助和支持。 | Phillips biao shi,ta yu PACE wang lai de jing yan yu xian qian da xing ji gou wan quan bu tong,「lao shi shuo,wo hen jing ya neng gou de dao zhe me duo bang zhu he zhi chi。 | korpus-besar |
| 1536 | 」Phil亦自嘲已經盡力最大極限去跳了！ | 」Philyi zi chao yi jing jin li zui da ji xian qu tiao le! | korpus-besar |
| 1537 | PHP：超文本预处理器（PHP: Hypertext Preprocessor）是一种通用开源脚本语言。 | PHP:chao wen ben yu chu li qi(PHP: Hypertext Preprocessor)shi yi zhong tong yong kai yuan jiao ben yu yan。 | korpus-besar |
| 1538 | PIVOT另一個好處是手柄沒有被在用時可以收起。 | PIVOTling yi ge hao chu shi shou bing mei you bei zai yong shi ke yi shou qi。 | korpus-besar |
| 1539 | Pluton能否熬過測試時間是另一回事。 | Plutonneng fou ao guo ce shi shi jian shi ling yi hui shi。 | korpus-besar |
| 1540 | Politico報道，BLM運動領袖回應民主黨溫和派時表示，改革警隊只是黨內訴求之一，移民制度、醫療保險等議題也是重點，不能就此推卸責任。 | Politicobao dao,BLMyun dong ling xiu hui ying min zhu dang wen he pai shi biao shi,gai ge jing dui zhi shi dang nei su qiu zhi yi,yi min zhi du、yi liao bao xian deng yi ti ye shi zhong dian,bu neng jiu ci tui xie ze ren。 | korpus-besar |
| 1541 | Predict项目也被暂时叫停。 | Predictxiang mu ye bei zan shi jiao ting。 | korpus-besar |
| 1542 | Princess Flower系列珠寶自威尼斯宮殿藝術和後現代建築的線條中汲取靈感，結合百年歷史的薰陶以及優雅的現代感。 | Princess Flowerxi lie zhu bao zi wei ni si gong dian yi shu he hou xian dai jian zhu de xian tiao zhong ji qu ling gan,jie he bai nian li shi de xun tao yi ji you ya de xian dai gan。 | korpus-besar |
| 1543 | Principal Global Investors首席策略師西瑪·沙阿（Seema Shah）表示，這些漲幅反映出美聯儲干預措施的成效，而不是美聯儲對經濟的預測。 | Principal Global Investorsshou xi ce lve shi xi ma·sha a(Seema Shah)biao shi,zhe xie zhang fu fan ying chu mei lian chu gan yu cuo shi de cheng xiao,er bu shi mei lian chu dui jing ji de yu ce。 | korpus-besar |
| 1544 | Profoto首席执行官Anders Hedebark表示：“这是一项革命性的技术创新，让智能手机也能使用专业的闪光灯，有着的很大的发展潜力。 | Profotoshou xi zhi xing guanAnders Hedebarkbiao shi:“zhe shi yi xiang ge ming xing de ji shu chuang xin,rang zhi neng shou ji ye neng shi yong zhuan ye de shan guang deng,you zhe de hen da de fa zhan qian li。 | korpus-besar |
| 1545 | Protocal指出，臉書、推特等平台雖然號稱在過去多月（甚至一年）應對選後資訊傳播，但往往無法追上事態變化。 | Protocalzhi chu,lian shu、tui te deng ping tai sui ran hao cheng zai guo qu duo yue(shen zhi yi nian)ying dui xuan hou zi xun chuan bo,dan wang wang wu fa zhui shang shi tai bian hua。 | korpus-besar |
| 1546 | Protsenko周二表示，他目前在医院办公室内进行自我隔离，感觉“很好”，将继续远程工作。 | Protsenkozhou er biao shi,ta mu qian zai yi yuan ban gong shi nei jin xing zi wo ge li,gan jue“hen hao”,jiang ji xu yuan cheng gong zuo。 | korpus-besar |
| 1547 | Prudence Hannis女士指出，Kiuna学院的宗旨就是教育年轻一代土著人，让他们受到大学预科教育并拿到大学预科文凭，现在推出这一新的土著电影人培训项目是丰富了学院的教学广度和深度。 | Prudence Hannisnv shi zhi chu,Kiunaxue yuan de zong zhi jiu shi jiao yu nian qing yi dai tu zhu ren,rang ta men shou dao da xue yu ke jiao yu bing na dao da xue yu ke wen ping,xian zai tui chu zhe yi xin de tu zhu dian ying ren pei xun xiang mu shi feng fu le xue yuan de jiao xue guang du he shen du。 | korpus-besar |
| 1548 | PSG開賽三分鐘有先開紀錄機會，但尼馬單刀射門完全偏離目標。 | PSGkai sai san fen zhong you xian kai ji lu ji hui,dan ni ma dan dao she men wan quan pian li mu biao。 | korpus-besar |
| 1549 | Purell隨身攜帶裝酒精消毒搓手液（按此購買） | Purellsui shen xie dai zhuang jiu jing xiao du cuo shou ye(an ci gou mai) | korpus-besar |
| 1550 | Pussy Riot的媒体代理Mediazona和纳瓦尔尼的YouTube频道“Navalny Live”通过揭露普京政治体系的腐败、无能和残酷，改变了数百万俄罗斯人的想法。 | Pussy Riotde mei ti dai liMediazonahe na wa er ni deYouTubepin dao“Navalny Live”tong guo jie lu pu jing zheng zhi ti xi de fu bai、wu neng he can ku,gai bian le shu bai wan e luo si ren de xiang fa。 | korpus-besar |
| 1551 | Q是学历史专业的，和理工类出身的我，在思路上有很大的不同——虽然这并不会影响我们的默契，可是在一些技术层面，我们需要很多讨论，无法在第一时间就达成一致。 | Qshi xue li shi zhuan ye de,he li gong lei chu shen de wo,zai si lu shang you hen da de bu tong——sui ran zhe bing bu hui ying xiang wo men de mo qi,ke shi zai yi xie ji shu ceng mian,wo men xu yao hen duo tao lun,wu fa zai di yi shi jian jiu da cheng yi zhi。 | korpus-besar |
| 1552 | Raffanello又說：「我們主要為醫療保健而戰，最近幾個月我們一直在合同戰中-我們已經與他們會面了七次，但是我們的討論沒有取得太大進展。 | Raffanelloyou shuo:「wo men zhu yao wei yi liao bao jian er zhan,zui jin ji ge yue wo men yi zhi zai he tong zhan zhong-wo men yi jing yu ta men hui mian le qi ci,dan shi wo men de tao lun mei you qu de tai da jin zhan。 | korpus-besar |
| 1553 | Rain將代言廣告收入，全數捐出幫助受疫情影響的婦女團體。 | Rainjiang dai yan guang gao shou ru,quan shu juan chu bang zhu shou yi qing ying xiang de fu nv tuan ti。 | korpus-besar |
| 1554 | Ranjan说“这项工作之前，人们不知道早期地球上天然水体中是否存在硫化阴离子，现在我们已经知道，这从根本上改变了我们对早期地球的认识，并且它会对生命起源的研究产生直接的影响。 | Ranjanshuo“zhe xiang gong zuo zhi qian,ren men bu zhi dao zao qi di qiu shang tian ran shui ti zhong shi fou cun zai liu hua yin li zi,xian zai wo men yi jing zhi dao,zhe cong gen ben shang gai bian le wo men dui zao qi di qiu de ren shi,bing qie ta hui dui sheng ming qi yuan de yan jiu chan sheng zhi jie de ying xiang。 | korpus-besar |
| 1555 | RankRanger搜索论坛网站的Mordy Oberstein最近注意到在手机上搜索动物、昆虫等关键词时谷歌将提供给你一个自动生成的多媒体杂志，提供一些有趣的小贴士。 | RankRangersou suo lun tan wang zhan deMordy Obersteinzui jin zhu yi dao zai shou ji shang sou suo dong wu、kun chong deng guan jian ci shi gu ge jiang ti gong gei ni yi ge zi dong sheng cheng de duo mei ti za zhi,ti gong yi xie you qu de xiao tie shi。 | korpus-besar |
| 1556 | RCEP签署后，进出口商品交易成本均将所下降，对于消费者来说，也就意味着“买买买”更优惠了。 | RCEPqian shu hou,jin chu kou shang pin jiao yi cheng ben jun jiang suo xia jiang,dui yu xiao fei zhe lai shuo,ye jiu yi wei zhe“mai mai mai”geng you hui le。 | korpus-besar |
| 1557 | RCI with The Canadian Press、 | RCI with The Canadian Press、 | korpus-besar |
| 1558 | Red Ventures近年不斷收購各大網站，在數字媒體產業壯大聲勢。 | Red Venturesjin nian bu duan shou gou ge da wang zhan,zai shu zi mei ti chan ye zhuang da sheng shi。 | korpus-besar |
| 1559 | Rene Braga被指控提交虛假的警察報告以及準備虛假的書面證據，Raul Uribe和Julio Garcia則被控在某個案件中準備虛假的書面證據。 | Rene Bragabei zhi kong ti jiao xu jia de jing cha bao gao yi ji zhun bei xu jia de shu mian zheng ju,Raul UribeheJulio Garciaze bei kong zai mou ge an jian zhong zhun bei xu jia de shu mian zheng ju。 | korpus-besar |
| 1560 | Richer Park之邀，與幾位急診科醫生共同創辦CityMD，提供不必預約的立即門診服務。 | Richer Parkzhi yao,yu ji wei ji zhen ke yi sheng gong tong chuang banCityMD,ti gong bu bi yu yue de li ji men zhen fu wu。 | korpus-besar |
| 1561 | Rick Gladstone是驻纽约的国际新闻编辑、作者。 | Rick Gladstoneshi zhu niu yue de guo ji xin wen bian ji、zuo zhe。 | korpus-besar |
| 1562 | Ripley’s Believe it or Not Museum頂部的恐龍也戴上了口罩。 | Ripley’s Believe it or Not Museumding bu de kong long ye dai shang le kou zhao。 | korpus-besar |
| 1563 | “RIP our hero（安息吧我们的英雄），”知名科技投资者包凡在其微信朋友圈中写道。 | “RIP our hero(an xi ba wo men de ying xiong),”zhi ming ke ji tou zi zhe bao fan zai qi wei xin peng you quan zhong xie dao。 | korpus-besar |
| 1564 | RNIP自去年六月起开始实行，首批合作城市与地区有五个在安大略省，两个在曼尼托巴省，两个在BC 省，萨斯喀彻温省和阿尔伯塔省各有一个。 | RNIPzi qu nian liu yue qi kai shi shi xing,shou pi he zuo cheng shi yu di qu you wu ge zai an da lve sheng,liang ge zai man ni tuo ba sheng,liang ge zaiBC sheng,sa si ka che wen sheng he a er bo ta sheng ge you yi ge。 | korpus-besar |
| 1565 | Robert Kim-Farley)強調，若民眾無法遵循規定，防疫工作可能會再次開倒車。 | Robert Kim-Farley)qiang diao,ruo min zhong wu fa zun xun gui ding,fang yi gong zuo ke neng hui zai ci kai dao che。 | korpus-besar |
| 1566 | Robert Kim-Farley)表示，這種透明膠質的防護面罩對每日接觸許多人來說有助益，防止飛沫進入眼睛，同時戴口罩更可防止吸入飛沫。 | Robert Kim-Farley)biao shi,zhe zhong tou ming jiao zhi de fang hu mian zhao dui mei ri jie chu xu duo ren lai shuo you zhu yi,fang zhi fei mo jin ru yan jing,tong shi dai kou zhao geng ke fang zhi xi ru fei mo。 | korpus-besar |
| 1567 | Robinson家住南灣，他從沒想到自己爬了三層樓梯，到一個並不寬敞的課室聆聽粵劇的傳奇故事，他和朋友不僅對粵劇流傳到美國並傳承至今的歷史感到不可思議，更對舞台上的表演動作和不同的嗓聲表達不同的情緒興致盎然。 | Robinsonjia zhu nan wan,ta cong mei xiang dao zi ji pa le san ceng lou ti,dao yi ge bing bu kuan chang de ke shi ling ting yue ju de chuan qi gu shi,ta he peng you bu jin dui yue ju liu chuan dao mei guo bing chuan cheng zhi jin de li shi gan dao bu ke si yi,geng dui wu tai shang de biao yan dong zuo he bu tong de sang sheng biao da bu tong de qing xu xing zhi ang ran。 | korpus-besar |
| 1568 | Rochel Goldenblatt說，該機構正「盡快」完成施工。 | Rochel Goldenblattshuo,gai ji gou zheng「jin kuai」wan cheng shi gong。 | korpus-besar |
| 1569 | Roku或Fire TV等流媒體設備通常也可以與任何電視配合使用。 | RokuhuoFire TVdeng liu mei ti she bei tong chang ye ke yi yu ren he dian shi pei he shi yong。 | korpus-besar |
| 1570 | Ronen Bergman自特拉维夫、Sheera Frenkel自旧金山、Raymond Zhong自香港报道。 | Ronen Bergmanzi te la wei fu、Sheera Frenkelzi jiu jin shan、Raymond Zhongzi xiang gang bao dao。 | korpus-besar |
| 1571 | Ruchir Sharma是《国家沉浮录》(The Rise and Fall of Nations)一书的作者，也是摩根士丹利投资管理公司首席全球策略师、观点文章作者。 | Ruchir Sharmashi《guo jia chen fu lu》(The Rise and Fall of Nations)yi shu de zuo zhe,ye shi mo gen shi dan li tou zi guan li gong si shou xi quan qiu ce lve shi、guan dian wen zhang zuo zhe。 | korpus-besar |
| 1572 | Ryan Brook指出，一旦野猪的数量快速增长，它们会找到远处的湿地、河谷地区作为自己的巢穴，结果是更难加以清理。 | Ryan Brookzhi chu,yi dan ye zhu de shu liang kuai su zeng zhang,ta men hui zhao dao yuan chu de shi di、he gu di qu zuo wei zi ji de chao xue,jie guo shi geng nan jia yi qing li。 | korpus-besar |
| 1573 | Rystad Energy分析員Bjornar Tonhaugen表示，美國經濟數據利弊參半，但投資者似乎較重視正面訊息，推動油價造好，但疫情前景仍未明朗，油價升勢能否持續仍是未知數。 | Rystad Energyfen xi yuanBjornar Tonhaugenbiao shi,mei guo jing ji shu ju li bi can ban,dan tou zi zhe si hu jiao zhong shi zheng mian xun xi,tui dong you jia zao hao,dan yi qing qian jing reng wei ming lang,you jia sheng shi neng fou chi xu reng shi wei zhi shu。 | korpus-besar |
| 1574 | “R”代表「Restrain或Restraint(節制)」。 | “R”dai biao「RestrainhuoRestraint(jie zhi)」。 | korpus-besar |
| 1575 | R版车型内饰加入了很多蓝色的装饰，以此来提升整体运动感。 | Rban che xing nei shi jia ru le hen duo lan se de zhuang shi,yi ci lai ti sheng zheng ti yun dong gan。 | korpus-besar |
| 1576 | Sail公司希望通过申请破产保护而有时间进行资产和债务重组，恢复比较健康的财务平衡，并制定出适应零售竞争新形势的经营策略。 | Sailgong si xi wang tong guo shen qing po chan bao hu er you shi jian jin xing zi chan he zhai wu chong zu,hui fu bi jiao jian kang de cai wu ping heng,bing zhi ding chu shi ying ling shou jing zheng xin xing shi de jing ying ce lve。 | korpus-besar |
| 1577 | Salesforce的行政總裁Marc Benioff表示，復工後將會有許多員工同時進入電梯。 | Salesforcede xing zheng zong caiMarc Benioffbiao shi,fu gong hou jiang hui you xu duo yuan gong tong shi jin ru dian ti。 | korpus-besar |
| 1578 | Samantha Goon(右二)於猶他州幫助抗疫。 | Samantha Goon(you er)yu you ta zhou bang zhu kang yi。 | korpus-besar |
| 1579 | Samantha Goon表示，因紐約州是首先遭新冠病毒疫情衝擊之地，紐約州的醫療系統並未準備好，致太多的新冠病毒患者因此喪生。 | Samantha Goonbiao shi,yin niu yue zhou shi shou xian zao xin guan bing du yi qing chong ji zhi di,niu yue zhou de yi liao xi tong bing wei zhun bei hao,zhi tai duo de xin guan bing du huan zhe yin ci sang sheng。 | korpus-besar |
| 1580 | San Gabriel CA ( 在Del Mar Ave 和 San Gabriel Blvd. | San Gabriel CA ( zaiDel Mar Ave he San Gabriel Blvd. | korpus-besar |
| 1581 | 」（Save Someone Else！ | 」(Save Someone Else! | korpus-besar |
| 1582 | Bank 全美銀行正聯合其他公司，以及代表服務不足與少數族群的長期合作組織，宣導對泛亞裔和其他文化群體的共融。 | Bank quan mei yin xing zheng lian he qi ta gong si,yi ji dai biao fu wu bu zu yu shao shu zu qun de zhang qi he zuo zu zhi,xuan dao dui fan ya yi he qi ta wen hua qun ti de gong rong。 | korpus-besar |
| 1583 | Bank 全美銀行透過多次捐助會協助提供消費者財務教育、支持性住宅資源和小型企業技術協助的地方性非營利組織，以凸顯我們透過迅速和實質的反應，持續不斷地投入社區事務中。 | Bank quan mei yin xing tou guo duo ci juan zhu hui xie zhu ti gong xiao fei zhe cai wu jiao yu、zhi chi xing zhu zhai zi yuan he xiao xing qi ye ji shu xie zhu de di fang xing fei ying li zu zhi,yi tu xian wo men tou guo xun su he shi zhi de fan ying,chi xu bu duan di tou ru she qu shi wu zhong。 | korpus-besar |
| 1584 | 」 SCE副總裁Andrew Martinez表示。 | 」 SCEfu zong caiAndrew Martinezbiao shi。 | korpus-besar |
| 1585 | Customs and Border Protection)发布。 | Customs and Border Protection)fa bu。 | korpus-besar |
| 1586 | See‘s黑白盒子上的商標，就是Mary的臉龐，也是奠定喜詩糖果食譜的最大功臣。 | See‘shei bai he zi shang de shang biao,jiu shiMaryde lian pang,ye shi dian ding xi shi tang guo shi pu de zui da gong chen。 | korpus-besar |
| 1587 | Sentinel收費模式亦以分析數據量計算，跟Splunk收費模式相若；Splunk亦可架設在公有雲上；其他公有雲上流行SIEM，還包括了LogRhythm等競爭對手。 | Sentinelshou fei mo shi yi yi fen xi shu ju liang ji suan,genSplunkshou fei mo shi xiang ruo;Splunkyi ke jia she zai gong you yun shang;qi ta gong you yun shang liu xingSIEM,hai bao kuo leLogRhythmdeng jing zheng dui shou。 | korpus-besar |
| 1588 | Serge Kovaleski、Jeffrey E. | Serge Kovaleski、Jeffrey E. | korpus-besar |
| 1589 | Singer和Susan Beachy自纽约对本文有贡献。 | SingerheSusan Beachyzi niu yue dui ben wen you gong xian。 | korpus-besar |
| 1590 | Sergio Rossi一九六八年創立這個知名鞋類品牌，他逝世前曾在切塞納（Cesena）住院數天。 | Sergio Rossiyi jiu liu ba nian chuang li zhe ge zhi ming xie lei pin pai,ta shi shi qian ceng zai qie sai na(Cesena)zhu yuan shu tian。 | korpus-besar |
| 1591 | Service Canada指出，暂停护照寄送服务也是加拿大邮局的决定，因为邮局递送护照需要收件人的签字；而根据保持社交距离的防疫要求，签字成为不符合防疫要求的程序。 | Service Canadazhi chu,zan ting hu zhao ji song fu wu ye shi jia na da you ju de jue ding,yin wei you ju di song hu zhao xu yao shou jian ren de qian zi;er gen ju bao chi she jiao ju li de fang yi yao qiu,qian zi cheng wei bu fu he fang yi yao qiu de cheng xu。 | korpus-besar |
| 1592 | Shaoquett Moselmane曾赞扬习近平的疫情应对，这与澳大利亚呼吁对病毒发起溯源调查的立场大相径庭。 | Shaoquett Moselmaneceng zan yang xi jin ping de yi qing ying dui,zhe yu ao da li ya hu yu dui bing du fa qi su yuan diao cha de li chang da xiang jing ting。 | korpus-besar |
| 1593 | Shaper Hands與NAPCA及Lyft合作，在洛杉磯市和西雅圖市組織志願者為需要幫助的AAPI族裔提供食品雜貨和民生用品送貨服務。 | Shaper HandsyuNAPCAjiLyfthe zuo,zai luo shan ji shi he xi ya tu shi zu zhi zhi yuan zhe wei xu yao bang zhu deAAPIzu yi ti gong shi pin za huo he min sheng yong pin song huo fu wu。 | korpus-besar |
| 1594 | 」Sharon又開心表示近日其網上護膚品生意比之前大增十倍，令她感到意外驚喜，但她也清楚知道疫情期間女士們因去不到美容院護膚，才令生意大增，故疫情穩定後便要想辦法保持生意額，Sharon說:「早前有KOL找我想合作宣傳，當合作後感到效果不錯，發現同行不是敵國，反而可將KOL的粉絲變成我的用家，我又會幫她們宣傳，令網上平台共享，不會浪費。 | 」Sharonyou kai xin biao shi jin ri qi wang shang hu fu pin sheng yi bi zhi qian da zeng shi bei,ling ta gan dao yi wai jing xi,dan ta ye qing chu zhi dao yi qing qi jian nv shi men yin qu bu dao mei rong yuan hu fu,cai ling sheng yi da zeng,gu yi qing wen ding hou bian yao xiang ban fa bao chi sheng yi e,Sharonshuo:「zao qian youKOLzhao wo xiang he zuo xuan chuan,dang he zuo hou gan dao xiao guo bu cuo,fa xian tong hang bu shi di guo,fan er ke jiangKOLde fen si bian cheng wo de yong jia,wo you hui bang ta men xuan chuan,ling wang shang ping tai gong xiang,bu hui lang fei。 | korpus-besar |
| 1595 | Sherman除了紅酒，還喜歡喝茅台：「好好味㗎！ | Shermanchu le hong jiu,hai xi huan he mao tai:「hao hao wei㗎! | korpus-besar |
| 1596 | E成員任家萱（Selina）因為拍劇嚴重燒傷，她曾提出分手，但都無法動搖前夫張承中。 | Echeng yuan ren jia xuan(Selina)yin wei pai ju yan zhong shao shang,ta ceng ti chu fen shou,dan dou wu fa dong yao qian fu zhang cheng zhong。 | korpus-besar |
| 1597 | Shirley Wong理財為不同財力背景的華人精英精心策劃了多種理財模式, 例如長期增值收益型債券。 | Shirley Wongli cai wei bu tong cai li bei jing de hua ren jing ying jing xin ce hua le duo zhong li cai mo shi, li ru zhang qi zeng zhi shou yi xing zhai quan。 | korpus-besar |
| 1598 | “SHY哥太猛了，扛不住···扛不住。 | “SHYge tai meng le,kang bu zhu···kang bu zhu。 | korpus-besar |
| 1599 | Silva在車禍中受傷，但沒有生命危險。 | Silvazai che huo zhong shou shang,dan mei you sheng ming wei xian。 | korpus-besar |
| 1600 | Simon表示在搜集資料時，發現騙案的核心類型不外乎是網上情緣、產品和倫敦金這幾項，不過手法則與時並進，由以前的隨機，演變成透過社交網站尋找目標、再進行「起底」。 | Simonbiao shi zai sou ji zi liao shi,fa xian pian an de he xin lei xing bu wai hu shi wang shang qing yuan、chan pin he lun dun jin zhe ji xiang,bu guo shou fa ze yu shi bing jin,you yi qian de sui ji,yan bian cheng tou guo she jiao wang zhan xun zhao mu biao、zai jin xing「qi di」。 | korpus-besar |
| 1601 | Sinopharm Tech表示，由於開售前瀏覽量太高，系統過於繁忙，所以延遲十分鐘開售，成功登記人士請耐心等候後續電郵以便完成交易。 | Sinopharm Techbiao shi,you yu kai shou qian liu lan liang tai gao,xi tong guo yu fan mang,suo yi yan chi shi fen zhong kai shou,cheng gong deng ji ren shi qing nai xin deng hou hou xu dian you yi bian wan cheng jiao yi。 | korpus-besar |
| 1602 | Sirin Mungcharoen说，她曾因呼吁女权和LGBTQ权利而遭到男性活动人士的讽刺。 | Sirin Mungcharoenshuo,ta ceng yin hu yu nv quan heLGBTQquan li er zao dao nan xing huo dong ren shi de feng ci。 | korpus-besar |
| 1603 | 」 Siri會要你回答一些問題，並提供疾病預防及控制中心的訊息。 | 」 Sirihui yao ni hui da yi xie wen ti,bing ti gong ji bing yu fang ji kong zhi zhong xin de xun xi。 | korpus-besar |
| 1604 | SKDK加州辦事處主任維臣(Heather Wilson)向《蜂報》強調，「安全投票」宣導工作不分黨派，正如該公司其他大部份工作一樣。 | SKDKjia zhou ban shi chu zhu ren wei chen(Heather Wilson)xiang《feng bao》qiang diao,「an quan tou piao」xuan dao gong zuo bu fen dang pai,zheng ru gai gong si qi ta da bu fen gong zuo yi yang。 | korpus-besar |
| 1605 | Skydio執行長布萊(Adam Bry)受訪時指，DJI是市場主導者，但他自己的公司是「好鬥的美國弱者」，他認為美國公司前方正在有一個良機。 | Skydiozhi xing zhang bu lai(Adam Bry)shou fang shi zhi,DJIshi shi chang zhu dao zhe,dan ta zi ji de gong si shi「hao dou de mei guo ruo zhe」,ta ren wei mei guo gong si qian fang zheng zai you yi ge liang ji。 | korpus-besar |
| 1606 | Slack執行長畢特菲爾德(Stewart Butterfield) 接受科技新聞網站The Verge訪問時解釋︰「你可以在你的推特檔案上放上連結，或在你的卡片上放上個QR碼，人們就可以聯絡你。 | Slackzhi xing zhang bi te fei er de(Stewart Butterfield) jie shou ke ji xin wen wang zhanThe Vergefang wen shi jie shi..「ni ke yi zai ni de tui te dang an shang fang shang lian jie,huo zai ni de ka pian shang fang shang geQRma,ren men jiu ke yi lian luo ni。 | korpus-besar |
| 1607 | SMAP解散後，單飛出碟的木村拓哉多搞作，主演的日劇《摘星廚神》剛落幕，單元劇《教場》亦將登場，早前與明石家秋刀魚（杉本高文）齊到位於九州和沖繩之間的潛水勝地奄美大島拍攝的綜藝特備節目，亦在元旦於日本播出。 | SMAPjie san hou,dan fei chu die de mu cun tuo zai duo gao zuo,zhu yan de ri ju《zhai xing chu shen》gang luo mu,dan yuan ju《jiao chang》yi jiang deng chang,zao qian yu ming shi jia qiu dao yu(shan ben gao wen)qi dao wei yu jiu zhou he chong sheng zhi jian de qian shui sheng di yan mei da dao pai she de zong yi te bei jie mu,yi zai yuan dan yu ri ben bo chu。 | korpus-besar |
| 1608 | SMM指出，許多男模和變性模特在討論性騷擾案件中是被忽視的群體，「但今天情況改變了。 | SMMzhi chu,xu duo nan mo he bian xing mo te zai tao lun xing sao rao an jian zhong shi bei hu shi de qun ti,「dan jin tian qing kuang gai bian le。 | korpus-besar |
| 1609 | Soli 的运作机制可能未必如你预想的一样，而且它还经过了许多的深度学习和训练。 | Soli de yun zuo ji zhi ke neng wei bi ru ni yu xiang de yi yang,er qie ta hai jing guo le xu duo de shen du xue xi he xun lian。 | korpus-besar |
| 1610 | Muñoz,III（醫生兼設計師）的共同願景，兩人一起致力於創造體制變革。 | Muñoz,III(yi sheng jian she ji shi)de gong tong yuan jing,liang ren yi qi zhi li yu chuang zao ti zhi bian ge。 | korpus-besar |
| 1611 | Sonija回覆：「牠不太吃東西，好像看不清楚路。 | Sonijahui fu:「ta bu tai chi dong xi,hao xiang kan bu qing chu lu。 | korpus-besar |
| 1612 | Sonya早已為柏豪送上父親節禮物，上月初柏豪出席慈善音樂會時，仍期待着女兒叫他，豈料不足一個月，有次柏豪抱Sonya時，突然聽到一聲「爹爹」，令他高興得難以形容，還激動得叫「救命」！ | Sonyazao yi wei bai hao song shang fu qin jie li wu,shang yue chu bai hao chu xi ci shan yin le hui shi,reng qi dai zhe nv er jiao ta,qi liao bu zu yi ge yue,you ci bai hao baoSonyashi,tu ran ting dao yi sheng「die die」,ling ta gao xing de nan yi xing rong,hai ji dong de jiao「jiu ming」! | korpus-besar |
| 1613 | Sony 给的例子是在开放式的厨房做菜时，可以看得到，却听不太到电视，就是这个小设备出场的时机啰。 | Sony gei de li zi shi zai kai fang shi de chu fang zuo cai shi,ke yi kan de dao,que ting bu tai dao dian shi,jiu shi zhe ge xiao she bei chu chang de shi ji luo。 | korpus-besar |
| 1614 | Kim死後留下其妻子以及一對雙胞胎女兒。 | Kimsi hou liu xia qi qi zi yi ji yi dui shuang bao tai nv er。 | korpus-besar |
| 1615 | Soundform Elite 也快将在香港推出喔！ | Soundform Elite ye kuai jiang zai xiang gang tui chu o! | korpus-besar |
| 1616 | Spaces讓人不禁想起今年初備受風險投資者歡迎的初創公司Clubhouse。 | Spacesrang ren bu jin xiang qi jin nian chu bei shou feng xian tou zi zhe huan ying de chu chuang gong siClubhouse。 | korpus-besar |
| 1617 | SpaceX表示，近地軌道上的衛星寬頻網絡將給那些傳統互聯網提供商無法提供服務的偏遠地帶，提供穩定可靠的網絡信號。 | SpaceXbiao shi,jin di gui dao shang de wei xing kuan pin wang luo jiang gei na xie chuan tong hu lian wang ti gong shang wu fa ti gong fu wu de pian yuan di dai,ti gong wen ding ke kao de wang luo xin hao。 | korpus-besar |
| 1618 | Spotify在播客上大手笔投入发挥了作用。 | Spotifyzai bo ke shang da shou bi tou ru fa hui le zuo yong。 | korpus-besar |
| 1619 | SPT Mask呼籲，如任何消費者曾在非該公司授權的本地零售點購入該批次口罩，請停用及聯繫該公司予以跟進，該公司將提供回收更換服務。 | SPT Maskhu yu,ru ren he xiao fei zhe ceng zai fei gai gong si shou quan de ben di ling shou dian gou ru gai pi ci kou zhao,qing ting yong ji lian xi gai gong si yu yi gen jin,gai gong si jiang ti gong hui shou geng huan fu wu。 | korpus-besar |
| 1620 | Stanley Lau）和民眾分享最新的治療方法。 | Stanley Lau)he min zhong fen xiang zui xin de zhi liao fang fa。 | korpus-besar |
| 1621 | Staycation 必備家電組合包括： | Staycation bi bei jia dian zu he bao kuo: | korpus-besar |
| 1622 | 「生日優惠券」就會自動喺你生日月份時送俾你! | 「sheng ri you hui quan」jiu hui zi dong xi ni sheng ri yue fen shi song bi ni! | korpus-besar |
| 1623 | Stephen Imports, Inc 的服務宗旨是不但出售口罩，更希望每一個人平安！ | Stephen Imports, Inc de fu wu zong zhi shi bu dan chu shou kou zhao,geng xi wang mei yi ge ren ping an! | korpus-besar |
| 1624 | Steven Erlanger是一名常驻布鲁塞尔的欧洲首席外交记者，曾在伦敦、巴黎、耶路撒冷、柏林、布拉格、莫斯科以及曼谷等地进行过报道。 | Steven Erlangershi yi ming chang zhu bu lu sai er de ou zhou shou xi wai jiao ji zhe,ceng zai lun dun、ba li、ye lu sa leng、bo lin、bu la ge、mo si ke yi ji man gu deng di jin xing guo bao dao。 | korpus-besar |
| 1625 | Steven Erlanger是《纽约时报》常驻布鲁塞尔的欧洲首席外交记者，曾在伦敦、巴黎、耶路撒冷、柏林、布拉格、莫斯科以及曼谷等地进行过报道。 | Steven Erlangershi《niu yue shi bao》chang zhu bu lu sai er de ou zhou shou xi wai jiao ji zhe,ceng zai lun dun、ba li、ye lu sa leng、bo lin、bu la ge、mo si ke yi ji man gu deng di jin xing guo bao dao。 | korpus-besar |
| 1626 | Steven Lee Myers是《纽约时报》负责报道中国的记者。 | Steven Lee Myersshi《niu yue shi bao》fu ze bao dao zhong guo de ji zhe。 | korpus-besar |
| 1627 | Stines在起訴書中表示，錄製這段獨白前，她曾被要求簽署一份協議，當論及協議條款時，她被告知這「只是一份標準文件，每個人都要簽署」，並被告知簽署協議只是為了讓卡特夫婦可以將錄音放在宣傳短片中。 | Stineszai qi su shu zhong biao shi,lu zhi zhe duan du bai qian,ta ceng bei yao qiu qian shu yi fen xie yi,dang lun ji xie yi tiao kuan shi,ta bei gao zhi zhe「zhi shi yi fen biao zhun wen jian,mei ge ren dou yao qian shu」,bing bei gao zhi qian shu xie yi zhi shi wei le rang ka te fu fu ke yi jiang lu yin fang zai xuan chuan duan pian zhong。 | korpus-besar |
| 1628 | Stop AAPI呼籲所有政府領袖、公司、學校和政策制定者，將防止偏見和歧視的保障措施和政策作為新冠病毒應對措施的關鍵要素，以緩和反亞裔歧視事件的繼續發生。 | Stop AAPIhu yu suo you zheng fu ling xiu、gong si、xue xiao he zheng ce zhi ding zhe,jiang fang zhi pian jian he qi shi de bao zhang cuo shi he zheng ce zuo wei xin guan bing du ying dui cuo shi de guan jian yao su,yi huan he fan ya yi qi shi shi jian de ji xu fa sheng。 | korpus-besar |
| 1629 | Stories的轻触、移动方式提供身临其境的故事形式。 | Storiesde qing chu、yi dong fang shi ti gong shen lin qi jing de gu shi xing shi。 | korpus-besar |
| 1630 | StreetEasy稱，該現象可能與新冠疫情有關。 | StreetEasycheng,gai xian xiang ke neng yu xin guan yi qing you guan。 | korpus-besar |
| 1631 | Street Lab方面表示，隨 著冬季臨近及氣溫的持續走低，為確保孩子們 在參與該項目時的安全與保暖，該項目將與戶 外餐廳項目展開合作，供孩子們使用該項目的 桌椅和取暖設備。 | Street Labfang mian biao shi,sui zhu dong ji lin jin ji qi wen de chi xu zou di,wei que bao hai zi men zai can yu gai xiang mu shi de an quan yu bao nuan,gai xiang mu jiang yu hu wai can ting xiang mu zhan kai he zuo,gong hai zi men shi yong gai xiang mu di zhuo yi he qu nuan she bei。 | korpus-besar |
| 1632 | コンサートのチケットは、ウエブサイト（supercentennial. | konsaato no chiketto wa, uebusaito ( supercentennial. | korpus-besar |
| 1633 | Susan Gilchrist）表示，「這是首個研究明確顯示不運動跟患癌死亡有密切關聯。 | Susan Gilchrist)biao shi,「zhe shi shou ge yan jiu ming que xian shi bu yun dong gen huan ai si wang you mi qie guan lian。 | korpus-besar |
| 1634 | Tabar去年遭伊朗警方以褻瀆神明及煽動暴力等罪名拘捕入獄。 | Tabarqu nian zao yi lang jing fang yi xie du shen ming ji shan dong bao li deng zui ming ju bu ru yu。 | korpus-besar |
| 1635 | Tammy Kim认为，韩国政府对生产和分配进行了大规模市场干预，采购了全国口罩产量的绝大部分，这确保民众可以在药房和街角商店按配额购买到口罩。 | Tammy Kimren wei,han guo zheng fu dui sheng chan he fen pei jin xing le da gui mo shi chang gan yu,cai gou le quan guo kou zhao chan liang de jue da bu fen,zhe que bao min zhong ke yi zai yao fang he jie jiao shang dian an pei e gou mai dao kou zhao。 | korpus-besar |
| 1636 | Taylor Fravel)说。 | Taylor Fravel)shuo。 | korpus-besar |
| 1637 | TBS电视台获得了“一手消息”。 | TBSdian shi tai huo de le“yi shou xiao xi”。 | korpus-besar |
| 1638 | T-Cross配备多功能方向盘和一体式运动型座椅，方向盘较轻使得转向更省力。 | T-Crosspei bei duo gong neng fang xiang pan he yi ti shi yun dong xing zuo yi,fang xiang pan jiao qing shi de zhuan xiang geng sheng li。 | korpus-besar |
| 1639 | Testin云测总裁徐琨在采访中指出：“为客户降本增效，不断为客户创造价值，帮助客户在这个充满不确定性的时代，或保持优势，或突围而出，依然是我们的初衷。 | Testinyun ce zong cai xu kun zai cai fang zhong zhi chu:“wei ke hu jiang ben zeng xiao,bu duan wei ke hu chuang zao jia zhi,bang zhu ke hu zai zhe ge chong man bu que ding xing de shi dai,huo bao chi you shi,huo tu wei er chu,yi ran shi wo men de chu zhong。 | korpus-besar |
| 1640 | TES熱搜超市在選舉日當天下午裝上木板。 | TESre sou chao shi zai xuan ju ri dang tian xia wu zhuang shang mu ban。 | korpus-besar |
| 1641 | The Americana at Brand 融合世界級的零售與娛樂體驗、豪華住宅和絕佳美景，創造出南加州最具特色的都會購物天地。 | The Americana at Brand rong he shi jie ji de ling shou yu yu le ti yan、hao hua zhu zhai he jue jia mei jing,chuang zao chu nan jia zhou zui ju te se de dou hui gou wu tian di。 | korpus-besar |
| 1642 | · The Canadian Press、 | · The Canadian Press、 | korpus-besar |
| 1643 | The Land of Fantasy 在中国的杭州演出，但疫情爆发后，所有演出都被取消。 | The Land of Fantasy zai zhong guo de hang zhou yan chu,dan yi qing bao fa hou,suo you yan chu dou bei qu xiao。 | korpus-besar |
| 1644 | Theresa Tam 医生说，她一直密切关注冠安大略省，魁北克省和阿尔伯塔省的情况，这些省份都出现了社区内传染，她在观察这些省份的新增病例是否会像不列颠哥伦比亚省那样开始降低。 | Theresa Tam yi sheng shuo,ta yi zhi mi qie guan zhu guan an da lve sheng,kui bei ke sheng he a er bo ta sheng de qing kuang,zhe xie sheng fen dou chu xian le she qu nei chuan ran,ta zai guan cha zhe xie sheng fen de xin zeng bing li shi fou hui xiang bu lie dian ge lun bi ya sheng na yang kai shi jiang di。 | korpus-besar |
| 1645 | Theresa Tam对此的回答是，由于新冠病毒肺炎疫情在加拿大扩散的风险仍低，加拿大现在采取的防疫措施和防疫方针是足够的，而且也符合世界卫生组织反对成员国闭关锁国的指导方针。 | Theresa Tamdui ci de hui da shi,you yu xin guan bing du fei yan yi qing zai jia na da kuo san de feng xian reng di,jia na da xian zai cai qu de fang yi cuo shi he fang yi fang zhen shi zu gou de,er qie ye fu he shi jie wei sheng zu zhi fan dui cheng yuan guo bi guan suo guo de zhi dao fang zhen。 | korpus-besar |
| 1646 | The Verge測試了兩個Nest Audio配置的立體聲，正如預期，聲音比單個單元更響亮和更飽滿。 | The Vergece shi le liang geNest Audiopei zhi de li ti sheng,zheng ru yu qi,sheng yin bi dan ge dan yuan geng xiang liang he geng bao man。 | korpus-besar |
| 1647 | ThredUp目前已和許多服飾零售商達成合作，例如Gap、Macy’s和J. | ThredUpmu qian yi he xu duo fu shi ling shou shang da cheng he zuo,li ruGap、Macy’sheJ. | korpus-besar |
| 1648 | Tiara其實是來自醫生及工程世家，由於她對音樂充滿熱誠，故想持續往這條路發展，其父母也相當支持。 | Tiaraqi shi shi lai zi yi sheng ji gong cheng shi jia,you yu ta dui yin le chong man re cheng,gu xiang chi xu wang zhe tiao lu fa zhan,qi fu mu ye xiang dang zhi chi。 | korpus-besar |
| 1649 | TikTok不只依靠用户自报的出生日期对他们进行年龄段分类。 | TikTokbu zhi yi kao yong hu zi bao de chu sheng ri qi dui ta men jin xing nian ling duan fen lei。 | korpus-besar |
| 1650 | TikTok在与包括微软在内的至少三家其他美国公司洽谈收购事宜。 | TikTokzai yu bao kuo wei ruan zai nei de zhi shao san jia qi ta mei guo gong si qia tan shou gou shi yi。 | korpus-besar |
| 1651 | TikTok在美国已经命悬一线。 | TikTokzai mei guo yi jing ming xuan yi xian。 | korpus-besar |
| 1652 | TikTok多次否認對美國國家安全構成威脅，但除了華盛頓外，美國企業亦表示關注。 | TikTokduo ci fou ren dui mei guo guo jia an quan gou cheng wei xie,dan chu le hua sheng dun wai,mei guo qi ye yi biao shi guan zhu。 | korpus-besar |
| 1653 | TikTok已经在想方设法将自己打造成一个美国品牌。 | TikTokyi jing zai xiang fang she fa jiang zi ji da zao cheng yi ge mei guo pin pai。 | korpus-besar |
| 1654 | TikTok的崛起，不但搶走了facebook等美國網上社交巨企的人氣及影響力，還引起美國當局的戒心，質疑其用戶數據可轉交中國政府，侵犯私隱，甚至威脅美國國家安全。 | TikTokde jue qi,bu dan qiang zou lefacebookdeng mei guo wang shang she jiao ju qi de ren qi ji ying xiang li,hai yin qi mei guo dang ju de jie xin,zhi yi qi yong hu shu ju ke zhuan jiao zhong guo zheng fu,qin fan si yin,shen zhi wei xie mei guo guo jia an quan。 | korpus-besar |
| 1655 | TikTok的政策团队用这些数字来制定审核员需要遵守的规则，例如，如果一名未成年用户正在用这款应用与一名成年人交流时，该怎么办。 | TikTokde zheng ce tuan dui yong zhe xie shu zi lai zhi ding shen he yuan xu yao zun shou de gui ze,li ru,ru guo yi ming wei cheng nian yong hu zheng zai yong zhe kuan ying yong yu yi ming cheng nian ren jiao liu shi,gai zen me ban。 | korpus-besar |
| 1656 | TikTok的老铁们开始使用这段编曲作为揭示抗议过程中警察暴力镇压，如使用催泪瓦斯并向示威者发射橡皮子弹的短视频的背景音乐。 | TikTokde lao tie men kai shi shi yong zhe duan bian qu zuo wei jie shi kang yi guo cheng zhong jing cha bao li zhen ya,ru shi yong cui lei wa si bing xiang shi wei zhe fa she xiang pi zi dan de duan shi pin de bei jing yin yue。 | korpus-besar |
| 1657 | TikTok还将把总部设在美国。 | TikTokhai jiang ba zong bu she zai mei guo。 | korpus-besar |
| 1658 | Tim Brewer)表示，民眾若不小心碰到受病毒汙染的表面，然後再碰觸到嘴、鼻或眼睛，就會被感染。 | Tim Brewer)biao shi,min zhong ruo bu xiao xin peng dao shou bing du wu ran de biao mian,ran hou zai peng chu dao zui、bi huo yan jing,jiu hui bei gan ran。 | korpus-besar |
| 1659 | Timothy坦言自己當時因輕信投資群組上所謂專家貼士，不足一個月就將所有積蓄一鋪清袋。 | Timothytan yan zi ji dang shi yin qing xin tou zi qun zu shang suo wei zhuan jia tie shi,bu zu yi ge yue jiu jiang suo you ji xu yi pu qing dai。 | korpus-besar |
| 1660 | Tips：美国签证Visa主要作用于出入境，在Visa有效期间，持有者可以自由进入美国国境。 | Tips:mei guo qian zhengVisazhu yao zuo yong yu chu ru jing,zaiVisayou xiao qi jian,chi you zhe ke yi zi you jin ru mei guo guo jing。 | korpus-besar |
| 1661 | ToF技術廣泛應用在工業、自動駕駛汽車、智慧城市等用途上。 | ToFji shu guang fan ying yong zai gong ye、zi dong jia shi qi che、zhi hui cheng shi deng yong tu shang。 | korpus-besar |
| 1662 | Tom Engel呼吁监狱当局立即采取措施减少监狱犯人数量、解决监狱拥挤的问题，把那些刑期快满、非恶性犯罪的犯人提前释放。 | Tom Engelhu yu jian yu dang ju li ji cai qu cuo shi jian shao jian yu fan ren shu liang、jie jue jian yu yong ji de wen ti,ba na xie xing qi kuai man、fei e xing fan zui de fan ren ti qian shi fang。 | korpus-besar |
| 1663 | Tom Frieden）認為戴口罩對防疫很重要。 | Tom Frieden)ren wei dai kou zhao dui fang yi hen zhong yao。 | korpus-besar |
| 1664 | Tom又爆出檢控期間內幕，透露助理地檢官塔賴(Omid Talai)告訴死者家屬，他被一名「上司」下令從謀殺改控誤殺。 | Tomyou bao chu jian kong qi jian nei mu,tou lu zhu li di jian guan ta lai(Omid Talai)gao su si zhe jia shu,ta bei yi ming「shang si」xia ling cong mou sha gai kong wu sha。 | korpus-besar |
| 1665 | Tony Mariot以及Brice Carrington等假名在健身房以及交友網站Bumble等，結識多名女性，其中包括在連續劇《Black-ish》出演的女演員Jenifer Lewis，Wilson和這些女性保持戀愛關係，以騙取女性為他的所謂「前景良好」的公司投資高達幾十萬元，而這些錢實則是為他的個人消費買了單。 | Tony Mariotyi jiBrice Carringtondeng jia ming zai jian shen fang yi ji jiao you wang zhanBumbledeng,jie shi duo ming nv xing,qi zhong bao kuo zai lian xu ju《Black-ish》chu yan de nv yan yuanJenifer Lewis,Wilsonhe zhe xie nv xing bao chi lian ai guan xi,yi pian qu nv xing wei ta de suo wei「qian jing liang hao」de gong si tou zi gao da ji shi wan yuan,er zhe xie qian shi ze shi wei ta de ge ren xiao fei mai le dan。 | korpus-besar |
| 1666 | Tote Bag造型可愛，仲有特大容量，Fans們星期一要去搶購啦！ | Tote Bagzao xing ke ai,zhong you te da rong liang,Fansmen xing qi yi yao qu qiang gou la! | korpus-besar |
| 1667 | Trillium Health Partners 的传染病专家苏蒙·查克拉巴蒂（Sumon Chakrabarti）医生也持有类似观点。 | Trillium Health Partners de chuan ran bing zhuan jia su meng·cha ke la ba di(Sumon Chakrabarti)yi sheng ye chi you lei si guan dian。 | korpus-besar |
| 1668 | TSA認為，該物件很容易被誤認為是炸彈並引起恐慌。 | TSAren wei,gai wu jian hen rong yi bei wu ren wei shi zha dan bing yin qi kong huang。 | korpus-besar |
| 1669 | TVB昨入稟高等法院控告何啓明誹謗，指其言論有損TVB中立和專業的形象，要求法庭頒令禁止何啓明繼續發表抹黑TVB。 | TVBzuo ru bing gao deng fa yuan kong gao he qi ming fei bang,zhi qi yan lun you sunTVBzhong li he zhuan ye de xing xiang,yao qiu fa ting ban ling jin zhi he qi ming ji xu fa biao mo heiTVB。 | korpus-besar |
| 1670 | TVB舉行《衝上雲宵大選》招攬航空從業員加入藝人行列，首輪參賽者今晚網上直播面試，其中參賽者李傑志(Brian藝名李柏煥)曾是四人男子組合SQUARE的成員，本身與大會司儀林盛斌(Bob)是好友。 | TVBju xing《chong shang yun xiao da xuan》zhao lan hang kong cong ye yuan jia ru yi ren hang lie,shou lun can sai zhe jin wan wang shang zhi bo mian shi,qi zhong can sai zhe li jie zhi(Brianyi ming li bai huan)ceng shi si ren nan zi zu heSQUAREde cheng yuan,ben shen yu da hui si yi lin sheng bin(Bob)shi hao you。 | korpus-besar |
| 1671 | Twitter 表示，除非有官方的選舉官員發佈消息、或者有兩家「權威」的全國性獨立新聞機構作出明確的預測，否則任何用戶包括兩大政黨的候選人，都不得在 Twitter 平台上宣布誰在大選中取得勝利。 | Twitter biao shi,chu fei you guan fang de xuan ju guan yuan fa bu xiao xi、huo zhe you liang jia「quan wei」de quan guo xing du li xin wen ji gou zuo chu ming que de yu ce,fou ze ren he yong hu bao kuo liang da zheng dang de hou xuan ren,dou bu de zai Twitter ping tai shang xuan bu shui zai da xuan zhong qu de sheng li。 | korpus-besar |
| 1672 | ，以及就讀於印第安那大學人工智能(AI)的學生Kaikai Zhao(音譯︰趙凱凱)。 | ,yi ji jiu du yu yin di an na da xue ren gong zhi neng(AI)de xue shengKaikai Zhao(yin yi..zhao kai kai)。 | korpus-besar |
| 1673 | UBC大学的传染病专家彼得·菲利普斯（Peter Phillips）医生说： | UBCda xue de chuan ran bing zhuan jia bi de·fei li pu si(Peter Phillips)yi sheng shuo: | korpus-besar |
| 1674 | Uber及Lyft網租車公司受限加州勞動法，可能暫停本地服務。 | UberjiLyftwang zu che gong si shou xian jia zhou lao dong fa,ke neng zan ting ben di fu wu。 | korpus-besar |
| 1675 | Uber在一份聲明中說，隨著人們外出的次數減少，許多員工的工作量不足。 | Uberzai yi fen sheng ming zhong shuo,sui zhu ren men wai chu de ci shu jian shao,xu duo yuan gong de gong zuo liang bu zu。 | korpus-besar |
| 1676 | Uber稱他們的合作夥伴的運營人員已減少了一半以上。 | Ubercheng ta men de he zuo huo ban de yun ying ren yuan yi jian shao le yi ban yi shang。 | korpus-besar |
| 1677 | Uber除叫車業務和食品外送服務涵蓋全球多地區市場，還持有許多競爭對手股份，部分是由於地區市場競爭時，Uber選擇業務購併退出虧損較大的市場，將地區業務與競爭對手合併並持股。 | Uberchu jiao che ye wu he shi pin wai song fu wu han gai quan qiu duo di qu shi chang,hai chi you xu duo jing zheng dui shou gu fen,bu fen shi you yu di qu shi chang jing zheng shi,Uberxuan ze ye wu gou bing tui chu kui sun jiao da de shi chang,jiang di qu ye wu yu jing zheng dui shou he bing bing chi gu。 | korpus-besar |
| 1678 | Ubuntu MAAS（Metal as a Service）快速轉化實體機器，成成雲虛擬機器資源一樣管理，可作靈活調度，實現部署數據中心，以實體伺服系統建立的雲服務。 | Ubuntu MAAS(Metal as a Service)kuai su zhuan hua shi ti ji qi,cheng cheng yun xu ni ji qi zi yuan yi yang guan li,ke zuo ling huo diao du,shi xian bu shu shu ju zhong xin,yi shi ti ci fu xi tong jian li de yun fu wu。 | korpus-besar |
| 1679 | UCA已經組織了一系列網絡研討會和論壇來滿足心理健康需求，活動詳情請查看UCA YouTube頁面。 | UCAyi jing zu zhi le yi xi lie wang luo yan tao hui he lun tan lai man zu xin li jian kang xu qiu,huo dong xiang qing qing cha kanUCA YouTubeye mian。 | korpus-besar |
| 1680 | Dennin為華人社區解答一系列相關教育問題。 | Denninwei hua ren she qu jie da yi xi lie xiang guan jiao yu wen ti。 | korpus-besar |
| 1681 | UCSD學生健康主任史克西亞西亞（Angela Scioscia）說，大學生在感恩節要帶回家的是愛與感激，而不是病毒。 | UCSDxue sheng jian kang zhu ren shi ke xi ya xi ya(Angela Scioscia)shuo,da xue sheng zai gan en jie yao dai hui jia de shi ai yu gan ji,er bu shi bing du。 | korpus-besar |
| 1682 | UCSF研究團隊正在與商業夥伴進行談判，以加快生產和臨床測試的速度。 | UCSFyan jiu tuan dui zheng zai yu shang ye huo ban jin xing tan pan,yi jia kuai sheng chan he lin chuang ce shi de su du。 | korpus-besar |
| 1683 | Ultra Heat系列是格力研發全球領先的超低溫制熱多聯機組技術，在節約能源和高效製冷供暖的同時，解決了因使用鍋爐、煤氣、油採暖導致高能耗高污染的問題。 | Ultra Heatxi lie shi ge li yan fa quan qiu ling xian de chao di wen zhi re duo lian ji zu ji shu,zai jie yue neng yuan he gao xiao zhi leng gong nuan de tong shi,jie jue le yin shi yong guo lu、mei qi、you cai nuan dao zhi gao neng hao gao wu ran de wen ti。 | korpus-besar |
| 1684 | Umbrella功能透過雲端傳送，雲端的數據庫即時查核網絡安全性，用戶在家亦可提供保護；Umbrella保護任何地方工作的用戶。 | Umbrellagong neng tou guo yun duan chuan song,yun duan de shu ju ku ji shi cha he wang luo an quan xing,yong hu zai jia yi ke ti gong bao hu;Umbrellabao hu ren he di fang gong zuo de yong hu。 | korpus-besar |
| 1685 | Unacast為此表示行走距離是一個方面，這個不斷變化的行為將觸發數據策略的調整，這就是為什麼在發布後，他們將繼續努力改善社交疏離模型。 | Unacastwei ci biao shi xing zou ju li shi yi ge fang mian,zhe ge bu duan bian hua de xing wei jiang chu fa shu ju ce lve de diao zheng,zhe jiu shi wei shen me zai fa bu hou,ta men jiang ji xu nu li gai shan she jiao shu li mo xing。 | korpus-besar |
| 1686 | Uniqlo多款男女裝恤衫都進行緊優惠，照顧大家不同穿衣風格！ | Uniqloduo kuan nan nv zhuang xu shan dou jin xing jin you hui,zhao gu da jia bu tong chuan yi feng ge! | korpus-besar |
| 1687 | UNT沒有針對中國訪問學者的任何可信或具體指控，任何一般性安全威脅的處理方式也不必立刻終止簽證。 | UNTmei you zhen dui zhong guo fang wen xue zhe de ren he ke xin huo ju ti zhi kong,ren he yi ban xing an quan wei xie de chu li fang shi ye bu bi li ke zhong zhi qian zheng。 | korpus-besar |
| 1688 | Bank 全美銀行亦贊助 BET Hip Hop Awards 等活動。 | Bank quan mei yin xing yi zan zhu BET Hip Hop Awards deng huo dong。 | korpus-besar |
| 1689 | USPS不接收任何從業務費用中獲得的稅金，依靠郵資、產品和服務的銷售方式來為其業務提供運營資金。 | USPSbu jie shou ren he cong ye wu fei yong zhong huo de de shui jin,yi kao you zi、chan pin he fu wu de xiao shou fang shi lai wei qi ye wu ti gong yun ying zi jin。 | korpus-besar |
| 1690 | U--understand（明白） | U--understand(ming bai) | korpus-besar |
| 1691 | Vanessa Friedman是时报时尚总监、首席时尚评论人。 | Vanessa Friedmanshi shi bao shi shang zong jian、shou xi shi shang ping lun ren。 | korpus-besar |
| 1692 | Verily是加州最早進行病毒篩檢的地點。 | Verilyshi jia zhou zui zao jin xing bing du shai jian de di dian。 | korpus-besar |
| 1693 | Vincy說男友有「監場」：「佢都喺現場… | Vincyshuo nan you you「jian chang」:「qu dou xi xian chang... | korpus-besar |
| 1694 | 幫我整頭，哈哈！ | bang wo zheng tou,ha ha! | korpus-besar |
| 1695 | ViuTV今日回覆傳媒查詢時表示，ViuTV一名製作部同事今天確診，所有和她有密切接觸的同事已隔離及會接受病毒測試，已完成在該同事最近曾出現過的辦公室及場所進行消毒及深度清潔。 | ViuTVjin ri hui fu chuan mei cha xun shi biao shi,ViuTVyi ming zhi zuo bu tong shi jin tian que zhen,suo you he ta you mi qie jie chu de tong shi yi ge li ji hui jie shou bing du ce shi,yi wan cheng zai gai tong shi zui jin ceng chu xian guo de ban gong shi ji chang suo jin xing xiao du ji shen du qing jie。 | korpus-besar |
| 1696 | ViuTv和無線昨晚在相同時段齊齊舉行選秀節目比賽，ViuTV的《全民造星III總決賽》全城矚目，十強選手使出渾身解數爭奪冠軍寶座，最終由大熱之一的「折骨舞王」Ben奪得冠軍。 | ViuTvhe wu xian zuo wan zai xiang tong shi duan qi qi ju xing xuan xiu jie mu bi sai,ViuTVde《quan min zao xingIIIzong jue sai》quan cheng zhu mu,shi qiang xuan shou shi chu hun shen jie shu zheng duo guan jun bao zuo,zui zhong you da re zhi yi de「zhe gu wu wang」Benduo de guan jun。 | korpus-besar |
| 1697 | ViuTV新節目《金剛旅神團》，由金剛拍住四位「旅」神，陳俞希（Hailey）、沈殷怡（Shirley）、余逸思（Yoshi）和練美娟（娟姐），去東京介紹食買玩CP值高好去處。 | ViuTVxin jie mu《jin gang lv shen tuan》,you jin gang pai zhu si wei「lv」shen,chen yu xi(Hailey)、shen yin yi(Shirley)、yu yi si(Yoshi)he lian mei juan(juan jie),qu dong jing jie shao shi mai wanCPzhi gao hao qu chu。 | korpus-besar |
| 1698 | Vivian Wang是一名驻华记者，此前曾为城市版报道纽约州政治。 | Vivian Wangshi yi ming zhu hua ji zhe,ci qian ceng wei cheng shi ban bao dao niu yue zhou zheng zhi。 | korpus-besar |
| 1699 | Vivian實習需要用車，父母出費用將家裡的汽車托運給女兒採訪用。 | Vivianshi xi xu yao yong che,fu mu chu fei yong jiang jia li de qi che tuo yun gei nv er cai fang yong。 | korpus-besar |
| 1700 | Vivian非常獨立，專注於工作，一般一個月與父母聯繫通話一次，平時時而短信報平安。 | Vivianfei chang du li,zhuan zhu yu gong zuo,yi ban yi ge yue yu fu mu lian xi tong hua yi ci,ping shi shi er duan xin bao ping an。 | korpus-besar |
| 1701 | WABC報道，司機塔爾維表示，一星期前有客人在布朗士叫車，要求駛至佛州維羅海灘（Vero Beach），稱他們由於害怕感染新冠而不敢乘飛機。 | WABCbao dao,si ji ta er wei biao shi,yi xing qi qian you ke ren zai bu lang shi jiao che,yao qiu shi zhi fu zhou wei luo hai tan(Vero Beach),cheng ta men you yu hai pa gan ran xin guan er bu gan cheng fei ji。 | korpus-besar |
| 1702 | WABC的CeFaan Kim在工作中講述了一篇關於布碌崙猶太學校的報道。 | WABCdeCeFaan Kimzai gong zuo zhong jiang shu le yi pian guan yu bu lu lun you tai xue xiao de bao dao。 | korpus-besar |
| 1703 | Waymo沒有透露鳳凰城地區將向公眾提供多少輛全自動駕駛汽車。 | Waymomei you tou lu feng huang cheng di qu jiang xiang gong zhong ti gong duo shao liang quan zi dong jia shi qi che。 | korpus-besar |
| 1704 | wealthy：普通用词，语气不如rich强烈，多指经济上富裕、社会地位稳固，很有身份，既有钱有势。 | wealthy:pu tong yong ci,yu qi bu rurichqiang lie,duo zhi jing ji shang fu yu、she hui di wei wen gu,hen you shen fen,ji you qian you shi。 | korpus-besar |
| 1705 | WhatsApp指，去年推出了可多次轉送訊息的功能。 | WhatsAppzhi,qu nian tui chu le ke duo ci zhuan song xun xi de gong neng。 | korpus-besar |
| 1706 | WhatsApp支付系統將利用印度全國支付系統「聯合支付互動平台」(Unified Payments Interface，UPI)，此舉容許不同應用程式之間的互用性。 | WhatsAppzhi fu xi tong jiang li yong yin du quan guo zhi fu xi tong「lian he zhi fu hu dong ping tai」(Unified Payments Interface,UPI),ci ju rong xu bu tong ying yong cheng shi zhi jian de hu yong xing。 | korpus-besar |
| 1707 | WHO总干事谭德赛在会议的一开头表示，“对于中国以外的世界其他地区也构成严重威胁，还有很多未知因素”，显示出危机感。 | WHOzong gan shi tan de sai zai hui yi de yi kai tou biao shi,“dui yu zhong guo yi wai de shi jie qi ta di qu ye gou cheng yan zhong wei xie,hai you hen duo wei zhi yin su”,xian shi chu wei ji gan。 | korpus-besar |
| 1708 | WHO的经费来源，最值得研究的其实并非评定会费这一项，而是另外的捐款（donation），因为这一部分数额弹性大，来源广，敏感度高。 | WHOde jing fei lai yuan,zui zhi de yan jiu de qi shi bing fei ping ding hui fei zhe yi xiang,er shi ling wai de juan kuan(donation),yin wei zhe yi bu fen shu e tan xing da,lai yuan guang,min gan du gao。 | korpus-besar |
| 1709 | WHO表示，已经启动了一个国际“专业转诊实验室网络”，以支持各个国家的实验室确诊新病例。 | WHObiao shi,yi jing qi dong le yi ge guo ji“zhuan ye zhuan zhen shi yan shi wang luo”,yi zhi chi ge ge guo jia de shi yan shi que zhen xin bing li。 | korpus-besar |
| 1710 | WHO認為，「現在判斷感染擴大的頂點為時尚早」，政府、企業和醫療工作者將繼續摸索應對措施。 | WHOren wei,「xian zai pan duan gan ran kuo da de ding dian wei shi shang zao」,zheng fu、qi ye he yi liao gong zuo zhe jiang ji xu mo suo ying dui cuo shi。 | korpus-besar |
| 1711 | WHO认为，“现在判断感染扩大的顶点为时尚早”，政府、企业和医疗工作者将继续摸索应对措施。 | WHOren wei,“xian zai pan duan gan ran kuo da de ding dian wei shi shang zao”,zheng fu、qi ye he yi liao gong zuo zhe jiang ji xu mo suo ying dui cuo shi。 | korpus-besar |
| 1712 | 」William形容自己跑過碼頭，見過世界，有唔少人生經歷，根本冇有怕！ | 」Williamxing rong zi ji pao guo ma tou,jian guo shi jie,you wu shao ren sheng jing li,gen ben mao you pa! | korpus-besar |
| 1713 | Willowby by Watters 的“Heartleaf”礼服。 | Willowby by Watters de“Heartleaf”li fu。 | korpus-besar |
| 1714 | Wiyona打起嚟好威猛，原來對住男友一樣進取。 | Wiyonada qi li hao wei meng,yuan lai dui zhu nan you yi yang jin qu。 | korpus-besar |
| 1715 | Woolworths表示，廁紙等日用品的供應沒有受到影響，措施只是預防消費者恐慌性購買及囤積貨品。 | Woolworthsbiao shi,ce zhi deng ri yong pin de gong ying mei you shou dao ying xiang,cuo shi zhi shi yu fang xiao fei zhe kong huang xing gou mai ji dun ji huo pin。 | korpus-besar |
| 1716 | “Wuhan is not an isolated island and is not fighting alone。 | “Wuhan is not an isolated island and is not fighting alone。 | korpus-besar |
| 1717 | W 市之所以能让公共文化“活”起来，得益于公共文化服务社会化运作，但归根结底是管理体制的变革。 | W shi zhi suo yi neng rang gong gong wen hua“huo”qi lai,de yi yu gong gong wen hua fu wu she hui hua yun zuo,dan gui gen jie di shi guan li ti zhi de bian ge。 | korpus-besar |
| 1718 | W股當中，他認為小米短期走勢較強勢，可作短線操作，而中長線則可以考慮「染藍」機會率較高的阿里巴巴和美團。 | Wgu dang zhong,ta ren wei xiao mi duan qi zou shi jiao qiang shi,ke zuo duan xian cao zuo,er zhong zhang xian ze ke yi kao lv「ran lan」ji hui lv jiao gao de a li ba ba he mei tuan。 | korpus-besar |
| 1719 | Xbox Game Pass: 除了横跨四个世代的游戏作品之外，我们的游戏订阅服务 Xbox Game Pass。 | Xbox Game Pass: chu le heng kua si ge shi dai de you xi zuo pin zhi wai,wo men de you xi ding yue fu wu Xbox Game Pass。 | korpus-besar |
| 1720 | Xbox 团队的成员在实现高效展现主机强劲实力这一目标上不遗余力。 | Xbox tuan dui de cheng yuan zai shi xian gao xiao zhan xian zhu ji qiang jing shi li zhe yi mu biao shang bu yi yu li。 | korpus-besar |
| 1721 | X-Mode使用稱為軟件開發工具包（SDK）的一小段計算機代碼收集數據，付費將代碼嵌入到其他開發者的應用程序中，以換取所收集的數據。 | X-Modeshi yong cheng wei ruan jian kai fa gong ju bao(SDK)de yi xiao duan ji suan ji dai ma shou ji shu ju,fu fei jiang dai ma qian ru dao qi ta kai fa zhe de ying yong cheng xu zhong,yi huan qu suo shou ji de shu ju。 | korpus-besar |
| 1722 | XR的发展，离不开整个生态系统的协作。 | XRde fa zhan,li bu kai zheng ge sheng tai xi tong de xie zuo。 | korpus-besar |
| 1723 | X受襲後左眼瞼瘀腫、左眼角虹膜撕裂出血、右膝、右手臂及雙腳均有擦傷。 | Xshou xi hou zuo yan jian yu zhong、zuo yan jiao hong mo si lie chu xie、you xi、you shou bi ji shuang jiao jun you ca shang。 | korpus-besar |
| 1724 | X否認指控，稱「我笑係裝出嚟嘅。 | Xfou ren zhi kong,cheng「wo xiao xi zhuang chu li kai。 | korpus-besar |
| 1725 | X回想一會兒後指「我印象中無咁嘅事。 | Xhui xiang yi hui er hou zhi「wo yin xiang zhong wu gan kai shi。 | korpus-besar |
| 1726 | Yahoo Mail更推出連結其他帳號功能，只需登入Yahoo Mail，不同Email帳號電郵即刻一目瞭然，再忙碌都唔會覆漏Email！ | Yahoo Mailgeng tui chu lian jie qi ta zhang hao gong neng,zhi xu deng ruYahoo Mail,bu tongEmailzhang hao dian you ji ke yi mu liao ran,zai mang lu dou wu hui fu louEmail! | korpus-besar |
| 1727 | Yahoo專員比較最新虛擬銀行港元定期優惠，有銀行更以存戶人數決定利率！ | Yahoozhuan yuan bi jiao zui xin xu ni yin xing gang yuan ding qi you hui,you yin xing geng yi cun hu ren shu jue ding li lv! | korpus-besar |
| 1728 | Yahoo著數專員搜羅以下低難度食譜，其中大熱的梳乎厘班戟同焦糖爆谷煮法簡單，DIY比街外價錢平足幾倍！ | Yahoozhu shu zhuan yuan sou luo yi xia di nan du shi pu,qi zhong da re de shu hu li ban ji tong jiao tang bao gu zhu fa jian dan,DIYbi jie wai jia qian ping zu ji bei! | korpus-besar |
| 1729 | YAMI项目组成员小雅相信,“创新就是把没人看到过,或者是别人看似不重要的事情,通过自己的工作,让大家认识到它的重要性。 | YAMIxiang mu zu cheng yuan xiao ya xiang xin,“chuang xin jiu shi ba mei ren kan dao guo,huo zhe shi bie ren kan shi bu zhong yao de shi qing,tong guo zi ji de gong zuo,rang da jia ren shi dao ta de zhong yao xing。 | korpus-besar |
| 1730 | Y China，由名廚嚴（Martin Yan）共同擁有。 | Y China,you ming chu yan(Martin Yan)gong tong yong you。 | korpus-besar |
| 1731 | Yelp表示，如果某家商家希望退出，需要先認領其募款頁面，然後才能將其刪除。 | Yelpbiao shi,ru guo mou jia shang jia xi wang tui chu,xu yao xian ren ling qi mu kuan ye mian,ran hou cai neng jiang qi shan chu。 | korpus-besar |
| 1732 | YouTube会自动播放下一个推荐视频，更不用说无休止的Facebook和Twitter滚动。 | YouTubehui zi dong bo fang xia yi ge tui jian shi pin,geng bu yong shuo wu xiu zhi deFacebookheTwittergun dong。 | korpus-besar |
| 1733 | YouTube加強限制QAnon內容。 | YouTubejia qiang xian zhiQAnonnei rong。 | korpus-besar |
| 1734 | Grossman School of Medicine)的塞琳·冈德博士(Dr. | Grossman School of Medicine)de sai lin·gang de bo shi(Dr. | korpus-besar |
| 1735 | Yuzu的麻婆豆腐豆腐是一整塊，湯汁浸在豆腐裡面，保證外賣送到時菜不會「一塌糊塗」，而這道菜的名字也不再是麻婆豆腐，而是新鮮又貼切的「tofu steak」（豆腐排）。 | Yuzude ma po dou fu dou fu shi yi zheng kuai,tang zhi jin zai dou fu li mian,bao zheng wai mai song dao shi cai bu hui「yi ta hu tu」,er zhe dao cai de ming zi ye bu zai shi ma po dou fu,er shi xin xian you tie qie de「tofu steak」(dou fu pai)。 | korpus-besar |
| 1736 | Yu預約時間，將物資放置在指定收集點的盒子內，收集點備有面巾紙和免洗淨手液供捐贈者使用，整個捐贈過程採用「無接觸交接」。 | Yuyu yue shi jian,jiang wu zi fang zhi zai zhi ding shou ji dian de he zi nei,shou ji dian bei you mian jin zhi he mian xi jing shou ye gong juan zeng zhe shi yong,zheng ge juan zeng guo cheng cai yong「wu jie chu jiao jie」。 | korpus-besar |
| 1737 | Yvonne並沒有反對該項目，只是表示已經聽取大家建議，表示會為大家繼續跟進，我們為此向Yvonne表達感謝。 | Yvonnebing mei you fan dui gai xiang mu,zhi shi biao shi yi jing ting qu da jia jian yi,biao shi hui wei da jia ji xu gen jin,wo men wei ci xiangYvonnebiao da gan xie。 | korpus-besar |
| 1738 | 忍唔住扭計，發出「奶音」喊聲，而抱住囡囡的秀惠依舊面尖尖，完全不似啱啱生完，一眾網民更大讚：「靚媽」、「生完BB，仲係咁瘦咁靚嘅」、「好快收身，仲好精神」等。 | ren wu zhu niu ji,fa chu「nai yin」han sheng,er bao zhu nan nan de xiu hui yi jiu mian jian jian,wan quan bu shi yan yan sheng wan,yi zhong wang min geng da zan:「jing ma」、「sheng wanBB,zhong xi gan shou gan jing kai」、「hao kuai shou shen,zhong hao jing shen」deng。 | korpus-besar |
| 1739 | Zak又建議所有iPhone用戶應立即把抖音程式更新至最新版本；更新前則須謹記使用抖音時，剪貼簿資料可能外洩。 | Zakyou jian yi suo youiPhoneyong hu ying li ji ba dou yin cheng shi geng xin zhi zui xin ban ben;geng xin qian ze xu jin ji shi yong dou yin shi,jian tie bu zi liao ke neng wai xie。 | korpus-besar |
| 1740 | ZecOps行政總裁亞伯拉罕（Zuk Avraham）表示，一個惡意程式至少從二〇一八年一月開始，就利用蘋果iOS作業系統的弱點。 | ZecOpsxing zheng zong cai ya bo la han(Zuk Avraham)biao shi,yi ge e yi cheng shi zhi shao cong er〇yi ba nian yi yue kai shi,jiu li yong ping guoiOSzuo ye xi tong de ruo dian。 | korpus-besar |
| 1741 | Zoe Mou、Claire Fu对本文有研究贡献。 | Zoe Mou、Claire Fudui ben wen you yan jiu gong xian。 | korpus-besar |
| 1742 | Zoom发言人说，公司的内部调查显示，靳新江为中国有关部门提供了个人用户数据。 | Zoomfa yan ren shuo,gong si de nei bu diao cha xian shi,jin xin jiang wei zhong guo you guan bu men ti gong le ge ren yong hu shu ju。 | korpus-besar |
| 1743 | Zoom在視訊和協作功能較優，近期受保安問題困擾，相信對Webex有利。 | Zoomzai shi xun he xie zuo gong neng jiao you,jin qi shou bao an wen ti kun rao,xiang xin duiWebexyou li。 | korpus-besar |
| 1744 | Zoom已在上周五证实了起诉的消息。 | Zoomyi zai shang zhou wu zheng shi le qi su de xiao xi。 | korpus-besar |
| 1745 | Zoom為近年增長迅速最快統一通信平台，具備免費版本；結合高清視訊、語音會議、電話、網絡研討會和聊天室、會議錄影等功能，尤其可在低頻寬下，仍保持極高清影像，也支援相當多客戶端。 | Zoomwei jin nian zeng zhang xun su zui kuai tong yi tong xin ping tai,ju bei mian fei ban ben;jie he gao qing shi xun、yu yin hui yi、dian hua、wang luo yan tao hui he liao tian shi、hui yi lu ying deng gong neng,you qi ke zai di pin kuan xia,reng bao chi ji gao qing ying xiang,ye zhi yuan xiang dang duo ke hu duan。 | korpus-besar |
| 1746 | Zoox抱負遠大，目標今年開發出全自動駕駛車，但近來Zoox一直無法順利募集到資金。 | Zooxbao fu yuan da,mu biao jin nian kai fa chu quan zi dong jia shi che,dan jin laiZooxyi zhi wu fa shun li mu ji dao zi jin。 | korpus-besar |
| 1747 | Z舰队也就是防守新加坡的海军全部主力。 | Zjian dui ye jiu shi fang shou xin jia po de hai jun quan bu zhu li。 | korpus-besar |
| 1748 | 一一年起提供總樓面面積寬免，鼓勵發展商在新建樓宇的私人停車場配備電動車充電裝置的基本設施；並會列明需提供的電動車位數量等，以推動電動車普及化。 | yi yi nian qi ti gong zong lou mian mian ji kuan mian,gu li fa zhan shang zai xin jian lou yu de si ren ting che chang pei bei dian dong che chong dian zhuang zhi de ji ben she shi;bing hui lie ming xu ti gong de dian dong che wei shu liang deng,yi tui dong dian dong che pu ji hua。 | korpus-besar |
| 1749 | 一下监，就有同志告诉乔信明，方志敏也在这里。 | yi xia jian,jiu you tong zhi gao su qiao xin ming,fang zhi min ye zai zhe li。 | korpus-besar |
| 1750 | 一下车，他便马不停蹄地投入到工作中，向民众宣传新型冠状病毒的危害和疫情防控知识、政策，劝导群众不聚会、不串门、戴口罩、勤洗手，排查湖北籍车辆和近期往返湖北人员情况，联合医护人员上门开展检查… | yi xia che,ta bian ma bu ting ti di tou ru dao gong zuo zhong,xiang min zhong xuan chuan xin xing guan zhuang bing du de wei hai he yi qing fang kong zhi shi、zheng ce,quan dao qun zhong bu ju hui、bu chuan men、dai kou zhao、qin xi shou,pai cha hu bei ji che liang he jin qi wang fan hu bei ren yuan qing kuang,lian he yi hu ren yuan shang men kai zhan jian cha... | korpus-besar |
| 1751 | 一不怕苦、二不怕死，敢于斗争、敢于胜利，是人民军队血性胆魄的生动写照，是战胜各种艰难险阻的成功法宝。 | yi bu pa ku、er bu pa si,gan yu dou zheng、gan yu sheng li,shi ren min jun dui xue xing dan po de sheng dong xie zhao,shi zhan sheng ge zhong jian nan xian zu de cheng gong fa bao。 | korpus-besar |
| 1752 | 一丛萱草，数竿修竹，数叶芭蕉。 | yi cong xuan cao,shu gan xiu zhu,shu ye ba jiao。 | korpus-besar |
| 1753 | 一丝一粒，我之名节；一厘一毫，民之脂膏。 | yi si yi li,wo zhi ming jie;yi li yi hao,min zhi zhi gao。 | korpus-besar |
| 1754 | “一个上午又花掉几百块，不过产品品质有保障，选择空间大，关键价格还不贵，机会难得。 | “yi ge shang wu you hua diao ji bai kuai,bu guo chan pin pin zhi you bao zhang,xuan ze kong jian da,guan jian jia ge hai bu gui,ji hui nan de。 | korpus-besar |
| 1755 | 一个上海知青遗留在黑土上的孩子所写，她经历坎坷，此文是她的真实感受，的确是有隐情不便明喻。 | yi ge shang hai zhi qing yi liu zai hei tu shang de hai zi suo xie,ta jing li kan ke,ci wen shi ta de zhen shi gan shou,di que shi you yin qing bu bian ming yu。 | korpus-besar |
| 1756 | 一个不图私利,不图清福,只图为社会、为人民多做贡献,为共产主义理想而奋斗的人,在领导岗位上,即使工作苦些、累些,他的心里也是充实的,这种充实感对他来说就是一种无穷的乐趣。 | yi ge bu tu si li,bu tu qing fu,zhi tu wei she hui、wei ren min duo zuo gong xian,wei gong chan zhu yi li xiang er fen dou de ren,zai ling dao gang wei shang,ji shi gong zuo ku xie、lei xie,ta de xin li ye shi chong shi de,zhe zhong chong shi gan dui ta lai shuo jiu shi yi zhong wu qiong de le qu。 | korpus-besar |
| 1757 | 一个不知来自何处的人，随身只有一小笔钱，还有一种强大得不可思议的感召力。 | yi ge bu zhi lai zi he chu de ren,sui shen zhi you yi xiao bi qian,hai you yi zhong qiang da de bu ke si yi de gan zhao li。 | korpus-besar |
| 1758 | 一个世纪以来，我们（西方国家）花了很大的力气，做了非常复杂的工作，建立起一个复杂的宣传体系。 | yi ge shi ji yi lai,wo men(xi fang guo jia)hua le hen da de li qi,zuo le fei chang fu za de gong zuo,jian li qi yi ge fu za de xuan chuan ti xi。 | korpus-besar |
| 1759 | 一个业务骨干，一个能力超群的领导干部，违纪违法十几年，居然没有得到制止纠正，不得不让人深思反省。 | yi ge ye wu gu gan,yi ge neng li chao qun de ling dao gan bu,wei ji wei fa shi ji nian,ju ran mei you de dao zhi zhi jiu zheng,bu de bu rang ren shen si fan xing。 | korpus-besar |
| 1760 | 一个个普通的中国人，激荡起为家为国的英雄气魄。 | yi ge ge pu tong de zhong guo ren,ji dang qi wei jia wei guo de ying xiong qi po。 | korpus-besar |
| 1761 | 一个个生动故事，一声声“让我先上”，诠释了共产党员“平常时候看得出来、关键时刻站得出来、危急关头豁得出来”的优良作风，他们以实际行动践行了初心使命。 | yi ge ge sheng dong gu shi,yi sheng sheng“rang wo xian shang”,quan shi le gong chan dang yuan“ping chang shi hou kan de chu lai、guan jian shi ke zhan de chu lai、wei ji guan tou huo de chu lai”de you liang zuo feng,ta men yi shi ji xing dong jian xing le chu xin shi ming。 | korpus-besar |
| 1762 | 一个个红包，红彤彤，让群众心里高兴；一个个红包，沉甸甸，让群众生活更幸福。 | yi ge ge hong bao,hong tong tong,rang qun zhong xin li gao xing;yi ge ge hong bao,chen dian dian,rang qun zhong sheng huo geng xing fu。 | korpus-besar |
| 1763 | 一个个表面看起来温文儒雅的人，背地里却做着令人愤恨的事。 | yi ge ge biao mian kan qi lai wen wen ru ya de ren,bei di li que zuo zhe ling ren fen hen de shi。 | korpus-besar |
| 1764 | 一个个角色便是一段段人生，赵浩闳用自己的角色塑造能力为人物形象注入灵魂，带观众入戏，带自己出戏，让人看到其扎实的演技的同时，更展现出了极强的可塑性。 | yi ge ge jue se bian shi yi duan duan ren sheng,zhao hao hong yong zi ji de jue se su zao neng li wei ren wu xing xiang zhu ru ling hun,dai guan zhong ru xi,dai zi ji chu xi,rang ren kan dao qi zha shi de yan ji de tong shi,geng zhan xian chu le ji qiang de ke su xing。 | korpus-besar |
| 1765 | 一个个车间，连空气都是严谨的，车、铣、钳、磨、镗各工种一齐上阵；模具、齿轮、涡轮及不规则的零部件，整整齐齐摆放在工架上；机器飞转，一刀一刀如雕刻艺术精品。 | yi ge ge che jian,lian kong qi dou shi yan jin de,che、xi、qian、mo、tang ge gong zhong yi qi shang zhen;mu ju、chi lun、wo lun ji bu gui ze de ling bu jian,zheng zheng qi qi bai fang zai gong jia shang;ji qi fei zhuan,yi dao yi dao ru diao ke yi shu jing pin。 | korpus-besar |
| 1766 | 一个中国原则是中美关系的政治基础。 | yi ge zhong guo yuan ze shi zhong mei guan xi de zheng zhi ji chu。 | korpus-besar |
| 1767 | 一个义举，就这样通过微信跨越海洋，穿越国界，得到响应，迅速执行。 | yi ge yi ju,jiu zhe yang tong guo wei xin kua yue hai yang,chuan yue guo jie,de dao xiang ying,xun su zhi xing。 | korpus-besar |
| 1768 | 一个乘务员说：“我们是把大家接回国，回家，有问题可以举手告诉我，我会全力帮你们解决。 | yi ge cheng wu yuan shuo:“wo men shi ba da jia jie hui guo,hui jia,you wen ti ke yi ju shou gao su wo,wo hui quan li bang ni men jie jue。 | korpus-besar |
| 1769 | 一个人一定要有理想，没有理想的人是可怕的， 也是可悲的。 | yi ge ren yi ding yao you li xiang,mei you li xiang de ren shi ke pa de, ye shi ke bei de。 | korpus-besar |
| 1770 | 一个人一旦开始拖延，就会陷入停滞不前的状态，在无声无息的状态下就毁掉了自己的人生。 | yi ge ren yi dan kai shi tuo yan,jiu hui xian ru ting zhi bu qian de zhuang tai,zai wu sheng wu xi de zhuang tai xia jiu hui diao le zi ji de ren sheng。 | korpus-besar |
| 1771 | 一个人为了实现自己的人生目标，体现自己的人生价值，暂时放弃一些物质上的享受，去追求让更多的人过上舒适幸福的生活，这种精神不仅让人尊敬，而且那种目标达成后的精神愉悦，是一般人所体验不到的，是超越物质的更高层次的精神满足和享受。 | yi ge ren wei le shi xian zi ji de ren sheng mu biao,ti xian zi ji de ren sheng jia zhi,zan shi fang qi yi xie wu zhi shang de xiang shou,qu zhui qiu rang geng duo de ren guo shang shu shi xing fu de sheng huo,zhe zhong jing shen bu jin rang ren zun jing,er qie na zhong mu biao da cheng hou de jing shen yu yue,shi yi ban ren suo ti yan bu dao de,shi chao yue wu zhi de geng gao ceng ci de jing shen man zu he xiang shou。 | korpus-besar |
| 1772 | 一个人也同样是如此，如果闭门读书，不经历任何磨难，与社会实践生活完全脱离，就不可能成为一个真正的人才。 | yi ge ren ye tong yang shi ru ci,ru guo bi men du shu,bu jing li ren he mo nan,yu she hui shi jian sheng huo wan quan tuo li,jiu bu ke neng cheng wei yi ge zhen zheng de ren cai。 | korpus-besar |
| 1773 | 一个人从孩提长到成人，外界对他的吸引了愈加增强，什么也挡不住他出走的脚步，外面的生活可能漂泊无定，奔波劳碌，五光十色，远方就像充满魔力的城堡，即使漂泊寂寞，他也只让蹒跚的脚步变坚定。 | yi ge ren cong hai ti zhang dao cheng ren,wai jie dui ta de xi yin le yu jia zeng qiang,shen me ye dang bu zhu ta chu zou de jiao bu,wai mian de sheng huo ke neng piao bo wu ding,ben bo lao lu,wu guang shi se,yuan fang jiu xiang chong man mo li de cheng bao,ji shi piao bo ji mo,ta ye zhi rang pan shan de jiao bu bian jian ding。 | korpus-besar |
| 1774 | 一个人即使没有能力拥有高尚，那也应该让自己拥有善良。 | yi ge ren ji shi mei you neng li yong you gao shang,na ye ying gai rang zi ji yong you shan liang。 | korpus-besar |
| 1775 | 一个人只有内心深处敬畏和尊重什么？ | yi ge ren zhi you nei xin shen chu jing wei he zun zhong shen me? | korpus-besar |
| 1776 | 一个人只有拥有正确的劳动价值观，才能真正理解劳动的内涵、本质和意义。 | yi ge ren zhi you yong you zheng que de lao dong jia zhi guan,cai neng zhen zheng li jie lao dong de nei han、ben zhi he yi yi。 | korpus-besar |
| 1777 | 一个人只有认识自己，不断改造自己才能有所进步，并一步步走向成功。 | yi ge ren zhi you ren shi zi ji,bu duan gai zao zi ji cai neng you suo jin bu,bing yi bu bu zou xiang cheng gong。 | korpus-besar |
| 1778 | 一个人，只要慢慢积蓄积累和梦想有关的知识和力量，当梦想的“流星雨”划过生命的时候，机遇就来了，梦想便有了蜕变，可以“破茧成蝶”。 | yi ge ren,zhi yao man man ji xu ji lei he meng xiang you guan de zhi shi he li liang,dang meng xiang de“liu xing yu”hua guo sheng ming de shi hou,ji yu jiu lai le,meng xiang bian you le tui bian,ke yi“po jian cheng die”。 | korpus-besar |
| 1779 | 一个人可以穷，但他的精神不能穷。 | yi ge ren ke yi qiong,dan ta de jing shen bu neng qiong。 | korpus-besar |
| 1780 | 一个人听歌，一个人看电影，一个人走陌生的路。 | yi ge ren ting ge,yi ge ren kan dian ying,yi ge ren zou mo sheng de lu。 | korpus-besar |
| 1781 | 一个人在成长中会遇到诸多的困难和阻碍，特别是年轻的时候，他们的阅历有限、经验不足，往往又是感性使然。 | yi ge ren zai cheng zhang zhong hui yu dao zhu duo de kun nan he zu ai,te bie shi nian qing de shi hou,ta men de yue li you xian、jing yan bu zu,wang wang you shi gan xing shi ran。 | korpus-besar |
| 1782 | 一个人地位高低不重要，事业大小不重要，身份贵贱不重要，重要的是内心的修养，还有大气的品行。 | yi ge ren di wei gao di bu zhong yao,shi ye da xiao bu zhong yao,shen fen gui jian bu zhong yao,zhong yao de shi nei xin de xiu yang,hai you da qi de pin xing。 | korpus-besar |
| 1783 | 一个人如果不通过读书学习，掌握方方面面的知识，就谈不上有智慧的启迪。 | yi ge ren ru guo bu tong guo du shu xue xi,zhang wo fang fang mian mian de zhi shi,jiu tan bu shang you zhi hui de qi di。 | korpus-besar |
| 1784 | 一个人如果整天在热闹的交往中而从未独处过，就缺少了对于自己所见所闻的整合和消化过程，那么他的思维肯定是混乱的，而这种无序的状态会导致恶性循环。 | yi ge ren ru guo zheng tian zai re nao de jiao wang zhong er cong wei du chu guo,jiu que shao le dui yu zi ji suo jian suo wen de zheng he he xiao hua guo cheng,na me ta de si wei ken ding shi hun luan de,er zhe zhong wu xu de zhuang tai hui dao zhi e xing xun huan。 | korpus-besar |
| 1785 | 一个人如果没有正确的价值观，就无法获得幸福的人生。 | yi ge ren ru guo mei you zheng que de jia zhi guan,jiu wu fa huo de xing fu de ren sheng。 | korpus-besar |
| 1786 | 一个人如果没有进取心，就会终生碌碌无为。 | yi ge ren ru guo mei you jin qu xin,jiu hui zhong sheng lu lu wu wei。 | korpus-besar |
| 1787 | 一个人如果连早起都做不到，你还指望他这一天能做些什么呢？ | yi ge ren ru guo lian zao qi dou zuo bu dao,ni hai zhi wang ta zhe yi tian neng zuo xie shen me ne? | korpus-besar |
| 1788 | 一个人是不是值钱，有一个转折点。 | yi ge ren shi bu shi zhi qian,you yi ge zhuan zhe dian。 | korpus-besar |
| 1789 | 一个人有高远的目标追求和广博的视野格局固然重要，但不能好高骛远、眼高手低，否则目标蓝图只能成为“空中楼阁”。 | yi ge ren you gao yuan de mu biao zhui qiu he guang bo de shi ye ge ju gu ran zhong yao,dan bu neng hao gao wu yuan、yan gao shou di,fou ze mu biao lan tu zhi neng cheng wei“kong zhong lou ge”。 | korpus-besar |
| 1790 | 一个人淋雨，一个人流泪，一个人看完余生的风景。 | yi ge ren lin yu,yi ge ren liu lei,yi ge ren kan wan yu sheng de feng jing。 | korpus-besar |
| 1791 | 一个人的一生，自会有一些三心二意的困惑，奔忙在四季的岁月里，必须去应对那些五花八门的事情，纵然是六根清静，也难于压抑那七上八下的忐忑与不安，思绪丝丝缠绕，滋味九曲回肠，十有八九都会要经过，世界再大，大不过一颗心；走得再远，远不过一场梦。 | yi ge ren de yi sheng,zi hui you yi xie san xin er yi de kun huo,ben mang zai si ji de sui yue li,bi xu qu ying dui na xie wu hua ba men de shi qing,zong ran shi liu gen qing jing,ye nan yu ya yi na qi shang ba xia de tan te yu bu an,si xu si si chan rao,zi wei jiu qu hui chang,shi you ba jiu dou hui yao jing guo,shi jie zai da,da bu guo yi ke xin;zou de zai yuan,yuan bu guo yi chang meng。 | korpus-besar |
| 1792 | 一个人的品德修养是多年积累形成的，也是一个人的精气神所在。 | yi ge ren de pin de xiu yang shi duo nian ji lei xing cheng de,ye shi yi ge ren de jing qi shen suo zai。 | korpus-besar |
| 1793 | 一个人的孤独是很廉价、无趣、枯燥的。 | yi ge ren de gu du shi hen lian jia、wu qu、ku zao de。 | korpus-besar |
| 1794 | 一个人的工资养房，一个人的工资养家。 | yi ge ren de gong zi yang fang,yi ge ren de gong zi yang jia。 | korpus-besar |
| 1795 | 一个人的心量大小跟什么有关？ | yi ge ren de xin liang da xiao gen shen me you guan? | korpus-besar |
| 1796 | 一个人的成长过程，恰似蝴蝶破茧的过程，在痛苦的挣扎中，意志得到锻炼，力量得到加强，心智得到提高，生命在痛苦中得到升华。 | yi ge ren de cheng zhang guo cheng,qia si hu die po jian de guo cheng,zai tong ku de zheng zha zhong,yi zhi de dao duan lian,li liang de dao jia qiang,xin zhi de dao ti gao,sheng ming zai tong ku zhong de dao sheng hua。 | korpus-besar |
| 1797 | 一个人的旅途，脚下的那条陌生的路，带来的只有意外。 | yi ge ren de lv tu,jiao xia de na tiao mo sheng de lu,dai lai de zhi you yi wai。 | korpus-besar |
| 1798 | 一个人的生命是可宝贵的，但是一代的真理更可宝贵，生命牺牲了而真理昭然于天下，这死是值得的。 | yi ge ren de sheng ming shi ke bao gui de,dan shi yi dai de zhen li geng ke bao gui,sheng ming xi sheng le er zhen li zhao ran yu tian xia,zhe si shi zhi de de。 | korpus-besar |
| 1799 | 一个人的生活如果要依赖于心情，他一定也是善变的，他的人生会像断了线的风筝，随风摇摆，无法自拔。 | yi ge ren de sheng huo ru guo yao yi lai yu xin qing,ta yi ding ye shi shan bian de,ta de ren sheng hui xiang duan le xian de feng zheng,sui feng yao bai,wu fa zi ba。 | korpus-besar |
| 1800 | 一个人的累，大多数时候，并非真的是生活造成的，而是自己给自己强加的。 | yi ge ren de lei,da duo shu shi hou,bing fei zhen de shi sheng huo zao cheng de,er shi zi ji gei zi ji qiang jia de。 | korpus-besar |
| 1801 | 一个人的见识和格局，犹如二龙戏珠，两者相辅相成，决定了人的成就。 | yi ge ren de jian shi he ge ju,you ru er long xi zhu,liang zhe xiang fu xiang cheng,jue ding le ren de cheng jiu。 | korpus-besar |
| 1802 | 一个人给别人的第一印象往往是他的仪表，只有当你觉得他的仪表得体了之后，你才会有想深入了解他的想法。 | yi ge ren gei bie ren de di yi yin xiang wang wang shi ta de yi biao,zhi you dang ni jue de ta de yi biao de ti le zhi hou,ni cai hui you xiang shen ru liao jie ta de xiang fa。 | korpus-besar |
| 1803 | 一个人若要有所作为，就必须同对手竞争并超越对手。 | yi ge ren ruo yao you suo zuo wei,jiu bi xu tong dui shou jing zheng bing chao yue dui shou。 | korpus-besar |
| 1804 | 一个人蒙面人一剑刺到曹锦辉的身上，他当即躺倒在地上。 | yi ge ren meng mian ren yi jian ci dao cao jin hui de shen shang,ta dang ji tang dao zai di shang。 | korpus-besar |
| 1805 | 一个人表面越完美，背后就隐藏着比常人更多的阴暗面，就如迎着阳光的大树，枝叶越庞大，下面的阴影就越多。 | yi ge ren biao mian yue wan mei,bei hou jiu yin cang zhe bi chang ren geng duo de yin an mian,jiu ru ying zhe yang guang de da shu,zhi ye yue pang da,xia mian de yin ying jiu yue duo。 | korpus-besar |
| 1806 | 一个人要有所成就，就必须要接受失败，忍受失败的折磨，在失败中磨砺自己、丰富自己、完善自己，使自己更加有力量，使自己的内心更加强大。 | yi ge ren yao you suo cheng jiu,jiu bi xu yao jie shou shi bai,ren shou shi bai de zhe mo,zai shi bai zhong mo li zi ji、feng fu zi ji、wan shan zi ji,shi zi ji geng jia you li liang,shi zi ji de nei xin geng jia qiang da。 | korpus-besar |
| 1807 | 一个人要赢得另一个人很容易，那就是学着吃亏。 | yi ge ren yao ying de ling yi ge ren hen rong yi,na jiu shi xue zhe chi kui。 | korpus-besar |
| 1808 | 一个企业要实现管理创新、技术创新、服务创新、产品创新，企业家的胆识、魄力与担当是必不可少的。 | yi ge qi ye yao shi xian guan li chuang xin、ji shu chuang xin、fu wu chuang xin、chan pin chuang xin,qi ye jia de dan shi、po li yu dan dang shi bi bu ke shao de。 | korpus-besar |
| 1809 | 一个伟大的政党总是善于在回望来路中，不断推动自我革命、汲取奋进勇气、激扬前行动力。 | yi ge wei da de zheng dang zong shi shan yu zai hui wang lai lu zhong,bu duan tui dong zi wo ge ming、ji qu fen jin yong qi、ji yang qian xing dong li。 | korpus-besar |
| 1810 | 一个伟大的母亲就是一个家的价值观的体现；中华民族正是因为这些伟大的母亲而变得不可战胜！ | yi ge wei da de mu qin jiu shi yi ge jia de jia zhi guan de ti xian;zhong hua min zu zheng shi yin wei zhe xie wei da de mu qin er bian de bu ke zhan sheng! | korpus-besar |
| 1811 | 一个传令兵问他：“你缴枪这么爽快呀，不怕红军？ | yi ge chuan ling bing wen ta:“ni jiao qiang zhe me shuang kuai ya,bu pa hong jun? | korpus-besar |
| 1812 | 一个依靠传统农业勉强度日的贫困村，一场洪水把农户冲得一贫如洗，一穷到底。 | yi ge yi kao chuan tong nong ye mian qiang du ri de pin kun cun,yi chang hong shui ba nong hu chong de yi pin ru xi,yi qiong dao di。 | korpus-besar |
| 1813 | 一个充满趣味的新系统即将到来。 | yi ge chong man qu wei de xin xi tong ji jiang dao lai。 | korpus-besar |
| 1814 | 一个党员，一旦思想建设上有一丝一毫的动摇，那么就会有一个不定时的炸弹，随时都会让其跌入深渊。 | yi ge dang yuan,yi dan si xiang jian she shang you yi si yi hao de dong yao,na me jiu hui you yi ge bu ding shi de zha dan,sui shi dou hui rang qi die ru shen yuan。 | korpus-besar |
| 1815 | 一个党员就是一面旗帜，一个支部就是一个堡垒。 | yi ge dang yuan jiu shi yi mian qi zhi,yi ge zhi bu jiu shi yi ge bao lei。 | korpus-besar |
| 1816 | 一个关于这项服务的官方问答页面称，一个人如果与感染者有过接触、到过病毒热点地区，或在注册表格中报告有症状出现，都可能得到黄码或红码。 | yi ge guan yu zhe xiang fu wu de guan fang wen da ye mian cheng,yi ge ren ru guo yu gan ran zhe you guo jie chu、dao guo bing du re dian di qu,huo zai zhu ce biao ge zhong bao gao you zheng zhuang chu xian,dou ke neng de dao huang ma huo hong ma。 | korpus-besar |
| 1817 | 一个内心强大的人，多半是真正有思想的人，而真正有思想的人，必然是内心强大的人。 | yi ge nei xin qiang da de ren,duo ban shi zhen zheng you si xiang de ren,er zhen zheng you si xiang de ren,bi ran shi nei xin qiang da de ren。 | korpus-besar |
| 1818 | 一个刚刚上小学的孩子不解，可以理解. | yi ge gang gang shang xiao xue de hai zi bu jie,ke yi li jie. | korpus-besar |
| 1819 | 一个动作做得稍不合乎要求，就要重做十几次，直到完全合乎要求为止。 | yi ge dong zuo zuo de shao bu he hu yao qiu,jiu yao zhong zuo shi ji ci,zhi dao wan quan he hu yao qiu wei zhi。 | korpus-besar |
| 1820 | 一个单位和部门，如果重用那些弄虚作假、拉帮结派、投机取巧的人，就必然会挫伤广大党员干部工作的积极性，败坏党风政风。 | yi ge dan wei he bu men,ru guo zhong yong na xie nong xu zuo jia、la bang jie pai、tou ji qu qiao de ren,jiu bi ran hui cuo shang guang da dang yuan gan bu gong zuo de ji ji xing,bai huai dang feng zheng feng。 | korpus-besar |
| 1821 | 一个单位里，“一团和气”之下必然是“一潭死水”，无人负责无人担当，结果就是错失发展机遇、损害群众利益。 | yi ge dan wei li,“yi tuan he qi”zhi xia bi ran shi“yi tan si shui”,wu ren fu ze wu ren dan dang,jie guo jiu shi cuo shi fa zhan ji yu、sun hai qun zhong li yi。 | korpus-besar |
| 1822 | 一个“危”字，彰显了非有胆有识无私无畏者不能充此任，这也正是当代纪检监察人员所应秉承的担当。 | yi ge“wei”zi,zhang xian le fei you dan you shi wu si wu wei zhe bu neng chong ci ren,zhe ye zheng shi dang dai ji jian jian cha ren yuan suo ying bing cheng de dan dang。 | korpus-besar |
| 1823 | 一个叫阿旺的苗族老乡家里，住着一个红军伤员。 | yi ge jiao a wang de miao zu lao xiang jia li,zhu zhe yi ge hong jun shang yuan。 | korpus-besar |
| 1824 | 一个可以提炼出来的共性是，出现厕纸抢购的地区或国家，通常经济较为发达，同时，当地的卫生条件较好、卫生习惯也更为谨慎。 | yi ge ke yi ti lian chu lai de gong xing shi,chu xian ce zhi qiang gou de di qu huo guo jia,tong chang jing ji jiao wei fa da,tong shi,dang di de wei sheng tiao jian jiao hao、wei sheng xi guan ye geng wei jin shen。 | korpus-besar |
| 1825 | 一个品质低劣的人，越有钱，越会喜新厌旧。 | yi ge pin zhi di lie de ren,yue you qian,yue hui xi xin yan jiu。 | korpus-besar |
| 1826 | 一个善于承受、能够承受的人，人生的步履往往显得沉稳，但人生却因此丰富和深厚。 | yi ge shan yu cheng shou、neng gou cheng shou de ren,ren sheng de bu lv wang wang xian de chen wen,dan ren sheng que yin ci feng fu he shen hou。 | korpus-besar |
| 1827 | 一个嘴上不饶人，喜欢在嘴上占便宜的人，一定是个自私自利的人。 | yi ge zui shang bu rao ren,xi huan zai zui shang zhan pian yi de ren,yi ding shi ge zi si zi li de ren。 | korpus-besar |
| 1828 | 一个因爱而生的人，注定会为爱而死，为感恩而活着。 | yi ge yin ai er sheng de ren,zhu ding hui wei ai er si,wei gan en er huo zhe。 | korpus-besar |
| 1829 | 一个团队就是一个团结有爱的大家庭。 | yi ge tuan dui jiu shi yi ge tuan jie you ai de da jia ting。 | korpus-besar |
| 1830 | 一个国家、一个民族对节俭和浪费的态度，折射出其价值标准和文明程度，昭示着这个国家和民族的发展前景。 | yi ge guo jia、yi ge min zu dui jie jian he lang fei de tai du,zhe she chu qi jia zhi biao zhun he wen ming cheng du,zhao shi zhe zhe ge guo jia he min zu de fa zhan qian jing。 | korpus-besar |
| 1831 | 一个国家不能没有脊梁，邱少云、黄继光这些英雄就是我们的脊梁。 | yi ge guo jia bu neng mei you ji liang,qiu shao yun、huang ji guang zhe xie ying xiong jiu shi wo men de ji liang。 | korpus-besar |
| 1832 | 一个国家军事力量的增长给本国带来了安全感，但是给其他国家带来了不安全感。 | yi ge guo jia jun shi li liang de zeng zhang gei ben guo dai lai le an quan gan,dan shi gei qi ta guo jia dai lai le bu an quan gan。 | korpus-besar |
| 1833 | 一个国家，始终能将人民的幸福摆在首位，国家才能发展得越来越强大，人民的日子才能越过越红火。 | yi ge guo jia,shi zhong neng jiang ren min de xing fu bai zai shou wei,guo jia cai neng fa zhan de yue lai yue qiang da,ren min de ri zi cai neng yue guo yue hong huo。 | korpus-besar |
| 1834 | 一个国家的文化软实力，从根本上说，取决于其核心价值观的生命力、凝聚力、感召力。 | yi ge guo jia de wen hua ruan shi li,cong gen ben shang shuo,qu jue yu qi he xin jia zhi guan de sheng ming li、ning ju li、gan zhao li。 | korpus-besar |
| 1835 | 一个国家选择什么样的领导方式要根据这个国家的特点来定。 | yi ge guo jia xuan ze shen me yang de ling dao fang shi yao gen ju zhe ge guo jia de te dian lai ding。 | korpus-besar |
| 1836 | 一个地区的本土人才对地区情况了解并且有深厚的感情，就地培育一批“金字塔”塔尖上的“领军”人才，就地培育一批“卡脖子”领域的“中枢”人才，就地“育人”才是解决人才紧缺的重要举措。 | yi ge di qu de ben tu ren cai dui di qu qing kuang liao jie bing qie you shen hou de gan qing,jiu di pei yu yi pi“jin zi ta”ta jian shang de“ling jun”ren cai,jiu di pei yu yi pi“qia bo zi”ling yu de“zhong shu”ren cai,jiu di“yu ren”cai shi jie jue ren cai jin que de zhong yao ju cuo。 | korpus-besar |
| 1837 | 一个地方政治生态好不好，最关键是要正风肃纪抓得好不好。 | yi ge di fang zheng zhi sheng tai hao bu hao,zui guan jian shi yao zheng feng su ji zhua de hao bu hao。 | korpus-besar |
| 1838 | 一个城市，如果上层管理者能始终和人民群众站在一起，它就不会乱，就会变得有序。 | yi ge cheng shi,ru guo shang ceng guan li zhe neng shi zhong he ren min qun zhong zhan zai yi qi,ta jiu bu hui luan,jiu hui bian de you xu。 | korpus-besar |
| 1839 | 一个城市的温度就在于它如何对待城市中每一个角落中的群众，一项政策的好坏也在于它能否涉及到更多弱势群体的利益，一项技术的好坏也在于它能否最大限度的服务于更多人，一个办事员素质的高低就在于他能否灵活悉心地对待每一位办事者。 | yi ge cheng shi de wen du jiu zai yu ta ru he dui dai cheng shi zhong mei yi ge jiao luo zhong de qun zhong,yi xiang zheng ce de hao huai ye zai yu ta neng fou she ji dao geng duo ruo shi qun ti de li yi,yi xiang ji shu de hao huai ye zai yu ta neng fou zui da xian du de fu wu yu geng duo ren,yi ge ban shi yuan su zhi de gao di jiu zai yu ta neng fou ling huo xi xin di dui dai mei yi wei ban shi zhe。 | korpus-besar |
| 1840 | 一个基本的道理：无论喊着“顾客是上帝”还是“人民的列车”，都不能随意侵犯服务行业从业人员的权利，对其进行言语伤害和行为伤害。 | yi ge ji ben de dao li:wu lun han zhe“gu ke shi shang di”hai shi“ren min de lie che”,dou bu neng sui yi qin fan fu wu hang ye cong ye ren yuan de quan li,dui qi jin xing yan yu shang hai he xing wei shang hai。 | korpus-besar |
| 1841 | 一个多星期以来，当地商业性捕捞龙虾渔民与土著人渔民发生了激烈的暴力冲突。 | yi ge duo xing qi yi lai,dang di shang ye xing bu lao long xia yu min yu tu zhu ren yu min fa sheng le ji lie de bao li chong tu。 | korpus-besar |
| 1842 | 一个多月前，他们从祖国各地火速赶到被新冠肺炎疫情笼罩的武汉，奔赴定点医院、方舱等各个战场，心里只有沉重。 | yi ge duo yue qian,ta men cong zu guo ge di huo su gan dao bei xin guan fei yan yi qing long zhao de wu han,ben fu ding dian yi yuan、fang cang deng ge ge zhan chang,xin li zhi you chen zhong。 | korpus-besar |
| 1843 | 一个多月前，他们无惧生死，慷慨出征。 | yi ge duo yue qian,ta men wu ju sheng si,kang kai chu zheng。 | korpus-besar |
| 1844 | 一个多月前，汝城县长洞村贫困户朱冬友正在蜂房收割蜂蜜，突然家里来了一群“陌生人”。 | yi ge duo yue qian,ru cheng xian zhang dong cun pin kun hu zhu dong you zheng zai feng fang shou ge feng mi,tu ran jia li lai le yi qun“mo sheng ren”。 | korpus-besar |
| 1845 | 一个多月后,在采访一线,我也面对党旗,举起右拳,成为一名预备党员。 | yi ge duo yue hou,zai cai fang yi xian,wo ye mian dui dang qi,ju qi you quan,cheng wei yi ming yu bei dang yuan。 | korpus-besar |
| 1846 | 一个多月时间内，餐饮、服饰美容、休闲娱乐、零售等各行业销售额明显增长。 | yi ge duo yue shi jian nei,can yin、fu shi mei rong、xiu xian yu le、ling shou deng ge hang ye xiao shou e ming xian zeng zhang。 | korpus-besar |
| 1847 | 一个多月来，我们投入了一场疫情防控的阻击战。 | yi ge duo yue lai,wo men tou ru le yi chang yi qing fang kong de zu ji zhan。 | korpus-besar |
| 1848 | 一个失去双亲的人说：父母在就是幸福。 | yi ge shi qu shuang qin de ren shuo:fu mu zai jiu shi xing fu。 | korpus-besar |
| 1849 | 一个女人打来电话，因为她的双亲在不同的医院，不得不两头跑让她快要崩溃。 | yi ge nv ren da lai dian hua,yin wei ta de shuang qin zai bu tong de yi yuan,bu de bu liang tou pao rang ta kuai yao beng kui。 | korpus-besar |
| 1850 | 一个女人若不懂得温柔那真的是一种悲哀。 | yi ge nv ren ruo bu dong de wen rou na zhen de shi yi zhong bei ai。 | korpus-besar |
| 1851 | 一个如果树敌多了，路就会越来越难走，慢慢的，也就无路可走了。 | yi ge ru guo shu di duo le,lu jiu hui yue lai yue nan zou,man man de,ye jiu wu lu ke zou le。 | korpus-besar |
| 1852 | 一个如此精致的小孩是不会说出去的，因为太脏了，自尊心往往是一根伤人伤己的针。 | yi ge ru ci jing zhi de xiao hai shi bu hui shuo chu qu de,yin wei tai zang le,zi zun xin wang wang shi yi gen shang ren shang ji de zhen。 | korpus-besar |
| 1853 | 一个婴儿需要来自各方的精心照顾才能长大，他需要在保持自身独立的先题条件下，在各方面融入他所身处的环境，又需要把他遇到的各种问题从大环境中单拿出来解决，这样反反复复，分分合合的走到了他生命的尽头——再次与大环境融合，重归混沌世界，重回大自然的怀抱，这就是“合”了。 | yi ge ying er xu yao lai zi ge fang de jing xin zhao gu cai neng zhang da,ta xu yao zai bao chi zi shen du li de xian ti tiao jian xia,zai ge fang mian rong ru ta suo shen chu de huan jing,you xu yao ba ta yu dao de ge zhong wen ti cong da huan jing zhong dan na chu lai jie jue,zhe yang fan fan fu fu,fen fen he he de zou dao le ta sheng ming de jin tou——zai ci yu da huan jing rong he,zhong gui hun dun shi jie,zhong hui da zi ran de huai bao,zhe jiu shi“he”le。 | korpus-besar |
| 1854 | 一个字，表达作者登楼远望所见情形。 | yi ge zi,biao da zuo zhe deng lou yuan wang suo jian qing xing。 | korpus-besar |
| 1855 | 一个家伙对我说：‘我们会再相见的。 | yi ge jia huo dui wo shuo:‘wo men hui zai xiang jian de。 | korpus-besar |
| 1856 | 一个对人伦和道德有信心的尘世，不必等到真相的抵临。 | yi ge dui ren lun he dao de you xin xin de chen shi,bu bi deng dao zhen xiang de di lin。 | korpus-besar |
| 1857 | 一个对人民尽心尽责的政党，自然能赢得人民的衷心拥护，激扬起众志成城的磅礴伟力。 | yi ge dui ren min jin xin jin ze de zheng dang,zi ran neng ying de ren min de zhong xin yong hu,ji yang qi zhong zhi cheng cheng de pang bo wei li。 | korpus-besar |
| 1858 | 一个封建官僚都有如此心怀，吾等虽是凡夫俗子，但受党教育多年，应常怀忧国忧民之心。 | yi ge feng jian guan liao dou you ru ci xin huai,wu deng sui shi fan fu su zi,dan shou dang jiao yu duo nian,ying chang huai you guo you min zhi xin。 | korpus-besar |
| 1859 | 一个将会改变长江天堑的宏图大计初步形成，龟山、蛇山再也不能锁住百舸穿流的黄金水道，将承担飞架南北的大桥任务，实现天堑变通途的历史重任。 | yi ge jiang hui gai bian chang jiang tian qian de hong tu da ji chu bu xing cheng,gui shan、she shan zai ye bu neng suo zhu bai ge chuan liu de huang jin shui dao,jiang cheng dan fei jia nan bei de da qiao ren wu,shi xian tian qian bian tong tu de li shi zhong ren。 | korpus-besar |
| 1860 | 一个小孩总是对别人发脾气，事后再去向他们道歉，别人却不一定会原谅他，他满怀疑惑，于是去问他父亲，他父亲就对他说以后再发脾气时，就在园子里钉一个木桩，如果向别人道歉后就拔掉这个木桩直到园子里不再有木桩。 | yi ge xiao hai zong shi dui bie ren fa pi qi,shi hou zai qu xiang ta men dao qian,bie ren que bu yi ding hui yuan liang ta,ta man huai yi huo,yu shi qu wen ta fu qin,ta fu qin jiu dui ta shuo yi hou zai fa pi qi shi,jiu zai yuan zi li ding yi ge mu zhuang,ru guo xiang bie ren dao qian hou jiu ba diao zhe ge mu zhuang zhi dao yuan zi li bu zai you mu zhuang。 | korpus-besar |
| 1861 | 一个小小的透明空，就是全部所见。 | yi ge xiao xiao de tou ming kong,jiu shi quan bu suo jian。 | korpus-besar |
| 1862 | 一个小男孩从草坪那边跑过来，我捡起皮球轻轻地扔了过去，小男孩稚嫩的喊了一声“谢谢叔叔”，抱着皮球跑开了。 | yi ge xiao nan hai cong cao ping na bian pao guo lai,wo jian qi pi qiu qing qing di reng le guo qu,xiao nan hai zhi nen de han le yi sheng“xie xie shu shu”,bao zhe pi qiu pao kai le。 | korpus-besar |
| 1863 | 一个干部提拔了，有时并不代表这个干部素质能力提高了，而一个干部素质能力的不断提高，提拔应该是合情合理、顺乎其然的事情。 | yi ge gan bu ti ba le,you shi bing bu dai biao zhe ge gan bu su zhi neng li ti gao le,er yi ge gan bu su zhi neng li de bu duan ti gao,ti ba ying gai shi he qing he li、shun hu qi ran de shi qing。 | korpus-besar |
| 1864 | 一个得到最多人点赞的答案是这样回答的：举个例子，当看到天边飞鸟，你会说：“落霞与孤鹜齐飞，秋水共长天一色。 | yi ge de dao zui duo ren dian zan de da an shi zhe yang hui da de:ju ge li zi,dang kan dao tian bian fei niao,ni hui shuo:“luo xia yu gu wu qi fei,qiu shui gong chang tian yi se。 | korpus-besar |
| 1865 | 一个懂得善待自己的人，一定要学会爱自己，宠自己。 | yi ge dong de shan dai zi ji de ren,yi ding yao xue hui ai zi ji,chong zi ji。 | korpus-besar |
| 1866 | 一个成熟的人能够掌握住自己快乐的钥匙，他不必期待别人使他快乐，反而能将快乐与幸福带给别人。 | yi ge cheng shu de ren neng gou zhang wo zhu zi ji kuai le de yao shi,ta bu bi qi dai bie ren shi ta kuai le,fan er neng jiang kuai le yu xing fu dai gei bie ren。 | korpus-besar |
| 1867 | 一个承认自己很傻，一个承认自己会骗，以平凡人之心度名人之腹，其实他们都是心理很强大的人。 | yi ge cheng ren zi ji hen sha,yi ge cheng ren zi ji hui pian,yi ping fan ren zhi xin du ming ren zhi fu,qi shi ta men dou shi xin li hen qiang da de ren。 | korpus-besar |
| 1868 | 一个把工作当事业的人，就能心无旁骛、专心致志，投入热情与精力，追求尽职尽责、尽善尽美；就能兢兢业业、埋头苦干，变困难和挫折为“垫脚石”，在攻坚克难中体味奋斗的乐趣；就能不计名利、甘于奉献，把自己的命运同国家和人民的利益紧密联系在一起，实现从“小我”到“大我”甚至“无我”的精神升华、人生跨越。 | yi ge ba gong zuo dang shi ye de ren,jiu neng xin wu pang wu、zhuan xin zhi zhi,tou ru re qing yu jing li,zhui qiu jin zhi jin ze、jin shan jin mei;jiu neng jing jing ye ye、mai tou ku gan,bian kun nan he cuo zhe wei“dian jiao shi”,zai gong jian ke nan zhong ti wei fen dou de le qu;jiu neng bu ji ming li、gan yu feng xian,ba zi ji de ming yun tong guo jia he ren min de li yi jin mi lian xi zai yi qi,shi xian cong“xiao wo”dao“da wo”shen zhi“wu wo”de jing shen sheng hua、ren sheng kua yue。 | korpus-besar |
| 1869 | 一个护士走进来，问她办了入院手续没？ | yi ge hu shi zou jin lai,wen ta ban le ru yuan shou xu mei? | korpus-besar |
| 1870 | 一个拥有自主创新能力的国家，才能傲立全球。 | yi ge yong you zi zhu chuang xin neng li de guo jia,cai neng ao li quan qiu。 | korpus-besar |
| 1871 | 一个按零售价卖，一个按批发价批发，你说批发价能高过零售价吗？ | yi ge an ling shou jia mai,yi ge an pi fa jia pi fa,ni shuo pi fa jia neng gao guo ling shou jia ma? | korpus-besar |
| 1872 | 一个支架、一台手机、一张嘴，就可以打造逛馆者围观等候的“爆款”打卡地。 | yi ge zhi jia、yi tai shou ji、yi zhang zui,jiu ke yi da zao guang guan zhe wei guan deng hou de“bao kuan”da ka di。 | korpus-besar |
| 1873 | “一个支部就是一个堡垒”。 | “yi ge zhi bu jiu shi yi ge bao lei”。 | korpus-besar |
| 1874 | 一个支部就是一座堡垒，一名党员就是一面旗帜，堡垒无声，却凝聚起强大力量，旗帜无言，却激起磅礴斗志。 | yi ge zhi bu jiu shi yi zuo bao lei,yi ming dang yuan jiu shi yi mian qi zhi,bao lei wu sheng,que ning ju qi qiang da li liang,qi zhi wu yan,que ji qi pang bo dou zhi。 | korpus-besar |
| 1875 | 一个政党也只有深深扎根在人民的土壤之中，才能焕发旺盛的生命力和强大的执行力。 | yi ge zheng dang ye zhi you shen shen zha gen zai ren min de tu rang zhi zhong,cai neng huan fa wang sheng de sheng ming li he qiang da de zhi xing li。 | korpus-besar |
| 1876 | 一个政党能不能长期执政，关键要看其与人民的关系。 | yi ge zheng dang neng bu neng chang qi zhi zheng,guan jian yao kan qi yu ren min de guan xi。 | korpus-besar |
| 1877 | 一个新成立的香港医务工作者工会周六投票决定下周举行罢工，以此向香港政府施压，要求当局禁止内地人士入境。 | yi ge xin cheng li de xiang gang yi wu gong zuo zhe gong hui zhou liu tou piao jue ding xia zhou ju xing ba gong,yi ci xiang xiang gang zheng fu shi ya,yao qiu dang ju jin zhi nei di ren shi ru jing。 | korpus-besar |
| 1878 | 一个时代有一个时代的文艺风貌，也有一个时代的独有的风景，更有代表了整个时代的文艺灵魂。 | yi ge shi dai you yi ge shi dai de wen yi feng mao,ye you yi ge shi dai de du you de feng jing,geng you dai biao le zheng ge shi dai de wen yi ling hun。 | korpus-besar |
| 1879 | 一个时代的落幕，总会有前朝的遗老遗少跳上舞台，为他们“欲做奴隶而不可得”的时代哭丧。 | yi ge shi dai de luo mu,zong hui you qian chao de yi lao yi shao tiao shang wu tai,wei ta men“yu zuo nu li er bu ke de”de shi dai ku sang。 | korpus-besar |
| 1880 | 一个明星可以因为一部作品红极一时，但是想要历久弥新还是要靠真才实学、努力付出、自我修养。 | yi ge ming xing ke yi yin wei yi bu zuo pin hong ji yi shi,dan shi xiang yao li jiu mi xin hai shi yao kao zhen cai shi xue、nu li fu chu、zi wo xiu yang。 | korpus-besar |
| 1881 | 一个明智和懂得勤俭节约的人，会为未来打算，他在自己处于好运气的时候，就会为将来可能降临到自己的家庭和自己身上的不幸遭遇做些提前准备;一个没有头脑的人，根本不会为将来着想，不会考虑到明日艰难的需要，他会疯狂地把全部收入都花光，挥金如土。 | yi ge ming zhi he dong de qin jian jie yue de ren,hui wei wei lai da suan,ta zai zi ji chu yu hao yun qi de shi hou,jiu hui wei jiang lai ke neng jiang lin dao zi ji de jia ting he zi ji shen shang de bu xing zao yu zuo xie ti qian zhun bei;yi ge mei you tou nao de ren,gen ben bu hui wei jiang lai zhuo xiang,bu hui kao lv dao ming ri jian nan de xu yao,ta hui feng kuang di ba quan bu shou ru dou hua guang,hui jin ru tu。 | korpus-besar |
| 1882 | 一个星期后，我在韶山养好伤就急急地北上追赶长征队。 | yi ge xing qi hou,wo zai shao shan yang hao shang jiu ji ji di bei shang zhui gan chang zheng dui。 | korpus-besar |
| 1883 | 一个星期天中午一点左右，我从学校附近的拆除旧房工地上干完活回校，遇上加过班的王宝善老师从大门出来。 | yi ge xing qi tian zhong wu yi dian zuo you,wo cong xue xiao fu jin de chai chu jiu fang gong di shang gan wan huo hui xiao,yu shang jia guo ban de wang bao shan lao shi cong da men chu lai。 | korpus-besar |
| 1884 | 一个星期过去，宸宇格外想念在武汉的表姐。 | yi ge xing qi guo qu,chen yu ge wai xiang nian zai wu han de biao jie。 | korpus-besar |
| 1885 | 一个是历史，从南越王开始，广州就一直在历史里跳荡，形成的广府文化，在南岭的庇护珠江的滋润下生生不息。 | yi ge shi li shi,cong nan yue wang kai shi,guang zhou jiu yi zhi zai li shi li tiao dang,xing cheng de guang fu wen hua,zai nan ling de bi hu zhu jiang de zi run xia sheng sheng bu xi。 | korpus-besar |
| 1886 | 一个是改革开放后，广州抓住了机遇，做实事，低调到一切的辉煌由无言的城市建筑去表达。 | yi ge shi gai ge kai fang hou,guang zhou zhua zhu le ji yu,zuo shi shi,di diao dao yi qie de hui huang you wu yan de cheng shi jian zhu qu biao da。 | korpus-besar |
| 1887 | 一个是新发现的，一个是十年前的。 | yi ge shi xin fa xian de,yi ge shi shi nian qian de。 | korpus-besar |
| 1888 | 一个是累，来回五里路；一个是碾米的时候手忙脚乱，怕大院子的人笑话。 | yi ge shi lei,lai hui wu li lu;yi ge shi nian mi de shi hou shou mang jiao luan,pa da yuan zi de ren xiao hua。 | korpus-besar |
| 1889 | 一个是脱贫攻坚战，一个是新冠肺炎防疫阻击战，动员大会将两场战役放在一起，考量的是全局全盘。 | yi ge shi tuo pin gong jian zhan,yi ge shi xin guan fei yan fang yi zu ji zhan,dong yuan da hui jiang liang chang zhan yi fang zai yi qi,kao liang de shi quan ju quan pan。 | korpus-besar |
| 1890 | 一个更为重要的问题在于：自己心目中的“翰墨丹青之美”（特定时代与个人趣味的“国画美”），究竟该朝哪个方向发展或致力，才是？ | yi ge geng wei zhong yao de wen ti zai yu:zi ji xin mu zhong de“han mo dan qing zhi mei”(te ding shi dai yu ge ren qu wei de“guo hua mei”),jiu jing gai chao na ge fang xiang fa zhan huo zhi li,cai shi? | korpus-besar |
| 1891 | 一个“曾”字，说尽多少美好往事，而今，却只能独自伤怀。 | yi ge“ceng”zi,shuo jin duo shao mei hao wang shi,er jin,que zhi neng du zi shang huai。 | korpus-besar |
| 1892 | 一个月后，一名美国记者称，“成都朋友圈里的笑话是，自从美国总领事馆关闭后，空气质量大为改善”——至少据中国政府发布的空气质量数据来看是这样。 | yi ge yue hou,yi ming mei guo ji zhe cheng,“cheng du peng you quan li de xiao hua shi,zi cong mei guo zong ling shi guan guan bi hou,kong qi zhi liang da wei gai shan”——zhi shao ju zhong guo zheng fu fa bu de kong qi zhi liang shu ju lai kan shi zhe yang。 | korpus-besar |
| 1893 | 一个月后，第一批由微信申办的老年优待证通过快递寄入市民家中。 | yi ge yue hou,di yi pi you wei xin shen ban de lao nian you dai zheng tong guo kuai di ji ru shi min jia zhong。 | korpus-besar |
| 1894 | 一个月苦死了，抓一次，一个月就白做了。 | yi ge yue ku si le,zhua yi ci,yi ge yue jiu bai zuo le。 | korpus-besar |
| 1895 | 一个有希望的民族不能没有英雄，一个有前途的国家不能没有先锋！ | yi ge you xi wang de min zu bu neng mei you ying xiong,yi ge you qian tu de guo jia bu neng mei you xian feng! | korpus-besar |
| 1896 | 一个有生活底蕴的制片人，对未来有向往，对作品有追求。 | yi ge you sheng huo di yun de zhi pian ren,dui wei lai you xiang wang,dui zuo pin you zhui qiu。 | korpus-besar |
| 1897 | 一个有道德的人，应当像大地那样宽广厚实，像大地那样承载万物和生长万物。 | yi ge you dao de de ren,ying dang xiang da di na yang kuan guang hou shi,xiang da di na yang cheng zai wan wu he sheng zhang wan wu。 | korpus-besar |
| 1898 | 一个民族的先进首先是精英的先进,精英的先进最显著的标志就是他们重视其人民的先进。 | yi ge min zu de xian jin shou xian shi jing ying de xian jin,jing ying de xian jin zui xian zhu de biao zhi jiu shi ta men zhong shi qi ren min de xian jin。 | korpus-besar |
| 1899 | 一个民族的崛起或复兴，常常与其民族精神的崛起和民族文化的复兴息息相关。 | yi ge min zu de jue qi huo fu xing,chang chang yu qi min zu jing shen de jue qi he min zu wen hua de fu xing xi xi xiang guan。 | korpus-besar |
| 1900 | 一个民族的智慧，一个国家的创造力，往往需要一些标志性的成果来证明，“探月工程”如是。 | yi ge min zu de zhi hui,yi ge guo jia de chuang zao li,wang wang xu yao yi xie biao zhi xing de cheng guo lai zheng ming,“tan yue gong cheng”ru shi。 | korpus-besar |
| 1901 | 一个没有老板的世界有吸引力，但并不是对每个人都有吸引力。 | yi ge mei you lao ban de shi jie you xi yin li,dan bing bu shi dui mei ge ren dou you xi yin li。 | korpus-besar |
| 1902 | 一个爱好恶作剧的朋友，在他赴柳枝姑娘的约会前，偷偷将他的行李带到长安，而李商隐不得不出发去追赶行李，因此错过了与柳枝姑娘的约会。 | yi ge ai hao e zuo ju de peng you,zai ta fu liu zhi gu niang de yue hui qian,tou tou jiang ta de xing li dai dao chang an,er li shang yin bu de bu chu fa qu zhui gan xing li,yin ci cuo guo le yu liu zhi gu niang de yue hui。 | korpus-besar |
| 1903 | 一个用生命追求过平等的民族，至少现在靠勤劳、智慧和能力风光起来的视线，感到那种辉煌过分耀眼。 | yi ge yong sheng ming zhui qiu guo ping deng de min zu,zhi shao xian zai kao qin lao、zhi hui he neng li feng guang qi lai de shi xian,gan dao na zhong hui huang guo fen yao yan。 | korpus-besar |
| 1904 | 一个由纳尔逊指挥，另一个由科林伍德指挥，后者对于他的战线具有完全的指挥权。 | yi ge you na er xun zhi hui,ling yi ge you ke lin wu de zhi hui,hou zhe dui yu ta de zhan xian ju you wan quan de zhi hui quan。 | korpus-besar |
| 1905 | 一个病人疫情期间从武汉一个方舱医院出院，新闻报道说，她很喜欢医院，住得还不想走了。 | yi ge bing ren yi qing qi jian cong wu han yi ge fang cang yi yuan chu yuan,xin wen bao dao shuo,ta hen xi huan yi yuan,zhu de hai bu xiang zou le。 | korpus-besar |
| 1906 | 一个看水的看见了那蓬荆棘，感觉有奇怪，就一锄头下去，把刺蓬勾上来了，一条泥鳅从刺蓬里钻了出来，已经长了一对龙角。 | yi ge kan shui de kan jian le na peng jing ji,gan jue you qi guai,jiu yi chu tou xia qu,ba ci peng gou shang lai le,yi tiao ni qiu cong ci peng li zuan le chu lai,yi jing zhang le yi dui long jiao。 | korpus-besar |
| 1907 | 一个真心爱你的男人，是忍不住一直不联系你的，或许还会想要一直黏着你。 | yi ge zhen xin ai ni de nan ren,shi ren bu zhu yi zhi bu lian xi ni de,huo xu hai hui xiang yao yi zhi nian zhuo ni。 | korpus-besar |
| 1908 | 一个真正值得去爱、也懂得回爱的人，自然会让爱情变得简单。 | yi ge zhen zheng zhi de qu ai、ye dong de hui ai de ren,zi ran hui rang ai qing bian de jian dan。 | korpus-besar |
| 1909 | 一个真正聪明的人，懂得藏锋守拙，如此不仅可以得到别人真正的认可，也能让自己急流勇退，明哲保身。 | yi ge zhen zheng cong ming de ren,dong de cang feng shou zhuo,ru ci bu jin ke yi de dao bie ren zhen zheng de ren ke,ye neng rang zi ji ji liu yong tui,ming zhe bao shen。 | korpus-besar |
| 1910 | 一个社会的学术道德风气，直接事关社会公共利益，社会公众有知情与监督的权利。 | yi ge she hui de xue shu dao de feng qi,zhi jie shi guan she hui gong gong li yi,she hui gong zhong you zhi qing yu jian du de quan li。 | korpus-besar |
| 1911 | 一个筷子容易断，一捆筷子难折断”的故事耳熟能详，“众人拾柴火焰高”的观念深入人心，不管是党组、党员、群众，都要着力补短板强弱项，只有不断的对症下药，才能成长得枝繁叶茂。 | yi ge kuai zi rong yi duan,yi kun kuai zi nan zhe duan”de gu shi er shu neng xiang,“zhong ren shi chai huo yan gao”de guan nian shen ru ren xin,bu guan shi dang zu、dang yuan、qun zhong,dou yao zhuo li bu duan ban qiang ruo xiang,zhi you bu duan de dui zheng xia yao,cai neng cheng zhang de zhi fan ye mao。 | korpus-besar |
| 1912 | 一个精致的钥匙链、一个存放硬币的卡通钱包、一本她渴望已久的新书、一条她一见倾心的丝巾. | yi ge jing zhi de yao shi lian、yi ge cun fang ying bi de ka tong qian bao、yi ben ta ke wang yi jiu de xin shu、yi tiao ta yi jian qing xin de si jin. | korpus-besar |
| 1913 | 一个经历着深刻转型的社会，有这样的道德困惑可以理解，但更应主动正视、积极引导。 | yi ge jing li zhe shen ke zhuan xing de she hui,you zhe yang de dao de kun huo ke yi li jie,dan geng ying zhu dong zheng shi、ji ji yin dao。 | korpus-besar |
| 1914 | 一个给老板开车的司机说，载老板去赌，等赌局结束，车换主了，回家连公司都换主了。 | yi ge gei lao ban kai che de si ji shuo,zai lao ban qu du,deng du ju jie shu,che huan zhu le,hui jia lian gong si dou huan zhu le。 | korpus-besar |
| 1915 | 一个老大爷拉着我的手，把一双“红军鞋”塞给我。 | yi ge lao da ye la zhe wo de shou,ba yi shuang“hong jun xie”sai gei wo。 | korpus-besar |
| 1916 | 一个老头在一个荒原生活了一辈子，他觉得再不进城去看一看就没机会了。 | yi ge lao tou zai yi ge huang yuan sheng huo le yi bei zi,ta jue de zai bu jin cheng qu kan yi kan jiu mei ji hui le。 | korpus-besar |
| 1917 | 一个老妈子居然为孩子指点着白背心说：“阿，阿，看呀！ | yi ge lao ma zi ju ran wei hai zi zhi dian zhe bai bei xin shuo:“a,a,kan ya! | korpus-besar |
| 1918 | 一个胆子大的小鬼说：“打土豪，分田地，为穷人服务，我看就不错。 | yi ge dan zi da de xiao gui shuo:“da tu hao,fen tian di,wei qiong ren fu wu,wo kan jiu bu cuo。 | korpus-besar |
| 1919 | 一个能够被立像建馆来纪念、缅怀的人，必有其伟大之处。 | yi ge neng gou bei li xiang jian guan lai ji nian、mian huai de ren,bi you qi wei da zhi chu。 | korpus-besar |
| 1920 | 一个脾气好、不懂拒绝的人很大程度上是界限感不强的人。 | yi ge pi qi hao、bu dong ju jue de ren hen da cheng du shang shi jie xian gan bu qiang de ren。 | korpus-besar |
| 1921 | 一个营销账号上传的视频总量动辄数万甚至数十万，背后是大量的抄袭搬运，“很多视频都被搬运烂了”。 | yi ge ying xiao zhang hao shang chuan de shi pin zong liang dong zhe shu wan shen zhi shu shi wan,bei hou shi da liang de chao xi ban yun,“hen duo shi pin dou bei ban yun lan le”。 | korpus-besar |
| 1922 | 一个“袁大头”你可以伸进袋子里随便抓，抓多少算多少，据说因他们的手特别大对方几次想后悔还不敢呢。 | yi ge“yuan da tou”ni ke yi shen jin dai zi li sui bian zhua,zhua duo shao suan duo shao,ju shuo yin ta men de shou te bie da dui fang ji ci xiang hou hui hai bu gan ne。 | korpus-besar |
| 1923 | 一个“袖章”是基层干部的名片，一只口罩是基层干部的防护，从街头到巷尾，从路口防控点到上户测体温，他们的足迹遍布千家万户。 | yi ge“xiu zhang”shi ji ceng gan bu de ming pian,yi zhi kou zhao shi ji ceng gan bu de fang hu,cong jie tou dao xiang wei,cong lu kou fang kong dian dao shang hu ce ti wen,ta men de zu ji bian bu qian jia wan hu。 | korpus-besar |
| 1924 | 一个说：“我这一辈子都不富足，只想吃饱了饭、睡足了觉就罢了。 | yi ge shuo:“wo zhe yi bei zi dou bu fu zu,zhi xiang chi bao le fan、shui zu le jue jiu ba le。 | korpus-besar |
| 1925 | 一个连的士兵纵队沿着通往龙山洞的干道上严肃而整齐地接近南桥面。 | yi ge lian de shi bing zong dui yan zhe tong wang long shan dong de gan dao shang yan su er zheng qi di jie jin nan qiao mian。 | korpus-besar |
| 1926 | 一个“酸”字，完全地将无情的铜人有情化了。 | yi ge“suan”zi,wan quan di jiang wu qing de tong ren you qing hua le。 | korpus-besar |
| 1927 | 一个重要原因，就是当时的中国国不富、军不强。 | yi ge zhong yao yuan yin,jiu shi dang shi de zhong guo guo bu fu、jun bu qiang。 | korpus-besar |
| 1928 | 一个重要的原因是：在其本土市场中靠互联网快速发财、数字业务飞速增长的日子可能就要结束。 | yi ge zhong yao de yuan yin shi:zai qi ben tu shi chang zhong kao hu lian wang kuai su fa cai、shu zi ye wu fei su zeng zhang de ri zi ke neng jiu yao jie shu。 | korpus-besar |
| 1929 | 一个银圆因为有“火耗”可以看做是一两银子——当时制银局就是那么规定的。 | yi ge yin yuan yin wei you“huo hao”ke yi kan zuo shi yi liang yin zi——dang shi zhi yin ju jiu shi na me gui ding de。 | korpus-besar |
| 1930 | 一个镜头，一个眼神，一个人，心仍悸动… | yi ge jing tou,yi ge yan shen,yi ge ren,xin reng ji dong... | korpus-besar |
| 1931 | 暧昧或许就是一些些的留白，空出大片的空间留给想象。 | ai mei huo xu jiu shi yi xie xie de liu bai,kong chu da pian de kong jian liu gei xiang xiang。 | korpus-besar |
| 1932 | 一个非常形象生动的暗喻（暗喻贾宝玉含玉就是含金钥匙），哈哈，可惜，很多人包括我都没有这么好的命！ | yi ge fei chang xing xiang sheng dong de an yu(an yu jia bao yu han yu jiu shi han jin yao shi),ha ha,ke xi,hen duo ren bao kuo wo dou mei you zhe me hao de ming! | korpus-besar |
| 1933 | 一个黑人家庭突然得到大笔保险金，年轻人各有打算，儿子私心最重反被人骗。 | yi ge hei ren jia ting tu ran de dao da bi bao xian jin,nian qing ren ge you da suan,er zi si xin zui zhong fan bei ren pian。 | korpus-besar |
| 1934 | “一举一动思发展”，与时俱进，开拓创新社区服务。 | “yi ju yi dong si fa zhan”,yu shi ju jin,kai tuo chuang xin she qu fu wu。 | korpus-besar |
| 1935 | 一九三九年實施的「海契法」禁止政府人員利用職務權限干預選舉結果。 | yi jiu san jiu nian shi shi de「hai qi fa」jin zhi zheng fu ren yuan li yong zhi wu quan xian gan yu xuan ju jie guo。 | korpus-besar |
| 1936 | 一九三二年加入中国共产主义青年团，一九三六年转入中国共产党。 | yi jiu san er nian jia ru zhong guo gong chan zhu yi qing nian tuan,yi jiu san liu nian zhuan ru zhong guo gong chan dang。 | korpus-besar |
| 1937 | 一九三六年七月，我们红四方面军过草地。 | yi jiu san liu nian qi yue,wo men hong si fang mian jun guo cao di。 | korpus-besar |
| 1938 | 一九九六年完成英國倫敦BPP法律學院大律師公會期終試課程。 | yi jiu jiu liu nian wan cheng ying guo lun dunBPPfa lv xue yuan da lv shi gong hui qi zhong shi ke cheng。 | korpus-besar |
| 1939 | 一九二八年四月间到达井冈山，在毛泽东同志领导下，千锤百炼，发展成为今天这支无比强大的人民军队。 | yi jiu er ba nian si yue jian dao da jing gang shan,zai mao ze dong tong zhi ling dao xia,qian chui bai lian,fa zhan cheng wei jin tian zhe zhi wu bi qiang da de ren min jun dui。 | korpus-besar |
| 1940 | 一九五一年，三十五岁的爱新觉罗·鹦烈·鹏因奉职伪宫廷被捕入狱，直到一九七九年特赦。 | yi jiu wu yi nian,san shi wu sui de ai xin jue luo·ying lie·peng yin feng zhi wei gong ting bei bu ru yu,zhi dao yi jiu qi jiu nian te she。 | korpus-besar |
| 1941 | 一九五五年被授予空军大校军衔，一九六一年晋升为空军少将军衔。 | yi jiu wu wu nian bei shou yu kong jun da xiao jun xian,yi jiu liu yi nian jin sheng wei kong jun shao jiang jun xian。 | korpus-besar |
| 1942 | 一九〇五毕业赴日本，入东京上野美术专门学校，一九〇六年加入同盟会。 | yi jiu〇wu bi ye fu ri ben,ru dong jing shang ye mei shu zhuan men xue xiao,yi jiu〇liu nian jia ru tong meng hui。 | korpus-besar |
| 1943 | 一九八二年在中国共产党第十二次全国代表大会上选为中央纪律检查委员会委员。 | yi jiu ba er nian zai zhong guo gong chan dang di shi er ci quan guo dai biao da hui shang xuan wei zhong yang ji lv jian cha wei yuan hui wei yuan。 | korpus-besar |
| 1944 | 一九六六年，毛澤東曾乘坐該艘交通艇檢閱橫渡長江泳賽。 | yi jiu liu liu nian,mao ze dong ceng cheng zuo gai sou jiao tong ting jian yue heng du zhang jiang yong sai。 | korpus-besar |
| 1945 | 一九四四年该师编为八路军滨海支队，任滨海军区副司令员兼滨海支队支队长。 | yi jiu si si nian gai shi bian wei ba lu jun bin hai zhi dui,ren bin hai jun qu fu si ling yuan jian bin hai zhi dui zhi dui zhang。 | korpus-besar |
| 1946 | 一、了解一下周围邻居的安装情况。 | yi、liao jie yi xia zhou wei lin ju de an zhuang qing kuang。 | korpus-besar |
| 1947 | 一二八事变”中，蔡廷锴率十九路军抗击日寇，打出了中国军人的血性。 | yi er ba shi bian”zhong,cai ting kai lv shi jiu lu jun kang ji ri kou,da chu le zhong guo jun ren de xue xing。 | korpus-besar |
| 1948 | 一二年「冰極天地」開幕前，他親自到日本及美國引進首批企鵝等極地動物，在冰水中逐一揀選企鵝的情景，至今仍歷歷在目，「要成功捉到企鵝上來做檢查，須等他們游過來，但不能太『錫身』，還記得冰水流進心口，真的凍到震！ | yi er nian「bing ji tian di」kai mu qian,ta qin zi dao ri ben ji mei guo yin jin shou pi qi e deng ji di dong wu,zai bing shui zhong zhu yi jian xuan qi e de qing jing,zhi jin reng li li zai mu,「yao cheng gong zhuo dao qi e shang lai zuo jian cha,xu deng ta men you guo lai,dan bu neng tai『xi shen』,hai ji de bing shui liu jin xin kou,zhen de dong dao zhen! | korpus-besar |
| 1949 | 一些不願公開姓名的官員說，她似乎沒有通過總統特朗普的「忠誠測試」。 | yi xie bu yuan gong kai xing ming de guan yuan shuo,ta si hu mei you tong guo zong tong te lang pu de「zhong cheng ce shi」。 | korpus-besar |
| 1950 | 一些专家和政治圈内人士认为，习近平的绝对统治地位也阻碍了有助于避免误判的内部辩论，这也许加剧了他的问题。 | yi xie zhuan jia he zheng zhi quan nei ren shi ren wei,xi jin ping de jue dui tong zhi di wei ye zu ai le you zhu yu bi mian wu pan de nei bu bian lun,zhe ye xu jia ju le ta de wen ti。 | korpus-besar |
| 1951 | 一些专家和政治圈内人士认为，习近平的绝对统治地位阻碍了有助于避免误判的内部辩论，也许加剧了他的问题。 | yi xie zhuan jia he zheng zhi quan nei ren shi ren wei,xi jin ping de jue dui tong zhi di wei zu ai le you zhu yu bi mian wu pan de nei bu bian lun,ye xu jia ju le ta de wen ti。 | korpus-besar |
| 1952 | 一些专家最近承认，要确诊这种病毒，可能需要进行数次检测。 | yi xie zhuan jia zui jin cheng ren,yao que zhen zhe zhong bing du,ke neng xu yao jin xing shu ci jian ce。 | korpus-besar |
| 1953 | 一些业主尝试联合开发商自救，补齐尾款，让楼盘复工。 | yi xie ye zhu chang shi lian he kai fa shang zi jiu,bu qi wei kuan,rang lou pan fu gong。 | korpus-besar |
| 1954 | 一些严重影响规划或经媒体曝光、市民投诉等造成恶劣社会影响的违建，要立即拆除。 | yi xie yan zhong ying xiang gui hua huo jing mei ti bao guang、shi min tou su deng zao cheng e lie she hui ying xiang de wei jian,yao li ji chai chu。 | korpus-besar |
| 1955 | 一些中小学常常把吃不完的白米细面，大碗大碗的倒掉，更有一些官僚商贩老板，在酒店饭馆大摆酒席，招待四海朋友，生意合伙人，同学领导等等，更是把吃不完的饭菜，山珍海味，一一倒入垃圾桶，造成大量浪费与铺张。 | yi xie zhong xiao xue chang chang ba chi bu wan de bai mi xi mian,da wan da wan de dao diao,geng you yi xie guan liao shang fan lao ban,zai jiu dian fan guan da bai jiu xi,zhao dai si hai peng you,sheng yi he huo ren,tong xue ling dao deng deng,geng shi ba chi bu wan de fan cai,shan zhen hai wei,yi yi dao ru la ji tong,zao cheng da liang lang fei yu pu zhang。 | korpus-besar |
| 1956 | 一些乘客甚至在开始出现了可能的症状后，也很难获得医疗救治。 | yi xie cheng ke shen zhi zai kai shi chu xian le ke neng de zheng zhuang hou,ye hen nan huo de yi liao jiu zhi。 | korpus-besar |
| 1957 | 一些人之所以去买孩子，主要是缺乏法制观念，不知道这是违法行为，所以要加强法制宣传，普及买卖儿童违法成本和危害，进一步提高群众的法制意识，促进懂法、知法、守法行为养成，才能从根源上避免拐卖儿童事件发生。 | yi xie ren zhi suo yi qu mai hai zi,zhu yao shi que fa fa zhi guan nian,bu zhi dao zhe shi wei fa xing wei,suo yi yao jia qiang fa zhi xuan chuan,pu ji mai mai er tong wei fa cheng ben he wei hai,jin yi bu ti gao qun zhong de fa zhi yi shi,cu jin dong fa、zhi fa、shou fa xing wei yang cheng,cai neng cong gen yuan shang bi mian guai mai er tong shi jian fa sheng。 | korpus-besar |
| 1958 | 一些人呼吁政府对外国投资者的壁垒，以帮助确保中国不丢掉朋友，不与外界切断联系。 | yi xie ren hu yu zheng fu dui wai guo tou zi zhe de bi lei,yi bang zhu que bao zhong guo bu diu diao peng you,bu yu wai jie qie duan lian xi。 | korpus-besar |
| 1959 | 一些人对城镇化超乎寻常地热心，总是看不惯村落，讲了一大堆村落的坏话，在他们眼里，村落这也不好，那也不合理，似乎只要消灭的份儿。 | yi xie ren dui cheng zhen hua chao hu xun chang di re xin,zong shi kan bu guan cun luo,jiang le yi da dui cun luo de huai hua,zai ta men yan li,cun luo zhe ye bu hao,na ye bu he li,si hu zhi yao xiao mie de fen er。 | korpus-besar |
| 1960 | 一些人帶來了他們的椅子，一些人帶來了小吃，雖然是在烈日暴晒或寒風中，但是他們都沒有放棄憲法賦予的投票權利，用選票爭取益。 | yi xie ren dai lai le ta men de yi zi,yi xie ren dai lai le xiao chi,sui ran shi zai lie ri pu shai huo han feng zhong,dan shi ta men dou mei you fang qi xian fa fu yu de tou piao quan li,yong xuan piao zheng qu yi。 | korpus-besar |
| 1961 | 一些人开始携带自制在大街上攻击对手，毁坏被认为支持警察和政府的商铺。 | yi xie ren kai shi xie dai zi zhi zai da jie shang gong ji dui shou,hui huai bei ren wei zhi chi jing cha he zheng fu de shang pu。 | korpus-besar |
| 1962 | 一些人曾被律师、家人和其他与梅拉尼娅关系密切者警告，不要公开谈论她，很多人只使用间谍和其他情报部门人员使用的那种加密手机应用来交谈。 | yi xie ren ceng bei lv shi、jia ren he qi ta yu mei la ni ya guan xi mi qie zhe jing gao,bu yao gong kai tan lun ta,hen duo ren zhi shi yong jian die he qi ta qing bao bu men ren yuan shi yong de na zhong jia mi shou ji ying yong lai jiao tan。 | korpus-besar |
| 1963 | 一些人表示，他们搞不清楚什么东西冒犯了大家。 | yi xie ren biao shi,ta men gao bu qing chu shen me dong xi mao fan le da jia。 | korpus-besar |
| 1964 | 一些人被温暖抚慰，还有一些人正重整旗鼓，打算再次创业。 | yi xie ren bei wen nuan fu wei,hai you yi xie ren zheng chong zheng qi gu,da suan zai ci chuang ye。 | korpus-besar |
| 1965 | 一些人见不得人家好，见到人家好了，就要吃大户、搞平均主义，达不到目的就道德绑架，甚至直接诉诸暴力，不达目的不罢休，好像是人家欠自己的。 | yi xie ren jian bu de ren jia hao,jian dao ren jia hao le,jiu yao chi da hu、gao ping jun zhu yi,da bu dao mu di jiu dao de bang jia,shen zhi zhi jie su zhu bao li,bu da mu di bu ba xiu,hao xiang shi ren jia qian zi ji de。 | korpus-besar |
| 1966 | 一些人还带了雨伞，事实证明那对付催泪弹很有效，虽然他们在周三没有用上。 | yi xie ren hai dai le yu san,shi shi zheng ming na dui fu cui lei dan hen you xiao,sui ran ta men zai zhou san mei you yong shang。 | korpus-besar |
| 1967 | 一些低窪地帶及排水欠佳的地區會出現水淹。 | yi xie di wa di dai ji pai shui qian jia de di qu hui chu xian shui yan。 | korpus-besar |
| 1968 | 一些住在公寓大楼里的居民用中国随处可见的共享单车堵住单元门。 | yi xie zhu zai gong yu da lou li de ju min yong zhong guo sui chu ke jian de gong xiang dan che du zhu dan yuan men。 | korpus-besar |
| 1969 | 一些使用國際版抖音TikTok的華人透露，目前，抖音帳戶已無法使用，似乎微信將被禁用的威脅也隨時可能發生。 | yi xie shi yong guo ji ban dou yinTikTokde hua ren tou lu,mu qian,dou yin zhang hu yi wu fa shi yong,si hu wei xin jiang bei jin yong de wei xie ye sui shi ke neng fa sheng。 | korpus-besar |
| 1970 | 一些保险公司给出的理由是，加拿大联邦政府已发出旅游警告，要求加拿大人取消所有非必要的境外旅行。 | yi xie bao xian gong si gei chu de li you shi,jia na da lian bang zheng fu yi fa chu lv you jing gao,yao qiu jia na da ren qu xiao suo you fei bi yao de jing wai lv xing。 | korpus-besar |
| 1971 | 一些党员干部之所以跌倒在权力、金钱、美色等关隘上，就是因为失去了敬畏意识，心存侥幸，胆大妄为，最终一失足成千古恨，追悔莫及。 | yi xie dang yuan gan bu zhi suo yi die dao zai quan li、jin qian、mei se deng guan ai shang,jiu shi yin wei shi qu le jing wei yi shi,xin cun jiao xing,dan da wang wei,zui zhong yi shi zu cheng qian gu hen,zhui hui mo ji。 | korpus-besar |
| 1972 | 一些党员干部在时代潮流中奋勇担当，在此过程中也极容易触碰到个人利益，亦或遭遇不合理诉求，以至一些别有用心的人借此捕风捉影，刻意抹黑。 | yi xie dang yuan gan bu zai shi dai chao liu zhong fen yong dan dang,zai ci guo cheng zhong ye ji rong yi chu peng dao ge ren li yi,yi huo zao yu bu he li su qiu,yi zhi yi xie bie you yong xin de ren jie ci bu feng zhuo ying,ke yi mo hei。 | korpus-besar |
| 1973 | 一些党员领导干部习惯于眼睛向上，“天线”架得很好，上面的信息接收得很快，但联系群众不够紧密，接“地气”出了问题，密切联系群众，转变工作作风是党员干部的必修课，不是可选可不选。 | yi xie dang yuan ling dao gan bu xi guan yu yan jing xiang shang,“tian xian”jia de hen hao,shang mian de xin xi jie shou de hen kuai,dan lian xi qun zhong bu gou jin mi,jie“di qi”chu le wen ti,mi qie lian xi qun zhong,zhuan bian gong zuo zuo feng shi dang yuan gan bu de bi xiu ke,bu shi ke xuan ke bu xuan。 | korpus-besar |
| 1974 | 一些共和黨人抨擊這種做法，擔心會增加選舉欺詐風險。 | yi xie gong he dang ren peng ji zhe zhong zuo fa,dan xin hui zeng jia xuan ju qi zha feng xian。 | korpus-besar |
| 1975 | 一些共和黨議員指責民主黨利用借貸機構作為後門，企圖為民主黨控制的州和地方政府提供援助。 | yi xie gong he dang yi yuan zhi ze min zhu dang li yong jie dai ji gou zuo wei hou men,qi tu wei min zhu dang kong zhi de zhou he di fang zheng fu ti gong yuan zhu。 | korpus-besar |
| 1976 | 一些养殖户这样不择手段地追求短期利益，无异于给自己挖坑。 | yi xie yang zhi hu zhe yang bu ze shou duan di zhui qiu duan qi li yi,wu yi yu gei zi ji wa keng。 | korpus-besar |
| 1977 | 一些出版商想方设法钻知识产权保护的空子，蹭经典、蹭IP，让名作蒙羞。 | yi xie chu ban shang xiang fang she fa zuan zhi shi chan quan bao hu de kong zi,ceng jing dian、cengIP,rang ming zuo meng xiu。 | korpus-besar |
| 1978 | 一些分析人士说，习近平从公众视线中消失所示意的是，政府应对疫情的战斗可能会失败，并可能引发公众愤怒，他正在努力与不良后果划清界限。 | yi xie fen xi ren shi shuo,xi jin ping cong gong zhong shi xian zhong xiao shi suo shi yi de shi,zheng fu ying dui yi qing de zhan dou ke neng hui shi bai,bing ke neng yin fa gong zhong fen nu,ta zheng zai nu li yu bu liang hou guo hua qing jie xian。 | korpus-besar |
| 1979 | 一些加拿大公司开始提供让加拿大人乘坐小飞机或直升机飞过边境到美国一侧就近的机场，同时由运输公司把他们的汽车运过边境。 | yi xie jia na da gong si kai shi ti gong rang jia na da ren cheng zuo xiao fei ji huo zhi sheng ji fei guo bian jing dao mei guo yi ce jiu jin de ji chang,tong shi you yun shu gong si ba ta men de qi che yun guo bian jing。 | korpus-besar |
| 1980 | 一些华盛顿政策专家怀疑美国政府能否对不透明的中国企业采取实质行动。 | yi xie hua sheng dun zheng ce zhuan jia huai yi mei guo zheng fu neng fou dui bu tou ming de zhong guo qi ye cai qu shi zhi xing dong。 | korpus-besar |
| 1981 | 一些变种可能具备对单株抗体等药物的耐受能力。 | yi xie bian zhong ke neng ju bei dui dan zhu kang ti deng yao wu de nai shou neng li。 | korpus-besar |
| 1982 | 一些国家正在发生社区范围的人传人。 | yi xie guo jia zheng zai fa sheng she qu fan wei de ren chuan ren。 | korpus-besar |
| 1983 | 一些国家正在寻求举措来拯救假日季，尤其是那些严重依赖旅游业的国家。 | yi xie guo jia zheng zai xun qiu ju cuo lai zheng jiu jia ri ji,you qi shi na xie yan zhong yi lai lv you ye de guo jia。 | korpus-besar |
| 1984 | 一些国家的医疗工作者因其工作而被污名为传染媒介，。 | yi xie guo jia de yi liao gong zuo zhe yin qi gong zuo er bei wu ming wei chuan ran mei jie,。 | korpus-besar |
| 1985 | 一些国际专家的说法就很有水准了，譬如某专家说：““向中国索赔”在国际法上完全站不住脚。 | yi xie guo ji zhuan jia de shuo fa jiu hen you shui zhun le,pi ru mou zhuan jia shuo:““xiang zhong guo suo pei”zai guo ji fa shang wan quan zhan bu zhu jiao。 | korpus-besar |
| 1986 | 一些國會辦公室也無法正常辦公，需要暫停在國會山的各項計劃。 | yi xie guo hui ban gong shi ye wu fa zheng chang ban gong,xu yao zan ting zai guo hui shan de ge xiang ji hua。 | korpus-besar |
| 1987 | 一些在加護病房住了很長時間的倖存者回家後可能還需要氧氣治療或腎透析，一些人出現了被稱為「後加護綜合症」的狀況，包括持續的肌肉無力、疲乏、注意力和記憶衰退以及焦慮。 | yi xie zai jia hu bing fang zhu le hen zhang shi jian de xing cun zhe hui jia hou ke neng hai xu yao yang qi zhi liao huo shen tou xi,yi xie ren chu xian le bei cheng wei「hou jia hu zong he zheng」de zhuang kuang,bao kuo chi xu de ji rou wu li、pi fa、zhu yi li he ji yi shuai tui yi ji jiao lv。 | korpus-besar |
| 1988 | 一些地区存在“为了发展而发展”的应付心理，对党员质量部剖析，对党员发展无规划，对发展党员缺程序，认为只要“凑数”就合格，但在发展要求上降低标准、放松程序，在审批把关时大开“方便之口”，一定程度上影响了党员队伍质量。 | yi xie di qu cun zai“wei le fa zhan er fa zhan”de ying fu xin li,dui dang yuan zhi liang bu pou xi,dui dang yuan fa zhan wu gui hua,dui fa zhan dang yuan que cheng xu,ren wei zhi yao“cou shu”jiu he ge,dan zai fa zhan yao qiu shang jiang di biao zhun、fang song cheng xu,zai shen pi ba guan shi da kai“fang bian zhi kou”,yi ding cheng du shang ying xiang le dang yuan dui wu zhi liang。 | korpus-besar |
| 1989 | 一些地方为什么会出现“数字”脱贫、“指标”脱贫这样的怪现象？ | yi xie di fang wei shen me hui chu xian“shu zi”tuo pin、“zhi biao”tuo pin zhe yang de guai xian xiang? | korpus-besar |
| 1990 | 一些地方探索以案说纪、加强警示教育、弘扬清廉文化等，教育引导党员干部正确认识和处理公与私、亲与清、情与法，个人与组织、与群众、与制度的关系等，都是有效做法，要继续坚持。 | yi xie di fang tan suo yi an shuo ji、jia qiang jing shi jiao yu、hong yang qing lian wen hua deng,jiao yu yin dao dang yuan gan bu zheng que ren shi he chu li gong yu si、qin yu qing、qing yu fa,ge ren yu zu zhi、yu qun zhong、yu zhi du de guan xi deng,dou shi you xiao zuo fa,yao ji xu jian chi。 | korpus-besar |
| 1991 | 一些地方的组织生活、教育培训停留在“填鸭式”教育模式，不是读书看报念文件就是翻PPT，讲大道理多，浅显易懂的深度解析少，讲大故事多，讲联系实际、在大家身边的小事故少，党员听着云里雾里打瞌睡，造成参与的积极性也不高。 | yi xie di fang de zu zhi sheng huo、jiao yu pei xun ting liu zai“tian ya shi”jiao yu mo shi,bu shi du shu kan bao nian wen jian jiu shi fanPPT,jiang da dao li duo,qian xian yi dong de shen du jie xi shao,jiang da gu shi duo,jiang lian xi shi ji、zai da jia shen bian de xiao shi gu shao,dang yuan ting zhe yun li wu li da ke shui,zao cheng can yu de ji ji xing ye bu gao。 | korpus-besar |
| 1992 | 一些城市已开始安排专列，将回老家过春节的农民工接回来。 | yi xie cheng shi yi kai shi an pai zhuan lie,jiang hui lao jia guo chun jie de nong min gong jie hui lai。 | korpus-besar |
| 1993 | 一些孟晚舟的支持者也在法庭门外问候孟晚舟，祝她新春快乐。 | yi xie meng wan zhou de zhi chi zhe ye zai fa ting men wai wen hou meng wan zhou,zhu ta xin chun kuai le。 | korpus-besar |
| 1994 | 一些官员也，晒出戴口罩的自拍或佩戴自制口罩向民众发表讲话，敦促居民主动佩戴口罩；有些地方甚至通过法令要求民众这么做。 | yi xie guan yuan ye,shai chu dai kou zhao de zi pai huo pei dai zi zhi kou zhao xiang min zhong fa biao jiang hua,dun cu ju min zhu dong pei dai kou zhao;you xie di fang shen zhi tong guo fa ling yao qiu min zhong zhe me zuo。 | korpus-besar |
| 1995 | 一些官员认为中国驻美媒体中存在从事间谍工作的雇员，这些人应该被驱逐。 | yi xie guan yuan ren wei zhong guo zhu mei mei ti zhong cun zai cong shi jian die gong zuo de gu yuan,zhe xie ren ying gai bei qu zhu。 | korpus-besar |
| 1996 | 一些家庭會對這種上門核實的行為持懷疑態度，認為這是浪費家庭和人口普查員的時間和資源。 | yi xie jia ting hui dui zhe zhong shang men he shi de xing wei chi huai yi tai du,ren wei zhe shi lang fei jia ting he ren kou pu cha yuan de shi jian he zi yuan。 | korpus-besar |
| 1997 | 一些將成為首批疫苗接種場所的醫院也在加強安保系統，例如給存放疫苗的房間加裝監控攝像、封套，密碼認證准入等。 | yi xie jiang cheng wei shou pi yi miao jie zhong chang suo de yi yuan ye zai jia qiang an bao xi tong,li ru gei cun fang yi miao de fang jian jia zhuang jian kong she xiang、feng tao,mi ma ren zheng zhun ru deng。 | korpus-besar |
| 1998 | 一些居民投訴數百輛Waymo客貨車穿梭市內，他們過去曾向路透社稱，那些無人車的駕駛形態非常危險，例如停車太頻繁，增加後方由人手司機駕駛的汽車從後追撞的風險。 | yi xie ju min tou su shu bai liangWaymoke huo che chuan suo shi nei,ta men guo qu ceng xiang lu tou she cheng,na xie wu ren che de jia shi xing tai fei chang wei xian,li ru ting che tai pin fan,zeng jia hou fang you ren shou si ji jia shi de qi che cong hou zhui zhuang de feng xian。 | korpus-besar |
| 1999 | 一些州長以前都是反對強制要求公眾戴口罩的，但隨著疫情惡化，他們別無選擇，收緊政策。 | yi xie zhou zhang yi qian dou shi fan dui qiang zhi yao qiu gong zhong dai kou zhao de,dan sui zhu yi qing e hua,ta men bie wu xuan ze,shou jin zheng ce。 | korpus-besar |
| 2000 | 一些常识不掌握，细节不注意，可能无意间就会损害到国家安全。 | yi xie chang shi bu zhang wo,xi jie bu zhu yi,ke neng wu yi jian jiu hui sun hai dao guo jia an quan。 | korpus-besar |
| 2001 | 一些年轻干部在这种压力下成了“玻璃心”，甚至想逃离基层。 | yi xie nian qing gan bu zai zhe zhong ya li xia cheng le“bo li xin”,shen zhi xiang tao li ji ceng。 | korpus-besar |
| 2002 | 一些慈善组织和人道救援机构也被称作英雄。 | yi xie ci shan zu zhi he ren dao jiu yuan ji gou ye bei cheng zuo ying xiong。 | korpus-besar |
| 2003 | 一些批评人士认为，骆惠宁在这座城市发挥着巨大作用。 | yi xie pi ping ren shi ren wei,luo hui ning zai zhe zuo cheng shi fa hui zhe ju da zuo yong。 | korpus-besar |
| 2004 | 一些批评人士说，这部法律可能是对维护香港独特地位的“一国两制”政治框架的致命打击。 | yi xie pi ping ren shi shuo,zhe bu fa lv ke neng shi dui wei hu xiang gang du te di wei de“yi guo liang zhi”zheng zhi kuang jia de zhi ming da ji。 | korpus-besar |
| 2005 | 一些抗議者試圖闖入CBS電視城，但是遭到保安以及警察的阻擋。 | yi xie kang yi zhe shi tu chuang ruCBSdian shi cheng,dan shi zao dao bao an yi ji jing cha de zu dang。 | korpus-besar |
| 2006 | 一些报纸副刊的作品也越来越远离生活，很多作品全靠材料堆积，没有烟火气，副刊要办得有生命力，就需要更多有生活味、有烟火气的文章来支撑。 | yi xie bao zhi fu kan de zuo pin ye yue lai yue yuan li sheng huo,hen duo zuo pin quan kao cai liao dui ji,mei you yan huo qi,fu kan yao ban de you sheng ming li,jiu xu yao geng duo you sheng huo wei、you yan huo qi de wen zhang lai zhi cheng。 | korpus-besar |
| 2007 | 一些推介会上，农业企业和农产品行业（协会）负责人开始走上舞台，取代或者与地方官员一道为农产品“代言”。 | yi xie tui jie hui shang,nong ye qi ye he nong chan pin hang ye(xie hui)fu ze ren kai shi zou shang wu tai,qu dai huo zhe yu di fang guan yuan yi dao wei nong chan pin“dai yan”。 | korpus-besar |
| 2008 | 一些措施甚至进一步扩大了中国教育工作者通常预期要做的事情。 | yi xie cuo shi shen zhi jin yi bu kuo da le zhong guo jiao yu gong zuo zhe tong chang yu qi yao zuo de shi qing。 | korpus-besar |
| 2009 | 一些支持法院裁決的極右組織也號召會員在市內舉行集會，但規模小得多。 | yi xie zhi chi fa yuan cai jue de ji you zu zhi ye hao zhao hui yuan zai shi nei ju xing ji hui,dan gui mo xiao de duo。 | korpus-besar |
| 2010 | 一些支部党课形式陈腐，还停留在“读原文、学原著”上，照本宣科、毫无新意，掀不起听课者的学习兴趣，好的红色“种子”，往往收获甚微。 | yi xie zhi bu dang ke xing shi chen fu,hai ting liu zai“du yuan wen、xue yuan zhu”shang,zhao ben xuan ke、hao wu xin yi,xian bu qi ting ke zhe de xue xi xing qu,hao de hong se“zhong zi”,wang wang shou huo shen wei。 | korpus-besar |
| 2011 | 一些政府希望起诉北京，要求赔偿损失。 | yi xie zheng fu xi wang qi su bei jing,yao qiu pei chang sun shi。 | korpus-besar |
| 2012 | 一些教會安排網上崇拜，鼓勵信眾留在家中記念。 | yi xie jiao hui an pai wang shang chong bai,gu li xin zhong liu zai jia zhong ji nian。 | korpus-besar |
| 2013 | 一些新型作战力量从分散化、配属化的组织形态向增加比重、融合成军、独立成军方向发展，军事力量体系将发生革命性重塑。 | yi xie xin xing zuo zhan li liang cong fen san hua、pei shu hua de zu zhi xing tai xiang zeng jia bi zhong、rong he cheng jun、du li cheng jun fang xiang fa zhan,jun shi li liang ti xi jiang fa sheng ge ming xing zhong su。 | korpus-besar |
| 2014 | 一些新闻工作者面临的困境是“谁做新闻谁看，做谁的新闻谁看”，根源在哪里？ | yi xie xin wen gong zuo zhe mian lin de kun jing shi“shui zuo xin wen shui kan,zuo shui de xin wen shui kan”,gen yuan zai na li? | korpus-besar |
| 2015 | 一些早期研究清晰描绘了这种病原体的行为方式。 | yi xie zao qi yan jiu qing xi miao hui le zhe zhong bing yuan ti de xing wei fang shi。 | korpus-besar |
| 2016 | 一些更严格的措施出台：露天市场被关闭、出门锻炼的时间和范围进行了细化、违反隔离令的处罚更重。 | yi xie geng yan ge de cuo shi chu tai:lu tian shi chang bei guan bi、chu men duan lian de shi jian he fan wei jin xing le xi hua、wei fan ge li ling de chu fa geng zhong。 | korpus-besar |
| 2017 | 一些有钱的人家为了生命安全，纷纷带着物质逃避，远离战火。 | yi xie you qian de ren jia wei le sheng ming an quan,fen fen dai zhe wu zhi tao bi,yuan li zhan huo。 | korpus-besar |
| 2018 | 一些机构部门拥有了一些能够影响到老百姓切身利益的权力，想的更多的是如何让自己方便，却没有真正把老百姓的方便放在心上。 | yi xie ji gou bu men yong you le yi xie neng gou ying xiang dao lao bai xing qie shen li yi de quan li,xiang de geng duo de shi ru he rang zi ji fang bian,que mei you zhen zheng ba lao bai xing de fang bian fang zai xin shang。 | korpus-besar |
| 2019 | 一些武装反对派组织使用了汽车炸弹之类累及平民的手法，还有一些外国武装人员出现在了反对派的阵营当中，但是，大多数的武装反抗者都是叙利亚人，他们要么是在反抗过程中拿起了武器，要么就是从政府军叛逃的人员。 | yi xie wu zhuang fan dui pai zu zhi shi yong le qi che zha dan zhi lei lei ji ping min de shou fa,hai you yi xie wai guo wu zhuang ren yuan chu xian zai le fan dui pai de zhen ying dang zhong,dan shi,da duo shu de wu zhuang fan kang zhe dou shi xu li ya ren,ta men yao me shi zai fan kang guo cheng zhong na qi le wu qi,yao me jiu shi cong zheng fu jun pan tao de ren yuan。 | korpus-besar |
| 2020 | 一些民主黨人辯稱，通常是紅色州的選票都在發揮作用，而其他人則警告不要將注意力集中在威斯康星州等主要州份上。 | yi xie min zhu dang ren bian cheng,tong chang shi hong se zhou de xuan piao dou zai fa hui zuo yong,er qi ta ren ze jing gao bu yao jiang zhu yi li ji zhong zai wei si kang xing zhou deng zhu yao zhou fen shang。 | korpus-besar |
| 2021 | 一些活动人士试图在周四的国庆节组织支持被拘押者的抗议活动。 | yi xie huo dong ren shi shi tu zai zhou si de guo qing jie zu zhi zhi chi bei ju ya zhe de kang yi huo dong。 | korpus-besar |
| 2022 | 一些物流公司为最近一连串的死亡事件道歉，并承诺提供诸如体检之类的福利，并分阶段增加更多工人，以帮助缩短工作时间，管理增加的工作量。 | yi xie wu liu gong si wei zui jin yi lian chuan de si wang shi jian dao qian,bing cheng nuo ti gong zhu ru ti jian zhi lei de fu li,bing fen jie duan zeng jia geng duo gong ren,yi bang zhu suo duan gong zuo shi jian,guan li zeng jia de gong zuo liang。 | korpus-besar |
| 2023 | 一些疫苗的安全性仍然备受考验。 | yi xie yi miao de an quan xing reng ran bei shou kao yan。 | korpus-besar |
| 2024 | 一些社交媒體報道，來自極左極右兩派的傳言，今年大選無論特朗普或拜登哪位選舉失敗，都將引發可能的美國內戰，或發生暴亂。 | yi xie she jiao mei ti bao dao,lai zi ji zuo ji you liang pai de chuan yan,jin nian da xuan wu lun te lang pu huo bai deng na wei xuan ju shi bai,dou jiang yin fa ke neng de mei guo nei zhan,huo fa sheng bao luan。 | korpus-besar |
| 2025 | 一些社区工作者说，总进行重复调查，却无法解决物资、医疗等问题，不少市民已表示不满。 | yi xie she qu gong zuo zhe shuo,zong jin xing chong fu diao cha,que wu fa jie jue wu zi、yi liao deng wen ti,bu shao shi min yi biao shi bu man。 | korpus-besar |
| 2026 | 一些網民上載貓隻短片，譏諷是否須獲當局批准。 | yi xie wang min shang zai mao zhi duan pian,ji feng shi fou xu huo dang ju pi zhun。 | korpus-besar |
| 2027 | 一些網民認為，顧客不應動不動就拿手機拍人家，不夠尊重，大部分的網民都對服務員表示諒解：「阿姨很可愛呀 ，至少沒有粗話，換個年輕人就打架了，吃了飯還吃了滷蛋，也退錢了，還好意思發？ | yi xie wang min ren wei,gu ke bu ying dong bu dong jiu na shou ji pai ren jia,bu gou zun zhong,da bu fen de wang min dou dui fu wu yuan biao shi liang jie:「a yi hen ke ai ya ,zhi shao mei you cu hua,huan ge nian qing ren jiu da jia le,chi le fan hai chi le lu dan,ye tui qian le,hai hao yi si fa? | korpus-besar |
| 2028 | 一些纪检监察工作人员对纪检监察工作的性质、职能理解不够全面，容易产生误解误读。 | yi xie ji jian jian cha gong zuo ren yuan dui ji jian jian cha gong zuo de xing zhi、zhi neng li jie bu gou quan mian,rong yi chan sheng wu jie wu du。 | korpus-besar |
| 2029 | 一些经济条件普通，却将大部分收入投入到教育竞争中的家长或许还很有些“再苦也不能苦孩子”的崇高感，为了孩子接受双语教育甚至不惜卖房。 | yi xie jing ji tiao jian pu tong,que jiang da bu fen shou ru tou ru dao jiao yu jing zheng zhong de jia zhang huo xu hai hen you xie“zai ku ye bu neng ku hai zi”de chong gao gan,wei le hai zi jie shou shuang yu jiao yu shen zhi bu xi mai fang。 | korpus-besar |
| 2030 | 一些美國人批評美國政府對他們的健康問題應對不力，至少有一個美國人狀告了美國國務院。 | yi xie mei guo ren pi ping mei guo zheng fu dui ta men de jian kang wen ti ying dui bu li,zhi shao you yi ge mei guo ren zhuang gao le mei guo guo wu yuan。 | korpus-besar |
| 2031 | 一些群众注重身体防护却忽略了心理健康，任由负面信息充斥脑海，体验着情绪“过山车”“高台跳”。 | yi xie qun zhong zhu zhong shen ti fang hu que hu lve le xin li jian kang,ren you fu mian xin xi chong chi nao hai,ti yan zhe qing xu“guo shan che”“gao tai tiao”。 | korpus-besar |
| 2032 | 一些老旧破损的招牌不仅影响市容的整洁、美观，更重要的是存在较高的公共安全隐患，近年来招牌掉落砸伤行人的事故不时发生。 | yi xie lao jiu po sun de zhao pai bu jin ying xiang shi rong de zheng jie、mei guan,geng zhong yao de shi cun zai jiao gao de gong gong an quan yin huan,jin nian lai zhao pai diao luo za shang xing ren de shi gu bu shi fa sheng。 | korpus-besar |
| 2033 | 一些華人也因此擔憂一旦疫情進一步升級，可能導致社會動盪，產生暴亂。 | yi xie hua ren ye yin ci dan you yi dan yi qing jin yi bu sheng ji,ke neng dao zhi she hui dong dang,chan sheng bao luan。 | korpus-besar |
| 2034 | 一些落马后的领导干部在剖析自己滑落轨迹时常会提到，以前看警示教育片，总觉得那是别人的故事，自己不会出问题，却想不到自己终究有一天也会成为别人眼里的故事。 | yi xie luo ma hou de ling dao gan bu zai pou xi zi ji hua luo gui ji shi chang hui ti dao,yi qian kan jing shi jiao yu pian,zong jue de na shi bie ren de gu shi,zi ji bu hui chu wen ti,que xiang bu dao zi ji zhong jiu you yi tian ye hui cheng wei bie ren yan li de gu shi。 | korpus-besar |
| 2035 | 一些著名的滅罪人士也預見到一個漫長、炎熱和充滿犯罪的夏季即將到來。 | yi xie zhu ming de mie zui ren shi ye yu jian dao yi ge man zhang、yan re he chong man fan zui de xia ji ji jiang dao lai。 | korpus-besar |
| 2036 | 一些行业确实收到冲击，但是更多的行业正在复苏，我是觉得这么严重的疫情都能战胜，其他的算什么，加油！ | yi xie hang ye que shi shou dao chong ji,dan shi geng duo de hang ye zheng zai fu su,wo shi jue de zhe me yan zhong de yi qing dou neng zhan sheng,qi ta de suan shen me,jia you! | korpus-besar |
| 2037 | 一些被禁的中国应用，如百度、支付宝和通讯应用微信的部分版本，是由腾讯和蚂蚁金服等中国最大的互联网企业运营。 | yi xie bei jin de zhong guo ying yong,ru bai du、zhi fu bao he tong xun ying yong wei xin de bu fen ban ben,shi you teng xun he ma yi jin fu deng zhong guo zui da de hu lian wang qi ye yun ying。 | korpus-besar |
| 2038 | 一些观点认为此时的苏联已经到了悬崖边。 | yi xie guan dian ren wei ci shi de su lian yi jing dao le xuan ya bian。 | korpus-besar |
| 2039 | 一些贫困户有干劲，却缺乏必要的知识和能力，就需要我们除了强调社保兜底以外，特别强调要增强贫困地区和贫困人口的内生动力，持续抓好脱贫户的扶智和扶志引导工作。 | yi xie pin kun hu you gan jin,que que fa bi yao de zhi shi he neng li,jiu xu yao wo men chu le qiang diao she bao dou di yi wai,te bie qiang diao yao zeng qiang pin kun di qu he pin kun ren kou de nei sheng dong li,chi xu zhua hao tuo pin hu de fu zhi he fu zhi yin dao gong zuo。 | korpus-besar |
| 2040 | 一些远离政治的乡绅，在革命中，也变成了看客，而且是能发声的看客。 | yi xie yuan li zheng zhi de xiang shen,zai ge ming zhong,ye bian cheng le kan ke,er qie shi neng fa sheng de kan ke。 | korpus-besar |
| 2041 | 一些部门要求基层必须日常工作“留痕”，一件很正常的工作，要有工作方案、有会议记录、有活动照片、纳入绩效扣分等一个都不能少，过分“留痕”导致基层干部疲于应付。 | yi xie bu men yao qiu ji ceng bi xu ri chang gong zuo“liu hen”,yi jian hen zheng chang de gong zuo,yao you gong zuo fang an、you hui yi ji lu、you huo dong zhao pian、na ru ji xiao kou fen deng yi ge dou bu neng shao,guo fen“liu hen”dao zhi ji ceng gan bu pi yu ying fu。 | korpus-besar |
| 2042 | 一些金融专家呼吁加拿大著名交通制造业公司Bombardier Inc庞巴迪集团公司尽快销售资产以缓解巨额债务问题。 | yi xie jin rong zhuan jia hu yu jia na da zhu ming jiao tong zhi zao ye gong siBombardier Incpang ba di ji tuan gong si jin kuai xiao shou zi chan yi huan jie ju e zhai wu wen ti。 | korpus-besar |
| 2043 | 一些領導官員不敢收受禮品、現金，但對一張小小的「蟹卡」卻可能放鬆警惕，認為收「蟹卡」不顯山露水，被曝光的可能性小，於是就大膽收受，讓腐敗有了「暗道」。 | yi xie ling dao guan yuan bu gan shou shou li pin、xian jin,dan dui yi zhang xiao xiao de「xie ka」que ke neng fang song jing ti,ren wei shou「xie ka」bu xian shan lu shui,bei bao guang de ke neng xing xiao,yu shi jiu da dan shou shou,rang fu bai you le「an dao」。 | korpus-besar |
| 2044 | 一些顧客感慨，懷念這樣的生活，想見到朋友們。 | yi xie gu ke gan kai,huai nian zhe yang de sheng huo,xiang jian dao peng you men。 | korpus-besar |
| 2045 | 一些领导同志到基层调研是来也匆匆、去也匆匆，走的是安排的行程，既定的路线，召开一个座谈会、听一下汇报，就完成了调研。 | yi xie ling dao tong zhi dao ji ceng diao yan shi lai ye cong cong、qu ye cong cong,zou de shi an pai de xing cheng,ji ding de lu xian,zhao kai yi ge zuo tan hui、ting yi xia hui bao,jiu wan cheng le diao yan。 | korpus-besar |
| 2046 | 一些领导干部正是在不学无术、浑浑噩噩中沦为只会左右应酬、只会阿谀钻营的庸官俗吏。 | yi xie ling dao gan bu zheng shi zai bu xue wu shu、hun hun e e zhong lun wei zhi hui zuo you ying chou、zhi hui e yu zuan ying de yong guan su li。 | korpus-besar |
| 2047 | 一些领导干部错误地认为天天有饭局是能力强、圈子广的表现，一旦党员干部追求大吃大喝的面子，势必丢掉遵规守纪的里子。 | yi xie ling dao gan bu cuo wu di ren wei tian tian you fan ju shi neng li qiang、quan zi guang de biao xian,yi dan dang yuan gan bu zhui qiu da chi da he de mian zi,shi bi diu diao zun gui shou ji de li zi。 | korpus-besar |
| 2048 | 一些骗子利用高校学生经验少、法律意识差、急于赚钱补贴生活的心理，常以公司名义、真实的身份让学生为其推销产品，事后却不兑现诺言和酬金而使学生上当受骗。 | yi xie pian zi li yong gao xiao xue sheng jing yan shao、fa lv yi shi cha、ji yu zhuan qian bu tie sheng huo de xin li,chang yi gong si ming yi、zhen shi de shen fen rang xue sheng wei qi tui xiao chan pin,shi hou que bu dui xian nuo yan he chou jin er shi xue sheng shang dang shou pian。 | korpus-besar |
| 2049 | 一人半碗饭，七八根半截豆芽，许多同志肚子饿得哇哇地叫”。 | yi ren ban wan fan,qi ba gen ban jie dou ya,xu duo tong zhi du zi e de wa wa di jiao”。 | korpus-besar |
| 2050 | 一人聪慧不如众人智慧，检视问题就是自我革命，直达基层则是寻根溯源。 | yi ren cong hui bu ru zhong ren zhi hui,jian shi wen ti jiu shi zi wo ge ming,zhi da ji ceng ze shi xun gen su yuan。 | korpus-besar |
| 2051 | 一人表示，“我们准备今年进行回击。 | yi ren biao shi,“wo men zhun bei jin nian jin xing hui ji。 | korpus-besar |
| 2052 | 一代，一代，段家都是六户人家。 | yi dai,yi dai,duan jia dou shi liu hu ren jia。 | korpus-besar |
| 2053 | 一代人有一代人的责任，一代人有一代人的使命，一代人有一代人的奉献。 | yi dai ren you yi dai ren de ze ren,yi dai ren you yi dai ren de shi ming,yi dai ren you yi dai ren de feng xian。 | korpus-besar |
| 2054 | 一代人有一代人的责任，历史的接力棒已经传递到了我们这一代人的手中。 | yi dai ren you yi dai ren de ze ren,li shi de jie li bang yi jing chuan di dao le wo men zhe yi dai ren de shou zhong。 | korpus-besar |
| 2055 | 一代人有有一代人的使命，一个时代有一个时代的担当。 | yi dai ren you you yi dai ren de shi ming,yi ge shi dai you yi ge shi dai de dan dang。 | korpus-besar |
| 2056 | 一代人，终将偃旗息鼓，成为历史中波澜不惊的一段。 | yi dai ren,zhong jiang yan qi xi gu,cheng wei li shi zhong bo lan bu jing de yi duan。 | korpus-besar |
| 2057 | 一代悍匪，左手被炸掉，胸口面部被炸得血肉模糊，死了。 | yi dai han fei,zuo shou bei zha diao,xiong kou mian bu bei zha de xue rou mo hu,si le。 | korpus-besar |
| 2058 | 一代賭王何鴻燊下午於養和醫院逝世，嘉華集團暨銀河娛樂集團主席呂志和表示，自己與何鴻燊相識多年，讚揚何鴻燊平易近人，且非常健談。 | yi dai du wang he hong shen xia wu yu yang he yi yuan shi shi,jia hua ji tuan ji yin he yu le ji tuan zhu xi lv zhi he biao shi,zi ji yu he hong shen xiang shi duo nian,zan yang he hong shen ping yi jin ren,qie fei chang jian tan。 | korpus-besar |
| 2059 | 一以手机键盘和忘记密码人群为对象，应考虑手机键盘小、易敲错和密码是一个整体要利于整体检查和整体记忆；但注册密码时，是每输入一个数字或字母显示一会儿就立即变成星号隐藏了，不是全显密码，很容易导致输错或记不住：这是我没记住密码的原因。 | yi yi shou ji jian pan he wang ji mi ma ren qun wei dui xiang,ying kao lv shou ji jian pan xiao、yi qiao cuo he mi ma shi yi ge zheng ti yao li yu zheng ti jian cha he zheng ti ji yi;dan zhu ce mi ma shi,shi mei shu ru yi ge shu zi huo zi mu xian shi yi hui er jiu li ji bian cheng xing hao yin cang le,bu shi quan xian mi ma,hen rong yi dao zhi shu cuo huo ji bu zhu:zhe shi wo mei ji zhu mi ma de yuan yin。 | korpus-besar |
| 2060 | 一仰一俯之间，不仅是一个姿势，更是一种态度、一种品质。 | yi yang yi fu zhi jian,bu jin shi yi ge zi shi,geng shi yi zhong tai du、yi zhong pin zhi。 | korpus-besar |
| 2061 | （“一件事一次办”改革推动全省营商环境改善 。 | (“yi jian shi yi ci ban”gai ge tui dong quan sheng ying shang huan jing gai shan 。 | korpus-besar |
| 2062 | 一件件学生丧失生命的事件令人感到悲痛，一个个年轻生命的逝去令人感到惋惜，一桩桩因为心理脆弱造成的悲剧令人感到可悲。 | yi jian jian xue sheng sang shi sheng ming de shi jian ling ren gan dao bei tong,yi ge ge nian qing sheng ming de shi qu ling ren gan dao wan xi,yi zhuang zhuang yin wei xin li cui ruo zao cheng de bei ju ling ren gan dao ke bei。 | korpus-besar |
| 2063 | 一任船何处，情意切、声气相求。 | yi ren chuan he chu,qing yi qie、sheng qi xiang qiu。 | korpus-besar |
| 2064 | 一份報告指出，今年三月份從紐約甘迺迪國際機場（JFK）飛往洛杉磯國際機場（LAX）的航班上，有一人感染了新冠病毒，但是衛生官員卻沒有告知該航班的其他乘客以及機組人員他們可能有感染該疾病的風險。 | yi fen bao gao zhi chu,jin nian san yue fen cong niu yue gan nai di guo ji ji chang(JFK)fei wang luo shan ji guo ji ji chang(LAX)de hang ban shang,you yi ren gan ran le xin guan bing du,dan shi wei sheng guan yuan que mei you gao zhi gai hang ban de qi ta cheng ke yi ji ji zu ren yuan ta men ke neng you gan ran gai ji bing de feng xian。 | korpus-besar |
| 2065 | 一份欢乐二人分，其幸福倍增；一个苦恼二人分，其负荷便等于零。 | yi fen huan le er ren fen,qi xing fu bei zeng;yi ge ku nao er ren fen,qi fu he bian deng yu ling。 | korpus-besar |
| 2066 | 一份沉沦伴着撕心裂肺，情难收爱又怎能退？ | yi fen chen lun ban zhe si xin lie fei,qing nan shou ai you zen neng tui? | korpus-besar |
| 2067 | 一休淡淡一笑，说道：“是的，我输了。 | yi xiu dan dan yi xiao,shuo dao:“shi de,wo shu le。 | korpus-besar |
| 2068 | 一休输了，但是他却赢得了一条实实在在的鱼，赢得了一个生命。 | yi xiu shu le,dan shi ta que ying de le yi tiao shi shi zai zai de yu,ying de le yi ge sheng ming。 | korpus-besar |
| 2069 | 一众社交媒体，包括Facebook和YouTube，正面临着打击由新媒体平台新冠错误信息的压力。 | yi zhong she jiao mei ti,bao kuoFacebookheYouTube,zheng mian lin zhe da ji you xin mei ti ping tai xin guan cuo wu xin xi de ya li。 | korpus-besar |
| 2070 | 一会儿，柳梅梅擦掉眼泪返回到教室，看到还有一些孩子们在哭泣。 | yi hui er,liu mei mei ca diao yan lei fan hui dao jiao shi,kan dao hai you yi xie hai zi men zai ku qi。 | korpus-besar |
| 2071 | 一会儿，过来一个文人，风度翩翩，农夫说明所求之事。 | yi hui er,guo lai yi ge wen ren,feng du pian pian,nong fu shuo ming suo qiu zhi shi。 | korpus-besar |
| 2072 | 一会儿，门口来了个年轻的战士要找许司令员，问是啥关系，战士说，我是老许的班长。 | yi hui er,men kou lai le ge nian qing de zhan shi yao zhao xu si ling yuan,wen shi sha guan xi,zhan shi shuo,wo shi lao xu de ban zhang。 | korpus-besar |
| 2073 | 一会说正确，一会又说错了要纠错；一会又竟然说纠错是错了，要纠错的纠错，如此不断的折腾，政策没有准，政府的公信力何在？ | yi hui shuo zheng que,yi hui you shuo cuo le yao jiu cuo;yi hui you jing ran shuo jiu cuo shi cuo le,yao jiu cuo de jiu cuo,ru ci bu duan de zhe teng,zheng ce mei you zhun,zheng fu de gong xin li he zai? | korpus-besar |
| 2074 | 一位不愿透露姓名的消息人士说，特鲁多和莫尔诺将在星期一会晤以透露如何缩小双方之间的分歧。 | yi wei bu yuan tou lu xing ming de xiao xi ren shi shuo,te lu duo he mo er nuo jiang zai xing qi yi hui wu yi tou lu ru he suo xiao shuang fang zhi jian de fen qi。 | korpus-besar |
| 2075 | 一位与前同事经常接触的前政府高级官员说，福西正试图推出有史以来最雄心勃勃的临床试验，以加快疫苗的开发。 | yi wei yu qian tong shi jing chang jie chu de qian zheng fu gao ji guan yuan shuo,fu xi zheng shi tu tui chu you shi yi lai zui xiong xin bo bo de lin chuang shi yan,yi jia kuai yi miao de kai fa。 | korpus-besar |
| 2076 | 一位从北方来的同志，看到夜长沙人流熙攘、喧嚣热闹，无不感叹南方之夜的繁华与魅力。 | yi wei cong bei fang lai de tong zhi,kan dao ye chang sha ren liu xi rang、xuan xiao re nao,wu bu gan tan nan fang zhi ye de fan hua yu mei li。 | korpus-besar |
| 2077 | 一位先辈看到她的犹豫态度，不声不响地为她做了示范，当他把马桶洗得光洁如新时，他竟然从中舀了一碗水喝了下去！ | yi wei xian bei kan dao ta de you yu tai du,bu sheng bu xiang di wei ta zuo le shi fan,dang ta ba ma tong xi de guang jie ru xin shi,ta jing ran cong zhong yao le yi wan shui he le xia qu! | korpus-besar |
| 2078 | 一位军方司令官说，还有数十名士兵失踪，很可能已被中国俘虏。 | yi wei jun fang si ling guan shuo,hai you shu shi ming shi bing shi zong,hen ke neng yi bei zhong guo fu lu。 | korpus-besar |
| 2079 | 一位叫小男孩长得又高又壮，他的母亲害怕他会成为学校的“小霸王”，对他的要求非常严格，叫他要与人为善，学习忍耐。 | yi wei jiao xiao nan hai zhang de you gao you zhuang,ta de mu qin hai pa ta hui cheng wei xue xiao de“xiao ba wang”,dui ta de yao qiu fei chang yan ge,jiao ta yao yu ren wei shan,xue xi ren nai。 | korpus-besar |
| 2080 | 一位名叫帕特里克·麥克納米的餐廳老闆說，「我們不是在（掙扎著）活下去，而是在死去。 | yi wei ming jiao pa te li ke·mai ke na mi de can ting lao ban shuo,「wo men bu shi zai(zheng zha zhu)huo xia qu,er shi zai si qu。 | korpus-besar |
| 2081 | 一位名叫陈念的女生，饱受同学的凌辱，还被拍裸照发到了网上，她忍无可忍，失手打死了那个欺凌她的富家千金，结果锒铛入狱。 | yi wei ming jiao chen nian de nv sheng,bao shou tong xue de ling ru,hai bei pai luo zhao fa dao le wang shang,ta ren wu ke ren,shi shou da si le na ge qi ling ta de fu jia qian jin,jie guo lang dang ru yu。 | korpus-besar |
| 2082 | 一位哲人曾经说过：一个人的心态就是一个人真正的主人，要么你去驾驭生命，要么是生命驾驭你，而你的心态将决定谁是坐骑，谁是骑师。 | yi wei zhe ren ceng jing shuo guo:yi ge ren de xin tai jiu shi yi ge ren zhen zheng de zhu ren,yao me ni qu jia yu sheng ming,yao me shi sheng ming jia yu ni,er ni de xin tai jiang jue ding shui shi zuo qi,shui shi qi shi。 | korpus-besar |
| 2083 | 一位在淘宝等电商平台均有从业经历的资深电商人士称，纯资讯平台的变现效果相比游戏、电商还是比较差，“年初把自己的广告位、流量位计算一下，再乘以刊例价格，基本就知道能赚多少钱，是一眼能望到头的生意，折腾到头也就是几百亿营收”，该人士告诉新京报记者，这是字节跳动急于向各个领域扩张的原因。 | yi wei zai tao bao deng dian shang ping tai jun you cong ye jing li de zi shen dian shang ren shi cheng,chun zi xun ping tai de bian xian xiao guo xiang bi you xi、dian shang hai shi bi jiao cha,“nian chu ba zi ji de guang gao wei、liu liang wei ji suan yi xia,zai cheng yi kan li jia ge,ji ben jiu zhi dao neng zhuan duo shao qian,shi yi yan neng wang dao tou de sheng yi,zhe teng dao tou ye jiu shi ji bai yi ying shou”,gai ren shi gao su xin jing bao ji zhe,zhe shi zi jie tiao dong ji yu xiang ge ge ling yu kuo zhang de yuan yin。 | korpus-besar |
| 2084 | 一位在職教師向記者坦言，現在校區要求老師網上授課是沒有辦法的辦法，但不同的人有不同的考慮，相信一半以上的教師問題不大，但是有部分老師對科技不是很熟悉，擔心不會熟練操作系統，以至於耽誤教學質量。 | yi wei zai zhi jiao shi xiang ji zhe tan yan,xian zai xiao qu yao qiu lao shi wang shang shou ke shi mei you ban fa de ban fa,dan bu tong de ren you bu tong de kao lv,xiang xin yi ban yi shang de jiao shi wen ti bu da,dan shi you bu fen lao shi dui ke ji bu shi hen shu xi,dan xin bu hui shu lian cao zuo xi tong,yi zhi yu dan wu jiao xue zhi liang。 | korpus-besar |
| 2085 | 一位在黄花机场隔离的来湘留学生，感觉自己出现了焦虑、抑郁倾向，给平台打电话希望得到帮助，平台马上安排英语水平较高的长沙理工大学心理咨询师王鑫为他提供心理支持。 | yi wei zai huang hua ji chang ge li de lai xiang liu xue sheng,gan jue zi ji chu xian le jiao lv、yi yu qing xiang,gei ping tai da dian hua xi wang de dao bang zhu,ping tai ma shang an pai ying yu shui ping jiao gao de chang sha li gong da xue xin li zi xun shi wang xin wei ta ti gong xin li zhi chi。 | korpus-besar |
| 2086 | 一位女子进宫后，当然希望得到皇帝的宠爱，更希望得到皇帝的专宠，另外就是期盼自己给皇帝生个儿子，进一步设法让自己的儿子立为太子。 | yi wei nv zi jin gong hou,dang ran xi wang de dao huang di de chong ai,geng xi wang de dao huang di de zhuan chong,ling wai jiu shi qi pan zi ji gei huang di sheng ge er zi,jin yi bu she fa rang zi ji de er zi li wei tai zi。 | korpus-besar |
| 2087 | 一位孕婦發現嬰兒胎死腹中，引產後由專業的分娩攝影師拍下「出生」照片，並在這位攝影師的網上媒體撰文分享這次傷痛經歷和照片，令到不少網民非常傷感，紛紛向她送上安慰。 | yi wei yun fu fa xian ying er tai si fu zhong,yin chan hou you zhuan ye de fen mian she ying shi pai xia「chu sheng」zhao pian,bing zai zhe wei she ying shi de wang shang mei ti zhuan wen fen xiang zhe ci shang tong jing li he zhao pian,ling dao bu shao wang min fei chang shang gan,fen fen xiang ta song shang an wei。 | korpus-besar |
| 2088 | 一位学者对《环球时报》记者说，一部分共和党人，尤其是居于领导层的建制派，虽然与特朗普三观不符，但并不妨碍借其权力办事。 | yi wei xue zhe dui《huan qiu shi bao》ji zhe shuo,yi bu fen gong he dang ren,you qi shi ju yu ling dao ceng de jian zhi pai,sui ran yu te lang pu san guan bu fu,dan bing bu fang ai jie qi quan li ban shi。 | korpus-besar |
| 2089 | 一位对党对人民事业无限忠诚的杰出无产阶级革命家，终于与世长辞了。 | yi wei dui dang dui ren min shi ye wu xian zhong cheng de jie chu wu chan jie ji ge ming jia,zhong yu yu shi chang ci le。 | korpus-besar |
| 2090 | 一位年轻的男士一上车后，便目不转睛的注视着颈链上那架飞机。 | yi wei nian qing de nan shi yi shang che hou,bian mu bu zhuan jing de zhu shi zhe jing lian shang na jia fei ji。 | korpus-besar |
| 2091 | 一位志愿者说，当被告知用纸笔代替电脑记录捐赠时，他感到震惊。 | yi wei zhi yuan zhe shuo,dang bei gao zhi yong zhi bi dai ti dian nao ji lu juan zeng shi,ta gan dao zhen jing。 | korpus-besar |
| 2092 | 一位患者看到大口呼吸的女医生王美菊，心疼地问。 | yi wei huan zhe kan dao da kou hu xi de nv yi sheng wang mei ju,xin teng di wen。 | korpus-besar |
| 2093 | 一位撫養非裔美國兒童的家長表示，「面對弗洛伊德死亡問題，當孩子問我，爸爸為什麼會這樣，我很難知道該向孩子說些什麼和如何回答他們的問題。 | yi wei fu yang fei yi mei guo er tong de jia zhang biao shi,「mian dui fu luo yi de si wang wen ti,dang hai zi wen wo,ba ba wei shen me hui zhe yang,wo hen nan zhi dao gai xiang hai zi shuo xie shen me he ru he hui da ta men de wen ti。 | korpus-besar |
| 2094 | 一位政府高级官员告诉加拿大广播公司，就业保险和加拿大儿童福利金等款项，将通过现有的安全网络直接发放到个人手里。 | yi wei zheng fu gao ji guan yuan gao su jia na da guang bo gong si,jiu ye bao xian he jia na da er tong fu li jin deng kuan xiang,jiang tong guo xian you de an quan wang luo zhi jie fa fang dao ge ren shou li。 | korpus-besar |
| 2095 | 一位旗下有著眾多球員的著名經紀人表示：「我想對於大多數球員來說，他們會願意接受的。 | yi wei qi xia you zhu zhong duo qiu yuan de zhu ming jing ji ren biao shi:「wo xiang dui yu da duo shu qiu yuan lai shuo,ta men hui yuan yi jie shou de。 | korpus-besar |
| 2096 | 一位村妇，升级为村妇女主席时，她发自内心地赞美希特勒，说如果战争以失败告终，她要用毒气毒死所有德国人。 | yi wei cun fu,sheng ji wei cun fu nv zhu xi shi,ta fa zi nei xin di zan mei xi te lei,shuo ru guo zhan zheng yi shi bai gao zhong,ta yao yong du qi du si suo you de guo ren。 | korpus-besar |
| 2097 | 一位武汉大姐给我买了内衣，她居然猜到我的内衣尺寸。 | yi wei wu han da jie gei wo mai le nei yi,ta ju ran cai dao wo de nei yi chi cun。 | korpus-besar |
| 2098 | 一位水庫旁邊開漁具店的店主表示，「這幾十年來從來沒有聽說過車子掉進水庫，車子開進水庫更沒有過。 | yi wei shui ku pang bian kai yu ju dian de dian zhu biao shi,「zhe ji shi nian lai cong lai mei you ting shuo guo che zi diao jin shui ku,che zi kai jin shui ku geng mei you guo。 | korpus-besar |
| 2099 | 一位父亲发自肺腑的感叹令人动容。 | yi wei fu qin fa zi fei fu de gan tan ling ren dong rong。 | korpus-besar |
| 2100 | 一位白宮高級官員稱，美國將不再對中國、俄羅斯等國「竊取技術、削弱市場公平、秘密轉移新興民用技術建立其軍事力量」的做法視而不見。 | yi wei bai gong gao ji guan yuan cheng,mei guo jiang bu zai dui zhong guo、e luo si deng guo「qie qu ji shu、xue ruo shi chang gong ping、mi mi zhuan yi xin xing min yong ji shu jian li qi jun shi li liang」de zuo fa shi er bu jian。 | korpus-besar |
| 2101 | 一位研究员表示，“他们是一家子，他们肯定和这个课题有关系。 | yi wei yan jiu yuan biao shi,“ta men shi yi jia zi,ta men ken ding he zhe ge ke ti you guan xi。 | korpus-besar |
| 2102 | 一位网友评价说：这就是我心中家乡的样子。 | yi wei wang you ping jia shuo:zhe jiu shi wo xin zhong jia xiang de yang zi。 | korpus-besar |
| 2103 | 一位网友说：这位家长好牛，说出了大家不敢说的话，被绑架了的家长，哪里有什么尊严和自由… | yi wei wang you shuo:zhe wei jia zhang hao niu,shuo chu le da jia bu gan shuo de hua,bei bang jia le de jia zhang,na li you shen me zun yan he zi you... | korpus-besar |
| 2104 | 一位美国官员表示，这次会议的目的不是寻求缓和紧张局势。 | yi wei mei guo guan yuan biao shi,zhe ci hui yi de mu di bu shi xun qiu huan he jin zhang ju shi。 | korpus-besar |
| 2105 | 一位美国记者说：“新冠病毒并未破坏美国，它只是揭开了已经坏掉的东西。 | yi wei mei guo ji zhe shuo:“xin guan bing du bing wei po huai mei guo,ta zhi shi jie kai le yi jing huai diao de dong xi。 | korpus-besar |
| 2106 | 一位老人称赞说：“现在的党员思想觉悟就是高呀！ | yi wei lao ren cheng zan shuo:“xian zai de dang yuan si xiang jue wu jiu shi gao ya! | korpus-besar |
| 2107 | 一位老员工拍了拍他的肩膀说：“冻豆腐也是豆腐啊。 | yi wei lao yuan gong pai le pai ta de jian bang shuo:“dong dou fu ye shi dou fu a。 | korpus-besar |
| 2108 | 一位著名企业家在作报告，一位听众问：“你在事业上取得了巨大的成功，请问，对你来说，最重要的是什么？ | yi wei zhu ming qi ye jia zai zuo bao gao,yi wei ting zhong wen:“ni zai shi ye shang qu de le ju da de cheng gong,qing wen,dui ni lai shuo,zui zhong yao de shi shen me? | korpus-besar |
| 2109 | 一位評論員在微博發布，說：「這兩個人應該退享暮年時光，而不是公開暴露自己的缺點。 | yi wei ping lun yuan zai wei bo fa bu,shuo:「zhe liang ge ren ying gai tui xiang mu nian shi guang,er bu shi gong kai bao lu zi ji de que dian。 | korpus-besar |
| 2110 | 一位记者去拜访一位政治家，目的是想获得有关他的一些丑闻资料。 | yi wei ji zhe qu bai fang yi wei zheng zhi jia,mu di shi xiang huo de you guan ta de yi xie chou wen zi liao。 | korpus-besar |
| 2111 | 一位铁路工人被意外地锁进了一个冷冻车箱里，他清楚地意识到他在冷冻车箱里将要面临的险境，如果出不去，就会冻死。 | yi wei tie lu gong ren bei yi wai di suo jin le yi ge leng dong che xiang li,ta qing chu di yi shi dao ta zai leng dong che xiang li jiang yao mian lin de xian jing,ru guo chu bu qu,jiu hui dong si。 | korpus-besar |
| 2112 | 一位高級顧問說，這次活動預計將類似於週二晚上，拜登在特拉華州威爾明頓的大通中心前在戶外向支持者致敬。 | yi wei gao ji gu wen shuo,zhe ci huo dong yu ji jiang lei shi yu zhou er wan shang,bai deng zai te la hua zhou wei er ming dun de da tong zhong xin qian zai hu wai xiang zhi chi zhe zhi jing。 | korpus-besar |
| 2113 | 一体化发展可以为统筹新旧城市发展转型、区域发展不平衡、提高公共服务等提供新的载体。 | yi ti hua fa zhan ke yi wei tong chou xin jiu cheng shi fa zhan zhuan xing、qu yu fa zhan bu ping heng、ti gao gong gong fu wu deng ti gong xin de zai ti。 | korpus-besar |
| 2114 | 一体后凋，坚贞弗渝，天然良伴，久敬弥笃。 | yi ti hou diao,jian zhen fu yu,tian ran liang ban,jiu jing mi du。 | korpus-besar |
| 2115 | 一体式中控屏为当下流行的设计元素，加之触控式的空调区域，大幅提升了车内科技感。 | yi ti shi zhong kong ping wei dang xia liu xing de she ji yuan su,jia zhi chu kong shi de kong tiao qu yu,da fu ti sheng le che nei ke ji gan。 | korpus-besar |
| 2116 | 一体推进 “三不”，决胜全面小康决战脱贫攻坚。 | yi ti tui jin “san bu”,jue sheng quan mian xiao kang jue zhan tuo pin gong jian。 | korpus-besar |
| 2117 | 一体推进“三不”，强化制度约束。 | yi ti tui jin“san bu”,qiang hua zhi du yue shu。 | korpus-besar |
| 2118 | 一体推进“三不”机制，就是要求党员干部坚持以“忠诚”为本。 | yi ti tui jin“san bu”ji zhi,jiu shi yao qiu dang yuan gan bu jian chi yi“zhong cheng”wei ben。 | korpus-besar |
| 2119 | 一体推进“三不”机制是持续推进全面从严治党的科学思路和有效方法。 | yi ti tui jin“san bu”ji zhi shi chi xu tui jin quan mian cong yan zhi dang de ke xue si lu he you xiao fang fa。 | korpus-besar |
| 2120 | 一体推进“三不”的前提是不敢腐，要始终保持惩治腐败高压态势，为“不能”“不想”创造条件。 | yi ti tui jin“san bu”de qian ti shi bu gan fu,yao shi zhong bao chi cheng zhi fu bai gao ya tai shi,wei“bu neng”“bu xiang”chuang zao tiao jian。 | korpus-besar |
| 2121 | 一体推进不敢腐、不能腐、不想腐不仅是反腐败斗争的基本方针，也是新时代全面从严治党的重要方略。 | yi ti tui jin bu gan fu、bu neng fu、bu xiang fu bu jin shi fan fu bai dou zheng de ji ben fang zhen,ye shi xin shi dai quan mian cong yan zhi dang de zhong yao fang lve。 | korpus-besar |
| 2122 | 一体推进不敢腐、不能腐、不想腐，必须把握内在联系，不断总结经验，立足新的实践，积极探索不敢腐、不能腐、不想腐贯通融合的实现途径、有效载体、具体办法，切实把这一方针方略贯彻好、运用好，推动纪检监察工作高质量发展。 | yi ti tui jin bu gan fu、bu neng fu、bu xiang fu,bi xu ba wo nei zai lian xi,bu duan zong jie jing yan,li zu xin de shi jian,ji ji tan suo bu gan fu、bu neng fu、bu xiang fu guan tong rong he de shi xian tu jing、you xiao zai ti、ju ti ban fa,qie shi ba zhe yi fang zhen fang lve guan che hao、yun yong hao,tui dong ji jian jian cha gong zuo gao zhi liang fa zhan。 | korpus-besar |
| 2123 | 一体推进不敢腐、不能腐、不想腐，必须把握内在联系，同向发力。 | yi ti tui jin bu gan fu、bu neng fu、bu xiang fu,bi xu ba wo nei zai lian xi,tong xiang fa li。 | korpus-besar |
| 2124 | 一体推进不敢腐、不能腐、不想腐，进一步巩固和发展反腐败斗争压倒性胜利。 | yi ti tui jin bu gan fu、bu neng fu、bu xiang fu,jin yi bu gong gu he fa zhan fan fu bai dou zheng ya dao xing sheng li。 | korpus-besar |
| 2125 | 一体推进不能腐、不敢腐、不想腐机制是铲除腐败根源的重要法宝。 | yi ti tui jin bu neng fu、bu gan fu、bu xiang fu ji zhi shi chan chu fu bai gen yuan de zhong yao fa bao。 | korpus-besar |
| 2126 | 」，一個全新推出的免費手機應用程式，旨在幫助香港人舉報歧視案件，以作進一步調查和研究公共政策。 | 」,yi ge quan xin tui chu de mian fei shou ji ying yong cheng shi,zhi zai bang zhu xiang gang ren ju bao qi shi an jian,yi zuo jin yi bu diao cha he yan jiu gong gong zheng ce。 | korpus-besar |
| 2127 | 一個月後，探員拘捕三男三女（十五歲至十八歲）助查，當中有五人為未成年人士，他們報稱學生及無業。 | yi ge yue hou,tan yuan ju bu san nan san nv(shi wu sui zhi shi ba sui)zhu cha,dang zhong you wu ren wei wei cheng nian ren shi,ta men bao cheng xue sheng ji wu ye。 | korpus-besar |
| 2128 | 一個有經驗的政客，無論是總統或是少數派的參議員或眾議員，都可以利用交換利益的方式，遊刃有餘通過一些法案。 | yi ge you jing yan de zheng ke,wu lun shi zong tong huo shi shao shu pai de can yi yuan huo zhong yi yuan,dou ke yi li yong jiao huan li yi de fang shi,you ren you yu tong guo yi xie fa an。 | korpus-besar |
| 2129 | 一個由食品毒物、流行病和公共衛生專家組成的工作小組會檢視相關公司數據，包括那些雞肉如何處理、生產和測試安全，才作出批准。 | yi ge you shi pin du wu、liu xing bing he gong gong wei sheng zhuan jia zu cheng de gong zuo xiao zu hui jian shi xiang guan gong si shu ju,bao kuo na xie ji rou ru he chu li、sheng chan he ce shi an quan,cai zuo chu pi zhun。 | korpus-besar |
| 2130 | 一、六十年代末，物质较为缺乏，尤其是像虎骨酒这种高档商品，在市场上更加稀少了。 | yi、liu shi nian dai mo,wu zhi jiao wei que fa,you qi shi xiang hu gu jiu zhe zhong gao dang shang pin,zai shi chang shang geng jia xi shao le。 | korpus-besar |
| 2131 | 一共一二百里的路程，并不算长，但是要把这个高大笨重又无法拆卸的锅炉通过陡峭的山路运到黄崖洞，常规的方法是行不通的。 | yi gong yi er bai li de lu cheng,bing bu suan zhang,dan shi yao ba zhe ge gao da ben zhong you wu fa chai xie de guo lu tong guo dou qiao de shan lu yun dao huang ya dong,chang gui de fang fa shi xing bu tong de。 | korpus-besar |
| 2132 | 一凉逐梦甦肝脏，万壑丘涛翻瓦片。 | yi liang zhu meng su gan zang,wan he qiu tao fan wa pian。 | korpus-besar |
| 2133 | 一出呢隻機嘅時候已經係咁… | yi chu ne zhi ji kai shi hou yi jing xi gan... | korpus-besar |
| 2134 | 一刀切”式的要求店招统一，便是轻视了招牌的丰富功能，磨灭了店铺的个性化元素，难以激发顾客的兴趣和印象，其影响的不仅是美感，更是店铺的发展与传承。 | yi dao qie”shi de yao qiu dian zhao tong yi,bian shi qing shi le zhao pai de feng fu gong neng,mo mie le dian pu de ge xing hua yuan su,nan yi ji fa gu ke de xing qu he yin xiang,qi ying xiang de bu jin shi mei gan,geng shi dian pu de fa zhan yu chuan cheng。 | korpus-besar |
| 2135 | 一分团吸收了几十名坚决要求参军南下的教授、学者及研究生，组成一个研究班。 | yi fen tuan xi shou le ji shi ming jian jue yao qiu can jun nan xia de jiao shou、xue zhe ji yan jiu sheng,zu cheng yi ge yan jiu ban。 | korpus-besar |
| 2136 | “一分钟还没有，就听到下面砰的一声。 | “yi fen zhong hai mei you,jiu ting dao xia mian peng de yi sheng。 | korpus-besar |
| 2137 | 一切为了人民群众，从建党开始，党就把为人民谋幸福，为中华民族谋复兴作为党的初心使命，并为之奋斗。 | yi qie wei le ren min qun zhong,cong jian dang kai shi,dang jiu ba wei ren min mou xing fu,wei zhong hua min zu mou fu xing zuo wei dang de chu xin shi ming,bing wei zhi fen dou。 | korpus-besar |
| 2138 | 一切为了人民，行动依靠人民。 | yi qie wei le ren min,xing dong yi kao ren min。 | korpus-besar |
| 2139 | 一切为了大局，一切为了集体，一切为了革命胜利，保持高度的组织纪律性，这是长征胜利的重要因素，也是长征精神的重要方面。 | yi qie wei le da ju,yi qie wei le ji ti,yi qie wei le ge ming sheng li,bao chi gao du de zu zhi ji lv xing,zhe shi chang zheng sheng li de zhong yao yin su,ye shi chang zheng jing shen de zhong yao fang mian。 | korpus-besar |
| 2140 | “一切为民者，则民向往之”。 | “yi qie wei min zhe,ze min xiang wang zhi”。 | korpus-besar |
| 2141 | 一切准备好后，他信心十足，首先把家里的老窗户换成大玻璃窗，家里真的亮了许多，有时还见到了阳光。 | yi qie zhun bei hao hou,ta xin xin shi zu,shou xian ba jia li de lao chuang hu huan cheng da bo li chuang,jia li zhen de liang le xu duo,you shi hai jian dao le yang guang。 | korpus-besar |
| 2142 | 一切国家机关和国家工作人员必须依靠人民的支持，经常保持同人民的密切联系，倾听人民的意见和建议，接受人民的监督，努力为人民服务。 | yi qie guo jia ji guan he guo jia gong zuo ren yuan bi xu yi kao ren min de zhi chi,jing chang bao chi tong ren min de mi qie lian xi,qing ting ren min de yi jian he jian yi,jie shou ren min de jian du,nu li wei ren min fu wu。 | korpus-besar |
| 2143 | 一切形式主义官僚注意的行为和想法都要全力戒除，将其归入到不忘初心、牢记使命的制度中，理论学习、检视问题、抓实整治要建立健全长效的机制。 | yi qie xing shi zhu yi guan liao zhu yi de xing wei he xiang fa dou yao quan li jie chu,jiang qi gui ru dao bu wang chu xin、lao ji shi ming de zhi du zhong,li lun xue xi、jian shi wen ti、zhua shi zheng zhi yao jian li jian quan zhang xiao de ji zhi。 | korpus-besar |
| 2144 | 一切的一切，的不是我们所能完全想得到的。 | yi qie de yi qie,de bu shi wo men suo neng wan quan xiang de dao de。 | korpus-besar |
| 2145 | 一切皆有可能，没有解决不了的困难，只有不想解决的困难。 | yi qie jie you ke neng,mei you jie jue bu liao de kun nan,zhi you bu xiang jie jue de kun nan。 | korpus-besar |
| 2146 | 一切美好的蓝图都是一招一式干出来的。 | yi qie mei hao de lan tu dou shi yi zhao yi shi gan chu lai de。 | korpus-besar |
| 2147 | 一切违反宪法和法律的行为，必须予以追究。 | yi qie wei fan xian fa he fa lv de xing wei,bi xu yu yi zhui jiu。 | korpus-besar |
| 2148 | “一切都陷入了停顿，”阿穆尔旅行社(Amurturist)总经理朱莉娅·塔维托娃(Julia Tavitova)说，这家俄罗斯公司一度依赖中国游客填满它在阿穆尔河俄罗斯一侧经营的酒店。 | “yi qie dou xian ru le ting dun,”a mu er lv xing she(Amurturist)zong jing li zhu li ya·ta wei tuo wa(Julia Tavitova)shuo,zhe jia e luo si gong si yi du yi lai zhong guo you ke tian man ta zai a mu er he e luo si yi ce jing ying de jiu dian。 | korpus-besar |
| 2149 | 一切顺利的话，乐园会在今夏东京奥运举办前开张。 | yi qie shun li de hua,le yuan hui zai jin xia dong jing ao yun ju ban qian kai zhang。 | korpus-besar |
| 2150 | 一列员工集体跪在一排端坐的员工面前，自扇耳光、疯狂拍地… | yi lie yuan gong ji ti gui zai yi pai duan zuo de yuan gong mian qian,zi shan er guang、feng kuang pai di... | korpus-besar |
| 2151 | 这画面是魔怔呢，魔怔呢，还是魔怔呢？ | zhe hua mian shi mo zheng ne,mo zheng ne,hai shi mo zheng ne? | korpus-besar |
| 2152 | 一则昨天刊发在《深圳特区报》的联合声明，让市场上近来传得沸沸扬扬的华为出售荣耀一事落锤。 | yi ze zuo tian kan fa zai《shen zhen te qu bao》de lian he sheng ming,rang shi chang shang jin lai chuan de fei fei yang yang de hua wei chu shou rong yao yi shi luo chui。 | korpus-besar |
| 2153 | 一到春天吹东风，家里就猪屎味、屎尿味交织。 | yi dao chun tian chui dong feng,jia li jiu zhu shi wei、shi niao wei jiao zhi。 | korpus-besar |
| 2154 | 一刺客追上赵宣子后，一照面，惊道：“竟然是您，请让我代您死吧。 | yi ci ke zhui shang zhao xuan zi hou,yi zhao mian,jing dao:“jing ran shi nin,qing rang wo dai nin si ba。 | korpus-besar |
| 2155 | 一則，兩個相對獨立的家庭，使得孩子處在一種相對分裂的家庭氛圍中，大概率會缺少父愛或母愛，父母輩的生存、生理和家庭問題貌似得到了有效解決，其實是將危害延續到下一代，原生家庭的脆弱會導致孩子成長的心理失衡。 | yi ze,liang ge xiang dui du li de jia ting,shi de hai zi chu zai yi zhong xiang dui fen lie de jia ting fen wei zhong,da gai lv hui que shao fu ai huo mu ai,fu mu bei de sheng cun、sheng li he jia ting wen ti mao si de dao le you xiao jie jue,qi shi shi jiang wei hai yan xu dao xia yi dai,yuan sheng jia ting de cui ruo hui dao zhi hai zi cheng zhang de xin li shi heng。 | korpus-besar |
| 2156 | 一半在土里安详，一半在风里飞扬，一半洒落阴凉，一半沐浴阳光，非常沉默非常骄傲，从不依靠 从不寻找。 | yi ban zai tu li an xiang,yi ban zai feng li fei yang,yi ban sa luo yin liang,yi ban mu yu yang guang,fei chang chen mo fei chang jiao ao,cong bu yi kao cong bu xun zhao。 | korpus-besar |
| 2157 | 一句“再晚也要把地图挂起来”，体现了粟裕同志满脑子都在想打仗、钻打仗。 | yi ju“zai wan ye yao ba di tu gua qi lai”,ti xian le su yu tong zhi man nao zi dou zai xiang da zhang、zuan da zhang。 | korpus-besar |
| 2158 | 一句古诗“横看成岭侧成峰，远近高低各不同。 | yi ju gu shi“heng kan cheng ling ce cheng feng,yuan jin gao di ge bu tong。 | korpus-besar |
| 2159 | 一句无心的网络评论将会引起未知的波动，每一个恶评都是对他人善良举动的吹毛求疵，民众的理解与支持，都将为他人下一次善良举动予以无限的勇气。 | yi ju wu xin de wang luo ping lun jiang hui yin qi wei zhi de bo dong,mei yi ge e ping dou shi dui ta ren shan liang ju dong de chui mao qiu ci,min zhong de li jie yu zhi chi,dou jiang wei ta ren xia yi ci shan liang ju dong yu yi wu xian de yong qi。 | korpus-besar |
| 2160 | 一句无心的话，也许会引发口角；一句温暖的话，也许会让人感恩；一句尖刻的话，也许会让人心痛；一句适时的话，也许会化解矛盾；一句知心的话，也许会治愈伤口。 | yi ju wu xin de hua,ye xu hui yin fa kou jiao;yi ju wen nuan de hua,ye xu hui rang ren gan en;yi ju jian ke de hua,ye xu hui rang ren xin tong;yi ju shi shi de hua,ye xu hui hua jie mao dun;yi ju zhi xin de hua,ye xu hui zhi yu shang kou。 | korpus-besar |
| 2161 | 一句真诚的赞美，可能胜过千万次严厉的责备。 | yi ju zhen cheng de zan mei,ke neng sheng guo qian wan ci yan li de ze bei。 | korpus-besar |
| 2162 | 一句话，不管是视频里，还是现实里，种田总是累的。 | yi ju hua,bu guan shi shi pin li,hai shi xian shi li,zhong tian zong shi lei de。 | korpus-besar |
| 2163 | 一句话，严酷的生活环境造就了他勤奋好学、坚韧不拔、宽容严谨的优秀品格。 | yi ju hua,yan ku de sheng huo huan jing zao jiu le ta qin fen hao xue、jian ren bu ba、kuan rong yan jin de you xiu pin ge。 | korpus-besar |
| 2164 | 一句话，他们觉得，女方见异思迁，不是自己的原因，而是女方不够坚定，经不起诱惑，水性杨花… | yi ju hua,ta men jue de,nv fang jian yi si qian,bu shi zi ji de yuan yin,er shi nv fang bu gou jian ding,jing bu qi you huo,shui xing yang hua... | korpus-besar |
| 2165 | 一句话，写作时评文，一日胜过一日艰险。 | yi ju hua,xie zuo shi ping wen,yi ri sheng guo yi ri jian xian。 | korpus-besar |
| 2166 | 一句话“勤洗手，出门戴口罩”。 | yi ju hua“qin xi shou,chu men dai kou zhao”。 | korpus-besar |
| 2167 | 一句话，就是认真贯彻落实习近平总书记强调的“科学防治、精准施策”。 | yi ju hua,jiu shi ren zhen guan che luo shi xi jin ping zong shu ji qiang diao de“ke xue fang zhi、jing zhun shi ce”。 | korpus-besar |
| 2168 | 一句话，除警察之外的无罪监视都是违法！ | yi ju hua,chu jing cha zhi wai de wu zui jian shi dou shi wei fa! | korpus-besar |
| 2169 | 一只小老鼠认为自己很渺小，总是自卑的羡慕别人。 | yi zhi xiao lao shu ren wei zi ji hen miao xiao,zong shi zi bei de xian mu bie ren。 | korpus-besar |
| 2170 | 一只成年的美洲鹰，是体重达到二十公斤，两翼自然展开达到三公尺的巨鸟 … | yi zhi cheng nian de mei zhou ying,shi ti zhong da dao er shi gong jin,liang yi zi ran zhan kai da dao san gong chi de ju niao ... | korpus-besar |
| 2171 | 在海面上飞行时，一个俯冲下来，就能抓起一只小海豹飞上天空。 | zai hai mian shang fei xing shi,yi ge fu chong xia lai,jiu neng zhua qi yi zhi xiao hai bao fei shang tian kong。 | korpus-besar |
| 2172 | 一只灰黑色的虱子有米粒那么大，白色的虱虮一串串地粘在头发上，头发上就好像撒满了白芝麻。 | yi zhi hui hei se de shi zi you mi li na me da,bai se de shi ji yi chuan chuan di zhan zai tou fa shang,tou fa shang jiu hao xiang sa man le bai zhi ma。 | korpus-besar |
| 2173 | 一只蝴蝶扇动翅膀可以引起全球气候的改变，可见细节的变化对整体的作用极为重要。 | yi zhi hu die shan dong chi bang ke yi yin qi quan qiu qi hou de gai bian,ke jian xi jie de bian hua dui zheng ti de zuo yong ji wei zhong yao。 | korpus-besar |
| 2174 | 一只钻戒在灯光的照耀下闪出夺目的光彩，可是这光芒却刺痛了她的双眼。 | yi zhi zuan jie zai deng guang de zhao yao xia shan chu duo mu de guang cai,ke shi zhe guang mang que ci tong le ta de shuang yan。 | korpus-besar |
| 2175 | 一台台呼吸机源源不断奔赴抗疫“火线”，进入火神山、雷神山等多家重点救治单位，用于重症和危重症患者的救治，甚至被称为是“救命机”。 | yi tai tai hu xi ji yuan yuan bu duan ben fu kang yi“huo xian”,jin ru huo shen shan、lei shen shan deng duo jia zhong dian jiu zhi dan wei,yong yu zhong zheng he wei zhong zheng huan zhe de jiu zhi,shen zhi bei cheng wei shi“jiu ming ji”。 | korpus-besar |
| 2176 | 一同出席會議的官員包括運輸及房屋局局長陳帆、食物及衞生局局長陳肇始、創新及科技局局長薛永恒、政制及內地事務局局長曾國衞、財經事務及庫務局局長許正宇和行政長官辦公室主任陳國基；保安局局長李家超亦出席與深圳市領導的會面。 | yi tong chu xi hui yi de guan yuan bao kuo yun shu ji fang wu ju ju zhang chen fan、shi wu ji wei sheng ju ju zhang chen zhao shi、chuang xin ji ke ji ju ju zhang xue yong heng、zheng zhi ji nei di shi wu ju ju zhang ceng guo wei、cai jing shi wu ji ku wu ju ju zhang xu zheng yu he xing zheng zhang guan ban gong shi zhu ren chen guo ji;bao an ju ju zhang li jia chao yi chu xi yu shen zhen shi ling dao de hui mian。 | korpus-besar |
| 2177 | 一同返乡创业的彭勇感叹：“碰上好时代，政府在资水修建了几座水利设施，洪水也没有以前那么凶猛了，鱼塘开始慢慢回本。 | yi tong fan xiang chuang ye de peng yong gan tan:“peng shang hao shi dai,zheng fu zai zi shui xiu jian le ji zuo shui li she shi,hong shui ye mei you yi qian na me xiong meng le,yu tang kai shi man man hui ben。 | korpus-besar |
| 2178 | 一名中国军官走到屋子另一端，拿起电话命令：“立即将日本洽降代表带来，只准四人，不准携带武器！ | yi ming zhong guo jun guan zou dao wu zi ling yi duan,na qi dian hua ming ling:“li ji jiang ri ben qia jiang dai biao dai lai,zhi zhun si ren,bu zhun xie dai wu qi! | korpus-besar |
| 2179 | 一名为该项目提供建议的美国医生被派驻在中国疾控中心，与即将在全中国各地任职的受训人员建立起了关系，并且与中国医生有社交往来。 | yi ming wei gai xiang mu ti gong jian yi de mei guo yi sheng bei pai zhu zai zhong guo ji kong zhong xin,yu ji jiang zai quan zhong guo ge di ren zhi de shou xun ren yuan jian li qi le guan xi,bing qie yu zhong guo yi sheng you she jiao wang lai。 | korpus-besar |
| 2180 | 一名主持人宣称，特朗普与拜登支持者之间“不只有言语攻击，还发生了肢体冲突”。 | yi ming zhu chi ren xuan cheng,te lang pu yu bai deng zhi chi zhe zhi jian“bu zhi you yan yu gong ji,hai fa sheng le zhi ti chong tu”。 | korpus-besar |
| 2181 | 一名共和黨人說：「這些選情告急的參議員，不可以公開鮮明地否定特朗普。 | yi ming gong he dang ren shuo:「zhe xie xuan qing gao ji de can yi yuan,bu ke yi gong kai xian ming di fou ding te lang pu。 | korpus-besar |
| 2182 | 一名共和黨監票員指稱那些選票在截止時間後抵達，而選舉官員稱它們準時到達。 | yi ming gong he dang jian piao yuan zhi cheng na xie xuan piao zai jie zhi shi jian hou di da,er xuan ju guan yuan cheng ta men zhun shi dao da。 | korpus-besar |
| 2183 | 一名兵库县警员说，集会是日本黑社会团体维持组织运作的重要手段。 | yi ming bing ku xian jing yuan shuo,ji hui shi ri ben hei she hui tuan ti wei chi zu zhi yun zuo de zhong yao shou duan。 | korpus-besar |
| 2184 | 一名加大聖地牙哥分校（UCSD）新生的母親伊麗莎白（Elizabeth Meckert），終於可以稍稍鬆一口氣，因為他的兒子在智慧型手機上設置了警報系統，讓他知道自己是否與最近進行新冠病毒檢測呈陽性的人有接觸。 | yi ming jia da sheng di ya ge fen xiao(UCSD)xin sheng de mu qin yi li sha bai(Elizabeth Meckert),zhong yu ke yi shao shao song yi kou qi,yin wei ta de er zi zai zhi hui xing shou ji shang she zhi le jing bao xi tong,rang ta zhi dao zi ji shi fou yu zui jin jin xing xin guan bing du jian ce cheng yang xing de ren you jie chu。 | korpus-besar |
| 2185 | 一名匿名醫生說：「洛杉磯將會成為紐約市，屍體堆積如山，很有可能在新的一年成為世界疫情熱區。 | yi ming ni ming yi sheng shuo:「luo shan ji jiang hui cheng wei niu yue shi,shi ti dui ji ru shan,hen you ke neng zai xin de yi nian cheng wei shi jie yi qing re qu。 | korpus-besar |
| 2186 | 一名十五歲惡女，疑不滿十二歲女網友「抹黑」她涉盜竊被捕，前午糾同近二十人「教訓」女網友，事主兩度當街遭人掌摑共二十巴，有途人不值所為報案，警方趕至拘捕三名包括主謀在內涉案少女，女童則拒絕送院。 | yi ming shi wu sui e nv,yi bu man shi er sui nv wang you「mo hei」ta she dao qie bei bu,qian wu jiu tong jin er shi ren「jiao xun」nv wang you,shi zhu liang du dang jie zao ren zhang guai gong er shi ba,you tu ren bu zhi suo wei bao an,jing fang gan zhi ju bu san ming bao kuo zhu mou zai nei she an shao nv,nv tong ze ju jue song yuan。 | korpus-besar |
| 2187 | 一名南加的檢查員就認為，在未經新冠篩檢就送州檢查員執行任務是不合理的，養老院不應讓他們進入，但又礙於檢查員代表州衛生署而無法拒絕。 | yi ming nan jia de jian cha yuan jiu ren wei,zai wei jing xin guan shai jian jiu song zhou jian cha yuan zhi xing ren wu shi bu he li de,yang lao yuan bu ying rang ta men jin ru,dan you ai yu jian cha yuan dai biao zhou wei sheng shu er wu fa ju jue。 | korpus-besar |
| 2188 | 一名叫王建川的战士，在一次边境重大军事行动中壮烈牺牲。 | yi ming jiao wang jian chuan de zhan shi,zai yi ci bian jing zhong da jun shi xing dong zhong zhuang lie xi sheng。 | korpus-besar |
| 2189 | 一名合格的共产党员，要具有高尚的道德情操和健康的生活情趣，带头践行社会主义核心价值观，自觉加强品德修养、党性锻炼和政治历练。 | yi ming he ge de gong chan dang yuan,yao ju you gao shang de dao de qing cao he jian kang de sheng huo qing qu,dai tou jian xing she hui zhu yi he xin jia zhi guan,zi jue jia qiang pin de xiu yang、dang xing duan lian he zheng zhi li lian。 | korpus-besar |
| 2190 | 一名合格的纪检监察干部一定要牢记自己肩上的责任，真正负起责任，履行好监督保障执行、促进完善发展的基本职能职责，才能承担起应当承担的任务，完成好应当完成的使命，推进新时代纪检监察工作高质量发展。 | yi ming he ge de ji jian jian cha gan bu yi ding yao lao ji zi ji jian shang de ze ren,zhen zheng fu qi ze ren,lv xing hao jian du bao zhang zhi xing、cu jin wan shan fa zhan de ji ben zhi neng zhi ze,cai neng cheng dan qi ying dang cheng dan de ren wu,wan cheng hao ying dang wan cheng de shi ming,tui jin xin shi dai ji jian jian cha gong zuo gao zhi liang fa zhan。 | korpus-besar |
| 2191 | 一名在當地街道工作的北大法學院碩士更現身說法，稱工作充實，收入亦符合預期，自己很滿意。 | yi ming zai dang di jie dao gong zuo de bei da fa xue yuan shuo shi geng xian shen shuo fa,cheng gong zuo chong shi,shou ru yi fu he yu qi,zi ji hen man yi。 | korpus-besar |
| 2192 | 一名在香港反修例示威中涉嫌暴動被捕的中大女學生，據報獲德國政治庇護。 | yi ming zai xiang gang fan xiu li shi wei zhong she xian bao dong bei bu de zhong da nv xue sheng,ju bao huo de guo zheng zhi bi hu。 | korpus-besar |
| 2193 | 一名女子下午在清水灣昏迷，送院搶救。 | yi ming nv zi xia wu zai qing shui wan hun mi,song yuan qiang jiu。 | korpus-besar |
| 2194 | 一名女子今早懷疑在巴士上被男乘客非禮。 | yi ming nv zi jin zao huai yi zai ba shi shang bei nan cheng ke fei li。 | korpus-besar |
| 2195 | 一名女店員聲稱被他襲擊，向店內的保安員求助。 | yi ming nv dian yuan sheng cheng bei ta xi ji,xiang dian nei de bao an yuan qiu zhu。 | korpus-besar |
| 2196 | 」一名女醫護人員試圖上前安慰，但醫生卻將她推開並稱：「我沒有鬧，這病床上那麼多，我怎麼辦？ | 」yi ming nv yi hu ren yuan shi tu shang qian an wei,dan yi sheng que jiang ta tui kai bing cheng:「wo mei you nao,zhe bing chuang shang na me duo,wo zen me ban? | korpus-besar |
| 2197 | 一名戴上監察手帶的老翁，昨日被發現在深水埗富昌邨出現，並曾到南昌薈的大快活企圖用餐，其後被途人發現，並由區議員到場後報警。 | yi ming dai shang jian cha shou dai de lao weng,zuo ri bei fa xian zai shen shui bu fu chang cun chu xian,bing ceng dao nan chang hui de da kuai huo qi tu yong can,qi hou bei tu ren fa xian,bing you qu yi yuan dao chang hou bao jing。 | korpus-besar |
| 2198 | 一名救護員，前午在將軍澳消防及救護學院參加年度體能測驗，他跑畢四千八百米長跑後突不適暈倒，送往將軍澳醫院再轉送聯合醫院，一度性命垂危，至昨日好轉情況嚴重，處方強調事主當時沒有戴口罩跑步。 | yi ming jiu hu yuan,qian wu zai jiang jun ao xiao fang ji jiu hu xue yuan can jia nian du ti neng ce yan,ta pao bi si qian ba bai mi zhang pao hou tu bu shi yun dao,song wang jiang jun ao yi yuan zai zhuan song lian he yi yuan,yi du xing ming chui wei,zhi zuo ri hao zhuan qing kuang yan zhong,chu fang qiang diao shi zhu dang shi mei you dai kou zhao pao bu。 | korpus-besar |
| 2199 | 一名来自意大利的旅客在岛上度过一周后出现发烧症状，病毒检测呈阳性，他的伴侣随后也被确诊。 | yi ming lai zi yi da li de lv ke zai dao shang du guo yi zhou hou chu xian fa shao zheng zhuang,bing du jian ce cheng yang xing,ta de ban lv sui hou ye bei que zhen。 | korpus-besar |
| 2200 | 一名梅根的舊閨密說，這遲早會發生，一切只是時間問題。 | yi ming mei gen de jiu gui mi shuo,zhe chi zao hui fa sheng,yi qie zhi shi shi jian wen ti。 | korpus-besar |
| 2201 | 一名欧盟外交官指出，美国游客被允许入境的可能性“微乎其微”。 | yi ming ou meng wai jiao guan zhi chu,mei guo you ke bei yun xu ru jing de ke neng xing“wei hu qi wei”。 | korpus-besar |
| 2202 | 一名正值當打之年的球員，體力竟如此不堪，這也讓本就缺乏跑動的巴塞隆拿中後場雪上加霜。 | yi ming zheng zhi dang da zhi nian de qiu yuan,ti li jing ru ci bu kan,zhe ye rang ben jiu que fa pao dong de ba sai long na zhong hou chang xue shang jia shuang。 | korpus-besar |
| 2203 | 一名民主党人士说，林卓廷和许智峰一直在屯门抗议活动中担当调解人，那次抗议活动开始时是和平的，后来演变为暴力事件。 | yi ming min zhu dang ren shi shuo,lin zhuo ting he xu zhi feng yi zhi zai tun men kang yi huo dong zhong dan dang tiao jie ren,na ci kang yi huo dong kai shi shi shi he ping de,hou lai yan bian wei bao li shi jian。 | korpus-besar |
| 2204 | 一名民主黨官員也因過早地聲稱拜登贏得了威斯康辛州而被貼標籤。 | yi ming min zhu dang guan yuan ye yin guo zao di sheng cheng bai deng ying de le wei si kang xin zhou er bei tie biao qian。 | korpus-besar |
| 2205 | 一名消息人士短暫向記者表示，住宅並沒有太大損壞，但接著就建議媒體向謝家華的律師查詢。 | yi ming xiao xi ren shi duan zan xiang ji zhe biao shi,zhu zhai bing mei you tai da sun huai,dan jie zhu jiu jian yi mei ti xiang xie jia hua de lv shi cha xun。 | korpus-besar |
| 2206 | 一名消防官員透露，目前面臨最大問題是大火燃燒地區數十年來未發生過火災，植物非常茂盛濃密。 | yi ming xiao fang guan yuan tou lu,mu qian mian lin zui da wen ti shi da huo ran shao di qu shu shi nian lai wei fa sheng guo huo zai,zhi wu fei chang mao sheng nong mi。 | korpus-besar |
| 2207 | 一名淘寶官方職員表示由於張女士的賬號多次出現退款情況，觸發平台機制自動封鎖張女士的賬號。 | yi ming tao bao guan fang zhi yuan biao shi you yu zhang nv shi de zhang hao duo ci chu xian tui kuan qing kuang,chu fa ping tai ji zhi zi dong feng suo zhang nv shi de zhang hao。 | korpus-besar |
| 2208 | 一名為梅迪納(Eric Medina)的慣者，他過去三週內因涉嫌盜竊汽車而遭到警方逮捕四次，最後都因零保釋金政策而被釋放。 | yi ming wei mei di na(Eric Medina)de guan zhe,ta guo qu san zhou nei yin she xian dao qie qi che er zao dao jing fang dai bu si ci,zui hou dou yin ling bao shi jin zheng ce er bei shi fang。 | korpus-besar |
| 2209 | 一名用户在社交媒体网站新浪微博上写道：“看似虎虎生风的现行体制，一次治理危机就被冲垮成这个样子。 | yi ming yong hu zai she jiao mei ti wang zhan xin lang wei bo shang xie dao:“kan shi hu hu sheng feng de xian xing ti zhi,yi ci zhi li wei ji jiu bei chong kua cheng zhe ge yang zi。 | korpus-besar |
| 2210 | 一名男子在广州被称为“非洲村”的小区散步。 | yi ming nan zi zai guang zhou bei cheng wei“fei zhou cun”de xiao qu san bu。 | korpus-besar |
| 2211 | 一名男子戴口罩在威尼斯木板道上騎三輪車。 | yi ming nan zi dai kou zhao zai wei ni si mu ban dao shang qi san lun che。 | korpus-besar |
| 2212 | 一名男子早上六時許，在油麻地吳松街近寧波街疑因金錢問題與兩名南亞漢爭執，期間遭對方以木結他襲擊。 | yi ming nan zi zao shang liu shi xu,zai you ma di wu song jie jin ning bo jie yi yin jin qian wen ti yu liang ming nan ya han zheng zhi,qi jian zao dui fang yi mu jie ta xi ji。 | korpus-besar |
| 2213 | 一名男子混亂中倒地，表情痛苦，現場急救員上前協助，救護車接報到場，救護員將傷者送上擔架上車送院。 | yi ming nan zi hun luan zhong dao di,biao qing tong ku,xian chang ji jiu yuan shang qian xie zhu,jiu hu che jie bao dao chang,jiu hu yuan jiang shang zhe song shang dan jia shang che song yuan。 | korpus-besar |
| 2214 | 一名男子醒来时感觉不错，虽然也许身子有点沉，但没什么异常。 | yi ming nan zi xing lai shi gan jue bu cuo,sui ran ye xu shen zi you dian chen,dan mei shen me yi chang。 | korpus-besar |
| 2215 | 一名知情人士表示，特朗普政府似乎还准备在周五，该许可证允许美国企业继续与华为开展业务，即使该公司去年被列入黑名单。 | yi ming zhi qing ren shi biao shi,te lang pu zheng fu si hu hai zhun bei zai zhou wu,gai xu ke zheng yun xu mei guo qi ye ji xu yu hua wei kai zhan ye wu,ji shi gai gong si qu nian bei lie ru hei ming dan。 | korpus-besar |
| 2216 | 一名租戶在洛杉磯縣高等法院提起訴訟，指控該建築物業主道格拉斯艾默特有限公司（Douglas Emmett Inc. | yi ming zu hu zai luo shan ji xian gao deng fa yuan ti qi su song,zhi kong gai jian zhu wu ye zhu dao ge la si ai mo te you xian gong si(Douglas Emmett Inc. | korpus-besar |
| 2217 | 一名英國經紀加利威廉斯正積極推動此計畫，更獲珀斯參議員葛林史特爾全力支持，惟白禮頓等球隊表態反對中立場作賽。 | yi ming ying guo jing ji jia li wei lian si zheng ji ji tui dong ci ji hua,geng huo po si can yi yuan ge lin shi te er quan li zhi chi,wei bai li dun deng qiu dui biao tai fan dui zhong li chang zuo sai。 | korpus-besar |
| 2218 | 一名華裔男子涉嫌將大批仿冒品牌電器，包括蘋果無線耳機，三星充電器等，從中國大陸偷運入紐牟厚利，被捕後於本周在聯邦南區法庭被控罪。 | yi ming hua yi nan zi she xian jiang da pi fang mao pin pai dian qi,bao kuo ping guo wu xian er ji,san xing chong dian qi deng,cong zhong guo da lu tou yun ru niu mou hou li,bei bu hou yu ben zhou zai lian bang nan qu fa ting bei kong zui。 | korpus-besar |
| 2219 | 一名調查員表示，尹藝萱沒有病史。 | yi ming diao cha yuan biao shi,yin yi xuan mei you bing shi。 | korpus-besar |
| 2220 | 一名警員投訴另一名警員將已上銬的被拘留者從長凳上拉倒在地上，此名遭投訴的警員因而遭停職十天並以降級處分。 | yi ming jing yuan tou su ling yi ming jing yuan jiang yi shang kao de bei ju liu zhe cong zhang deng shang la dao zai di shang,ci ming zao tou su de jing yuan yin er zao ting zhi shi tian bing yi jiang ji chu fen。 | korpus-besar |
| 2221 | 一名警察表示，最近他在一戶爆竊案受害家庭調查，他家裝有報警系統，但案發時處於關閉狀態，嫌犯趁機潛入其中，盜走珠寶。 | yi ming jing cha biao shi,zui jin ta zai yi hu bao qie an shou hai jia ting diao cha,ta jia zhuang you bao jing xi tong,dan an fa shi chu yu guan bi zhuang tai,xian fan chen ji qian ru qi zhong,dao zou zhu bao。 | korpus-besar |
| 2222 | 一名越野滑雪者在魁北克省的加蒂诺公园（Gatineau Park） 滑雪。 | yi ming yue ye hua xue zhe zai kui bei ke sheng de jia di nuo gong yuan(Gatineau Park) hua xue。 | korpus-besar |
| 2223 | 一名遭到网络暴力的患者感到震惊，“他们怎么能拿那些正在生命线上挣扎的人开玩笑。 | yi ming zao dao wang luo bao li de huan zhe gan dao zhen jing,“ta men zen me neng na na xie zheng zai sheng ming xian shang zheng zha de ren kai wan xiao。 | korpus-besar |
| 2224 | 一名鏟車操作員當晚被搜出士巴拿、鐵鎚及索帶，今經審訊後，張天雁裁判官認為本案證供無法在毫無合理疑點下，證明被告打算用上述工具作非法意圖，故裁定他管有攻擊性武器或非法用途工具罪不成立。 | yi ming chan che cao zuo yuan dang wan bei sou chu shi ba na、tie chui ji suo dai,jin jing shen xun hou,zhang tian yan cai pan guan ren wei ben an zheng gong wu fa zai hao wu he li yi dian xia,zheng ming bei gao da suan yong shang shu gong ju zuo fei fa yi tu,gu cai ding ta guan you gong ji xing wu qi huo fei fa yong tu gong ju zui bu cheng li。 | korpus-besar |
| 2225 | 一名非裔新冠肺炎死者的葬禮告別式。 | yi ming fei yi xin guan fei yan si zhe de zang li gao bie shi。 | korpus-besar |
| 2226 | 一名顾客在台湾台北的一家超市购买当地猪肉。 | yi ming gu ke zai tai wan tai bei de yi jia chao shi gou mai dang di zhu rou。 | korpus-besar |
| 2227 | 一名馬裡蘭男子因涉嫌意圖綁架和殺害拜登和賀錦麗而被檢控。 | yi ming ma li lan nan zi yin she xian yi tu bang jia he sha hai bai deng he he jin li er bei jian kong。 | korpus-besar |
| 2228 | 一向我行我素的特朗普，從他「推特治國」手法可反映他凡事隨心所欲的個性。 | yi xiang wo xing wo su de te lang pu,cong ta「tui te zhi guo」shou fa ke fan ying ta fan shi sui xin suo yu de ge xing。 | korpus-besar |
| 2229 | 一向谨慎的他，每次都慎之又慎。 | yi xiang jin shen de ta,mei ci dou shen zhi you shen。 | korpus-besar |
| 2230 | 一向跳舞出色的Alina以紅色性感低胸舞衣登場，不時被舞蹈員在半空拋高揈低，演出火辣，甚有睇頭。 | yi xiang tiao wu chu se deAlinayi hong se xing gan di xiong wu yi deng chang,bu shi bei wu dao yuan zai ban kong pao gao hong di,yan chu huo la,shen you di tou。 | korpus-besar |
| 2231 | 一周以后发现，这只可怜的跳蚤还在这个玻璃杯里不停地跳着，其实它已经无法跳出这个玻璃杯了。 | yi zhou yi hou fa xian,zhe zhi ke lian de tiao zao hai zai zhe ge bo li bei li bu ting di tiao zhe,qi shi ta yi jing wu fa tiao chu zhe ge bo li bei le。 | korpus-besar |
| 2232 | 一周前，谁也不会想到，会以这样的方式度过春节。 | yi zhou qian,shui ye bu hui xiang dao,hui yi zhe yang de fang shi du guo chun jie。 | korpus-besar |
| 2233 | 一周半后，美国官员改变了立场。 | yi zhou ban hou,mei guo guan yuan gai bian le li chang。 | korpus-besar |
| 2234 | 一周的时间对于如此重要且争议剧大的法案来说，显得过于仓促。 | yi zhou de shi jian dui yu ru ci zhong yao qie zheng yi ju da de fa an lai shuo,xian de guo yu cang cu。 | korpus-besar |
| 2235 | 一味只强调奋进、努力，却不注重自己在遇到挫折、困难时的心态调整，那稍微有点坑坑洼洼就会方寸大乱，难以承受。 | yi wei zhi qiang diao fen jin、nu li,que bu zhu zhong zi ji zai yu dao cuo zhe、kun nan shi de xin tai tiao zheng,na shao wei you dian keng keng wa wa jiu hui fang cun da luan,nan yi cheng shou。 | korpus-besar |
| 2236 | 一味地强调学习成绩，却忽视了生存能力，我不能给孩子留下人生的遗憾，让他有一个彩色的童年，不论假期工作多忙多累，我都会带他农村走走转转，笼中鸟的应该知道天地之大。 | yi wei di qiang diao xue xi cheng ji,que hu shi le sheng cun neng li,wo bu neng gei hai zi liu xia ren sheng de yi han,rang ta you yi ge cai se de tong nian,bu lun jia qi gong zuo duo mang duo lei,wo dou hui dai ta nong cun zou zou zhuan zhuan,long zhong niao de ying gai zhi dao tian di zhi da。 | korpus-besar |
| 2237 | 一品之母，为正四品郡君；二品之母，为从四品郡君；三品四品之母，并为正五品县君。 | yi pin zhi mu,wei zheng si pin jun jun;er pin zhi mu,wei cong si pin jun jun;san pin si pin zhi mu,bing wei zheng wu pin xian jun。 | korpus-besar |
| 2238 | 一問下才知，原來保安姨姨只是提醒大叔要戴口罩，大叔要到大堂取外賣，覺得搭電梯只是幾分鐘的事，「而保安姨姨要佢戴返口罩就等於落佢面，條氣唔順，阿叔覺得交咗管理費就係全個屋苑所有保安嘅老細，所以大X晒」。 | yi wen xia cai zhi,yuan lai bao an yi yi zhi shi ti xing da shu yao dai kou zhao,da shu yao dao da tang qu wai mai,jue de da dian ti zhi shi ji fen zhong de shi,「er bao an yi yi yao qu dai fan kou zhao jiu deng yu luo qu mian,tiao qi wu shun,a shu jue de jiao zuo guan li fei jiu xi quan ge wu yuan suo you bao an kai lao xi,suo yi daXshai」。 | korpus-besar |
| 2239 | 一四九团团长胡昌兆、政委何戈，一五〇团团长倪志亮、政委郭述申。 | yi si jiu tuan tuan zhang hu chang zhao、zheng wei he ge,yi wu〇tuan tuan zhang ni zhi liang、zheng wei guo shu shen。 | korpus-besar |
| 2240 | 一场两难的困境，就这样被梅内德漠轻松地化解了！ | yi chang liang nan de kun jing,jiu zhe yang bei mei nei de mo qing song di hua jie le! | korpus-besar |
| 2241 | 一场前所未有的“滚木圣诞节”盛大开启! | yi chang qian suo wei you de“gun mu sheng dan jie”sheng da kai qi! | korpus-besar |
| 2242 | 一场大规模的疫情防控阻击战于三湘大地，同样刻不容缓，迫在眉睫。 | yi chang da gui mo de yi qing fang kong zu ji zhan yu san xiang da di,tong yang ke bu rong huan,po zai mei jie。 | korpus-besar |
| 2243 | 一场席卷全球的公共卫生危机，更加凸显人类命运共同体理念的时代价值和现实意义。 | yi chang xi juan quan qiu de gong gong wei sheng wei ji,geng jia tu xian ren lei ming yun gong tong ti li nian de shi dai jia zhi he xian shi yi yi。 | korpus-besar |
| 2244 | 一场新型冠状病毒感染的肺炎疫情阻击战，正在三湘四水全面展开。 | yi chang xin xing guan zhuang bing du gan ran de fei yan yi qing zu ji zhan,zheng zai san xiang si shui quan mian zhan kai。 | korpus-besar |
| 2245 | 一场暴风雨袭来，有的人准备好雨伞顶着风雨前行;有的人不惧风雨，匆匆赶路;有的人等着风雨停歇;有的人并没有带伞，就在雨中漫步。 | yi chang bao feng yu xi lai,you de ren zhun bei hao yu san ding zhe feng yu qian xing;you de ren bu ju feng yu,cong cong gan lu;you de ren deng zhe feng yu ting xie;you de ren bing mei you dai san,jiu zai yu zhong man bu。 | korpus-besar |
| 2246 | 一场最高规格的“黄河壮行计划”无果而终。 | yi chang zui gao gui ge de“huang he zhuang xing ji hua”wu guo er zhong。 | korpus-besar |
| 2247 | 一场涉及非法出售烟草的街头小贩的混战导致其中一人被政府特工开枪打死后，大规模抗议活动爆发了。 | yi chang she ji fei fa chu shou yan cao de jie tou xiao fan de hun zhan dao zhi qi zhong yi ren bei zheng fu te gong kai qiang da si hou,da gui mo kang yi huo dong bao fa le。 | korpus-besar |
| 2248 | 一场特别的招聘会，为眼下毕业季点燃新希望。 | yi chang te bie de zhao pin hui,wei yan xia bi ye ji dian ran xin xi wang。 | korpus-besar |
| 2249 | 一场疫情之下，也出现了“带货主播”、“网课教师”等新兴职业，普通人有了更多施展才华的舞台，将个人的奋斗融入时代的发展，梦想就有了更多实现途径。 | yi chang yi qing zhi xia,ye chu xian le“dai huo zhu bo”、“wang ke jiao shi”deng xin xing zhi ye,pu tong ren you le geng duo shi zhan cai hua de wu tai,jiang ge ren de fen dou rong ru shi dai de fa zhan,meng xiang jiu you le geng duo shi xian tu jing。 | korpus-besar |
| 2250 | 一场疫情，打乱了原有的节奏，但却从未改变共产党人的使命和担当——把人民群众生命安全和身体健康放在第一位。 | yi chang yi qing,da luan le yuan you de jie zou,dan que cong wei gai bian gong chan dang ren de shi ming he dan dang——ba ren min qun zhong sheng ming an quan he shen ti jian kang fang zai di yi wei。 | korpus-besar |
| 2251 | 一场病疫，反映了多少人的爱国之心，善良之心，奉献之心。 | yi chang bing yi,fan ying le duo shao ren de ai guo zhi xin,shan liang zhi xin,feng xian zhi xin。 | korpus-besar |
| 2252 | 一场突发事件终于让陈丽由“小”变“大”。 | yi chang tu fa shi jian zhong yu rang chen li you“xiao”bian“da”。 | korpus-besar |
| 2253 | 一场突如其来的新冠肺炎疫情在中国共产党的坚强领导下，中国的政治体制和强大的政府以高效、迅捷地方式方法应对、战胜了疫情。 | yi chang tu ru qi lai de xin guan fei yan yi qing zai zhong guo gong chan dang de jian qiang ling dao xia,zhong guo de zheng zhi ti zhi he qiang da de zheng fu yi gao xiao、xun jie di fang shi fang fa ying dui、zhan sheng le yi qing。 | korpus-besar |
| 2254 | 一场“米粉大擂台”，也是激发发展动能、推动产业升级的契机！ | yi chang“mi fen da lei tai”,ye shi ji fa fa zhan dong neng、tui dong chan ye sheng ji de qi ji! | korpus-besar |
| 2255 | 一场网络骂战：“奶茶联盟”vs. | yi chang wang luo ma zhan:“nai cha lian meng”vs. | korpus-besar |
| 2256 | 一场视频连线会议，交流抗击新冠肺炎疫情的经验。 | yi chang shi pin lian xian hui yi,jiao liu kang ji xin guan fei yan yi qing de jing yan。 | korpus-besar |
| 2257 | 一场轰轰烈烈的群众写作运动在冀中军民中随之展开。 | yi chang hong hong lie lie de qun zhong xie zuo yun dong zai ji zhong jun min zhong sui zhi zhan kai。 | korpus-besar |
| 2258 | 一场靖康之难，盛极一时的北宋灭亡了，无数仁人志士想要恢复河山，岳飞更是如此。 | yi chang jing kang zhi nan,sheng ji yi shi de bei song mie wang le,wu shu ren ren zhi shi xiang yao hui fu he shan,yue fei geng shi ru ci。 | korpus-besar |
| 2259 | 一、坚持正确组织路线，全面从严治党。 | yi、jian chi zheng que zu zhi lu xian,quan mian cong yan zhi dang。 | korpus-besar |
| 2260 | “一堆沙子是松散的，可是它和水泥、石子、水混合后，比花岗岩还坚韧。 | “yi dui sha zi shi song san de,ke shi ta he shui ni、shi zi、shui hun he hou,bi hua gang yan hai jian ren。 | korpus-besar |
| 2261 | 一堆蒙着眼睛咒骂我们的对手，虽然讨厌，却好过一堆睁大眼睛看清己方破绽，伺机致命一击的对手。 | yi dui meng zhao yan jing zhou ma wo men de dui shou,sui ran tao yan,que hao guo yi dui zheng da yan jing kan qing ji fang po zhan,si ji zhi ming yi ji de dui shou。 | korpus-besar |
| 2262 | 一場疫情不但讓美國經濟受到全盤重創，也讓美國民眾幾個月來幾乎無法出門。 | yi chang yi qing bu dan rang mei guo jing ji shou dao quan pan zhong chuang,ye rang mei guo min zhong ji ge yue lai ji hu wu fa chu men。 | korpus-besar |
| 2263 | 一声口哨声之后，无数子弹从每个门口射向牢里手无寸铁的人。 | yi sheng kou shao sheng zhi hou,wu shu zi dan cong mei ge men kou she xiang lao li shou wu cun tie de ren。 | korpus-besar |
| 2264 | 一声号令，三军奋勇，上下同欲者胜。 | yi sheng hao ling,san jun fen yong,shang xia tong yu zhe sheng。 | korpus-besar |
| 2265 | 一声巨吼，起义军从四面八方发起了冲锋，敌总指挥部的大门打开了，起义军战士象洪水般地冲进了敌总指挥部，同院内顽抗的敌人展开了白刃战。 | yi sheng ju hou,qi yi jun cong si mian ba fang fa qi le chong feng,di zong zhi hui bu de da men da kai le,qi yi jun zhan shi xiang hong shui ban di chong jin le di zong zhi hui bu,tong yuan nei wan kang de di ren zhan kai le bai ren zhan。 | korpus-besar |
| 2266 | 一夜之間，消防員集中精力撲滅萊克縣米德爾敦鎮（Middletown）外的火勢。 | yi ye zhi jian,xiao fang yuan ji zhong jing li pu mie lai ke xian mi de er dun zhen(Middletown)wai de huo shi。 | korpus-besar |
| 2267 | 一夜之间，生产口罩的上市公司股价飞涨，实体销售店“一罩”难求，药店需排队限时限量购买，万能的网店瞬间缺货，甚至一线的医护人员也居然不能保证每天一个口罩。 | yi ye zhi jian,sheng chan kou zhao de shang shi gong si gu jia fei zhang,shi ti xiao shou dian“yi zhao”nan qiu,yao dian xu pai dui xian shi xian liang gou mai,wan neng de wang dian shun jian que huo,shen zhi yi xian de yi hu ren yuan ye ju ran bu neng bao zheng mei tian yi ge kou zhao。 | korpus-besar |
| 2268 | 一大批农民工踏上“定制”的免费专列，一路不停地奔赴就业岗位。 | yi da pi nong min gong ta shang“ding zhi”de mian fei zhuan lie,yi lu bu ting di ben fu jiu ye gang wei。 | korpus-besar |
| 2269 | 一大早，家住长沙市岳麓区洋湖街道湘熙水郡小区的丁先生就收到小区门口千金大药房在微信群发的消息：“作为定点商户，欢迎工会消费券客户进店消费。 | yi da zao,jia zhu chang sha shi yue lu qu yang hu jie dao xiang xi shui jun xiao qu de ding xian sheng jiu shou dao xiao qu men kou qian jin da yao fang zai wei xin qun fa de xiao xi:“zuo wei ding dian shang hu,huan ying gong hui xiao fei quan ke hu jin dian xiao fei。 | korpus-besar |
| 2270 | 一天上午，贺绿汀来到学兵大队，适逢彭雪枫讲授《抗日游击战术》一课。 | yi tian shang wu,he lv ting lai dao xue bing da dui,shi feng peng xue feng jiang shou《kang ri you ji zhan shu》yi ke。 | korpus-besar |
| 2271 | 一天上课时，我发现他在看一本网络小说。 | yi tian shang ke shi,wo fa xian ta zai kan yi ben wang luo xiao shuo。 | korpus-besar |
| 2272 | 一天下午，又接到第三次进攻的命令，连长和我从团部里领受任务回来后，就立刻找向导，准备夜间进攻。 | yi tian xia wu,you jie dao di san ci jin gong de ming ling,lian zhang he wo cong tuan bu li ling shou ren wu hui lai hou,jiu li ke zhao xiang dao,zhun bei ye jian jin gong。 | korpus-besar |
| 2273 | 一天两天还可以坚持，整个夏天都是这样的情况，人就有点受不了了。 | yi tian liang tian hai ke yi jian chi,zheng ge xia tian dou shi zhe yang de qing kuang,ren jiu you dian shou bu liao le。 | korpus-besar |
| 2274 | 一天，他从私塾门口路过，想起读书的事情，鼻子一酸，不禁大哭起来。 | yi tian,ta cong si shu men kou lu guo,xiang qi du shu de shi qing,bi zi yi suan,bu jin da ku qi lai。 | korpus-besar |
| 2275 | 一天，他们俩在深山丛林中找到一棵坚硬粗壮的菠萝蜜树，喜出望外，正准备砍菠萝蜜树做结婚床时，突然，大树变成了一位白发苍苍慈祥的老人。 | yi tian,ta men lia zai shen shan cong lin zhong zhao dao yi ke jian ying cu zhuang de bo luo mi shu,xi chu wang wai,zheng zhun bei kan bo luo mi shu zuo jie hun chuang shi,tu ran,da shu bian cheng le yi wei bai fa cang cang ci xiang de lao ren。 | korpus-besar |
| 2276 | 一天，他到县城赶集；因路途较远，他一年难得去几趟县城，到了县城，就免不了要这里瞧瞧，那里看看。 | yi tian,ta dao xian cheng gan ji;yin lu tu jiao yuan,ta yi nian nan de qu ji tang xian cheng,dao le xian cheng,jiu mian bu liao yao zhe li qiao qiao,na li kan kan。 | korpus-besar |
| 2277 | 一天，他接到父亲邓绍昌从重庆捎来的信，让他速到重庆报考留法勤工俭学预备学校。 | yi tian,ta jie dao fu qin deng shao chang cong chong qing shao lai de xin,rang ta su dao chong qing bao kao liu fa qin gong jian xue yu bei xue xiao。 | korpus-besar |
| 2278 | 一天，他突然大叫起来：“老虎来了！ | yi tian,ta tu ran da jiao qi lai:“lao hu lai le! | korpus-besar |
| 2279 | 一天傍晚，有个小孩子找卫生员，说他爸爸病了，一身烫得火烧一样，请卫生员快去给他爸爸诊病。 | yi tian bang wan,you ge xiao hai zi zhao wei sheng yuan,shuo ta ba ba bing le,yi shen tang de huo shao yi yang,qing wei sheng yuan kuai qu gei ta ba ba zhen bing。 | korpus-besar |
| 2280 | 一天，劳作之后，他突觉头疼，身体不适。 | yi tian,lao zuo zhi hou,ta tu jue tou teng,shen ti bu shi。 | korpus-besar |
| 2281 | 一天，医院接收了一名高度疑似患者，本应由其他医生会诊，可徐自强接到临床医生电话后，仍立马赶去参与会诊。 | yi tian,yi yuan jie shou le yi ming gao du yi si huan zhe,ben ying you qi ta yi sheng hui zhen,ke xu zi qiang jie dao lin chuang yi sheng dian hua hou,reng li ma gan qu can yu hui zhen。 | korpus-besar |
| 2282 | 一天又一天，他们忙得不可开交。 | yi tian you yi tian,ta men mang de bu ke kai jiao。 | korpus-besar |
| 2283 | 一天，团长、政委都不在，小高值班。 | yi tian,tuan zhang、zheng wei dou bu zai,xiao gao zhi ban。 | korpus-besar |
| 2284 | 一天，康熙自知不久于人世了，遂命隆科多、年羹尧入宫托付后事。 | yi tian,kang xi zi zhi bu jiu yu ren shi le,sui ming long ke duo、nian geng yao ru gong tuo fu hou shi。 | korpus-besar |
| 2285 | 一天很短，来不及拥抱清晨，就已经手握黄昏。 | yi tian hen duan,lai bu ji yong bao qing chen,jiu yi jing shou wo huang hun。 | korpus-besar |
| 2286 | 一天，我们又被搜山的国民党兵抓住，我乘敌人不备，一个人逃了出来，躲在一个没有被敌人发现的棚子里。 | yi tian,wo men you bei sou shan de guo min dang bing zhua zhu,wo cheng di ren bu bei,yi ge ren tao le chu lai,duo zai yi ge mei you bei di ren fa xian de peng zi li。 | korpus-besar |
| 2287 | 一天早上，我在经常坐车的公交站打了个喷嚏。 | yi tian zao shang,wo zai jing chang zuo che de gong jiao zhan da le ge pen ti。 | korpus-besar |
| 2288 | 一天早晨，在洗手间，看着盥洗台上镜子里那张面部皮肉松弛、眼睛暗淡无光、头发凌乱油腻耷拉的日渐庸俗的中年人的面孔，有那么一瞬间，我把双手卡住自己的脖子，恨不得掐死自己。 | yi tian zao chen,zai xi shou jian,kan zhe guan xi tai shang jing zi li na zhang mian bu pi rou song chi、yan jing an dan wu guang、tou fa ling luan you ni da la de ri jian yong su de zhong nian ren de mian kong,you na me yi shun jian,wo ba shuang shou ka zhu zi ji de bo zi,hen bu de qia si zi ji。 | korpus-besar |
| 2289 | 一天晚上，他从太平天国农民起义，讲到农民只有组织起来才有力量。 | yi tian wan shang,ta cong tai ping tian guo nong min qi yi,jiang dao nong min zhi you zu zhi qi lai cai you li liang。 | korpus-besar |
| 2290 | 一天晚饭后，二人坐在田埂上聊天。 | yi tian wan fan hou,er ren zuo zai tian geng shang liao tian。 | korpus-besar |
| 2291 | 一天，有两个年轻人同时在一家公司求职。 | yi tian,you liang ge nian qing ren tong shi zai yi jia gong si qiu zhi。 | korpus-besar |
| 2292 | 一天，燕子问他们哭啥，他们便向燕子诉说了自己的苦衷。 | yi tian,yan zi wen ta men ku sha,ta men bian xiang yan zi su shuo le zi ji de ku zhong。 | korpus-besar |
| 2293 | 一天，秦基伟看几个战士拿着线绳子在那里忙忙碌碌的，这里拴一下，那里挂一下，也不知道忙什么。 | yi tian,qin ji wei kan ji ge zhan shi na zhe xian sheng zi zai na li mang mang lu lu de,zhe li shuan yi xia,na li gua yi xia,ye bu zhi dao mang shen me。 | korpus-besar |
| 2294 | 一天，邓中夏、陈延年、张太雷三人在区委办公室，批评陈独秀的做法。 | yi tian,deng zhong xia、chen yan nian、zhang tai lei san ren zai qu wei ban gong shi,pi ping chen du xiu de zuo fa。 | korpus-besar |
| 2295 | 一天，郭经理想约胡韵霞到东方咖啡厅见面。 | yi tian,guo jing li xiang yue hu yun xia dao dong fang ka fei ting jian mian。 | korpus-besar |
| 2296 | 一天，院里的大树上飞来一只乌鸦。 | yi tian,yuan li de da shu shang fei lai yi zhi wu ya。 | korpus-besar |
| 2297 | 一头接续即将挥就的百年史诗，一头开启第二个百年的恢弘篇章。 | yi tou jie xu ji jiang hui jiu de bai nian shi shi,yi tou kai qi di er ge bai nian de hui hong pian zhang。 | korpus-besar |
| 2298 | 一如写下“零落成泥碾作尘，只有香如故”的陆游，不媚不俗。 | yi ru xie xia“ling luo cheng ni nian zuo chen,zhi you xiang ru gu”de lu you,bu mei bu su。 | korpus-besar |
| 2299 | 一如古老传说中展现的那样，疯长的财富并没有给人们带来想象中的东西：幸福、归属感和尊严。 | yi ru gu lao chuan shuo zhong zhan xian de na yang,feng zhang de cai fu bing mei you gei ren men dai lai xiang xiang zhong de dong xi:xing fu、gui shu gan he zun yan。 | korpus-besar |
| 2300 | 一，如驻美崔大使接受美国记者采访时所言，病毒来源在何，当由科学家来判定。 | yi,ru zhu mei cui da shi jie shou mei guo ji zhe cai fang shi suo yan,bing du lai yuan zai he,dang you ke xue jia lai pan ding。 | korpus-besar |
| 2301 | “一妻多夫”交配制中，在繁殖期，求偶炫耀行为也是由雌性主动表露。 | “yi qi duo fu”jiao pei zhi zhong,zai fan zhi qi,qiu ou xuan yao xing wei ye shi you ci xing zhu dong biao lu。 | korpus-besar |
| 2302 | 一季度，我国经济经受住了疫情的冲击，展现出巨大韧性，经济基本盘是稳固的。 | yi ji du,wo guo jing ji jing shou zhu le yi qing de chong ji,zhan xian chu ju da ren xing,jing ji ji ben pan shi wen gu de。 | korpus-besar |
| 2303 | 一季度，我省赢得了疫情防控阻击战的重大阶段性成果，复工复产取得重要成效，经济社会主要指标企稳趋好，重点行业企业运行稳健，新兴动能逆势增长，民生保障稳固有力，但经济循环中还存在堵点、断点，经济运行中还面临不少困难和问题。 | yi ji du,wo sheng ying de le yi qing fang kong zu ji zhan de zhong da jie duan xing cheng guo,fu gong fu chan qu de zhong yao cheng xiao,jing ji she hui zhu yao zhi biao qi wen qu hao,zhong dian hang ye qi ye yun xing wen jian,xin xing dong neng ni shi zeng zhang,min sheng bao zhang wen gu you li,dan jing ji xun huan zhong hai cun zai du dian、duan dian,jing ji yun xing zhong hai mian lin bu shao kun nan he wen ti。 | korpus-besar |
| 2304 | 一季度，我省较早启动复工复产、努力实现达产达效，经济社会发展经受住了疫情冲击，企稳向好的态势明显。 | yi ji du,wo sheng jiao zao qi dong fu gong fu chan、nu li shi xian da chan da xiao,jing ji she hui fa zhan jing shou zhu le yi qing chong ji,qi wen xiang hao de tai shi ming xian。 | korpus-besar |
| 2305 | 一季度的股市涨跌、板块轮动，有十分明显的逻辑。 | yi ji du de gu shi zhang die、ban kuai lun dong,you shi fen ming xian de luo ji。 | korpus-besar |
| 2306 | 一定會帶消毒用品，但相信劇組也會準備。 | yi ding hui dai xiao du yong pin,dan xiang xin ju zu ye hui zhun bei。 | korpus-besar |
| 2307 | 一定要切实稳住经济发展大盘，防控过后就是恢复发展了。 | yi ding yao qie shi wen zhu jing ji fa zhan da pan,fang kong guo hou jiu shi hui fu fa zhan le。 | korpus-besar |
| 2308 | 一定要守好校门，做好第一道防控。 | yi ding yao shou hao xiao men,zuo hao di yi dao fang kong。 | korpus-besar |
| 2309 | 一定要带动全国养老院、福利院、监所等机构疫情防控升级，实事求是才是有效防控的基础。 | yi ding yao dai dong quan guo yang lao yuan、fu li yuan、jian suo deng ji gou yi qing fang kong sheng ji,shi shi qiu shi cai shi you xiao fang kong de ji chu。 | korpus-besar |
| 2310 | 一定要“开门纳谏”“登门纳谏”“推门纳谏”等好经验坚持下来，建立健全长效机制，持之以恒抓好主题教育问题的整改落实，切实解决好群众最急最忧最盼问题。 | yi ding yao“kai men na jian”“deng men na jian”“tui men na jian”deng hao jing yan jian chi xia lai,jian li jian quan zhang xiao ji zhi,chi zhi yi heng zhua hao zhu ti jiao yu wen ti de zheng gai luo shi,qie shi jie jue hao qun zhong zui ji zui you zui pan wen ti。 | korpus-besar |
| 2311 | 一定要把这门手艺传承下去，优秀的民族技艺，失传就太可惜了。 | yi ding yao ba zhe men shou yi chuan cheng xia qu,you xiu de min zu ji yi,shi chuan jiu tai ke xi le。 | korpus-besar |
| 2312 | 一定要让流着这样眼泪的人去高歌猛进，去意气风发，去向全世界宣告，我们是最大赢家，这也不太可能。 | yi ding yao rang liu zhe zhe yang yan lei de ren qu gao ge meng jin,qu yi qi feng fa,qu xiang quan shi jie xuan gao,wo men shi zui da ying jia,zhe ye bu tai ke neng。 | korpus-besar |
| 2313 | 一审被法院判处五年有期徒刑，曾引发热议。 | yi shen bei fa yuan pan chu wu nian you qi tu xing,ceng yin fa re yi。 | korpus-besar |
| 2314 | 一家人，从互相关心，互相爱护变为互相攻击，互相争夺。 | yi jia ren,cong hu xiang guan xin,hu xiang ai hu bian wei hu xiang gong ji,hu xiang zheng duo。 | korpus-besar |
| 2315 | 一家名为“今日油条早餐店”的个体户，就位于郑州市金水区丰乐路，与上述“今日油条”地址吻合。 | yi jia ming wei“jin ri you tiao zao can dian”de ge ti hu,jiu wei yu zheng zhou shi jin shui qu feng le lu,yu shang shu“jin ri you tiao”di zhi wen he。 | korpus-besar |
| 2316 | 一家销售泰国商品的商店周三在该报头版刊登了一则啤酒广告：“酒好饮，报好睇。 | yi jia xiao shou tai guo shang pin de shang dian zhou san zai gai bao tou ban kan deng le yi ze pi jiu guang gao:“jiu hao yin,bao hao di。 | korpus-besar |
| 2317 | 一对BC省大温夫妇在当地各处Costco商店购买大量消毒湿纸巾和消毒液，然后放到自家网店出售，获利数万元。 | yi duiBCsheng da wen fu fu zai dang di ge chuCostcoshang dian gou mai da liang xiao du shi zhi jin he xiao du ye,ran hou fang dao zi jia wang dian chu shou,huo li shu wan yuan。 | korpus-besar |
| 2318 | 一对夫妇在他们八层的公寓里等着楼下的工人对电梯进行最后的安装。 | yi dui fu fu zai ta men ba ceng de gong yu li deng zhe lou xia de gong ren dui dian ti jin xing zui hou de an zhuang。 | korpus-besar |
| 2319 | 一对满头白发的老夫妻，亲热地坐在一起 ，一边喝着小酒，一边聊天，悠闲又自得。 | yi dui man tou bai fa de lao fu qi,qin re di zuo zai yi qi ,yi bian he zhe xiao jiu,yi bian liao tian,you xian you zi de。 | korpus-besar |
| 2320 | 一封封给上级的请战书，一条条给亲人的安慰信息，一颗颗保护人民健康的滚烫的心，他们用一个个感人至深的行动，为国民的安危保驾护航。 | yi feng feng gei shang ji de qing zhan shu,yi tiao tiao gei qin ren de an wei xin xi,yi ke ke bao hu ren min jian kang de gun tang de xin,ta men yong yi ge ge gan ren zhi shen de xing dong,wei guo min de an wei bao jia hu hang。 | korpus-besar |
| 2321 | 一封封请战书，一个个不眠夜，无论是老党员，还是年轻党员，都用无畏行动践行着初心和使命。 | yi feng feng qing zhan shu,yi ge ge bu mian ye,wu lun shi lao dang yuan,hai shi nian qing dang yuan,dou yong wu wei xing dong jian xing zhe chu xin he shi ming。 | korpus-besar |
| 2322 | 一、将田园、溪边、山坡上的鲜嫩蒿菜采撷回家，洗净，揉尽苦水，剁碎备用； | yi、jiang tian yuan、xi bian、shan po shang de xian nen hao cai cai xie hui jia,xi jing,rou jin ku shui,duo sui bei yong; | korpus-besar |
| 2323 | 一對在外國結婚的男同志以夫婦名義向房委會申請公屋但被拒，提出司法覆核，高等法院裁定申請人勝訴，房委會不把同性伴侶納入申請公屋時「夫婦」的定義屬違憲，需重新審核有關的公屋申請。 | yi dui zai wai guo jie hun de nan tong zhi yi fu fu ming yi xiang fang wei hui shen qing gong wu dan bei ju,ti chu si fa fu he,gao deng fa yuan cai ding shen qing ren sheng su,fang wei hui bu ba tong xing ban lv na ru shen qing gong wu shi「fu fu」de ding yi shu wei xian,xu chong xin shen he you guan de gong wu shen qing。 | korpus-besar |
| 2324 | 一對新人早前受到疫情的影響，原本打算等疫情過去再舉辦婚禮。 | yi dui xin ren zao qian shou dao yi qing de ying xiang,yuan ben da suan deng yi qing guo qu zai ju ban hun li。 | korpus-besar |
| 2325 | 一對男女在洛杉磯縣沙灘上練習拳擊。 | yi dui nan nv zai luo shan ji xian sha tan shang lian xi quan ji。 | korpus-besar |
| 2326 | 一带一路”建设不仅是经济上的大合作，更能促进文化和心灵上的交流、融合。 | yi dai yi lu”jian she bu jin shi jing ji shang de da he zuo,geng neng cu jin wen hua he xin ling shang de jiao liu、rong he。 | korpus-besar |
| 2327 | “一带一路”重大合作倡议旨在把我国发展同沿线和世界各国发展结合起来，为全球发展合作提供创新思路，为破解全球发展难题贡献中国智慧，为实现各国共同发展提供一个巨大的合作平台。 | “yi dai yi lu”zhong da he zuo chang yi zhi zai ba wo guo fa zhan tong yan xian he shi jie ge guo fa zhan jie he qi lai,wei quan qiu fa zhan he zuo ti gong chuang xin si lu,wei po jie quan qiu fa zhan nan ti gong xian zhong guo zhi hui,wei shi xian ge guo gong tong fa zhan ti gong yi ge ju da de he zuo ping tai。 | korpus-besar |
| 2328 | 一幅广为流传的漫画中，外国人被扔进垃圾箱。 | yi fu guang wei liu chuan de man hua zhong,wai guo ren bei reng jin la ji xiang。 | korpus-besar |
| 2329 | 一幢幢民居依山而建，绿树、红花恰如其分地点缀在村庄的角角落落。 | yi chuang chuang min ju yi shan er jian,lv shu、hong hua qia ru qi fen di dian zhui zai cun zhuang de jiao jiao luo luo。 | korpus-besar |
| 2330 | 一年一度又清明，在这慎终追远、缅怀先人、寄托追思的时节，适逢抗击新冠肺炎疫情的特殊时期，为弘扬优秀传统文化、保护生态环境、培育文明新风，巩固疫情防控良好势头，现就清明节文明祭扫向全社会倡议如下： | yi nian yi du you qing ming,zai zhe shen zhong zhui yuan、mian huai xian ren、ji tuo zhui si de shi jie,shi feng kang ji xin guan fei yan yi qing de te shu shi qi,wei hong yang you xiu chuan tong wen hua、bao hu sheng tai huan jing、pei yu wen ming xin feng,gong gu yi qing fang kong liang hao shi tou,xian jiu qing ming jie wen ming ji sao xiang quan she hui chang yi ru xia: | korpus-besar |
| 2331 | 一年一度的湖南旅博会，是湖南旅游发展的缩影。 | yi nian yi du de hu nan lv bo hui,shi hu nan lv you fa zhan de suo ying。 | korpus-besar |
| 2332 | 一年之计在于春，谁都希望新年新气象有一个美好的开端。 | yi nian zhi ji zai yu chun,shui dou xi wang xin nian xin qi xiang you yi ge mei hao de kai duan。 | korpus-besar |
| 2333 | 一年前，中国在“一带一路”计划的框架下，在世界范围内大力建设港口、铁路和电信网络，逐步加强北京的政治影响力——但这一战略似乎渐渐失去动力。 | yi nian qian,zhong guo zai“yi dai yi lu”ji hua de kuang jia xia,zai shi jie fan wei nei da li jian she gang kou、tie lu he dian xin wang luo,zhu bu jia qiang bei jing de zheng zhi ying xiang li——dan zhe yi zhan lve si hu jian jian shi qu dong li。 | korpus-besar |
| 2334 | 一年前，全省产业项目建设推进现场会在邵阳召开。 | yi nian qian,quan sheng chan ye xiang mu jian she tui jin xian chang hui zai shao yang zhao kai。 | korpus-besar |
| 2335 | 一年又一年，年年如此，但我始终坚持浇水、施肥。 | yi nian you yi nian,nian nian ru ci,dan wo shi zhong jian chi jiao shui、shi fei。 | korpus-besar |
| 2336 | 一年后，国家领导人习近平在香港发动了一场长期的反攻，他在本周二签署了一项，将服从北京置于这个英国前殖民地的公民自由之上。 | yi nian hou,guo jia ling dao ren xi jin ping zai xiang gang fa dong le yi chang chang qi de fan gong,ta zai ben zhou er qian shu le yi xiang,jiang fu cong bei jing zhi yu zhe ge ying guo qian zhi min di de gong min zi you zhi shang。 | korpus-besar |
| 2337 | 一年后徐充容得了重病，眼看着病得快不行了，这才拒绝喝药，并写下连珠诗文，向周围人反复表示自己是因为思念太宗皇帝才生的病，自己这就要追随太宗皇帝到地下去了。 | yi nian hou xu chong rong de le zhong bing,yan kan zhe bing de kuai bu xing le,zhe cai ju jue he yao,bing xie xia lian zhu shi wen,xiang zhou wei ren fan fu biao shi zi ji shi yin wei si nian tai zong huang di cai sheng de bing,zi ji zhe jiu yao zhui sui tai zong huang di dao di xia qu le。 | korpus-besar |
| 2338 | 一年后，我又是那个快乐的人儿，只是不再阳光爽朗，继而没心没肺。 | yi nian hou,wo you shi na ge kuai le de ren er,zhi shi bu zai yang guang shuang lang,ji er mei xin mei fei。 | korpus-besar |
| 2339 | 一年多前的五四运动的消息，正是通过杨明斋等人传递到共产国际的。 | yi nian duo qian de wu si yun dong de xiao xi,zheng shi tong guo yang ming zhai deng ren chuan di dao gong chan guo ji de。 | korpus-besar |
| 2340 | 一年容易又中秋，今年中秋和十．一國慶並排，連同周六、日變成四日長假。 | yi nian rong yi you zhong qiu,jin nian zhong qiu he shi.yi guo qing bing pai,lian tong zhou liu、ri bian cheng si ri zhang jia。 | korpus-besar |
| 2341 | 一年来，我渐渐融入了组织部的工作和生活，现在的我，完全没有了起初的“不适应”和“不习惯”。 | yi nian lai,wo jian jian rong ru le zu zhi bu de gong zuo he sheng huo,xian zai de wo,wan quan mei you le qi chu de“bu shi ying”he“bu xi guan”。 | korpus-besar |
| 2342 | 一年，王母娘娘想吃人间的杨梅，放六姐妹下凡寻找美味杨梅。 | yi nian,wang mu niang niang xiang chi ren jian de yang mei,fang liu jie mei xia fan xun zhao mei wei yang mei。 | korpus-besar |
| 2343 | 一年辛苦劳作，就盼着过年这几天亲人团聚，好好的休闲放松，美美的休息。 | yi nian xin ku lao zuo,jiu pan zhe guo nian zhe ji tian qin ren tuan ju,hao hao de xiu xian fang song,mei mei de xiu xi。 | korpus-besar |
| 2344 | 一度受影響的港鐵屯馬綫一期列車服務復常，附近需疏散的居民獲准返回寓所。 | yi du shou ying xiang de gang tie tun ma xian yi qi lie che fu wu fu chang,fu jin xu shu san de ju min huo zhun fan hui yu suo。 | korpus-besar |
| 2345 | 一座城市在人才评价上的包容度、开放性，是城市本身开放性的直接体现，应该鼓励呵护更多探索创新之路的勇气，来迎接更多的“李佳琦们”落户。 | yi zuo cheng shi zai ren cai ping jia shang de bao rong du、kai fang xing,shi cheng shi ben shen kai fang xing de zhi jie ti xian,ying gai gu li he hu geng duo tan suo chuang xin zhi lu de yong qi,lai ying jie geng duo de“li jia qi men”luo hu。 | korpus-besar |
| 2346 | 一座宫殿，坐落在那里，杏花女，是宫殿的主人。 | yi zuo gong dian,zuo luo zai na li,xing hua nv,shi gong dian de zhu ren。 | korpus-besar |
| 2347 | 一座生态宜居、绿意盎然的城市，对企业、人才都更具吸引力，能吸引来更多投资和资源。 | yi zuo sheng tai yi ju、lv yi ang ran de cheng shi,dui qi ye、ren cai dou geng ju xi yin li,neng xi yin lai geng duo tou zi he zi yuan。 | korpus-besar |
| 2348 | 一开始以为科技是方便人们生活的，是创造幸福的，但是没想到会发生这样的事。 | yi kai shi yi wei ke ji shi fang bian ren men sheng huo de,shi chuang zao xing fu de,dan shi mei xiang dao hui fa sheng zhe yang de shi。 | korpus-besar |
| 2349 | 一开始，患者多，医护少，防护物资也不够用，很多人是白班夜班一起上，累了就仰躺在椅子上休息。 | yi kai shi,huan zhe duo,yi hu shao,fang hu wu zi ye bu gou yong,hen duo ren shi bai ban ye ban yi qi shang,lei le jiu yang tang zai yi zi shang xiu xi。 | korpus-besar |
| 2350 | 一开始竹内亮一句中文也不会，不像现在这样能流利地用中文跟记者交流。 | yi kai shi zhu nei liang yi ju zhong wen ye bu hui,bu xiang xian zai zhe yang neng liu li di yong zhong wen gen ji zhe jiao liu。 | korpus-besar |
| 2351 | 一张的图像是文物级别的播音员使用的麦克风和耳机，另一张是文物级别的电子管收音机和扬声器。 | yi zhang de tu xiang shi wen wu ji bie de bo yin yuan shi yong de mai ke feng he er ji,ling yi zhang shi wen wu ji bie de dian zi guan shou yin ji he yang sheng qi。 | korpus-besar |
| 2352 | “一张罚单管一个礼拜”绝不仅仅是“不规范行为”，但比这更严重的问题也会经常被视为“不规范”而已。 | “yi zhang fa dan guan yi ge li bai”jue bu jin jin shi“bu gui fan xing wei”,dan bi zhe geng yan zhong de wen ti ye hui jing chang bei shi wei“bu gui fan”er yi。 | korpus-besar |
| 2353 | 一张“铁人”王进喜照片为何成中国最著名“泄密案” | yi zhang“tie ren”wang jin xi zhao pian wei he cheng zhong guo zui zhu ming“xie mi an” | korpus-besar |
| 2354 | 一心一意结合实际敢啃问题“硬骨头”。 | yi xin yi yi jie he shi ji gan ken wen ti“ying gu tou”。 | korpus-besar |
| 2355 | “一念之贪，损自德，毁自身，殃及儿女；两袖清风，躬于行，利于民，感召世人！ | “yi nian zhi tan,sun zi de,hui zi shen,yang ji er nv;liang xiu qing feng,gong yu xing,li yu min,gan zhao shi ren! | korpus-besar |
| 2356 | 一念至此，叶尘就感觉自己心里憋着一股郁气，恨不得把顾长歌千刀万剐。 | yi nian zhi ci,ye chen jiu gan jue zi ji xin li bie zhe yi gu yu qi,hen bu de ba gu zhang ge qian dao wan gua。 | korpus-besar |
| 2357 | 一想到这，诸葛亮的《诫子书》，朱自清的《背影》，冯巩演的小品《小棉袄》，就涌上心头。 | yi xiang dao zhe,zhu ge liang de《jie zi shu》,zhu zi qing de《bei ying》,feng gong yan de xiao pin《xiao mian ao》,jiu yong shang xin tou。 | korpus-besar |
| 2358 | 一、“我本是卧龙岗散淡的人，评阴阳如反掌博古通今。 | yi、“wo ben shi wo long gang san dan de ren,ping yin yang ru fan zhang bo gu tong jin。 | korpus-besar |
| 2359 | 一或不察，反以为辜，则终身无所控诉。 | yi huo bu cha,fan yi wei gu,ze zhong shen wu suo kong su。 | korpus-besar |
| 2360 | 一战开战之初，便显现出德国以一敌众的趋势。 | yi zhan kai zhan zhi chu,bian xian xian chu de guo yi yi di zhong de qu shi。 | korpus-besar |
| 2361 | 一户人家，有得三两种，也了不得了。 | yi hu ren jia,you de san liang zhong,ye le bu de le。 | korpus-besar |
| 2362 | 一手中籤率達百分之十二，要抽一百五十手，即斥資逾六十五萬，才可穩中一手；認購四百手才可穩中兩手。 | yi shou zhong qian lv da bai fen zhi shi er,yao chou yi bai wu shi shou,ji chi zi yu liu shi wu wan,cai ke wen zhong yi shou;ren gou si bai shou cai ke wen zhong liang shou。 | korpus-besar |
| 2363 | 一手抓疫情防控，一手抓改革发展、脱贫攻坚，逐步恢复正常生产生活秩序，扎实做好“六稳”工作,落实“六保”任务，湖南成为全国复工复产最早、效果最好的省份之一。 | yi shou zhua yi qing fang kong,yi shou zhua gai ge fa zhan、tuo pin gong jian,zhu bu hui fu zheng chang sheng chan sheng huo zhi xu,zha shi zuo hao“liu wen”gong zuo,luo shi“liu bao”ren wu,hu nan cheng wei quan guo fu gong fu chan zui zao、xiao guo zui hao de sheng fen zhi yi。 | korpus-besar |
| 2364 | 一手抓疫情防控和抗灾救灾，一手抓复工复产。 | yi shou zhua yi qing fang kong he kang zai jiu zai,yi shou zhua fu gong fu chan。 | korpus-besar |
| 2365 | 一手抓防疫，一手促发展，需求侧必须着力稳定居民消费，这是对冲疫情影响的重要着力点。 | yi shou zhua fang yi,yi shou cu fa zhan,xu qiu ce bi xu zhuo li wen ding ju min xiao fei,zhe shi dui chong yi qing ying xiang de zhong yao zhuo li dian。 | korpus-besar |
| 2366 | 一手難求，該股在多個暗盤中的升幅均超過一倍，當中富途暗盤叫價最高，收盤報四十四點零五元，升百分之一百零四點八八，不計手續費及佣金，一手二百股賺四千五百一十元。 | yi shou nan qiu,gai gu zai duo ge an pan zhong de sheng fu jun chao guo yi bei,dang zhong fu tu an pan jiao jia zui gao,shou pan bao si shi si dian ling wu yuan,sheng bai fen zhi yi bai ling si dian ba ba,bu ji shou xu fei ji yong jin,yi shou er bai gu zhuan si qian wu bai yi shi yuan。 | korpus-besar |
| 2367 | 一批又一批的医疗物资和生活必需品运输队，从全国各地奔赴武汉、奔赴湖北；无数默默无闻的基层工作者和志愿者夜以继日坚守岗位；全国上下齐心协力、坚定信心，汇聚起“心往一处想、劲往一处使”的强大合力，为打好这场疫情防控阻击战而不懈奋斗。 | yi pi you yi pi de yi liao wu zi he sheng huo bi xu pin yun shu dui,cong quan guo ge di ben fu wu han、ben fu hu bei;wu shu mo mo wu wen de ji ceng gong zuo zhe he zhi yuan zhe ye yi ji ri jian shou gang wei;quan guo shang xia qi xin xie li、jian ding xin xin,hui ju qi“xin wang yi chu xiang、jin wang yi chu shi”de qiang da he li,wei da hao zhe chang yi qing fang kong zu ji zhan er bu xie fen dou。 | korpus-besar |
| 2368 | 一批「反修例」示威者前晚在太古城中心一帶聚集，警員以違反「限聚令」為由驅散眾人，未有人被捕及票控。 | yi pi「fan xiu li」shi wei zhe qian wan zai tai gu cheng zhong xin yi dai ju ji,jing yuan yi wei fan「xian ju ling」wei you qu san zhong ren,wei you ren bei bu ji piao kong。 | korpus-besar |
| 2369 | 一批士兵坐在架設了機關槍的軍車在附近巡邏，一名女示威者高呼：「軍隊真的來了這裏嗎？ | yi pi shi bing zuo zai jia she le ji guan qiang de jun che zai fu jin xun luo,yi ming nv shi wei zhe gao hu:「jun dui zhen de lai le zhe li ma? | korpus-besar |
| 2370 | 一批存在影响脱贫攻坚质量的短板进一步补齐。 | yi pi cun zai ying xiang tuo pin gong jian zhi liang de duan ban jin yi bu bu qi。 | korpus-besar |
| 2371 | 一批市民連續第二晚在九龍灣麗晶花園內遊行，反對政府將九龍灣健康中心，列為應對新冠肺炎疫情的「指定診所」。 | yi pi shi min lian xu di er wan zai jiu long wan li jing hua yuan nei you xing,fan dui zheng fu jiang jiu long wan jian kang zhong xin,lie wei ying dui xin guan fei yan yi qing de「zhi ding zhen suo」。 | korpus-besar |
| 2372 | 一批手持長槍的防暴警察則在屋苑外圍戒備。 | yi pi shou chi zhang qiang de fang bao jing cha ze zai wu yuan wai wei jie bei。 | korpus-besar |
| 2373 | 一批批优秀的运动员、教练员，经过艰苦训练和顽强拼搏，不断打破纪录、填补空白，在举重、田径、乒乓球、游泳、登山等项目上取得显著成绩。 | yi pi pi you xiu de yun dong yuan、jiao lian yuan,jing guo jian ku xun lian he wan qiang pin bo,bu duan da po ji lu、tian bu kong bai,zai ju zhong、tian jing、ping pang qiu、you yong、deng shan deng xiang mu shang qu de xian zhu cheng ji。 | korpus-besar |
| 2374 | 一批批援藏干部用自己的汗水与智慧，演绎出一个个感人肺腑的故事。 | yi pi pi yuan zang gan bu yong zi ji de han shui yu zhi hui,yan yi chu yi ge ge gan ren fei fu de gu shi。 | korpus-besar |
| 2375 | 一批科学家及其团队正在向珠峰进发，那里山势险峻、空气稀薄、低温高寒，这就需要物质和精神全方位的支撑和保障。 | yi pi ke xue jia ji qi tuan dui zheng zai xiang zhu feng jin fa,na li shan shi xian jun、kong qi xi bo、di wen gao han,zhe jiu xu yao wu zhi he jing shen quan fang wei de zhi cheng he bao zhang。 | korpus-besar |
| 2376 | 一批精於調查縱火案的專家周日在火場內蒐證。 | yi pi jing yu diao cha zong huo an de zhuan jia zhou ri zai huo chang nei sou zheng。 | korpus-besar |
| 2377 | 一批網民紛紛留言大讚嫲嫲「好有愛」、「其實賣相不錯」、「起碼哄到小朋友食蔬菜」，亦有人表示「老人家肯整，小朋友又肯食」非常溫馨，「味道已經唔係問題！ | yi pi wang min fen fen liu yan da zan ma ma「hao you ai」、「qi shi mai xiang bu cuo」、「qi ma hong dao xiao peng you shi shu cai」,yi you ren biao shi「lao ren jia ken zheng,xiao peng you you ken shi」fei chang wen xin,「wei dao yi jing wu xi wen ti! | korpus-besar |
| 2378 | 一批警員則在Yoho Mall一帶布防，以及在元朗站外戒備，數輛警車亦停泊在附近戒備。 | yi pi jing yuan ze zaiYoho Mallyi dai bu fang,yi ji zai yuan lang zhan wai jie bei,shu liang jing che yi ting bo zai fu jin jie bei。 | korpus-besar |
| 2379 | （一）找准切入点，坚决做好政治监督。 | (yi)zhao zhun qie ru dian,jian jue zuo hao zheng zhi jian du。 | korpus-besar |
| 2380 | “一把手”是一个地方、一个领域、一个单位的“最高首领”。 | “yi ba shou”shi yi ge di fang、yi ge ling yu、yi ge dan wei de“zui gao shou ling”。 | korpus-besar |
| 2381 | 一把相同的种子，洒到地里，有的得到合适的水分和充足的日照，有的既干旱又晒不着太阳，最后差异当然会很大。 | yi ba xiang tong de zhong zi,sa dao di li,you de de dao he shi de shui fen he chong zu de ri zhao,you de ji gan han you shai bu zhe tai yang,zui hou cha yi dang ran hui hen da。 | korpus-besar |
| 2382 | 一、抓牢支部责任，凝聚思想合力。 | yi、zhua lao zhi bu ze ren,ning ju si xiang he li。 | korpus-besar |
| 2383 | 一指北京电影制片厂演员四十多年曾参加了三十多部影片及电视剧的拍摄，主要作品有《智取华山》等。 | yi zhi bei jing dian ying zhi pian chang yan yuan si shi duo nian ceng can jia le san shi duo bu ying pian ji dian shi ju de pai she,zhu yao zuo pin you《zhi qu hua shan》deng。 | korpus-besar |
| 2384 | 一支丧失民心、军心不稳、疲惫之师怎能发挥出卓越的战斗力呢? | yi zhi sang shi min xin、jun xin bu wen、pi bei zhi shi zen neng fa hui chu zhuo yue de zhan dou li ne? | korpus-besar |
| 2385 | （一）支持高校毕业生参加基层服务项目。 | (yi)zhi chi gao xiao bi ye sheng can jia ji ceng fu wu xiang mu。 | korpus-besar |
| 2386 | 一支队南下干部丁华山回忆说：“在临城上火车后，把我们拉到新安镇，当夜又拉回到徐州又到蚌埠。 | yi zhi dui nan xia gan bu ding hua shan hui yi shuo:“zai lin cheng shang huo che hou,ba wo men la dao xin an zhen,dang ye you la hui dao xu zhou you dao beng bu。 | korpus-besar |
| 2387 | 一整日的遊客蜂擁而至擠滿了麥林縣的步道和海灘之後，衛生官員於周日下令關閉通往縣內所有公園的機動車通道，包括Point Reyes國家海岸、繆爾森林和Mount Tamalpais。 | yi zheng ri de you ke feng yong er zhi ji man le mai lin xian de bu dao he hai tan zhi hou,wei sheng guan yuan yu zhou ri xia ling guan bi tong wang xian nei suo you gong yuan de ji dong che tong dao,bao kuoPoint Reyesguo jia hai an、mou er sen lin heMount Tamalpais。 | korpus-besar |
| 2388 | 一方有难八方支援，为了支持国内新型冠状病毒疫情的防控工作，各行各业都在行动，一线有可亲可敬的医护人员昼夜奋战，与此同时，企业承担社会责任进行捐款及医疗物资捐赠，人民群众也积极配合疫情防控。 | yi fang you nan ba fang zhi yuan,wei le zhi chi guo nei xin xing guan zhuang bing du yi qing de fang kong gong zuo,ge hang ge ye dou zai xing dong,yi xian you ke qin ke jing de yi hu ren yuan zhou ye fen zhan,yu ci tong shi,qi ye cheng dan she hui ze ren jin xing juan kuan ji yi liao wu zi juan zeng,ren min qun zhong ye ji ji pei he yi qing fang kong。 | korpus-besar |
| 2389 | 一方有难，八方支援，全国各地医疗队刻不容缓，第一时间驰援重灾区；大到地方、企业，小到个人捐赠防疫物资，用爱心专递抗“疫”正能量。 | yi fang you nan,ba fang zhi yuan,quan guo ge di yi liao dui ke bu rong huan,di yi shi jian chi yuan zhong zai qu;da dao di fang、qi ye,xiao dao ge ren juan zeng fang yi wu zi,yong ai xin zhuan di kang“yi”zheng neng liang。 | korpus-besar |
| 2390 | 一方有难八方支援，全国的医护人员驰援武汉，奔赴一线，正是由于他们无私的精神，敢于与新冠病毒发出挑战，使得我们最关心，最敏感的那些数字呈下降的趋势（全国新增确诊，全国新增疑似），同时感恩那些在这场没有硝烟的战役中英勇牺牲的医护人员，我们要永远铭记得他们。 | yi fang you nan ba fang zhi yuan,quan guo de yi hu ren yuan chi yuan wu han,ben fu yi xian,zheng shi you yu ta men wu si de jing shen,gan yu yu xin guan bing du fa chu tiao zhan,shi de wo men zui guan xin,zui min gan de na xie shu zi cheng xia jiang de qu shi(quan guo xin zeng que zhen,quan guo xin zeng yi si),tong shi gan en na xie zai zhe chang mei you xiao yan de zhan yi zhong ying yong xi sheng de yi hu ren yuan,wo men yao yong yuan ming ji de ta men。 | korpus-besar |
| 2391 | 一方有难、八方支援是社会主义制度集中力量办大事的显著优势。 | yi fang you nan、ba fang zhi yuan shi she hui zhu yi zhi du ji zhong li liang ban da shi de xian zhu you shi。 | korpus-besar |
| 2392 | 一方有难八方支援，武汉胜利，就是全国胜利！ | yi fang you nan ba fang zhi yuan,wu han sheng li,jiu shi quan guo sheng li! | korpus-besar |
| 2393 | 一方水土养不活一方人，怎么办? | yi fang shui tu yang bu huo yi fang ren,zen me ban? | korpus-besar |
| 2394 | 一方水土养多碗面，甘肃有多大，面就有多少碗。 | yi fang shui tu yang duo wan mian,gan su you duo da,mian jiu you duo shao wan。 | korpus-besar |
| 2395 | 一方水土养育了一方人，在河堤上散步仿佛能够感受到水流的情感。 | yi fang shui tu yang yu le yi fang ren,zai he di shang san bu fang fu neng gou gan shou dao shui liu de qing gan。 | korpus-besar |
| 2396 | 一方で、縁石を色分けされた駐車区分での違反、野営地付近の道路清掃、混雑時の駐車規定違反、道路舗装工事域での違反を始め、健康、安全、緊急に関わる違反、メーターパーキングの取締りは引き続き行われる。 | ippou de, enseki wo irowake sareta chuusha kubun de no ihan, yaei chi fukin no douro seisou, konzatsu ji no chuusha kitei ihan, douro hosou koujiiki de no ihan wo hajime, kenkou, anzen, kinkyuu ni kakawaru ihan, meetaa paakingu no torishimari wa hikitsuzuki okonawareru. | korpus-besar |
| 2397 | 一方面，中国作为一个大国，具有优越的经济纵深，能够利用国内外各种有利因素发展生产力，经济总量、发展韧性、创新能力都形成了显著优势。 | yi fang mian,zhong guo zuo wei yi ge da guo,ju you you yue de jing ji zong shen,neng gou li yong guo nei wai ge zhong you li yin su fa zhan sheng chan li,jing ji zong liang、fa zhan ren xing、chuang xin neng li dou xing cheng le xian zhu you shi。 | korpus-besar |
| 2398 | 一方面，企业的重振少不了软硬件的强力支持。 | yi fang mian,qi ye de zhong zhen shao bu liao ruan ying jian de qiang li zhi chi。 | korpus-besar |
| 2399 | 一方面，制作出的营养餐要有营养，要选购新鲜蔬菜和其他食品，并力求做到荤素搭配，这是保证学生身体健康的基本条件；另一方面，制作出的营养餐必须有味道，不能按照大人的口味去制作学生营养餐。 | yi fang mian,zhi zuo chu de ying yang can yao you ying yang,yao xuan gou xin xian shu cai he qi ta shi pin,bing li qiu zuo dao hun su da pei,zhe shi bao zheng xue sheng shen ti jian kang de ji ben tiao jian;ling yi fang mian,zhi zuo chu de ying yang can bi xu you wei dao,bu neng an zhao da ren de kou wei qu zhi zuo xue sheng ying yang can。 | korpus-besar |
| 2400 | 一方面加大重点领域防控，加大筛查检测力度，早发现、早治疗，另一方面科学组织医疗救治。 | yi fang mian jia da zhong dian ling yu fang kong,jia da shai cha jian ce li du,zao fa xian、zao zhi liao,ling yi fang mian ke xue zu zhi yi liao jiu zhi。 | korpus-besar |
| 2401 | 一方面，反修例示威仍未完全平息，反對派不斷在國際上「唱衰香港」；另一方面，國際上中美因為互相競爭導致的矛盾加劇，美國正試圖聯合其他國家圍堵中國，加上新冠疫情首先在武漢爆發，令中國在國際處境更為困難。 | yi fang mian,fan xiu li shi wei reng wei wan quan ping xi,fan dui pai bu duan zai guo ji shang「chang shuai xiang gang」;ling yi fang mian,guo ji shang zhong mei yin wei hu xiang jing zheng dao zhi de mao dun jia ju,mei guo zheng shi tu lian he qi ta guo jia wei du zhong guo,jia shang xin guan yi qing shou xian zai wu han bao fa,ling zhong guo zai guo ji chu jing geng wei kun nan。 | korpus-besar |
| 2402 | 一方面可以讓活生生的動物自由，另一方面遊客可以與逼真的機械生物一同在水中暢泳。 | yi fang mian ke yi rang huo sheng sheng de dong wu zi you,ling yi fang mian you ke ke yi yu bi zhen de ji xie sheng wu yi tong zai shui zhong chang yong。 | korpus-besar |
| 2403 | 一方面各级党委（党组）要当好“领头羊”，全面发挥“榜样效应”，充分理解和支持中央自上而下传达的政策精神，将党风廉政建设工作放在眼中，摆在心头，全力支持纪检监察干部心无旁骛的干好本职工作，让纪检监察人员能够有充足的精力运用监督执纪四种形态将各类苗头性、倾向性问题解决在萌芽阶段，进而保障各级各部门权责归位，让监督执纪成为经济、社会稳健发展的最大助力。 | yi fang mian ge ji dang wei(dang zu)yao dang hao“ling tou yang”,quan mian fa hui“bang yang xiao ying”,chong fen li jie he zhi chi zhong yang zi shang er xia chuan da de zheng ce jing shen,jiang dang feng lian zheng jian she gong zuo fang zai yan zhong,bai zai xin tou,quan li zhi chi ji jian jian cha gan bu xin wu pang wu de gan hao ben zhi gong zuo,rang ji jian jian cha ren yuan neng gou you chong zu de jing li yun yong jian du zhi ji si zhong xing tai jiang ge lei miao tou xing、qing xiang xing wen ti jie jue zai meng ya jie duan,jin er bao zhang ge ji ge bu men quan ze gui wei,rang jian du zhi ji cheng wei jing ji、she hui wen jian fa zhan de zui da zhu li。 | korpus-besar |
| 2404 | 一方面，在基层党建中，要坚持正确用人导向，把好干部选出来、用起来，通过科学化的干部选拔任用培训，不断提升共产党员队伍素质能力的“上限”，让领导干部作为关键少数的“头雁作用”能望得更远、飞得更高。 | yi fang mian,zai ji ceng dang jian zhong,yao jian chi zheng que yong ren dao xiang,ba hao gan bu xuan chu lai、yong qi lai,tong guo ke xue hua de gan bu xuan ba ren yong pei xun,bu duan ti sheng gong chan dang yuan dui wu su zhi neng li de“shang xian”,rang ling dao gan bu zuo wei guan jian shao shu de“tou yan zuo yong”neng wang de geng yuan、fei de geng gao。 | korpus-besar |
| 2405 | 一方面，在没人反对情况下，公司尤其是相关领导更应该反思，是不是公司管理出了问题？ | yi fang mian,zai mei ren fan dui qing kuang xia,gong si you qi shi xiang guan ling dao geng ying gai fan si,shi bu shi gong si guan li chu le wen ti? | korpus-besar |
| 2406 | 一方面，它发轫于千百年来的家国大爱。 | yi fang mian,ta fa ren yu qian bai nian lai de jia guo da ai。 | korpus-besar |
| 2407 | 一方面实地探访客户不太容易，没法触达；另一方面客户新增业务需求很少，这段时间基本以存量客户的提款为主。 | yi fang mian shi di tan fang ke hu bu tai rong yi,mei fa chu da;ling yi fang mian ke hu xin zeng ye wu xu qiu hen shao,zhe duan shi jian ji ben yi cun liang ke hu de ti kuan wei zhu。 | korpus-besar |
| 2408 | 一方面，我们设计大楼的时候也应该负担起这种责任，”惠伦说。 | yi fang mian,wo men she ji da lou de shi hou ye ying gai fu dan qi zhe zhong ze ren,”hui lun shuo。 | korpus-besar |
| 2409 | 一方面扩大产能，另一方面倡导合理、节约使用口罩。 | yi fang mian kuo da chan neng,ling yi fang mian chang dao he li、jie yue shi yong kou zhao。 | korpus-besar |
| 2410 | 一方面政治問題終須政治解決，另一方面有意見認為社運參與者同時抱有其他個人追求，那麼經濟民生措施能不能夠沖淡民怨？ | yi fang mian zheng zhi wen ti zhong xu zheng zhi jie jue,ling yi fang mian you yi jian ren wei she yun can yu zhe tong shi bao you qi ta ge ren zhui qiu,na me jing ji min sheng cuo shi neng bu neng gou chong dan min yuan? | korpus-besar |
| 2411 | 一方面是货币私人化，另一方面是重商主义资本兼并，经济的发展，变成了一切围绕争夺金银为中心。 | yi fang mian shi huo bi si ren hua,ling yi fang mian shi zhong shang zhu yi zi ben jian bing,jing ji de fa zhan,bian cheng le yi qie wei rao zheng duo jin yin wei zhong xin。 | korpus-besar |
| 2412 | 一方面架设电台，同时关注台湾方面的消息，随时准备反攻或者是撤退。 | yi fang mian jia she dian tai,tong shi guan zhu tai wan fang mian de xiao xi,sui shi zhun bei fan gong huo zhe shi che tui。 | korpus-besar |
| 2413 | 一方面，“用工荒”在建筑工地上愈发明显，碧桂园迫不及待用机器人替代工地上的工人。 | yi fang mian,“yong gong huang”zai jian zhu gong di shang yu fa ming xian,bi gui yuan po bu ji dai yong ji qi ren ti dai gong di shang de gong ren。 | korpus-besar |
| 2414 | 一方面，疫情可能因此无法得到有效控制，不可避免地长期化。 | yi fang mian,yi qing ke neng yin ci wu fa de dao you xiao kong zhi,bu ke bi mian di chang qi hua。 | korpus-besar |
| 2415 | 一方面，疫情除则民心安，防控胜则大局稳，防控之弦一刻也不能放松。 | yi fang mian,yi qing chu ze min xin an,fang kong sheng ze da ju wen,fang kong zhi xian yi ke ye bu neng fang song。 | korpus-besar |
| 2416 | 一方面督促基层党委、政府主动扛起主体责任，有序组织春耕备耕、复工复产，切实做到“一手抓疫情防控、一手抓脱贫攻坚”。 | yi fang mian du cu ji ceng dang wei、zheng fu zhu dong kang qi zhu ti ze ren,you xu zu zhi chun geng bei geng、fu gong fu chan,qie shi zuo dao“yi shou zhua yi qing fang kong、yi shou zhua tuo pin gong jian”。 | korpus-besar |
| 2417 | 一方面社会监管部门应加紧完善相关法律法规，通过完善立法来规范平台的责任、内容，增加互联网平台违法成本，从源头上把好关；各大平台内部也应加大审核力度，强化企业内部管理，提升相关监管技术等。 | yi fang mian she hui jian guan bu men ying jia jin wan shan xiang guan fa lv fa gui,tong guo wan shan li fa lai gui fan ping tai de ze ren、nei rong,zeng jia hu lian wang ping tai wei fa cheng ben,cong yuan tou shang ba hao guan;ge da ping tai nei bu ye ying jia da shen he li du,qiang hua qi ye nei bu guan li,ti sheng xiang guan jian guan ji shu deng。 | korpus-besar |
| 2418 | 一方面积极加强对研运技术人才的投入,探索行业前沿,在移动应用领域屡创佳绩,广阔发展;另一方面深耕高尖技术,持续积累,不断加深科技与用户需求、产业风向的融合统一,更好地服务多元化诉求。 | yi fang mian ji ji jia qiang dui yan yun ji shu ren cai de tou ru,tan suo hang ye qian yan,zai yi dong ying yong ling yu lv chuang jia ji,guang kuo fa zhan;ling yi fang mian shen geng gao jian ji shu,chi xu ji lei,bu duan jia shen ke ji yu yong hu xu qiu、chan ye feng xiang de rong he tong yi,geng hao di fu wu duo yuan hua su qiu。 | korpus-besar |
| 2419 | 一方面，要主动受理用户投诉，接到举报后要认真核实，一旦发现相关平台有侵犯用户权益等行为，就要严格处罚，绝不手软；另一方面，监管部门也要主动加强日常巡视，将执法力量下沉到平台，以便及时发现问题精准治理。 | yi fang mian,yao zhu dong shou li yong hu tou su,jie dao ju bao hou yao ren zhen he shi,yi dan fa xian xiang guan ping tai you qin fan yong hu quan yi deng xing wei,jiu yao yan ge chu fa,jue bu shou ruan;ling yi fang mian,jian guan bu men ye yao zhu dong jia qiang ri chang xun shi,jiang zhi fa li liang xia chen dao ping tai,yi bian ji shi fa xian wen ti jing zhun zhi li。 | korpus-besar |
| 2420 | 一方面，要主动宣传节俭的好处，珍惜粮食的意义；另一方面，要用自己的具体示范传播节俭的好处。 | yi fang mian,yao zhu dong xuan chuan jie jian de hao chu,zhen xi liang shi de yi yi;ling yi fang mian,yao yong zi ji de ju ti shi fan chuan bo jie jian de hao chu。 | korpus-besar |
| 2421 | 一方面，要从中国特色扶贫开发道路中汲取历史经验。 | yi fang mian,yao cong zhong guo te se fu pin kai fa dao lu zhong ji qu li shi jing yan。 | korpus-besar |
| 2422 | 一方面，要以忠诚干净担当为标尺，锻造一批高素质的党员干部队伍。 | yi fang mian,yao yi zhong cheng gan jing dan dang wei biao chi,duan zao yi pi gao su zhi de dang yuan gan bu dui wu。 | korpus-besar |
| 2423 | 一方面要加强思想理论武装，强化讲政治的鲜明导向，突出政治理想信念和党性修养的教育培训，以最新的马克思主义理论研究成果促进干部思想升级、观念更新，引导党员干部自觉以习近平新时代中国特色社会主义理论指导工作实践，坚持对标对表，牢固树立“四个意识”，坚定“四个自信”，做到“两个维护”。 | yi fang mian yao jia qiang si xiang li lun wu zhuang,qiang hua jiang zheng zhi de xian ming dao xiang,tu chu zheng zhi li xiang xin nian he dang xing xiu yang de jiao yu pei xun,yi zui xin de ma ke si zhu yi li lun yan jiu cheng guo cu jin gan bu si xiang sheng ji、guan nian geng xin,yin dao dang yuan gan bu zi jue yi xi jin ping xin shi dai zhong guo te se she hui zhu yi li lun zhi dao gong zuo shi jian,jian chi dui biao dui biao,lao gu shu li“si ge yi shi”,jian ding“si ge zi xin”,zuo dao“liang ge wei hu”。 | korpus-besar |
| 2424 | 一方面，要坚持把自己的事情办好，持续提升科技自主创新能力，在一些优势领域打造“长板”，夯实国际合作基础。 | yi fang mian,yao jian chi ba zi ji de shi qing ban hao,chi xu ti sheng ke ji zi zhu chuang xin neng li,zai yi xie you shi ling yu da zao“zhang ban”,hang shi guo ji he zuo ji chu。 | korpus-besar |
| 2425 | 一方面要如“竹中空”一般，心若瀚海，勇于直面问题和错误，虚心接受群众的意见建议，戒骄戒躁，始终做到初心笃定。 | yi fang mian yao ru“zhu zhong kong”yi ban,xin ruo han hai,yong yu zhi mian wen ti he cuo wu,xu xin jie shou qun zhong de yi jian jian yi,jie jiao jie zao,shi zhong zuo dao chu xin du ding。 | korpus-besar |
| 2426 | 一方面要对贫困户开展多层次专业技能培训，要充分协调用人单位和选聘培训讲师，合理安排课程，注重实用教学，让贫困户学到即用到。 | yi fang mian yao dui pin kun hu kai zhan duo ceng ci zhuan ye ji neng pei xun,yao chong fen xie tiao yong ren dan wei he xuan pin pei xun jiang shi,he li an pai ke cheng,zhu zhong shi yong jiao xue,rang pin kun hu xue dao ji yong dao。 | korpus-besar |
| 2427 | 一方面，要抓住和用好我国发展的重要战略机遇期，把新发展理念贯穿发展全过程和各领域。 | yi fang mian,yao zhua zhu he yong hao wo guo fa zhan de zhong yao zhan lve ji yu qi,ba xin fa zhan li nian guan chuan fa zhan quan guo cheng he ge ling yu。 | korpus-besar |
| 2428 | 一方面，要注重考核民生保障目标任务完成情况，推动领导干部把人民安危冷暖、安居乐业放在心上，把为民造福作为最重要的政绩。 | yi fang mian,yao zhu zhong kao he min sheng bao zhang mu biao ren wu wan cheng qing kuang,tui dong ling dao gan bu ba ren min an wei leng nuan、an ju le ye fang zai xin shang,ba wei min zao fu zuo wei zui zhong yao de zheng ji。 | korpus-besar |
| 2429 | 一方面，要爱岗敬业，勤勤恳恳，兢兢业业，忠于职守，尽职尽责，以最敬业的精神和最饱满的热情，全心全意为人民服务。 | yi fang mian,yao ai gang jing ye,qin qin ken ken,jing jing ye ye,zhong yu zhi shou,jin zhi jin ze,yi zui jing ye de jing shen he zui bao man de re qing,quan xin quan yi wei ren min fu wu。 | korpus-besar |
| 2430 | 一方面要着力学懂弄通做实 新时代中国特色社会主义思想，树牢“四个意识”、坚定“四个自信”，在任何时候、任何情况下“两个维护”的立场都坚如磐石。 | yi fang mian yao zhe li xue dong nong tong zuo shi xin shi dai zhong guo te se she hui zhu yi si xiang,shu lao“si ge yi shi”、jian ding“si ge zi xin”,zai ren he shi hou、ren he qing kuang xia“liang ge wei hu”de li chang dou jian ru pan shi。 | korpus-besar |
| 2431 | 一方面，要突出学习贯彻习近平新时代中国特色社会主义思想这条主线，紧扣抓思想认识到位、抓检视问题到位、抓整改落实到位、抓组织领导到位的要求，看各地区各单位学习教育实不实、调查研究深不深、检视问题准不准、整改落实硬不硬、组织领导强不强，做到评估标准不降低，评估内容不漏项。 | yi fang mian,yao tu chu xue xi guan che xi jin ping xin shi dai zhong guo te se she hui zhu yi si xiang zhe tiao zhu xian,jin kou zhua si xiang ren shi dao wei、zhua jian shi wen ti dao wei、zhua zheng gai luo shi dao wei、zhua zu zhi ling dao dao wei de yao qiu,kan ge di qu ge dan wei xue xi jiao yu shi bu shi、diao cha yan jiu shen bu shen、jian shi wen ti zhun bu zhun、zheng gai luo shi ying bu ying、zu zhi ling dao qiang bu qiang,zuo dao ping gu biao zhun bu jiang di,ping gu nei rong bu lou xiang。 | korpus-besar |
| 2432 | 一方面要管住“吃”，做到不接受群众的宴请，不拿群众“一针一线”，严格遵守纪律“底线”，不逾越纪律“红线”。 | yi fang mian yao guan zhu“chi”,zuo dao bu jie shou qun zhong de yan qing,bu na qun zhong“yi zhen yi xian”,yan ge zun shou ji lv“di xian”,bu yu yue ji lv“hong xian”。 | korpus-besar |
| 2433 | 一方面，要继续全面加强防控， 在全省范围严格落实早发现、早报告、早隔离、早治疗措施，加强疫情监测，集中救治患者，对所有密切接触人员采取居家医学观察。 | yi fang mian,yao ji xu quan mian jia qiang fang kong, zai quan sheng fan wei yan ge luo shi zao fa xian、zao bao gao、zao ge li、zao zhi liao cuo shi,jia qiang yi qing jian ce,ji zhong jiu zhi huan zhe,dui suo you mi qie jie chu ren yuan cai qu ju jia yi xue guan cha。 | korpus-besar |
| 2434 | 一方面，通过党支部教育党员、管理党员、监督党员，充分发挥党员、干部在疫情防控具体工作中的引领带头、榜样示范作用；另一方面，通过党支部的组织群众、宣传群众、凝聚群众、服务群众，让人民群众切实感受党与人民群众的鱼水之情，增强党在人民群众的公信力，引导广大人民群众信党、爱党，听党的话，跟着党走。 | yi fang mian,tong guo dang zhi bu jiao yu dang yuan、guan li dang yuan、jian du dang yuan,chong fen fa hui dang yuan、gan bu zai yi qing fang kong ju ti gong zuo zhong de yin ling dai tou、bang yang shi fan zuo yong;ling yi fang mian,tong guo dang zhi bu de zu zhi qun zhong、xuan chuan qun zhong、ning ju qun zhong、fu wu qun zhong,rang ren min qun zhong qie shi gan shou dang yu ren min qun zhong de yu shui zhi qing,zeng qiang dang zai ren min qun zhong de gong xin li,yin dao guang da ren min qun zhong xin dang、ai dang,ting dang de hua,gen zhe dang zou。 | korpus-besar |
| 2435 | 一方面随意践踏农地，让农户辛勤努力的劳动成果受到“伤害”，喧哗吵闹也打乱农户生活节奏。 | yi fang mian sui yi jian ta nong di,rang nong hu xin qin nu li de lao dong cheng guo shou dao“shang hai”,xuan hua chao nao ye da luan nong hu sheng huo jie zou。 | korpus-besar |
| 2436 | 一方面，马克思主义关于坚守人民立场的思想,在中国共产党人那里得到了坚持，从毛泽东思想到习近平新时代中国特色社会主义思想，都始终贯穿着人民立场。 | yi fang mian,ma ke si zhu yi guan yu jian shou ren min li chang de si xiang,zai zhong guo gong chan dang ren na li de dao le jian chi,cong mao ze dong si xiang dao xi jin ping xin shi dai zhong guo te se she hui zhu yi si xiang,dou shi zhong guan chuan zhe ren min li chang。 | korpus-besar |
| 2437 | 一於當佢唱歌，因此處易搵位，兼冇人搭 ，杯奶茶唔錯，收貨 。 | yi yu dang qu chang ge,yin ci chu yi wen wei,jian mao ren da ,bei nai cha wu cuo,shou huo 。 | korpus-besar |
| 2438 | 一旁专心织着毛衣的奶奶闻言嘟哝道现在超生罚得真重… | yi pang zhuan xin zhi zhe mao yi de nai nai wen yan du nong dao xian zai chao sheng fa de zhen zhong... | korpus-besar |
| 2439 | 一旁的朋友好奇地问道：为什么我打了你以后，你写在沙子上，而现在要刻在石头上呢？ | yi pang de peng you hao qi di wen dao:wei shen me wo da le ni yi hou,ni xie zai sha zi shang,er xian zai yao ke zai shi tou shang ne? | korpus-besar |
| 2440 | 一旁，老汉李才东被围在一圈五彩斑斓的斗盘中，正给这些画有蜻蜓、鱼儿、瓜果蔬菜的斗盘画涂上防腐材料。 | yi pang,lao han li cai dong bei wei zai yi quan wu cai ban lan de dou pan zhong,zheng gei zhe xie hua you qing ting、yu er、gua guo shu cai de dou pan hua tu shang fang fu cai liao。 | korpus-besar |
| 2441 | 一旁陪產的家屬則目睹了這驚悚的一幕，而腹中嬰兒的身體，醫院則另施手術額外取出。 | yi pang pei chan de jia shu ze mu du le zhe jing song de yi mu,er fu zhong ying er de shen ti,yi yuan ze ling shi shou shu e wai qu chu。 | korpus-besar |
| 2442 | 一日，一對幾靚嘅年輕男女「闖入」四人的生活，當然呢個「闖」字唔係咁簡單。 | yi ri,yi dui ji jing kai nian qing nan nv「chuang ru」si ren de sheng huo,dang ran ne ge「chuang」zi wu xi gan jian dan。 | korpus-besar |
| 2443 | 一日三餐，两餐米饭，剩下米饭是常有的事，剩米饭不香不粘糯，没人喜欢吃，加入几种食材二次加工，摇身一变就成了抢手货。 | yi ri san can,liang can mi fan,sheng xia mi fan shi chang you de shi,sheng mi fan bu xiang bu zhan nuo,mei ren xi huan chi,jia ru ji zhong shi cai er ci jia gong,yao shen yi bian jiu cheng le qiang shou huo。 | korpus-besar |
| 2444 | 一日为师，终身为父；滴水之恩，涌泉相报。 | yi ri wei shi,zhong shen wei fu;di shui zhi en,yong quan xiang bao。 | korpus-besar |
| 2445 | 一日，妈祖乍见母羊产子之苦，毅然慧剑斩情丝与保生大帝断绝往来，大帝无端被抛弃非常懊恼，乃在妈祖诞辰（农历三月二十三日）遶境时施法下雨，淋洗妈祖脸上脂粉；保生大帝拉不下面子，就决定下场大雨将妈祖脸上的粉洗下来，让她也体会没面子的感受。 | yi ri,ma zu zha jian mu yang chan zi zhi ku,yi ran hui jian zhan qing si yu bao sheng da di duan jue wang lai,da di wu duan bei pao qi fei chang ao nao,nai zai ma zu dan chen(nong li san yue er shi san ri)rao jing shi shi fa xia yu,lin xi ma zu lian shang zhi fen;bao sheng da di la bu xia mian zi,jiu jue ding xia chang da yu jiang ma zu lian shang de fen xi xia lai,rang ta ye ti hui mei mian zi de gan shou。 | korpus-besar |
| 2446 | 一日，小和尚终于鼓足勇气，到师傅的禅房，向师傅道出了心中的疑惑。 | yi ri,xiao he shang zhong yu gu zu yong qi,dao shi fu de chan fang,xiang shi fu dao chu le xin zhong de yi huo。 | korpus-besar |
| 2447 | 一日，有人问高僧：“如果把山移不过来，怎么办？ | yi ri,you ren wen gao seng:“ru guo ba shan yi bu guo lai,zen me ban? | korpus-besar |
| 2448 | 一旦DNA被切割，那麼重寫生命的密碼就變得簡單了。 | yi danDNAbei qie ge,na me zhong xie sheng ming de mi ma jiu bian de jian dan le。 | korpus-besar |
| 2449 | 一旦了解特朗普政府借疫情攻击中国的真正原因，就会明白其中的原因。 | yi dan liao jie te lang pu zheng fu jie yi qing gong ji zhong guo de zhen zheng yuan yin,jiu hui ming bai qi zhong de yuan yin。 | korpus-besar |
| 2450 | 一旦「二房東」宣布企業破產或卷款跑路，從銀行貸款的租客住不了房卻必須繼續還貸，房東也無法獲得租金。 | yi dan「er fang dong」xuan bu qi ye po chan huo juan kuan pao lu,cong yin xing dai kuan de zu ke zhu bu liao fang que bi xu ji xu hai dai,fang dong ye wu fa huo de zu jin。 | korpus-besar |
| 2451 | 一旦你降低标准，很快你就会失去自己的原则，接着就会失去更多。 | yi dan ni jiang di biao zhun,hen kuai ni jiu hui shi qu zi ji de yuan ze,jie zhe jiu hui shi qu geng duo。 | korpus-besar |
| 2452 | 一旦党员干部发现或者被发现有思想或者行动上的问题时，要及时的调整过来，而不是破罐子破摔，任其发展。 | yi dan dang yuan gan bu fa xian huo zhe bei fa xian you si xiang huo zhe xing dong shang de wen ti shi,yao ji shi de tiao zheng guo lai,er bu shi po guan zi po shuai,ren qi fa zhan。 | korpus-besar |
| 2453 | 一旦具名反映的问题引发关注，当事人及相关责任人难免会被问责，且面临问责泛化、加重的风险。 | yi dan ju ming fan ying de wen ti yin fa guan zhu,dang shi ren ji xiang guan ze ren ren nan mian hui bei wen ze,qie mian lin wen ze fan hua、jia zhong de feng xian。 | korpus-besar |
| 2454 | 一旦出现发热、乏力、咳嗽、腹泻、结膜炎等任何不适，第一时间戴上口罩到附近医疗机构就诊，并主动告诉医生可能的暴露史。 | yi dan chu xian fa re、fa li、ke sou、fu xie、jie mo yan deng ren he bu shi,di yi shi jian dai shang kou zhao dao fu jin yi liao ji gou jiu zhen,bing zhu dong gao su yi sheng ke neng de bao lu shi。 | korpus-besar |
| 2455 | 一旦出现发热、咳嗽、气促等症状，请立即向社区或单位报告，并佩戴口罩、尽量避免乘坐公共交通工具，尽快到附近医院发热门诊就诊。 | yi dan chu xian fa re、ke sou、qi cu deng zheng zhuang,qing li ji xiang she qu huo dan wei bao gao,bing pei dai kou zhao、jin liang bi mian cheng zuo gong gong jiao tong gong ju,jin kuai dao fu jin yi yuan fa re men zhen jiu zhen。 | korpus-besar |
| 2456 | 一旦到了非理性主導，並被堅持和放大的時候，我們只能面對人為的災難。 | yi dan dao le fei li xing zhu dao,bing bei jian chi he fang da de shi hou,wo men zhi neng mian dui ren wei de zai nan。 | korpus-besar |
| 2457 | 一旦加拿大卫生部（Health Canada）批准了疫苗，分配工作将尽快开始。 | yi dan jia na da wei sheng bu(Health Canada)pi zhun le yi miao,fen pei gong zuo jiang jin kuai kai shi。 | korpus-besar |
| 2458 | 一旦医院签署不追纠责任书，它们就可以拿到口罩。 | yi dan yi yuan qian shu bu zhui jiu ze ren shu,ta men jiu ke yi na dao kou zhao。 | korpus-besar |
| 2459 | 一旦发现敌军在挖地道，一般是横挖一条，对洞口放火、灌水或事先埋置铁板。 | yi dan fa xian di jun zai wa di dao,yi ban shi heng wa yi tiao,dui dong kou fang huo、guan shui huo shi xian mai zhi tie ban。 | korpus-besar |
| 2460 | 一旦发现被骗，应当第一时间报警。 | yi dan fa xian bei pian,ying dang di yi shi jian bao jing。 | korpus-besar |
| 2461 | 一旦发现问题，可以定点隔离、及时就医，同时也可以追溯流行病学史。 | yi dan fa xian wen ti,ke yi ding dian ge li、ji shi jiu yi,tong shi ye ke yi zhui su liu xing bing xue shi。 | korpus-besar |
| 2462 | 一旦发觉价格似乎仍不能回到长期均线之上，应立即抛空离场。 | yi dan fa jue jia ge si hu reng bu neng hui dao chang qi jun xian zhi shang,ying li ji pao kong li chang。 | korpus-besar |
| 2463 | 一旦地球村各大洲全被‘新冠’攻陷，那么覆巢之下岂有完卵？ | yi dan di qiu cun ge da zhou quan bei‘xin guan’gong xian,na me fu chao zhi xia qi you wan luan? | korpus-besar |
| 2464 | 一旦失去控制，会酿成世界性的大爆发。 | yi dan shi qu kong zhi,hui niang cheng shi jie xing de da bao fa。 | korpus-besar |
| 2465 | 一旦對接，就會用鈎形成密不透風的接合。 | yi dan dui jie,jiu hui yong gou xing cheng mi bu tou feng de jie he。 | korpus-besar |
| 2466 | 一旦得出結論，審查小組將展開初步審查，以確定是否需要立即採取行動。 | yi dan de chu jie lun,shen cha xiao zu jiang zhan kai chu bu shen cha,yi que ding shi fou xu yao li ji cai qu xing dong。 | korpus-besar |
| 2467 | 一旦患重疾，个人收入就没了，并且患病后期的康复支出、家属照顾的人工成本都很高。 | yi dan huan zhong ji,ge ren shou ru jiu mei le,bing qie huan bing hou qi de kang fu zhi chu、jia shu zhao gu de ren gong cheng ben dou hen gao。 | korpus-besar |
| 2468 | 一旦感到处境危险时，便会发出“咴儿咴”的长叫，似乎是在请求北山给予火力掩护。 | yi dan gan dao chu jing wei xian shi,bian hui fa chu“hui er hui”de zhang jiao,si hu shi zai qing qiu bei shan ji yu huo li yan hu。 | korpus-besar |
| 2469 | 一旦战事不利又匆忙下令撤退，且不能身先士卒，遂使大批基层官兵失去统一指挥陷入混乱，这种天上一脚地下一脚的作战指挥水平，实在不敢恭维。 | yi dan zhan shi bu li you cong mang xia ling che tui,qie bu neng shen xian shi zu,sui shi da pi ji ceng guan bing shi qu tong yi zhi hui xian ru hun luan,zhe zhong tian shang yi jiao di xia yi jiao de zuo zhan zhi hui shui ping,shi zai bu gan gong wei。 | korpus-besar |
| 2470 | 一旦房東发出適當的通知並通過了規定的時間，這意味著他們現在可以開始對張先生提起訴訟。 | yi dan fang dong fa chu shi dang de tong zhi bing tong guo le gui ding de shi jian,zhe yi wei zhu ta men xian zai ke yi kai shi dui zhang xian sheng ti qi su song。 | korpus-besar |
| 2471 | 一旦有一方觉得不合理都有权终止交易！ | yi dan you yi fang jue de bu he li dou you quan zhong zhi jiao yi! | korpus-besar |
| 2472 | 一旦有住院患者存有可疑的因素，但是达不到疑似的标准，可在该区域等待核酸检测和胸片检测结果。 | yi dan you zhu yuan huan zhe cun you ke yi de yin su,dan shi da bu dao yi si de biao zhun,ke zai gai qu yu deng dai he suan jian ce he xiong pian jian ce jie guo。 | korpus-besar |
| 2473 | 一旦有公司面對於不斷增加的債務，開始根據《公司債權人安排法》（Companies’ Creditors Arrangement Act）申請保護，他或他的同事尚未做好準備。 | yi dan you gong si mian dui yu bu duan zeng jia de zhai wu,kai shi gen ju《gong si zhai quan ren an pai fa》(Companies’ Creditors Arrangement Act)shen qing bao hu,ta huo ta de tong shi shang wei zuo hao zhun bei。 | korpus-besar |
| 2474 | 一旦有外來入侵者，它會釋放能引起炎症的化學物質來形成防止感染的物理屏障，以及釋放可破壞受感染細胞的白細胞。 | yi dan you wai lai ru qin zhe,ta hui shi fang neng yin qi yan zheng de hua xue wu zhi lai xing cheng fang zhi gan ran de wu li ping zhang,yi ji shi fang ke po huai shou gan ran xi bao de bai xi bao。 | korpus-besar |
| 2475 | 一旦某个病毒株在人体内稳定下来，就能在全世界范围传播，继而建立起季节性的涨落节律。 | yi dan mou ge bing du zhu zai ren ti nei wen ding xia lai,jiu neng zai quan shi jie fan wei chuan bo,ji er jian li qi ji jie xing de zhang luo jie lv。 | korpus-besar |
| 2476 | 一旦片区内部出现事故，就是搞内部和谐，维护“小圈子”，让圈外的员工受损，架“天线”、搞“勾兑”已严重损害公司和广大客户、员工的切身利益。 | yi dan pian qu nei bu chu xian shi gu,jiu shi gao nei bu he xie,wei hu“xiao quan zi”,rang quan wai de yuan gong shou sun,jia“tian xian”、gao“gou dui”yi yan zhong sun hai gong si he guang da ke hu、yuan gong de qie shen li yi。 | korpus-besar |
| 2477 | 一旦确定之后，加拿大的卫生机构就能够有针对性地进行诊断测试和快速识别预防。 | yi dan que ding zhi hou,jia na da de wei sheng ji gou jiu neng gou you zhen dui xing di jin xing zhen duan ce shi he kuai su shi bie yu fang。 | korpus-besar |
| 2478 | 一旦租客將錢（大多是租賃貸款）交給蛋殼公寓，後者基於所有權，拿去幹甚麼似乎都行。 | yi dan zu ke jiang qian(da duo shi zu lin dai kuan)jiao gei dan ke gong yu,hou zhe ji yu suo you quan,na qu gan shen me si hu dou xing。 | korpus-besar |
| 2479 | 一旦肾虚，我们的机体就会受到各种各样的影响，出现记忆力减退、起夜失眠、腰腿酸软等不适症状，稍不注意还会加重慢性病的病情。 | yi dan shen xu,wo men de ji ti jiu hui shou dao ge zhong ge yang de ying xiang,chu xian ji yi li jian tui、qi ye shi mian、yao tui suan ruan deng bu shi zheng zhuang,shao bu zhu yi hai hui jia zhong man xing bing de bing qing。 | korpus-besar |
| 2480 | 一旦被認為是惡劣或對賽事極具危害，處罰將會升級，可被直接判負。 | yi dan bei ren wei shi e lie huo dui sai shi ji ju wei hai,chu fa jiang hui sheng ji,ke bei zhi jie pan fu。 | korpus-besar |
| 2481 | 一旦觅到一线生机，绝不放过，最终绝处逢生、渡过难关，柳暗花明、达成所愿。 | yi dan mi dao yi xian sheng ji,jue bu fang guo,zui zhong jue chu feng sheng、du guo nan guan,liu an hua ming、da cheng suo yuan。 | korpus-besar |
| 2482 | 一旦过快地放松限制，就会面临病毒的反弹。 | yi dan guo kuai di fang song xian zhi,jiu hui mian lin bing du de fan tan。 | korpus-besar |
| 2483 | 一旦進入車內，為了能開走汽車，還需要進行第二步攻擊。 | yi dan jin ru che nei,wei le neng kai zou qi che,hai xu yao jin xing di er bu gong ji。 | korpus-besar |
| 2484 | 一旦鄰近地區出現社區爆發，屆時將很難避免病毒帶菌者進入本港，大大增加跨境慱播風險。 | yi dan lin jin di qu chu xian she qu bao fa,jie shi jiang hen nan bi mian bing du dai jun zhe jin ru ben gang,da da zeng jia kua jing tuan bo feng xian。 | korpus-besar |
| 2485 | 一旦醫護人員開始對病患去人格化（depersonalization)，並因患者的愚蠢或忽視而將他們視為「病有應得」時，情況將會更惡化。 | yi dan yi hu ren yuan kai shi dui bing huan qu ren ge hua(depersonalization),bing yin huan zhe de yu chun huo hu shi er jiang ta men shi wei「bing you ying de」shi,qing kuang jiang hui geng e hua。 | korpus-besar |
| 2486 | 一旦開始大規模接種，疾控中心會發布針對孕婦的疫苗指導。 | yi dan kai shi da gui mo jie zhong,ji kong zhong xin hui fa bu zhen dui yun fu de yi miao zhi dao。 | korpus-besar |
| 2487 | 一旦闲下来，我就只能百无聊赖地坐在车间里，听着身边同事说着听不懂的家乡话。 | yi dan xian xia lai,wo jiu zhi neng bai wu liao lai di zuo zai che jian li,ting zhe shen bian tong shi shuo zhe ting bu dong de jia xiang hua。 | korpus-besar |
| 2488 | 一旦风筝像飞起来的皮纳塔一样被送到空中，糖果就会像雨点般落下。 | yi dan feng zheng xiang fei qi lai de pi na ta yi yang bei song dao kong zhong,tang guo jiu hui xiang yu dian ban la xia。 | korpus-besar |
| 2489 | 一早起来，晨光初现，五颜六色的帐篷将白果林装点得姹紫嫣红。 | yi zao qi lai,chen guang chu xian,wu yan liu se de zhang peng jiang bai guo lin zhuang dian de cha zi yan hong。 | korpus-besar |
| 2490 | 一时间，乡里乡亲先富带后富、爱心人士和企业雪中送炭、志愿者走村入户… | yi shi jian,xiang li xiang qin xian fu dai hou fu、ai xin ren shi he qi ye xue zhong song tan、zhi yuan zhe zou cun ru hu... | korpus-besar |
| 2491 | 湖湘大地上，爱的力量在拔节、在生长，点滴汇聚成助力脱贫攻坚的磅礴力量。 | hu xiang da di shang,ai de li liang zai ba jie、zai sheng zhang,dian di hui ju cheng zhu li tuo pin gong jian de pang bo li liang。 | korpus-besar |
| 2492 | 一时间人们寻妻觅子、呼姐问妹，沈阳城乱成了一团。 | yi shi jian ren men xun qi mi zi、hu jie wen mei,shen yang cheng luan cheng le yi tuan。 | korpus-besar |
| 2493 | 一时间，大街小巷中城管和小贩玩起了猫捉老鼠的追逐游戏，有甚者还大打出手，造成人身伤亡事故。 | yi shi jian,da jie xiao xiang zhong cheng guan he xiao fan wan qi le mao zhuo lao shu de zhui zhu you xi,you shen zhe hai da da chu shou,zao cheng ren shen shang wang shi gu。 | korpus-besar |
| 2494 | 一时间，解放军数十万精兵云集东南沿海。 | yi shi jian,jie fang jun shu shi wan jing bing yun ji dong nan yan hai。 | korpus-besar |
| 2495 | 」一星期後，她可以自己步行，全家一同享受美食，以前的老媽重新回來，是最好的重陽節禮物。 | 」yi xing qi hou,ta ke yi zi ji bu xing,quan jia yi tong xiang shou mei shi,yi qian de lao ma chong xin hui lai,shi zui hao de zhong yang jie li wu。 | korpus-besar |
| 2496 | 一是创建了一个强大、牢固的战略基地，成为解放军“北战东北，南下长江”的依靠。 | yi shi chuang jian le yi ge qiang da、lao gu de zhan lve ji di,cheng wei jie fang jun“bei zhan dong bei,nan xia chang jiang”de yi kao。 | korpus-besar |
| 2497 | 一是加大宣传培训力度，增强各单位领导干部和工作人员的“三重一大”事项报备意识。 | yi shi jia da xuan chuan pei xun li du,zeng qiang ge dan wei ling dao gan bu he gong zuo ren yuan de“san chong yi da”shi xiang bao bei yi shi。 | korpus-besar |
| 2498 | 一是加大此类事件对于闹事乘客的惩罚力度，违法行为绝不容姑息。 | yi shi jia da ci lei shi jian dui yu nao shi cheng ke de cheng fa li du,wei fa xing wei jue bu rong gu xi。 | korpus-besar |
| 2499 | 一是加大监督执纪，营造“不敢腐”的氛围。 | yi shi jia da jian du zhi ji,ying zao“bu gan fu”de fen wei。 | korpus-besar |
| 2500 | 一是听诉求、强服务，回归“老百姓”。 | yi shi ting su qiu、qiang fu wu,hui gui“lao bai xing”。 | korpus-besar |
