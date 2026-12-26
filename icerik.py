# -*- coding: utf-8 -*-
"""Çalışan Sağlığı Birimi Rehberi: bütün metinler burada. HTML'i derle.py üretir."""

GUNCEL = "26 Aralık 2026"

# ------------------------------------------------------------------ kaynaklar
MV = "https://www.mevzuat.gov.tr/MevzuatMetin/"
MY = "https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=%s&MevzuatTur=7&MevzuatTertip=5"
KAYNAK = {
    "6331": (MV + "1.5.6331.pdf", "6331 s. Kanun"),
    "657": (MV + "1.5.657.pdf", "657 s. Kanun"),
    "4857": (MV + "1.5.4857.pdf", "4857 s. Kanun"),
    "5510": (MV + "1.5.5510.pdf", "5510 s. Kanun"),
    "6698": (MV + "1.5.6698.pdf", "6698 s. Kanun (KVKK)"),
    "hekim": (MV + "yonetmelik/7.5.18615.pdf", "İşyeri Hekimi Yön."),
    "igu": (MV + "yonetmelik/7.5.16923.pdf", "İş Güvenliği Uzmanları Yön."),
    "hizmet": (MV + "yonetmelik/7.5.16924.pdf", "İSG Hizmetleri Yön."),
    "kurul": (MY % "17031", "İSG Kurulları Yön."),
    "risk": (MY % "16925", "Risk Değerlendirmesi Yön."),
    "acil": (MY % "18493", "Acil Durumlar Yön."),
    "biyolojik": (MY % "18485", "Biyolojik Etkenler Yön."),
    "gebe": (MY % "18728", "Gebe ve Emziren Çalışan Yön."),
    "egitim": ("https://www.resmigazete.gov.tr/eskiler/2026/04/20260402-2.htm", "İSG Eğitim Yön. (2026)"),
    "hcg": ("https://www.resmigazete.gov.tr/eskiler/2011/04/20110406-3.htm", "Hasta ve Çalışan Güvenliği Yön."),
    "genelge": ("https://www.memurlar.net/haber/230236/", "Genelge 2012/23"),
    "sks": ("https://dosyahastane.saglik.gov.tr/Eklenti/234664/0/sks-hastane-surum-61-setipdf.pdf", "SKS Hastane 6.1"),
    "enf": ("https://www.alomaliye.com/2025/12/18/yatakli-tedavi-kurumlari-enfeksiyon-kontrol-yonetmeligi/", "Enfeksiyon Kontrol Yön. (2025)"),
    "radyasyon": ("https://www.alomaliye.com/2023/04/13/iyonlastirici-radyasyon-ve-radyonuklit-saglik-hizmetleri-karar-sayisi-7077/", "Radyasyonla Sağlık Hizmetleri Yön."),
    "radyasyonek": (MV + "21.5.7077.pdf", "Radyasyon Yön."),
    "tetkik": ("https://www.resmigazete.gov.tr/eskiler/2022/01/20220120-2.htm", "Çalışanlara Tıbbi Tetkik Yön. (2022)"),
    "gurultu": (MY % "18647", "Gürültü Yön."),
    "atama": (MY % "17232", "Atama ve Yer Değiştirme Yön."),
    "tasra": ("https://dosyamerkez.saglik.gov.tr/Eklenti/39679/0/saglik-bakanligi-tasra-teskilati-kadro-standartlari-ile-calisma-usul-ve-esaslarina-dair-yonergepdf.pdf", "Taşra Teşkilatı Yönergesi"),
    "gozetim": ("https://www.csgb.gov.tr/Media/13nj2iya/i%C5%9F-yerlerinde-sa%C4%9Fl%C4%B1k-g%C3%B6zetimi-3-c-alisanlarin-saglik-muayenesi-ve-tetkikleri.pdf", "ÇSGB muayene ve tetkik rehberi"),
    "gaz": ("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7174577/", "derleme makale"),
    "disiplin": (MV + "21.5.3935.pdf", "Devlet Memurları Disiplin Yön."),
    "amir": ("https://www.resmigazete.gov.tr/eskiler/2026/03/20260331-2.htm", "Sağlık Bakanlığı Disiplin Amirleri Yön. (2026)"),
    "sss": ("https://csgb.gov.tr/sikca-sorulan-sorular/is-sagligi-ve-guvenligi-genel-mudurlugu/", "ÇSGB soru-cevap sayfası"),
    "isgrehber": ("https://www.csgb.gov.tr/Media/krfpkiy3/kamu-hastanelerinde-isg-rehberi.pdf", "ÇSGB Kamu Hastanelerinde İSG Rehberi"),
    "asi": ("https://hsgm.saglik.gov.tr/tr/saglik-calisanlari-asilama.html", "HSGM sağlık çalışanı aşıları"),
    "hash": ("https://hsgm.saglik.gov.tr/depo/Yayinlarimiz/Rehberler/HASH_Enfeksiyon_Hastaliklarndan_Korunma_Rehberi.pdf", "HSGM Enfeksiyondan Korunma Rehberi"),
    "aym": ("https://www.alomaliye.com/2025/12/09/anayasa-mahkemesinin-e-2024-54-k-2025-163-sayili-karari/", "AYM E.2024/54, K.2025/163"),
    "tehlike": ("https://www.resmigazete.gov.tr/eskiler/2026/04/20260401-2.htm", "Tehlike Sınıfları Tebliği değişikliği (1.4.2026)"),
    "tehlikeh": ("https://www.birgun.net/haber/hastanelerin-tehlike-sinifini-dusurmeye-yonelik-duzenleme-reddedildi-693573", "Komisyon kararı haberi (Şubat 2026)"),
    "viransehir": ("https://viransehirdh.saglik.gov.tr/TR-1458119/2026-yili-saglik-taramasi-takvimi.html", "Viranşehir DH 2026 takvimi"),
    "ktu": ("https://ktu.edu.tr/dosyalar/farabikalite_S5BYd.pdf", "KTÜ Farabi tarama planı"),
    "ktuh": ("https://ktu.edu.tr/dosyalar/farabikalite_Pt9pp.pdf", "KTÜ Farabi işyeri hemşiresi görev tanımı"),
    "emirdag": ("https://emirdagdh.saglik.gov.tr/TR-848139/is-sagligi-ve-guvenligi-hastane-ic-yonergesi.html", "Emirdağ DH iç yönergesi"),
    "erciyes": ("https://hastaneler.erciyes.edu.tr/Files/instruction/34fa2ace-15ec-4b4b-bcf5-07a0a45fbfb6.pdf", "Erciyes Ü. Hastaneleri İSG yönergesi"),
    "klimik": ("https://www.klimik.org.tr/wp-content/uploads/2018/10/Sa%C4%9Fl%C4%B1k-%C3%A7al%C4%B1%C5%9Fanlar%C4%B1n%C4%B1n-taranmas%C4%B1.pdf", "KLİMİK sunumu (2018)"),
    "yaralanma": ("https://dosyahastane.saglik.gov.tr/Eklenti/80538/0/entl08--kesici-delici-alet-yaralanmalari-ve-kan-yolu-ile-bulasan-enfeksiyonlardan-korunma-talimatipdf.pdf", "Bakanlık hastanesi yaralanma talimatı"),
    "makale": ("https://doi.org/10.33717/deuhfd.1528638", "“İşverenin Sağlık Gözetim Borcu” (DEÜ Hukuk Fak. Dergisi)"),
}


def L(k, ek=""):
    url, ad = KAYNAK[k]
    return f'<a href="{url}" target="_blank" rel="noopener">{ad}{" " + ek if ek else ""}</a>'


# etiketler: dayanağın ne kadar bağlayıcı olduğunu gösterir
Y, S, R, O = "yasal", "sks", "rehber", "oneri"
ETIKET = {Y: "Yasal", S: "Kalite standardı", R: "Resmî rehber", O: "Öneri"}

