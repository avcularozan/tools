# tools

Kişisel araç notları ve `.md` dosyaları.

## Commit öncesi kontrol

Her commit'te `.githooks/pre-commit` ve `.githooks/commit-msg` çalışır; şirkete özel
bilgi veya sır bulursa commit'i durdurur. Temizliği Claude Code'daki
`/sirket-bilgisi-temizle` skill'i yapar.

## Yeni bilgisayarda kurulum

Python 3 gerekir. Klonladıktan sonra:

```
git config core.hooksPath .githooks
```

Ardından `~/.claude/sirket-terimleri.txt` dosyasını oluştur: satır başına bir yasaklı
terim. Dosya yoksa commit engellenir. Bu liste repoya konmaz.
