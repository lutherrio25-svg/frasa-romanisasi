# Burmese/Myanmar (MENTAH + Romanisasi mesin)

**Pertanyaan: contoh kalimat asli bagaimana — dan tersusunnya pola apa?**

Aturan identik dengan lapisan karakter & kata: sumber+lisensi wajib ·
verifikasi programatik · atribusi via ID Tatoeba.

**Pola dasar (tipologi umum): S-P-O** — padanan arti kalimat = lapisan `03-arti-dan-bukti`.

## Sumber (diverifikasi 2026-12-12)

| Sumber | Isi | Lisensi |
|---|---|---|
| **Tatoeba** (`tatoeba.org`, pasangan `ind-mya` + pivot eng) | **50 kalimat** (langsung 1) | **CC BY 2.0 FR** — atribusi via ID |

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

- №5 — ဘာ? — RAGU [entri kata/imperatif tunggal — bukan klausa berpola]
- №6 — ဘယ်သူ? — RAGU [entri kata/imperatif tunggal — bukan klausa berpola]
- №7 — သေစမ်း! — RAGU [imperatif/seruan — akhiran wajib tak berlaku utk sapaan]
- №17 — သေလိုက်။ — RAGU [akhiran တယ်/မယ်/ပြီ tak terlihat & gol akhir tak dikenal]
- №19 — အို! — RAGU [imperatif/seruan — akhiran wajib tak berlaku utk sapaan]
- №20 — အာ! — RAGU [imperatif/seruan — akhiran wajib tak berlaku utk sapaan]
- №21 — လာ! — RAGU [imperatif/seruan — akhiran wajib tak berlaku utk sapaan]
- №23 — ဟင့်အင်။ — RAGU [akhiran တယ်/မယ်/ပြီ tak terlihat & gol akhir tak dikenal]