# ------------------------------------------------------------------ özet
OZET = [
    ("Birim ne yapar?",
     "Çalışanı işe girerken ve yılda en az bir kez muayene eder, aşılarını tamamlar, iğne batması ve bulaşıcı hastalık temasını izler, "
     "işle ilgili hastalıkları yakalar, kayıtları gizli tutar. Teşhis koyup tedavi eden bir poliklinik değildir; koruma ve izlem birimidir."),
    ("Ne sıklıkta?",
     f"Hastaneler çok tehlikeli sınıftadır, bu yüzden muayene <b>en geç yılda bir</b> tekrarlanır ({L('hekim', 'md.9')}). Gebe ve genç çalışanda bu süre altı aydır. "
     "Hangi tetkikin yapılacağını kanun saymaz; risk değerlendirmesine bakarak işyeri hekimi belirler."),
    ("Tetkik yaptırmayan zorlanabilir mi?",
     f"Hayır. Kan alma ve muayene rızaya bağlıdır. Çalışma Bakanlığı aynı yanıtta, periyodik muayenesi yapılmayan çalışanın işe devam etmesinin mümkün olmadığını da yazıyor ({L('sss', 'soru 19')}). "
     "Yani kişi reddedebilir, ama hastane de onu muayenesiz çalıştırmayı sürdüremez."),
    ("O hâlde ne yapılır?",
     'Sıra şudur: randevu, ikinci randevu, imza karşılığı yazılı davet, hekim görüşmesi, red beyanı veya tutanak, hekimin yazılı görüşü, disiplin amirine bildirim. '
     'Disiplinin konusu testi reddetmek değil, yazılı davete mazeretsiz uymamaktır. <a href="#uymayan">Ayrıntılı yol</a>'),
    ("İşyeri hekimi, uzman veya başhekim yoksa?",
     'Taramayı durdurmayın. Mevcut hekimler muayene edip tetkik isteyebilir; yalnız “çalışmaya elverişlidir” raporunu işyeri hekimi imzalar. '
     'Göz, cildiye ve KBB için herkesi sevk etmek gerekmez, yalnız bulgusu olan gider. <a href="#sahada">Çözüm yolları</a>, <a href="#eksikler">eksiklerin takibi</a>, <a href="#tarama">birim birim tetkikler</a>'),
    ("Yapılmazsa sorumluluk kimde?",
     f"Önce işverende. Muayenesi yapılmayan <b>her çalışan için</b> ayrı idari para cezası öngörülür ({L('6331', 'md.26')}). Bu yüzden her davet ve her red yazılı olmalıdır."),
]

# ------------------------------------------------------------------ birim
YAPILAR = [
    ("Çalışan sağlığı birimi<br><small>(işyeri sağlık ve güvenlik birimi)</small>",
     "İşyeri hekimi, hemşire veya diğer sağlık personeli, iş güvenliği uzmanı",
     "Muayene, tarama, aşı, izlem, kayıt, risk değerlendirmesine katılım",
     f"{L('6331', 'md.6-8, 15')}; {L('hizmet')}"),
    ("Çalışan Hakları ve Güvenliği Birimi",
     "Bir başhekim yardımcısı doğrudan izler; tercihen sosyal hizmet uzmanı, psikolog veya halkla ilişkiler personeli",
     "Çalışanın şikâyet ve talebi, şiddet olayları, Beyaz Kod izlemi, aylık rapor",
     L("genelge")),
    ("Enfeksiyon kontrol komitesi ve ekibi",
     "Enfeksiyon uzmanı veya sorumlu hekim, enfeksiyon kontrol hemşiresi, yönetim",
     "Mesleki enfeksiyona karşı bağışıklama ve ilaçla koruma, yaralanma izlemi, el hijyeni",
     L("enf", "md.6, 9, 13")),
    ("Çalışan sağlığı ve güvenliği komitesi",
     "Yönetim, hekim, hemşire, güvenlik uzmanı ve çalışan temsilcileri",
     "Yıllık tarama programını hazırlar, sonuçları izler, iyileştirme başlatır",
     f"{L('hcg', 'md.7-8')}; {L('sks', 'HSÇ')}"),
    ("İSG kurulu",
     "50 ve üzeri çalışanda zorunlu; işveren vekili, uzman, hekim, insan kaynakları, temsilci",
     "Ayda en az bir toplanır, bağlayıcı karar alır, iç yönerge taslağını hazırlar",
     f"{L('6331', 'md.22')}; {L('kurul')}"),
]

# ------------------------------------------------------------------ görevler
GOREVLER = [
    ("İşyeri hekimi", "Karar veren ve imzalayan kişi", [
        "Muayene ve tetkik öncesi çalışanı bilgilendirir, <b>rızasını alır</b>.",
        "İşe giriş, periyodik ve işe dönüş muayenelerini yapar; EK-2 muayene formunu düzenler.",
        "“Çalışır”, “şartlı çalışır” veya “bu işe uygun değil” kanaatini yazar.",
        "Hangi birime hangi tetkikin ne sıklıkta yapılacağını risk değerlendirmesine göre belirler.",
        "Gebe, genç, engelli ve kronik hastalığı olan çalışanı ayrıca izler.",
        "Meslek hastalığı ön tanısı koyduğunu yetkili hastaneye sevk eder.",
        "Eksikleri işverene yazıyla ve onaylı deftere yazarak bildirir.",
        "Yıllık çalışma planını ve yıllık değerlendirme raporunu (EK-3) hazırlar.",
    ], L("hekim", "md.9, 11")),
    ("Çalışan sağlığı hemşiresi", "Diğer sağlık personeli; işi yürüten kişi", [
        "Randevu ve çağrı listesini tutar; her kişinin sonraki muayene tarihini izler.",
        "Öyküyü forma yazar, muayenede hekime yardım eder.",
        "Aşı kartlarını izler, eksik dozları çağırır.",
        "İğne batması ve temas olaylarının kontrol tarihlerini takip eder.",
        "Özel takip gereken çalışanların muayenelerini yaptırır.",
        "İlk yardım düzenini ve sağlık eğitimlerini yürütür, hijyen denetimine katılır.",
        "Dosyaları kilitli ve yetkili erişimle saklar.",
    ], f"{L('hekim', 'md.16')}; örnek görev tanımı: {L('ktuh')}"),
    ("İş güvenliği uzmanı", "Ortamı değerlendiren kişi", [
        "Risk değerlendirmesini ve acil durum planını yürütür.",
        "İş kazası ve ramak kala olaylarını inceler, önlem önerir.",
        "Koruyucu donanım seçimi ve kullanımını izler.",
        "Hekimle birlikte eğitim planını ve onaylı defteri yürütür.",
    ], L("igu")),
    ("Başhekimlik ve müdürlükler", "İşveren vekili; son sorumluluk onda", [
        "Birime yer, süre, personel ve kilitli arşiv sağlar.",
        "Tarama planını onaylar, birim amirlerine duyurur.",
        "Personelin muayeneye mesai içinde gelebilmesini sağlar.",
        "Gelmeyenler için yazılı daveti imzalar, gerekiyorsa disiplin sürecini başlatır.",
        "Muayene ve tetkik maliyetini üstlenir; çalışana yansıtamaz.",
    ], L("6331", "md.4, 15")),
]

