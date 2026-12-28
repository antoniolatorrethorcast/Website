"""One 'alternatives' page per language (2026-12-28). It replaces the 18 'Alternatives to <rival>' pages, which shared ~81% of their text.
Rendered by tools/build_compare_faq.py. Every old URL becomes an instant redirect to its section here (GitHub Pages has no 301).
Vendor facts come from compare_content.COMPARE and seo_phase3/alt_content.py (vendor pages checked November 2026)."""

FILES = {"en": "predictive-analytics-platform-alternatives.html",
         "es": "alternativas-plataformas-analitica-predictiva.html",
         "pt": "alternativas-plataformas-analise-preditiva.html"}
DATE = "2026-12-28"
ORDER = ["DataRobot", "Dataiku", "H2O.ai", "SAS Viya", "FICO Platform", "Provenir"]
ANCHOR = {"DataRobot": "datarobot", "Dataiku": "dataiku", "H2O.ai": "h2o-ai", "SAS Viya": "sas-viya", "FICO Platform": "fico", "Provenir": "provenir"}


PT_FEM = ("FICO Platform", "Provenir")  # "à FICO Platform", "à Provenir"


def rival_h(name, lang):
    h = UI[lang]["rival_h"].format(n=name)
    return h.replace("Alternativas ao ", "Alternativas à ") if lang == "pt" and name in PT_FEM else h


def link(name, lang):
    return FILES[lang] + "#" + ANCHOR[name]


UI = {
    "en": dict(
        title="Alternatives to DataRobot, Dataiku, SAS and FICO (2026)",
        h1="Alternatives to DataRobot, Dataiku, H2O.ai, SAS Viya, FICO and Provenir",
        desc="Alternatives to DataRobot, Dataiku, H2O.ai, SAS Viya, FICO Platform and Provenir, compared by need, deployment, AutoML, scorecards and data.",
        tag="ALTERNATIVES", meta="Thorcast.AI · Updated December 28, 2026", crumb="Platform alternatives",
        intro="Which platform fits depends on the job: building credit scorecards, running many AI projects, or making real-time decisions. Start with the platform you use or evaluate today, or go straight to the table that compares them all.",
        jump="Go to your platform:", table_h="All the platforms compared", rival_h="Alternatives to {n}",
        us="How Thorcast.AI helps:", full="Full comparison: Thorcast.AI vs {n}", src="Sources, checked November 2026: ",
        prof_h="Each platform in brief", free_q="Is there a free or open-source alternative?", risk_q="Which platform is best for credit risk?"),
    "es": dict(
        title="Alternativas a DataRobot, Dataiku, SAS y FICO (2026)",
        h1="Alternativas a DataRobot, Dataiku, H2O.ai, SAS Viya, FICO y Provenir",
        desc="Alternativas a DataRobot, Dataiku, H2O.ai, SAS Viya, FICO Platform y Provenir, comparadas por necesidad, despliegue, AutoML, scorecards y datos.",
        tag="ALTERNATIVAS", meta="Thorcast.AI · Actualizado el 28 de diciembre de 2026", crumb="Alternativas por plataforma",
        intro="Qué plataforma conviene depende del trabajo: construir scorecards de crédito, manejar muchos proyectos de IA o tomar decisiones en tiempo real. Empieza por la plataforma que usas o evalúas hoy, o ve directo a la tabla que las compara todas.",
        jump="Ve a tu plataforma:", table_h="Todas las plataformas comparadas", rival_h="Alternativas a {n}",
        us="Cómo ayuda Thorcast.AI:", full="Comparativa completa: Thorcast.AI vs {n}", src="Fuentes, revisadas en noviembre de 2026: ",
        prof_h="Cada plataforma en breve", free_q="¿Hay una alternativa gratuita o de código abierto?", risk_q="¿Qué plataforma es mejor para riesgo de crédito?"),
    "pt": dict(
        title="Alternativas ao DataRobot, Dataiku, SAS e FICO (2026)",
        h1="Alternativas ao DataRobot, Dataiku, H2O.ai, SAS Viya, FICO e Provenir",
        desc="Alternativas ao DataRobot, Dataiku, H2O.ai, SAS Viya, FICO Platform e Provenir, comparadas por necessidade, implantação, AutoML, scorecards e dados.",
        tag="ALTERNATIVAS", meta="Thorcast.AI · Atualizado em 28 de dezembro de 2026", crumb="Alternativas por plataforma",
        intro="A plataforma certa depende do trabalho: construir scorecards de crédito, conduzir muitos projetos de IA ou tomar decisões em tempo real. Comece pela plataforma que você usa ou avalia hoje, ou vá direto à tabela que compara todas.",
        jump="Vá para a sua plataforma:", table_h="Todas as plataformas comparadas", rival_h="Alternativas ao {n}",
        us="Como a Thorcast.AI ajuda:", full="Comparação completa: Thorcast.AI vs {n}", src="Fontes, verificadas em novembro de 2026: ",
        prof_h="Cada plataforma em resumo", free_q="Existe uma alternativa gratuita ou de código aberto?", risk_q="Qual plataforma é melhor para risco de crédito?"),
}

_MOVED = {"en": "This page is now part of", "es": "Esta página ahora es parte de", "pt": "Esta página agora faz parte de"}


def stub(name, lang, base):
    """Instant redirect: Google treats a 0-second meta refresh as a permanent redirect."""
    to, h1 = link(name, lang), UI[lang]["h1"]
    return (f'<!DOCTYPE html>\n<html lang="{"pt-BR" if lang == "pt" else lang}">\n<head>\n<meta charset="utf-8"/>\n<title>{h1}</title>\n'
            f'<meta http-equiv="refresh" content="0; url={to}"/>\n<link rel="canonical" href="{base}{FILES[lang]}"/>\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1"/>\n</head>\n<body>\n<p>{_MOVED[lang]} <a href="{to}">{h1}</a>.</p>\n</body>\n</html>\n')
