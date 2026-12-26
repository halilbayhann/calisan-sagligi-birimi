# -*- coding: utf-8 -*-
"""Birim birim tetkik kartları ve özet çizelge."""
from icerik import L

KAN = "Hemogram, AST, ALT, üre, kreatinin, açlık kan şekeri"
SERO = "HBsAg, Anti-HBs, Anti-HCV, Anti-HIV (rızayla)"
VEREM = "Verem belirti sorgusu; deri testi ve akciğer filmi hekim istemiyle"
GENEL = "Tansiyon, nabız, boy, kilo; göz, kulak-burun-boğaz, deri, kalp, akciğer, bel ve eklemler"

# Çizelge sütunları. Z: mevzuat açıkça ister, Ö: resmî rehber/dernek/hastane planında var, H: hekim gerek görürse (öneri)
SUTUN = ["Hemogram", "Yayma", "AST ALT", "Üre kreatinin", "Şeker", "İdrar", "Hepatit B", "Hepatit C, HIV",
         "Verem", "İşitme", "Solunum", "Göz", "Cilt"]
TEMEL = dict(zip(SUTUN, ["Ö", "", "Ö", "H", "H", "H", "Ö", "Ö", "Ö", "", "", "", ""]))


def m(**k):
    ad = {"yayma": "Yayma", "hem": "Hemogram", "ure": "Üre kreatinin", "seker": "Şeker", "idrar": "İdrar", "hc": "Hepatit C, HIV",
          "isitme": "İşitme", "sft": "Solunum", "goz": "Göz", "cilt": "Cilt", "alt": "AST ALT"}
    d = dict(TEMEL)
    d.update({ad[a]: v for a, v in k.items()})
    return d


