"""SEO phase 3 (2026-12-14): FICO Model Builder / FICO Analytics Workbench vs Thorcast.AI, scorecard modeling (EN/ES/PT).

FICO facts: only what fico.com showed on 14 Dec 2026 (the Model Builder and Analytics Workbench product URLs redirect to
FICO Platform > AI Models, and that page's own capability list) plus the FICO Platform entry of compare_content.COMPARE
(AutoML, third-party data, deployment, getting started, fit; verified November 2026). No pricing, customers or ratings.
Thorcast column: verbatim from compare_content.T (verified claims only). Thorcast.AI wrote the page and says so."""
import html

import compare_content as _CC

_e = html.escape
_FP = {c["name"]: c for c in _CC.COMPARE}["FICO Platform"]
_T = _CC.T

_U_MB = "https://www.fico.com/en/products/fico-model-builder"
_U_AW = "https://www.fico.com/en/products/fico-analytics-workbench"
_U_AI = "https://www.fico.com/en/platform/ai-models"


def _a(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener noreferrer">{_e(t)}</a>'


def _ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def _vs(lang, base):
    return base + {"en": ".html", "es": "-es.html", "pt": "-pt.html"}[lang]


_ALT = {"en": "predictive-analytics-platform-alternatives.html#fico", "es": "alternativas-plataformas-analitica-predictiva.html#fico", "pt": "alternativas-plataformas-analise-preditiva.html#fico"}
_SCORECARD = {"en": "credit-scorecard.html", "es": "que-es-un-scorecard-de-credito.html", "pt": "o-que-e-scorecard-de-credito.html"}
_GUIDE = {"en": "how-to-choose-credit-scoring-software.html", "es": "como-elegir-software-scoring-crediticio.html", "pt": "como-escolher-software-de-credit-scoring.html"}
_REJECT = {"en": "reject-inference-analysis.html", "es": "analisis-inferencia-de-rechazados.html", "pt": "analise-inferencia-de-rejeitados.html"}
_WOE = {"en": "weight-of-evidence.html", "es": "peso-de-la-evidencia-woe.html", "pt": "peso-da-evidencia-woe.html"}
_FAQ_GINI = {"en": "faq.html#gini-uplift", "es": "preguntas-frecuentes.html#gini-uplift", "pt": "perguntas-frequentes.html#gini-uplift"}

# FICO cells: AI Models page (14 Dec 2026) for the modeling rows; compare_content FICO Platform `them` (Nov 2026) for the rest.
_FICO_ROWS = {
    "en": [
        ("What it is", "The AI Models capability of FICO Platform, where FICO's product pages for FICO Model Builder and FICO Analytics Workbench now lead.", "what"),
        ("How models are built", "Predictive analytic and machine learning models developed with patented interpretable modeling techniques; models are authored, tested, simulated and deployed across the AI lifecycle, in an enterprise decision asset repository.", "agents"),
        ("AutoML", _e(_FP["en"]["them"]["automl"]), "automl"),
        ("Scorecard tooling", "Segmented scorecards and binning, plus what-if simulation of approving previously declined customers with reject inference, data visualizations and banking characteristic libraries.", "credit"),
        ("Explainability &amp; documentation", "Interpretable modeling, analytically and heuristically derived decision trees for decision-level explainability, and explainable-first ML architectures for real-time decisions.", "explain"),
        ("Third-party data", _e(_FP["en"]["them"]["enrich"]), "enrich"),
        ("Deployment", _e(_FP["en"]["them"]["deploy"]) + " Open model execution runs models built elsewhere (PMML, SAS, R, Python, Scala and more) through FICO Platform APIs.", "deploy"),
        ("Getting started", _e(_FP["en"]["them"]["start"]), "start"),
        ("Best fit", _e(_FP["en"]["them"]["fit"]), "fit"),
    ],
    "es": [
        ("Qué es", "La capacidad AI Models de FICO Platform, adonde hoy llevan las páginas de producto de FICO Model Builder y FICO Analytics Workbench.", "what"),
        ("Cómo se construyen los modelos", "Modelos analíticos predictivos y de machine learning desarrollados con técnicas de modelamiento interpretable patentadas; los modelos se crean, prueban, simulan y despliegan a lo largo del ciclo de vida de la IA, en un repositorio empresarial de activos de decisión.", "agents"),
        ("AutoML", _e(_FP["es"]["them"]["automl"]), "automl"),
        ("Herramientas de scorecard", "Scorecards segmentados y binning, más simulación what-if de aprobar clientes antes rechazados con inferencia de rechazados, visualizaciones de datos y bibliotecas de características bancarias.", "credit"),
        ("Explicabilidad y documentación", "Modelamiento interpretable, árboles de decisión derivados analítica y heurísticamente para explicar cada decisión y arquitecturas de ML explicables desde el diseño para decisiones en tiempo real.", "explain"),
        ("Datos de terceros", _e(_FP["es"]["them"]["enrich"]), "enrich"),
        ("Despliegue", _e(_FP["es"]["them"]["deploy"]) + " La ejecución abierta de modelos corre modelos hechos en otras herramientas (PMML, SAS, R, Python, Scala y más) mediante las API de FICO Platform.", "deploy"),
        ("Cómo empezar", _e(_FP["es"]["them"]["start"]), "start"),
        ("Para quién conviene", _e(_FP["es"]["them"]["fit"]), "fit"),
    ],
    "pt": [
        ("O que é", "A capacidade AI Models da FICO Platform, para onde hoje levam as páginas de produto do FICO Model Builder e do FICO Analytics Workbench.", "what"),
        ("Como os modelos são construídos", "Modelos analíticos preditivos e de machine learning desenvolvidos com técnicas de modelagem interpretável patenteadas; os modelos são criados, testados, simulados e implantados ao longo do ciclo de vida da IA, em um repositório corporativo de ativos de decisão.", "agents"),
        ("AutoML", _e(_FP["pt"]["them"]["automl"]), "automl"),
        ("Ferramentas de scorecard", "Scorecards segmentados e binning, além de simulação what-if de aprovar clientes antes recusados com inferência de rejeitados, visualizações de dados e bibliotecas de características bancárias.", "credit"),
        ("Explicabilidade e documentação", "Modelagem interpretável, árvores de decisão derivadas analítica e heuristicamente para explicar cada decisão e arquiteturas de ML explicáveis desde o projeto para decisões em tempo real.", "explain"),
        ("Dados de terceiros", _e(_FP["pt"]["them"]["enrich"]), "enrich"),
        ("Implantação", _e(_FP["pt"]["them"]["deploy"]) + " A execução aberta de modelos roda modelos feitos em outras ferramentas (PMML, SAS, R, Python, Scala e outros) por meio das APIs da FICO Platform.", "deploy"),
        ("Como começar", _e(_FP["pt"]["them"]["start"]), "start"),
        ("Para quem é", _e(_FP["pt"]["them"]["fit"]), "fit"),
    ],
}


def _table(lang):
    head = {"en": "FICO Platform (AI Models)", "es": "FICO Platform (AI Models)", "pt": "FICO Platform (AI Models)"}[lang]
    # T values carry their own verified markup (strong, internal links); FICO cells are escaped above.
    rows = "".join(f"<tr><td>{label}</td><td>{_T[lang][k]}</td><td>{fico}</td></tr>" for label, fico, k in _FICO_ROWS[lang])
    return ('<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Thorcast.AI</th><th>' + head + "</th></tr></thead><tbody>"
            + rows + "</tbody></table></div>")


def _src(lang):
    lead = {"en": "Sources (FICO's own site, checked December 14, 2026): ",
            "es": "Fuentes (sitio de FICO, revisado el 14 de diciembre de 2026): ",
            "pt": "Fontes (site da FICO, verificado em 14 de dezembro de 2026): "}[lang]
    rest = {"en": "The AutoML, third-party data, deployment, getting started and best fit rows come from FICO Platform pages checked in November 2026 (see ",
            "es": "Las filas de AutoML, datos de terceros, despliegue, cómo empezar y para quién conviene vienen de páginas de FICO Platform revisadas en noviembre de 2026 (ver ",
            "pt": "As linhas de AutoML, dados de terceiros, implantação, como começar e para quem é vêm de páginas da FICO Platform verificadas em novembro de 2026 (veja "}[lang]
    tm = {"en": "FICO and FICO Platform are trademarks of Fair Isaac Corporation.",
          "es": "FICO y FICO Platform son marcas registradas de Fair Isaac Corporation.",
          "pt": "FICO e FICO Platform são marcas registradas da Fair Isaac Corporation."}[lang]
    vs = _vs(lang, "thorcast-vs-fico")
    return (f'<p class="src">{lead}{_a(_U_MB, "FICO Model Builder")} · {_a(_U_AW, "FICO Analytics Workbench")} · {_a(_U_AI, "FICO Platform › AI Models")}. '
            f'{rest}<a href="{vs}">Thorcast.AI vs FICO Platform</a>). {_e(tm)}</p>')


# ---------------------------------------------------------------- EN
def _en():
    L = "en"
    vf = _vs(L, "thorcast-vs-fico")
    return dict(
        FILE="thorcast-vs-fico-model-builder.html",
        TITLE="FICO Model Builder vs Thorcast.AI: Scorecard Modeling (2026)",
        DESC="FICO Model Builder and FICO Analytics Workbench now lead to FICO Platform AI Models. See how its scorecard modeling compares with Thorcast.AI.",
        H1="FICO Model Builder and Analytics Workbench vs Thorcast.AI: scorecard modeling",
        TAG="COMPARISON",
        META="Thorcast.AI · Updated December 14, 2026 · 9 min read",
        CRUMB="FICO Model Builder vs Thorcast.AI",
        ABOUT="FICO Model Builder",
        DEF=("FICO's product pages for FICO Model Builder and FICO Analytics Workbench now lead to the AI Models page of FICO Platform, "
             "where FICO presents its interpretable modeling, segmented scorecards, binning and reject inference. "
             "Thorcast.AI is a predictive analytics platform where AI agents prepare the data and build, compare and explain credit risk models, "
             "with third-party data built in and decision layers that set cutoffs with economic impact."),
        INTRO=("<p>Many credit risk teams still search for <strong>FICO Model Builder</strong> or <strong>FICO Analytics Workbench</strong>: the names are "
               "familiar to anyone who has built a scorecard in a bank. If you look for them today, you will find that FICO's product pages for both now lead "
               "to the AI Models page of FICO Platform. In other words, the modeling capabilities formerly sold under those names are presented today as the "
               "AI Models capability of FICO Platform.</p>"
               "<p>This page explains where those capabilities are, what FICO publishes about them, and how they compare with another way to build credit "
               "models. <strong>Thorcast.AI wrote this page.</strong> We make a predictive analytics platform for banks, insurers, telcos and retailers, so "
               "we are one of the options you might weigh. To keep the comparison fair, every FICO statement comes from FICO's own site, and we add no "
               "pricing, ratings or claims beyond it.</p>"),
        SECTIONS=[
            ("Where FICO Model Builder and Analytics Workbench are today",
             f"<p>On December 14, 2026, FICO's product pages for FICO Model Builder ({_a(_U_MB, 'fico.com/en/products/fico-model-builder')}) and FICO Analytics "
             f"Workbench ({_a(_U_AW, 'fico.com/en/products/fico-analytics-workbench')}) both redirected to {_a(_U_AI, 'FICO Platform › AI Models')}. "
             "That page describes what FICO offers for building models today:</p>"
             + _ul(["<strong>Interpretable modeling.</strong> Predictive analytic and machine learning models built with patented interpretable modeling techniques.",
                    "<strong>Scorecards.</strong> Segmented scorecards and binning, which FICO describes as offering ML-like predictive power with a fully transparent approach.",
                    "<strong>Reject inference.</strong> What-if simulation of approving previously declined customers, with reject inference, plus data visualizations.",
                    "<strong>Decisions and optimization.</strong> Constrained optimization models, and analytically and heuristically derived decision trees for decision-level explainability.",
                    "<strong>Lifecycle.</strong> Managing models across the AI lifecycle: author, test, simulate and deploy, with an enterprise decision asset repository.",
                    "<strong>Real time and fraud.</strong> Explainable-first ML architectures for real-time decisions on transaction data; link analysis, entity resolution and relationship networks for fraud; InstantML for streaming data in fraud, AML, open banking and next best action.",
                    "<strong>Open model execution.</strong> Models from other platforms (PMML, SAS, R, Python, Scala; Jupyter and Zeppelin notebooks; scikit-learn, H2O, xgboost, Spark ML) can run through open FICO Platform APIs.",
                    "<strong>Banking characteristic libraries</strong> to accelerate development and to swap data providers."])
             + "<p>To get started, the page offers a contact form. We found no statement there about retirement dates or licensing of the earlier products, so "
             "if you hold a license for FICO Model Builder or FICO Analytics Workbench, ask FICO directly what applies to you.</p>"),
            ("FICO Platform AI Models vs Thorcast.AI: side by side", _table(L) + _src(L)),
            ("Choose FICO if…",
             _ul(["You want FICO's patented interpretable modeling, with segmented scorecards, binning and reject inference simulation in the same platform.",
                  "You already run decisions on FICO Platform and want models authored, tested, simulated and deployed in its enterprise decision asset repository.",
                  "You need real-time decisions on transaction data, link analysis for fraud or streaming models for AML and open banking.",
                  "You want to run models built in SAS, R, Python or other tools through open model execution.",
                  "You are a regulated enterprise, typically a large bank, comfortable with a sales-led start."])),
            ("Choose Thorcast.AI if…",
             _ul(["You want AI agents to do the groundwork: <strong>NORA</strong> prepares the data and <strong>MJÖ</strong> builds, compares and explains the models, with every plan waiting for your approval.",
                  "You want AutoML: MJÖ trains and compares several algorithms and presents the champion with Gini, KS and ROC.",
                  "You want third-party data built in: the Data Enrichment Network condenses 3,000+ data points into 261 signals (Core Signals, Deep Signals, Geo Intelligence and Credit Bureau). "
                  f'Across 68 models in 12 countries it raised Gini by a median of 35% in our founding team\'s experience (<a href="{_FAQ_GINI[L]}">how we measured it</a>).',
                  "You want to set cutoffs with economic impact through decision layers and compare models with Champion–Challenger.",
                  "You need data preparation, training and scoring on your own infrastructure so sensitive data can stay there, and you want to start with a proof of concept of about an hour on your own sample."])
             + f'<p>For the wider platform comparison, including decisioning, see <a href="{vf}">Thorcast.AI vs FICO Platform</a>.</p>'),
            ("Moving a scorecard project: what to check",
             "<ol>"
             "<li><strong>Document the current scorecard.</strong> List its segments, variables, bins, "
             f'<a href="{_WOE[L]}">weight of evidence</a> values, points scaling and cutoffs, plus the target definition and observation window. '
             "This is your benchmark and your audit trail.</li>"
             "<li><strong>Prepare a comparable sample.</strong> Export the same population and target, with a time-based split you can reuse. If your current process "
             f'uses <a href="{_REJECT[L]}">reject inference</a>, keep the declined applications and their approval status, and record how the inference was done.</li>'
             "<li><strong>Compare on the same out-of-time data.</strong> Use the same metrics for the current scorecard and any new model, such as Gini, KS and bad rate "
             "by score band, so the result is a like-for-like comparison.</li>"
             "<li><strong>Review explainability with model risk.</strong> Ask your validation or compliance team which explanations and documents they need, and "
             "check each option's reports against that list before you commit.</li>"
             "<li><strong>Agree on the decision and where it runs.</strong> Translate the score into a cutoff with its approval rate, risk and economic impact, confirm "
             "whether the model must run in the cloud or on your premises, and plan how it will be monitored after launch.</li>"
             "</ol>"),
        ],
        FAQ=[
            ("Is FICO Model Builder still available?",
             "On December 14, 2026, FICO's product page for FICO Model Builder redirected to the AI Models page of FICO Platform, where FICO presents its modeling capabilities, "
             "including segmented scorecards and binning. For the status of a specific license, ask FICO directly."),
            ("What replaced FICO Analytics Workbench?",
             "FICO's product page for FICO Analytics Workbench now leads to FICO Platform AI Models. That page covers interpretable predictive and machine learning models, "
             "scorecards, reject inference simulation, data visualizations and model lifecycle management."),
            ("Is there an alternative to FICO Model Builder for credit scorecards?",
             "Yes. Options include FICO's own AI Models on FICO Platform, open-source Python or R libraries, and platforms such as Thorcast.AI, where AI agents prepare data and build, "
             "compare and explain credit risk models with Gini, KS and ROC, and decision layers set cutoffs with economic impact."),
            ("Does FICO Platform AI Models include AutoML?",
             "In FICO's published material we found patented interpretable modeling techniques and MLOps, but no AutoML. FICO Platform can also run FICO, open-source, partner or custom models."),
            ("What is FICO's scorecard software today?",
             "FICO presents its scorecard modeling as part of FICO Platform AI Models: segmented scorecards and binning, what-if simulation with reject inference, decision trees for "
             "decision-level explainability and banking characteristic libraries. Getting started is by contact with FICO."),
            ("Does FICO Platform include third-party data for scorecards?",
             "FICO Platform connects to external data providers, and the FICO Score is a separate product; we found no third-party data built into the platform. "
             "Thorcast.AI includes the Data Enrichment Network, with 3,000+ data points condensed into 261 signals."),
        ],
        MORE=[(vf, "Thorcast.AI vs FICO Platform"), (_ALT[L], "FICO alternatives"),
              (_SCORECARD[L], "Credit scorecard: how it works"), (_GUIDE[L], "How to choose credit scoring software"),
              (_REJECT[L], "Reject inference analysis"), (_WOE[L], "Weight of evidence (WoE) and information value")],
    )


# ---------------------------------------------------------------- ES
def _es():
    L = "es"
    vf = _vs(L, "thorcast-vs-fico")
    return dict(
        FILE="thorcast-vs-fico-model-builder-es.html",
        TITLE="FICO Model Builder vs Thorcast.AI: scorecards (2026)",
        DESC="FICO Model Builder y FICO Analytics Workbench hoy llevan a FICO Platform AI Models. Compara su modelamiento de scorecards con Thorcast.AI.",
        H1="FICO Model Builder y Analytics Workbench vs Thorcast.AI: modelamiento de scorecards",
        TAG="COMPARATIVA",
        META="Thorcast.AI · Actualizada el 14 de diciembre de 2026 · 9 min de lectura",
        CRUMB="FICO Model Builder vs Thorcast.AI",
        ABOUT="FICO Model Builder",
        DEF=("Las páginas de producto de FICO Model Builder y FICO Analytics Workbench hoy llevan a la página AI Models de FICO Platform, "
             "donde FICO presenta su modelamiento interpretable, scorecards segmentados, binning e inferencia de rechazados. "
             "Thorcast.AI es una plataforma de analítica predictiva donde agentes de IA preparan los datos y construyen, comparan y explican modelos de riesgo de crédito, "
             "con datos de terceros incluidos y capas de decisión que fijan puntos de corte con impacto económico."),
        INTRO=("<p>Muchos equipos de riesgo de crédito todavía buscan <strong>FICO Model Builder</strong> o <strong>FICO Analytics Workbench</strong>: son nombres "
               "conocidos para cualquiera que haya construido un scorecard en un banco. Si los buscas hoy, verás que las páginas de producto de FICO para ambos "
               "llevan a la página AI Models de FICO Platform. Es decir, las capacidades de modelamiento que antes se vendían con esos nombres hoy se presentan "
               "como la capacidad AI Models de FICO Platform.</p>"
               "<p>Esta página explica dónde están esas capacidades, qué publica FICO sobre ellas y cómo se comparan con otra forma de construir modelos de crédito. "
               "<strong>Esta página la escribió Thorcast.AI.</strong> Hacemos una plataforma de analítica predictiva para bancos, aseguradoras, telcos y retail, así que "
               "somos una de las opciones que podrías evaluar. Para que la comparación sea justa, todo lo que decimos de FICO viene de su propio sitio, sin precios, "
               "puntajes ni afirmaciones adicionales.</p>"),
        SECTIONS=[
            ("Dónde están hoy FICO Model Builder y Analytics Workbench",
             f"<p>El 14 de diciembre de 2026, las páginas de producto de FICO Model Builder ({_a(_U_MB, 'fico.com/en/products/fico-model-builder')}) y FICO Analytics "
             f"Workbench ({_a(_U_AW, 'fico.com/en/products/fico-analytics-workbench')}) redirigían a {_a(_U_AI, 'FICO Platform › AI Models')}. "
             "Esa página describe lo que FICO ofrece hoy para construir modelos:</p>"
             + _ul(["<strong>Modelamiento interpretable.</strong> Modelos analíticos predictivos y de machine learning con técnicas de modelamiento interpretable patentadas.",
                    "<strong>Scorecards.</strong> Scorecards segmentados y binning, que FICO describe como un poder predictivo similar al ML con un enfoque totalmente transparente.",
                    "<strong>Inferencia de rechazados.</strong> Simulación what-if de aprobar clientes antes rechazados, con inferencia de rechazados, más visualizaciones de datos.",
                    "<strong>Decisiones y optimización.</strong> Modelos de optimización con restricciones y árboles de decisión derivados analítica y heurísticamente para explicar cada decisión.",
                    "<strong>Ciclo de vida.</strong> Gestión de modelos a lo largo del ciclo de vida de la IA: crear, probar, simular y desplegar, con un repositorio empresarial de activos de decisión.",
                    "<strong>Tiempo real y fraude.</strong> Arquitecturas de ML explicables desde el diseño para decisiones en tiempo real con datos transaccionales; análisis de vínculos, resolución de entidades y redes de relaciones para fraude; InstantML para datos en streaming en fraude, prevención de lavado de activos, open banking y siguiente mejor acción.",
                    "<strong>Ejecución abierta de modelos.</strong> Modelos de otras plataformas (PMML, SAS, R, Python, Scala; notebooks Jupyter y Zeppelin; scikit-learn, H2O, xgboost, Spark ML) pueden correr mediante las API abiertas de FICO Platform.",
                    "<strong>Bibliotecas de características bancarias</strong> para acelerar el desarrollo y cambiar de proveedor de datos."])
             + "<p>Para empezar, la página ofrece un formulario de contacto. No encontramos ahí información sobre fechas de retiro ni licencias de los productos anteriores; "
             "si tienes una licencia de FICO Model Builder o FICO Analytics Workbench, consulta directamente con FICO qué aplica en tu caso.</p>"),
            ("FICO Platform AI Models vs Thorcast.AI: lado a lado", _table(L) + _src(L)),
            ("Elige FICO si…",
             _ul(["Quieres el modelamiento interpretable patentado de FICO, con scorecards segmentados, binning y simulación con inferencia de rechazados en la misma plataforma.",
                  "Ya ejecutas decisiones en FICO Platform y quieres crear, probar, simular y desplegar modelos en su repositorio empresarial de activos de decisión.",
                  "Necesitas decisiones en tiempo real con datos transaccionales, análisis de vínculos para fraude o modelos en streaming para prevención de lavado y open banking.",
                  "Quieres correr modelos hechos en SAS, R, Python u otras herramientas mediante la ejecución abierta de modelos.",
                  "Eres una empresa regulada, normalmente un banco grande, y te acomoda partir conversando con el equipo comercial."])),
            ("Elige Thorcast.AI si…",
             _ul(["Quieres que agentes de IA hagan el trabajo de base: <strong>NORA</strong> prepara los datos y <strong>MJÖ</strong> construye, compara y explica los modelos, y cada plan espera tu aprobación.",
                  "Quieres AutoML: MJÖ entrena y compara varios algoritmos y presenta el campeón con Gini, KS y ROC.",
                  "Quieres datos de terceros incluidos: la Data Enrichment Network condensa más de 3.000 datos en 261 señales (Core Signals, Deep Signals, Geo Intelligence y Credit Bureau). "
                  f'En 68 modelos de 12 países subió el Gini en una mediana de 35 % según la experiencia de nuestro equipo fundador (<a href="{_FAQ_GINI[L]}">cómo lo medimos</a>).',
                  "Quieres fijar puntos de corte con impacto económico mediante capas de decisión y comparar modelos con Campeón–Desafiante.",
                  "Necesitas que la preparación de datos, el entrenamiento y el scoring corran en tu propia infraestructura para que los datos sensibles puedan quedarse ahí, y quieres partir con una prueba de concepto de alrededor de una hora con tu propia muestra."])
             + f'<p>Para la comparación más amplia, incluida la capa de decisión, revisa <a href="{vf}">Thorcast.AI vs FICO Platform</a>.</p>'),
            ("Cómo migrar un proyecto de scorecard: qué revisar",
             "<ol>"
             "<li><strong>Documenta el scorecard actual.</strong> Anota sus segmentos, variables, tramos, valores de "
             f'<a href="{_WOE[L]}">peso de la evidencia</a>, escalamiento de puntos y puntos de corte, además de la definición del objetivo y la ventana de observación. '
             "Ese es tu punto de comparación y tu respaldo para auditoría.</li>"
             "<li><strong>Prepara una muestra comparable.</strong> Exporta la misma población y el mismo objetivo, con una partición temporal que puedas reutilizar. Si tu proceso actual "
             f'usa <a href="{_REJECT[L]}">inferencia de rechazados</a>, conserva las solicitudes rechazadas y su estado de aprobación, y registra cómo se hizo la inferencia.</li>'
             "<li><strong>Compara con los mismos datos fuera de tiempo.</strong> Usa las mismas métricas para el scorecard actual y para cualquier modelo nuevo, como Gini, KS y tasa "
             "de malos por tramo de score, para que la comparación sea pareja.</li>"
             "<li><strong>Revisa la explicabilidad con riesgo de modelos.</strong> Pregunta a tu equipo de validación o cumplimiento qué explicaciones y documentos necesita, y "
             "contrasta los reportes de cada opción con esa lista antes de decidir.</li>"
             "<li><strong>Acuerda la decisión y dónde corre.</strong> Traduce el score en un punto de corte con su tasa de aprobación, riesgo e impacto económico, confirma si el "
             "modelo debe correr en la nube o en tus instalaciones y planifica cómo se monitoreará después de salir a producción.</li>"
             "</ol>"),
        ],
        FAQ=[
            ("¿FICO Model Builder sigue disponible?",
             "El 14 de diciembre de 2026, la página de producto de FICO Model Builder redirigía a la página AI Models de FICO Platform, donde FICO presenta sus capacidades de modelamiento, "
             "incluidos scorecards segmentados y binning. Para saber qué pasa con una licencia en particular, consulta directamente con FICO."),
            ("¿Qué reemplazó a FICO Analytics Workbench?",
             "La página de producto de FICO Analytics Workbench hoy lleva a FICO Platform AI Models. Esa página cubre modelos predictivos y de machine learning interpretables, "
             "scorecards, simulación con inferencia de rechazados, visualizaciones de datos y gestión del ciclo de vida de los modelos."),
            ("¿Hay una alternativa a FICO Model Builder para scorecards de crédito?",
             "Sí. Entre las opciones están AI Models de FICO Platform, librerías open source de Python o R y plataformas como Thorcast.AI, donde agentes de IA preparan los datos y construyen, "
             "comparan y explican modelos de riesgo de crédito con Gini, KS y ROC, y las capas de decisión fijan puntos de corte con impacto económico."),
            ("¿FICO Platform AI Models incluye AutoML?",
             "En el material publicado por FICO encontramos técnicas de modelamiento interpretable patentadas y MLOps, pero no AutoML. FICO Platform también puede ejecutar modelos de FICO, open source, de socios o propios."),
            ("¿Cuál es hoy el software de scorecards de FICO?",
             "FICO presenta su modelamiento de scorecards como parte de FICO Platform AI Models: scorecards segmentados y binning, simulación what-if con inferencia de rechazados, árboles de decisión "
             "para explicar cada decisión y bibliotecas de características bancarias. Para empezar hay que contactar a FICO."),
            ("¿FICO Platform incluye datos de terceros para los scorecards?",
             "FICO Platform se conecta con proveedores de datos externos, y el FICO Score es un producto aparte; no encontramos datos de terceros incluidos en la plataforma. "
             "Thorcast.AI incluye la Data Enrichment Network, con más de 3.000 datos condensados en 261 señales."),
        ],
        MORE=[(vf, "Thorcast.AI vs FICO Platform"), (_ALT[L], "Alternativas a FICO"),
              (_SCORECARD[L], "Qué es un scorecard de crédito"), (_GUIDE[L], "Cómo elegir software de scoring crediticio"),
              (_REJECT[L], "Análisis de inferencia de rechazados"), (_WOE[L], "Peso de la evidencia (WoE) y valor de la información")],
    )


# ---------------------------------------------------------------- PT
def _pt():
    L = "pt"
    vf = _vs(L, "thorcast-vs-fico")
    return dict(
        FILE="thorcast-vs-fico-model-builder-pt.html",
        TITLE="FICO Model Builder vs Thorcast.AI: scorecards (2026)",
        DESC="FICO Model Builder e FICO Analytics Workbench hoje levam ao FICO Platform AI Models. Compare a modelagem de scorecards com a Thorcast.AI.",
        H1="FICO Model Builder e Analytics Workbench vs Thorcast.AI: modelagem de scorecards",
        TAG="COMPARAÇÃO",
        META="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · 9 min de leitura",
        CRUMB="FICO Model Builder vs Thorcast.AI",
        ABOUT="FICO Model Builder",
        DEF=("As páginas de produto do FICO Model Builder e do FICO Analytics Workbench hoje levam à página AI Models da FICO Platform, "
             "onde a FICO apresenta sua modelagem interpretável, scorecards segmentados, binning e inferência de rejeitados. "
             "A Thorcast.AI é uma plataforma de análise preditiva em que agentes de IA preparam os dados e constroem, comparam e explicam modelos de risco de crédito, "
             "com dados de terceiros incluídos e camadas de decisão que definem pontos de corte com impacto econômico."),
        INTRO=("<p>Muitas equipes de risco de crédito ainda pesquisam <strong>FICO Model Builder</strong> ou <strong>FICO Analytics Workbench</strong>: são nomes "
               "conhecidos por quem já construiu um scorecard em um banco. Quem procura por eles hoje descobre que as páginas de produto da FICO para os dois "
               "levam à página AI Models da FICO Platform. Ou seja, as capacidades de modelagem antes vendidas com esses nomes hoje são apresentadas como a "
               "capacidade AI Models da FICO Platform.</p>"
               "<p>Esta página explica onde estão essas capacidades, o que a FICO publica sobre elas e como se comparam com outra forma de construir modelos de crédito. "
               "<strong>Esta página foi escrita pela Thorcast.AI.</strong> Fazemos uma plataforma de análise preditiva para bancos, seguradoras, telecom e varejo, então "
               "somos uma das opções que você pode avaliar. Para manter a comparação justa, tudo o que dizemos sobre a FICO vem do próprio site dela, sem preços, "
               "notas ou afirmações adicionais.</p>"),
        SECTIONS=[
            ("Onde estão hoje o FICO Model Builder e o Analytics Workbench",
             f"<p>Em 14 de dezembro de 2026, as páginas de produto do FICO Model Builder ({_a(_U_MB, 'fico.com/en/products/fico-model-builder')}) e do FICO Analytics "
             f"Workbench ({_a(_U_AW, 'fico.com/en/products/fico-analytics-workbench')}) redirecionavam para {_a(_U_AI, 'FICO Platform › AI Models')}. "
             "Essa página descreve o que a FICO oferece hoje para construir modelos:</p>"
             + _ul(["<strong>Modelagem interpretável.</strong> Modelos analíticos preditivos e de machine learning com técnicas de modelagem interpretável patenteadas.",
                    "<strong>Scorecards.</strong> Scorecards segmentados e binning, que a FICO descreve como um poder preditivo semelhante ao de ML com uma abordagem totalmente transparente.",
                    "<strong>Inferência de rejeitados.</strong> Simulação what-if de aprovar clientes antes recusados, com inferência de rejeitados, além de visualizações de dados.",
                    "<strong>Decisões e otimização.</strong> Modelos de otimização com restrições e árvores de decisão derivadas analítica e heuristicamente para explicar cada decisão.",
                    "<strong>Ciclo de vida.</strong> Gestão de modelos ao longo do ciclo de vida da IA: criar, testar, simular e implantar, com um repositório corporativo de ativos de decisão.",
                    "<strong>Tempo real e fraude.</strong> Arquiteturas de ML explicáveis desde o projeto para decisões em tempo real com dados transacionais; análise de vínculos, resolução de entidades e redes de relacionamento para fraude; InstantML para dados em streaming em fraude, prevenção à lavagem de dinheiro, open banking e próxima melhor ação.",
                    "<strong>Execução aberta de modelos.</strong> Modelos de outras plataformas (PMML, SAS, R, Python, Scala; notebooks Jupyter e Zeppelin; scikit-learn, H2O, xgboost, Spark ML) podem rodar pelas APIs abertas da FICO Platform.",
                    "<strong>Bibliotecas de características bancárias</strong> para acelerar o desenvolvimento e trocar de fornecedor de dados."])
             + "<p>Para começar, a página oferece um formulário de contato. Não encontramos ali informações sobre datas de descontinuação ou licenças dos produtos anteriores; "
             "se você tem uma licença do FICO Model Builder ou do FICO Analytics Workbench, consulte diretamente a FICO sobre o que se aplica ao seu caso.</p>"),
            ("FICO Platform AI Models vs Thorcast.AI: lado a lado", _table(L) + _src(L)),
            ("Escolha a FICO se…",
             _ul(["Você quer a modelagem interpretável patenteada da FICO, com scorecards segmentados, binning e simulação com inferência de rejeitados na mesma plataforma.",
                  "Você já executa decisões na FICO Platform e quer criar, testar, simular e implantar modelos no repositório corporativo de ativos de decisão dela.",
                  "Você precisa de decisões em tempo real com dados transacionais, análise de vínculos para fraude ou modelos em streaming para prevenção à lavagem de dinheiro e open banking.",
                  "Você quer rodar modelos feitos em SAS, R, Python ou outras ferramentas por meio da execução aberta de modelos.",
                  "Você é uma empresa regulada, normalmente um grande banco, e prefere começar conversando com a equipe comercial."])),
            ("Escolha a Thorcast.AI se…",
             _ul(["Você quer que agentes de IA façam o trabalho de base: a <strong>NORA</strong> prepara os dados e o <strong>MJÖ</strong> constrói, compara e explica os modelos, e cada plano espera a sua aprovação.",
                  "Você quer AutoML: o MJÖ treina e compara vários algoritmos e apresenta o campeão com Gini, KS e ROC.",
                  "Você quer dados de terceiros incluídos: a Data Enrichment Network condensa mais de 3.000 dados em 261 sinais (Core Signals, Deep Signals, Geo Intelligence e Credit Bureau). "
                  f'Em 68 modelos de 12 países, elevou o Gini em uma mediana de 35 % na experiência da nossa equipe fundadora (<a href="{_FAQ_GINI[L]}">como medimos</a>).',
                  "Você quer definir pontos de corte com impacto econômico por meio de camadas de decisão e comparar modelos com Campeão–Desafiante.",
                  "Você precisa que a preparação de dados, o treinamento e o scoring rodem na sua própria infraestrutura para que os dados sensíveis possam ficar lá, e quer começar com uma prova de conceito de cerca de uma hora com a sua própria amostra."])
             + f'<p>Para a comparação mais ampla, incluindo a camada de decisão, confira <a href="{vf}">Thorcast.AI vs FICO Platform</a>.</p>'),
            ("Como migrar um projeto de scorecard: o que verificar",
             "<ol>"
             "<li><strong>Documente o scorecard atual.</strong> Anote segmentos, variáveis, faixas, valores de "
             f'<a href="{_WOE[L]}">peso da evidência</a>, escala de pontos e pontos de corte, além da definição do alvo e da janela de observação. '
             "Essa é a sua referência e o seu respaldo para auditoria.</li>"
             "<li><strong>Prepare uma amostra comparável.</strong> Exporte a mesma população e o mesmo alvo, com uma divisão temporal que possa ser reutilizada. Se o processo atual "
             f'usa <a href="{_REJECT[L]}">inferência de rejeitados</a>, guarde as propostas recusadas e o status de aprovação, e registre como a inferência foi feita.</li>'
             "<li><strong>Compare com os mesmos dados fora do tempo.</strong> Use as mesmas métricas para o scorecard atual e para qualquer modelo novo, como Gini, KS e taxa "
             "de maus por faixa de score, para que a comparação seja equivalente.</li>"
             "<li><strong>Revise a explicabilidade com risco de modelos.</strong> Pergunte à equipe de validação ou de compliance quais explicações e documentos ela precisa, e "
             "compare os relatórios de cada opção com essa lista antes de decidir.</li>"
             "<li><strong>Combine a decisão e onde ela roda.</strong> Transforme o score em um ponto de corte com taxa de aprovação, risco e impacto econômico, confirme se o "
             "modelo deve rodar na nuvem ou nas suas instalações e planeje como ele será monitorado depois de entrar em produção.</li>"
             "</ol>"),
        ],
        FAQ=[
            ("O FICO Model Builder ainda está disponível?",
             "Em 14 de dezembro de 2026, a página de produto do FICO Model Builder redirecionava para a página AI Models da FICO Platform, onde a FICO apresenta suas capacidades de modelagem, "
             "incluindo scorecards segmentados e binning. Para saber a situação de uma licença específica, consulte diretamente a FICO."),
            ("O que substituiu o FICO Analytics Workbench?",
             "A página de produto do FICO Analytics Workbench hoje leva ao FICO Platform AI Models. Essa página cobre modelos preditivos e de machine learning interpretáveis, "
             "scorecards, simulação com inferência de rejeitados, visualizações de dados e gestão do ciclo de vida dos modelos."),
            ("Existe uma alternativa ao FICO Model Builder para scorecards de crédito?",
             "Sim. Entre as opções estão o AI Models da FICO Platform, bibliotecas open source de Python ou R e plataformas como a Thorcast.AI, em que agentes de IA preparam os dados e constroem, "
             "comparam e explicam modelos de risco de crédito com Gini, KS e ROC, e as camadas de decisão definem pontos de corte com impacto econômico."),
            ("O FICO Platform AI Models inclui AutoML?",
             "No material publicado pela FICO encontramos técnicas de modelagem interpretável patenteadas e MLOps, mas não AutoML. A FICO Platform também pode executar modelos da FICO, open source, de parceiros ou próprios."),
            ("Qual é hoje o software de scorecards da FICO?",
             "A FICO apresenta sua modelagem de scorecards como parte do FICO Platform AI Models: scorecards segmentados e binning, simulação what-if com inferência de rejeitados, árvores de decisão "
             "para explicar cada decisão e bibliotecas de características bancárias. Para começar, é preciso entrar em contato com a FICO."),
            ("A FICO Platform inclui dados de terceiros para os scorecards?",
             "A FICO Platform se conecta a fornecedores de dados externos, e o FICO Score é um produto separado; não encontramos dados de terceiros incluídos na plataforma. "
             "A Thorcast.AI inclui a Data Enrichment Network, com mais de 3.000 dados condensados em 261 sinais."),
        ],
        MORE=[(vf, "Thorcast.AI vs FICO Platform"), (_ALT[L], "Alternativas ao FICO"),
              (_SCORECARD[L], "O que é scorecard de crédito"), (_GUIDE[L], "Como escolher software de credit scoring"),
              (_REJECT[L], "Análise de inferência de rejeitados"), (_WOE[L], "Peso da evidência (WoE) e valor da informação")],
    )


PAGES = {"en": _en(), "es": _es(), "pt": _pt()}
