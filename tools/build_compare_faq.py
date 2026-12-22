"""FAQ (EN/ES) and comparison pages, built from the scoring-crediticio-ia.html template. Run from the repo root: python3 tools/build_compare_faq.py
Edit the text in tools/faq_content.py and tools/compare_content.py. Product claims must already be published on thorcast.ai."""
try:
    from title_overrides import TITLES as _TITLE_OVERRIDES  # short <title> (≤60 chars)
except ImportError:
    _TITLE_OVERRIDES = {}
import html, json, re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from faq_content import FAQ_EN, FAQ_ES, FAQ_PT
from compare_content import COMPARE, LANGS, UI, WHY, ENRICH_WHY, T, LABELS, FAQ, fname as cfile
import compare_extra_content as _CX

BASE = "https://thorcast.ai/"
OG = BASE + "assets/images/og-image.png"
ORG = {"@type": "Organization", "@id": BASE + "#organization", "name": "Thorcast.AI", "url": BASE,
       "logo": BASE + "assets/images/thorcast-logo.webp", "email": "info@thorcast.ai"}
EXTRA_CSS = ('<style>.cmp-table{width:100%;border-collapse:collapse;margin:8px 0 40px;font-size:14px}'
             '.cmp-table th,.cmp-table td{border:1px solid var(--border-dark);padding:12px 14px;text-align:left;vertical-align:top;color:#b0b8c8;line-height:1.6}'
             '.cmp-table th{color:var(--text-white);background:var(--bg-card);font-weight:700}'
             '.cmp-table td:first-child{color:var(--text-white);font-weight:600;width:24%}'
             '.cmp-wrap{overflow-x:auto}'
             '.faq-item{border-top:1px solid var(--border-dark);padding:22px 0;scroll-margin-top:90px}'
             '.faq-item h2,.faq-item h3{font-size:19px;margin:0 0 10px}'
             '.article-body .faq-item p{margin:0}'
             '.src{font-size:12px!important;color:var(--text-gray)!important}</style>')

import yt_lite as _yt  # click-to-load YouTube player, see tools/yt_lite.py
import page_videos as _pv

tpl = open("scoring-crediticio-ia.html", encoding="utf-8").read()
tpl = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*"/>\n', "", tpl)  # the template's own language links
# the template's click-to-load YouTube player (PR #93) belongs to its video cards only; built pages have no videos
tpl = re.sub(r'<style id="yt-lite-css">.*?</style>|<script id="yt-lite-js">.*?</script>', "", tpl, flags=re.S)


def one(pattern, repl, s):
    out, n = re.subn(pattern, lambda m: repl, s, count=1, flags=re.S)
    assert n == 1, pattern
    return out


