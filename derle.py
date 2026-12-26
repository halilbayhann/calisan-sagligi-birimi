# -*- coding: utf-8 -*-
"""icerik.py -> Çalışan Sağlığı Birimi Rehberi.html (tek dosya, internetsiz).
Kullanım: python derle.py [--yayin]   (--yayin: Uygulamalar klasörüne de kopyalar)"""
import shutil, sys
from datetime import date
from pathlib import Path
import icerik as I, birimler as T, sahada as S

I.AKIS += S.AKIS
I.YAZILAR += S.YAZILAR

KOK = Path(__file__).resolve().parent
AD = "Çalışan Sağlığı Birimi Rehberi.html"
AY = ["", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


def etiket(t):
    return f'<span class="et et-{t}">{I.ETIKET[t]}</span>'


def tablo(basliklar, satirlar, sinif="", ilk_th=True):
    h = "".join(f"<th scope='col'>{b}</th>" for b in basliklar)
    g = ""
    for s in satirlar:
        g += "<tr>"
        for i, (b, x) in enumerate(zip(basliklar, s)):
            g += f"<th scope='row'>{x}</th>" if (i == 0 and ilk_th) else f"<td data-b='{b}'>{x}</td>"
        g += "</tr>"
    return f'<div class="kaydir"><table class="tb {sinif}"><thead><tr>{h}</tr></thead><tbody>{g}</tbody></table></div>'


def aralik(a, z):
    a, z = date.fromisoformat(a), date.fromisoformat(z)
    assert a.weekday() < 5 and z.weekday() < 5 and a < z and a.month == z.month, (a, z)
    return f"{a.day}-{z.day} {AY[a.month]}"


def yazdir(hedef, ad):
    return f'<button type="button" class="dg" data-yazdir="{hedef}">{ad}</button>'


# ------------------------------------------------------------------ parçalar
def ozet():
    return "<dl class='ozet'>" + "".join(f"<div><dt>{s}</dt><dd>{c}</dd></div>" for s, c in I.OZET) + "</dl>"


def gorevler():
    return "<div class='gorevler'>" + "".join(
        f"<article><h3>{a}</h3><p class='alt'>{o}</p><ul>{''.join(f'<li>{m}</li>' for m in ms)}</ul><p class='dayanak'>Dayanak: {d}</p></article>"
        for a, o, ms, d in I.GOREVLER) + "</div>"


def nezaman():
    h = ""
    for grup, ss in I.NEZAMAN:
        h += f"<tbody><tr class='grup'><th colspan='4' scope='rowgroup'>{grup}</th></tr>"
        for ad, ne, e, d in ss:
            h += f"<tr><th scope='row'>{ad}</th><td>{ne}</td><td>{etiket(e)}</td><td class='day'>{d}</td></tr>"
        h += "</tbody>"
    return ("<div class='kaydir'><table class='tb nz'><thead><tr><th scope='col'>İş</th><th scope='col'>Ne yapılır, ne zaman</th>"
            "<th scope='col'>Bağlayıcılık</th><th scope='col'>Dayanak</th></tr></thead>" + h + "</table></div>")


def izgara():
    ad = {"1": "Ana tarama", "2": "Ara kontrol", "T": "Telafi", "*": "Yapılır"}
    h = "<thead><tr><th scope='col'>2027</th>" + "".join(f"<th scope='col'>{a}</th>" for a in I.AYLAR) + "</tr></thead>"
    for grup, ss in I.IZGARA:
        h += f"<tbody><tr class='grup'><th colspan='13' scope='rowgroup'>{grup}</th></tr>"
        for a, m in ss:
            h += f"<tr><th scope='row'>{a}</th>"
            for i in range(1, 13):
                k = m.get(i)
                yazi = "" if k is None else ("●" if k == "*" else k)
                h += f"<td>{f'<span class=c{ord(k)} title=&quot;{ad[k]}&quot;>{yazi}</span>'.replace('&quot;', chr(34)) if k else ''}</td>"
            h += "</tr>"
        h += "</tbody>"
    return ("<div class='kaydir'><table class='izgara'>" + h + "</table></div>"
            "<p class='aciklama'><span class='c49'>1</span> Yıllık ana tarama <span class='c50'>2</span> Altıncı ay ara kontrolü "
            "<span class='c84'>T</span> Gelemeyenler için telafi <span class='c42'>●</span> Kurum işi</p>")


def aylik():
    return tablo(["Ay", "Tarama günleri", "Kimler", "Masa işleri", "Dikkat"],
                 [(a, " ve ".join(aralik(*x) for x in t), k, m, d) for a, t, k, m, d in I.AYLIK], "ay")


def akislar():
    sec = "<div class='sekme' role='group' aria-label='İş akışları'>" + "".join(
        f"<a href='#akis-{k}'>{b}</a>" for k, b, _, _ in I.AKIS) + "</div>"
    for k, b, alt, adimlar in I.AKIS:
        h = "<li class='bas-satir' aria-hidden='true'><span>Sorumlu</span><span>İş akışı</span><span>Süre ve kayıt</span></li>"
        for i, (t, m, kim, sure, yan) in enumerate(adimlar):
            son = i == len(adimlar) - 1
            y = (f"<div class='yan'><span class='yl'>{yan[0]}</span><div class='yk'>{yan[1]}</div></div>") if yan else ""
            ok = "" if son else f"<div class='ok'><span>{('<b>' + yan[2] + '</b>') if yan else ''}</span></div>"
            h += (f"<li class='adim t-{t}{' ilk' if i == 0 else ''}{' sonuncu' if son else ''}'><div class='kim'>{kim}</div>"
                  f"<div class='orta-s'><div class='satir'><div class='ana'><div class='sekil'>{m}</div></div>{y}</div>{ok}</div>"
                  f"<div class='sure'>{sure}</div></li>")
        sec += (f"<article class='akis-k' id='akis-{k}'><header><div><h3>{b}</h3><p class='alt'>{alt}</p></div>"
                f"{yazdir('akis-' + k, 'Şemayı yazdır')}</header><ol class='akis'>{h}</ol></article>")
    return sec


def yazilar():
    h = "<div class='sekme' role='group' aria-label='Yazı örnekleri'>" + "".join(
        f"<a href='#yazi-{k}'>{b}</a>" for k, b, _, _ in I.YAZILAR) + "</div>"
    for k, b, alt, m in I.YAZILAR:
        m, _, ipucu = m.partition('<!--not-->')   # not, kâğıdın dışında kalır; basılmaz, kopyalanmaz
        h += (f"<article class='yazi-k' id='yazi-{k}'><header><div><h3>{b}</h3><p class='alt'>{alt}</p></div><div class='dgs'>"
              f"<button type='button' class='dg' data-kopyala='kagit-{k}'>Kopyala</button>{yazdir('kagit-' + k, 'Yazdır')}</div></header>"
              f"<div class='kagit' id='kagit-{k}' contenteditable='true' spellcheck='false' role='textbox' aria-multiline='true' aria-label='{b}'>{m}</div>{ipucu}</article>")
    return h


def matris():
    ad = {"Z": "Mevzuat açıkça ister", "Ö": "Rehber veya hastane planında var", "H": "Hekim gerek görürse", "": ""}
    h = "<thead><tr><th scope='col'>Birim</th>" + "".join(f"<th scope='col'>{c}</th>" for c in T.SUTUN) + "</tr></thead><tbody>"
    for k in T.KART:
        h += f"<tr><th scope='row'>{k[0]}</th>" + "".join(
            f"<td>{f'<span class=m{ {chr(90): chr(122), chr(214): chr(111), chr(72): chr(104)}[k[-1][c]] } title={chr(34)}{ad[k[-1][c]]}{chr(34)}>{k[-1][c]}</span>' if k[-1][c] else ''}</td>" for c in T.SUTUN) + "</tr>"
    return ("<div class='kaydir'><table class='izgara matris'>" + h + "</tbody></table></div>"
            "<p class='aciklama'><span class='mz'>Z</span> Mevzuat açıkça istiyor (radyasyon, ekran, 85 dB(A) üstü gürültü) <span class='mo'>Ö</span> Resmî rehberde, dernek önerisinde veya hastane planında var "
            "<span class='mh'>H</span> Hekim gerek görürse; bu taslağın önerisi. Boş: rutin gerekmez</p>")


def kartlar():
    h = ""
    for k in T.KART:
        h += (f"<article class='bk'><h4>{k[0]}</h4><p class='alt'>Risk: {k[1]}</p><dl>"
              + "".join(f"<dt>{a}</dt><dd>{x}</dd>" for a, x in zip(T.ALAN, k[2:10])) + "</dl></article>")
    return f"<div class='bks' id='birim-kartlari'>{h}</div>"


def numarali(xs):
    return "<ol class='bsm'>" + "".join(f"<li><b>{a}.</b> {m}</li>" for a, m in xs) + "</ol>"


def liste(xs, s=""):
    return f"<ul class='{s}'>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


L = I.L
BOLUMLER = [
    ("ozet", "Özet", "Kısa yanıtlar", ozet()),
    ("birim", "Birim nedir", "Çalışan sağlığı birimi nedir, kimlerden oluşur?", f"""
<p>Hastanede “çalışan sağlığı” denince birbirine karışan beş yapı vardır. Küçük bir hastanede aynı kişiler birkaçında birden görev alabilir; önemli olan kimin neyden sorumlu olduğunun yazılı olmasıdır.</p>
{tablo(["Yapı", "Kimler", "İşi", "Dayanak"], I.YAPILAR)}
<div class="not"><p><b>Kamu hastanesinde işyeri hekimi zorunlu mu?</b> Evet. Çalışma Bakanlığı, başka erteleme yapılmadığı için yükümlülüğün 31.12.2024 itibarıyla kamuda da başladığını yazıyor ({L('sss')}). Anayasa Mahkemesi de erteleme ibaresini iptal etti ({L('aym')}).</p>
<p><b>Tehlike sınıfı değişti mi?</b> Hayır. Hastanelerin “çok tehlikeli” sınıftan düşürülmesi önerisi Şubat 2026’da Komisyonda reddedildi ({L('tehlikeh')}); 1 Nisan 2026 tebliğinde de hastane kodu yer almıyor ({L('tehlike')}).</p></div>
<div class="hesap" id="hesap"><h3>Hastaneniz için zorunlu süreler</h3>
<p><label for="kisi">Kendi personel sayınız</label> <input id="kisi" type="number" min="10" max="5000" value="230" inputmode="numeric"></p>
<dl id="hesap-sonuc"></dl>
<p class="kucuk">Çok tehlikeli sınıf katsayıları: {L('hekim', 'md.12, 19')}, {L('igu', 'md.12')}, {L('6331', 'md.20, 22')}. Yüklenici firma çalışanları kendi işverenlerinin sayısına girer. Tam süreli işyeri hekimi varsa ayrıca sağlık personeli görevlendirmek zorunlu değildir.</p></div>"""),
    ("gorevler", "Görevler", "Kim ne yapar?", gorevler()),
    ("nezaman", "Ne zaman ne yapılır", "Ne, ne zaman yapılmalı; dayanağı ne?", f"""
<p>Her satırdaki etiket, işin ne kadar bağlayıcı olduğunu gösterir. {etiket('yasal')} kanun veya yönetmelik hükmüdür. {etiket('sks')} Sağlıkta Kalite Standartları ölçütüdür. {etiket('rehber')} Bakanlık rehberi, şeması veya genelgesidir. {etiket('oneri')} hastane örneklerinden veya bu taslaktan gelir.</p>
{nezaman()}"""),
    ("takvim", "2027 takvimi", "2027 çalışma takvimi", f"""
<p>Grupların sırası Viranşehir Devlet Hastanesi’nin 2026 takviminden esinlenerek küçük bir hastaneye uyarlandı. Aynı birimden herkes aynı hafta çağrılmaz; her gün birkaç kişi alınır.</p>
<div class="not uyari"><p><b>Yasal süre kişiye göre işler.</b> Grup ayı yalnız düzen içindir. Bir kişinin son muayenesinin üzerinden 12 ay geçecekse, grubunun ayını beklemeden çağırın.</p></div>
<div id="takvim-izgara"><h3>Yıllık görünüm</h3>{izgara()}</div>
<div id="takvim-ay"><h3>Ay ay iş planı</h3>{aylik()}</div>
<h3>Haftalık düzen</h3>{tablo(["Gün", "Yapılacak iş"], I.HAFTA, "hf")}
<p>{yazdir('takvim', 'Takvimi yazdır')}</p>"""),
    ("akis", "İş akış şemaları", "İş akış şemaları", f"<p>Sekiz şema var. Altıgenler karar noktasıdır. Yan yol sağa ayrılır, ana yol aşağı devam eder.</p>{akislar()}"),
    ("tarama", "Birim birim tarama", "Hangi birime hangi tetkik?", f"""
<div class="not uyari"><p><b>Bu tablo bir taslaktır.</b> Mevzuat tek tek tetkik saymaz. Listeyi işyeri hekimi, hastanenin risk değerlendirmesine göre belirler ve imzalar. Tablo {L('ktu')}, {L('viransehir')} ve {L('klimik')} karşılaştırılarak hazırlandı. Gebelere akciğer filmi istenmez.</p></div>
<h3>Özet çizelge</h3>{matris()}
<h3>Birim kartları</h3>
<p>Kan ve idrar satırı doğrudan HBYS’de tetkik paketi olarak tanımlanabilir; hekim onayından sonra her birim için bir paket açtırın. İşe girişte Anti-HBc, kızamık, kızamıkçık ve suçiçeği bağışıklığı da bir kez eklenir. Anti-HBs 10 ve üzeri belgelenmişse hepatit B testleri her yıl tekrarlanmaz. {yazdir('birim-kartlari', 'Birim kartlarını yazdır')}</p>
{kartlar()}
<h3>Sonuç bozuk çıkarsa ilk kim bakar?</h3>
{tablo(["Bulgu", "İlk hekim", "Sonraki adım"], T.SAPMA)}
<h3>Aşılar</h3>
<p>Şema {L('asi')} sayfasındandır. Çalışan aşıyı reddedebilir; red kaydı alınır.</p>
{tablo(["Aşı", "Önce bakılan", "Şema", "Sonrası"], I.ASILAR)}"""),
    ("eksikler", "İzinli, raporlu, eksik", "İzinli, raporlu ve eksik kalan personel nasıl izlenir?", f"""
<p>“Gelmedi” tek bir durum değildir. Önce nedenini kodlayın; ne yapacağınız ve ne kadar bekleyeceğiniz koda göre değişir. İzinli veya raporlu kişi uymayan personel sayılmaz.</p>
<h3>Durum kodları</h3>
{tablo(["Kod", "Durum", "Ne yaparsınız", "Süre (öneri)", "Eksik sayılır mı?"], S.KODLAR, "kd")}
<h3>Eksik kapanana kadar zaman çizelgesi</h3>
{tablo(["Zaman", "Yapılacak", "Kim"], S.BASAMAK, "hf")}
<div class="not uyari"><p><b>12 ay sınırı izinle durmaz.</b> Kişi çalışmaya döndüğünde son muayenesinin üzerinden bir yıl geçmişse ilk iş muayenedir. Bu yüzden çağrıyı 11. ayda başlatın.</p></div>
<h3>Karışmaması için beş kural</h3>
{liste(S.EKSIK_KURAL)}
<p>Akış: <a href="#akis-eksik">eksik kalan muayenenin tamamlanması</a>. Boş çizelge: <a href="#yazi-cizelge">örnek 13</a>.</p>"""),
    ("sahada", "Hekim ve uzman yokken", "İşyeri hekimi, uzman ve yönetici desteği yokken ne yapılır?", f"""
<p class="giris">Küçük ilçe hastanelerinde sık görülen tablo: işyeri hekimi yok, üç ayrı uzman muayeneyi bölüşüyor, göz-cildiye-KBB için il merkezine gidiliyor, yönetim “işi hallet” diyor. Aşağıda her biri için bugün yapılabilecek ve kalıcı çözüm var.</p>
<h3>1. İşyeri hekimi yok: kim neyi imzalayabilir?</h3>
{tablo(["İş", "Dahiliye, enfeksiyon, aile hekimliği uzmanı", "İşyeri hekimi", "Hemşire veya birim sorumlusu"], S.IMZA)}
<div class="not"><p>Üç hekimin yaptığı muayene hastalığı yakalar ve dosyayı oluşturur, bu yüzden sürmelidir. Ama kanundaki işe uygunluk raporunun yerine geçmez ({L('6331', 'md.15')}; {L('gozetim', 'EK-2 formu')}). Bu eksik size değil işverene aittir; yazıyla bildirin.</p></div>
<h3>Üç hekim karışık bakıyorsa iş bölümü</h3>
{tablo(["Kim", "Rolü", "Baktığı"], S.BOLUSUM)}
<p>Kural basittir: tek form, tek gün, tek dosya. Form aile hekimliği uzmanında başlar; sapma varsa ilgili uzmana gider ve yine ona döner. Haftalık sırayla değil, işe göre bölüşün.</p>
<h3>İşyeri hekimi bulmanın dört yolu</h3>
{tablo(["Yol", "Nasıl", "Bilmeniz gereken", "Dayanak"], S.HEKIM_YOL)}
<p>Yazı hazır: <a href="#yazi-hekim">örnek 10</a>.</p>
<h3>2. Göz, cildiye, KBB yok: gerçekten kim gitmeli?</h3>
<p>“Herkes üç branşa gitsin” kuralı mevzuatta yok. Radyasyon formu ve muayene formu, bu bakının büyük kısmını muayene eden hekime bırakıyor.</p>
{tablo(["Branş", "Kural ne istiyor", "Hastanede nasıl yapılır", "Sevk edilecek kişi", "Dayanak"], S.BRANS)}
<h3>3. İlçe uzak, randevu yok: sırayla beş yol</h3>
{tablo(["Sıra", "Yol", "Nasıl"], S.UZAK, "hf")}
<div class="not"><p>Sevk edilen kişi o gün görevli sayılmalıdır. Taramanın masrafı ve ona bağlı ek masraf işverene aittir, çalışana yansıtılamaz ({L('6331', 'md.15/4')}). Yol giderinin hangi usulle ödeneceğini mali hizmetlere sorun. Yazılar: <a href="#yazi-uzman">örnek 11</a>, <a href="#yazi-sevk">örnek 12</a>.</p></div>
<h3>4. Başhekim yok, müdürler “işi hallet” diyor</h3>
<p>Önce işi üçe ayırın. Yönetimin imzası gereken işi siz halledemezsiniz; hallettiğinizi varsaymak sorumluluğu size kaydırır.</p>
{tablo(["Konu", "Sizin işiniz", "Hekimin işi", "Yönetimin işi"], S.KIMIN_ISI)}
{numarali(S.HALLET)}
<h3>Müdüre söylenecek üç cümle</h3>
{liste(S.SOZ)}
<p>Akış: <a href="#akis-yonetim">yönetimden karar çıkmadığında</a>.</p>
<h3>5. Diğer sorunlar ve çözümleri</h3>
{tablo(["Sorun", "Bu hafta", "Kalıcı çözüm", "Yazı"], S.SORUN)}"""),
    ("uymayan", "Uymayan personel", "Muayeneye gelmeyen, tetkik yaptırmayan personel", f"""
<p class="giris">İki kural aynı anda geçerlidir. Çalışanın rızası olmadan muayene ve tetkik yapılamaz; periyodik muayenesi yapılmayan çalışan da işe devam ettirilemez ({L('sss', 'soru 19')}). Çözüm zorlamak değil, her adımı yazılı yürütmektir.</p>
<h3>Önce hangi durum olduğunu ayırın</h3>
{tablo(["Durum", "Ne yapılır", "Disiplin konusu olur mu?"], I.DURUMLAR)}
<p>Basamakların tamamı <a href="#akis-gelmeyen">gelmeyen personel iş akışında</a>, yazı metinleri <a href="#yazilar">örnek yazılarda</a>.</p>
<div class="iki"><div class="kart iyi"><h3>Yapın</h3>{liste(I.YAPILIR)}</div><div class="kart kotu"><h3>Yapmayın</h3>{liste(I.YAPILMAZ)}</div></div>
<h3>Personelin statüsüne göre izlenecek yol</h3>
{tablo(["Statü", "Uygulanacak kural", "Pratikte"], I.STATU)}
<h3>Memurlarda disiplin süreleri</h3>
{tablo(["Aşama", "Süre", "Dayanak"], I.SURELER, "sr")}
<div class="not"><p>Bir aylık süre kaçarsa ceza verilemez. Bu yüzden yazılı davetin son gününü ve durumun disiplin amirine ulaştığı günü mutlaka kaydedin.</p></div>
<h3>Disiplin amirine yazmadan önce kendi dosyanızı kontrol edin</h3>
{liste(I.KONTROL, 'tik')}
<div class="not"><p><b>En etkili adım:</b> muayeneye katılma kuralını hastanenin iç yönergesine yazmak. 6331 md.19 çalışanın genel yükümlülüğünü düzenler, muayeneye katılmayı adıyla saymaz. Emirdağ Devlet Hastanesi ve Erciyes Üniversitesi bunu kendi yönergesine açıkça yazmış. Hazır madde: <a href="#yazi-yonerge">örnek 8</a>.</p></div>"""),
    ("yazilar", "Örnek yazılar", "Doldurulabilir örnek yazılar", f"""
<p>Metinlerin içine tıklayıp yazabilirsiniz. Köşeli parantezli alanları doldurun, sonra yazdırın veya kopyalayıp Word’e yapıştırın. Yazdıklarınız bu dosyaya kaydedilmez; sayfayı kapatınca silinir.</p>{yazilar()}"""),
    ("ornekler", "Hastane örnekleri", "Başka hastaneler ve kurumlar ne yapıyor?",
     tablo(["Kurum", "Uygulama", "Buradan alınacak", "Kaynak"], [(a, u, d, k) for a, k, u, d in I.ORNEKLER])),
    ("mevzuat", "Mevzuat ve kaynaklar", "Mevzuat ve kaynaklar", f"""
<p>Bağlantılar {I.GUNCEL} tarihinde kontrol edildi. Mevzuat değişebilir; işlem yapmadan önce güncel metne bakın.</p>
{tablo(["Kaynak", "Bakılacak yer", "Konusu"], [(L(k), m or "Tümü", n) for k, m, n in I.MEVZUAT])}"""),
    ("teyit", "Teyit edilecekler", "Kullanmadan önce teyit edilecekler",
     "<dl class='ozet'>" + "".join(f"<div><dt>{a}</dt><dd>{m}</dd></div>" for a, m in I.TEYIT) + "</dl>"),
]

CSS = (KOK / "stil.css").read_text(encoding="utf-8")
JS = (KOK / "betik.js").read_text(encoding="utf-8")


def sayfa():
    nav = "".join(f'<a href="#{i}">{k}</a>' for i, k, _, _ in BOLUMLER)
    ana = "".join(f'<section id="{i}"><h2>{b}</h2>{h}</section>' for i, _, b, h in BOLUMLER)
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Çalışan Sağlığı Birimi Rehberi</title><style>{CSS}</style></head><body>
<a class="atla" href="#ozet">İçeriğe geç</a>
<header class="ust"><div><h1>Çalışan Sağlığı Birimi Rehberi</h1>
<p>Kamu hastaneleri için görevler, iş akışları, 2027 takvimi ve taramaya uymayan personelde izlenecek yol</p></div>
<div class="ust-sag"><span>Taslak, {I.GUNCEL}</span><button type="button" class="dg" id="hepsi">Tümünü yazdır</button></div></header>
<div class="govde"><nav aria-label="Bölümler"><details id="menu" open><summary>Bölümler</summary><div>{nav}</div></details></nav>
<main>{ana}<footer><p>Bu belge bilgilendirme amaçlı bir taslaktır; hukuki görüş yerine geçmez. Tıbbi kararı işyeri hekimi, disiplin kararını yetkili amir verir.</p></footer></main></div>
<div id="baski" aria-hidden="true"></div><div id="bildirim" role="status" aria-live="polite"></div>
<script>{JS}</script></body></html>"""


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    h = sayfa()
    (KOK / AD).write_text(h, encoding="utf-8")
    print("yazıldı:", KOK / AD, len(h) // 1024, "KB")
    if "--yayin" in sys.argv:
        shutil.copy2(KOK / AD, KOK.parent / "Uygulamalar" / AD)
        print("kopyalandı: Uygulamalar")
