"""Shared parts of the article pages (menu, closing block, footer) in the page's own language.

The generators build EN and PT pages from Spanish templates, so apply(html) rewrites these parts for
whatever language the page declares. It is idempotent. Run from the repo root to fix every page:
python3 tools/page_chrome.py
"""
import glob
import re

SECTIONS = ("in-action", "solutions", "tutorials", "agents", "blog")
T = {
    "en": dict(home="index.html", tutorials="tutorials.html", about="about.html",
               nav=("IN ACTION", "SOLUTIONS", "HOW IT WORKS", "AGENTS", "BLOG"), contact="CONTACT US",
               foot=("In Action", "Solutions", "How it Works", "Agents", "Blog"),
               pages=("Tutorials", "Our Story", "Privacy Policy"),
               badge="GET STARTED", h1="Ready to predict", h2="with confidence?",
               sub="See how Thorcast.AI performs on your data. No migration, no risk – just better predictions from day one.",
               demo="Request a Demo", sales="Talk to Sales", rights="All rights reserved.",
               back_blog="← Back to Blog"),
    "es": dict(home="es.html", tutorials="tutorials-es.html", about="about-es.html",
               nav=("EN ACCIÓN", "SOLUCIONES", "CÓMO FUNCIONA", "AGENTES", "BLOG"), contact="CONTÁCTANOS",
               foot=("En acción", "Soluciones", "Cómo funciona", "Agentes", "Blog"),
               pages=("Tutoriales", "Nuestra historia", "Política de Privacidad"),
               badge="COMIENZA", h1="¿Listo para predecir", h2="con confianza?",
               sub="Mira cómo Thorcast.AI funciona con tus datos. Sin migración, sin riesgo: solo mejores predicciones desde el primer día.",
               demo="Solicita una demo", sales="Habla con ventas", rights="Todos los derechos reservados.",
               back_blog="← Volver al blog"),
    "pt": dict(home="pt.html", tutorials="tutorials-pt.html", about="about-pt.html",
               nav=("EM AÇÃO", "SOLUÇÕES", "COMO FUNCIONA", "AGENTES", "BLOG"), contact="FALE CONOSCO",
               foot=("Em ação", "Soluções", "Como funciona", "Agentes", "Blog"),
               pages=("Tutoriais", "Nossa história", "Política de Privacidade"),
               badge="COMECE", h1="Pronto para prever", h2="com confiança?",
               sub="Veja como a Thorcast.AI funciona com os seus dados. Sem migração, sem risco: apenas previsões melhores desde o primeiro dia.",
               demo="Solicite uma demo", sales="Fale com vendas", rights="Todos os direitos reservados.",
               back_blog="← Voltar ao blog"),
}
_EMAIL = re.compile(r'<a href="/cdn-cgi/l/email-protection" class="__cf_email__"[^>]*>[^<]*</a>')
_ARTICLE_BLOCK = '<section id="article-body">'

_CSS_OLD = "<style>@media (max-width: 768px){.footer-top{flex-wrap:wrap}.ft-links{flex-wrap:wrap;gap:10px 18px}}</style>"
# After the page's own styles, so it wins: menu labels stay on one line (compact on tablets) and, on small
# screens, the footer grows so its links and email are not covered.
_CSS = ("<style>.nav-links a,.nav-cta,.ft-links a{white-space:nowrap}"
        ".cta-btn-primary,.cta-btn-outline{text-align:center;line-height:normal}"
        "@media (min-width:901px) and (max-width:1200px){.nav-links{gap:16px}}"
        "@media (min-width:701px) and (max-width:900px){.nav{padding:0 20px}.nav-links{gap:11px}.nav-links a{font-size:11px}"
        ".nav-links .nav-li{display:none!important}.nav-cta{padding:9px 12px;font-size:11px}}"
        "@media (max-width:900px){.footer,.footer-top{height:auto}.footer-top{flex-wrap:wrap;gap:16px 26px;padding:28px 32px}"
        ".ft-links{flex-wrap:wrap;gap:10px 18px}.footer-bottom{height:auto;min-height:40px;padding:10px 32px}}</style>")
_CSS_ANY = re.compile(re.escape(_CSS[:60]) + r"[^<]*</style>")  # any earlier version of it


def _links(t, labels):
    return "\n".join(f'<a href="{t["home"]}#{s}">{x}</a>' for s, x in zip(SECTIONS, labels))


def apply(s):
    if _ARTICLE_BLOCK not in s:
        return s  # home, about and tutorials have their own menu and footer
    m = re.search(r'<html[^>]*\blang="(\w\w)', s)
    t = T[m[1] if m else "en"]
    tutorials, about, privacy = t["pages"]
    foot = "\n".join([_links(t, t["foot"]), f'<a href="{t["tutorials"]}">{tutorials}</a>',
                      f'<a href="{t["about"]}">{about}</a>', f'<a href="{t["home"]}#privacy">{privacy}</a>'])
    rules = [
        (r'(<div class="nav-links">\n)(?:<a href="\w+\.html#[\w-]+">[^<]*</a>\n){5}', _links(t, t["nav"]) + "\n"),
        (r'(<button class="nav-cta"[^>]*>)[^<]*', t["contact"]),
        (r'(<span class="cta-badge">)[^<]*', t["badge"]),
        (r'(<p class="cta-h1">)[^<]*', t["h1"]),
        (r'(<p class="cta-h2">)[^<]*', t["h2"]),
        (r'(<p class="cta-sub">)[^<]*', t["sub"]),
        # the contact form lives on the home pages, which open it on #demo and #sales
        (r'()<(?:button|a) class="cta-btn-primary"[^>]*>[^<]*</(?:button|a)>', f'<a class="cta-btn-primary" href="{t["home"]}#demo">{t["demo"]}</a>'),
        (r'()<(?:button|a) class="cta-btn-outline"[^>]*>[^<]*</(?:button|a)>', f'<a class="cta-btn-outline" href="{t["home"]}#sales">{t["sales"]}</a>'),
        (r'(<div class="ft-links">\n)(?:<a [^>]*>[^<]*</a>\n)+', foot + "\n"),
        (r'(<div class="footer-bottom">\n<span>© \d{4} THORCAST\.AI – )[^<]*', t["rights"]),
    ]
    for pattern, new in rules:
        s, n = re.subn(pattern, lambda k: k[1] + new, s)
        assert n == 1, (pattern, n)
    s = re.sub(r'(<a class="article-back" href=")\w+\.html(#[\w-]+)?(">)', lambda k: k[1] + t["home"] + (k[2] or "") + k[3], s)
    s = re.sub(r'(<a class="article-back" href="\w+\.html#blog">)[^<]*', lambda k: k[1] + t["back_blog"], s)
    s = s.replace(_CSS_OLD + "\n", "").replace(_CSS_OLD, "")
    s = _CSS_ANY.sub("", s)
    s = s.replace("</head>", _CSS + "</head>", 1)
    return _EMAIL.sub('<a href="mailto:info@thorcast.ai">info@thorcast.ai</a>', s)


if __name__ == "__main__":
    count = 0
    for f in sorted(glob.glob("*.html")):
        with open(f, encoding="utf-8", newline="") as fh:
            old = fh.read()
        new = apply(old)
        if new != old:
            with open(f, "w", encoding="utf-8", newline="") as fh:
                fh.write(new)
            count += 1
    print(count, "pages updated")