# ------------------------------------------------------------------ ne zaman ne yapılır
NEZAMAN = [
    ("Olay olduğunda", [
        ("İşe başlama veya birim değişikliği", "Muayene ve uygunluk raporu, işe başlamadan <b>önce</b>.", Y, L("6331", "md.15")),
        ("İşe yeni başlayan", "En az 2 saat yüz yüze işe başlama eğitimi; temel eğitim en geç 3 ay içinde.", Y, L("egitim")),
        ("İğne batması, kan veya vücut sıvısı sıçraması", "Çalışan <b>derhal</b> bildirir. Birim risk değerlendirmesi, test ve izlem başlatır.", Y, L("biyolojik", "md.12")),
        ("İş kazası", "SGK’ya kazadan sonraki <b>3 iş günü</b> içinde bildirim. SGK’da 4/a’lı olan çalışanda (işçi, birçok sözleşmeli) kolluğa da derhal.", Y, f"{L('6331', 'md.14')}; {L('5510', 'md.13')}"),
        ("Meslek hastalığı", "Ön tanıda yetkili hastaneye sevk; öğrenildikten sonraki 3 iş günü içinde SGK bildirimi.", Y, f"{L('6331', 'md.14')}; {L('5510', 'md.14')}"),
        ("Kaza, meslek hastalığı veya tekrarlayan rapor sonrası dönüş", "Çalışan isterse işe dönüş muayenesi. Kaza ve meslek hastalığında dönüşten önce ek eğitim.", Y, f"{L('6331', 'md.15')}; {L('egitim')}"),
        ("6 aydan uzun ayrılık", "Bilgi yenileme eğitimi zorunlu. Sağlık kontrolü birçok hastanenin uygulaması.", Y, f"{L('egitim')}; {L('ktu')}"),
        ("Gebelik bildirimi", "Risk değerlendirmesi yenilenir, gerekirse iş veya yer değişir, günlük çalışma 7,5 saati geçmez. Gebe, gece çalışmaya zorlanamaz.", Y, L("gebe")),
        ("Gebe veya doğum yapmış memur", "Gebeliğin 24. haftasından itibaren (raporla daha önce) ve doğumdan sonra 2 yıl gece nöbeti verilmez.", Y, L("657", "md.101")),
        ("Verem hastasıyla korunmasız temas", "Temaslı taraması 1 hafta içinde; testi negatif olan 3., 6. ve 12. ayda yeniden muayene edilir.", R, L("hash")),
        ("Çalışanın ayrılması", "Sağlık dosyası en az 15 yıl saklanır. Yeni işveren isterse onaylı örneği 1 ay içinde gönderilir.", Y, f"{L('hizmet', 'md.7')}; {L('sss', 'soru 21')}"),
    ]),
    ("Her ay", [
        ("İSG kurulu", "Ayda en az bir toplantı. Gündem en az 48 saat önce üyelere gider.", Y, L("kurul")),
        ("Hekim, hemşire ve uzman süreleri", "Çalışan başına ayda en az 15 dk hekim, 15 dk sağlık personeli (250+ çalışanda 20 dk), 40 dk uzman.", Y, f"{L('hekim', 'md.12, 19')}; {L('igu', 'md.12')}"),
        ("Çalışan hakları birimi raporu", "Başvurular ve yapılan işler başhekimliğe raporlanır.", R, L("genelge")),
        ("Personel hareket listesi", "İnsan kaynaklarından işe başlayan, ayrılan, birim değiştiren ve gebe çalışan listesi alınır.", O, "Uygulama önerisi"),
        ("Süresi yaklaşan muayeneler", "Son muayenesi 11 ayı geçenler çağrılır.", O, "Uygulama önerisi"),
    ]),
    ("Üç ve altı ayda bir", [
        ("Komite değerlendirmesi (3 ay)", "Taranan, gelmeyen, aşısı eksik kişi sayısı ve yaralanmalar komiteye sunulur. Ad verilmez.", O, "Uygulama önerisi"),
        ("Gebe ve genç çalışan muayenesi (6 ay)", "Periyodik muayene en geç altı ayda bir.", Y, L("hekim", "md.9")),
        ("Riskli birim ara kontrolü (6 ay)", "Ameliyathane, tıbbi atık, radyoloji ve laboratuvarda bazı hastaneler taramayı altı ayda bir yapıyor.", O, f"{L('viransehir')}; {L('ktu')}"),
    ]),
    ("Her yıl", [
        ("Periyodik muayene", "Her çalışan için, <b>kendi son muayenesinden</b> itibaren en geç 1 yıl.", Y, L("hekim", "md.9")),
        ("Radyasyonla çalışanların kontrolü", "İşe başlamadan önce ve her yıl EK-1 formuyla: hemogram, el ve cilt bulgusu, lenf bezi muayenesi. Göz uzmanı yalnız ilk göz dibi muayenesi yoksa veya yeni bulanık görme varsa. Dozimetre zorunlu, haftalık çalışma 35 saat.", Y, L("radyasyonek", "md.7, EK-1")),
        ("Gürültülü yerde çalışanlar", "85 dB(A) aşılıyorsa işitme testi; aralığını hekim belirler.", Y, L("gurultu", "md.13")),
        ("Yıllık çalışma planı ve değerlendirme raporu", "Hekim ve uzman hazırlar, işveren onaylar. İncelenen maddelerde kesin gün yazmıyor; plan için ocak, rapor için yıl sonu uygundur.", Y, L("hekim", "md.9")),
        ("Tarama programı ve hedefler", "Komite programı bölüm risklerine göre hazırlar, yılda en az bir kez sonucu değerlendirir.", S, L("sks", "HSÇ05, HSÇ07")),
        ("İSG yenileme eğitimi", "Çok tehlikeli sınıfta yılda bir, en az 8 ders saati.", Y, L("egitim")),
        ("Tatbikat", "En geç yılda bir; tatbikat formu doldurulur.", Y, L("acil", "md.13")),
        ("Grip aşısı", "Bütün sağlık çalışanlarına her yıl 1 doz önerilir.", R, L("asi")),
        ("Verem taraması", "İşe girişte ve yılda bir: belirti sorgulaması, deri testi ve akciğer filmi. Kapsamı hekim kişiye göre belirler.", R, L("hash")),
    ]),
    ("Daha uzun aralıklar", [
        ("Risk değerlendirmesi (2 yıl)", "En geç iki yılda bir; kaza, meslek hastalığı veya tarama sonucu gerektirirse hemen.", Y, L("risk", "md.12")),
        ("Acil durum planı (2 yıl)", "En geç iki yılda bir yenilenir.", Y, L("acil", "md.14")),
        ("Tetanoz-difteri aşısı (10 yıl)", "On yılda bir hatırlatma dozu.", R, L("asi")),
        ("Maruz kalan çalışan listesi", "Biyolojik etkene maruz kalanların listesi 15 yıl, uzun kuluçkalı ve kalıcı enfeksiyonlarda 40 yıl saklanır.", Y, L("biyolojik", "md.13")),
    ]),
]

# ------------------------------------------------------------------ 2027 takvimi
AYLAR = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
# satır: ad, {ay no: işaret}; 1 = ana tarama, 2 = ara kontrol, T = telafi, * = iş
IZGARA = [
    ("Tarama grupları", [
        ("Acil servis", {1: "1"}),
        ("Klinik ve yoğun bakım hemşireleri", {2: "1"}),
        ("Ameliyathane, sterilizasyon, tıbbi atık", {3: "1", 9: "2"}),
        ("Radyoloji, laboratuvar", {4: "1", 10: "2"}),
        ("Ebeler, doğumhane", {5: "1"}),
        ("Hekimler, diş hekimleri", {6: "1"}),
        ("Mutfak, teknik servis", {7: "1"}),
        ("Teknikerler, eczane, diyetisyen, psikolog, FTR", {8: "1"}),
        ("İdari personel, güvenlik, şoför", {11: "1"}),
        ("Temizlik personeli", {12: "1"}),
        ("Kaçıranlar için telafi", {6: "T", 12: "T"}),
    ]),
    ("Kurum işleri", [
        ("İSG kurulu toplantısı", {i: "*" for i in range(1, 13)}),
        ("Komite değerlendirmesi", {3: "*", 6: "*", 9: "*", 12: "*"}),
        ("Yıllık plan ve rapor", {1: "*", 12: "*"}),
        ("Yenileme eğitimi (8 ders saati)", {2: "*", 4: "*", 9: "*", 11: "*"}),
        ("Acil durum tatbikatı", {5: "*"}),
        ("Grip aşısı", {10: "*", 11: "*"}),
        ("Uzman günü veya tarama aracı", {4: "*", 10: "*"}),
    ]),
]
# (ay, tarama tarihleri [(başlangıç, bitiş)], kim, masa işi, dikkat)
AYLIK = [
    ("Ocak", [("2027-01-11", "2027-01-29")], "Acil servis", "2026 değerlendirme raporu, 2027 çalışma ve tarama planının onayı, bütün birimlere duyuru", "1 Ocak tatil"),
    ("Şubat", [("2027-02-01", "2027-02-26")], "Klinik ve yoğun bakım hemşireleri", "Yenileme eğitimi 1. grup; aşı eksik listesi", "Ramazan 8 Şubat’ta başlıyor; randevuyu sabah erken saate koyun"),
    ("Mart", [("2027-03-15", "2027-03-31")], "Ameliyathane, sterilizasyon, tıbbi atık", "1. komite değerlendirmesi", "Ramazan Bayramı 9-11 Mart, arife 8 Mart"),
    ("Nisan", [("2027-04-05", "2027-04-30")], "Radyoloji ve laboratuvar; radyasyon çalışanlarının EK-1 formu", "Uzman günü veya tarama aracı: göz, cilt, işitme. Dozimetre sonuçları dosyaya; eğitim 2. grup", "23 Nisan tatil"),
    ("Mayıs", [("2027-05-03", "2027-05-14"), ("2027-05-24", "2027-05-31")], "Ebeler, doğumhane", "Acil durum tatbikatı", "Kurban Bayramı 16-19 Mayıs, arife 15 Mayıs"),
    ("Haziran", [("2027-06-01", "2027-06-25")], "Hekimler, diş hekimleri", "2. komite değerlendirmesi; 28-30 Haziran ilk yarı telafisi", "Hekimlere poliklinik öncesi saat verin"),
    ("Temmuz", [("2027-07-01", "2027-07-23")], "Mutfak, teknik servis", "Mutfakta hijyen eğitimi belgelerinin kontrolü", "15 Temmuz tatil; izin dönemi"),
    ("Ağustos", [("2027-08-02", "2027-08-27")], "Teknikerler, eczane, diyetisyen, psikolog, FTR", "Aşı eksiklerinin kapatılması", "30 Ağustos tatil; izin dönemi"),
    ("Eylül", [("2027-09-01", "2027-09-24")], "Ameliyathane, sterilizasyon, tıbbi atık: ara kontrol", "3. komite değerlendirmesi; eğitim 3. grup", "Yeni atanan ve nakil gelenlerin girişleri"),
    ("Ekim", [("2027-10-04", "2027-10-22")], "Radyoloji, laboratuvar: ara kontrol", "Grip aşısı kampanyası; ikinci uzman günü, yıl içinde kalan branş eksikleri", "28 Ekim öğleden sonra ve 29 Ekim tatil"),
    ("Kasım", [("2027-11-01", "2027-11-26")], "İdari personel, güvenlik, şoför", "Eğitim 4. grup; 2028 tarama planı taslağı", "Güvenlik ve şoförde vardiya çıkış saatini kullanın"),
    ("Aralık", [("2027-12-01", "2027-12-17")], "Temizlik personeli", "20-31 Aralık son telafi; yıl sonu raporu; 4. komite değerlendirmesi", "Yıl bitmeden hiç gelmeyenlerin yazılı süreci tamamlanır"),
]
HAFTA = [
    ("Pazartesi", "Haftanın randevu listesini birim sorumlularına gönder. Geçen hafta gelmeyenleri ara, ikinci randevu ver."),
    ("Salı", "08.00-10.00 kan alma ve muayene. Gece vardiyasından çıkan personel bu saatte beklemeden alınır."),
    ("Çarşamba", "İşe giriş, işe dönüş ve gebe muayeneleri. Aşı uygulama saati."),
    ("Perşembe", "08.00-10.00 kan alma ve muayene. Öğleden sonra hekim sonuçları değerlendirir."),
    ("Cuma", "Sonuçları kişilere bildir, kontrol tarihlerini yaz, dosyaları kapat. Yaralanma izlemlerini gözden geçir."),
]

