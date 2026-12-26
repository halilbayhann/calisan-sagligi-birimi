# -*- coding: utf-8 -*-
"""Başsız Edge ile işlev, taşma ve baskı denetimi. Kullanım: python test/test.py <çıktı klasörü> [islev|baski|resim]; üç parça aynı anda koşturulabilir."""
import base64, re, sys, tempfile, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
from cdp import Tarayici
KOK = Path(__file__).resolve().parent.parent
HTML = KOK / "Çalışan Sağlığı Birimi Rehberi.html"
BOLUM = sys.argv[2] if len(sys.argv) > 2 else "hepsi"   # islev | baski | resim | hepsi
CIK = Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()); CIK.mkdir(parents=True, exist_ok=True)
sonuc = []
def ok(ad, k, ek=""):
    sonuc.append(bool(k)); print("GEÇTİ " if k else "KALDI ", ad, ek if not k else "")

h = HTML.read_text(encoding="utf-8")
idler = re.findall(r'\sid="([^"]+)"|\sid=\'([^\']+)\'', h); idler = [a or b for a, b in idler]
ok("kimlikler tekil", len(idler) == len(set(idler)), [i for i in idler if idler.count(i) > 1])
hedef = set(re.findall(r'''href=["']#([^"']+)''', h)); ok("iç bağlantılar dolu", hedef <= set(idler), hedef - set(idler))
ok("bozuk karakter yok", "\ufffd" not in h and "Ã" not in h)
ok("dış kaynak yüklenmiyor", not re.search(r'<(script|img|link|iframe)[^>]+(src|href)=["\']http', h))
ok("gerçek kurum adı yok", "Sason" not in h)