def page(fname, lang, title, desc, tag, h1, meta, body, cta_html, ld_main, crumb, alternates=None):
    url = BASE + fname
    body, ld_main = _pv.add(fname, lang, body, ld_main)  # YouTube video on top-traffic pages, see tools/page_videos.py
    s = tpl
    s = one(r'<html lang="[^"]+">', f'<html lang="{"pt-BR" if lang == "pt" else lang}">', s)
    _t = re.sub(r"\s*—\s*Thorcast\.AI$", "", title) if len(title) > 60 else title  # Google cuts ~60 chars: keep the keyword, drop the brand
    _t = _TITLE_OVERRIDES.get(fname, _t)
    s = one(r"<title>.*?</title>", f"<title>{html.escape(_t, quote=False)}</title>", s)
    for pat, val in [(r'<meta name="description" content="[^"]*"/>', f'<meta name="description" content="{html.escape(desc)}"/>'),
                     (r'<link rel="canonical" href="[^"]*"/>', f'<link rel="canonical" href="{url}"/>'),
                     (r'<meta property="og:title" content="[^"]*"/>', f'<meta property="og:title" content="{html.escape(title)}"/>'),
                     (r'<meta property="og:description" content="[^"]*"/>', f'<meta property="og:description" content="{html.escape(desc)}"/>'),
                     (r'<meta property="og:url" content="[^"]*"/>', f'<meta property="og:url" content="{url}"/>'),
                     (r'<meta property="og:locale" content="[^"]*"/>', f'<meta property="og:locale" content="{ {"es": "es_LA", "pt": "pt_BR"}.get(lang, "en_US") }"/>'),
                     (r'<meta name="twitter:title" content="[^"]*"/>', f'<meta name="twitter:title" content="{html.escape(title)}"/>'),
                     (r'<meta name="twitter:description" content="[^"]*"/>', f'<meta name="twitter:description" content="{html.escape(desc)}"/>')]:
        s = one(pat, val, s)
    # replace all JSON-LD with ours
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    ld = {"@context": "https://schema.org", "@graph": (ld_main if isinstance(ld_main, list) else [ld_main]) + [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Thorcast.AI", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}]}
    head_add = EXTRA_CSS + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    if alternates:
        head_add += "".join(f'\n<link rel="alternate" hreflang="{h}" href="{BASE + f}"/>' for h, f in alternates)
    s = s.replace("</head>", head_add + "\n</head>", 1)
    s = s.replace("</body>", "<script>window.addEventListener('load',function(){var h=location.hash,e=h&&document.getElementById(h.slice(1));if(e)setTimeout(function(){e.scrollIntoView({behavior:'auto'});},150);});</script>\n</body>", 1)
    back = {"en": "← Back to home", "es": "← Volver al inicio", "pt": "← Voltar ao início"}[lang]
    home = {"en": "index.html", "es": "es.html", "pt": "pt.html"}[lang]
    s = one(r'<a class="article-back" href="[^"]*">[^<]*</a>', f'<a class="article-back" href="{home}">{back}</a>', s)
    s = one(r'<div class="article-tag">.*?</div>', f'<div class="article-tag">{html.escape(tag, quote=False)}</div>', s)
    s = one(r'<h1 class="article-title">.*?</h1>', f'<h1 class="article-title">{html.escape(h1, quote=False)}</h1>', s)
    s = one(r'<div class="article-meta">.*?</div>', f'<div class="article-meta">{html.escape(meta, quote=False)}</div>', s)
    section = '<section id="article-body">\n<div class="article-body">\n' + body + '\n</div>\n' + cta_html + '\n</section>'
    s = one(r'<section id="article-body">.*?</section>', section, s)
    s = s.replace('src="assets/use-cases/', 'src="assets/use-cases/')  # no-op, template has no videos after body swap
    for bad in ("uc-grid\"><div", "Scoring crediticio con IA: más créditos"):
        assert bad not in s.split('<section id="article-body">')[1], (fname, bad)
    open(fname, "w", encoding="utf-8").write(_yt.apply(s))
    print("wrote", fname, len(title), len(desc))


def cta(lang):
    if lang == "en":
        return ('<div class="article-footer-cta"><strong>Try it with your data</strong> — a proof of concept takes about an hour: we enrich a sample, train a challenger model and compare it with your current score. '
                '<a href="tutorials.html" style="color: var(--accent-blue); font-style: normal; font-weight: 700;">Watch the tutorials →</a>'
                ' · <a href="mailto:info@thorcast.ai" style="color: var(--accent-blue); font-style: normal; font-weight: 700;">info@thorcast.ai</a></div>')
    if lang == "pt":
        return ('<div class="article-footer-cta"><strong>Teste com os seus dados</strong> — uma prova de conceito leva cerca de uma hora: enriquecemos uma amostra, treinamos um modelo desafiante e o comparamos com o seu score atual. '
                '<a href="tutorials-pt.html" style="color: var(--accent-blue); font-style: normal; font-weight: 700;">Ver os tutoriais →</a>'
                ' · <a href="mailto:info@thorcast.ai" style="color: var(--accent-blue); font-style: normal; font-weight: 700;">info@thorcast.ai</a></div>')
    return ('<div class="article-footer-cta"><strong>Pruébalo con tus datos</strong> — una prueba de concepto toma alrededor de una hora: enriquecemos una muestra, entrenamos un modelo desafiante y lo comparamos con tu score actual. '
            '<a href="tutorials-es.html" style="color: var(--accent-blue); font-style: normal; font-weight: 700;">Ver los tutoriales →</a>'
            ' · <a href="mailto:info@thorcast.ai" style="color: var(--accent-blue); font-style: normal; font-weight: 700;">info@thorcast.ai</a></div>')


# ---------- FAQ
for lang, fname, items, title, desc, h1, tag, crumb, other in [
    ("en", "faq.html", FAQ_EN, "Thorcast.AI FAQ: AI predictive analytics platform",
     "Answers about Thorcast.AI: what it is, who it is for, which models it builds, where it runs, data enrichment, explainability, integrations and how to try it.",
     "Frequently asked questions", "FAQ", "FAQ", "Preguntas frecuentes en español"),
    ("es", "preguntas-frecuentes.html", FAQ_ES, "Preguntas frecuentes sobre Thorcast.AI — Thorcast.AI",
     "Respuestas sobre Thorcast.AI: qué es, para quién es, qué modelos construye, dónde corre, enriquecimiento de datos, explicabilidad, integraciones y cómo probarlo.",
     "Preguntas frecuentes", "PREGUNTAS FRECUENTES", "Preguntas frecuentes", "FAQ in English"),
    ("pt", "perguntas-frequentes.html", FAQ_PT, "Perguntas frequentes sobre a Thorcast.AI — Thorcast.AI",
     "Respostas sobre a Thorcast.AI: o que é, para quem é, que modelos constrói, onde roda, enriquecimento de dados, explicabilidade, integrações e como testar.",
     "Perguntas frequentes", "PERGUNTAS FREQUENTES", "Perguntas frequentes", "")]:
    def faq_item(item):
        q, a = item[0], item[1]
        if len(item) == 2:
            return f'<div class="faq-item"><h2>{html.escape(q)}</h2><p>{html.escape(a)}</p></div>'
        # long answer with a table: show the text without the inline country list, then the table
        m = re.search(r" (Median Gini uplift by country|Alza mediana de Gini por país|Aumento mediano do Gini por país)[^.]*\. [^.]*\.", a)
        lead, tail = (a[:m.start()], a[m.end():]) if m else (a, "")
        return (f'<div class="faq-item" id="gini-uplift"><h2>{html.escape(q)}</h2><p>{html.escape(lead)}</p>'
                f'{item[2]}<p class="src">{html.escape(tail.strip())}</p></div>')
    hub = {"en": ("Recommended topics", [("who-is-it-for.html", "Who Thorcast.AI is for: by industry, team and region"), ("hire-senior-data-scientist-or-thorcast.html", "Hire a senior data scientist or use Thorcast.AI?"), ("how-to-choose-credit-scoring-software.html", "How to choose credit scoring software: a practical guide"), ("how-to-predict-customer-churn-banking-insurance-telco.html", "How to predict customer churn in banking, insurance and telco"), ("credit-cutoff-optimization.html", "Credit cutoff optimization: how to set the score cutoff"), ("reject-inference-analysis.html", "Reject inference analysis: a step-by-step guide"), ("collections-model-propensity-to-pay.html", "Collections model: propensity to pay and who to contact first"), ("what-is-churn.html", "What is churn? Churn rate formula and calculator"), ("what-is-loan-delinquency.html", "What is loan delinquency? Delinquency rate formula and calculator"), ("churn-prediction-software.html", "Churn prediction software: how to choose one"), ("credit-decisioning-software.html", "Credit decisioning software: how to choose one"), ("automl-platform.html", "AutoML platform for banking, insurance and telco"), ("thorcast-vs-datarobot.html", "Thorcast.AI vs DataRobot"), ("thorcast-vs-h2o.html", "Thorcast.AI vs H2O.ai"), ("thorcast-vs-sas.html", "Thorcast.AI vs SAS Viya"), ("tutorials.html", "Video tutorials"), ("glossary.html", "Credit risk and machine learning glossary")]),
           "es": ("Temas recomendados", [("para-quien-es.html", "Para quién es Thorcast.AI: por industria, equipo y región"), ("contratar-data-scientist-senior-o-thorcast.html", "¿Contratar un data scientist senior o usar Thorcast.AI?"), ("como-elegir-software-scoring-crediticio.html", "Cómo elegir software de scoring crediticio: guía práctica"), ("como-predecir-churn-banca-seguros-telco.html", "Cómo predecir la fuga de clientes en banca, seguros y telco"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte en crédito"), ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados: guía paso a paso"), ("modelo-de-cobranza-propension-a-pagar.html", "Modelo de cobranza: propensión a pagar y a quién contactar primero"), ("que-es-churn.html", "Qué es el churn: fórmula de la tasa de churn y calculadora"), ("que-es-la-morosidad.html", "Qué es la morosidad: fórmula del índice de morosidad y calculadora"), ("software-prediccion-churn.html", "Software de predicción de churn: cómo elegir uno"), ("software-decision-de-credito.html", "Software de decisión de crédito: cómo elegir uno"), ("plataforma-automl.html", "Plataforma de AutoML para banca, seguros y telco"), ("thorcast-vs-datarobot-es.html", "Thorcast.AI vs DataRobot"), ("thorcast-vs-h2o-es.html", "Thorcast.AI vs H2O.ai"), ("thorcast-vs-sas-es.html", "Thorcast.AI vs SAS Viya"), ("tutorials-es.html", "Tutoriales en video"), ("glosario.html", "Glosario de riesgo de crédito y machine learning")]),
           "pt": ("Temas recomendados", [("para-quem-e.html", "Para quem é a Thorcast.AI: por setor, equipe e região"), ("contratar-cientista-de-dados-senior-ou-thorcast.html", "Contratar um cientista de dados sênior ou usar a Thorcast.AI?"), ("como-escolher-software-de-credit-scoring.html", "Como escolher software de credit scoring: guia prático"), ("como-prever-churn-bancos-seguros-telecom.html", "Como prever o churn de clientes em bancos, seguros e telecom"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte no crédito"), ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados: guia passo a passo"), ("modelo-de-cobranca-propensao-a-pagar.html", "Modelo de cobrança: propensão a pagar e quem contatar primeiro"), ("o-que-e-churn.html", "O que é churn: fórmula da taxa de churn e calculadora"), ("o-que-e-inadimplencia.html", "O que é inadimplência: fórmula da taxa de inadimplência e calculadora"), ("software-de-previsao-de-churn.html", "Software de previsão de churn: como escolher"), ("software-de-decisao-de-credito.html", "Software de decisão de crédito: como escolher"), ("plataforma-de-automl.html", "Plataforma de AutoML para bancos, seguros e telecom"), ("credit-scoring-com-ia.html", "Credit scoring com IA"), ("thorcast-vs-datarobot-pt.html", "Thorcast.AI vs DataRobot"), ("thorcast-vs-h2o-pt.html", "Thorcast.AI vs H2O.ai"), ("thorcast-vs-sas-pt.html", "Thorcast.AI vs SAS Viya"), ("tutorials-pt.html", "Tutoriais em vídeo"), ("glossario.html", "Glossário de risco de crédito e machine learning")])}[lang]
    body = (f'<div class="article-footer-cta" style="margin:0 0 32px;font-style:normal"><strong>{hub[0]}</strong><ul style="margin:10px 0 0;padding-left:20px">'
            + "".join(f'<li style="margin:6px 0"><a href="{h}" style="color:var(--accent-blue);font-weight:700">{html.escape(t)}</a></li>' for h, t in hub[1]) + "</ul></div>")
    body += "".join(faq_item(it) for it in items)
    others = {"en": [("preguntas-frecuentes.html", "Preguntas frecuentes en español"), ("perguntas-frequentes.html", "Perguntas frequentes em português")],
              "es": [("faq.html", "FAQ in English"), ("perguntas-frequentes.html", "Perguntas frequentes em português")],
              "pt": [("faq.html", "FAQ in English"), ("preguntas-frecuentes.html", "Preguntas frecuentes en español")]}[lang]
    comps = "".join(f'<li><a href="{cfile(c["base"], lang)}">{html.escape(c[lang]["h1"])}</a></li>' for c in COMPARE)
    body += (f'<h2>{ {"en": "Compare Thorcast", "es": "Compara Thorcast", "pt": "Compare a Thorcast"}[lang] }</h2><ul>{comps}</ul>'
             + "".join(f'<p><a href="{h}">{t} →</a></p>' for h, t in others))
    ld = {"@type": "FAQPage", "inLanguage": "pt-BR" if lang == "pt" else lang, "mainEntity": [
        {"@type": "Question", "name": it[0], "acceptedAnswer": {"@type": "Answer", "text": it[1]}} for it in items], "publisher": ORG}
    page(fname, lang, title, desc, tag, h1, "Thorcast.AI", body, cta(lang), ld, crumb,
         alternates=[("en", "faq.html"), ("es", "preguntas-frecuentes.html"), ("pt-BR", "perguntas-frequentes.html"), ("x-default", "faq.html")])

# ---------- comparisons (EN / ES / PT)
from alternatives_content import FILES as _ALT_FILES
_ALT_H1 = {"en": "{n} alternatives", "es": "Alternativas a {n}", "pt": "Alternativas ao {n}"}
_FMB = {"en": ("thorcast-vs-fico-model-builder.html", "FICO Model Builder and Analytics Workbench vs Thorcast.AI: scorecard modeling"),
        "es": ("thorcast-vs-fico-model-builder-es.html", "FICO Model Builder y Analytics Workbench vs Thorcast.AI: modelado de scorecards"),
        "pt": ("thorcast-vs-fico-model-builder-pt.html", "FICO Model Builder e Analytics Workbench vs Thorcast.AI: modelagem de scorecards")}
for c in COMPARE:
    alts = [("en", cfile(c["base"], "en")), ("es", cfile(c["base"], "es")), ("pt-BR", cfile(c["base"], "pt")), ("x-default", cfile(c["base"], "en"))]
    for lang in LANGS:
        L, ui = c[lang], UI[lang]
        rows = "".join(f"<tr><td>{html.escape(LABELS[lang][k])}</td><td>{T[lang][k]}</td><td>{L['them'][k]}</td></tr>" for k in c["rows"])
        table = (f'<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Thorcast.AI</th><th>{html.escape(c["name"])}</th></tr></thead>'
                 f"<tbody>{rows}</tbody></table></div>")
        # Only positive framing (Antonio, 2026-11-30): no "When to choose <rival>" section.
        choose = f'<h2>{ui["when_us"]}</h2><ul>' + "".join(f"<li>{x}</li>" for x in WHY[lang]) + "</ul>"
        sources = ui["src"].format(n=c["name"]) + " · ".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer">{t}</a>' for u, t in c["sources"]) + ui["tm"].format(tm=c["tm"][lang])
        others = "".join(f'<li><a href="{cfile(o["base"], lang)}">{html.escape(o[lang]["h1"])}</a></li>' for o in COMPARE if o is not c)
        if c["name"] in _ALT_FILES:  # link to the "Alternatives to <rival>" page
            others = f'<li><a href="{_ALT_FILES[c["name"]][lang]}">{html.escape(_ALT_H1[lang].format(n=c["name"]))}</a></li>' + others
        if c["name"] == "FICO Platform":  # scorecard-modeling comparison (2026-12-14)
            others = f'<li><a href="{_FMB[lang][0]}">{html.escape(_FMB[lang][1])}</a></li>' + others
        # Extra feature-by-feature sections and FAQ (tools/compare_extra_content.py, 2026-12-09)
        X = _CX.EXTRA.get(c["name"], {}).get(lang)
        parts = [L["intro"]]
        if c["name"] in _ALT_FILES:
            parts.append("<p>" + _CX.ALT_LINK[lang].format(f=_ALT_FILES[c["name"]][lang], n=html.escape(c["name"])) + "</p>")
        parts += [f'<h2>{ui["glance"]}</h2>', table]
        if X:
            parts.append(f'<h2>{html.escape(X["sections_h"])}</h2>' + "".join(
                f'<h3>{html.escape(h)}</h3><p>{html.escape(t)}</p><p>{html.escape(u)}</p>' for h, t, u in X["sections"]))
        parts += [choose, '<p class="src">' + sources + "</p>"]
        if X:
            parts.append(f'<h2>{html.escape(X["faq_h"])}</h2>' + "".join(
                f'<div class="faq-item"><h3>{html.escape(q)}</h3><p>{html.escape(a)}</p></div>' for q, a in X["faq"]))
        _sw = {"en": ("how-to-choose-credit-scoring-software.html", "Credit scoring software compared: how to choose"),
               "es": ("como-elegir-software-scoring-crediticio.html", "Software de scoring crediticio comparado: cómo elegir"),
               "pt": ("como-escolher-software-de-credit-scoring.html", "Software de credit scoring comparado: como escolher")}[lang]
        parts.append(f'<h2>{ui["more"]}</h2><ul>{others}<li><a href="{_sw[0]}">{_sw[1]}</a></li><li><a href="{FAQ[lang]}">{ui["faq"]}</a></li></ul>')
        body = "\n".join(parts)
        f = cfile(c["base"], lang)
        ld = {"@type": "WebPage", "name": L["h1"], "description": L["desc"], "url": BASE + f, "inLanguage": "pt-BR" if lang == "pt" else lang,
              "dateModified": c.get("date", "2026-11-23"), "publisher": ORG,
              "about": [{"@type": "SoftwareApplication", "name": "Thorcast.AI", "applicationCategory": "BusinessApplication", "url": BASE},
                        {"@type": "SoftwareApplication", "name": c["name"], "applicationCategory": "BusinessApplication", "url": c["url"]}]}
        if X:
            ld = [ld, {"@type": "FAQPage", "inLanguage": "pt-BR" if lang == "pt" else lang, "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in X["faq"]]}]
        page(f, lang, L["title"], L["desc"], ui["tag"], L["h1"], ui["meta"], body, cta(lang), ld, L["h1"], alternates=alts)

# ---------- "Who it's for" (EN / ES / PT)
from who_for_content import WHO, FILES as WHO_FILES
_alts = [("en", WHO_FILES["en"]), ("es", WHO_FILES["es"]), ("pt-BR", WHO_FILES["pt"]), ("x-default", WHO_FILES["en"])]
for lang, W in WHO.items():
    parts = [W["intro"], f'<h2>{W["ind_h"]}</h2>']
    parts += [f'<div class="faq-item"><h2>{html.escape(n)}</h2><p>{html.escape(t)}</p></div>' for n, t in W["industries"]]
    parts.append(f'<h2>{W["team_h"]}</h2><ul>' + "".join(f"<li><strong>{html.escape(n)}.</strong> {html.escape(t)}</li>" for n, t in W["teams"]) + "</ul>")
    parts += [f'<h2>{W["region_h"]}</h2>', W["region"]]
    # Only positive framing (Antonio, 2026-11-30): no "when Thorcast is not the best fit" section.
    parts.append(f'<h2>{W["more_h"]}</h2><ul>' + "".join(f'<li><a href="{f}">{html.escape(t)}</a></li>' for f, t in W["more"]) + "</ul>")
    f = WHO_FILES[lang]
    ld = {"@type": "WebPage", "name": W["h1"], "description": W["desc"], "url": BASE + f, "inLanguage": "pt-BR" if lang == "pt" else lang,
          "publisher": ORG, "about": {"@type": "SoftwareApplication", "name": "Thorcast.AI", "applicationCategory": "BusinessApplication", "url": BASE},
          "audience": [{"@type": "BusinessAudience", "name": n} for n, _ in W["industries"]]}
    page(f, lang, W["title"], W["desc"], W["tag"], W["h1"], W["meta"], "\n".join(parts), cta(lang), ld, W["crumb"], alternates=_alts)

# ---------- Guides (ES / EN / PT): how to choose credit scoring software, how to predict churn
import guide_content, guide_content_en, guide_content_pt
import churn_guide_content, churn_guide_content_en, churn_guide_content_pt
_e = html.escape
_LANG_ATTR = {"es": "es", "en": "en", "pt": "pt-BR"}


def _alts(mods):
    return [(_LANG_ATTR[l], m.FILE) for l, m in mods.items()] + [("x-default", mods["en"].FILE)]


def _article_ld(M, lang):
    return {"@type": "Article", "headline": M.H1, "description": M.DESC, "url": BASE + M.FILE, "inLanguage": _LANG_ATTR[lang],
            "datePublished": M.DATE, "dateModified": getattr(M, "MODIFIED", M.DATE), "author": ORG, "publisher": ORG, "image": OG,
            "about": {"@type": "Thing", "name": M.ABOUT}}


_GUIDES = {"es": guide_content, "en": guide_content_en, "pt": guide_content_pt}
for lang, G in _GUIDES.items():
    pro, con, when, heads = G.LABELS
    _cmp = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in (f"<strong>{_e(r[0])}</strong>",) + tuple(_e(x) for x in r[1:5]) + (r[5],)) + "</tr>" for r in G.COMPARE)
    _g = [G.INTRO, f"<h2>{G.COMPARE_H}</h2>{G.COMPARE_P}" + '<div class="cmp-wrap"><table class="cmp-table"><thead><tr>'
          + "".join(f"<th>{h}</th>" for h in G.COMPARE_HEADS) + f"</tr></thead><tbody>{_cmp}</tbody></table></div>",
          f"<h2>{G.BEFORE_H}</h2><ul>" + "".join(f"<li><strong>{_e(n)}.</strong> {_e(t)}</li>" for n, t in G.BEFORE) + "</ul>",
          f"<h2>{G.TYPES_H}</h2>", G.TYPES_P]
    for name, what, p_, c_, w_ in G.TYPES:
        _g.append(f'<div class="faq-item"><h3>{_e(name)}</h3><p>{what}</p><ul><li><strong>{pro}</strong> {_e(p_)}</li>'
                  f'<li><strong>{con}</strong> {_e(c_)}</li><li><strong>{when}</strong> {w_}</li></ul></div>')
    _g.append(f"<h2>{G.USE_H}</h2><ul>" + "".join(f"<li><strong>{_e(n)}.</strong> {t}</li>" for n, t in G.USES) + "</ul>")
    _rows = "".join(f"<tr><td>{_e(c)}</td><td>{_e(q)}</td><td>{_e(f)}</td></tr>" for c, q, f in G.CRIT)
    _g.append(f'<h2>{G.CRIT_H}</h2><div class="cmp-wrap"><table class="cmp-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in heads)
              + f"</tr></thead><tbody>{_rows}</tbody></table></div>")
    _g.append(f"<h2>{G.POC_H}</h2><ol>" + "".join(f"<li>{x}</li>" for x in G.POC) + "</ol>")
    _g.append(f"<h2>{G.DEC_H}</h2>{G.DEC}")
    _g.append(f"<h2>{G.FLAGS_H}</h2><ul>" + "".join(f"<li>{_e(x)}</li>" for x in G.FLAGS) + "</ul>")
    _g.append(f"<h2>{G.FIT_H}</h2>{G.FIT_P}<ul>" + "".join(f"<li>{x}</li>" for x in WHY[lang]) + "</ul>")  # only positive framing (Antonio, 2026-11-30)
    _g.append(f"<h2>{G.FAQ_H}</h2>" + "".join(f'<div class="faq-item"><h3>{_e(q)}</h3><p>{_e(a)}</p></div>' for q, a in G.FAQ))
    _g.append(f"<h2>{G.MORE_H}</h2><ul>" + "".join(f'<li><a href="{f}">{_e(t)}</a></li>' for f, t in G.MORE) + "</ul>")
    _list_ld = {"@type": "ItemList", "name": G.COMPARE_H, "inLanguage": _LANG_ATTR[lang], "numberOfItems": len(G.COMPARE),
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": r[0], "description": f"{r[1]}. {r[2]}."} for i, r in enumerate(G.COMPARE)]}
    _gfaq_ld = {"@type": "FAQPage", "inLanguage": _LANG_ATTR[lang], "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in G.FAQ]}
    page(G.FILE, lang, G.TITLE, G.DESC, G.TAG, G.H1, G.META, "\n".join(_g), cta(lang), [_article_ld(G, lang), _list_ld, _gfaq_ld], G.CRUMB, alternates=_alts(_GUIDES))

_CHURN = {"es": churn_guide_content, "en": churn_guide_content_en, "pt": churn_guide_content_pt}
_CHURN_INS = {"en": ("churn-management-insurance.html", "Churn management in insurance: measure, predict and retain"),
              "es": ("gestion-de-churn-en-seguros.html", "Gestión del churn en seguros: medir, predecir y retener"),
              "pt": ("gestao-de-churn-em-seguros.html", "Gestão de churn em seguros: medir, prever e reter")}  # SEO phase 3
for _l, _m in _CHURN.items():
    if _CHURN_INS[_l] not in _m.MORE:
        _m.MORE = list(_m.MORE) + [_CHURN_INS[_l]]
for lang, C in _CHURN.items():
    _c = [C.INTRO, f"<h2>{C.DEF_H}</h2>{C.DEF_P}"]
    _c += [f'<div class="faq-item"><h3>{_e(n)}</h3><p>{_e(t)}</p></div>' for n, t in C.DEFS]
    _c.append(f"<h2>{C.DATA_H}</h2><ul>" + "".join(f"<li>{x}</li>" for x in C.DATA) + "</ul>")
    _c.append(f"<h2>{C.MEASURE_H}</h2>{C.MEASURE}<ul>" + "".join(f"<li><strong>{_e(n)}.</strong> {_e(t)}</li>" for n, t in C.CASES) + "</ul>")
    _c.append(f"<h2>{C.VALUE_H}</h2><ul>" + "".join(f"<li>{x}</li>" for x in C.VALUE) + "</ul>")
    _c.append(f"<h2>{C.DEC_H}</h2>{C.DEC}")
    _c.append(f"<h2>{C.MISTAKES_H}</h2><ul>" + "".join(f"<li>{_e(x)}</li>" for x in C.MISTAKES) + "</ul>")
    _c.append(f"<h2>{C.FIT_H}</h2><ul>" + "".join(f"<li>{x}</li>" for x in C.FIT) + "</ul>")
    _c.append(f"<h2>{C.FAQ_H}</h2>" + "".join(f'<div class="faq-item"><h3>{_e(q)}</h3><p>{_e(a)}</p></div>' for q, a in C.FAQ))
    _c.append(f"<h2>{C.MORE_H}</h2><ul>" + "".join(f'<li><a href="{f}">{_e(t)}</a></li>' for f, t in C.MORE) + "</ul>")
    _cfaq = {"@type": "FAQPage", "inLanguage": _LANG_ATTR[lang], "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C.FAQ]}
    page(C.FILE, lang, C.TITLE, C.DESC, C.TAG, C.H1, C.META, "\n".join(_c), cta(lang), [_article_ld(C, lang), _cfaq], C.CRUMB, alternates=_alts(_CHURN))

# ---------- Credit topics (EN / ES / PT): credit cutoff optimization, reject inference analysis
import credit_topics_content_en, credit_topics_content_es, credit_topics_content_pt
from types import SimpleNamespace as _NS
_TOPICS = {"en": credit_topics_content_en, "es": credit_topics_content_es, "pt": credit_topics_content_pt}
def _cutoff_calc(lang, C):
    """Interactive break-even / cutoff calculator. Same five illustrative bands as the worked example; numbers update in the browser."""
    loc = {"en": "en-US", "es": "es-CL", "pt": "pt-BR"}[lang]
    rows = "".join(f'<tr><td>{_e(C["bands"][i])}</td><td data-c="{i}"></td><td data-b="{i}"></td><td data-p="{i}"></td></tr>' for i in range(5))
    field = lambda k, v: (f'<label style="display:flex;flex-direction:column;gap:6px;font-size:14px;color:#b0b8c8">{_e(C[k])}'
                          f'<input type="number" min="0" step="any" value="{v}" data-in="{k}" style="background:var(--bg-card);color:var(--text-white);'
                          f'border:1px solid var(--border-dark);border-radius:8px;padding:10px 12px;font-size:16px;width:100%"></label>')
    return (f'<h2 id="calculator">{_e(C["h"])}</h2><p>{C["intro"]}</p>'
            '<div id="cutoff-calc" style="border:1px solid var(--border-dark);border-radius:14px;padding:20px;margin:8px 0 40px;background:rgba(255,255,255,0.02)">'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-bottom:18px">'
            + field("margin", 150) + field("loss", 650) + field("size", 2000) + '</div>'
            f'<p style="margin:0 0 14px;font-size:17px"><strong>{_e(C["be"])}</strong> <span data-o="be" style="color:var(--accent-blue);font-weight:700"></span></p>'
            f'<div class="cmp-wrap"><table class="cmp-table" style="margin-bottom:12px"><thead><tr><th>{_e(C["th"][0])}</th><th>{_e(C["th"][1])}</th>'
            f'<th>{_e(C["th"][2])}</th><th>{_e(C["th"][3])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p style="margin:0" data-o="best"></p><p class="src" style="margin:10px 0 0">{_e(C["note"])}</p></div>'
            "<script>(function(){var r=document.getElementById('cutoff-calc');if(!r)return;var PD=[0.02,0.05,0.10,0.18,0.32];"
            f"var L='{loc}',P='{"%" if lang in ("en", "pt") else " %"}',T={json.dumps(C['best'], ensure_ascii=False)};"
            "function v(k){var x=parseFloat(r.querySelector('[data-in='+k+']').value);return isFinite(x)&&x>=0?x:0}"
            "function f(n,d){return n.toLocaleString(L,{minimumFractionDigits:d||0,maximumFractionDigits:d||0})}"
            "function run(){var m=v('margin'),l=v('loss'),s=v('size'),be=m+l>0?m/(m+l):0;"
            "r.querySelector('[data-o=be]').textContent=f(be*100,2)+P;var cum=0,bad=0,n=0,best=-1,bp=-Infinity;"
            "for(var i=0;i<5;i++){cum+=s*((1-PD[i])*m-PD[i]*l);bad+=s*PD[i];n+=s;"
            "r.querySelector('[data-c=\"'+i+'\"]').textContent=f((i+1)*20)+P;"
            "r.querySelector('[data-b=\"'+i+'\"]').textContent=f(n?bad/n*100:0,1)+P;"
            "var p=r.querySelector('[data-p=\"'+i+'\"]');p.textContent=f(Math.round(cum));p.dataset.v=cum;"
            "if(cum>bp){bp=cum;best=i}}"
            "for(var j=0;j<5;j++){var c=r.querySelector('[data-p=\"'+j+'\"]');c.style.fontWeight=j===best?'800':'';c.style.color=j===best?'var(--text-white)':''}"
            "r.querySelector('[data-o=best]').textContent=bp>0?T[0].replace('{b}',r.querySelectorAll('tbody tr')[best].cells[0].textContent).replace('{p}',f(Math.round(bp))):T[1]}"
            "r.addEventListener('input',run);run()})();</script>")


_CALC = {
    "en": dict(h="Credit cutoff calculator",
               intro="Enter the economics of your own product to see the break-even probability of default and how expected profit changes "
                     "as you approve more risk bands. It uses the five illustrative bands of the example above; the numbers are computed in your browser.",
               margin="Margin on a repaid loan", loss="Loss on a defaulted loan", size="Applicants per band",
               be="Break-even PD:", th=["Approve bands", "Cut-off rate", "Bad rate of approved", "Expected profit"],
               bands=["A only (PD 2%)", "A–B (PD up to 5%)", "A–C (PD up to 10%)", "A–D (PD up to 18%)", "All (PD up to 32%)"],
               best=["Highest expected profit: approve {b}, for {p}.", "No band is profitable with these numbers: review price or losses before approving."],
               note="Illustrative bands with fixed PDs. With your own data, use calibrated PDs by score band and check the constraints in step 3."),
    "es": dict(h="Calculadora del punto de corte",
               intro="Ingresa la economía de tu propio producto para ver la probabilidad de incumplimiento de equilibrio y cómo cambia la utilidad "
                     "esperada al aprobar más tramos de riesgo. Usa los cinco tramos ilustrativos del ejemplo anterior; los números se calculan en tu navegador.",
               margin="Margen de un crédito que se paga", loss="Pérdida de un crédito que cae en incumplimiento", size="Solicitantes por tramo",
               be="PD de equilibrio:", th=["Tramos aprobados", "Tasa de aprobación", "Tasa de malos de los aprobados", "Utilidad esperada"],
               bands=["Solo A (PD 2 %)", "A–B (PD hasta 5 %)", "A–C (PD hasta 10 %)", "A–D (PD hasta 18 %)", "Todos (PD hasta 32 %)"],
               best=["Mayor utilidad esperada: aprobar {b}, con {p}.", "Ningún tramo es rentable con estos números: revisa precio o pérdidas antes de aprobar."],
               note="Tramos ilustrativos con PD fijas. Con tus datos, usa PD calibradas por tramo de score y revisa las restricciones del paso 3."),
    "pt": dict(h="Calculadora do ponto de corte",
               intro="Informe a economia do seu próprio produto para ver a probabilidade de inadimplência de equilíbrio e como o lucro esperado muda "
                     "ao aprovar mais faixas de risco. Usa as cinco faixas ilustrativas do exemplo acima; os números são calculados no seu navegador.",
               margin="Margem de um empréstimo pago", loss="Perda de um empréstimo inadimplente", size="Proponentes por faixa",
               be="PD de equilíbrio:", th=["Faixas aprovadas", "Taxa de aprovação", "Taxa de maus dos aprovados", "Lucro esperado"],
               bands=["Só A (PD 2%)", "A–B (PD até 5%)", "A–C (PD até 10%)", "A–D (PD até 18%)", "Todas (PD até 32%)"],
               best=["Maior lucro esperado: aprovar {b}, com {p}.", "Nenhuma faixa é lucrativa com estes números: revise preço ou perdas antes de aprovar."],
               note="Faixas ilustrativas com PD fixas. Com os seus dados, use PD calibradas por faixa de score e confira as restrições do passo 3."),
}
def _churn_calc(lang, C):
    """Churn rate calculator: monthly churn, retention, annual equivalent, average lifetime, revenue lost. Runs in the browser."""
    loc = {"en": "en-US", "es": "es-CL", "pt": "pt-BR"}[lang]
    field = lambda k, v: (f'<label style="display:flex;flex-direction:column;justify-content:space-between;gap:6px;font-size:14px;color:#b0b8c8">{_e(C[k])}'
                          f'<input type="number" min="0" step="any" value="{v}" data-in="{k}" style="background:var(--bg-card);color:var(--text-white);'
                          f'border:1px solid var(--border-dark);border-radius:8px;padding:10px 12px;font-size:16px;width:100%"></label>')
    out = "".join(f'<tr><td style="width:62%">{_e(lbl)}</td><td data-o="{k}" style="font-weight:700;color:var(--text-white);white-space:nowrap"></td></tr>' for k, lbl in C["out"])
    return (f'<h2 id="calculator">{_e(C["h"])}</h2><p>{C["intro"]}</p>'
            '<div id="churn-calc" style="border:1px solid var(--border-dark);border-radius:14px;padding:20px;margin:8px 0 40px;background:rgba(255,255,255,0.02)">'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-bottom:18px">'
            + field("start", 1000) + field("lost", 50) + field("rev", 30) + '</div>'
            f'<div class="cmp-wrap"><table class="cmp-table" style="margin-bottom:12px"><tbody>{out}</tbody></table></div>'
            f'<p class="src" style="margin:10px 0 0">{_e(C["note"])}</p></div>'
            "<script>(function(){var r=document.getElementById('churn-calc');if(!r)return;"
            f"var L='{loc}',P='{"%" if lang in ("en", "pt") else " %"}',M={json.dumps(C['months'], ensure_ascii=False)},NA='—';"
            "function v(k){var x=parseFloat(r.querySelector('[data-in='+k+']').value);return isFinite(x)&&x>=0?x:0}"
            "function f(n,d){return n.toLocaleString(L,{minimumFractionDigits:d||0,maximumFractionDigits:d||0})}"
            "function o(k,t){r.querySelector('[data-o='+k+']').textContent=t}"
            "function run(){var s=v('start'),l=Math.min(v('lost'),v('start')),rv=v('rev'),m=s>0?l/s:0;"
            "o('churn',s>0?f(m*100,2)+P:NA);o('ret',s>0?f((1-m)*100,2)+P:NA);"
            "o('annual',s>0?f((1-Math.pow(1-m,12))*100,1)+P:NA);"
            "o('life',m>0?M.replace('{n}',f(1/m,1)):NA);"
            "o('lostrev',f(l*rv));o('lostyear',f(l*rv*12))}"
            "r.addEventListener('input',run);run()})();</script>")


_CHURN_CALC = {
    "en": dict(h="Churn rate calculator",
               intro="Enter your own numbers for one month. The results are computed in your browser; nothing is sent anywhere.",
               start="Customers at the start of the month", lost="Customers lost during the month", rev="Monthly revenue per customer",
               out=[("churn", "Monthly churn rate"), ("ret", "Monthly retention rate"), ("annual", "Annual churn equivalent"),
                    ("life", "Average customer lifetime"), ("lostrev", "Monthly revenue lost"), ("lostyear", "Revenue lost over the next 12 months")],
               months="{n} months",
               note="Assumes the monthly churn rate stays constant. Revenue lost over 12 months counts only the customers lost this month."),
    "es": dict(h="Calculadora de la tasa de churn",
               intro="Ingresa tus propios números de un mes. Los resultados se calculan en tu navegador; no se envía nada.",
               start="Clientes al inicio del mes", lost="Clientes perdidos durante el mes", rev="Ingreso mensual por cliente",
               out=[("churn", "Tasa de churn mensual"), ("ret", "Tasa de retención mensual"), ("annual", "Churn anual equivalente"),
                    ("life", "Vida media del cliente"), ("lostrev", "Ingreso mensual perdido"), ("lostyear", "Ingreso perdido en los próximos 12 meses")],
               months="{n} meses",
               note="Supone que la tasa de churn mensual se mantiene constante. El ingreso perdido en 12 meses cuenta solo los clientes perdidos este mes."),
    "pt": dict(h="Calculadora da taxa de churn",
               intro="Informe os seus próprios números de um mês. Os resultados são calculados no seu navegador; nada é enviado.",
               start="Clientes no início do mês", lost="Clientes perdidos durante o mês", rev="Receita mensal por cliente",
               out=[("churn", "Taxa de churn mensal"), ("ret", "Taxa de retenção mensal"), ("annual", "Churn anual equivalente"),
                    ("life", "Tempo médio de vida do cliente"), ("lostrev", "Receita mensal perdida"), ("lostyear", "Receita perdida nos próximos 12 meses")],
               months="{n} meses",
               note="Supõe que a taxa de churn mensal fica constante. A receita perdida em 12 meses conta só os clientes perdidos neste mês."),
}
def _delinq_calc(lang, C):
    """Delinquency rate calculator: 30+ and 90+ rates, early delinquency, expected loss on 90+. Runs in the browser."""
    loc = {"en": "en-US", "es": "es-CL", "pt": "pt-BR"}[lang]
    field = lambda k, v: (f'<label style="display:flex;flex-direction:column;justify-content:space-between;gap:6px;font-size:14px;color:#b0b8c8">{_e(C[k])}'
                          f'<input type="number" min="0" step="any" value="{v}" data-in="{k}" style="background:var(--bg-card);color:var(--text-white);'
                          f'border:1px solid var(--border-dark);border-radius:8px;padding:10px 12px;font-size:16px;width:100%"></label>')
    out = "".join(f'<tr><td style="width:62%">{_e(lbl)}</td><td data-o="{k}" style="font-weight:700;color:var(--text-white);white-space:nowrap"></td></tr>' for k, lbl in C["out"])
    return (f'<h2 id="calculator">{_e(C["h"])}</h2><p>{C["intro"]}</p>'
            '<div id="delinq-calc" style="border:1px solid var(--border-dark);border-radius:14px;padding:20px;margin:8px 0 40px;background:rgba(255,255,255,0.02)">'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin-bottom:18px">'
            + field("total", 10000000) + field("p30", 600000) + field("p90", 350000) + field("rec", 40) + '</div>'
            f'<div class="cmp-wrap"><table class="cmp-table" style="margin-bottom:12px"><tbody>{out}</tbody></table></div>'
            f'<p data-o="warn" style="margin:0;color:var(--accent-blue)"></p><p class="src" style="margin:10px 0 0">{_e(C["note"])}</p></div>'
            "<script>(function(){var r=document.getElementById('delinq-calc');if(!r)return;"
            f"var L='{loc}',P='{"%" if lang in ("en", "pt") else " %"}',W={json.dumps(C['warn'], ensure_ascii=False)},NA='—';"
            "function v(k){var x=parseFloat(r.querySelector('[data-in='+k+']').value);return isFinite(x)&&x>=0?x:0}"
            "function f(n,d){return n.toLocaleString(L,{minimumFractionDigits:d||0,maximumFractionDigits:d||0})}"
            "function o(k,t){r.querySelector('[data-o='+k+']').textContent=t}"
            "function run(){var t=v('total'),a=v('p30'),b=v('p90'),rc=Math.min(v('rec'),100)/100,bad=a>t||b>a;"
            "o('warn',bad?W:'');a=Math.min(a,t);b=Math.min(b,a);var el=b*(1-rc);"
            "o('r30',t>0?f(a/t*100,2)+P:NA);o('r90',t>0?f(b/t*100,2)+P:NA);o('early',t>0?f((a-b)/t*100,2)+P:NA);"
            "o('el',f(Math.round(el)));o('elp',t>0?f(el/t*100,2)+P:NA)}"
            "r.addEventListener('input',run);run()})();</script>")


_DELINQ_CALC = {
    "en": dict(h="Delinquency rate calculator",
               intro="Enter the balances of your own portfolio. The results are computed in your browser; nothing is sent anywhere.",
               total="Total portfolio balance", p30="Balance 30+ days past due", p90="Balance 90+ days past due", rec="Expected recovery on 90+ (%)",
               out=[("r30", "30+ delinquency rate"), ("r90", "90+ delinquency rate (NPL ratio)"), ("early", "Early delinquency (30–89 days)"),
                    ("el", "Expected loss on the 90+ balance"), ("elp", "Expected loss as a share of the portfolio")],
               warn="Check the inputs: the 30+ balance includes the 90+ balance and cannot exceed the portfolio.",
               note="Rates by balance. The 30+ balance includes loans 90+ days past due. Expected loss is a simple estimate: 90+ balance × (1 − recovery)."),
    "es": dict(h="Calculadora del índice de morosidad",
               intro="Ingresa los saldos de tu propia cartera. Los resultados se calculan en tu navegador; no se envía nada.",
               total="Saldo total de la cartera", p30="Saldo con 30 días o más de atraso", p90="Saldo con 90 días o más de atraso", rec="Recupero esperado de la mora a 90 días (%)",
               out=[("r30", "Morosidad a 30 días o más"), ("r90", "Morosidad a 90 días o más (cartera vencida)"), ("early", "Mora temprana (30 a 89 días)"),
                    ("el", "Pérdida esperada de la mora a 90 días"), ("elp", "Pérdida esperada sobre la cartera")],
               warn="Revisa los datos: el saldo con 30 días o más incluye el de 90 días o más y no puede superar la cartera.",
               note="Índices por saldo. El saldo con 30 días o más incluye los créditos con 90 días o más. La pérdida esperada es una estimación simple: saldo a 90 días × (1 − recupero)."),
    "pt": dict(h="Calculadora da taxa de inadimplência",
               intro="Informe os saldos da sua própria carteira. Os resultados são calculados no seu navegador; nada é enviado.",
               total="Saldo total da carteira", p30="Saldo com 30 dias ou mais de atraso", p90="Saldo com 90 dias ou mais de atraso", rec="Recuperação esperada acima de 90 dias (%)",
               out=[("r30", "Inadimplência acima de 30 dias"), ("r90", "Inadimplência acima de 90 dias (carteira vencida)"), ("early", "Atraso precoce (30 a 89 dias)"),
                    ("el", "Perda esperada do saldo acima de 90 dias"), ("elp", "Perda esperada sobre a carteira")],
               warn="Confira os dados: o saldo acima de 30 dias inclui o de 90 dias ou mais e não pode passar da carteira.",
               note="Taxas por saldo. O saldo acima de 30 dias inclui os créditos com 90 dias ou mais. A perda esperada é uma estimativa simples: saldo acima de 90 dias × (1 − recuperação)."),
}
_DEF_LABEL = {"en": "In short", "es": "En resumen", "pt": "Em resumo"}
# Tutorial T9 (1 min) incrustado en las guías de reject inference. YouTube: canal Thorcast AI.
_RI_VIDEO = {
    "es": dict(yt="F0EpEuGditc", dur="PT1M7S", name="Inferencia de rechazados (reject inference) en scoring de crédito, en 1 minuto",
               cap="Tutorial de 1 minuto: cómo se hace la inferencia de rechazados en Thorcast. Cifras de un dataset de demostración."),
    "en": dict(yt="YgE1gA7uiIw", dur="PT1M10S", name="Reject inference in credit scoring, in 1 minute",
               cap="1-minute tutorial: how reject inference works in Thorcast. Figures from a demo dataset."),
    "pt": dict(yt="aG27TiD866o", dur="PT1M10S", name="Inferência de rejeitados (reject inference) no credit scoring, em 1 minuto",
               cap="Tutorial de 1 minuto: como funciona a inferência de rejeitados na Thorcast. Números de um dataset de demonstração."),
}


def _ri_video_html(lang):
    v = _RI_VIDEO[lang]
    return (f'<figure style="margin:8px 0 36px"><video controls preload="none" playsinline poster="assets/videos/reject-inference.{lang}.jpg" '
            f'src="assets/videos/reject-inference.{lang}.mp4" aria-label="{_e(v["name"])}" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video>'
            f'<figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">{_e(v["cap"])} <a href="https://youtu.be/{v["yt"]}" style="color:var(--accent-blue)">YouTube ↗</a></figcaption></figure>')


def _ri_video_ld(lang):
    v = _RI_VIDEO[lang]
    return {"@type": "VideoObject", "name": v["name"], "description": v["cap"], "thumbnailUrl": BASE + f"assets/videos/reject-inference.{lang}.jpg",
            "uploadDate": "2026-11-30T12:00:00-03:00", "duration": v["dur"], "contentUrl": BASE + f"assets/videos/reject-inference.{lang}.mp4",
            "embedUrl": f"https://www.youtube.com/embed/{v['yt']}", "inLanguage": _LANG_ATTR[lang]}

import glossary_content as _GLC
import seo_phase2 as _SEO2
_SEO2.apply_all(_GLC, _TOPICS)  # phase-2 SEO expansions (2026-12-14)
for _l, _m in _TOPICS.items():  # SEO phase 3: link churn-in-insurance from churn prediction software
    if hasattr(_m, "CHURNSW") and _CHURN_INS[_l] not in _m.CHURNSW["MORE"]:
        _m.CHURNSW["MORE"] = list(_m.CHURNSW["MORE"]) + [_CHURN_INS[_l]]
_GL_BACK = {"DELINQ": [_GLC.VINTAGE, _GLC.ROLL, _GLC.RISKMODEL, _GLC.CHARGEOFF, _GLC.BADRATE], "CUTOFF": [_GLC.CHAMP, _GLC.KS, _GLC.SCORECARD, _GLC.CONFUSION, _GLC.BADRATE], "REJECT": [_GLC.CHAMP, _GLC.ALTDATA, _GLC.CALIB, _GLC.SWAPSET], "CREDITDEC": [_GLC.CHAMP, _GLC.PSI, _GLC.RISKMODEL, _GLC.PD, _GLC.SHAP], "AUTOML": [_GLC.WOE, _GLC.PSI, _GLC.GINI, _GLC.LEAKAGE, _GLC.SHAP, _GLC.DRIFT, _GLC.OVERFIT], "COLLECT": [_GLC.CHAMP, _GLC.ROLL, _GLC.LGD, _GLC.PROPENSITY, _GLC.CHARGEOFF], "CHAMPGUIDE": [_GLC.GINI, _GLC.CONFUSION, _GLC.DRIFT, _GLC.SWAPSET], "THINFILE": [_GLC.GINI, _GLC.SHAP], "CHURNWHAT": [_GLC.LIFT, _GLC.CLTV], "CHURNSW": [_GLC.LIFT, _GLC.LEAKAGE, _GLC.DRIFT, _GLC.CLTV, _GLC.PROPENSITY], "OPSTELCO": [], "CROSSSELL": [], "PRICING": [_GLC.CALIB, _GLC.LEAKAGE, _GLC.OVERFIT, _GLC.SHAP], "GROUPLIFE": [_GLC.ALTDATA, _GLC.LEAKAGE, _GLC.SHAP, _GLC.CALIB], "LEADS": [_GLC.PROPENSITY, _GLC.LIFT, _GLC.GINI, _GLC.LEAKAGE], "LONGEVITY": [_GLC.CALIB, _GLC.DRIFT, _GLC.OVERFIT, _GLC.SHAP], "QUOTA": [_GLC.LIFT, _GLC.PROPENSITY, _GLC.GINI, _GLC.CONFUSION], "CLTVACQ": [_GLC.CLTV, _GLC.PROPENSITY, _GLC.LIFT, _GLC.LEAKAGE], "AGENTSCREDIT": [_GLC.LEAKAGE, _GLC.CHAMP, _GLC.GINI, _GLC.OVERFIT], "AGENTGOV": [_GLC.PSI, _GLC.DRIFT, _GLC.CHAMP, _GLC.LEAKAGE]}


def _gl_more(key, lang):  # glossary back-links from the credit guides
    return [(t[lang]["FILE"], t[lang]["TERM"]) for t in _GL_BACK.get(key, [])]


for _key in ("CUTOFF", "REJECT", "COLLECT", "CHURNWHAT", "DELINQ", "CHURNSW", "CREDITDEC", "AUTOML", "CHAMPGUIDE", "THINFILE", "OPSTELCO", "CROSSSELL", "PRICING", "GROUPLIFE", "LEADS", "LONGEVITY", "QUOTA", "CLTVACQ", "AGENTSCREDIT", "AGENTGOV"):
    _mods = {l: _NS(**getattr(m, _key), DATE=m.DATE) for l, m in _TOPICS.items()}
    for lang, G in _mods.items():
        _b = [(f"<h2>{_e(h)}</h2>" if h else "") + x for h, x in G.SECTIONS]
        if getattr(G, "DEF", None):
            _b.insert(0, f'<div class="article-footer-cta" style="margin:0 0 28px;font-style:normal"><strong>{_DEF_LABEL[lang]}:</strong> {G.DEF}</div>')
        if _key == "CUTOFF":
            _i = next(i for i, x in enumerate(_b) if 'class="cmp-table"' in x)  # after the worked example
            _b.insert(_i + 1, _cutoff_calc(lang, _CALC[lang]))
        if _key == "REJECT":
            _b.insert(1, _ri_video_html(lang))
        if getattr(G, "CALC", None) == "churn":
            _i = next(i for i, x in enumerate(_b) if "<sup>12</sup>" in x)  # after the formula section
            _b.insert(_i + 1, _churn_calc(lang, _CHURN_CALC[lang]))
        if getattr(G, "CALC", None) == "delinq":
            _i = next(i for i, x in enumerate(_b) if re.search(r"10[.,]000[.,]000", x))  # after the formula section
            _b.insert(_i + 1, _delinq_calc(lang, _DELINQ_CALC[lang]))
        if getattr(G, "VIDEO", None):
            _v = G.VIDEO
            _b.insert(2 if getattr(G, "DEF", None) else 1,
                      f'<figure style="margin:8px 0 36px"><video controls preload="none" playsinline poster="{_v["poster"]}" src="{_v["src"]}" '
                      f'aria-label="{_e(_v["name"])}" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video>'
                      f'<figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">{_e(_v["cap"])}</figcaption></figure>')
        _b.append(f"<h2>{ {'en': 'Frequently asked questions', 'es': 'Preguntas frecuentes', 'pt': 'Perguntas frequentes'}[lang] }</h2>"
                  + "".join(f'<div class="faq-item"><h3>{_e(q)}</h3><p>{_e(a)}</p></div>' for q, a in G.FAQ))
        _b.append(f"<h2>{ {'en': 'Keep reading', 'es': 'Sigue leyendo', 'pt': 'Continue lendo'}[lang] }</h2><ul>"
                  + "".join(f'<li><a href="{f}">{_e(t)}</a></li>' for f, t in list(G.MORE) + _gl_more(_key, lang)) + "</ul>")
        _faq_ld = {"@type": "FAQPage", "inLanguage": _LANG_ATTR[lang], "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in G.FAQ]}
        page(G.FILE, lang, G.TITLE, G.DESC, G.TAG, G.H1, G.META, "\n".join(_b), cta(lang), [_article_ld(G, lang), _faq_ld] + ([_ri_video_ld(lang)] if _key == "REJECT" else [])
            + ([{"@type": "VideoObject", "name": G.VIDEO["name"], "description": G.VIDEO["cap"], "thumbnailUrl": BASE + G.VIDEO["poster"],
                 "uploadDate": "2026-11-20T09:00:00-03:00", "contentUrl": BASE + G.VIDEO["src"], "inLanguage": _LANG_ATTR[lang]}] if getattr(G, "VIDEO", None) else []), G.CRUMB, alternates=_alts(_mods))

# ---------- Glossary (EN / ES / PT): index + one page per term, DefinedTerm / DefinedTermSet schema
import glossary_content as _GL
import seo_calcs as _SC
_GL_LANGS = ("en", "es", "pt")
_GL_DEF = {"en": "Definition", "es": "Definición", "pt": "Definição"}
for lang in _GL_LANGS:
    _ix = _GL.INDEX[lang]
    _set_id = BASE + _ix["FILE"] + "#set"
    _alts_ix = [(_LANG_ATTR[l], _GL.INDEX[l]["FILE"]) for l in _GL_LANGS] + [("x-default", _GL.INDEX["en"]["FILE"])]
    for T_ in _GL.TERMS:
        G = T_[lang]
        _b = [f'<div class="article-footer-cta" style="margin:0 0 28px;font-style:normal"><strong>{_GL_DEF[lang]}:</strong> {_e(G["SHORT"])}</div>']
        _b += [f"<h2>{_e(h)}</h2>{x}" for h, x in G["SECTIONS"]]
        if G.get("CALC") == "badrate":  # interactive calculators (tools/seo_calcs.py, 2026-12-16)
            _b.insert(4, _SC.badrate_calc(lang))  # after "Calculation by score band"
        elif G.get("CALC") == "ks":
            _b.insert(3, _SC.ks_calc(lang))  # after the worked example
        elif G.get("CALC") == "cltv":
            _b.insert(2, _SC.cltv_calc(lang))  # after "A simple formula" (2026-12-22)
        _b.append(f"<h2>{ {'en': 'Frequently asked questions', 'es': 'Preguntas frecuentes', 'pt': 'Perguntas frequentes'}[lang] }</h2>"
                  + "".join(f'<div class="faq-item"><h3>{_e(q)}</h3><p>{_e(a)}</p></div>' for q, a in G["FAQ"]))
        _b.append(f"<h2>{ {'en': 'Related terms and guides', 'es': 'Términos y guías relacionados', 'pt': 'Termos e guias relacionados'}[lang] }</h2><ul>"
                  + "".join(f'<li><a href="{f}">{_e(t)}</a></li>' for f, t in G["MORE"]) + "</ul>")
        _term_ld = {"@type": "DefinedTerm", "@id": BASE + G["FILE"] + "#term", "name": G["TERM"], "description": G["SHORT"], "url": BASE + G["FILE"],
                    "inLanguage": _LANG_ATTR[lang], "inDefinedTermSet": {"@type": "DefinedTermSet", "@id": _set_id, "name": _ix["H1"], "url": BASE + _ix["FILE"]}}
        _art = {"@type": "Article", "headline": G["TITLE"], "description": G["DESC"], "url": BASE + G["FILE"], "inLanguage": _LANG_ATTR[lang],
                "datePublished": _GL.DATE, "dateModified": G.get("MODIFIED", _GL.DATE), "author": ORG, "publisher": ORG, "image": OG, "about": {"@id": BASE + G["FILE"] + "#term"}}
        _faq_ld = {"@type": "FAQPage", "inLanguage": _LANG_ATTR[lang], "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in G["FAQ"]]}
        page(G["FILE"], lang, G["TITLE"] + " — Thorcast.AI", G["DESC"], _ix["TAG"], G.get("H1", G["TERM"]), _ix["META"], "\n".join(_b), cta(lang),
             [_term_ld, _art, _faq_ld], G["TERM"], alternates=[(_LANG_ATTR[l], T_[l]["FILE"]) for l in _GL_LANGS] + [("x-default", T_["en"]["FILE"])])
    _items = "".join(f'<div class="faq-item"><h2><a href="{T_[lang]["FILE"]}" style="color:inherit">{_e(T_[lang]["TERM"])}</a></h2>'
                     f'<p>{_e(T_[lang]["SHORT"])}</p><p><a href="{T_[lang]["FILE"]}" style="color:var(--accent-blue);font-weight:700">{_ix["OPEN"]}</a></p></div>'
                     for T_ in sorted(_GL.TERMS, key=lambda t: t[lang]["TERM"].lower()))
    _set_ld = {"@type": "DefinedTermSet", "@id": _set_id, "name": _ix["H1"], "description": _ix["DESC"], "url": BASE + _ix["FILE"], "inLanguage": _LANG_ATTR[lang],
               "publisher": ORG, "hasDefinedTerm": [{"@type": "DefinedTerm", "@id": BASE + T_[lang]["FILE"] + "#term", "name": T_[lang]["TERM"],
                                                     "description": T_[lang]["SHORT"], "url": BASE + T_[lang]["FILE"]} for T_ in _GL.TERMS]}
    page(_ix["FILE"], lang, _ix["TITLE"], _ix["DESC"], _ix["TAG"], _ix["H1"], _ix["META"], _ix["INTRO"] + _items, cta(lang), _set_ld, _ix["CRUMB"], alternates=_alts_ix)

# ---------- "Alternatives to <rival>" (EN / ES / PT)
import alternatives_content as _ALT
try:  # SEO phase 3 (2026-12-14): richer alternatives pages + FICO / Provenir alternatives
    from seo_phase3 import alt_content as _A3
    _ALT.FILES.update(_A3.NEW_FILES)
    _ALT.RIVAL.update(_A3.NEW_RIVAL)
except ImportError:
    _A3 = None
_OR = {"en": " or ", "es": " o ", "pt": " ou "}
for _c in [c for c in COMPARE if c["name"] in _ALT.FILES]:
    _n, _files = _c["name"], _ALT.FILES[_c["name"]]
    _others = [o for o in COMPARE if o["name"] in _ALT.FILES and o is not _c]
    for lang in LANGS:
        U, R, L = _ALT.UI[lang], _ALT.RIVAL[_n][lang], _c[lang]
        _oth = [f'<a href="{cfile(o["base"], lang)}">{_e(o["name"])}</a>' for o in _others]
        _oth_txt = ", ".join(_oth[:-1]) + _OR[lang] + _oth[-1]
        _rows = [k for k in _c["rows"] if k not in ("agents", "fit")]  # no TERRA mention; fit is covered by the text
        _tbl = (f'<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Thorcast.AI</th><th>{_e(_n)}</th></tr></thead><tbody>'
                + "".join(f"<tr><td>{_e(LABELS[lang][k])}</td><td>{T[lang][k]}</td><td>{L['them'][k]}</td></tr>" for k in _rows) + "</tbody></table></div>")
        _faq = [(q.format(n=_n), a.format(n=_n, answer=R["answer"])) for q, a in U["faq"]]
        _src = U["src"].format(n=_n) + " · ".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer">{t}</a>' for u, t in _c["sources"]) + U["tm"].format(tm=_c["tm"][lang])
        _more = ([(cfile(_c["base"], lang), U["vs"].format(n=_n))] + [(_ALT.FILES[o["name"]][lang], U["h1"].format(n=o["name"])) for o in _others] + _ALT.GUIDES[lang])
        _b = [f"<p>{_e(R['why'])}</p>",
              f"<h2>{_e(U['types_h'])}</h2>" + "".join(f'<div class="faq-item"><h3>{_e(h)}</h3><p>{t.format(others=_oth_txt) if "{others}" in t else _e(t)}</p></div>' for h, t in U["types"]),
              f"<h2>{_e(U['us_h'].format(n=_n))}</h2><p>{_e(R['answer'])}</p><ul>" + "".join(f"<li>{x}</li>" for x in WHY[lang]) + "</ul>",
              f"<h2>{_e(U['glance_h'].format(n=_n))}</h2>" + _tbl + f'<p class="src">{_src}</p>',
              f"<h2>{_e(U['eval_h'])}</h2><ol>" + "".join(f"<li>{_e(x)}</li>" for x in U["eval"]) + "</ol>",
              f"<h2>{_e(U['faq_h'])}</h2>" + "".join(f'<div class="faq-item"><h3>{_e(q)}</h3><p>{_e(a)}</p></div>' for q, a in _faq),
              f"<h2>{_e(U['more_h'])}</h2><ul>" + "".join(f'<li><a href="{f}">{_e(t)}</a></li>' for f, t in _more) + "</ul>"]
        _b[0] = f'<p style="font-size:18px">{_e(R["why"])}</p>'
        if _A3:
            _P = _A3.PROFILES
            _names = [x for x in _A3.ORDER if x != _n]
            _vs = {o["name"]: cfile(o["base"], lang) for o in COMPARE}
            _prof = "".join(
                f'<div class="faq-item"><h3>{_e(x)}</h3><p>{_e(_P[x][lang]["what"])}</p><ul>'
                f'<li><strong>{_A3.UI[lang]["best"]}</strong> {_e(_P[x][lang]["best_for"])}</li>'
                f'<li><strong>{_A3.UI[lang]["strengths"]}</strong> {_e(_P[x][lang]["strengths"])}</li>'
                f'<li><strong>{_A3.UI[lang]["consider"]}</strong> {_e(_P[x][lang]["consider"])}</li></ul>'
                + (f'<p><a href="{_vs[x]}">{_A3.UI[lang]["vs_link"].format(n=_e(x))}</a></p>' if x in _vs else "") + "</div>"
                for x in _names)
            _t3 = (f'<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th>' + "".join(f"<th>{h}</th>" for h in _A3.TABLE_COLS[lang]) + "</tr></thead><tbody>"
                   + "".join(f"<tr><td><strong>{_e(x)}</strong></td>" + "".join(f"<td>{_e(v)}</td>" for v in _A3.TABLE[x][lang]) + "</tr>" for x in [_n] + _names)
                   + "</tbody></table></div>")
            _top = _A3.TOP[_n][lang]
            _b.insert(1, f"<h2>{_e(_A3.UI[lang]['top_h'])}</h2><ul>" + "".join(f"<li><strong>{_e(k)}:</strong> {_e(v)}</li>" for k, v in _top) + "</ul>")
            _b.insert(3, f"<h2>{_e(_A3.UI[lang]['list_h'].format(n=_n))}</h2>" + _prof)
            _b.insert(4, f"<h2>{_e(_A3.UI[lang]['table_h'].format(n=_n))}</h2>" + _t3 + f'<p class="src">{_A3.UI[lang]["table_note"]}</p>')
            _i = next(i for i, x in enumerate(_b) if x.startswith(f"<h2>{_e(U['eval_h'])}</h2>"))
            _b.insert(_i, f"<h2>{_e(_A3.UI[lang]['how_h'])}</h2>" + _A3.UI[lang]["how"])
            _faq = _faq + list(_A3.EXTRA_FAQ[_n][lang])
            _fi = next(i for i, x in enumerate(_b) if x.startswith(f"<h2>{_e(U['faq_h'])}</h2>"))
            _b[_fi] = f"<h2>{_e(U['faq_h'])}</h2>" + "".join(f'<div class="faq-item"><h3>{_e(q)}</h3><p>{_e(a)}</p></div>' for q, a in _faq)
            _mi = len(_b) - 1
            _b[_mi] = _b[_mi].replace("</ul>", "".join(f'<li><a href="{f}">{_e(t)}</a></li>' for f, t in _A3.MORE[lang]) + "</ul>")
            if _n == "FICO Platform":
                _b[_mi] = _b[_mi].replace("</ul>", f'<li><a href="{_FMB[lang][0]}">{_e(_FMB[lang][1])}</a></li></ul>')
        _f = _files[lang]
        _ld = [{"@type": "Article", "headline": U["h1"].format(n=_n), "description": U["desc"].format(n=_n), "url": BASE + _f, "inLanguage": _LANG_ATTR[lang],
                "datePublished": _ALT.DATE, "dateModified": _ALT.DATE, "author": ORG, "publisher": ORG, "image": OG,
                "about": [{"@type": "SoftwareApplication", "name": "Thorcast.AI", "applicationCategory": "BusinessApplication", "url": BASE},
                          {"@type": "SoftwareApplication", "name": _n, "applicationCategory": "BusinessApplication", "url": _c["url"]}]},
               {"@type": "FAQPage", "inLanguage": _LANG_ATTR[lang], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq]}]
        if _A3:
            _ld[0]["dateModified"] = "2026-12-14"
            _ld[1]["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq]
        _ttl = _A3.TITLES[_n][lang] if _A3 else U["title"].format(n=_n)
        _meta = _A3.UI[lang]["meta"] if _A3 else U["meta"]
        page(_f, lang, _ttl, U["desc"].format(n=_n), U["tag"], U["h1"].format(n=_n), _meta, "\n".join(_b), cta(lang), _ld,
             U["crumb"].format(n=_n), alternates=[(_LANG_ATTR[l], _files[l]) for l in LANGS] + [("x-default", _files["en"])])


# ---------- SEO phase 3 (2026-12-14): new standalone pages (Dataiku vs DataRobot, churn in insurance)
import importlib as _il, pkgutil as _pk, seo_phase3 as _S3
for _m in sorted(m.name for m in _pk.iter_modules(_S3.__path__)):
    _mod = _il.import_module(f"seo_phase3.{_m}")
    if not hasattr(_mod, "PAGES"):
        continue
    _P3 = _mod.PAGES
    _alts3 = [(_LANG_ATTR[l], _P3[l]["FILE"]) for l in ("en", "es", "pt")] + [("x-default", _P3["en"]["FILE"])]
    for lang, G in _P3.items():
        _b = [G.get("INTRO", "")] + [(f"<h2>{_e(h)}</h2>" if h else "") + x for h, x in G["SECTIONS"]]
        if G.get("DEF"):
            _b.insert(0, f'<div class="article-footer-cta" style="margin:0 0 28px;font-style:normal"><strong>{ {"en": "In short", "es": "En breve", "pt": "Em resumo"}[lang] }:</strong> {G["DEF"]}</div>')
        _b.append(f"<h2>{ {'en': 'Frequently asked questions', 'es': 'Preguntas frecuentes', 'pt': 'Perguntas frequentes'}[lang] }</h2>"
                  + "".join(f'<div class="faq-item"><h3>{_e(q)}</h3><p>{_e(a)}</p></div>' for q, a in G["FAQ"]))
        _b.append(f"<h2>{ {'en': 'Keep reading', 'es': 'Sigue leyendo', 'pt': 'Continue lendo'}[lang] }</h2><ul>"
                  + "".join(f'<li><a href="{f}">{_e(t)}</a></li>' for f, t in G["MORE"]) + "</ul>")
        _ld3 = [{"@type": "Article", "headline": G["H1"], "description": G["DESC"], "url": BASE + G["FILE"], "inLanguage": _LANG_ATTR[lang],
                 "datePublished": G.get("DATE", "2026-12-14"), "dateModified": G.get("DATE", "2026-12-14"), "author": ORG, "publisher": ORG, "image": OG, "about": {"@type": "Thing", "name": G["ABOUT"]}},
                {"@type": "FAQPage", "inLanguage": _LANG_ATTR[lang], "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in G["FAQ"]]}]
        page(G["FILE"], lang, G["TITLE"], G["DESC"], G["TAG"], G["H1"], G["META"], "\n".join(_b), cta(lang), _ld3, G["CRUMB"], alternates=_alts3)
