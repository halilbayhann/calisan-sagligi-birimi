# -*- coding: utf-8 -*-
"""Eksik kalanların takibi; işyeri hekimi, uzman ve yönetici desteği yokken yapılacaklar; bunların akış ve yazıları."""
from icerik import L, b, UST, SAYI

# ------------------------------------------------------------------ eksiklerin takibi
KODLAR = [
    ("T", "Tamam", "Muayene ve bütün tetkikler bitti, sonuç kişiye bildirildi.", "Sonraki tarih: 12 ay", "Hayır"),
    ("K", "Kısmen eksik", "Yapılanı dosyaya koyun, eksik kalemi adıyla yazın (ör. “işitme testi”). Bütün muayeneyi baştan istemeyin.", "30 gün", "Evet"),
    ("D", "Dış hastanede bekliyor", "Sevk, randevu ve sonuç tarihini ayrı ayrı yazın. Randevu bulunamadıysa bunu kişinin kusuru saymayın.", "30 gün; olmazsa toplu gün listesine", "Evet"),
    ("N", "Nöbette veya vardiyada", "Nöbet çıkışına ya da mesai başına yeni saat verin.", "Aynı hafta", "Evet"),
    ("Y", "Yıllık izinde", "İzindeyken çağırmayın. İzin bitişini insan kaynaklarından alıp dönüş haftasına randevu yazın.", "Dönüşten sonra 5 iş günü", "Süresi 12 ayı aşmadıysa hayır"),
    ("R", "Raporlu", "Rapor süresince çağırmayın. Dönünce normal muayene; sık veya uzun raporda hekim, hastalığın işle ilgisini de sorar.", "Dönüşten sonra 5 iş günü", "Süresi 12 ayı aşmadıysa hayır"),
    ("U", "Uzun süre yok<br><small>(doğum, ücretsiz izin, askerlik)</small>", "Listeden silmeyin, “askıda” yazın. İşe başladığı gün muayene edin; 6 ayı geçtiyse İSG bilgi yenileme eğitimi de gerekir.", "İşe başladığı gün", "Çalışmadığı sürece hayır"),
    ("G", "Geçici görevde", "Sizden giden: fiilen çalıştığı kurumdan muayene bilgisini yazıyla isteyin. Size gelen: listenize ekleyin.", "Görevin ilk haftası", "Evet, kim yapacak yazılana kadar"),
    ("X", "Reddetti veya mazeretsiz gelmedi", '<a href="#akis-gelmeyen">Gelmeyen personel akışını</a> başlatın.', "Akıştaki süreler", "Evet"),
    ("A", "Ayrıldı, nakil gitti", "Dosyayı kapatıp arşive kaldırın. Yeni kurum isterse onaylı örnek gönderilir.", "En az 15 yıl saklama", "Hayır"),
]
BASAMAK = [
    ("Randevu kaçtı", "Aynı gün kod yazılır: izinli mi, raporlu mu, nöbette mi, gelmedi mi?", "Birim"),
    ("3 iş günü", "Aranır, ikinci randevu verilir.", "Birim"),
    ("15. gün", "Hastanede yapılabilen eksikler (kan, film, EKG, görme eşeli) kapatılmış olur.", "Birim, hekim"),
    ("30. gün", "Mazeretsiz gelmeyene yazılı davet. Dış tetkiki bekleyen toplu gün listesine alınır.", "Yönetim, birim"),
    ("45. gün", "Kapanmayan eksikler sayı olarak yönetime yazılır.", "Birim sorumlusu"),
    ("60. gün", "Muayenesi hiç yapılmamış kişi için hekimin yazılı görüşü istenir.", "Hekim, yönetim"),
]
EKSIK_KURAL = [
    "Tek çizelge tutun. Defter, HBYS çıktısı ve dosya ayrı ayrı gezerse eksik bulunamaz.",
    "Listeyi her ayın ilk haftası insan kaynaklarının izin, rapor ve ayrılış listesiyle karşılaştırın.",
    "Son muayenesi 11 ayı dolduran kişi izne çıkacaksa muayenesini izinden önceye alın.",
    "Eksikleri kişiye göre değil kaleme göre toplayın: “12 kişinin işitme testi eksik” cümlesi yönetimde karar çıkarır.",
    "Çizelgeyi birimde kilitli tutun. Birim amirine yalnız “tamam” veya “eksik” bilgisi, yönetime yalnız sayı gider.",
]

