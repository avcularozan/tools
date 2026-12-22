# auto-project-jdk: Copilot CLI'da otomatik JDK seçimi

Copilot CLI'ın her Java işleminden önce doğru JDK'yı kendiliğinden seçmesi için
kullanıcı seviyesinde kalıcı talimat ekleten prompt.

**Ön koşul:** `use-project-jdk.ps1` script'i hazır olmalı. Script'i yazdıran prompt:
[use-project-jdk.md](use-project-jdk.md).

**Kullanım:** TASK 3'teki `<proje-1>`, `<proje-2>` ve Java sürümlerini kendi projelerinle
değiştir, sonra prompt'u Copilot CLI'a ver. Script başka bir klasördeyse yolunu da güncelle.

## Prompt

```text
Oluşturduğumuz JDK Resolver scriptini artık benim manuel çalıştırmamı istemiyorum.

Script:
C:\dev\tools\use-project-jdk.ps1

Bundan sonra Java projelerinde JDK yönetimini otomatik olarak sen gerçekleştir.

TASK 1 - Persistent Instructions

Copilot CLI'ın desteklediği kullanıcı seviyesindeki global custom instructions
mekanizmasını araştır.

Mevcut instruction dosyalarını kontrol et.
Varsa mevcut kuralları koruyarak aşağıdaki davranışları ekle.

TASK 2 - Automatic JDK Resolution

Herhangi bir Java projesinde aşağıdaki işlemlerden önce doğru JDK'yı otomatik
olarak belirle:

- Java application execution
- Maven build
- Gradle build
- Unit test
- Integration test
- Debugging
- JDB connection
- Java compilation

İlgili proje dizininde aşağıdaki scripti çalıştır:

. C:\dev\tools\use-project-jdk.ps1

Kurallar:

- Mevcut projenin JDK versiyonunu varsayma.
- IntelliJ SDK yapılandırmasını dikkate al.
- Her proje için doğru JDK'yı kullan.
- Proje değiştiğinde JDK'yı yeniden değerlendir.
- Farklı terminal süreçlerinin environment değişkenlerini paylaşacağını varsayma.
- Gerektiğinde resolver ve Java komutunu aynı PowerShell process'i içerisinde çalıştır.
- JDK çözümlenemezse yanlış versiyonla devam etme.
- Global JAVA_HOME ve PATH değiştirme.
- Registry değiştirme.
- Yeni JDK kurma.
- Proje repository'lerine kişisel ayar ekleme.
- Mevcut instruction içeriklerini silme.

TASK 3 - Validation

Aşağıdaki projelerde otomatik JDK seçimini doğrula:

- <proje-1> → Java 17
- <proje-2> → Java 25

Ardından yeni bir Copilot CLI oturumunda da instruction'ın geçerli olup olmadığını
doğrula.

REPORT

- Hangi instruction dosyasını kullandın?
- Hangi kuralları ekledin?
- Tüm projelerde geçerli olacak mı?
- Yeni oturumlarda otomatik çalışacak mı?
- Manuel yapmam gereken bir işlem kaldı mı?

Türkçe raporla.
```