Semua baris lain di file ini **TAAT** hukum pola-kalimat-dunia.md.
| 1 | ဘယ်အချိန်ပဲဖြစ်ဖြစ် ကြိုက်တဲ့အချိန် ဖုန်းခေါ်လို့ရပါတယ်။ | bay akhyi n pe phrac phrac kro k te akhyi n phu n khau lo rapa tay။ | `10630796` |
| 2 | ကြိုက်ရဲ့လား။ | kro k re la။ | `10630806` |
| 3 | မင်းအတွက် စိတ်မကောင်းပါဘူး။ | mang atwak ci t makau ng pa bu။ | `10630828` |
| 4 | ငါက အဆင်သင့်ပဲ။ | nga ka achang sang pe။ | `10630848` |
| 5 | ဘာ? | ba? | `10637998` |
| 6 | ဘယ်သူ? | bay su? | `10637999` |
| 7 | သေစမ်း! | se cam! | `10638004` |
| 8 | တကယ်ပြောတာလား? | takay prau ta la? | `10638007` |
| 9 | နေမကောင်းဘူး။ | ne makau ng bu။ | `10638026` |
| 10 | ငါ့မှာ ကားရှိတယ်။ | nga mha ka rhi tay။ | `10638028` |
| 11 | ငါ သဘောမတူဘူး။ | nga sabau matu bu။ | `10638034` |
| 12 | ဘာလို့ အဲ့ဒီလောက်ထိ ဒေါသထွက်ခဲ့တာလဲ။ | ba lo e di lau k thi dau sathwak khe ta le။ | `10638052` |
| 13 | သူက တံခါးကို ဖွင့်ဖို့ကြိုးစားခဲ့တယ်။ | su ka t kha ko phwang pho kro ca khe tay။ | `10638109` |
| 14 | ဆေးလိပ်သောက်ခြင်းဟာ ကျန်းမာရေးကို ထိခိုက်စေတယ်။ | che li p sau k khrang ha kyan ma re ko thi kho k ce tay။ | `10669048` |
| 15 | ဇီဝဗေဒအကြောင်းစာအုပ်တစ်အုပ်ရေးမယ်။ | ji wabe daakrau ng ca u p tac u p re may။ | `12930907` |
| 16 | မသိဘူး။ | masi bu။ | `12931236` |
| 17 | သေလိုက်။ | se lo k။ | `13069399` |
| 18 | မှန်တယ်။ | mhan tay။ | `13069407` |
| 19 | အို! | o! | `13069417` |
| 20 | အာ! | a! | `13069419` |
| 21 | လာ! | la! | `13069425` |
| 22 | အင်း။ | ang။ | `13069426` |
| 23 | ဟင့်အင်။ | hang ang။ | `13069427` |
| 24 | အဲဒါဘာလဲ။ | e da ba le။ | `13114264` |
| 25 | ဘယ်အချိန်ရှိပြီလဲ။ | bay akhyi n rhi pri le။ | `13114266` |
| 26 | ခင်ဗျား နာမည် ဘယ်လို ခေါ်သလဲ။ | khang bya na many bay lo khau sale။ | `13115632` |
| 27 | နားမလည်ပါဘူး။ | na malany pa bu။ | `13115933` |
| 28 | ကျနော်အိပ်နေတယ်။ | kyanau i p ne tay။ | `13686534` |
| 29 | ကျောင်းမသွားချင်ဘူး။ | kyau ng maswa khyang bu။ | `14057585` |
| 30 | ကျွန်တော်မှာကြောင်နှစ်ကောင်ရှိတယ်။ | kywan tau mha krau ng nhac kau ng rhi tay။ | `14057607` |
| 31 | သင်ဘယ်ကလဲ? | sang bay kale? | `14138966` |
| 32 | မဟုတ်ပါဘူး။ | mahu t pa bu။ | `3189903` |
| 33 | မဟုတ်ဘူး။ | mahu t bu။ | `3189906` |
| 34 | မင်္ဂလာပါ။ နေကောင်းလား။ | mang gala pa။ ne kau ng la။ | `3189925` |
| 35 | ကျွန်တော်ရေသောက်သည် | kywan tau re sau k sany | `Kurasi Sumber Lain` |
| 36 | အမေထမင်းချက်သည် | ame thamang khyak sany | `Kurasi Sumber Lain` |
| 37 | ကောင်းကင်လှသည် | kau ng kang lhasany | `Kurasi Sumber Lain` |
| 38 | ကျွန်ုပ်တို့ကျောင်းသွားသည် | kywanu p to kyau ng swa sany | `Kurasi Sumber Lain` |
| 39 | ညနေအေးသည် | nyane e sany | `Kurasi Sumber Lain` |
| 40 | ကျွန်တော်ထမင်းစားသည် | kywan tau thamang ca sany | `Kurasi Sumber Lain swadesh` |
| 41 | သူရေသောက်သည် | su re sau k sany | `Kurasi Sumber Lain swadesh` |
| 42 | အိမ်ကြီးသည် | i m kri sany | `Kurasi Sumber Lain swadesh` |
| 43 | ဒီနေ့ပူသည် | di ne pu sany | `Kurasi Sumber Lain swadesh` |
| 44 | ကျွန်တော် ထမင်း စားသည်။ | kywan tau thamang ca sany။ | Kurasi Sumber Lain [Saya makan nasi.] |
| 45 | ကျွန်တော် ရေ စားတယ် | kywan tau re ca tay | contoh pola turunan mesin [dari 01] |  |
| 46 | ကျွန်တော် ထမင်း စားတယ် | kywan tau thamang ca tay | contoh pola turunan mesin [dari 01] |  |
| 47 | ကျွန်တော် ရေ မြင်တယ် | kywan tau re mrang tay | contoh pola turunan mesin [dari 01] |  |
| 48 | ကျွန်တော် ထမင်း မြင်တယ် | kywan tau thamang mrang tay | contoh pola turunan mesin [dari 01] |  |
| 49 | ကျွန်တော် ရေ လုပ်တယ် | kywan tau re lu p tay | contoh pola turunan mesin [dari 01] |  |
| 50 | ကျွန်တော် ထမင်း လုပ်တယ် | kywan tau thamang lu p tay | contoh pola turunan mesin [dari 01] |  |
| 51 | ကျွန်တော် ရေ ပေးတယ် | kywan tau re pe tay | contoh pola turunan mesin [dari 01] |  |
| 52 | ကျွန်တော် ထမင်း ပေးတယ် | kywan tau thamang pe tay | contoh pola turunan mesin [dari 01] |  |
| 53 | ကျွန်တော် ရေ သယ်တယ် | kywan tau re say tay | contoh pola turunan mesin [dari 01] |  |
| 54 | ကျွန်တော် ထမင်း သယ်တယ် | kywan tau thamang say tay | contoh pola turunan mesin [dari 01] |  |
| 55 | ကျွန်တော့် နာမည် တွမ်ပါ။ | kywan tau na many twam pa။ | `13115582` |
| 56 | "ကျေးဇူးတန်ပါတယ်။" "ရပါတယ်။" | " kye ju tan pa tay။ "   "rapa tay။ " | `3189936` |
| 57 | ငါ နားမလည် ဘူး။ | nga na malany bu။ | `3189987` |
| 58 | ဂုဏ်ယူပါတယ်။ | gu n yu pa tay။ | `8273756` |
| 59 | ငါ့ နိုင်ငံကူးလက်မှတ် ပျောက်သွားတယ်။ | nga no ng ng ku lak mhat pyau k swa tay။ | `8275275` |
| 60 | ခါလီဖာ မိုးမျှော်တိုက် အဆောက်အဦသည် ယခုအချိန်တွင် ကမ္ဘာ့အမြင့်ဆုံးမိုးမျှော်တိုက်ဖြစ်သည်။ | kha li pha mo myhau to k achau k aဦsany yakhu akhyi n twang kam ba amrang chu mo myhau to k phrac sany။ | `4258007` |
| 61 | ကျေးဇူးပဲ။ | kye ju pe။ | `4456030` |
| 62 | ကျွန်တော် ပင်လယ်တွင် ရေကူး နေသည်။ | kywan tau pang lay twang re ku ne sany။ | `4457427` |
| 63 | နင် နောက်တစ်ခေါက် လောက် ပြန်ပြောပေးလို့ ရမလား။ | nang nau k tac khau k lau k pran prau pe lo ramala။ | `8273800` |
| 64 | ထပ် လုပ် ကြည့်ပါ။ | thap lu p krany pa။ | `8274058` |
| 65 | ထပ် စမ်းပါ ဦး။ | thap cam pa ဦး။ | `8274061` |
| 66 | ထပ် ကြိုးစား ကြည့်ပါ။ | thap kro ca krany pa။ | `8274062` |
| 67 | အိမ်သာ ဘယ်မှာလဲ။ | i m sa bay mha le။ | `3190441` |
| 68 | ကျွန်မက ကျောင်းသူ တစ်‌ယောက် ပါ။ | kywan maka kyau ng su tac ‌yau k pa။ | `4457442` |
| 69 | ထောမ် ရေထဲ ကျမိတယ်။ | thau m re the kyami tay။ | `5163505` |
| 70 | ထောမ် ရေထဲ ချော်လှဲမိတယ်။ | thau m re the khyau lhe mi tay။ | `5163507` |
| 71 | ပတ်စပို့ ပြပါ။ | pat capo prapa။ | `8273815` |
| 72 | မင်း က မြူ တစ်မှုန်‌ လေးတောင် မ ပြောင်းလဲ ဘူး။ | mang ka mru tac mhu n ‌ le tau ng ma prau ng le bu။ | `8273930` |
| 73 | မင်္ဂလာပါ၊ နေကောင်းလား။ | mang gala pa၊ ne kau ng la။ | `3189927` |
| 74 | မှားတယ်။ | mha tay။ | `13069415` |
| 75 | မင်္ဂလာပါ။ | mang gala pa။ | `8273938` |
| 76 | ကြိုဆိုပါတယ်။ | kro cho pa tay။ | `8273939` |
| 77 | လာပါ။ | la pa။ | `4455899` |
| 78 | တစ်ကယ်ကြီးလား။ | tac kay kri la။ | `8289569` |
| 79 | ဘယ်သူလဲ။ | bay su le။ | `8289578` |
| 80 | ပြုံးမယ်။ | pru may။ | `8273991` |
| 81 | ပြုံးပါ။ | pru pa။ | `8273992` |
| 82 | စောင့်ဦး။ | cau ngဦး။ | `8273994` |
| 83 | နေဦး။ | neဦး။ | `8273995` |
| 84 | လာစမ်းပါ။ | la cam pa။ | `8289590` |
| 85 | လာခဲ့စမ်းပါ။ | la khe cam pa။ | `8289591` |
| 86 | အိပ်မက် လှလှ မက်ပါစေ။ | i p mak lhalha mak pa ce။ | `8274034` |
| 87 | မေ့လိုက်တော့။ | me lo k tau။ | `8289583` |
| 88 | ထတော့။ | thatau။ | `4455711` |
| 89 | မတ်တပ် ရပ်။ | mat tap rap။ | `8274089` |
| 90 | မတ်တပ်ရပ်။ | mat tap rap။ | `8274081` |
| 91 | အိပ်ယာ ပေါ်က စမ်း။ | i p ya pau ka cam။ | `8274084` |
| 92 | အိုး တစ်ကယ်လား။ | o tac kay la။ | `8289612` |
| 93 | အိုး တစ်ကယ်ကြီးလား။ | o tac kay kri la။ | `8289614` |
| 94 | ကျွန်တော် က ဆရာဝန် တစ်‌‌ယောက် မဟုတ်ပါ။ | kywan tau ka chara wan tac ‌ ‌yau k mahu t pa။ | `4457415` |
| 95 | အင်္ဂလိပ် စကား ပြောတတ်သလား။ | ang gali p caka prau tat sala။ | `3189952` |
| 96 | ကျေးဇူးပြုလို့ စစ်ပေးပါဦး | kye ju pru lo cac pe paဦး | `8289586` |
| 97 | ကျေးဇူးပြပြီး ငါ့ကို ဆရာဝန် ခေါ်ပေးပါ။ | kye ju prapri nga ko chara wan khau pe pa။ | `8273631` |
| 98 | ကျွန်တော် က လူတစ်‌ယောက်ပါ။ | kywan tau ka lu tac ‌yau k pa။ | `4457407` |
| 99 | ရပ်စမ်း။ | rap cam။ | `8289579` |
| 100 | အိမ်မှာပဲနေပါ။ | i m mha pe ne pa။ | `8626612` |
| 101 | သင် ဘာကို ဆိုလိုတာလဲ။ | sang ba ko cho lo ta le။ | `3388350` |
| 102 | ဘန်ကောက် သည် ထိုင်းနိုင်ငံ၏ မြို့တော်ဖြစ်သည်။ | ban kau k sany tho ng no ng ng၏ mro tau phrac sany။ | `8289642` |
| 103 | ထောမ်က နည်းနည်း ဖျားနေ သလိုပဲ။ | thau m ka nany nany phya ne salo pe။ | `5172788` |
| 104 | မယုံနိုင် စရာပဲ။ | mayu no ng cara pe။ | `8273943` |
| 105 | နင်က ငတုံးပဲ။ | nang ka ngatu pe။ | `8273795` |
| 106 | အသက် ဘယ်လောက်လဲ။ | asak bay lau k le။ | `13117228` |
| 107 | ကျွန်မက မိန်းမ တစ်ယောက် ပါ။ | kywan maka mi n ma tac yau k pa။ | `4457450` |
| 108 | ဘယ်သူ မှ မလာ ဘူး။ | bay su mha mala bu။ | `8274006` |
| 109 | ကျွန်တော် သင် မေးတဲ့ မေးခွန်း ကို တကယ်ပဲ နား မလည် ဘူး။ | kywan tau sang me te me khwan ko takay pe na malany bu။ | `8274183` |
| 110 | ဘယ်နှနာရီရှိပြီလဲ။ | bay nhana ri rhi pri le။ | `4455989` |
| 111 | ခဏစောင့်ပါ။ | khanacau ng pa။ | `4455715` |
| 112 | ဟိုင်း | ho ng | `8273980` |
| 113 | သူတို့ ချကုန်ပြီ။ | su to khyaku n pri။ | `8274014` |
| 114 | သူတို့ ရန်ဖြစ်ကုန်ပြီ။ | su to ran phrac ku n pri။ | `8274015` |
| 115 | ကောင်းသော ညပါ။ | kau ng sau nyapa။ | `8274000` |
| 116 | ကံကောင်းပါစေ။ | k kau ng pa ce။ | `8289599` |
| 117 | မိုးကတစ်နေကုန်ရွာတာပဲ။ | mo katac ne ku n rwa ta pe။ | `4455976` |
| 118 | စိတ်လျှော့။ | ci t lyhau။ | `8289570` |
| 119 | သူတို့ ရေကူးခဲ့ကြတယ်။ | su to re ku khe kratay။ | `5042390` |
| 120 | ပျော်ရွှင်ဖွယ်ရာ အီစတာပွဲတော်ဖြစ်ပါစေ။ | pyau rwhang phway ra i cata pwe tau phrac pa ce။ | `8289595` |
| 121 | ဘယ်သူ နိုင် နိုင် ငါတော့ အံသြမိမှာ ပဲ။ | bay su no ng no ng nga tau srami mha pe။ | `8274385` |
| 122 | သူက ကြည့်ကောင်းတယ်။ | su ka krany kau ng tay။ | `8273934` |
| 123 | သူ က ချော တယ်။ | su ka khyau tay။ | `8273935` |
| 124 | သူ က ယောက်ျားပီသ တယ်။ | su ka yau kျား pi sa tay။ | `8273936` |
| 125 | သူက ခန့်တယ်။ | su ka khan tay။ | `8273937` |
| 126 | တယ်လီဖုန်းနံပါတ်ဘယ်လောက်လဲ | tay li phu n n pa t bay lau k le | `13148740` |
| 127 | ယခု ဘယ်နှနာရီ ရှိပြီလဲ? | yakhu bay nhana ri rhi pri le ? | `5042366` |
| 128 | အိပ်ချင်လိုက်တာ။ | i p khyang lo k ta။ | `10638006` |
| 129 | သူမစကားပြောတာ သိသိသာသာကို မြန်တယ်။ | su macaka prau ta si si sa sa ko mran tay။ | `10799367` |
| 130 | နေကောင်းရဲ့လား ? | ne kau ng re la   ? | `10638012` |
| 131 | ငါ့ကို ခွင့်် ပြုပါဦး။ | nga ko khwang pru paဦး။ | `8274055` |
| 132 | ပျင်းစရာကောင်းလိုက်တာ။ | pyang cara kau ng lo k ta။ | `10651159` |
| 133 | ဟုတ်ရဲ့လား | hu t re la | `10637996` |
| 134 | ကျေးဇူးပြုပြီး ပြန်ပြောပါ။ | kye ju pru pri pran prau pa။ | `3190173` |
| 135 | စိတ်မကောင်းလိုက်တာ။ | ci t makau ng lo k ta။ | `10630829` |
| 136 | ခွေးရှိတယ်။ | khwe rhi tay။ | `10638030` |
| 137 | ကျေးဇူးပြုပြီး သင့် နိုင်ငံကူးလက်မှတ် ကို ပြပေး နိုင် မလား။ | kye ju pru pri sang no ng ng ku lak mhat ko prape no ng mala။ | `8275291` |
| 138 | ကျွန်တော် ထမင်း စားမယ် | kywan tau thamang ca may | contoh pola turunan mesin [dari 01] |
| 139 | ကျွန်တော် အိမ်မှာ ထမင်း စားတယ် | kywan tau i m mha thamang ca tay | contoh pola turunan mesin [dari 01] |
| 140 | ကျွန်တော် ကျောင်းမှာ ထမင်း စားတယ် | kywan tau kyau ng mha thamang ca tay | contoh pola turunan mesin [dari 01] |
| 141 | ကျွန်တော် ဈေးမှာ ထမင်း စားတယ် | kywan tau je mha thamang ca tay | contoh pola turunan mesin [dari 01] |
| 142 | ကျွန်တော် မြို့မှာ ထမင်း စားတယ် | kywan tau mro mha thamang ca tay | contoh pola turunan mesin [dari 01] |
| 143 | ကျွန်တော် ဆိုင်မှာ ထမင်း စားတယ် | kywan tau cho ng mha thamang ca tay | contoh pola turunan mesin [dari 01] |
| 144 | ကျွန်တော် ရေ သောက်တယ် | kywan tau re sau k tay | contoh pola turunan mesin [dari 01] |
| 145 | ကျွန်တော် ရေ သောက်မယ် | kywan tau re sau k may | contoh pola turunan mesin [dari 01] |
| 146 | ကျွန်တော် အိမ်မှာ ရေ သောက်တယ် | kywan tau i m mha re sau k tay | contoh pola turunan mesin [dari 01] |
| 147 | ကျွန်တော် ကျောင်းမှာ ရေ သောက်တယ် | kywan tau kyau ng mha re sau k tay | contoh pola turunan mesin [dari 01] |
| 148 | ကျွန်တော် ဈေးမှာ ရေ သောက်တယ် | kywan tau je mha re sau k tay | contoh pola turunan mesin [dari 01] |
| 149 | ကျွန်တော် မြို့မှာ ရေ သောက်တယ် | kywan tau mro mha re sau k tay | contoh pola turunan mesin [dari 01] |
| 150 | ကျွန်တော် ဆိုင်မှာ ရေ သောက်တယ် | kywan tau cho ng mha re sau k tay | contoh pola turunan mesin [dari 01] |
| 151 | ကျွန်တော် စာအုပ် ဖတ်တယ် | kywan tau ca u p phat tay | contoh pola turunan mesin [dari 01] |
| 152 | ကျွန်တော် စာအုပ် ဖတ်မယ် | kywan tau ca u p phat may | contoh pola turunan mesin [dari 01] |
| 153 | ကျွန်တော် အိမ်မှာ စာအုပ် ဖတ်တယ် | kywan tau i m mha ca u p phat tay | contoh pola turunan mesin [dari 01] |
| 154 | ကျွန်တော် ကျောင်းမှာ စာအုပ် ဖတ်တယ် | kywan tau kyau ng mha ca u p phat tay | contoh pola turunan mesin [dari 01] |
| 155 | ကျွန်တော် ဈေးမှာ စာအုပ် ဖတ်တယ် | kywan tau je mha ca u p phat tay | contoh pola turunan mesin [dari 01] |
| 156 | ကျွန်တော် မြို့မှာ စာအုပ် ဖတ်တယ် | kywan tau mro mha ca u p phat tay | contoh pola turunan mesin [dari 01] |
| 157 | ကျွန်တော် ဆိုင်မှာ စာအုပ် ဖတ်တယ် | kywan tau cho ng mha ca u p phat tay | contoh pola turunan mesin [dari 01] |
| 158 | ကျွန်တော် အိမ် ဆောက်တယ် | kywan tau i m chau k tay | contoh pola turunan mesin [dari 01] |
| 159 | ကျွန်တော် အိမ် ဆောက်မယ် | kywan tau i m chau k may | contoh pola turunan mesin [dari 01] |
| 160 | ကျွန်တော် အိမ်မှာ အိမ် ဆောက်တယ် | kywan tau i m mha i m chau k tay | contoh pola turunan mesin [dari 01] |
| 161 | ကျွန်တော် ကျောင်းမှာ အိမ် ဆောက်တယ် | kywan tau kyau ng mha i m chau k tay | contoh pola turunan mesin [dari 01] |
| 162 | ကျွန်တော် ဈေးမှာ အိမ် ဆောက်တယ် | kywan tau je mha i m chau k tay | contoh pola turunan mesin [dari 01] |
| 163 | ကျွန်တော် မြို့မှာ အိမ် ဆောက်တယ် | kywan tau mro mha i m chau k tay | contoh pola turunan mesin [dari 01] |
| 164 | ကျွန်တော် ဆိုင်မှာ အိမ် ဆောက်တယ် | kywan tau cho ng mha i m chau k tay | contoh pola turunan mesin [dari 01] |
| 165 | ကျွန်တော် ငါး ဖမ်းတယ် | kywan tau nga pham tay | contoh pola turunan mesin [dari 01] |
| 166 | ကျွန်တော် ငါး ဖမ်းမယ် | kywan tau nga pham may | contoh pola turunan mesin [dari 01] |
| 167 | ကျွန်တော် အိမ်မှာ ငါး ဖမ်းတယ် | kywan tau i m mha nga pham tay | contoh pola turunan mesin [dari 01] |
| 168 | ကျွန်တော် ကျောင်းမှာ ငါး ဖမ်းတယ် | kywan tau kyau ng mha nga pham tay | contoh pola turunan mesin [dari 01] |
| 169 | ကျွန်တော် ဈေးမှာ ငါး ဖမ်းတယ် | kywan tau je mha nga pham tay | contoh pola turunan mesin [dari 01] |
| 170 | ကျွန်တော် မြို့မှာ ငါး ဖမ်းတယ် | kywan tau mro mha nga pham tay | contoh pola turunan mesin [dari 01] |
| 171 | ကျွန်တော် ဆိုင်မှာ ငါး ဖမ်းတယ် | kywan tau cho ng mha nga pham tay | contoh pola turunan mesin [dari 01] |
| 172 | ကျွန်တော် ပေါင်မုန့် ဝယ်တယ် | kywan tau pau ng mu n way tay | contoh pola turunan mesin [dari 01] |
| 173 | ကျွန်တော် ပေါင်မုန့် ဝယ်မယ် | kywan tau pau ng mu n way may | contoh pola turunan mesin [dari 01] |
| 174 | ကျွန်တော် အိမ်မှာ ပေါင်မုန့် ဝယ်တယ် | kywan tau i m mha pau ng mu n way tay | contoh pola turunan mesin [dari 01] |
| 175 | ကျွန်တော် ကျောင်းမှာ ပေါင်မုန့် ဝယ်တယ် | kywan tau kyau ng mha pau ng mu n way tay | contoh pola turunan mesin [dari 01] |
| 176 | ကျွန်တော် ဈေးမှာ ပေါင်မုန့် ဝယ်တယ် | kywan tau je mha pau ng mu n way tay | contoh pola turunan mesin [dari 01] |
| 177 | ကျွန်တော် မြို့မှာ ပေါင်မုန့် ဝယ်တယ် | kywan tau mro mha pau ng mu n way tay | contoh pola turunan mesin [dari 01] |
| 178 | ကျွန်တော် ဆိုင်မှာ ပေါင်မုန့် ဝယ်တယ် | kywan tau cho ng mha pau ng mu n way tay | contoh pola turunan mesin [dari 01] |
| 179 | ကျွန်တော် ရေ သယ်မယ် | kywan tau re say may | contoh pola turunan mesin [dari 01] |
| 180 | ကျွန်တော် အိမ်မှာ ရေ သယ်တယ် | kywan tau i m mha re say tay | contoh pola turunan mesin [dari 01] |
| 181 | ကျွန်တော် ကျောင်းမှာ ရေ သယ်တယ် | kywan tau kyau ng mha re say tay | contoh pola turunan mesin [dari 01] |
| 182 | ကျွန်တော် ဈေးမှာ ရေ သယ်တယ် | kywan tau je mha re say tay | contoh pola turunan mesin [dari 01] |
| 183 | ကျွန်တော် မြို့မှာ ရေ သယ်တယ် | kywan tau mro mha re say tay | contoh pola turunan mesin [dari 01] |
| 184 | ကျွန်တော် ဆိုင်မှာ ရေ သယ်တယ် | kywan tau cho ng mha re say tay | contoh pola turunan mesin [dari 01] |
| 185 | ကျွန်တော် ငါး ရှာတယ် | kywan tau nga rha tay | contoh pola turunan mesin [dari 01] |
| 186 | ကျွန်တော် ငါး ရှာမယ် | kywan tau nga rha may | contoh pola turunan mesin [dari 01] |
| 187 | ကျွန်တော် အိမ်မှာ ငါး ရှာတယ် | kywan tau i m mha nga rha tay | contoh pola turunan mesin [dari 01] |
| 188 | ကျွန်တော် ကျောင်းမှာ ငါး ရှာတယ် | kywan tau kyau ng mha nga rha tay | contoh pola turunan mesin [dari 01] |
| 189 | ကျွန်တော် ဈေးမှာ ငါး ရှာတယ် | kywan tau je mha nga rha tay | contoh pola turunan mesin [dari 01] |
| 190 | ကျွန်တော် မြို့မှာ ငါး ရှာတယ် | kywan tau mro mha nga rha tay | contoh pola turunan mesin [dari 01] |
| 191 | ကျွန်တော် ဆိုင်မှာ ငါး ရှာတယ် | kywan tau cho ng mha nga rha tay | contoh pola turunan mesin [dari 01] |
| 192 | ကျွန်တော် ငါး မြင်တယ် | kywan tau nga mrang tay | contoh pola turunan mesin [dari 01] |
| 193 | ကျွန်တော် ငါး မြင်မယ် | kywan tau nga mrang may | contoh pola turunan mesin [dari 01] |
| 194 | ကျွန်တော် အိမ်မှာ ငါး မြင်တယ် | kywan tau i m mha nga mrang tay | contoh pola turunan mesin [dari 01] |
| 195 | ကိစ္စမရှိပါဘူး။ | ကိစ္စမရှိပါဘူး။ | `8289582` |
| 196 | ကျေးဇူးပြုပြီး နေသာ သလို နေ ပါ။ | ကျေးဇူးပြုပြီး  နေသာ  သလို  နေ  ပါ။ | `8274031` |
| 197 | အတိအကျပဲ။ | အတိအကျပဲ။ | `8273951` |
| 198 | ကျွန်တော့် ကို ခွင့်ပြု ပါ။ | ကျွန်တော့်  ကို  ခွင့်ပြု  ပါ။ | `8274056` |
| 199 | ကျေးဇူးပြုပြီး သင့် နိုင်ငံကူးလက်မှတ် ကို ပြပါ။ | ကျေးဇူးပြုပြီး  သင့်  နိုင်ငံကူးလက်မှတ်  ကို  ပြပါ။ | `8275284` |
| 200 | ဘယ်လောက် စိတ်ပျက်ဖို့ကောင်းလဲ။ | ဘယ်လောက်  စိတ်ပျက်ဖို့ကောင်းလဲ။ | `8289598` |
| 201 | သူတို့ ရေကူးနေခဲ့ကြတယ်။ | သူတို့  ရေကူးနေခဲ့ကြတယ်။ | `5042369` |
| 202 | ကျွန်တော်က ကျောင်သား တစ်‌ယောက် ပါ။ | ကျွန်တော်က  ကျောင်သား  တစ် ‌ယောက်  ပါ။ | `4457436` |
| 203 | မင်းက လှတယ်။ | မင်းက  လှတယ်။ | `8273932` |
| 204 | မင်းက ချောတယ်။ | မင်းက  ချောတယ်။ | `8273933` |
| 205 | ဘန်ကောက် သည် ထိုင်နိုင်ငံ၏ မြို့တော်ဖြစ်သည်။ | ဘန်ကောက်  သည်  ထိုင်နိုင်ငံ၏  မြို့တော်ဖြစ်သည်။ | `8289643` |
| 206 | အဲ့ဒါကို ထပ် ပြောပေးပါ။ | အဲ့ဒါကို  ထပ်  ပြောပေးပါ။ | `8273799` |
| 207 | သွားတော့။ | သွားတော့။ | `13069423` |
| 208 | စတော့။ | စတော့။ | `8273997` |
| 209 | မျောက်တွေက ငှက်ပျောသီးကြိုက်ကြတယ်။ | မျောက်တွေက  ငှက်ပျောသီးကြိုက်ကြတယ်။ | `7239142` |
| 210 | ဒီစာအုပ်ကိုကျွန်မ​မဝယ်တော့ဘူး။ | ဒီစာအုပ်ကိုကျွန်မ ​မဝယ်တော့ဘူး။ | `14057579` |
| 211 | ဒီစာအုပ်ကိုကျွန်တော်​မဝယ်တော့ဘူး။ | ဒီစာအုပ်ကိုကျွန်တော် ​မဝယ်တော့ဘူး။ | `14057578` |