# ------------------------------------------------------------------ hekim, uzman, yönetici yokken
IMZA = [
    ("Öykü almak, muayene etmek", "Evet", "Evet", "Öyküyü yazar, tansiyon ve görme ölçer"),
    ("Kan, film ve test istemek", "Evet", "Evet", "İstemi ve sonucu takip eder"),
    ("Sonucu yorumlamak, uzmana sevk", "Evet", "Evet", "Hayır"),
    ("Radyasyon EK-1 formunu doldurmak", "Evet; form “hekim” diyor", "Evet", "Çalışanın dolduracağı ilk sayfayı hazırlar"),
    ("EK-2’deki “çalışmaya elverişlidir” kararı", "<b>Hayır.</b> Form işyeri hekimliği belgesi numarası istiyor", "Evet", "Hayır"),
    ("Aşı ve yaralanma izlemi", "Evet", "Evet", "Tarihleri izler, çağırır"),
]
BOLUSUM = [
    ("Aile hekimliği uzmanı", "Dosyanın sahibi", "EK-2 öykü ve fizik muayene (göz, kulak-burun-boğaz, deri dahil), eksik kontrolü, sevk kararı"),
    ("Dahiliye uzmanı", "Kan ve kronik hastalık", "Hemogram, AST, ALT, üre, kreatinin, şeker, idrar ve EKG’deki sapmalar; tansiyon, şeker, tiroid hastaları"),
    ("Enfeksiyon uzmanı", "Bulaşıcı hastalık", "Hepatit, HIV, verem sonuçları, aşı programı, iğne batması izlemi, enfeksiyon kontrol komitesi"),
    ("Birim hemşiresi veya sorumlusu", "Düzen ve kayıt", "Randevu, form, çizelge, sonuç takibi. Tıbbi karar vermez"),
]
HEKIM_YOL = [
    ("Başka kamu kurumundaki belgeli hekim", "İl sağlık müdürlüğünden ilde işyeri hekimliği belgesi olan hekim istenir. Hekimin muvafakati ve üst yöneticinin onayı gerekir.",
     "Hekimin belgesi hazır olduğu için eğitim beklenmez. 230 çalışan için ayda 57,5 saat yeter; ek ödeme ayda en çok 80 saat üzerinden yapılır.", L("6331", "md.8/7")),
    ("Kendi hekiminizin belge alması", "Üç hekiminizden biri işyeri hekimliği eğitimine ve sınavına girer, sonra asıl görevinin yanında görevlendirilir.",
     "Kalıcı çözüm. Eğitim izni ve ücreti için yönetim kararı gerekir.", f"{L('6331', 'md.8/7')}; {L('hekim')}"),
    ("Çalışan sağlığı merkezi (ÇASMER)", "İl sağlık müdürlüğüne ilinizde kurulu ve yetkili ÇASMER olup olmadığı sorulur.",
     "2025’te kanuna eklendi; Sağlık Bakanlığına bağlıdır, kan alma ve test hizmeti de verebilir.", L("6331", "md.3, 6")),
    ("Dışarıdan hizmet alımı", "Bakanlığın döner sermayeli kuruluşundan doğrudan veya yetkili ortak sağlık ve güvenlik biriminden (OSGB) ihaleyle alınır.",
     "Bütçe ve idari-mali işler müdürünün işlemi gerekir.", L("6331", "md.6")),
]
BRANS = [
    ("Göz, radyasyon çalışanı", "İlk göz dibi muayenesi bir kez yapılmış olmalı. Sonra yalnız son bir yılda yeni bulanık görme varsa göz uzmanına gidilir.",
     "İlk muayenenin belgesini dosyaya koyun. Her yıl bulanık görme sorusunu sorup yanıtı forma yazın.", "İlk muayenesi hiç olmayan veya yeni şikâyeti olan", L("radyasyonek", "EK-1")),
    ("Göz, ekranla çalışan", "İşe başlarken, hekimin belirlediği aralıkla ve görme zorluğunda göz muayenesi.",
     "Hemşire görme eşeliyle ölçer, hekim değerlendirir.", "Görmesi düşük veya şikâyeti olan", L("gozetim")),
    ("Cildiye", "EK-1’deki el ve cilt bulgularını formu dolduran hekim yazar. EK-2’de deri, fizik muayenenin parçasıdır.",
     "Muayene eden hekim el sırtına, tırnağa, kıl dökülmesine, kalınlaşmaya bakar ve forma işler.", "Geçmeyen yara, şüpheli leke, EK-1’de bulgu", f"{L('radyasyonek', 'EK-1')}; {L('gozetim', 'EK-2 formu')}"),
    ("Kulak-burun-boğaz ve işitme", "Gürültü 85 dB(A)’yı aşıyorsa işitme testi zorunlu. Testi odyolog veya odyometrist yapar; KBB uzmanı raporu işyeri hekimi isterse gerekir.",
     "Önce gürültü ölçümü yaptırın; kimlerin teste gireceği netleşir. Testi toplu tek günde yaptırın.", "Testte kayıp çıkan, kulak şikâyeti olan", f"{L('gurultu', 'md.5, 13')}; {L('tetkik', 'md.10')}"),
    ("Göğüs hastalıkları", "Film ve solunum testini işyeri hekimi değerlendirir; uzman raporu istenirse alınır.",
     "Filmi kendi röntgeninizde çekin.", "Film şüpheli, deri testi pozitif, solunum testi bozuk", L("tetkik", "md.9, 11")),
]
UZAK = [
    ("1", "Önce hekiminiz muayene etsin", "Herkesi üç branşa göndermeyin. Yalnız yukarıdaki son sütuna girenler sevk edilir; liste büyük ölçüde kısalır."),
    ("2", "Test hastaneye gelsin", f"İzin belgeli gezici iş sağlığı aracında film, işitme, solunum, göz ölçümü, EKG ve kan alma yapılabilir ({L('tetkik')}). Araç yalnız OSGB, ÇASMER veya kamu İSG biriminde bulunur; izin belgesini isteyin."),
    ("3", "Uzman bir günlüğüne gelsin", f"İl sağlık müdürlüğünden yılda bir iki gün göz, cildiye ve KBB uzmanı istenir. Bakanlık personelini geçici görevlendirebilir ({L('atama', 'md.11')}). Haftalık veya günlük görevlendirmenin usulünü il müdürlüğüne sorun."),
    ("4", "Toplu gün alın", "İl hastanesinden MHRS dışında, yalnız personele ayrılmış bir gün isteyin. Grup hastane aracıyla gider, sonuçlar toplu gelir."),
    ("5", "Tek tek randevu en son yol olsun", "Sevk yazısı verin, 30 gün süre koyun. Randevu bulunamazsa kişi bunu tarihli olarak bildirir, listeye geri döner."),
]
KIMIN_ISI = [
    ("Tarama planı", "Taslağı ve listeyi hazırlamak", "Tetkikleri belirlemek", "Onaylamak, birimlere duyurmak"),
    ("Randevu", "Çağırmak, hatırlatmak, kaydetmek", "Muayene etmek", "Personeli mesai içinde göndermek"),
    ("Eksik uzman", "Kaç kişi, hangi branş, sayıyla yazmak", "Kimin sevk edileceğine karar vermek", "Görevlendirme, araç ve toplu gün istemek"),
    ("Gelmeyen personel", "Davet ve tutanağı hazırlamak", "Yüz yüze görüşmek", "Daveti imzalamak, gerekiyorsa işlem başlatmak"),
    ("İşyeri hekimi boşluğu", "Yazıyla bildirmek", "Mümkünse belge almak", "Hekim görevlendirmek"),
    ("İşe uygunluk kararı", "Kararı dosyalamak", "Kararı vermek (işyeri hekimi)", "Kararı uygulamak"),
]
HALLET = [
    ("Yazılı görevlendirme isteyin", "Görev tanımı, yetki ve yedeğiniz yazsın. Yazısı olmayan işin sorumluluğu da belirsiz kalır."),
    ("“Hallet” sözünü aynı gün yazıya çevirin", "Örnek: “Bugünkü görüşmemizde personel taramasının tamamlanması istendi. Bunun için şu üç karara ihtiyaç vardır: …” Tartışma açmadan kayıt oluşturur."),
    ("Sorun değil, imzaya hazır karar götürün", 'Tek sayfa, sayılar, en çok üç istek, son tarih. Metin hazır: <a href="#yazi-durum">örnek 9</a>.'),
    ("10 iş günü bekleyin, sonra ikinci yazıyı verin", f"Konuyu İSG kurulu gündemine yazdırın, kalite birimine bildirin. Tarama, kalite standartlarında çekirdek ölçüttür ({L('sks', 'HSÇ07')})."),
    ("Başhekimliğe kimin vekâlet ettiğini yazıyla sorun", f"Başhekim çalışan güvenliğinden müdürlüğe karşı sorumludur ({L('tasra', 'md.14')}). Vekil yoksa istek, müdürünüzün imzasıyla il sağlık müdürlüğüne gider."),
    ("Yazınız imzalanmıyorsa kendi adınıza müracaat edin", f"Memur, kurumuyla ilgili işler için sözle veya yazıyla müracaat edebilir; en yakın amirden başlanır, sıra atlanmaz ({L('657', 'md.21')})."),
    ("Taramayı durdurmayın", "Elinizdeki imkânla yapılabileni yapın. Yapılamayanı nedeni ve tarihiyle kaydedin. Sizi koruyan şey bu kayıttır."),
]
SOZ = [
    f"“Para cezası, muayenesi yapılmayan her çalışan için ayrı hesaplanıyor. Bugün eksik sayımız …” ({L('6331', 'md.26')})",
    "“Kalite değerlendirmesinde tarama listesi ve eksiklerin nasıl kapatıldığı sorulacak.”",
    "“Yazı hazır. Sizden yalnız imza ve personele mesai içinde bir saat izin istiyorum.”",
]
SORUN = [
    ("Üç hekim karışık bakıyor", "Tek form ve yukarıdaki iş bölümüyle çalışın.", "Bir hekim yazıyla koordinatör görevlendirilir, haftada sabit iki saat ayrılır.", "9"),
    ("Personel gitti, sonucu getirmedi", "Sevk yazısının alt yarısını doldurtup isteyin.", "Sonuç teslim tarihi çizelgeye yazılır; toplu günde sonuçlar kurumdan kuruma gelir.", "12"),
    ("Birim sorumlusu personeli göndermiyor", "Servise gidip kanı yerinde alın.", "Yıllık duyuruya “birim sorumlusu ayrılmayı sağlar” cümlesi girer; aynı madde iç yönergeye yazılır.", "1, 8"),
    ("“Zaten sağlıklıyım” diyor", "Hekim beş dakika görüşsün; bağışıklığını ve birimindeki riski anlatsın.", "Geçen yılın sonuçları adsız paylaşılır: kaç kişide aşı eksiği, kaç kişide şeker bulundu.", "4"),
    ("Aynı kişi her yıl eksik kalıyor", "Yılın ilk ayında, tek başına randevu verin.", "İkinci yılda doğrudan yazılı davetle başlanır.", "2"),
    ("Firma personelinin evrakı yok", "Eksik listesini firmaya yazın.", "Sözleşme ve hakediş dosyasında güncel sağlık raporu istenir; hukuk ve satın alma birimiyle görüşün.", "9"),
    ("Kayıtlar dağınık", "Tek çizelgeye geçin, eski dosyalardan yalnız son muayene tarihini alın.", "HBYS firmasına personel tarama ekranı olup olmadığı sorulur.", "13"),
    ("Birimde tek kişisiniz", "Haftada iki gün, günde 3-5 kişi alın; 230 kişi yıl bitmeden tamamlanır, eksiklere de zaman kalır.", "Görevlendirme yazısına yedek personel adı eklenir.", "9"),
]