t = Tarayici(CIK / f"profil-{BOLUM}")
try:
    t.call("Page.enable"); t.call("Runtime.enable")
    def boyut(w, hh, mob=False):
        t.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": hh, "deviceScaleFactor": 1, "mobile": mob})
    def resim(ad, sec=None):
        p = {"format": "png"}
        if sec:
            r = t.js(f"(()=>{{const r=document.querySelector({sec!r}).getBoundingClientRect();return [r.x+scrollX,r.y+scrollY,r.width,r.height]}})()")
            p.update(captureBeyondViewport=True, clip={"x": max(0, r[0] - 8), "y": r[1] - 8, "width": r[2] + 16, "height": min(r[3] + 16, 3200), "scale": 1})
        (CIK / f"{ad}.png").write_bytes(base64.b64decode(t.call("Page.captureScreenshot", p)["data"]))
    def pdf(ad):
        (CIK / f"{ad}.pdf").write_bytes(base64.b64decode(t.call("Page.printToPDF", {"preferCSSPageSize": True, "printBackground": False})["data"]))
    boyut(1280, 900)
    t.call("Page.navigate", {"url": HTML.as_uri()})
    son = time.time() + 20   # sabit bekleme yerine: sayfa yüklenip betik hesabı yazana kadar bekle
    while time.time() < son:
        try:
            if t.js("document.readyState==='complete'&&!!document.querySelector('#hesap-sonuc')&&document.querySelector('#hesap-sonuc').innerText.length>20"): break
        except RuntimeError: pass
        time.sleep(.1)
    else: raise TimeoutError("sayfa 20 saniyede hazır olmadı")
    t.js("document.documentElement.style.scrollBehavior='auto'")
    TASMA = """(()=>{const w=document.documentElement.clientWidth,o=[];
      document.querySelectorAll('main *,header *').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||e.closest('.kaydir'))return;
        if(r.right>w+1||r.left<-1&&!e.closest('.tb'))o.push(e.className||e.tagName)});
      document.querySelectorAll('.sekil,.yk,.dg,.sekme a,.et').forEach(e=>{if(e.scrollWidth>e.clientWidth+2&&e.clientWidth)o.push('iç:'+e.textContent.slice(0,30))});
      return [document.documentElement.scrollWidth-w,[...new Set(o)].slice(0,6)]})()"""
    BASLIK = "[...document.querySelectorAll('.matris thead th')].filter(h=>h.scrollWidth>h.clientWidth+1).map(h=>h.textContent)"
    for w, mob in () if BOLUM in ("baski", "resim") else ((1280, False), (1000, False), (820, True), (390, True), (340, True)):
        boyut(w, 900, mob); time.sleep(.25); r = t.js(TASMA); ok(f"taşma yok {w}px", r[0] <= 0 and not r[1], r)
        v = t.js(BASLIK); ok(f"çizelge başlıkları sığıyor {w}px", not v, v)
    boyut(1280, 900); time.sleep(.2)
    v = t.js("document.querySelector('#hesap-sonuc').innerText")
    ok("hesap 230 kişi", "57 saat 30 dk" in v and "153 saat 20 dk" in v and "3 kişi" in v and "Yaklaşık 5" in v, v)
    v = t.js("(()=>{const k=document.querySelector('#kisi');k.value=49;k.dispatchEvent(new Event('input'));const a=document.querySelector('#hesap-sonuc').innerText;k.value=250;k.dispatchEvent(new Event('input'));const b=document.querySelector('#hesap-sonuc').innerText;k.value='';k.dispatchEvent(new Event('input'));const c=document.querySelector('#hesap-sonuc').innerText;k.value=230;k.dispatchEvent(new Event('input'));return [a,b,c]})()")
    ok("hesap sınırları", "Zorunlu değil" in v[0] and "8 saat 10 dk" in v[0] and "83 saat 20 dk" in v[1] and "1 tam gün uzman" in v[1] and "Uyarı" in v[2], v)
    ok("notlar kâğıt dışında", t.js("document.querySelectorAll('.yazi-k>.kucuk').length") == 4)
    ok("sayılar", t.js("[document.querySelectorAll('.akis-k').length,document.querySelectorAll('.yazi-k').length,document.querySelectorAll('main>section').length].join()") == "8,13,14")
    v = t.js("[...document.querySelectorAll('.bk')].filter(k=>!['AST','ALT','üre','kreatinin','Hemogram'].every(x=>k.textContent.includes(x))).map(k=>k.querySelector('h4').textContent)")
    ok("her birim kartında temel kanlar", not v and t.js("document.querySelectorAll('.bk').length") == 22, v)
    ok("yazı numaraları sıralı", t.js("[...document.querySelectorAll('.yazi-k h3')].every((h,i)=>h.textContent.startsWith((i+1)+'. '))"))
    t.js("window.print=()=>{window.__b=document.body.className+'|'+document.querySelector('#baski').innerText}")
    t.js("document.querySelector('#kagit-davet .bos').textContent='DENEME YAZISI';document.querySelector('[data-yazdir=kagit-davet]').click()")
    v = t.js("window.__b"); ok("tek yazı baskısı düzenlemeyi içeriyor", v.startswith("tek|") and "DENEME YAZISI" in v, v[:80])
    if BOLUM in ("baski", "hepsi"): pdf("yazi")
    t.js("window.dispatchEvent(new Event('afterprint'))")
    ok("baskı sonrası temiz", t.js("document.body.className===''&&!document.querySelector('#baski').innerHTML"))
    t.call("Page.bringToFront"); r = t.js("(()=>{const b=document.querySelector('[data-kopyala=kagit-tutanak]');b.scrollIntoView({block:'center'});const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
    for tur in ("mousePressed", "mouseReleased"):   # panoya yazma gerçek tıklama ister
        t.call("Input.dispatchMouseEvent", {"type": tur, "x": r[0], "y": r[1], "button": "left", "clickCount": 1})
    time.sleep(.5)
    v = t.js("document.querySelector('#bildirim').textContent"); ok("kopyala düğmesi", v == "Metin kopyalandı", v)
    if BOLUM == "islev": raise StopIteration
    if BOLUM != "resim":
     for k in ("akis-gelmeyen", "akis-yaralanma", "akis-eksik", "akis-yonetim", "birim-kartlari", "kagit-cizelge", "kagit-durum"):
        t.js(f"document.querySelector('[data-yazdir={k}]').click()"); pdf(k); t.js("window.dispatchEvent(new Event('afterprint'))")
     t.js("document.querySelector('[data-yazdir=takvim]').click()"); pdf("takvim"); t.js("window.dispatchEvent(new Event('afterprint'))")
     pdf("tumu")
     import pymupdf
     s = [p.get_text() for p in pymupdf.open(CIK / "tumu.pdf")]
     ok("az dolu baskı sayfası yok", all(len(x) > 500 for x in s), [(i + 1, len(x)) for i, x in enumerate(s) if len(x) <= 500])
     ok("çizelge açıklaması aynı sayfada", any("Özet çizelge" in x and "Mevzuat açıkça istiyor" in x for x in s))
     print("       baskı", len(s), "sayfa")
    if BOLUM == "baski": raise StopIteration
    resim("ust"); resim("akis", "#akis-gelmeyen"); resim("akis2", "#akis-yaralanma"); resim("takvim", "#takvim"); resim("nezaman", "#nezaman")
    resim("uymayan", "#uymayan"); resim("tarama", "#tarama"); resim("kartlar", "#birim-kartlari"); resim("eksikler", "#eksikler"); resim("sahada", "#sahada"); resim("cizelge", "#yazi-cizelge"); resim("eksik", "#akis-eksik")
    boyut(390, 844, True); time.sleep(.3); t.js("scrollTo(0,0)"); resim("m_ust"); resim("m_akis", "#akis-gelmeyen"); resim("m_eksikler", "#eksikler"); resim("m_tarama", "#tarama")
except StopIteration:
    pass
finally:
    t.kapat()
print(f"{sum(sonuc)}/{len(sonuc)} geçti; çıktı: {CIK}")
sys.exit(0 if all(sonuc) else 1)
