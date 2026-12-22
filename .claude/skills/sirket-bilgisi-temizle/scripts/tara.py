#!/usr/bin/env python3
"""Commit'e girecek içerikte şirkete özel bilgi ve sır arar.

  tara.py                   staged içerik (index'teki hali)
  tara.py --all             çalışma klasöründeki tüm dosyalar (gitignore hariç)
  tara.py --message DOSYA   commit mesajı

Çıkış kodu: 0 temiz, 1 bulgu var, 2 tarama yapılamadı (commit yine engellenir).
"""
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

TERMS_FILE = Path(os.environ.get("SIRKET_TERIMLERI")
                  or Path.home() / ".claude" / "sirket-terimleri.txt")
BINARY_ALLOW = ".tarama-izinli"  # elle incelenmiş ikili dosyaların yolları

PATTERNS = [
    ("e-posta", r"\b[\w.+-]+@(?!(?:[\w-]+\.)*example\.(?:com|org|net)\b)"
                r"(?!users\.noreply\.github\.com\b)(?!anthropic\.com\b)[\w-]+(?:\.[\w-]+)+"),
    ("iç ağ IP adresi", r"\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}"
                        r"|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b"),
    ("iç ağ sunucu adı", r"\b[\w-]+(?:\.[\w-]+)*\.(?:local|corp|intranet|intra|internal|lan)\b(?!\.\w)"),
    ("kurumsal araç adresi", r"https?://[^\s/]*(?:jira|confluence|stash|bitbucket|gitlab|sharepoint"
                             r"|jenkins|sonar|nexus|artifactory|grafana|kibana|wiki)[^\s/]*\.[^\s)\"'>]+"
                             r"|https?://[^\s/]+/(?:jira|confluence|stash)/[^\s)\"'>]*"),
    ("kullanıcı klasörü yolu", r"(?:[a-z]:[\\/]+|/)users[\\/]+(?![<%${]|public\b|kullanici\b|user\b)[\w.-]+"),
    ("ağ paylaşımı yolu", r"(?<![\w\\:])\\\\[a-z][\w.-]+\\[\w$.-]+"),
    ("özel anahtar", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("erişim anahtarı", r"\b(?:gh[pousr]_\w{30,}|github_pat_\w{30,}|sk-[\w-]{20,}|AKIA[0-9A-Z]{16}"
                        r"|xox[abprs]-[\w-]{10,}|AIza[\w-]{35}|glpat-[\w-]{20,}"
                        r"|eyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]*)"),
    ("parola/sır ataması", r"(?:password|passwd|pwd|parola|sifre|şifre|secret|token|api[_-]?key)[\"']?"
                           r"\s*[:=]\s*[\"']?(?![<${\[*])[^\s\"'`,;]{6,}"),
    ("bağlantı dizesinde parola", r"\b[a-z][a-z0-9+]*://[^\s:/@<]+:[^\s@/<]+@"),
    ("telefon", r"(?<!\d)(?:\+90|0)[ -]?\(?[2-5]\d{2}\)?[ -]?\d{3}[ -]?\d{2}[ -]?\d{2}(?!\d)"),
    ("IBAN", r"\bTR\d{2}(?: ?\d{4}){5} ?\d{2}\b"),
    ("gizlilik ibaresi", r"internal\s+use\s+only|strictly\s+confidential|company\s+confidential"
                         r"|hizmete\s+özel|şirket\s+içi\s+kullanım"),
]
PATTERNS = [(name, re.compile(rx, re.I)) for name, rx in PATTERNS]


def fold(text):
    """Büyük/küçük harf ve Türkçe karakter farkını kaldırır."""
    text = unicodedata.normalize("NFKD", text.replace("ı", "i").replace("İ", "i"))
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


def load_terms():
    if not TERMS_FILE.is_file():
        raise RuntimeError(f"terim listesi yok: {TERMS_FILE}")
    terms = []
    for line in TERMS_FILE.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        rx = line[3:] if line.startswith("re:") else re.escape(fold(line))
        terms.append(re.compile(rx, re.I))
    if not terms:
        raise RuntimeError(f"terim listesi boş: {TERMS_FILE}")
    return terms


def valid_tckn(s):
    d = [int(c) for c in s]
    return ((sum(d[0:9:2]) * 7 - sum(d[1:8:2])) % 10 == d[9]
            and sum(d[:10]) % 10 == d[10])


def scan_text(text, terms):
    for no, line in enumerate(text.splitlines(), 1):
        folded = fold(line)
        for rx in terms:
            m = rx.search(folded)
            if m:
                yield no, "şirket terimi", m.group()
        for name, rx in PATTERNS:
            for m in rx.finditer(line):
                yield no, name, m.group()
        for m in re.finditer(r"(?<!\d)[1-9]\d{10}(?!\d)", line):
            if valid_tckn(m.group()):
                yield no, "TC kimlik no", m.group()


def decode(data):
    """Metni döndürür; ikili dosyaysa None."""
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16", "replace")
    if b"\0" in data:
        return None
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1254", "replace")


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True).stdout


def files(mode_all):
    """(yol, içerik) çiftleri; yol repo köküne göredir."""
    os.chdir(git("rev-parse", "--show-toplevel").decode("utf-8").strip())
    if mode_all:
        names = git("ls-files", "-coz", "--exclude-standard")
    else:
        names = git("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=d", "-z")
    for name in filter(None, names.decode("utf-8").split("\0")):
        if not mode_all:
            yield name, git("show", ":" + name)
        elif Path(name).is_file():
            yield name, Path(name).read_bytes()


def main(argv):
    terms = load_terms()
    findings = []
    if len(argv) == 2 and argv[0] == "--message":
        text = Path(argv[1]).read_text(encoding="utf-8")
        text = text.split("# ------------------------ >8")[0]
        text = "\n".join("" if line.startswith("#") else line for line in text.splitlines())
        findings = [("commit mesajı", *f) for f in scan_text(text, terms)]
        count = 1
    elif argv in ([], ["--all"]):
        items = list(files(bool(argv)))
        count = len(items)
        allow = Path(BINARY_ALLOW)
        allowed = set(allow.read_text(encoding="utf-8").splitlines()) if allow.is_file() else set()
        for name, data in items:
            findings += [(name, 0, "dosya adı: " + kind, value)
                         for _, kind, value in scan_text(name, terms)]
            text = decode(data)
            if text is not None:
                findings += [(name, *f) for f in scan_text(text, terms)]
            elif name not in allowed:
                findings.append((name, 0, "ikili dosya", "metin olarak taranamıyor, elle incele"))
    else:
        raise RuntimeError("bilinmeyen seçenek: " + " ".join(argv))

    for name, no, kind, value in findings:
        print(f"{name}:{no}: [{kind}] {value}")
    print(f"{count} öğe tarandı, {len(findings)} bulgu.")
    return 1 if findings else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as e:  # tarama yapılamadıysa commit geçmemeli
        print(f"TARAMA YAPILAMADI: {e}", file=sys.stderr)
        sys.exit(2)
