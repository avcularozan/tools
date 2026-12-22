# use-project-jdk: proje bazlı JDK seçimi

IntelliJ IDEA projesinin kullandığı JDK'yı bulup yalnızca açık PowerShell oturumunda
etkinleştiren `use-project-jdk.ps1` script'ini yazdırmak için prompt.

**Kullanım:** Aşağıdaki prompt'u bir kodlama asistanına ver. Script'i başka bir klasörde
tutacaksan "Beklenen kullanım" bölümündeki yolu değiştir.

## Prompt

```text
Bilgisayarımda IntelliJ IDEA üzerinden çalışan birden fazla Java projesi bulunuyor.
Her proje farklı bir Java versiyonu kullanabiliyor.

Amacım proje bazlı otomatik JDK yönetimi ve runtime debugging altyapısı oluşturmak.

Bunun için reusable bir PowerShell script geliştir.

Script adı: use-project-jdk.ps1

Gereksinimler:

1. IntelliJ IDEA'nın jdk.table.xml dosyalarını bul.
2. Kayıtlı tüm JDK isimlerini ve fiziksel dizinlerini tespit et.
3. Çalışılan projenin .idea/misc.xml dosyasından project-jdk-name değerini oku.
4. İlgili JDK'yı IntelliJ SDK kayıtlarıyla eşleştir.
5. pom.xml ve build.gradle üzerinden Java versiyonuyla uyumluluğunu kontrol et.
6. java.exe, javac.exe ve jdb.exe varlığını doğrula.
7. Sadece mevcut PowerShell oturumu için JAVA_HOME ve PATH değişkenlerini ayarla.
8. Proje değiştirdiğimde tekrar çalıştırılabilsin.
9. Önceki JDK'nın PATH kaydını oturum içinde gerektiğinde temizle.
10. JDK tespit edilemezse tahmin yapma.
11. Seçilen JDK ve debugger bilgilerini raporla.

Beklenen kullanım:

. C:\dev\tools\use-project-jdk.ps1

Kurallar:
- Global environment variable değiştirme.
- Registry değiştirme.
- Yeni JDK kurma.
- IntelliJ ayarlarını değiştirme.
- Mevcut proje dosyalarını değiştirme.
- Yönetici yetkisi gerektirme.
- Türkçe açıklama yap.

Öncelikle mevcut JDK envanterini çıkar.
Ardından scripti oluştur ve doğrula.
```