# ------------------------------------------------------------------ yeni akışlar
AKIS = [
    ("eksik", "Eksik kalan muayenenin tamamlanması", "Kan tamam ama film, işitme testi veya branş muayenesi eksik", [
        ("bas", "Muayene yapıldı, bir bölümü eksik kaldı", "Hemşire", "Kod: K", None),
        ("is", "Eksik kalem, yapacak kişi ve son tarih çizelgeye yazılır", "Hemşire", '<a href="#yazi-cizelge">Yazı 13</a>', None),
        ("karar", "Hastanede yapılabilir mi?", "Hemşire, hekim", "Aynı hafta", ("Evet", "Kan, film, EKG ve görme eşeli hemen tamamlanır, dosya kapanır.", "Hayır")),
        ("karar", "Hekim uzman muayenesini gerekli görüyor mu?", "Muayene eden hekim", "EK-1 ve EK-2 formu", ("Hayır", "Hekim bulgusunu ve gerekçesini forma yazar, dosya kapanır.", "Evet")),
        ("is", "Eksikler branşa göre toplanır, sayı yönetime yazılır", "Hemşire", "Ayda bir", None),
        ("karar", "Uzman günü veya tarama aracı sağlandı mı?", "Yönetim", '<a href="#yazi-uzman">Yazı 11</a>', ("Evet", "Herkes aynı gün hastanede muayene edilir.", "Hayır")),
        ("is", "İl hastanesinden toplu gün alınır, araç ve görev izni ayarlanır", "Yönetim", '<a href="#yazi-sevk">Yazı 12</a>', None),
        ("karar", "30 gün içinde sonuç geldi mi?", "Hemşire", "Çizelge", ("Evet", "Hekim sonucu değerlendirir, dosya kapanır.", "Hayır")),
        ("karar", "Kişi kendi isteğiyle mi gitmedi?", "Hemşire", "Neden yazılır", ("Evet", '<a href="#akis-gelmeyen">Gelmeyen personel akışı</a> başlar.', "Hayır, randevu yok")),
        ("son", "Yönetime sayı ve tarihle bildirilir, yeni gün istenir", "Birim sorumlusu", '<a href="#yazi-durum">Yazı 9</a>', None),
    ]),
    ("yonetim", "Yönetimden karar çıkmadığında", "Sorun birimin yetkisini aşıyor: hekim, uzman, araç, izin", [
        ("bas", "Birimin çözemeyeceği bir eksik var", "Birim sorumlusu", "Sayıyla yazılır", None),
        ("is", "Tek sayfalık yazı verilir: sayı, risk, en çok üç istek, son tarih", "Birim sorumlusu", '<a href="#yazi-durum">Yazı 9</a>, evrak numarası', None),
        ("karar", "10 iş günü içinde yanıt geldi mi?", "Birim sorumlusu", "Süre öneridir", ("Evet", "Karar uygulanır, sonucu aylık rapora yazılır.", "Hayır")),
        ("is", "İkinci yazı verilir; konu İSG kurulu gündemine ve kalite birimine taşınır", "Birim, uzman, temsilci", "İlk kurul toplantısı", None),
        ("karar", "Kurul karar aldı mı?", "İSG kurulu", "Kurul tutanağı", ("Evet", "Karar bütün birimlere duyurulur ve uygulanır.", "Hayır")),
        ("is", "Başhekimlik görevini yürüten makama, yoksa il sağlık müdürlüğüne yazılır", "Müdür imzasıyla", '<a href="#yazi-hekim">Yazı 10</a>, <a href="#yazi-uzman">11</a>', None),
        ("karar", "Müdür yazıyı imzaladı mı?", "Müdür", "657 md.21", ("Hayır", "Kendi adınıza, en yakın amirinizden başlayarak müracaat yazısı verirsiniz.", "Evet")),
        ("son", "Yanıtlar dosyalanır; tarama eldeki imkânla sürer", "Birim sorumlusu", "Tarih ve sayı kaydı", None),
    ]),
]

