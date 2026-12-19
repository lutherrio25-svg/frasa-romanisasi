# -*- coding: utf-8 -*-
"""GELOMBANG F — kurasi 07-terverifikasi [jalur antrian + kandidat terlemah, 2026-12-15].

Sumber (semua diverifikasi satu per satu oleh model, ambang >80% keyakinan):
  * ja & ru : antrian hasil/miss07-*.json + review-*.json yang BELUM ada di 07
    [kata paling frekuen dulu; glosa wiktionary = bukti, kand mesin sering
    keliru — made->belatung, kay->markus — makanya digugurkan kalau ragu];
  * th/tl/km/en : padanan-kandidat-* [mesin/03] top-10k yang punya glosa,
    status bukan SALAH-JANGAN-PROMOSI, belum ada di 07.

Aturan: MAKNA TUNGGAL; bentuk infleksi hanya bila maknanya tunggal & jelas;
arti = padanan Indonesia faktual, bukan karangan; sumber = glosa/pengetahuan
[tercatat di jejak-kurasi.md]. Idempoten: nkey sudah ada di 07 -> dilewati.
Rom = romanisasi_baris [mesin] (latin: kata asli, pola bangun_kurasi_tier1).
Frek = inventaris 05. Keluar: baris baru di kamus/07-terverifikasi.
Dipakai: python laboratorium/bangun/bangun_kurasi_gelombang_f.py
"""
import io, os, re, sys, json, unicodedata
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "mesin"))
from terjemahan import romanisasi_baris