# ------------------------------------------------------------------ iş akışları
# adım: (tür, metin, kim, süre/kayıt, yan) ; yan: (yan etiketi, yan metni, ana yol etiketi)
AKIS = [
    ("giris", "İşe giriş ve birim değişikliği", "Yeni atama, nakil, sözleşme veya riskli birime geçiş", [
        ("bas", "Personel göreve başlayacak veya birim değiştirecek", "İnsan kaynakları", "Başlamadan önce", None),
        ("is", "Çalışacağı birim ve riskleri yazılıp çalışan sağlığı birimine yönlendirilir", "İnsan kaynakları", "Yönlendirme formu", None),
        ("is", "Yapılacak muayene ve tetkikler anlatılır, rızası alınır", "İşyeri hekimi", "Yazılı rıza", None),
        ("is", "Öykü, muayene, birime göre tetkik ve aşı durumu", "Hekim, hemşire", "EK-2 muayene formu", None),
        ("karar", "Bu işe uygun mu?", "İşyeri hekimi", "6331 md.15", ("Hayır / şartlı", "Kısıt yazılır, uygun birim önerilir. İtiraz edilirse hakem hastanenin kararı kesindir.", "Evet")),
        ("is", "Birim amirine yalnız “çalışır” veya “şartlı çalışır” bilgisi verilir", "Hekim", "Tanı ve sonuç yazılmaz", None),
        ("is", "İşe başlama eğitimi verilir, eksik aşılar başlatılır", "Uzman, hemşire", "En az 2 saat eğitim", None),
        ("son", "Sağlık dosyası açılır, sonraki muayene tarihi yazılır", "Hemşire", "En geç 12 ay sonrası", None),
    ]),
    ("periyodik", "Periyodik sağlık taraması", "Her çalışan için yılda en az bir kez", [
        ("bas", "Yıllık tarama planı hazırlanır ve onaylanır", "Hekim, komite, başhekim", "Aralık-ocak", None),
        ("is", "Birim listesi çıkarılır, herkesin son muayene tarihi kontrol edilir", "Hemşire", "12 ayı dolacaklar öne alınır", None),
        ("is", "Birime duyuru yapılır, kişiye vardiyasına uygun randevu verilir", "Hemşire, birim sorumlusu", "En az 10 gün önce (öneri)", None),
        ("karar", "Randevuya geldi mi?", "Hemşire", "Günlük liste", ("Hayır", 'İkinci randevu verilir. Yine gelmezse <a href="#akis-gelmeyen">gelmeyen personel akışı</a> başlar.', "Evet")),
        ("karar", "Bilgilendirildikten sonra rıza verdi mi?", "İşyeri hekimi", "Rıza kaydı", ("Hayır", 'Red beyanı alınır, <a href="#akis-gelmeyen">gelmeyen personel akışına</a> geçilir.', "Evet")),
        ("is", "Muayene ve tetkikler yapılır, aşı eksikleri tamamlanır", "Hekim, hemşire", "EK-2 formu", None),
        ("karar", "Sonuçlar olağan mı?", "İşyeri hekimi", "Kritik değer aynı gün", ("Hayır", '<a href="#akis-sonuc">Sonuç değerlendirme akışı</a> başlar.', "Evet")),
        ("is", "Sonuç kişinin kendisine bildirilir", "Hekim, hemşire", "Kapalı zarf, yüz yüze veya e-Nabız", None),
        ("son", "Sonraki muayene tarihi yazılır, aylık sayılar rapora girer", "Hemşire", "Raporda ad yer almaz", None),
    ]),
    ("sonuc", "Olağan dışı sonuç çıktığında", "Tarama veya muayenede bir sapma bulunduğunda", [
        ("bas", "Tetkik veya muayenede sapma görüldü", "Laboratuvar, hekim", "Aynı gün hekime", None),
        ("karar", "Acil veya kritik mi?", "İşyeri hekimi", "Aynı gün", ("Evet", "Kişiye hemen ulaşılır, ilgili uzmana veya acile yönlendirilir.", "Hayır")),
        ("is", "Kişi çağrılır, sonuç yalnız kendisine anlatılır", "İşyeri hekimi", "Gizli görüşme", None),
        ("is", "Tekrar tetkik veya uzman sevki planlanır", "Hekim", "Kontrol tarihi dosyaya", None),
        ("karar", "İşle ilgili olabilir mi?", "İşyeri hekimi", "6331 md.14", ("Evet", "Meslek hastalığı ön tanısıyla yetkili hastaneye sevk edilir. Aynı ortamda çalışanların muayenesi yenilenir.", "Hayır")),
        ("karar", "Çalışma koşulu değişmeli mi?", "İşyeri hekimi", "Onaylı defter", ("Evet", "Öneri başhekimliğe yazılır: görev, vardiya veya yer değişikliği. Tanı yazılmaz.", "Hayır")),
        ("son", "Kontrol tamamlanana kadar izlenir, sonuç dosyaya işlenir", "Hemşire", "Dosya kapanış notu", None),
    ]),
    ("yaralanma", "İğne batması ve kan sıçraması", "Kesici-delici yaralanma, göz veya mukozaya sıçrama", [
        ("bas", "Yaralanma veya sıçrama oldu", "Yaralanan", "Hemen", None),
        ("is", "Yara sıkılmadan su ve sabunla yıkanır; göz ve mukoza bol suyla yıkanır", "Yaralanan", "İlk dakikalar", None),
        ("is", "Birim sorumlusuna haber verilir, acil servise başvurulur", "Yaralanan, birim sorumlusu", "Aynı vardiya; olay formu", None),
        ("karar", "Kaynak hasta biliniyor mu?", "Acil hekimi", "HBsAg, Anti-HCV, Anti-HIV", ("Hayır", "Olayın yeri ve türüne göre risk değerlendirilir, enfeksiyon uzmanına danışılır.", "Evet")),
        ("is", "Kaynağın ve personelin başlangıç testleri istenir, Anti-HBs düzeyine bakılır", "Hekim", "Kaynak hastanın rızasıyla", None),
        ("karar", "HIV için koruyucu ilaç gerekiyor mu?", "Enfeksiyon uzmanı", "En geç 72 saat", ("Evet", "Sonuç beklenmeden, ilk saatlerde başlanır.", "Hayır")),
        ("karar", "Hepatit B’ye bağışık mı? (Anti-HBs 10 ve üzeri)", "Enfeksiyon uzmanı", "Aşı kartı", ("Hayır", "Aşı ve gerekirse immünglobulin (HBIG) uygulanır.", "Evet")),
        ("is", "İş kazası bildirimi yapılır", "İnsan kaynakları, uzman", "3 iş günü içinde SGK", None),
        ("is", "Kontrol testleri izlenir", "Hemşire", "HIV: 4-6. ve 12. hafta. Hepatit B ve C: uzmanın belirlediği tarihler", None),
        ("son", "Nedeni incelenir, risk değerlendirmesi ve önlemler güncellenir", "Uzman, komite", "Düzeltici faaliyet", None),
    ]),
    ("kaza", "İş kazası ve meslek hastalığı bildirimi", "Şiddet olayı, düşme, yaralanma ve işten kaynaklanan hastalık dahil", [
        ("bas", "Olay oldu veya meslek hastalığı öğrenildi", "Çalışan, birim sorumlusu", "Derhal", None),
        ("is", "İlk yardım ve tedavi yapılır, olay yeri güvene alınır", "Birim, acil servis", "Hemen", None),
        ("is", "Olay formu ve tanık ifadeleri hazırlanır", "Birim amiri, uzman", "Aynı gün", None),
        ("karar", "Kişi hastanenin kendi personeli mi?", "İnsan kaynakları", "Statü kontrolü", ("Hayır", "Bildirimi kendi işvereni (yüklenici firma) yapar. Hastane yazıyla haber verir, bir örneğini dosyalar.", "Evet")),
        ("is", "SGK’ya elektronik bildirim yapılır", "İnsan kaynakları", "3 iş günü. 4/a’lı çalışanda kolluğa da derhal", None),
        ("is", "Olayın nedeni incelenir, risk değerlendirmesi yenilenir", "Uzman, hekim", "Risk Değ. Yön. md.12", None),
        ("is", "Dönüşte ek eğitim, çalışan isterse işe dönüş muayenesi", "Uzman, hekim", "İşe dönmeden önce", None),
        ("son", "Olay İSG kurulunda görüşülür, önlem ve sorumlusu yazılır", "Kurul", "İlk aylık toplantı", None),
    ]),
    ("gelmeyen", "Muayeneye gelmeyen veya tetkik yaptırmayan personel", "Hatırlatmadan disiplin kararına kadar bütün basamaklar", [
        ("bas", "Personel randevusuna gelmedi", "Hemşire", "Liste kaydı", None),
        ("is", "Nedeni sorulur, vardiyasına uygun ikinci randevu verilir", "Hemşire", "3 iş günü içinde (öneri)", None),
        ("karar", "İkinci randevuya geldi mi?", "Hemşire", "Liste kaydı", ("Evet", 'Süreç kapanır, <a href="#akis-periyodik">taramaya</a> devam edilir.', "Hayır")),
        ("is", "İmza karşılığı yazılı davet: dayanak, gün, saat, mesai içinde ve ücretsiz", "Başhekimlik", 'En az 7 gün süre (öneri). <a href="#yazi-davet">Yazı 2</a>', None),
        ("karar", "Davete uydu mu?", "Hemşire", "Son gün not edilir", ("Evet", "Muayene yapılır, dosya kapanır.", "Hayır")),
        ("is", "Hekim yüz yüze görüşür: neden sorulur, risk anlatılır, seçenek sunulur", "İşyeri hekimi", "Görüşme notu, gizli", None),
        ("karar", "Reddettiği yalnız bir tetkik mi?", "İşyeri hekimi", '<a href="#yazi-red">Yazı 4</a>', ("Evet", "Red beyanı alınır. Hekim muayeneyi yapar, eksik tetkikle uygunluk verip veremeyeceğine karar verir.", "Hayır, muayenenin tümü")),
        ("is", "Red beyanı alınır; imzalamazsa tutanak tutulur", "Hekim, iki tanık", '<a href="#yazi-tutanak">Yazı 3</a>', None),
        ("is", "Hekim, muayenesiz çalışmanın riskini başhekimliğe yazar", "İşyeri hekimi", "Onaylı defter ve yazı", None),
        ("is", "Görev düzeni değerlendirilir, hukuk biriminden görüş alınır", "Başhekimlik", "Ceza değil, koruma amacıyla", None),
        ("is", "Disiplin amirine bildirilir, soruşturmacı (muhakkik) görevlendirilir", "Disiplin amiri", "Öğrenmeden sonra 1 ay içinde", None),
        ("is", "Raporun ardından savunma istenir", "Disiplin amiri", 'En az 7 gün. <a href="#yazi-savunma">Yazı 6</a>', None),
        ("son", "Karar verilir ve tebliğ edilir; muayene için yeni tarih verilir", "Disiplin amiri", "Soruşturma bitince 15 gün; tebliğ 15 gün", None),
    ]),
]