# (ad, risk, kan, idrar, seroloji, film ve testler, muayenede bakılacak, uzmana ne zaman, sıklık, dayanak, çizelge)
KART = [
    ("Acil servis", "Kan teması, solunum yoluyla bulaşma, şiddet, gece çalışması",
     KAN, "Tam idrar", SERO, VEREM + ". N95 maske uygunluğu",
     GENEL + ". Uyku düzeni ve stres ayrıca sorulur", "Verem şüphesinde göğüs hastalıkları; hepatit B taşıyıcılığında enfeksiyon",
     "Yılda bir. Yaralanma veya riskli temas sonrası ayrıca", f"{L('ktu')}, {L('hash')}", m()),
    ("Yatan hasta servisleri", "Kan teması, hasta kaldırma, gece çalışması",
     KAN, "Tam idrar", SERO + ". Çocuk servisinde hepatit A bağışıklığı", VEREM,
     GENEL + ". Bel ve omuz ağrısı ayrıca sorulur", "Süren bel ağrısı veya kuvvet kaybında ilgili uzman",
     "Yılda bir", f"{L('ktu')}, {L('asi')}", m()),
    ("Yoğun bakım", "Kan ve vücut sıvısı teması, dirençli mikroplar, ağır hasta kaldırma",
     KAN, "Tam idrar", SERO + ". Hepatit A bağışıklığı", VEREM + ". N95 maske uygunluğu",
     GENEL, "Bulguya göre", "Yılda bir. Burun kültürü rutin değildir; salgın şüphesinde enfeksiyon kontrol komitesi karar verir",
     f"{L('ktu')}, {L('asi')}", m()),
    ("Ameliyathane ve anestezi", "Kan teması, anestezi gazı, dezenfektan, skopi varsa radyasyon",
     KAN + ", periferik yayma", "Tam idrar", SERO, "Skopiye giriyorsa radyoloji kartı da uygulanır, dozimetre takılır",
     GENEL + ". El derisi, tırnak, ayakta durmaya bağlı varis", "Elde geçmeyen yara veya egzamada cildiye",
     "Yılda bir. Bazı hastaneler altı ayda bir hemogram ve yayma istiyor",
     f"{L('ktu')}, {L('klimik')}. Anestezi gazının karaciğer ve böbreğe etkisinde kanıtlar çelişkili ({L('gaz')}); AST, ALT, üre, kreatinin öneridir",
     m(yayma="Ö", goz="Ö", cilt="Ö")),
    ("Merkezi sterilizasyon", "Etilen oksit, sıcak yüzey, dezenfektan, gürültü",
     KAN + ", periferik yayma", "Tam idrar", SERO, "Etilen oksit varsa kişisel ölçüm (altı ayda bir). Gürültü ölçümüne göre işitme testi",
     GENEL + ". Solunum yakınması, el derisi, sinir muayenesi", "Etilen oksitte bulgu varsa göğüs, cildiye, nöroloji; gebelik planı veya düşük öyküsünde kadın doğum",
     "Yılda bir. Yalnız buharlı cihaz varsa etilen oksit takibi gerekmez", L("klimik"),
     m(yayma="Ö", ure="Ö", isitme="H", sft="H", goz="H", cilt="Ö")),
    ("Radyoloji ve skopi kullananlar", "İyonlaştırıcı radyasyon",
     KAN + ". Hemogramda beyaz küre dağılımı (lenfosit, nötrofil, monosit, eozinofil, bazofil) yazılı olmalı; hekim isterse periferik yayma", "Tam idrar", SERO,
     "EK-1 formu, dozimetre sonucu. Tiroid testi yalnız hekim gerek görürse",
     GENEL + ". EK-1 için: el sırtı ve tırnak, kıl dökülmesi, kılcal damar, lenf bezleri, karaciğer ve dalak büyüklüğü",
     "Göz uzmanı: ilk göz dibi muayenesi hiç yapılmamışsa veya son bir yılda yeni bulanık görme varsa",
     "İşe başlamadan önce ve yılda bir zorunlu. Altı ayda bir hemogram hastane uygulamasıdır",
     f"{L('radyasyonek', 'EK-1')}, {L('klimik')}", m(hem="Z", yayma="H", goz="Z", cilt="Z")),
    ("Tıbbi laboratuvar ve kan alma", "Kan teması, numune, kimyasal, verem örneği",
     KAN, "Tam idrar", SERO + ". Dışkı örneği çalışanda hepatit A bağışıklığı", VEREM + ". Formaldehit veya ksilen varsa solunum testi",
     GENEL + ". El derisi, solunum yakınması", "Solunum testi bozuksa göğüs hastalıkları",
     "Yılda bir. Mikrobiyolojide meningokok aşısı", f"{L('klimik')}, {L('asi')}", m(sft="H", cilt="H")),
    ("Doğumhane ve ebeler", "Kan ve sıvı teması, gebe çalışan",
     KAN, "Tam idrar", SERO + ". Kızamıkçık ve suçiçeği bağışıklığı (bir kez)", VEREM + ". Gebelere film istenmez",
     GENEL, "Bulguya göre", "Yılda bir. Gebe çalışan altı ayda bir", f"{L('asi')}, {L('hekim', 'md.9')}", m()),
    ("Ağız ve diş sağlığı", "Kan ve tükürük sıçraması, cihaz gürültüsü, röntgen, boyun-bel zorlanması",
     KAN, "Tam idrar", SERO, "Gürültü ölçümüne göre işitme testi. Röntgen çekiyorsa radyoloji kartı",
     GENEL + ". Boyun, bel, el bileği", "İşitme kaybı bulunursa kulak-burun-boğaz", "Yılda bir", f"{L('ktu')}, {L('gurultu')}", m(isitme="H")),
    ("Poliklinikler ve hekimler", "Hasta teması, girişim yapıyorsa kan teması",
     KAN, "Tam idrar", SERO, VEREM, GENEL, "Bulguya göre", "Yılda bir. Cerrahi branşlar ameliyathane kartına göre", L("ktu"), m()),
    ("Kemoterapi hazırlama ve uygulama (varsa)", "Sitotoksik ilaç",
     KAN + ", periferik yayma", "Tam idrar", SERO, "Hazırlama kabini ve koruyucu donanım denetimi",
     GENEL + ". Deri, saç, ağız içi", "Kan sayımında kalıcı düşüklükte dahiliye veya hematoloji",
     "Yılda bir. Gebe veya emziren çalışan hekim görüşü olmadan görevlendirilmez", f"{L('klimik')}, {L('gebe')}", m(yayma="H", ure="Ö", idrar="Ö", cilt="H")),
    ("Diyaliz (varsa)", "Yoğun kan teması",
     KAN, "Tam idrar", SERO, VEREM, GENEL, "Hepatit sonucu pozitifse enfeksiyon",
     "Yılda bir. Diyaliz mevzuatındaki personel taramasına ayrıca bakın", "Bu taslağın önerisi", m()),
    ("Eczane", "Ağır koli, ilaç tozu, sitotoksik hazırlıyorsa kemoterapi kartı",
     KAN, "Tam idrar", "HBsAg, Anti-HBs; diğerleri hekim istemiyle", "Gerekmez", GENEL, "Bulguya göre", "Yılda bir", L("ktu"), m(hc="H")),
    ("Temizlik ve tıbbi atık", "İğne batması, dezenfektan, ağır kaldırma",
     KAN, "Tam idrar", SERO + ". Çocuk servisi ve yoğun bakım temizliğinde hepatit A bağışıklığı", VEREM,
     GENEL + ". El egzaması, bel. Tetanoz aşısı tarihi", "Geçmeyen el egzamasında cildiye",
     "Yılda bir. Tıbbi atıkta altı ayda bir yapan hastane var", f"{L('viransehir')}, {L('asi')}", m(cilt="H")),
    ("Çamaşırhane", "Kirli çamaşırdan iğne batması, gürültü, sıcak",
     KAN, "Tam idrar", SERO, "İşitme testi", GENEL, "İşitme kaybı bulunursa kulak-burun-boğaz", "Yılda bir", L("klimik"), m(isitme="Ö", cilt="H")),
    ("Mutfak ve yemek dağıtımı", "Gıda yoluyla bulaşma, kesik, yanık",
     KAN, "Tam idrar", "HBsAg, Anti-HBs; diğerleri hekim istemiyle", "Hijyen eğitimi belgesi. Dışkı, burun ve boğaz kültürü genel zorunluluk değil; KTÜ altı ayda bir istiyor",
     GENEL + ". Elde açık yara, ishal ve ateş sorgusu", "İshal veya deri enfeksiyonunda iyileşene kadar gıdadan uzak görev",
     "Yılda bir. Firma çalışanında belgeyi firmadan isteyin", f"{L('klimik')}, {L('ktu')}", m(hc="H", cilt="H")),
    ("Teknik servis, kazan, jeneratör", "Gürültü, elektrik, yüksekte çalışma, kaynak dumanı",
     KAN, "Tam idrar", "HBsAg, Anti-HBs; diğerleri hekim istemiyle", "Gürültü 85 dB(A)’yı aşıyorsa işitme testi zorunlu. Kaynak ve tozda solunum testi. Yüksekte çalışanda EKG hekim istemiyle",
     GENEL + ". Denge, görme, tetanoz aşısı tarihi", "İşitme veya denge bozukluğunda kulak-burun-boğaz", "Yılda bir", L("gurultu", "md.5, 13"),
     m(hc="H", isitme="Z", sft="H", goz="H")),
    ("Santral ve kulaklıkla çalışanlar", "Sürekli kulaklık, oturarak çalışma",
     KAN, "Tam idrar", "Hekim istemiyle", "İşitme testi", GENEL + ". Boyun ve bel", "İşitme kaybı bulunursa kulak-burun-boğaz", "Yılda bir", L("klimik"),
     m(hc="H", isitme="Ö")),
    ("İdari personel, sekreter, bilgi işlem", "Ekran, uzun oturma, hareketsizlik",
     KAN + ", 40 yaş üstünde kolesterol", "Tam idrar", "Kan teması yoksa hepatit C ve HIV rutin istenmez", "Görme eşeliyle ölçüm",
     GENEL + ". Göz yorgunluğu, boyun, el bileği", "Görmesi düşük çıkan veya şikâyeti olan göz uzmanına",
     "Yılda bir. Göz muayenesi ekran işine başlamadan, hekimin belirlediği aralıkla ve görme zorluğunda", L("gozetim", "ekranlı araçlar"),
     m(hc="H", goz="Z")),
    ("Güvenlik görevlileri", "Şiddet, ayakta kalma, gece çalışması",
     KAN, "Tam idrar", SERO, "Görme eşeli. 40 yaş üstünde EKG hekim istemiyle", GENEL + ". Tansiyon, işitme", "Bulguya göre",
     "Yılda bir. Firma çalışanında belgeyi firmadan isteyin", "Bu taslağın önerisi", m(hc="H", goz="H")),
    ("Şoförler", "Trafik, gece çalışması, ani hastalık",
     KAN, "Tam idrar", "HBsAg, Anti-HBs; hasta taşıyorsa Anti-HCV ve Anti-HIV", "Görme eşeli, fısıltı testi. EKG hekim istemiyle",
     GENEL + ". Uyku apnesi, bayılma, şeker hastalığı sorgusu", "Görme düşüklüğünde göz; bayılma öyküsünde kardiyoloji veya nöroloji",
     "Yılda bir. Sürücü belgesi raporu bundan ayrıdır", "Bu taslağın önerisi", m(hc="H", goz="H", isitme="H")),
    ("FTR, diyetisyen, psikolog, sosyal çalışmacı", "Hasta teması; FTR’de hasta kaldırma",
     KAN, "Tam idrar", "HBsAg, Anti-HBs; diğerleri hekim istemiyle", VEREM, GENEL + ". FTR’de bel ve omuz", "Bulguya göre", "Yılda bir", L("viransehir"), m(hc="H")),
]