# ------------------------------------------------------------------ yeni yazılar
IM = f'<p class="imza">{b("[Ad Soyad]")}<br>{b("[Unvan]")}</p>'


def _satir(*h):
    return "<tr>" + "".join(f"<td>{x}</td>" for x in h) + "</tr>"


YAZILAR = [
    ("durum", "9. Yönetime durum ve karar yazısı", "Birim sorumlusundan müdürlüğe veya başhekimliğe; tek sayfa", UST + SAYI % "Personel sağlık taramasında eksikler ve ihtiyaç duyulan kararlar" + f"""
<p class="orta">{b("[İLGİLİ MÜDÜRLÜK / BAŞHEKİMLİK] MAKAMINA")}</p>
<p>{b("[gg.aa.yyyy]")} itibarıyla {b("[230]")} personelden {b("[…]")} kişinin periyodik muayenesi tamamlanmıştır. {b("[…]")} kişinin muayenesi hiç yapılmamış, {b("[…]")} kişinin muayenesi kısmen eksiktir. Eksiklerin dağılımı: göz {b("[…]")}, cildiye {b("[…]")}, kulak-burun-boğaz ve işitme {b("[…]")}, diğer {b("[…]")}.</p>
<p>Hastanemizde görevli işyeri hekimi bulunmamaktadır. Muayeneler dahiliye, enfeksiyon ve aile hekimliği uzmanlarınca yapılmakta, ancak 6331 sayılı Kanun’un 15 inci maddesinde öngörülen işe uygunluk raporu düzenlenememektedir. Göz, cildiye ve kulak-burun-boğaz uzmanı bulunmadığından bu muayeneler il merkezine kalmakta, randevu ve ulaşım güçlüğü nedeniyle tamamlanamamaktadır.</p>
<p>Taramanın tamamlanabilmesi için aşağıdaki kararların {b("[gg.aa.yyyy]")} tarihine kadar alınmasına ihtiyaç vardır:</p>
<p>1. İşyeri hekimi görevlendirilmesi için il sağlık müdürlüğüne yazı yazılması,<br>2. Göz, cildiye ve kulak-burun-boğaz için uzman günü, tarama aracı veya il hastanesinde toplu gün istenmesi,<br>3. Personelin randevu saatinde mesai içinde birimden ayrılmasının sağlanması ve {b("[Dr. Ad Soyad]")}’ın taramada koordinatör hekim olarak görevlendirilmesi.</p>
<p>Yazı taslakları ektedir. 6331 sayılı Kanun’un 26 ncı maddesinde, sağlık gözetimi yapılmayan her çalışan için idari para cezası öngörüldüğünü bilgilerinize arz ederim.</p>
{IM}<p>Ek: İmzaya hazır yazı taslakları, birimlere göre eksik sayısı (ad içermez)</p>"""),
    ("hekim", "10. İşyeri hekimi görevlendirme talebi", "Hastaneden il sağlık müdürlüğüne", UST + SAYI % "İşyeri hekimi görevlendirilmesi" + f"""
<p class="orta">{b("[… İL SAĞLIK MÜDÜRLÜĞÜNE]")}<br>{b("[Kamu Hastaneleri Hizmetleri Başkanlığı]")}</p>
<p>Hastanemiz çok tehlikeli sınıfta yer almakta ve {b("[230]")} personelle hizmet vermektedir. İşyeri Hekimi ve Diğer Sağlık Personelinin Görev, Yetki, Sorumluluk ve Eğitimleri Hakkında Yönetmeliğin 12 nci maddesine göre ayda en az {b("[57 saat 30 dakika]")} işyeri hekimi hizmeti gerekmektedir. Hastanemizde işyeri hekimliği belgesine sahip hekim bulunmamaktadır.</p>
<p>6331 sayılı Kanun’un 8 inci maddesinin yedinci fıkrası uyarınca, ilimizde işyeri hekimliği belgesi bulunan bir hekimin, muvafakati alınarak hastanemizde görevlendirilmesi; bu mümkün değilse ilimizde yetkili çalışan sağlığı merkezinden (ÇASMER) hizmet sağlanıp sağlanamayacağının bildirilmesi hususunda gereğini arz ederim.</p>
<p class="imza">{b("[Ad Soyad]")}<br>{b("[Başhekim / Başhekim V.]")}</p>"""),
    ("uzman", "11. Uzman günü, tarama aracı veya toplu gün talebi", "Hastaneden il sağlık müdürlüğüne veya il hastanesine", UST + SAYI % "Personel taraması için uzman hekim ve tetkik desteği" + f"""
<p class="orta">{b("[… İL SAĞLIK MÜDÜRLÜĞÜNE / … HASTANESİ BAŞHEKİMLİĞİNE]")}</p>
<p>Hastanemizde göz hastalıkları, deri ve zührevi hastalıklar ile kulak-burun-boğaz hastalıkları uzmanı bulunmamaktadır. Personel sağlık taraması kapsamında hekim ön muayenesi yapılmış; {b("[…]")} kişinin göz, {b("[…]")} kişinin deri, {b("[…]")} kişinin kulak-burun-boğaz muayenesine ve {b("[…]")} kişinin işitme testine ihtiyaç duyulduğu belirlenmiştir.</p>
<p>Hastanemizin il merkezine uzaklığı {b("[… km]")} olup bireysel randevularla tarama tamamlanamamaktadır. Aşağıdaki seçeneklerden uygun görülenin sağlanmasını arz ederim:</p>
<p>1. İlgili uzman hekimlerin {b("[tarih aralığı]")} içinde birer gün hastanemizde görevlendirilmesi,<br>2. İzin belgeli gezici iş sağlığı aracıyla işitme, solunum ve göz ölçümlerinin hastanemizde yapılması,<br>3. {b("[…]")} Hastanesinde personelimize ayrılmış bir muayene günü verilmesi (ulaşım hastanemizce sağlanacaktır).</p>
<p class="imza">{b("[Ad Soyad]")}<br>{b("[Başhekim / Başhekim V.]")}</p>
<p>Ek: Branşlara göre kişi sayısı (ad ve tanı içermez)</p>"""),
    ("sevk", "12. Eksik muayene için sevk ve sonuç yazısı", "Üst yarı personelde gider, alt yarı doldurulup döner", UST + SAYI % "Personel taraması kapsamında muayene" + f"""
<p class="orta">{b("[… HASTANESİ BAŞHEKİMLİĞİNE]")}</p>
<p>Hastanemiz personeli {b("[Ad Soyad]")}, periyodik sağlık muayenesi kapsamında {b("[göz / deri / kulak-burun-boğaz muayenesi / işitme testi]")} için {b("[gg.aa.yyyy]")} tarihinde hastanenize yönlendirilmiştir. İlgili bu tarihte görevli sayılmıştır. Muayenesinin yapılarak aşağıdaki bölümün doldurulmasını rica ederim.</p>
<p class="imza">{b("[Ad Soyad]")}<br>{b("[Unvan]")}</p>
<p>- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -</p>
<p><b>SONUÇ</b> (kapalı zarfla Çalışan Sağlığı Birimi hekimine)</p>
<p>☐ Muayene yapıldı, tarih: {b("[gg.aa.yyyy]")}<br>☐ Yapılamadı, neden: {b("[randevu yok / hekim yok / kişi gelmedi]")}, verilen yeni tarih: {b("[gg.aa.yyyy]")}</p>
<p>Hekim değerlendirmesi: {b("[……]")}</p>
<p class="imza">{b("[Hekim adı, kaşe, imza]")}</p><!--not--><p class="kucuk">Görev izni ve yol giderinin nasıl karşılanacağını önceden insan kaynakları ve mali hizmetlerle netleştirin. Tarama masrafı çalışana yansıtılamaz (6331 md.15).</p>"""),
    ("cizelge", "13. Eksik takip çizelgesi", "Birimde kilitli tutulur; isimler uydurmadır, silip kendi listenizi yazın", """
<p class="orta"><b>PERSONEL SAĞLIK TARAMASI EKSİK TAKİP ÇİZELGESİ</b></p>
<div class="kaydir"><table class="cizelge"><tr><th>Ad soyad</th><th>Birim</th><th>Son muayene</th><th>Kod</th><th>Eksik kalem</th><th>Sonraki adım</th><th>Son tarih</th></tr>"""
     + _satir("Elif Örnek", "Acil servis", "12.01.2026", "N", "Tümü", "Nöbet çıkışı 08.00 randevusu", "15.01.2027")
     + _satir("Kemal Deneme", "Radyoloji", "20.04.2026", "K", "İlk göz dibi muayenesi", "Uzman günü listesinde", "30.04.2027")
     + _satir("Zeynep Misal", "Çamaşırhane", "05.03.2026", "D", "İşitme testi", "İl hastanesi toplu günü", "05.03.2027")
     + _satir("Hasan Numune", "Temizlik", "10.12.2025", "R", "Tümü", "Rapor bitişi 18.01, ilk hafta randevu", "25.01.2027")
     + _satir("Derya Taslak", "Yatan hasta servisi", "02.02.2026", "U", "Tümü", "Doğum izninde; işe başladığı gün", "Dönüş günü")
     + _satir("Murat Kurgu", "Teknik servis", "15.07.2025", "X", "Tümü", "Yazılı davet tebliğ edildi", "22.01.2027")
     + _satir("&nbsp;", "", "", "", "", "", "") * 6 + """</table></div>
<p>Kodlar: T tamam, K kısmen eksik, D dış hastanede, N nöbette, Y yıllık izinde, R raporlu, U uzun süre yok, G geçici görevde, X reddetti veya gelmedi, A ayrıldı.</p>"""),
]