# ------------------------------------------------------------------ tarama tablosu
ASILAR = [
    ("Hepatit B", "Önce HBsAg, Anti-HBs, Anti-HBc", "0, 1 ve 6. ay (3 doz)", "Son dozdan 8 hafta sonra Anti-HBs. 10 mIU/mL ve üzeri bağışıktır, yeniden test gerekmez. Altındaysa 3 doz daha; yine yanıt yoksa temas sonrası HBIG."),
    ("Kızamık-kızamıkçık-kabakulak", "Aşı kaydı veya bağışıklık belgesi", "En az 1 ay arayla 2 doz", "Gebelikte yapılmaz."),
    ("Suçiçeği", "Öykü yoksa antikor testi", "En az 4 hafta arayla 2 doz", "Gebelikte yapılmaz (canlı aşı)."),
    ("Tetanoz-difteri", "Aşı kaydı", "Kayıt yoksa 3 doz: 0, en az 1 ay, en az 6 ay", "10 yılda bir hatırlatma."),
    ("Grip", "Gerekmez", "Her yıl 1 doz", "Ekim-kasım uygundur."),
    ("Hepatit A", "Riskli birimde antikor testi", "6 ay arayla 2 doz", "Çocuk servisi, yetişkin yoğun bakım, buralardaki temizlik personeli ve dışkı örneğiyle çalışan laboratuvar."),
    ("Meningokok", "Mikrobiyoloji laboratuvarı çalışanı", "2 doz", "Risk sürüyorsa 5 yılda bir."),
]

# ------------------------------------------------------------------ uymayan personel
DURUMLAR = [
    ("Randevuyu unuttu, nöbetteydi, izindeydi",
     "Yeni randevu verin. Nöbet çıkışına veya mesai başına saat ayırın.",
     "Hayır. Bu bir düzenleme sorunudur."),
    ("Yazılı davete mazeretsiz gelmiyor",
     "Tutanak, hekim görüşmesi, hekimin yazılı görüşü, disiplin amirine bildirim.",
     "Evet, konusu yazılı davete uymamaktır."),
    ("Muayeneye geliyor, bir tetkiki istemiyor<br><small>(ör. HIV testi, akciğer filmi)</small>",
     "Riski anlatın, red beyanı alın. Hekim eksik tetkikle uygunluk verip veremeyeceğine karar verir.",
     "Kural olarak hayır. Rıza hakkını kullanıyor."),
    ("Aşı olmak istemiyor",
     "Aydınlatılmış red kaydı alın. Bağışık olmadığını dosyaya yazın, temas sonrası planını hazırlayın.",
     "Hayır. Riskli birimde görev düzenini hekim görüşüyle ele alın."),
    ("Sonucu bozuk çıktı, kontrole veya tedaviye gitmiyor",
     "Hekim yüz yüze konuşur, sevki yazılı verir, kontrol tarihi koyar. İşini veya başkasını tehlikeye atıyorsa uygunluk kararını yeniler.",
     "Hayır. Tedavi kişinin kararıdır; çalışmaya uygunluk ayrı konudur."),
    ("İğne batmasını bildirmiyor",
     "Bildirimin zorunlu olduğunu yazıyla hatırlatın, birimde kısa eğitim yapın. Bildirimi cezaya çevirmeyin; yoksa kimse bildirmez.",
     "Israrlı ise evet. Bildirim yükümlülüğü açıkça yazılıdır."),
    ("Dozimetre, maske, eldiven kullanmıyor",
     "Yerinde uyarı, eğitim kaydı, yazılı uyarı, tekrarında disiplin amirine bildirim.",
     "Evet. Koruyucu donanımı kullanmak kanundaki açık yükümlülüktür (6331 md.19)."),
]

YAPILMAZ = [
    "Zorla kan almak veya “imzala, yoksa…” diye baskı yapmak",
    "Tanıyı veya HIV, hepatit sonucunu amire, komisyona, WhatsApp grubuna yazmak",
    "Gelmeyenlerin adını panoya asmak",
    "Test ücretini personelden istemek",
    "Savunma almadan veya soruşturma yapmadan ceza vermek",
    "Yer değişikliğini gizli ceza olarak kullanmak",
    "Yalnız sözlü çağrıya dayanarak işlem yapmak",
]
YAPILIR = [
    "Randevuyu mesai içine ve nöbet çıkışına koymak",
    "Kan almayı birimde veya serviste, bekletmeden yapmak",
    "Sonucu yalnız kişiye, kapalı biçimde vermek",
    "Son 12 ayda başka yerde yapılmış tetkiki hekim uygun bulursa kabul etmek",
    "Birim amirine yalnız “muayenesi tamam / eksik” bilgisini vermek",
    "Her daveti imza karşılığı tebliğ etmek",
    "Nedeni sormak: iğne korkusu, gizlilik endişesi, işini kaybetme korkusu",
]

