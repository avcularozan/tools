---
name: sirket-bilgisi-temizle
description: Bu repodaki dosyalarda şirkete, müşteriye veya çalışanlara ait bilgileri ve sırları bulur, temizler. Her git commit'inden önce mutlaka çalıştır; repoya yeni .md eklendiğinde veya kullanıcı "temizle", "şirket bilgisi var mı", "commit at", "GitHub'a gönder" dediğinde de kullan.
---

# Şirket bilgisi temizleme

Amaç: GitHub'a giden hiçbir içerikte şirkete özel bilgi kalmaması. Script bilinen
kalıpları yakalar; adını bilmediği şeyleri yakalayamaz. Bu yüzden okuma adımı atlanmaz.

## Adımlar

1. Commit'e girecek dosyaları stage'e al (`git add <dosyalar>`), sonra tara:
   `python .claude/skills/sirket-bilgisi-temizle/scripts/tara.py`
   (Tüm klasör için `--all`.)
2. `git diff --cached` çıktısını baştan sona kendin oku. Script'in bilemeyeceği şunları ara:
   - şirket, müşteri, iş ortağı, ürün, proje ve ekip adları, kısaltmaları
   - çalışan adları, unvanları, kullanıcı adları
   - iç sistem, servis, repo, tablo, ortam adları; ticket numaraları
   - iç süreçler, mimari ayrıntılar, sözleşme, bütçe, tarih, müşteri verisi
   - şirkete ait kaynak kod veya dokümandan kopyalanmış bölümler
3. Bulguları temizle (aşağıdaki tablo). Anlam bozuluyorsa cümleyi genel haliyle yeniden yaz.
4. Değişen dosyaları tekrar `git add` ile ekle ve bulgu kalmayana kadar 1. adımdan tekrarla.
5. Commit mesajını ve dosya adlarını da aynı gözle kontrol et, sonra commit at.
6. Kullanıcıya neyi neyle değiştirdiğini kısaca bildir.

## Neyle değiştirilir

| Bulunan | Yerine |
|---|---|
| Şirket / müşteri adı | `<şirket>`, `<müşteri>` |
| Proje, servis, repo adı | `<proje>`, `ornek-servis` |
| Kişi adı | rolü (`geliştirici`, `ürün sahibi`) |
| E-posta | `ad@example.com` |
| Sunucu adı, URL | `https://example.com/...` |
| IP adresi | `192.0.2.10` |
| Kullanıcı klasörü | `%USERPROFILE%` veya `~` |
| Parola, token, anahtar | `<SECRET>` |

## Kurallar

- `git commit --no-verify` kullanma, hook'ları kapatma.
- Emin olamadığın bilgiyi şirkete özel say. Çıkarınca dosya işlevini yitiriyorsa
  commit atmadan kullanıcıya sor.
- Belgenin tamamı şirkete aitse maskelemeye çalışma; stage'den çıkar ve kullanıcıya söyle.
- Gerçek bir sır daha önce push edildiyse silmek yetmez: kullanıcıya sırrı yenilemesini
  ve git geçmişinin temizlenmesi gerektiğini söyle.
- Yeni bir şirket terimi öğrenirsen `~/.claude/sirket-terimleri.txt` dosyasına ekle.
  Bu liste repoya asla konmaz; terimleri skill'e, README'ye veya commit mesajına da yazma.
- İkili dosyalar (görsel, Office, PDF) taranamaz. Açıp incele; temizse yolunu
  `.tarama-izinli` dosyasına bir satır olarak ekle.
