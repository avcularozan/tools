# dual-source-lookup: Excel listesini iki kaynaktan sorgulayıp birleştirme

Copilot CLI'a, Excel'deki kayıt listesini bir MCP'den (Kaynak A) ve bir veritabanından
(Kaynak B) sorgulayıp tek Excel'de karşılaştıran, tekrar kullanılabilir bir skill
kurduran prompt.

**Ön koşullar:**

- Kaynak A'nın MCP sunucusu Copilot CLI'da tanımlı olmalı.
- Kaynak B'ye salt okunur yetkili bir kullanıcıyla erişim olmalı.
- Deneme için 3-5 kayıtlık bir Excel hazır olmalı.

**Kullanım:** GİRDİLER bölümündeki `<...>` alanlarını doldur, sonra prompt'u Copilot
CLI'a ver. Doldurulmuş hali repoya koyma. Prompt yalnızca PHASE 1'i yaptırıp bekletir;
sonucu inceledikten sonra PHASE 2'yi, o da başarılıysa PHASE 3'ü ayrıca iste.

## Karar: skill mi, agent mı?

**Skill + script.** Adımlar sabit ve her çalışmada aynı; ayrı bir agent'ın vereceği
karar yok.

| Seçenek | Artısı | Eksisi | Sonuç |
|---|---|---|---|
| Skill + script | Tekrarlanabilir, bakımı kolay, eşleştirme kesin kurallı | MCP çıktısı büyükse bağlamı doldurabilir | Seçildi |
| Yalnızca agent | Ayrı bağlamda çalışır | Akış her seferinde yeniden yorumlanır | Elendi |
| Skill + agent | Büyük MCP çıktısını ana bağlamdan ayırır | Fazladan parça ve hata noktası | Yalnızca aşağıdaki durumda |

Paralel sorgu tek başına agent gerektirmez: DB script'i arka planda çalışırken MCP
çağrıları sürer. MCP sonucu dosyaya yazamıyor ve büyük JSON'u doğrudan sohbete
döndürüyorsa Kaynak A sorgusu bir agent'a verilebilir.

## Akış

| Adım | Sorumlu | Girdi | Çıktı |
|---|---|---|---|
| 1. Hazırlık | script | Excel | `keys.json`, `batches/` |
| 2a. Kaynak A sorgusu | model + MCP | `batches/` | `source-a/*.json` |
| 2b. Kaynak B sorgusu (2a ile paralel) | script | `keys.json` | `source-b/*.json` |
| 3. Birleştirme | script | `keys.json` ve iki kaynağın sonuçları | `result.xlsx` |
| 4. Doğrulama | script | `keys.json`, `result.xlsx` | sayı özeti |

## Prompt