STATU = [
    ("Devlet memuru (4/A)",
     f"{L('657', 'md.125')}, {L('disiplin')}",
     "Ağırlığına göre uyarma (A-a: kayıtsızlık), kınama (B-a: kusurlu davranış) veya aylıktan kesme (C-a: kasıtlı olarak yapmama). Hangi bendin uyduğuna disiplin amiri karar verir."),
    ("663 sayılı KHK sözleşmelisi",
     f"663 KHK Ek md.3 ve md.45/A; {L('amir')}",
     "2025 değişikliğiyle 657’deki disiplin hükümleri uygulanır."),
    ("4924 sayılı Kanun sözleşmelisi",
     "Sözleşmeli Sağlık Personeli Disiplin Yönetmeliği (değişiklik 20.11.2025)",
     "657’deki fiiller dışında kalan sözleşme ihlalinde: 10 gün içinde işlem, en az 7 gün savunma, yazılı ikaz; tekrarında fesih talebi."),
    ("Diğer sözleşmeli (4/B)", "Hizmet sözleşmesi ve bağlı olduğu esaslar",
     "Sözleşmedeki yükümlülük ve ihtar maddesine bakılır. İnsan kaynaklarından teyit alın."),
    ("Sürekli işçi (4/D)",
     f"{L('4857', 'md.19, 25/II, 26')}; toplu iş sözleşmesi",
     "Önce yürürlükteki toplu iş sözleşmesinin disiplin cetveli ve disiplin kurulu uygulanır. Görevi hatırlatan yazılı ihtar gerekir. Fesih son çaredir; hukuk görüşü olmadan başvurulmaz."),
    ("Yüklenici firma çalışanı", L("6331", "md.4, 15"),
     "Muayene yükümlüsü kendi işverenidir. Hastane belgeleri ister, eksiği firmaya yazıyla bildirir. Doğrudan ceza veremez."),
    ("Stajyer, intörn, öğrenci", L("6331", "md.2"),
     "Kanun stajyerleri de kapsar. Eksik muayene okula yazılır; uygulama başlangıcı tamamlanmasına bağlanabilir."),
]

SURELER = [
    ("Soruşturmaya başlama", "Öğrenildiği günden itibaren 1 ay", "657 md.127"),
    ("Ceza verme yetkisinin sona ermesi", "Fiilden itibaren 2 yıl", "657 md.127"),
    ("Savunma süresi", "En az 7 gün; süresinde yapmazsa hakkından vazgeçmiş sayılacağı yazılır", "657 md.130; Disiplin Yön. md.30"),
    ("Karar", "Soruşturma bitince 15 gün", "657 md.128"),
    ("Kararın tebliği", "Karardan sonra 15 gün", "Disiplin Yön. md.33"),
    ("İtiraz", "Tebliğden itibaren 7 gün; 30 gün içinde karara bağlanır", "657 md.135"),
    ("Dava", "Bütün disiplin cezalarına karşı idari yargı açık", "Disiplin Yön. md.36"),
]

KONTROL = [
    "Tarama planı başhekim onaylı mı, birime yazıyla duyuruldu mu?",
    "Randevu kişinin mesaisine denk geliyor muydu; izinli veya raporlu değil miydi?",
    "Yazılı davet imza karşılığı tebliğ edildi mi, süresi doldu mu?",
    "Hekim yüz yüze görüşüp riski anlattı mı, kaydı var mı?",
    "Red beyanı veya iki tanıklı tutanak dosyada mı?",
    "Yazıların hiçbirinde tanı veya test sonucu geçmiyor, değil mi?",
    "Aynı durumdaki başka personele de aynı işlem yapıldı mı?",
    "Bir aylık soruşturma süresi içinde miyiz?",
]

# ------------------------------------------------------------------ yazı örnekleri
B = '<span class="bos">%s</span>'


def b(m):
    return B % m


UST = f'<p class="yazi-ust">T.C.<br>SAĞLIK BAKANLIĞI<br>{b("[HASTANE ADI]")}<br>{b("[BİRİM]")}</p>'
SAYI = f'<p>Sayı&nbsp;&nbsp;: {b("[……]")}<span class="sag">{b("[gg.aa.yyyy]")}</span><br>Konu : %s</p>'