ALAN = ["Kan", "İdrar", "Seroloji", "Film ve testler", "Muayenede", "Uzmana sevk", "Sıklık", "Dayanak"]

# Sonuç bozuk çıkınca ilk bakacak hekim
SAPMA = [
    ("AST, ALT yüksek", "Dahiliye; hepatit testi pozitifse enfeksiyon", "Tekrar bakılır, ilaç ve alkol sorulur, ultrason hekim istemiyle"),
    ("Üre, kreatinin yüksek", "Dahiliye", "Su kaybı ve ilaç sorulur, tekrar bakılır; sürüyorsa nefroloji"),
    ("Hemoglobin, beyaz küre veya trombosit bozuk", "Dahiliye", "Periferik yayma ve tekrar. Radyasyon çalışanında EK-1 formuna yazılır"),
    ("Şeker yüksek", "Dahiliye veya aile hekimliği", "HbA1c; gece vardiyası ve şoförlük uygunluğu gözden geçirilir"),
    ("HBsAg pozitif", "Enfeksiyon", "İzlem planı. Amire bildirilmez"),
    ("Anti-HBs 10’un altında", "Enfeksiyon veya aşı birimi", "Aşı takvimi başlar"),
    ("Anti-HCV veya Anti-HIV pozitif", "Enfeksiyon", "Doğrulama testi yapılmadan sonuç kesin sayılmaz. Yalnız kişinin kendisine söylenir"),
    ("Deri testi pozitif veya film şüpheli", "Göğüs hastalıkları, Verem Savaş", "Aktif hastalık dışlanır, koruyucu tedavi değerlendirilir"),
    ("İdrarda kan veya protein", "Aile hekimliği veya dahiliye", "Tekrar bakılır; sürüyorsa üroloji veya nefroloji"),
]
