# Çalışan Sağlığı Birimi Rehberi

Kamu hastanelerinde çalışan sağlığı birimini yürütenler için tek dosyalık Türkçe rehber. İnternetsiz açılır, yazdırılabilir, bilgisayarda kayıt tutmaz.

**İnternetten açmak için:** https://halilbayhann.github.io/calisan-sagligi-birimi/

**İnternetsiz kullanmak için:** `Çalışan Sağlığı Birimi Rehberi.html` dosyasını indirip çift tıklayın.

> Bu belge bir taslaktır. Tetkik listesini hastanenin işyeri hekimi, hukuki adımları kurumun hukuk birimi onaylamalıdır. Kesinleşmeyen konular rehberin "Kullanmadan önce teyit edilecekler" bölümündedir.

## İçindekiler

- Birimin yapısı, görev dağılımı ve zorunlu hizmet süresi hesabı
- Ne, ne zaman yapılmalı: yasal dayanağıyla birlikte
- 2027 çalışma takvimi
- 8 iş akış şeması
- 22 birim için ayrı tetkik kartı (hemogram, AST, ALT, üre, kreatinin, seroloji, film, işitme ve diğerleri)
- İzinli, raporlu ve eksik kalan personelin takibi
- İşyeri hekimi, uzman veya yönetici desteği yokken izlenecek yol
- Muayeneye gelmeyen veya tetkik yaptırmayan personel için adımlar
- 13 doldurulabilir örnek yazı ve form
- Mevzuat ve kaynak listesi

Kişi adları uydurmadır; kurum alanları boş bırakılmıştır.

## Rehberi değiştirmek

HTML dosyası elle düzenlenmez, aşağıdaki dosyalardan üretilir. Python 3 yeterlidir.

| Dosya | İçeriği |
|---|---|
| `icerik.py` | Genel metinler, takvim, akışlar, 1–8 numaralı yazılar, kaynaklar |
| `birimler.py` | Birim tetkik kartları ve özet çizelge |
| `sahada.py` | Eksik takibi, hekim ve uzman yokken yol, 9–13 numaralı yazılar |
| `stil.css`, `betik.js` | Görünüm, baskı düzeni, düğmeler |
| `derle.py` | Hepsini tek HTML dosyasında birleştirir |

```
python derle.py
```

`python derle.py --yayin` ayrıca dosyayı bir üst klasördeki `Uygulamalar` klasörüne kopyalar; bu klasör önceden bulunmalıdır.

## Test

Windows'ta Microsoft Edge ve `pip install pymupdf` gerekir. Üç parça aynı anda koşturulabilir:

```
python test/test.py cikti islev
python test/test.py cikti baski
python test/test.py cikti resim
```
