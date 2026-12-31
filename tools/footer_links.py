"""Article footer: real contact email and a working privacy link in the page's language.

apply(html) is idempotent; the page generators call it on save. Run from the repo root to fix every page:
python3 tools/footer_links.py
"""
import glob
import re

PRIVACY = {"en": ("index.html#privacy", "Privacy Policy"),
           "es": ("es.html#privacy", "Política de Privacidad"),
           "pt": ("pt.html#privacy", "Política de Privacidade")}
_EMAIL = re.compile(r'<a href="/cdn-cgi/l/email-protection" class="__cf_email__"[^>]*>[^<]*</a>')
_PRIVACY = re.compile(r'<a href="(?:#|(?:index|es|pt)\.html#privacy)">(?:Privacy Policy|Política de Privacidade?)</a>')
_DEAD = re.compile(r'<a href="#">(?:Accessibility|Terms)</a>\n?')


def apply(s):
    m = re.search(r'<html[^>]*\blang="(\w\w)', s)
    href, label = PRIVACY[m[1] if m else "en"]
    s = _EMAIL.sub('<a href="mailto:info@thorcast.ai">info@thorcast.ai</a>', s)
    s = _PRIVACY.sub(f'<a href="{href}">{label}</a>', s)
    return _DEAD.sub("", s)


if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob("*.html")):
        with open(f, encoding="utf-8", newline="") as fh:
            old = fh.read()
        new = apply(old)
        if new != old:
            with open(f, "w", encoding="utf-8", newline="") as fh:
                fh.write(new)
            n += 1
    print(n, "pages updated")