def nkey(w):
    w = w.replace("\u200b", "")
    w = unicodedata.normalize("NFKD", w.strip().lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", w))


ROW07 = re.compile(r"^\| \d+ \| ([^|]+) \| ([^|]*) \| ([^|]*) \| (\d+) \|$")
NAMA2KODE = {"japanese": "ja", "russian": "ru", "thai": "th",
             "tagalog": "tl", "khmer": "km", "english": "en"}
LATIN = {"tagalog", "english"}

# ---- KURASI GELOMBANG F: (kata, arti-tunggal) per bahasa --------------------
KURASI = {
"japanese": [
    ("のに", "walaupun"), ("相手", "pihak lain"), ("まい", "tidak akan"), ("おい", "hei"),
    ("いき", "napas"), ("決め", "perjanjian"), ("ネタ", "bahan cerita"), ("平成", "Era Heisei"),
    ("やはり", "ternyata"), ("会場", "tempat pertemuan"), ("再生", "menghidupkan kembali"), ("昭和", "Era Showa"),
    ("ご覧", "lihat"), ("がる", "penanda rasa"), ("マイ", "milik sendiri"), ("困る", "kesulitan"),
    ("ガチ", "serius"), ("売り", "penjualan"), ("リア", "belakang"), ("入手", "perolehan"),
    ("進む", "maju"), ("ばっか", "hanya"), ("色んな", "berbagai"), ("具合", "kondisi"),
    ("さっさと", "dengan cepat"), ("各種", "berbagai"), ("介護", "perawatan"), ("減少", "penurunan"),
    ("同時", "bersamaan"), ("対戦", "pertandingan"), ("機種", "model"), ("辺り", "sekitar"),
    ("オフ", "nonaktif"), ("加藤", "marga Kato"), ("ラスト", "terakhir"), ("実質", "substansi"),
    ("構築", "konstruksi"), ("中村", "marga Nakamura"), ("小林", "marga Kobayashi"), ("上野", "Ueno"),
    ("実用", "kegunaan"), ("渡辺", "marga Watanabe"), ("理事", "direktur"), ("伊藤", "marga Ito"),
    ("決まり", "aturan"), ("容易", "mudah"), ("判定", "penilaian"), ("阪神", "Osaka-Kobe"),
    ("事例", "kasus"), ("個別", "individual"), ("執行", "pelaksanaan"), ("好評", "populer"),
    ("デッキ", "dek"), ("配慮", "pertimbangan"), ("スルー", "melewati"), ("守り", "pertahanan"),
    ("推奨", "rekomendasi"), ("生放送", "siaran langsung"), ("転換", "perubahan"), ("青森", "Aomori"),
    ("スクール", "sekolah"), ("入場", "masuk"), ("手間", "waktu dan tenaga"), ("揚げ", "gorengan"),
    ("進出", "ekspansi"), ("過激", "ekstrem"), ("違和感", "rasa janggal"), ("がんばれ", "semangat"),
    ("ミラー", "cermin"), ("切り替え", "pengalihan"), ("劣化", "kemunduran"), ("北部", "bagian utara"),
    ("取締役", "direktur"), ("早速", "segera"), ("開幕", "pembukaan"), ("なので", "karena itu"),
    ("アルバイト", "kerja paruh waktu"), ("ゲット", "mendapatkan"), ("作曲", "penciptaan lagu"), ("夏休み", "libur musim panas"),
    ("暴走", "mengamuk"), ("発想", "gagasan"), ("発覚", "pengungkapan"), ("稼働", "operasi"),
    ("突入", "menyerbu"), ("群馬", "Gunma"), ("被災", "terdampak bencana"), ("量産", "produksi massal"),
    ("香川", "Kagawa"), ("ぴったり", "pas"), ("スポット", "tempat"), ("ワシントン", "Washington"),
    ("入荷", "kedatangan barang"), ("岩手", "Iwate"), ("応用", "penerapan"), ("案件", "perkara"),
    ("永久", "abadi"), ("独特", "unik"), ("言い訳", "alasan"), ("あくまで", "terus-menerus"),
    ("ダーク", "gelap"), ("中島", "marga Nakajima"), ("予選", "penyisihan"), ("井上", "marga Inoue"),
    ("初代", "generasi pertama"), ("和歌山", "Wakayama"), ("学び", "pembelajaran"), ("師匠", "guru"),
    ("欲求", "hasrat"), ("活性", "aktivitas"), ("用途", "kegunaan"), ("着る", "memakai"),
    ("知的", "intelektual"), ("離脱", "keluar"), ("代行", "perwakilan"), ("入社", "masuk perusahaan"),
    ("全面", "menyeluruh"), ("出勤", "berangkat kerja"), ("取れる", "lepas"), ("喜ぶ", "senang"),
    ("家電", "peralatan rumah tangga"), ("年収", "penghasilan tahunan"), ("愛媛", "Ehime"), ("戦国", "zaman perang"),
    ("放射線", "radiasi"), ("本編", "isi utama"), ("もしも", "kalau"), ("ソング", "lagu"),
    ("レディ", "wanita"), ("一旦", "sementara"), ("不能", "tidak mampu"), ("人妻", "wanita menikah"),
    ("修行", "latihan rohani"), ("削減", "pemotongan"), ("回線", "koneksi"), ("地味", "sederhana"),
    ("山下", "marga Yamashita"), ("後輩", "adik tingkat"), ("徹底", "menyeluruh"), ("悩む", "khawatir"),
    ("操縦", "mengendalikan"), ("新型", "model baru"), ("本名", "nama asli"), ("目線", "sudut pandang"),
    ("県内", "dalam prefektur"), ("自社", "perusahaan sendiri"), ("電動", "listrik"), ("飲食", "makan dan minum"),
    ("それにしても", "bagaimanapun"), ("各国", "berbagai negara"), ("地点", "titik"), ("月末", "akhir bulan"),
    ("東海", "Tokai"), ("検出", "deteksi"), ("法的", "legal"), ("県民", "penduduk prefektur"),
    ("規格", "standar"), ("難易", "tingkat kesulitan"), ("かわり", "pengganti"), ("つくる", "membuat"),
    ("はやく", "cepat"), ("エア", "udara"), ("ステーション", "stasiun"), ("ノン", "tanpa"),
    ("不快", "tidak enak"), ("共演", "tampil bersama"), ("厚生", "kesejahteraan"), ("富士", "Gunung Fuji"),
    ("審議", "pembahasan"), ("小池", "marga Koike"), ("当該", "yang bersangkutan"), ("生成", "pembentukan"),
    ("発動", "pengaktifan"), ("結成", "pembentukan"), ("若手", "pemuda"), ("隊長", "kapten"),
    ("サウンド", "suara"), ("ゾーン", "zona"), ("出番", "giliran"), ("初日", "hari pertama"),
    ("回路", "sirkuit"), ("夜中", "tengah malam"), ("完結", "penyelesaian"), ("揺れ", "guncangan"),
    ("摂取", "pengambilan"), ("村上", "marga Murakami"), ("満載", "muatan penuh"), ("疾患", "penyakit"),
    ("転職", "pindah kerja"), ("近代", "zaman modern"), ("遺体", "jenazah"), ("重大", "serius"),
    ("あんなに", "sebegitu"), ("お礼", "terima kasih"), ("ますます", "makin"), ("ウッド", "kayu"),
    ("ケア", "perhatian"), ("シルバー", "perak"), ("ファー", "bulu"), ("ワイド", "lebar"),
    ("一生懸命", "sepenuh hati"), ("三浦", "Miura"), ("内側", "bagian dalam"), ("出品", "pameran"),
    ("南部", "bagian selatan"), ("原子力", "tenaga nuklir"), ("同級生", "teman sekelas"), ("大震災", "bencana gempa besar"),
    ("流通", "peredaran"), ("良し", "baik"), ("覚醒", "kesadaran"), ("迎える", "menyambut"),
    ("頑張る", "berjuang"), ("そうですね", "begitu ya"), ("ギャグ", "lelucon"), ("ドクター", "doktor"),
    ("ナイス", "bagus"), ("ファミリー", "keluarga"), ("レギュラー", "reguler"), ("一般人", "orang biasa"),
    ("世界一", "terbaik di dunia"), ("促進", "percepatan"), ("出会う", "bertemu"), ("大野", "marga Ono"),
    ("実習", "praktik"), ("気持ちいい", "menyenangkan"), ("登山", "mendaki gunung"), ("苦しい", "menyakitkan"),
    ("調達", "pengadaan"), ("逃れ", "pelarian"), ("進歩", "kemajuan"), ("順番", "urutan"),
    ("騒ぎ", "keributan"), ("やがて", "akhirnya"), ("イスラム", "Islam"), ("オイル", "minyak"),
    ("ムービー", "film"), ("一種", "jenis"), ("佐野", "marga Sano"), ("偉大", "hebat"),
    ("出張", "perjalanan dinas"), ("在住", "tinggal"), ("小泉", "marga Koizumi"), ("徳島", "Tokushima"),
    ("教員", "guru"), ("羨ましい", "iri"), ("ゆえ", "sebab"), ("キャンセル", "pembatalan"),
    ("ベイ", "teluk"), ("リクエスト", "permintaan"), ("公認", "pengakuan resmi"), ("再会", "pertemuan kembali"),
    ("助かる", "selamat"), ("定番", "andalan"), ("後者", "yang kedua"), ("救助", "penyelamatan"),
    ("本音", "perasaan sejati"), ("梅田", "Umeda"), ("機嫌", "suasana hati"), ("車内", "dalam kendaraan"),
    ("雑談", "bincang-bincang"), ("さいたま", "Saitama"), ("すか", "omong kosong"), ("グルメ", "penikmat makanan"),
    ("マックス", "maksimum"), ("保健", "kesehatan"), ("副業", "pekerjaan sampingan"), ("半端", "setengah jadi"),
    ("売れる", "laris"), ("往復", "pulang-pergi"), ("整形", "bedah plastik"), ("演じる", "berperan"),
    ("無償", "gratis"), ("目立つ", "menonjol"), ("着替え", "ganti baju"), ("クオリティ", "kualitas"),
    ("世話", "asuhan"), ("主体", "unsur utama"), ("光景", "pemandangan"), ("切れる", "putus"),
    ("変動", "perubahan"), ("曖昧", "kabur"), ("本田", "marga Honda"), ("秋葉原", "Akihabara"),
    ("総務", "urusan umum"), ("行事", "acara"), ("軽減", "pengurangan"), ("隊員", "anggota"),
    ("シール", "stiker"), ("ピース", "damai"), ("ランダム", "acak"), ("レジ", "kasir"),
    ("一員", "anggota"), ("両手", "kedua tangan"), ("中野", "Nakano"), ("住人", "penduduk"),
    ("合同", "gabungan"), ("山崎", "marga Yamazaki"), ("後日", "hari kemudian"), ("池田", "Ikeda"),
    ("解禁", "pencabutan larangan"), ("誇る", "bangga"), ("長時間", "waktu lama"), ("のんびり", "santai"),
    ("プロデュース", "produksi"), ("健全", "sehat"), ("必ずしも", "tidak selalu"), ("手軽", "praktis"),
    ("提携", "kerja sama"), ("敷地", "lahan"), ("本店", "toko utama"), ("株価", "harga saham"),
    ("生じる", "terjadi"), ("用品", "perlengkapan"), ("短期", "jangka pendek"), ("藤井", "marga Fujii"),
    ("キム", "marga Kim"), ("プリンセス", "putri"), ("ボイス", "suara"), ("上限", "batas atas"),
    ("先月", "bulan lalu"), ("国産", "produksi dalam negeri"), ("幼い", "kekanak-kanakan"), ("推定", "perkiraan"),
    ("無断", "tanpa izin"), ("金沢", "Kanazawa"), ("防災", "pencegahan bencana"), ("震災", "bencana gempa"),
    ("順調", "lancar"), ("黒髪", "rambut hitam"), ("いっしょ", "bersama"), ("いつの間にか", "tanpa terasa"),
    ("につき", "mengenai"), ("アンダー", "di bawah"), ("典型", "tipikal"), ("外側", "bagian luar"),
    ("大学院", "sekolah pascasarjana"), ("大賞", "hadiah utama"), ("循環", "siklus"), ("新着", "baru tiba"),
    ("消防", "pemadam kebakaran"), ("特急", "ekspres"), ("考察", "kajian"), ("賞金", "uang hadiah"),
    ("転売", "jual ulang"), ("野田", "Noda"), ("食材", "bahan makanan"), ("魔王", "iblis"),
    ("べし", "harus"), ("やりとり", "pertukaran"), ("何者", "seseorang"), ("入門", "masuk perguruan"),
    ("前年", "tahun lalu"), ("参り", "berkunjung"), ("承知", "persetujuan"), ("減る", "berkurang"),
    ("爆笑", "terbahak-bahak"), ("社内", "dalam perusahaan"), ("空き", "ruang kosong"), ("育ち", "pertumbuhan"),
    ("見学", "pengamatan"), ("護衛", "pengawal"), ("インパクト", "dampak"), ("オート", "otomatis"),
    ("サンタ", "Sinterklas"), ("マイナー", "minor"), ("モーニング", "pagi"), ("上場", "tercatat di bursa"),
    ("下がる", "turun"), ("仕上げ", "penyelesaian"), ("体内", "dalam tubuh"), ("個体", "individu"),
    ("先進", "maju"), ("基盤", "dasar"), ("居住", "tempat tinggal"), ("心から", "dari lubuk hati"),
    ("慰安", "penghiburan"), ("日本一", "terbaik di Jepang"), ("歴代", "berbagai generasi"), ("炭酸", "asam karbonat"),
    ("特有", "khas"), ("白石", "marga Shiraishi"), ("祝日", "hari libur nasional"), ("絶賛", "pujian"),
    ("行使", "penggunaan"), ("観戦", "menonton"), ("通学", "berangkat sekolah"), ("阿部", "marga Abe"),
    ("プリント", "cetakan"), ("一貫", "konsisten"), ("一連", "serangkaian"), ("中小", "kecil dan menengah"),
    ("先頭", "terdepan"), ("共産", "komunis"), ("内緒", "rahasia"), ("内蔵", "bawaan"),
    ("凍結", "pembekuan"), ("右側", "sebelah kanan"), ("坂本", "marga Sakamoto"), ("寸前", "sesaat sebelum"),
    ("悪質", "jahat"), ("未だ", "belum"), ("来店", "berkunjung ke toko"), ("格闘", "berkelahi"),
    ("正社員", "karyawan tetap"), ("歯科", "kedokteran gigi"), ("決まる", "ditetapkan"), ("潜水", "menyelam"),
    ("濃厚", "kental"), ("移籍", "pindah"), ("迷い", "keragu-raguan"), ("お昼", "siang"),
    ("お湯", "air panas"), ("アナル", "anus"), ("ウエスト", "pinggang"), ("ドット", "titik"),
    ("上田", "Ueda"), ("区分", "pengelompokan"), ("図る", "merencanakan"), ("好意", "simpati"),
    ("安田", "marga Yasuda"), ("役に立つ", "berguna"), ("後継", "penerus"), ("怪獣", "monster"),
    ("支部", "cabang"), ("早朝", "dini hari"), ("有する", "memiliki"), ("知名度", "popularitas"),
    ("石田", "marga Ishida"), ("継承", "pewarisan"), ("縮小", "pengurangan"), ("背後", "di belakang"),
    ("藤原", "marga Fujiwara"), ("身近", "dekat"), ("連発", "beruntun"), ("開業", "membuka usaha"),
    ("騎乗", "menunggang"), ("黒田", "marga Kuroda"), ("オーダー", "pesanan"), ("ビジョン", "visi"),
    ("レール", "rel"), ("伸びる", "memanjang"),
],
"russian": [
    ("стоит", "berharga"), ("владимир", "Vladimir"), ("таки", "tetap juga"), ("сергей", "Sergey"),
    ("михаил", "Mikhail"), ("бывает", "kadang"), ("николай", "Nikolai"), ("алексей", "Alexey"),
    ("дмитрий", "Dmitry"), ("одни", "satu"), ("ан", "namun"), ("депутаты", "anggota parlemen"),
    ("игорь", "Igor"), ("павел", "Pavel"), ("ленина", "Lenin"), ("относится", "menyangkut"),
    ("евгений", "Yevgeny"), ("занимает", "menduduki"), ("мид", "Kementerian Luar Negeri"), ("ведет", "memimpin"),
    ("олег", "Oleg"), ("ван", "raja"), ("путина", "Putin"), ("плюс", "plus"),
    ("моем", "mencuci"), ("правил", "memerintah"), ("елена", "Elena"), ("иди", "pergi"),
    ("прибыли", "tiba"), ("речи", "pidato"), ("узнал", "mengetahui"), ("петра", "Petrus"),
    ("фронта", "barisan"), ("василий", "Vasily"), ("встречу", "bertemu"), ("само", "sendiri"),
    ("борис", "Boris"), ("константин", "Konstantin"), ("ольга", "Olga"), ("департамента", "departemen"),
    ("женой", "istri"), ("запада", "barat"), ("музея", "museum"), ("написано", "ditulis"),
    ("начался", "dimulai"), ("объявил", "mengumumkan"), ("подходит", "cocok"), ("попросил", "meminta"),
    ("потерял", "kehilangan"), ("признать", "mengakui"), ("режиме", "rezim"), ("сделано", "dibuat"),
    ("силами", "kekuatan"), ("соревнования", "pertandingan"), ("составил", "menyusun"), ("сотрудники", "karyawan"),
    ("спросил", "bertanya"), ("стоимости", "biaya"), ("существуют", "ada"), ("успеха", "keberhasilan"),
    ("фильмов", "film"), ("шести", "enam"), ("беларуси", "Belarus"), ("бизнеса", "bisnis"),
    ("думает", "berpikir"), ("компанию", "perusahaan"), ("лиге", "liga"), ("марк", "Mark"),
    ("отдыха", "istirahat"), ("отношениях", "hubungan"), ("полное", "penuh"), ("половины", "separuh"),
    ("получит", "mendapatkan"), ("приняла", "menerima"), ("романа", "novel"), ("совершил", "melakukan"),
    ("состоялась", "berlangsung"), ("состояния", "keadaan"), ("стадии", "tahap"), ("субботу", "Sabtu"),
    ("твою", "milik kamu"), ("убийстве", "pembunuhan"), ("успел", "berhasil"), ("автора", "penulis"),
    ("большинства", "mayoritas"), ("границе", "perbatasan"), ("даст", "memberi"), ("думают", "berpikir"),
    ("жду", "menunggu"), ("камеры", "kamera"), ("конкурса", "kontes"), ("начинают", "memulai"),
    ("ноябре", "November"), ("объекта", "objek"), ("парке", "taman"), ("подготовке", "persiapan"),
    ("понимает", "mengerti"), ("поставил", "menempatkan"), ("появляется", "muncul"), ("придет", "datang"),
    ("приехали", "tiba"), ("пришло", "datang"), ("программ", "program"), ("пытались", "berusaha"),
    ("разработки", "pengembangan"), ("слышал", "mendengar"), ("смогут", "bisa"), ("списке", "daftar"),
    ("стиле", "gaya"), ("теми", "itu"), ("увеличения", "peningkatan"), ("украинского", "Ukraina"),
    ("учителя", "guru"), ("формирования", "pembentukan"), ("ваших", "milik anda"), ("вторых", "kedua"),
    ("канала", "kanal"), ("лечения", "pengobatan"), ("любил", "menyukai"), ("матчи", "pertandingan"),
    ("мероприятий", "acara"), ("неплохо", "lumayan"), ("новому", "baru"), ("огня", "api"),
    ("ответственности", "tanggung jawab"), ("подобные", "serupa"), ("работала", "bekerja"), ("реформы", "reformasi"),
    ("следующим", "berikutnya"), ("сообщает", "melaporkan"), ("уходит", "pergi"), ("флота", "armada"),
    ("автомобиля", "mobil"), ("американских", "Amerika"), ("белые", "putih"), ("братья", "saudara laki-laki"),
    ("действует", "berlaku"), ("дэвид", "David"), ("жили", "tinggal"), ("личности", "pribadi"),
    ("мероприятия", "acara"), ("молодые", "muda"), ("надежды", "harapan"), ("независимости", "kemerdekaan"),
    ("общее", "umum"), ("объекты", "objek"), ("опасности", "bahaya"), ("осталась", "tinggal"),
    ("планеты", "planet"), ("повезло", "beruntung"), ("помните", "ingat"), ("противника", "lawan"),
    ("пункта", "poin"), ("развитии", "pengembangan"), ("результатам", "hasil"), ("рубля", "rubel"),
    ("руководства", "kepemimpinan"), ("сделает", "membuat"), ("секунд", "detik"), ("службе", "layanan"),
    ("сможете", "bisa"), ("структуры", "struktur"), ("схемы", "skema"), ("сцене", "adegan"),
    ("твое", "milik kamu"), ("увидела", "melihat"), ("ужасно", "mengerikan"), ("читал", "membaca"),
    ("авторов", "penulis"), ("анатолий", "Anatoly"), ("видишь", "melihat"), ("вовремя", "tepat waktu"),
    ("высокие", "tinggi"), ("годом", "tahun"), ("жертв", "korban"), ("звучит", "berbunyi"),
    ("ким", "marga Kim"), ("компанией", "perusahaan"), ("моменты", "momen"), ("ног", "kaki"),
    ("отдать", "mengembalikan"), ("отличается", "berbeda"), ("отрасли", "bidang"), ("отставку", "pengunduran diri"),
    ("половине", "separuh"), ("половину", "separuh"), ("рабочего", "pekerja"), ("рабочей", "pekerja"),
    ("разрешения", "izin"), ("районах", "distrik"), ("рассказывает", "menceritakan"), ("соответствует", "sesuai"),
    ("столицы", "ibu kota"), ("строительстве", "konstruksi"), ("сумму", "jumlah"), ("суток", "sehari semalam"),
    ("телефону", "telepon"), ("уверены", "yakin"), ("украинские", "Ukraina"), ("улицу", "jalan"),
    ("установки", "instalasi"), ("участке", "area"), ("химии", "kimia"), ("четырех", "empat"),
    ("члена", "anggota"), ("антон", "Anton"), ("вашу", "milik anda"), ("встрече", "pertemuan"),
    ("входят", "masuk"), ("гибели", "kematian"), ("главные", "utama"), ("двоих", "dua orang"),
    ("зале", "aula"), ("защиту", "pertahanan"), ("именем", "nama"), ("интересов", "minat"),
    ("использованием", "penggunaan"), ("используется", "digunakan"), ("используют", "menggunakan"), ("конституции", "konstitusi"),
    ("красная", "merah"), ("лесу", "hutan"), ("литературе", "sastra"), ("любое", "apapun"),
    ("мер", "ukuran"), ("миллиона", "juta"), ("наличии", "ketersediaan"), ("начались", "dimulai"),
    ("основы", "dasar"), ("остальное", "sisanya"), ("отмечает", "menandai"), ("погибших", "meninggal"),
    ("подобных", "serupa"), ("понравилось", "berkenan"), ("попала", "terkena"), ("привело", "mengakibatkan"),
    ("проходят", "berlangsung"), ("разу", "sekali"), ("результатом", "hasil"), ("россиян", "warga Rusia"),
    ("смотрит", "menonton"), ("смотрю", "menonton"), ("собственно", "sebenarnya"), ("собственности", "kepemilikan"),
    ("согласен", "setuju"), ("сотрудничества", "kerja sama"), ("суде", "pengadilan"), ("третьей", "ketiga"),
    ("тюрьмы", "penjara"), ("участка", "area"), ("учреждений", "lembaga"), ("финала", "final"),
    ("характеристики", "karakteristik"), ("целей", "tujuan"), ("армию", "tentara"), ("белого", "putih"),
    ("белых", "putih"), ("билеты", "tiket"), ("большинстве", "mayoritas"), ("взяла", "mengambil"),
    ("газете", "koran"), ("городу", "kota"), ("дворе", "halaman"), ("делаешь", "melakukan"),
    ("деревни", "desa"), ("дому", "rumah"), ("заводе", "pabrik"), ("здании", "gedung"),
    ("капитала", "modal"), ("красивая", "cantik"), ("лаборатории", "laboratorium"), ("майкл", "Michael"),
    ("максим", "Maksim"), ("мамы", "ibu"), ("медали", "medali"), ("молодежи", "pemuda"),
    ("напоминает", "mengingatkan"), ("обама", "Obama"), ("обществе", "masyarakat"), ("политике", "politik"),
    ("полную", "penuh"), ("поняли", "mengerti"), ("поражения", "kekalahan"), ("последним", "terakhir"),
    ("посмотрел", "melihat"), ("поступил", "bertindak"), ("приходилось", "terpaksa"), ("проекте", "proyek"),
    ("пятницу", "Jumat"), ("растет", "tumbuh"), ("решением", "keputusan"), ("самую", "paling"),
    ("сидит", "duduk"), ("смогу", "bisa"), ("согласился", "setuju"), ("содержит", "berisi"),
    ("способен", "mampu"), ("сути", "inti"), ("творчества", "kreasi"), ("умерла", "meninggal"),
    ("фирмы", "firma"), ("штаба", "markas"), ("эпохи", "zaman"), ("ввиду", "mengingat"),
    ("видим", "melihat"), ("воде", "air"), ("вопроса", "pertanyaan"), ("выбора", "pilihan"),
    ("выиграла", "memenangkan"), ("вынужден", "terpaksa"), ("вышло", "keluar"), ("границу", "perbatasan"),
    ("группой", "kelompok"), ("губернатора", "gubernur"), ("делали", "melakukan"), ("деревне", "desa"),
    ("известны", "terkenal"), ("израиля", "Israel"), ("использовали", "menggunakan"), ("кампании", "kampanye"),
    ("классе", "kelas"), ("клиентов", "klien"), ("корабля", "kapal"), ("мнения", "pendapat"),
    ("многом", "banyak hal"), ("назвали", "menyebut"), ("недалеко", "dekat"), ("поезда", "kereta"),
    ("политику", "politik"), ("появилось", "muncul"), ("пределах", "batas"), ("произведений", "karya"),
    ("просит", "meminta"), ("серию", "seri"), ("соглашения", "kesepakatan"), ("создал", "menciptakan"),
    ("статей", "artikel"), ("удовольствием", "kesenangan"), ("ушла", "pergi"), ("включает", "termasuk"),
    ("встречаются", "bertemu"),
],
"thai": [
    ("ตัว", "tubuh"), ("จุน", "menopang"), ("ใด", "apa pun"), ("คั่ง", "macet"),
    ("ดังกล่าว", "tersebut"), ("พวก", "kelompok"), ("ครบ", "lengkap"), ("ทรง", "memegang"),
    ("กระทา", "puyuh"), ("หลีก", "menghindar"), ("ลัด", "memotong"), ("ปฏิบัติ", "melaksanakan"),
    ("มูก", "bisu"), ("ประชุม", "berkumpul"), ("เดียวกัน", "sama"), ("แค่", "hanya"),
    ("ประจำ", "rutin"), ("สัมพันธ์", "berhubungan"), ("สึก", "terkikis"), ("เดิม", "semula"),
    ("เปลี่ยนแปลง", "berubah"), ("ปรากฏ", "muncul"), ("ดำเนินการ", "menjalankan"), ("รอบ", "putaran"),
    ("โดยเฉพาะ", "khususnya"), ("พา", "membawa"), ("แตกต่าง", "berbeda"), ("วิธีการ", "metode"),
    ("นอง", "banjir"), ("ทอย", "melempar"), ("ราชการ", "pemerintahan"), ("สุภา", "pengadilan"),
    ("วดี", "pagar"), ("กลายเป็น", "menjadi"), ("แน่ว", "teguh"), ("ไม่ว่า", "apapun"),
    ("เฉพาะ", "khusus"), ("ชิด", "dekat"), ("ราย", "kasus"), ("บริหาร", "mengelola"),
    ("หลังจาก", "setelah"), ("ร่าง", "bentuk"), ("ทางการ", "resmi"), ("สบ", "bertemu"),
    ("ส่าย", "menggoyang"), ("อัตรา", "tingkat"), ("เจือ", "mencampur"), ("นอกจาก", "kecuali"),
    ("อำ", "menyembunyikan"), ("ไง", "bagaimana"), ("ฉบับ", "edisi"), ("ฐานะ", "status"),
    ("เน้น", "menekankan"), ("แยก", "memisahkan"), ("สิ้นใจ", "meninggal"), ("ทั่วไป", "umum"),
    ("คุ้ย", "menggali"), ("พัก", "beristirahat"), ("วัย", "usia"), ("เหมาะสม", "sesuai"),
    ("แน่", "pasti"), ("กรรมการ", "anggota komite"), ("รื่น", "gembira"), ("แหล่ง", "sumber"),
    ("เพิ่ง", "baru saja"), ("ที่มา", "asal"), ("ไม่ค่อย", "jarang"), ("ระบุ", "menentukan"),
    ("แกว", "bengkuang"), ("หนม", "kue"), ("ส่งเสริม", "mendorong"), ("กิจการ", "usaha"),
    ("หน่วยงาน", "lembaga"), ("ก็ตาม", "apapun"), ("ชาวบ้าน", "warga desa"), ("แทบ", "hampir"),
    ("ปลาย", "ujung"), ("เตรียม", "menyiapkan"), ("ประเด็น", "isu"), ("ตัดต่อ", "mengedit"),
    ("เจริญ", "berkembang"), ("เรื่อย", "terus-menerus"), ("ขยาย", "memperluas"), ("สรุป", "rangkuman"),
    ("ล่อง", "mengalir"), ("หาม", "membawa"), ("ทุ่ม", "melempar"), ("คลาย", "melonggarkan"),
    ("ย่ำยี", "menindas"), ("สงบ", "tenang"), ("หลักฐาน", "bukti"), ("พ้น", "lepas"),
    ("นิติกรรม", "tindakan hukum"), ("แม้แต่", "bahkan"), ("เอกชน", "swasta"), ("ดำรง", "mempertahankan"),
    ("ง่าม", "garpu"), ("มั่นคง", "kokoh"), ("หลวง", "utama"), ("ย่าม", "tas"),
    ("ชู", "mengangkat"), ("แผ่น", "lembar"), ("มหา", "agung"), ("แท้จริง", "sebenarnya"),
    ("แต่งตั้ง", "menunjuk"), ("ประสิทธิภาพ", "efisiensi"), ("ผู้คน", "orang-orang"), ("ภายนอก", "luar"),
],
"tagalog": [
    ("si", "penanda nama"), ("man", "bahkan"), ("daw", "kabarnya"), ("ilalim", "di bawah"),
    ("lalo", "lebih"), ("higit", "lebih"), ("agad", "segera"), ("dahilan", "alasan"),
    ("ginawa", "membuat"), ("pati", "juga"), ("gamit", "alat"), ("tapos", "selesai"),
    ("muna", "sementara"), ("bang", "dentum"), ("ayaw", "tidak mau"), ("mataas", "tinggi"),
    ("kaso", "tetapi"), ("nagkaroon", "memiliki"), ("so", "jadi"), ("karamihan", "mayoritas"),
    ("noon", "dahulu"), ("video", "video"), ("ganito", "begini"), ("taga", "tebasan"),
    ("dami", "jumlah"), ("lumabas", "keluar"), ("sanhi", "sebab"), ("subalit", "namun"),
    ("grupo", "grup"), ("nangyari", "terjadi"), ("tingin", "pandangan"), ("mahalaga", "penting"),
    ("opisyal", "pejabat"), ("huli", "terakhir"), ("sabay", "bersamaan"), ("miyembro", "anggota"),
    ("banal", "keramat"), ("patuloy", "berlanjut"), ("tuwing", "setiap kali"), ("sarap", "lezat"),
    ("bigyan", "memberi"), ("ganap", "lengkap"), ("resulta", "hasil"), ("serbisyo", "layanan"),
    ("beses", "kali"), ("bukod", "terpisah"), ("namatay", "meninggal"), ("drama", "drama"),
    ("halip", "pengganti"), ("hirap", "sulit"), ("ganda", "keindahan"), ("gayon", "begitu"),
    ("klase", "kelas"), ("umalis", "pergi"), ("pagdating", "kedatangan"), ("sumunod", "mengikuti"),
    ("ukol", "mengenai"), ("epekto", "efek"), ("ibinigay", "diberikan"), ("mahigit", "lebih dari"),
    ("maliliit", "kecil"), ("pananaw", "pandangan"), ("asa", "harapan"), ("sama", "bersama"),
    ("akala", "dugaan"), ("kabataan", "pemuda"), ("kabila", "sebelah"), ("hawak", "pegangan"),
    ("pinuno", "pemimpin"), ("taas", "tinggi"), ("tiyak", "pasti"), ("usap", "percakapan"),
    ("boy", "anak laki-laki"), ("Kristiyano", "Kristen"), ("mahusay", "terampil"), ("unlad", "kemajuan"),
    ("kulang", "kurang"), ("plano", "rencana"), ("likas", "alamiah"), ("malawak", "luas"),
    ("natural", "alami"), ("ibigay", "diberikan"), ("kaalaman", "pengetahuan"), ("puro", "murni"),
    ("base", "dasar"), ("gayundin", "begitu juga"), ("kawalan", "kekurangan"), ("tabi", "sebelah"),
    ("tungkulin", "tanggung jawab"), ("malamang", "kemungkinan"), ("gumamit", "menggunakan"), ("publiko", "publik"),
    ("ugnayan", "hubungan"), ("sintomas", "gejala"), ("yata", "mungkin"), ("iisa", "satu"),
    ("normal", "normal"), ("uli", "lagi"), ("eksena", "adegan"), ("hinggil", "tujuan"),
    ("pansin", "perhatian"), ("popular", "populer"), ("espesyal", "istimewa"), ("industriya", "industri"),
    ("komunidad", "komunitas"), ("akda", "karangan"), ("isyu", "isu"), ("kada", "setiap"),
    ("militar", "tentara"), ("numero", "angka"), ("papunta", "menuju"), ("panig", "sisi"),
    ("patakaran", "kebijakan"), ("pinsala", "kerusakan"),
],
"khmer": [
    ("កួច", "mengikat"), ("ក្ដ", "penis"), ("ក្រួស", "kerikil"), ("ខុស", "salah"),
    ("ចប់", "selesai"), ("ញឹក", "rapat"), ("តឹក", "lumbung"), ("តំណ", "sambungan"),
    ("តូន", "ton"), ("ប៊ិច", "pulpen"), ("បួស", "menjadi imam"), ("មិញ", "baru saja"),
    ("មធុ", "madu"), ("មុម", "sudut"), ("លីវ", "lajang"), ("វណ", "luka"),
    ("វិទូ", "bijak"), ("សូទ", "memasak"), ("ហួស", "melampaui"), ("កត់", "mencatat"),
    ("គុន", "seni bela diri"), ("ចឹក", "menggigit"), ("ចត", "berhenti"), ("ទប់", "menghalang"),
    ("ទួល", "bukit"), ("មណី", "batu permata"), ("ម្រឹត", "kematian"), ("យូដូ", "judo"),
    ("រុយ", "lalat"), ("អូស", "menyeret"), ("ងូត", "mandi"), ("បុល", "berhutang"),
    ("ខ្សឹប", "berbisik"), ("ន័យ", "arti"), ("នីល", "Nil"), ("រូង", "lubang"),
    ("របស់", "barang"), ("ឃុំ", "desa"), ("ឈប់", "berhenti"), ("ប៉ុម", "apel"),
    ("មូស", "nyamuk"), ("យល់", "mengerti"), ("រួម", "menyatukan"), ("វក", "monyet"),
    ("ស៊ុប", "sup"), ("ឡូ", "lusin"), ("រត់", "berlari"), ("នឹក", "merindukan"),
    ("ឈឺ", "sakit"), ("អតិ", "sangat"), ("វូ", "gasing"), ("ទី", "penanda urutan"),
    ("រ៉", "menggergaji"), ("ខំ", "berusaha"), ("មី", "mie"), ("កករ", "lumpur"),
    ("កកាយ", "menggaruk"), ("កក់ក្ដៅ", "hangat"), ("កក្កដា", "Juli"), ("កងទ័ព", "angkatan darat"),
    ("កងទ័ពជើងទឹក", "angkatan laut"), ("កងទ័ពជើងអាកាស", "angkatan udara"), ("កងពល", "satuan militer"), ("កងពលធំ", "divisi"),
    ("កងវរសេនាធំ", "resimen"), ("កងអនុសេនាធំ", "kompi"), ("កង់បេរ៉ា", "Canberra"), ("កង់ស៊ែរ", "kanker"),
    ("កង់ហ្គូរូ", "kanguru"), ("កង្កែប", "katak"), ("កង្ខា", "keraguan"), ("កង្វល់", "kecemasan"),
    ("កង្ហារ", "kipas"), ("កច្ចជាតិ", "tumbuhan beracun"), ("កជើង", "pergelangan kaki"), ("កញ្ចក់", "cermin"),
    ("កញ្ចុកបត្តសត្វ", "kumbang"), ("កញ្ចុំ", "gugus"), ("កញ្ឆា", "ganja"), ("កញ្ជនជៃ", "ikan gabus"),
    ("កញ្ជួ", "kurang ajar"), ("កញ្ជើ", "bakul"), ("កញ្ជះ", "budak"), ("កញ្ជ្រឹល", "campak"),
    ("កញ្ជ្រោង", "rubah"), ("កញ្ញា", "September"), ("កដិពន្ធនាឡិកា", "zona waktu"), ("កដៃ", "pergelangan tangan"),
    ("កដ្ឋមណ្ឌូ", "Kathmandu"), ("កណ្ដក", "duri"), ("កណ្ដកសញ្ញា", "koma"), ("កណ្ដាប់", "genggaman"),
    ("កណ្ដាស់", "bersin"), ("កណ្ដឹង", "bel"), ("កណ្ដុរ", "tikus"), ("កណ្ដុរប្រែង", "tikus"),
    ("កណ្ដូប", "belalang"), ("កណ្ដួយ", "vagina"), ("កណ្ដៀង", "batu safir"), ("កណ្ដៀត", "menenteng"),
    ("កណ្ដៀរ", "anai-anai"), ("កណ្ដៀវ", "arit"), ("កតវេទី", "bersyukur"), ("កតិកា", "perjanjian"),
    ("កតិកាសញ្ញា", "perjanjian"), ("កត់ហេតុ", "melaporkan"), ("កត្តា", "faktor"), ("កថា", "pidato"),
    ("កថាភាគ", "bab"), ("កនិដ្ឋ", "adik laki-laki"), ("កន្ត្រៃ", "gunting"), ("កន្ទក់", "dedak"),
    ("កន្ទាលត្រអាក", "ruam gatal"), ("កន្ទុំរុយ", "capung"), ("កន្ទួត", "cermai"), ("កន្ទេល", "tikar"),
],
"english": [
    ("is", "adalah"), ("on", "aktif"), ("was", "adalah (lampau)"), ("are", "adalah"),
    ("has", "memiliki"), ("were", "adalah (lampau)"), ("had", "memiliki (lampau)"), ("would", "akan (syarat)"),
    ("any", "apapun"), ("then", "kemudian"), ("could", "bisa"), ("said", "berkata"),
    ("most", "paling"), ("much", "banyak"), ("should", "seharusnya"), ("may", "boleh"),
    ("really", "benar-benar"), ("did", "melakukan"), ("years", "tahun"), ("being", "keberadaan"),
    ("too", "juga"), ("going", "pergi"), ("before", "sebelum"), ("why", "mengapa"),
    ("down", "turun"), ("through", "melalui"), ("last", "terakhir"), ("such", "seperti"),
    ("something", "sesuatu"), ("can't", "tidak bisa"), ("used", "memakai"), ("both", "kedua"),
    ("every", "setiap"), ("state", "keadaan"), ("around", "sekitar"), ("better", "lebih baik"),
    ("another", "lain"), ("does", "melakukan"), ("own", "milik"), ("things", "benda"),
    ("under", "di bawah"), ("next", "berikutnya"), ("each", "setiap"), ("didn't", "tidak"),
    ("found", "menemukan"), ("must", "harus"), ("ever", "selalu"), ("second", "kedua"),
    ("someone", "seseorang"), ("away", "menjauh"), ("days", "hari"), ("lot", "banyak"),
    ("doing", "melakukan"), ("called", "memanggil"), ("having", "memiliki"), ("thought", "pikiran"),
    ("done", "selesai"), ("getting", "mendapat"), ("god", "Tuhan"), ("looking", "melihat"),
    ("women", "wanita"), ("care", "perhatian"), ("times", "waktu"), ("anything", "apapun"),
    ("case", "kasus"), ("nothing", "tidak ada"), ("enough", "cukup"), ("everything", "segalanya"),
    ("making", "pembuatan"), ("told", "memberi tahu"), ("doesn't", "tidak"), ("once", "sekali"),
    ("including", "termasuk"), ("seen", "dilihat"), ("states", "negara bagian"), ("based", "berbasis"),
    ("men", "pria"), ("national", "nasional"), ("took", "mengambil"), ("came", "datang"),
    ("though", "meskipun"), ("went", "pergi"), ("actually", "sebenarnya"), ("American", "orang Amerika"),
    ("less", "lebih sedikit"), ("order", "urutan"), ("says", "mengatakan"), ("season", "musim"),
    ("shit", "kotoran"), ("thank", "terima kasih"), ("children", "anak"), ("everyone", "semua orang"),
    ("general", "umum"), ("united", "bersatu"), ("using", "menggunakan"), ("area", "wilayah"),
    ("following", "berikutnya"), ("makes", "membuat"), ("whole", "seluruh"), ("face", "wajah"),
    ("maybe", "mungkin"), ("president", "presiden"), ("working", "bekerja"), ("games", "permainan"),
    ("news", "berita"), ("able", "mampu"), ("early", "awal"), ("friends", "teman"),
    ("I'll", "saya akan"), ("information", "informasi"), ("local", "lokal"), ("post", "tiang"),
    ("video", "video"), ("young", "muda"), ("ago", "yang lalu"), ("others", "yang lain"),
    ("social", "sosial"), ("court", "halaman"), ("given", "diberikan"), ("guys", "kawan"),
    ("half", "setengah"), ("level", "rata"), ("mind", "pikiran"), ("single", "tunggal"),
    ("coming", "datang"), ("control", "mengendalikan"), ("death", "kematian"),
],
}
# --------------------------------------------------------------------------

total_baru = 0
for nama, isi in KURASI.items():
    kode = NAMA2KODE[nama]
    frek = {}
    p = os.path.join(R, "kamus", "05-perluasan-frekuensi", "inventaris-%s.txt" % nama)
    for ln in io.open(p, encoding="utf-8", errors="ignore"):
        if not ln.strip():
            continue
        w, _, fr = ln.rstrip("\n").rpartition("\t")
        if w and fr.isdigit():
            frek[nkey(w)] = int(fr)
    ada = set()
    for f in sorted(os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))):
        if re.fullmatch(re.escape(nama) + r"-\d+\.md", f):
            for ln in io.open(os.path.join(R, "kamus", "07-terverifikasi", f),
                              encoding="utf-8", errors="ignore"):
                m = ROW07.match(ln)
                if m:
                    ada.add(nkey(m.group(1)))
    baru, terlihat = [], set()
    for w, a in isi:
        k = nkey(w)
        if k in ada or k in terlihat:
            continue
        terlihat.add(k)
        rom = w if nama in LATIN else (romanisasi_baris(w, kode).strip() or w)
        baru.append((w, rom, a, frek.get(k, 999999)))
    if not baru:
        print("%-9s: 0 baris baru [semua sudah ada]" % nama)
        continue
    bagian = sorted(int(m.group(1)) for m in
                    (re.fullmatch(re.escape(nama) + r"-(\d+)\.md", f)
                     for f in os.listdir(os.path.join(R, "kamus", "07-terverifikasi"))) if m)
    dst = os.path.join(R, "kamus", "07-terverifikasi", "%s-%d.md" % (nama, bagian[-1]))
    baris = ["| 1 | %s | %s | %s | %d |" % (w, rom, a, fr) for w, rom, a, fr in baru]
    with io.open(dst, "a", encoding="utf-8", newline="\n") as fh:
        akhir = io.open(dst, "rb").read()[-1:]
        if akhir and akhir != b"\n":
            fh.write("\n")
        fh.write("\n".join(baris) + "\n")
    total_baru += len(baru)
    print("%-9s: +%d baris baru [%d sudah ada/skip] -> %s"
          % (nama, len(baru), len(isi) - len(baru), os.path.basename(dst)))
print("TOTAL BARU: %d baris" % total_baru)
