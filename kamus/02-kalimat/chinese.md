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