YAZILAR = [
    ("duyuru", "1. Yıllık tarama duyurusu", "Başhekimlikten bütün birimlere", UST + SAYI % "Yıllık sağlık taraması" + f"""
<p class="orta">TÜM BİRİMLERE</p>
<p>6331 sayılı İş Sağlığı ve Güvenliği Kanunu’nun 15 inci maddesi ile İşyeri Hekimi ve Diğer Sağlık Personelinin Görev, Yetki, Sorumluluk ve Eğitimleri Hakkında Yönetmeliğin 9 uncu maddesi gereğince, hastanemiz personelinin periyodik sağlık muayeneleri ekteki takvime göre yapılacaktır.</p>
<p>Muayene ve tetkikler ücretsizdir, mesai içinde yapılır. Personel, muayeneden önce işyeri hekimi tarafından bilgilendirilecek ve rızası alınacaktır. Sonuçlar yalnız ilgilisine bildirilir; birim amirlerine tıbbi bilgi verilmez.</p>
<p>Birim sorumlularının, personelin randevu saatinde birimden ayrılabilmesi için gerekli düzenlemeyi yapması ve duyuruyu personele imza karşılığı bildirmesi hususunda gereğini rica ederim.</p>
<p class="imza">{b("[Ad Soyad]")}<br>{b("[Başhekim / Başhekim V.]")}</p>
<p>Ek: {b("[2027]")} yılı sağlık taraması takvimi</p>"""),
    ("davet", "2. Kişiye yazılı davet", "İki randevuya gelmeyen personele, imza karşılığı", UST + SAYI % "Periyodik sağlık muayenesine davet" + f"""
<p>Sayın {b("[Ad Soyad]")}<br>{b("[Unvan, birim]")}</p>
<p>Periyodik sağlık muayeneniz için {b("[gg.aa.yyyy]")} ve {b("[gg.aa.yyyy]")} tarihlerinde verilen randevulara katılmadığınız anlaşılmıştır.</p>
<p>Hastanemiz çok tehlikeli işyeri sınıfındadır. 6331 sayılı Kanun’un 15 inci maddesi ve ilgili Yönetmeliğin 9 uncu maddesi uyarınca periyodik muayenenizin en geç yılda bir yapılması zorunludur.</p>
<p>{b("[gg.aa.yyyy]")} günü saat {b("[ss.dd]")}’de Çalışan Sağlığı Birimine başvurmanız gerekmektedir. Muayene ücretsizdir ve mesainizden sayılır. O gün gelemeyecekseniz, mazeretinizi ve uygun olduğunuz günü en geç {b("[gg.aa.yyyy]")} tarihine kadar birime bildiriniz.</p>
<p>Muayenede size bilgi verilecek ve tetkikler için rızanız alınacaktır. İstemediğiniz bir tetkik varsa bunu işyeri hekimiyle görüşebilirsiniz. Son 12 ay içinde başka bir sağlık kuruluşunda yapılmış tetkik sonuçlarınızı da getirebilirsiniz.</p>
<p>Mazeret bildirmeden başvurmamanız hâlinde durumun mevzuat çerçevesinde değerlendirileceğini bilgilerinize rica ederim.</p>
<p class="imza">{b("[Ad Soyad]")}<br>{b("[Başhekim / Başhekim V.]")}</p>
<table class="imzalar"><tr><td>Tebliğ eden<br>{b("[Ad Soyad, imza]")}</td><td>Tebellüğ eden<br>{b("[Ad Soyad, tarih, imza]")}</td></tr></table>"""),
    ("tutanak", "3. Gelmeme veya imzadan kaçınma tutanağı", "En az iki tanıkla", f"""
<p class="orta"><b>TUTANAK</b></p>
<p>{b("[Birim]")} biriminde görevli {b("[Ad Soyad, unvan]")}, {b("[gg.aa.yyyy]")} tarihli ve {b("[sayı]")} sayılı yazıyla {b("[gg.aa.yyyy]")} günü saat {b("[ss.dd]")}’de periyodik sağlık muayenesine davet edilmiştir. Yazı kendisine {b("[gg.aa.yyyy]")} tarihinde tebliğ edilmiştir.</p>
<p>İlgili, belirtilen gün ve saatte Çalışan Sağlığı Birimine başvurmamış, mazeret bildirmemiştir. / İlgili birime gelmiş, muayeneyi kabul etmediğini söylemiş ve red beyanını imzalamaktan kaçınmıştır. {b("[uygun olanı bırakın]")}</p>
<p>İşbu tutanak {b("[gg.aa.yyyy]")} günü saat {b("[ss.dd]")}’de tarafımızca düzenlenmiştir.</p>
<table class="imzalar"><tr><td>Çalışan Sağlığı Birimi<br>{b("[Ad Soyad, imza]")}</td><td>Tanık<br>{b("[Ad Soyad, imza]")}</td><td>Tanık<br>{b("[Ad Soyad, imza]")}</td></tr></table>
<!--not--><p class="kucuk">Bu tutanağa tıbbi bilgi, tanı veya test adı yazılmaz.</p>"""),
    ("red", "4. Bilgilendirme ve red beyanı", "Hekim görüşmesinden sonra; sağlık dosyasında gizli saklanır", f"""
<p class="orta"><b>SAĞLIK MUAYENESİ / TETKİK / AŞI BİLGİLENDİRME VE RED BEYANI</b></p>
<p>Adı soyadı: {b("[……]")} &nbsp; Birimi: {b("[……]")} &nbsp; Tarih: {b("[gg.aa.yyyy]")}</p>
<p><b>Hekimin anlattıkları</b></p>
<p>Önerilen işlem: {b("[muayene / tetkik / aşı]")}<br>Neden önerildiği: {b("[birimdeki risk]")}<br>Yapılmazsa doğabilecek sonuçlar: {b("[……]")}<br>Sunulan seçenek: {b("[dış kuruluş sonucu, başka tarih, başka yöntem]")}</p>
<p><b>Çalışanın beyanı</b></p>
<p>Yukarıdaki bilgiler bana anlatıldı, sorularım yanıtlandı. Kararımı istediğim zaman değiştirebileceğimi biliyorum. Belirtilen işlemi</p>
<p>☐ tümüyle &nbsp; ☐ yalnız şu bölümünü: {b("[……]")} &nbsp; kabul etmiyorum.</p>
<p>Nedenim (yazmak zorunlu değildir): {b("[……]")}</p>
<table class="imzalar"><tr><td>Çalışan<br>{b("[Ad Soyad, imza]")}</td><td>İşyeri hekimi<br>{b("[Ad Soyad, imza]")}</td></tr></table>
<p class="kucuk">Bu form sağlık verisidir. Çalışanın sağlık dosyasında saklanır, birim amirine veya disiplin dosyasına konulmaz.</p>"""),
    ("bildirim", "5. Disiplin amirine bildirim", "Tıbbi bilgi içermez", UST + SAYI % "Periyodik muayenesi yapılamayan personel" + f"""
<p class="orta">{b("[DİSİPLİN AMİRİ MAKAMI]")}</p>
<p>{b("[Birim]")} biriminde görevli {b("[Ad Soyad, unvan, sicil no]")} için {b("[gg.aa.yyyy]")} ve {b("[gg.aa.yyyy]")} tarihlerinde randevu verilmiş, {b("[gg.aa.yyyy]")} tarihli yazılı davet kendisine {b("[gg.aa.yyyy]")} tarihinde tebliğ edilmiştir. İşyeri hekimi {b("[gg.aa.yyyy]")} tarihinde ilgiliyle görüşmüştür.</p>
<p>İlgili davete mazeret bildirmeden uymamış, 6331 sayılı Kanun’un 15 inci maddesi kapsamındaki periyodik muayenesi yapılamamıştır. İşyeri hekiminin çalışma koşullarına ilişkin görüşü ektedir.</p>
<p>Konunun değerlendirilmesini arz ederim.</p>
<p class="imza">{b("[Ad Soyad]")}<br>{b("[Unvan]")}</p>
<p>Ekler: Tarama duyurusu, yazılı davet ve tebliğ belgesi, tutanak, işyeri hekimi görüşü (tanı ve sonuç içermez)</p>"""),
    ("savunma", "6. Savunma istem yazısı (memur)", "Soruşturma raporundan sonra, disiplin amiri imzalar", f"""
<p class="yazi-ust">T.C.<br>{b("[DİSİPLİN AMİRİ MAKAMI]")}</p>""" + SAYI % "Savunma istemi" + f"""
<p><b>GİZLİ</b></p>
<p>Sayın {b("[Ad Soyad]")}<br>{b("[Unvan, birim, sicil no]")}</p>
<p>Hakkınızda yapılan disiplin soruşturması sonucunda; {b("[gg.aa.yyyy]")} tarihinde tebliğ edilen {b("[sayı]")} sayılı yazıyla {b("[gg.aa.yyyy]")} günü periyodik sağlık muayenesine davet edildiğiniz hâlde mazeret bildirmeden başvurmadığınız iddia edilmektedir.</p>
<p>İddianın dayandığı deliller: {b("[tebliğ belgesi, tutanak, tanık ifadeleri]")}.</p>
<p>Bu fiil, 657 sayılı Devlet Memurları Kanunu’nun 125 inci maddesinin {b("[(A) bendinin (a) alt bendi / uygun bent ve alt bent]")} kapsamında değerlendirilmektedir.</p>
<p>657 sayılı Kanun’un 130 uncu maddesi gereğince savunmanızı bu yazının tebliğinden itibaren {b("[7]")} gün içinde yazılı olarak vermeniz gerekmektedir. Süresi içinde savunma yapmadığınız takdirde savunma hakkınızdan vazgeçmiş sayılacağınızı bilgilerinize rica ederim.</p>
<p class="imza">{b("[Ad Soyad]")}<br>{b("[Disiplin amiri unvanı]")}</p>
<table class="imzalar"><tr><td>Tebliğ eden<br>{b("[Ad Soyad, imza]")}</td><td>Tebellüğ eden<br>{b("[Ad Soyad, tarih, imza]")}</td></tr></table>
<!--not--><p class="kucuk">Süre 7 günden az olamaz. İşçi personelde bu yazı kullanılmaz; toplu iş sözleşmesindeki usul uygulanır.</p>"""),
    ("uygunluk", "7. Birim amirine uygunluk bilgisi", "Amirin görmesi gereken tek sağlık belgesi", UST + SAYI % "Çalışma uygunluğu" + f"""
<p>{b("[BİRİM]")} SORUMLULUĞUNA</p>
<p>Biriminizde görevli {b("[Ad Soyad]")} için {b("[gg.aa.yyyy]")} tarihinde yapılan sağlık muayenesi sonucunda:</p>
<p>☐ Görevinde çalışmasında sakınca yoktur.<br>☐ Şu koşullarla çalışabilir: {b("[gece vardiyası yok / ağır yük kaldırmaz / …]")}<br>☐ Mevcut görevinde çalışması uygun değildir; uygun görev: {b("[……]")}</p>
<p>Bir sonraki muayene tarihi: {b("[gg.aa.yyyy]")}</p>
<p class="imza">{b("[Ad Soyad]")}<br>İşyeri hekimi</p>
<!--not--><p class="kucuk">Gerekçe ve tanı yazılmaz. Koşulun nedeni sorulursa “sağlık verisi olduğu için paylaşılamaz” yanıtı verilir.</p>"""),
    ("yonerge", "8. İç yönergeye eklenecek madde", "Taslak; İSG kurulunda görüşülüp başhekim onayına sunulur", f"""
<p><b>Çalışanların sağlık gözetimine katılımı</b></p>
<p><b>MADDE {b("[…]")}</b> – (1) Çalışanlar, yıllık sağlık taraması takviminde kendileri için belirlenen gün ve saatte Çalışan Sağlığı Birimine başvurur; mazereti olanlar bunu randevudan önce bildirir ve yeni randevu alır.</p>
<p>(2) Muayene, tetkik ve aşılar çalışanın bilgilendirilmiş rızasıyla yapılır. Rıza göstermeyen çalışandan yazılı beyan alınır; beyandan kaçınılırsa tutanak düzenlenir.</p>
<p>(3) İki randevuya gelmeyen çalışana başhekimlikçe yazılı davet gönderilir. Davete mazeretsiz uymayan çalışan hakkında statüsüne göre ilgili mevzuat uygulanır.</p>
<p>(4) Sağlık verileri gizlidir. Birim amirlerine yalnız çalışma uygunluğu ve muayenenin yapılıp yapılmadığı bildirilir.</p>
<p>(5) Birim amirleri, personelin randevu saatinde birimden ayrılabilmesini sağlamakla yükümlüdür.</p>"""),
]