```text
Excel'deki kayıt listesini iki kaynaktan sorgulayıp sonuçları tek Excel'de birleştiren,
tekrar kullanılabilir bir Copilot Skill oluşturmanı istiyorum.

Skill name: dual-source-lookup

GİRDİLER

- Örnek Excel: <excel-yolu>
- Kaydı tanımlayan sütun(lar): <anahtar-sütunlar>
- Kaynak A (MCP) sunucusu ve araçları: <mcp-sunucu> / <mcp-araçları>
- Kaynak B (DB) erişim yöntemi: <db-erişimi>
- Kaynak B sorgusu veya tablosu: <db-sorgusu>
- Karşılaştırılacak alanlar (A alanı = B alanı): <alan-eşlemesi>
- Çalışma klasörü (repo dışında): <çalışma-klasörü>

Boş kalan veya anlaşılmayan girdiyi tahmin etme, bana sor.

MİMARİ

Skill + script kullan. Excel okuma, DB sorgusu, eşleştirme, birleştirme ve sayım işlerini
script yapsın. Sen yalnızca akışı yönet ve MCP araçlarını çağır. Ayrı bir agent ekleme;
MCP çıktısı bağlama sığmıyorsa bunu raporla ve agent önerini onayıma sun.

PHASE 1 - DISCOVERY AND DESIGN

- Copilot CLI'ın kullanıcı seviyesindeki skill klasörünü ve formatını doğrula.
- Örnek Excel'in sayfa ve sütun yapısını incele.
- MCP araçlarının tanımlarını oku: hazırlık adımı, toplu sorgu, kayıt limiti, sonucun
  dosyaya mı sohbete mi döndüğü.
- Hangi MCP araçlarının salt okunur olduğunu belirle. Emin olamadığını çağırma, bana sor.
- Makinedeki uygun script dilini belirle. Yeni kurulum gerekiyorsa önce sor.
- Dosya yapısını, batch boyutunu ve açık soruları sun.
- Bu aşamada sorgu çalıştırma ve dosya oluşturma.

PHASE 2 - BUILD AND PILOT

SKILL.md dosyasını ve şu script'leri oluştur:

1. prepare: Excel'i okur, anahtarları normalize eder, tekrar edenleri ve boş/geçersiz
   satırları raporlar, keys.json ile batch dosyalarını üretir.
2. query-b: Kaynak B'yi parametreli ve salt okunur sorgular, sonuçları source-b
   klasörüne yazar.
3. merge: İki sonucu anahtar üzerinden birleştirir, result.xlsx üretir ve sayıları doğrular.

Sorgulama:

- query-b'yi arka planda başlat, aynı sırada Kaynak A batch'lerini MCP ile sorgula.
- Her Kaynak A yanıtını değiştirmeden source-a klasörüne ayrı dosya olarak kaydet.
- Birleştirmeye iki sorgu da bittikten sonra başla.

Önce uydurma verilerle merge script'ini test et; altı durumun her birini en az bir
kayıtla doğrula. Sonra 3-5 gerçek kayıtla uçtan uca dene, özeti göster ve bekle.

PHASE 3 - FULL RUN

- Onayımdan sonra tüm listeyi çalıştır.
- Çalışmayı bir kez yarıda kesip devam ettirerek tamamlanan batch'lerin yeniden
  sorgulanmadığını doğrula.
- Yeni bir Copilot CLI oturumunda skill'in tanındığını doğrula.

SONUÇ DOSYASI

Her benzersiz anahtar için tek satır: anahtar, durum, A ve B değerleri yan yana,
farklı alanlar, hata açıklaması. Durum şunlardan biri olsun:

- eşleşti: iki kaynakta da var, karşılaştırılan alanlar aynı
- farklı: iki kaynakta da var, en az bir alan farklı
- yalnızca A
- yalnızca B
- ikisinde de yok
- sorgu hatası: kaynaklardan en az biri hata verdi veya yanıt dönmedi

Bir kaynakta aynı anahtar için birden fazla kayıt dönerse seçim yapma; "farklı" olarak
işaretle ve kayıt sayısını açıklamaya yaz.

Doğrulama:

- Benzersiz anahtar sayısı = durumların toplamı
- Excel'deki dolu satır sayısı = benzersiz anahtar + tekrar eden satır + geçersiz satır

Sayılar tutmazsa çalışmayı başarısız say ve farkı raporla.

RULES

- İki kaynakta da yalnızca sorgulama yap; kayıt ekleme, güncelleme veya silme yapma.
- Anahtarları metin olarak işle; baştaki sıfırları koru.
- "Kayıt bulunamadı" ile "sorgu hatası"nı birbirine karıştırma.
- Geçici hatada en fazla 2 kez yeniden dene. Yetki hatasında dur ve bana bildir.
- Her çalışma için ayrı klasör aç. Yarıda kalan çalışmada yalnızca eksik ve hatalı
  batch'leri sorgula.
- Orijinal Excel'i değiştirme.
- Kayıt verisini sohbete dökme; yalnızca sayıları ve dosya yollarını yaz.
- Gerçek veri, bağlantı bilgisi ve parolayı skill dosyalarına, script'lere veya log'a yazma.
  Bağlantı bilgisini environment variable'dan oku.
- Çalışma klasörünü repo içine koyma.
- Test etmediğin yetenekleri doğrulanmış gösterme.

Şimdi sadece PHASE 1'i gerçekleştir.
Sonucu Türkçe raporla ve bekle.
```
