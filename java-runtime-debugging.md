# java-runtime-debugging: JDB ile runtime debugging skill'i

Copilot CLI'ın, IntelliJ üzerinden çalışan local bir Java uygulamasına JDB ile bağlanıp
gerçek runtime debugging yapmasını sağlayan ve bunu tekrar kullanılabilir bir skill'e
dönüştüren prompt.

**Ön koşullar:**

- Otomatik JDK seçimi kurulmuş olmalı: [use-project-jdk.md](use-project-jdk.md) ve
  [auto-project-jdk.md](auto-project-jdk.md).
- Uygulama local'de debug portu açık şekilde çalışıyor olmalı. Port 5005 değilse
  prompt'ta değiştir.

**Kullanım:** Prompt yalnızca PHASE 1'i yaptırıp bekletir. Sonucu inceledikten sonra
PHASE 2'yi, o da başarılıysa PHASE 3'ü ayrıca iste.

## Prompt

```text
Proje bazlı otomatik JDK yönetimini tamamladık.

Şimdi reusable bir Java Runtime Debugging yeteneği oluşturmanı istiyorum.

Amacım sana doğal dilde debug görevi verdiğimde IntelliJ üzerinden çalışan LOCAL
uygulamama bağlanarak gerçek runtime debugging yapabilmen.

MEVCUT ALTYAPI

- Windows / PowerShell
- IntelliJ IDEA
- Multiple JDK versions
- Automatic JDK Resolver
- JDK içerisindeki JDB
- Local JDWP bağlantısı
- İlk hedef debug portu: 5005

PHASE 1 - CONNECTION

- Otomatik JDK Resolver kullan.
- Mevcut projenin JDK'sını belirle.
- JDB executable path'ini bul.
- Local debug portunu kontrol et.
- Hedef JVM'in doğru projeye ait olduğunu doğrula.
- JDB ile JVM'e bağlan.
- Persistent debugger session oluştur.
- Aynı session içerisinde birden fazla komut çalıştırabildiğini doğrula.

PHASE 2 - DEBUGGING TEST

- Kaynak kodu analiz et.
- Yan etkisi olmayan bir metot belirle.
- Breakpoint için uygun satırı öner.
- Onayım sonrasında breakpoint koy.
- Ben UI üzerinden işlemi tetikleyeceğim.
- Breakpoint'e düşülmesini bekle.
- Call stack incele.
- Yalnızca izin verilen sentetik test değişkenlerini incele.
- Step Over gerçekleştir.
- Execution'ı devam ettir.
- Breakpoint'i kaldır.

PHASE 3 - REUSABLE DEBUGGING SKILL

Bağlantı ve debugging testleri başarılı olursa bu yeteneği kullanıcı seviyesinde
tekrar kullanılabilir bir Copilot Skill haline getir.

Skill name: java-runtime-debugging

Desteklemesi gereken yetenekler:

- Automatic JDK resolution
- Local JVM discovery
- Debugger attach/detach
- Breakpoint management
- Conditional breakpoint
- Step Into
- Step Over
- Step Out
- Call stack inspection
- Variable inspection
- Exception breakpoint
- Resume execution
- Root cause analysis
- Session cleanup

JDB interaktif session yönetimi yetersiz kalırsa Java JDI veya Node.js wrapper
alternatiflerini değerlendir ve uygulamadan önce önerini sun.

RULES

- Sadece LOCAL uygulamalarda çalış.
- UAT, TEST ve PROD ortamlarına bağlanma.
- Global sistem ayarlarını değiştirme.
- Uygulama kaynak kodunu değiştirme.
- Runtime değişkenlerini değiştirme.
- Hassas verileri okuma veya çıktıya aktarma.
- Debugger içerisinde yan etkili metot çağırma.
- Uygulamayı askıda bırakma.
- Breakpoint bekleme süresine timeout uygula.
- Test etmediğin yetenekleri doğrulanmış gösterme.

Şimdi sadece PHASE 1'i gerçekleştir.
Sonucu Türkçe raporla ve bekle.
```