# ------------------------------------------------------------------ hastane örnekleri
ORNEKLER = [
    ("Viranşehir Devlet Hastanesi", L("viransehir"),
     "Yıl boyunca grup grup tarama: ocakta hemşireler, martta ameliyathane ve tıbbi atık, aralıkta temizlik ve şoförler. Riskli birimler altı ayda bir.",
     "Bir önceki yılın taramasında 58 kişide hepatit B koruyuculuğu bulunmadığı görülmüş ve aşıya yönlendirilmiş. Taramanın faydasını personele anlatmak için iyi bir örnek."),
    ("KTÜ Farabi Hastanesi", f"{L('ktu')}; {L('ktuh')}",
     "Bütün personele işe girişte, altı aydan uzun ayrılıkta ve yılda bir hemogram, AST, ALT, Anti-HCV, Anti-HIV. Birime göre solunum, işitme, verem testi ekleniyor.",
     "Tek sayfalık, birim-tetkik-sıklık tablosu. İşyeri hemşiresinin görevi ayrı bir belgede tanımlı."),
    ("Emirdağ Devlet Hastanesi", L("emirdag"),
     "İç yönergede çalışanın sağlık muayenelerine ve eğitimlere katılması açık yükümlülük olarak yazılı.",
     "Kanundaki genel hükmü hastanenin kendi kuralına çeviriyor. Uymayan personelle ilgili işlemin dayanağını güçlendirir."),
    ("Erciyes Üniversitesi Hastaneleri", L("erciyes"),
     "Yönergede çalışan yükümlülükleri arasında iş sağlığı biriminin çalışmalarına ve sağlık muayenelerine katılma var.",
     "Büyük bir merkez de aynı yöntemi kullanıyor."),
    ("KLİMİK Derneği sunumu", L("klimik"),
     "Birim birim tarama önerisi: ameliyathane, radyoloji, endoskopi, laboratuvar, onkoloji, sterilizasyon.",
     "Bilimsel öneridir, zorunluluk değildir. Hekim tetkik listesini hazırlarken başlangıç noktası olur."),
    ("ÇSGB hastane rehberi", L("isgrehber"),
     "İSG biriminin doğrudan başhekime veya başhekim yardımcısına bağlanmasını öneriyor.",
     "Birim başka bir müdürlüğün altında kalırsa uyarıları yönetime ulaşmayabilir."),
]

# ------------------------------------------------------------------ mevzuat
MEVZUAT = [
    ("6331", "md.4, 6-8, 14, 15, 19, 20, 22, 26", "İşverenin yükümlülüğü, sağlık gözetimi, bildirim, çalışanın yükümlülüğü, kurul, cezalar"),
    ("hekim", "md.9, 11, 12, 16, 19; EK-2, EK-3", "Hekim ve sağlık personelinin görevleri, süreler, muayene aralığı, rıza"),
    ("hizmet", "md.7", "Birimin kurulması, kayıt ve 15 yıl saklama"),
    ("kurul", "", "Kurulun üyeleri, aylık toplantı, iç yönerge"),
    ("risk", "md.12", "İki yılda bir yenileme"),
    ("acil", "md.13, 14", "Tatbikat ve acil durum planı"),
    ("egitim", "", "2.4.2026’da yenilendi; eski 2013 yönetmeliği kalktı"),
    ("biyolojik", "md.12, 13, 16", "Kan ve vücut sıvısı teması, sağlık gözetimi, aşı, liste saklama"),
    ("gebe", "", "Gebe ve emziren çalışan"),
    ("hcg", "md.7-9", "Çalışan güvenliği programı ve sağlık taramaları"),
    ("enf", "md.6, 9, 13", "18.12.2025’te yenilendi; mesleki enfeksiyonda bağışıklama ve ilaçla koruma"),
    ("radyasyonek", "md.7, 8; EK-1", "Yıllık kontrol, dozimetre, çalışma süresi, sağlık izni"),
    ("tetkik", "md.9-12", "Film, işitme, solunum ve göz testlerini kim yapar, kim değerlendirir; gezici tarama aracı"),
    ("gurultu", "md.5, 13", "İşitme testinin zorunlu olduğu gürültü düzeyi"),
    ("atama", "md.11", "Bakanlık personelinin geçici görevlendirilmesi"),
    ("tasra", "md.14-16", "Başhekim ve müdürlerin sorumluluğu"),
    ("gozetim", "", "Muayene formu (EK-2), ekranla çalışanda göz muayenesi, test kuralları"),
    ("5510", "md.13, 14", "İş kazası ve meslek hastalığı bildirimi"),
    ("6698", "md.6", "Sağlık verisinin gizliliği ve işlenme koşulları"),
    ("657", "md.11, 101, 124-136", "Memurun yükümlülüğü, gece nöbeti, disiplin"),
    ("disiplin", "md.28-36", "Soruşturma, savunma, karar, tebliğ, itiraz"),
    ("amir", "EK-1", "31.3.2026’da yenilendi; kimin disiplin amirinin kim olduğu"),
    ("4857", "md.19, 25, 26", "İşçi personelde savunma ve fesih"),
    ("genelge", "", "Çalışan Hakları ve Güvenliği Birimi, Beyaz Kod"),
    ("sks", "HSÇ05-HSÇ10", "Çalışan sağlığı ve güvenliği kalite standartları"),
    ("sss", "soru 14, 19, 21", "Rıza, periyodik muayene, dosya saklama; kamuda işyeri hekimi zorunluluğu"),
    ("aym", "", "Kamu kurumlarında işyeri hekimi zorunluluğunu erteleyen ibarenin iptali"),
    ("tehlike", "", "Hastane kodu (86.10) bu değişiklikte yer almıyor"),
    ("tehlikeh", "", "Hastanelerin sınıfını düşürme önerisinin reddi"),
    ("hash", "", "Verem taraması ve temas sonrası yaklaşım"),
    ("asi", "", "Sağlık çalışanı aşı şeması"),
    ("yaralanma", "", "Kesici-delici yaralanmada ilk yapılacaklar"),
    ("makale", "", "Muayeneyi reddeden işçinin durumu; hukukçular arasındaki görüş ayrılığı"),
]

TEYIT = [
    ("Doğrudan yargı kararı bulunamadı",
     "Periyodik muayeneyi reddeden kamu personeline verilen disiplin cezasını doğrudan ele alan Danıştay veya Anayasa Mahkemesi kararına ulaşılamadı. Bu yüzden ceza aşamasına geçmeden hukuk biriminden yazılı görüş alın."),
    ("Güncel para cezası tutarı",
     "6331 md.26’daki tutarlar her yıl yeniden değerlenir. 2027 tablosuna ulaşılamadığı için tutar yazılmadı; Çalışma Bakanlığının idari para cezası sayfasından bakın."),
    ("Genelge 2012/23",
     "Metin bir haber sitesinden okundu. Hâlâ yürürlükte olup olmadığını il sağlık müdürlüğünden sorun."),
    ("İşçi personelin toplu iş sözleşmesi",
     "Disiplin cetveline ulaşılamadı. İşçi personelde ilk bakılacak belge budur."),
    ("İlinizde ÇASMER ve belgeli hekim var mı?",
     "Kanun bu yolları tanıyor, ama ilinizde kurulu ÇASMER veya işyeri hekimliği belgeli kamu hekimi olup olmadığı bilinmiyor. İl sağlık müdürlüğüne sorun."),
    ("Müdürler işveren vekili sayılır mı?",
     "6331 md.3, işyerinin yönetiminde görev alan işveren vekillerini işveren sayar. Hastane müdürlerinin bu kapsamda olduğu güçlü bir yorumdur; kurumun hukuk biriminden teyit alın."),
    ("Taşra Teşkilatı Yönergesi",
     "Bakanlığın dosya sunucusundaki metin okundu; sonradan değişip değişmediği doğrulanamadı. Başhekimlik vekâletinin kime verileceğini açıkça yazan bir hüküm bulunamadı."),
    ("Tetkik listesi",
     "Birim kartları mevzuat, KTÜ, Viranşehir ve KLİMİK örneklerinden derlenmiş bir taslaktır. Üre, kreatinin, şeker ve idrar çoğu birim için bu taslağın önerisidir. Hastanenizin listesini işyeri hekimi, kendi risk değerlendirmenize göre onaylar."),
    ("Dinî bayram tarihleri",
     "2027 bayram tarihleri haber sitelerinden alındı. Takvimi asmadan önce Diyanet takvimiyle karşılaştırın."),
]
