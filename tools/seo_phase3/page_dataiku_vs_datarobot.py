"""SEO phase 3 (2026-12-14): Dataiku vs DataRobot, a neutral head-to-head (EN/ES/PT).

Every vendor fact comes from the Dataiku and DataRobot entries of compare_content.COMPARE (the `them`
fields, verified on the vendors' own sites in November 2026). The quick-specs table is built from the
`them` keys both vendors share, with the labels from compare_content.LABELS, so it stays in sync.
Thorcast.AI wrote the page and says so; the Thorcast section only uses the allowed facts."""
import html

import compare_content as _CC

_e = html.escape
_V = {c["name"]: c for c in _CC.COMPARE}
DK, DR = _V["Dataiku"], _V["DataRobot"]
_KEYS = [k for k in DK["rows"] if k in DR["rows"]]  # shared `them` keys, in Dataiku's row order


def _t(lang, k, who):
    return _e(who[lang]["them"][k])


def _table(lang):
    head = {"en": "", "es": "", "pt": ""}[lang]
    return ('<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>' + head + '</th><th>Dataiku</th><th>DataRobot</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{_e(_CC.LABELS[lang][k])}</td><td>{_t(lang, k, DK)}</td><td>{_t(lang, k, DR)}</td></tr>" for k in _KEYS)
            + "</tbody></table></div>")


def _src(lang):
    lead = {"en": "Sources (vendors' own sites and documentation, checked November 2026). ",
            "es": "Fuentes (sitios y documentación de cada proveedor, revisados en noviembre de 2026). ",
            "pt": "Fontes (sites e documentação de cada fornecedor, verificados em novembro de 2026). "}[lang]
    a = lambda c: f"{c['name']}: " + " · ".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer">{_e(t)}</a>' for u, t in c["sources"])
    return f'<p class="src">{lead}{a(DK)}. {a(DR)}. {_e(DK["tm"][lang])} {_e(DR["tm"][lang])}</p>'


def _ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def _choose(lang, c):
    return _ul([_e(x) for x in c[lang]["choose_them"]])


def _vs(lang, base):
    return base + {"en": ".html", "es": "-es.html", "pt": "-pt.html"}[lang]


_FAQ_GINI = {"en": "faq.html#gini-uplift", "es": "preguntas-frecuentes.html#gini-uplift", "pt": "perguntas-frequentes.html#gini-uplift"}
_ALT = {"en": ("predictive-analytics-platform-alternatives.html#dataiku", "predictive-analytics-platform-alternatives.html#datarobot"),
        "es": ("alternativas-plataformas-analitica-predictiva.html#dataiku", "alternativas-plataformas-analitica-predictiva.html#datarobot"),
        "pt": ("alternativas-plataformas-analise-preditiva.html#dataiku", "alternativas-plataformas-analise-preditiva.html#datarobot")}
_GUIDE = {"en": "how-to-choose-credit-scoring-software.html", "es": "como-elegir-software-scoring-crediticio.html", "pt": "como-escolher-software-de-credit-scoring.html"}
_AUTOML = {"en": "automl-platform.html", "es": "plataforma-automl.html", "pt": "plataforma-de-automl.html"}
_DECIDE = {"en": "credit-decisioning-software.html", "es": "software-decision-de-credito.html", "pt": "software-de-decisao-de-credito.html"}


# ---------------------------------------------------------------- EN
def _en():
    L = "en"
    vdk, vdr = _vs(L, "thorcast-vs-dataiku"), _vs(L, "thorcast-vs-datarobot")
    return dict(
        FILE="dataiku-vs-datarobot.html",
        TITLE="Dataiku vs DataRobot: Differences and How to Choose (2026)",
        DESC="Dataiku vs DataRobot compared: what each platform is, data preparation, AutoML, agents, explainability, deployment, and how to choose between them.",
        H1="Dataiku vs DataRobot: differences and how to choose",
        TAG="COMPARISON",
        META="Thorcast.AI · Updated December 14, 2026 · 8 min read",
        CRUMB="Dataiku vs DataRobot",
        ABOUT="Dataiku vs DataRobot",
        DEF=("Dataiku and DataRobot are both enterprise AI platforms that run in the cloud or on premises. "
             "Dataiku is built around collaborative data preparation and governance for many teams, with visual recipes plus code. "
             "DataRobot is built around mature AutoML and, today, a platform to build, operate and govern AI agents. "
             "Neither includes third-party data as far as we found in their documentation."),
        INTRO=("<p>If you are comparing <strong>Dataiku vs DataRobot</strong> (or searching for <strong>DataRobot vs Dataiku</strong>), you are probably choosing "
               "an enterprise platform for machine learning and generative AI. Both are well-established, both cover the model lifecycle from data to deployment, "
               "and both offer explainability and governance. They differ in where they started, who they are designed for and how you get started.</p>"
               "<p>This page puts the two side by side using only what each vendor publishes on its own site and documentation, checked in November 2026. "
               "<strong>Thorcast.AI wrote this page.</strong> We make a predictive analytics platform for banks, insurers, telcos and retailers, so we also "
               "explain, briefly and at the end, where we fit for credit risk. The comparison itself is neutral: no ratings, no pricing and no claims "
               "beyond the vendors' own material.</p>"),
        SECTIONS=[
            ("Dataiku vs DataRobot: quick specs", _table(L) + _src(L)),
            ("What Dataiku is",
             f"<p>{_t(L, 'what', DK)} Its starting point is the shared project: business experts, data teams and IT work in the same place, "
             "using visual recipes for people who prefer not to code and Python, R or SQL for those who do.</p>"
             f"<p>On data preparation, Dataiku offers more than 100 built-in transformers in its visual recipes, with generative AI assistants that "
             "turn a request into preparation steps. For modeling, it covers prediction, clustering, time series, causal ML and computer vision, "
             "with model comparison. Around generative AI, it adds visual and code agents, an Agent Hub, agent management, the Cobuild "
             "natural-language interface and an LLM Mesh that works across model providers.</p>"
             "<p>For credit, Dataiku publishes a packaged Credit Scoring Solution with WoE binning, IV filtering, a logistic scorecard and fairness "
             "checks; it requires a plugin. You can start with a 14-day cloud trial or a free self-installed edition.</p>"),
            ("What DataRobot is",
             f"<p>{_t(L, 'what', DR)} DataRobot became known for AutoML, and that remains a core of the product: leaderboards, many algorithm "
             "families and monotonic constraints on some models.</p>"
             "<p>Today DataRobot also positions itself around AI agents, with its Agent Workforce Platform, an agent builder for creating your own "
             "agents and a GenAI workbench. For data preparation, Feature Discovery joins and aggregates your own related datasets into features. "
             "For explainability, it offers Prediction Explanations (SHAP and XEMP) and compliance documentation templates aimed at SR 11-7, "
             "exportable to .docx.</p>"
             "<p>DataRobot can be deployed as multi-tenant or single-tenant SaaS, in a self-managed VPC or on premises, including air-gapped "
             "environments. It offers a 30-day free trial.</p>"),
            ("Strengths and points to consider",
             "<h3>Dataiku: strengths</h3>" + _ul([
                 "One governed workspace for data, machine learning, generative AI and agents, shared by business and technical users.",
                 "Visual recipes and code side by side, with generative AI assistants for data preparation.",
                 "Broad modeling scope: prediction, clustering, time series, causal ML and computer vision.",
                 "Shapley and ICE explanations, what-if analysis, fairness reports and a Model Document Generator.",
                 "Flexible deployment (SaaS, your own cloud tenant or Linux on premises, including air-gapped) and a free edition to start."]) +
             "<h3>Dataiku: points to consider</h3>" + _ul([
                 "We found no built-in third-party or alternative data; data comes from your own sources through its connectors, plus geocoding.",
                 "The Credit Scoring Solution requires a plugin, and we found no reject inference or cutoff strategy in it.",
                 "Decision support is generic classification threshold optimization and what-if analysis; we found no credit-policy or economic-impact tooling.",
                 "It is designed mainly for large enterprises running many AI use cases across teams; pricing is not published."]) +
             "<h3>DataRobot: strengths</h3>" + _ul([
                 "Mature AutoML with leaderboards, many algorithm families and monotonic constraints on some models.",
                 "An agent platform and agent builder for teams that want to create and govern their own AI agents.",
                 "Feature Discovery to build features from related tables you already have.",
                 "Prediction Explanations (SHAP, XEMP) and SR 11-7 oriented documentation templates exportable to .docx.",
                 "Deployment from SaaS to self-managed VPC and air-gapped on premises, plus a 30-day free trial."]) +
             "<h3>DataRobot: points to consider</h3>" + _ul([
                 "We found no native third-party data enrichment; you bring your own data.",
                 "Its decision layer is deployment, monitoring and governance of models and agents, so business rules and policies sit in your own processes.",
                 "It is designed mainly for large enterprises with data science teams running many AI and agent projects; pricing is not published."])),
            ("Choose Dataiku if…", _choose(L, DK)),
            ("Choose DataRobot if…", _choose(L, DR)),
            ("Where Thorcast.AI fits for credit risk",
             "<p>Both Dataiku and DataRobot are horizontal platforms: they serve many industries and many kinds of AI. Thorcast.AI is narrower. It is a "
             "predictive analytics platform for banks, insurers, telcos and retailers, where AI agents take a model from raw data to a business decision:</p>"
             + _ul(["<strong>NORA</strong> prepares the data, and <strong>MJÖ</strong> builds and compares the models, explains them in plain language and writes audit-ready reports.",
                    "The <strong>Data Enrichment Network</strong> condenses 3,000+ data points into 261 signals (Core Signals, Deep Signals, Geo Intelligence and Credit Bureau). "
                    f'Across 68 models in 12 countries, alternative data raised Gini by a median of 35% in our founding team\'s experience (<a href="{_FAQ_GINI[L]}">how we measured it</a>).',
                    "<strong>Champion–Challenger</strong> with economic impact and <strong>decision layers</strong> turn a score into a credit policy.",
                    "Data preparation, training and scoring can run on your own infrastructure, so sensitive data can stay there. A proof of concept takes about an hour."])
             + f'<p>For a feature-by-feature view, see <a href="{vdk}">Thorcast.AI vs Dataiku</a> and <a href="{vdr}">Thorcast.AI vs DataRobot</a>.</p>'),
            ("How to decide: a 5-step evaluation",
             "<ol>"
             "<li><strong>Write down the use cases for the next 12–24 months.</strong> Many AI projects across departments point to a horizontal platform; one or two "
             "high-value decisions, such as credit approval or churn, point to a focused tool.</li>"
             "<li><strong>Map who will do the work.</strong> List the data scientists, analysts and business experts who will build and maintain models, and check "
             "whether each platform's interface (visual, code, agents) matches them.</li>"
             "<li><strong>Run the same test on the same data.</strong> Use one historical dataset, the same target, the same time-based split and the same metrics "
             "(for example Gini, KS or lift). Both vendors offer trials: 14 days for Dataiku Cloud, 30 days for DataRobot.</li>"
             "<li><strong>Check documentation and deployment against your rules.</strong> Ask your model risk or compliance team to review the explanations and the "
             "generated model documents, and confirm the deployment option (SaaS, your cloud, on premises, air-gapped) your security team requires.</li>"
             "<li><strong>Measure the decision, not only the model.</strong> Estimate what the better model is worth in approvals, losses or retained customers, and "
             "how the score becomes a rule in production. Then ask each vendor for a written quote, since neither publishes pricing.</li>"
             "</ol>"),
        ],
        FAQ=[
            ("What is the main difference between Dataiku and DataRobot?",
             "Dataiku centers on a collaborative, governed workspace for data preparation, machine learning, generative AI and agents across many teams, with visual recipes and code. "
             "DataRobot centers on mature AutoML and a platform to build, operate and govern AI agents and predictive models. Both deploy in the cloud or on premises."),
            ("DataRobot vs Dataiku: which is better for AutoML?",
             "Both offer AutoML with model comparison. DataRobot is known for its mature AutoML, with leaderboards, many algorithm families and monotonic constraints on some models. "
             "Dataiku pairs AutoML with visual ML for prediction, clustering, time series, causal ML and computer vision. Test both on the same data and metrics."),
            ("Which is easier for business users, Dataiku or DataRobot?",
             "Dataiku is designed for business experts, data teams and IT working together, with visual recipes and a natural-language interface called Cobuild. "
             "DataRobot is designed mainly for organizations with data science teams. To compare them, run a trial with the people who will actually use it."),
            ("Do Dataiku or DataRobot include third-party data?",
             "In their documentation we found no built-in third-party or alternative data in either product. Dataiku connects to your sources through dozens of connectors and adds geocoding; "
             "DataRobot's Feature Discovery builds features from your own related datasets."),
            ("Can Dataiku and DataRobot run on premises?",
             "Yes. Dataiku runs as Dataiku Cloud, in your own AWS, Azure or GCP tenant, or as a Linux install on premises, including air-gapped setups. "
             "DataRobot runs as multi-tenant or single-tenant SaaS, in a self-managed VPC, or on premises, including air-gapped."),
            ("Are Dataiku and DataRobot good for credit scoring?",
             "Both can build credit models. Dataiku publishes a Credit Scoring Solution with WoE binning, IV filtering and a logistic scorecard that requires a plugin; we found no reject inference "
             "or cutoff strategy in it. DataRobot offers SR 11-7 oriented documentation templates. Teams focused only on credit risk may also evaluate specialized tools such as Thorcast.AI."),
        ],
        MORE=[(vdk, "Thorcast.AI vs Dataiku"), (vdr, "Thorcast.AI vs DataRobot"),
              (_ALT[L][0], "Dataiku alternatives"), (_ALT[L][1], "DataRobot alternatives"),
              (_GUIDE[L], "How to choose credit scoring software"), (_AUTOML[L], "AutoML platform for banking and insurance"),
              (_DECIDE[L], "Credit decisioning software")],
    )


# ---------------------------------------------------------------- ES
def _es():
    L = "es"
    vdk, vdr = _vs(L, "thorcast-vs-dataiku"), _vs(L, "thorcast-vs-datarobot")
    return dict(
        FILE="dataiku-vs-datarobot-es.html",
        TITLE="Dataiku vs DataRobot: diferencias y cómo elegir (2026)",
        DESC="Dataiku vs DataRobot: qué es cada plataforma, preparación de datos, AutoML, agentes, explicabilidad, despliegue y cómo elegir entre ambas.",
        H1="Dataiku vs DataRobot: diferencias y cómo elegir",
        TAG="COMPARATIVA",
        META="Thorcast.AI · Actualizada el 14 de diciembre de 2026 · 8 min de lectura",
        CRUMB="Dataiku vs DataRobot",
        ABOUT="Dataiku vs DataRobot",
        DEF=("Dataiku y DataRobot son plataformas empresariales de IA que funcionan en la nube o en tus instalaciones. "
             "Dataiku gira en torno a la preparación de datos colaborativa y el gobierno para muchos equipos, con recetas visuales y código. "
             "DataRobot gira en torno a un AutoML maduro y, hoy, a una plataforma para construir, operar y gobernar agentes de IA. "
             "Según su documentación, ninguna de las dos incluye datos de terceros."),
        INTRO=("<p>Si estás comparando <strong>Dataiku vs DataRobot</strong> (o buscaste <strong>DataRobot vs Dataiku</strong>), seguramente estás eligiendo "
               "una plataforma empresarial de machine learning e IA generativa. Las dos tienen trayectoria, cubren el ciclo de vida del modelo desde los datos "
               "hasta el despliegue y ofrecen explicabilidad y gobierno. Se diferencian en su origen, en para quién están pensadas y en cómo se empieza.</p>"
               "<p>Esta página las pone lado a lado usando solo lo que cada proveedor publica en su sitio y su documentación, revisados en noviembre de 2026. "
               "<strong>Esta página la escribió Thorcast.AI.</strong> Hacemos una plataforma de analítica predictiva para bancos, aseguradoras, telcos y retail, "
               "así que al final explicamos brevemente dónde encajamos en riesgo de crédito. La comparación en sí es neutral: sin puntajes, sin precios y sin "
               "afirmaciones que vayan más allá del material de los proveedores.</p>"),
        SECTIONS=[
            ("Dataiku vs DataRobot: ficha rápida", _table(L) + _src(L)),
            ("Qué es Dataiku",
             f"<p>{_t(L, 'what', DK)} Su punto de partida es el proyecto compartido: expertos de negocio, equipos de datos y TI trabajan en el mismo lugar, "
             "con recetas visuales para quienes prefieren no programar y Python, R o SQL para quienes sí lo hacen.</p>"
             "<p>En preparación de datos, Dataiku ofrece más de 100 transformadores en sus recetas visuales, con asistentes de IA generativa que convierten "
             "un pedido en pasos de preparación. En modelado cubre predicción, clustering, series de tiempo, ML causal y visión por computador, con "
             "comparación de modelos. En IA generativa suma agentes visuales y de código, un Agent Hub, gestión de agentes, la interfaz en lenguaje "
             "natural Cobuild y un LLM Mesh que funciona entre distintos proveedores de modelos.</p>"
             "<p>Para crédito, Dataiku publica una Credit Scoring Solution empaquetada con binning WoE, filtro por IV, scorecard logístico y chequeos de "
             "equidad; requiere un plugin. Puedes partir con una prueba en la nube de 14 días o con una edición gratuita instalable.</p>"),
            ("Qué es DataRobot",
             f"<p>{_t(L, 'what', DR)} DataRobot se hizo conocida por su AutoML, que sigue siendo el centro del producto: rankings de modelos, muchas "
             "familias de algoritmos y restricciones monótonas en algunos modelos.</p>"
             "<p>Hoy DataRobot también se posiciona en torno a los agentes de IA, con su Agent Workforce Platform, un constructor de agentes para crear "
             "los tuyos y un entorno de IA generativa. En preparación de datos, Feature Discovery une y agrega tus propios datasets relacionados para "
             "crear variables. En explicabilidad ofrece Prediction Explanations (SHAP y XEMP) y plantillas de documentación de cumplimiento orientadas "
             "a SR 11-7, exportables a .docx.</p>"
             "<p>DataRobot se puede desplegar como SaaS multi-tenant o single-tenant, en una VPC autogestionada u on-premise, incluso en entornos sin "
             "conexión a internet. Ofrece una prueba gratuita de 30 días.</p>"),
            ("Fortalezas y puntos a considerar",
             "<h3>Dataiku: fortalezas</h3>" + _ul([
                 "Un solo espacio gobernado para datos, machine learning, IA generativa y agentes, compartido por usuarios de negocio y técnicos.",
                 "Recetas visuales y código lado a lado, con asistentes de IA generativa para preparar datos.",
                 "Amplio alcance de modelado: predicción, clustering, series de tiempo, ML causal y visión por computador.",
                 "Explicaciones Shapley e ICE, análisis what-if, reportes de equidad y un generador de documentación de modelos.",
                 "Despliegue flexible (SaaS, tu propio tenant en la nube o Linux en tus instalaciones, incluso sin conexión) y una edición gratuita para empezar."]) +
             "<h3>Dataiku: puntos a considerar</h3>" + _ul([
                 "No encontramos datos de terceros o alternativos incluidos; los datos vienen de tus fuentes mediante sus conectores, más geocodificación.",
                 "La Credit Scoring Solution requiere un plugin, y no encontramos en ella inferencia de rechazados ni estrategia de punto de corte.",
                 "El apoyo a la decisión es la optimización genérica del umbral de clasificación y el análisis what-if; no encontramos herramientas de política de crédito ni de impacto económico.",
                 "Está pensada principalmente para grandes empresas con muchos casos de IA entre equipos; los precios no son públicos."]) +
             "<h3>DataRobot: fortalezas</h3>" + _ul([
                 "AutoML maduro con rankings de modelos, muchas familias de algoritmos y restricciones monótonas en algunos modelos.",
                 "Una plataforma y un constructor de agentes para equipos que quieren crear y gobernar sus propios agentes de IA.",
                 "Feature Discovery para construir variables a partir de tablas relacionadas que ya tienes.",
                 "Prediction Explanations (SHAP, XEMP) y plantillas de documentación orientadas a SR 11-7, exportables a .docx.",
                 "Despliegue desde SaaS hasta VPC autogestionada y on-premise sin conexión, más una prueba gratuita de 30 días."]) +
             "<h3>DataRobot: puntos a considerar</h3>" + _ul([
                 "No encontramos enriquecimiento nativo con datos de terceros; tú aportas tus datos.",
                 "Su capa de decisión es el despliegue, monitoreo y gobierno de modelos y agentes, así que las reglas y políticas de negocio quedan en tus propios procesos.",
                 "Está pensada principalmente para grandes empresas con equipos de data science y muchos proyectos de IA y agentes; los precios no son públicos."])),
            ("Elige Dataiku si…", _choose(L, DK)),
            ("Elige DataRobot si…", _choose(L, DR)),
            ("Dónde encaja Thorcast.AI en riesgo de crédito",
             "<p>Dataiku y DataRobot son plataformas horizontales: sirven a muchas industrias y a muchos tipos de IA. Thorcast.AI es más acotada. Es una "
             "plataforma de analítica predictiva para bancos, aseguradoras, telcos y retail, donde agentes de IA llevan un modelo desde los datos crudos hasta "
             "una decisión de negocio:</p>"
             + _ul(["<strong>NORA</strong> prepara los datos, y <strong>MJÖ</strong> construye y compara los modelos, los explica en lenguaje simple y redacta reportes listos para auditoría.",
                    "La <strong>Data Enrichment Network</strong> condensa más de 3.000 datos en 261 señales (Core Signals, Deep Signals, Geo Intelligence y Credit Bureau). "
                    f'En 68 modelos de 12 países, los datos alternativos subieron el Gini en una mediana de 35 % según la experiencia de nuestro equipo fundador (<a href="{_FAQ_GINI[L]}">cómo lo medimos</a>).',
                    "<strong>Champion–Challenger</strong> con impacto económico y <strong>capas de decisión</strong> convierten un score en una política de crédito.",
                    "La preparación de datos, el entrenamiento y el scoring pueden correr en tu propia infraestructura, así que los datos sensibles pueden quedarse ahí. Una prueba de concepto toma alrededor de una hora."])
             + f'<p>Para ver el detalle función por función, revisa <a href="{vdk}">Thorcast.AI vs Dataiku</a> y <a href="{vdr}">Thorcast.AI vs DataRobot</a>.</p>'),
            ("Cómo decidir: una evaluación en 5 pasos",
             "<ol>"
             "<li><strong>Anota los casos de uso de los próximos 12 a 24 meses.</strong> Muchos proyectos de IA en distintas áreas apuntan a una plataforma horizontal; "
             "una o dos decisiones de alto valor, como la aprobación de crédito o la fuga de clientes, apuntan a una herramienta enfocada.</li>"
             "<li><strong>Define quién hará el trabajo.</strong> Lista a los data scientists, analistas y expertos de negocio que construirán y mantendrán los modelos, y "
             "revisa si la interfaz de cada plataforma (visual, código, agentes) les calza.</li>"
             "<li><strong>Haz la misma prueba con los mismos datos.</strong> Usa un mismo dataset histórico, el mismo objetivo, la misma partición temporal y las mismas "
             "métricas (por ejemplo Gini, KS o lift). Ambos ofrecen pruebas: 14 días en Dataiku Cloud y 30 días en DataRobot.</li>"
             "<li><strong>Contrasta la documentación y el despliegue con tus normas.</strong> Pide a tu equipo de riesgo de modelos o de cumplimiento que revise las "
             "explicaciones y los documentos generados, y confirma la opción de despliegue (SaaS, tu nube, on-premise, sin conexión) que exige seguridad.</li>"
             "<li><strong>Mide la decisión, no solo el modelo.</strong> Estima cuánto vale el mejor modelo en aprobaciones, pérdidas o clientes retenidos, y cómo el score "
             "se convierte en una regla en producción. Luego pide una cotización por escrito a cada proveedor, ya que ninguno publica precios.</li>"
             "</ol>"),
        ],
        FAQ=[
            ("¿Cuál es la principal diferencia entre Dataiku y DataRobot?",
             "Dataiku se centra en un espacio colaborativo y gobernado para preparación de datos, machine learning, IA generativa y agentes entre muchos equipos, con recetas visuales y código. "
             "DataRobot se centra en un AutoML maduro y en una plataforma para construir, operar y gobernar agentes de IA y modelos predictivos. Ambas se despliegan en la nube o en tus instalaciones."),
            ("DataRobot vs Dataiku: ¿cuál es mejor para AutoML?",
             "Ambas ofrecen AutoML con comparación de modelos. DataRobot es conocida por su AutoML maduro, con rankings, muchas familias de algoritmos y restricciones monótonas en algunos modelos. "
             "Dataiku combina AutoML con ML visual para predicción, clustering, series de tiempo, ML causal y visión por computador. Pruébalas con los mismos datos y métricas."),
            ("¿Cuál es más fácil para usuarios de negocio, Dataiku o DataRobot?",
             "Dataiku está pensada para que expertos de negocio, equipos de datos y TI trabajen juntos, con recetas visuales y una interfaz en lenguaje natural llamada Cobuild. "
             "DataRobot está pensada principalmente para organizaciones con equipos de data science. Para compararlas, haz una prueba con las personas que la van a usar."),
            ("¿Dataiku o DataRobot incluyen datos de terceros?",
             "En su documentación no encontramos datos de terceros o alternativos incluidos en ninguno de los dos productos. Dataiku se conecta a tus fuentes con decenas de conectores y suma geocodificación; "
             "Feature Discovery de DataRobot construye variables a partir de tus propios datasets relacionados."),
            ("¿Dataiku y DataRobot pueden funcionar on-premise?",
             "Sí. Dataiku funciona como Dataiku Cloud, en tu propio tenant de AWS, Azure o GCP, o como instalación Linux en tus instalaciones, incluso sin conexión a internet. "
             "DataRobot funciona como SaaS multi-tenant o single-tenant, en una VPC autogestionada u on-premise, incluso sin conexión."),
            ("¿Sirven Dataiku y DataRobot para scoring crediticio?",
             "Ambas pueden construir modelos de crédito. Dataiku publica una Credit Scoring Solution con binning WoE, filtro por IV y scorecard logístico que requiere un plugin; no encontramos inferencia de "
             "rechazados ni estrategia de punto de corte en ella. DataRobot ofrece plantillas de documentación orientadas a SR 11-7. Los equipos enfocados solo en riesgo de crédito también pueden evaluar herramientas especializadas como Thorcast.AI."),
        ],
        MORE=[(vdk, "Thorcast.AI vs Dataiku"), (vdr, "Thorcast.AI vs DataRobot"),
              (_ALT[L][0], "Alternativas a Dataiku"), (_ALT[L][1], "Alternativas a DataRobot"),
              (_GUIDE[L], "Cómo elegir software de scoring crediticio"), (_AUTOML[L], "Plataforma de AutoML para banca y seguros"),
              (_DECIDE[L], "Software de decisión de crédito")],
    )


# ---------------------------------------------------------------- PT
def _pt():
    L = "pt"
    vdk, vdr = _vs(L, "thorcast-vs-dataiku"), _vs(L, "thorcast-vs-datarobot")
    return dict(
        FILE="dataiku-vs-datarobot-pt.html",
        TITLE="Dataiku vs DataRobot: diferenças e como escolher (2026)",
        DESC="Dataiku vs DataRobot: o que é cada plataforma, preparação de dados, AutoML, agentes, explicabilidade, implantação e como escolher entre elas.",
        H1="Dataiku vs DataRobot: diferenças e como escolher",
        TAG="COMPARAÇÃO",
        META="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · 8 min de leitura",
        CRUMB="Dataiku vs DataRobot",
        ABOUT="Dataiku vs DataRobot",
        DEF=("Dataiku e DataRobot são plataformas corporativas de IA que rodam na nuvem ou nas suas instalações. "
             "O Dataiku gira em torno da preparação de dados colaborativa e da governança para muitas equipes, com receitas visuais e código. "
             "O DataRobot gira em torno de um AutoML maduro e, hoje, de uma plataforma para construir, operar e governar agentes de IA. "
             "Pela documentação, nenhum dos dois inclui dados de terceiros."),
        INTRO=("<p>Se você está comparando <strong>Dataiku vs DataRobot</strong> (ou pesquisou <strong>DataRobot vs Dataiku</strong>), provavelmente está escolhendo "
               "uma plataforma corporativa de machine learning e IA generativa. As duas são consolidadas, cobrem o ciclo de vida do modelo dos dados até a "
               "implantação e oferecem explicabilidade e governança. A diferença está na origem, no público para o qual foram pensadas e em como se começa.</p>"
               "<p>Esta página coloca as duas lado a lado usando apenas o que cada fornecedor publica no próprio site e na documentação, verificados em novembro de 2026. "
               "<strong>Esta página foi escrita pela Thorcast.AI.</strong> Fazemos uma plataforma de análise preditiva para bancos, seguradoras, telecom e varejo, "
               "por isso, no final, explicamos brevemente onde nos encaixamos em risco de crédito. A comparação em si é neutra: sem notas, sem preços e sem "
               "afirmações além do material dos fornecedores.</p>"),
        SECTIONS=[
            ("Dataiku vs DataRobot: ficha rápida", _table(L) + _src(L)),
            ("O que é o Dataiku",
             f"<p>{_t(L, 'what', DK)} O ponto de partida é o projeto compartilhado: especialistas de negócio, equipes de dados e TI trabalham no mesmo lugar, "
             "com receitas visuais para quem prefere não programar e Python, R ou SQL para quem programa.</p>"
             "<p>Na preparação de dados, o Dataiku oferece mais de 100 transformadores nas receitas visuais, com assistentes de IA generativa que transformam "
             "um pedido em etapas de preparação. Na modelagem, cobre previsão, clustering, séries temporais, ML causal e visão computacional, com "
             "comparação de modelos. Em IA generativa, soma agentes visuais e de código, um Agent Hub, gestão de agentes, a interface em linguagem "
             "natural Cobuild e um LLM Mesh que funciona entre diferentes provedores de modelos.</p>"
             "<p>Para crédito, o Dataiku publica uma Credit Scoring Solution empacotada com binning WoE, filtro por IV, scorecard logístico e verificações de "
             "equidade; ela exige um plugin. Dá para começar com um teste na nuvem de 14 dias ou com uma edição gratuita instalável.</p>"),
            ("O que é o DataRobot",
             f"<p>{_t(L, 'what', DR)} O DataRobot ficou conhecido pelo AutoML, que continua sendo o centro do produto: rankings de modelos, muitas "
             "famílias de algoritmos e restrições monotônicas em alguns modelos.</p>"
             "<p>Hoje o DataRobot também se posiciona em torno de agentes de IA, com a Agent Workforce Platform, um construtor de agentes para criar os "
             "seus e um ambiente de IA generativa. Na preparação de dados, o Feature Discovery une e agrega seus próprios datasets relacionados para "
             "criar variáveis. Em explicabilidade, oferece Prediction Explanations (SHAP e XEMP) e modelos de documentação de conformidade voltados "
             "ao SR 11-7, exportáveis para .docx.</p>"
             "<p>O DataRobot pode ser implantado como SaaS multi-tenant ou single-tenant, em uma VPC autogerenciada ou on-premise, inclusive em ambientes "
             "sem conexão à internet. Oferece um teste gratuito de 30 dias.</p>"),
            ("Pontos fortes e pontos a considerar",
             "<h3>Dataiku: pontos fortes</h3>" + _ul([
                 "Um só espaço governado para dados, machine learning, IA generativa e agentes, compartilhado por usuários de negócio e técnicos.",
                 "Receitas visuais e código lado a lado, com assistentes de IA generativa para preparar dados.",
                 "Amplo escopo de modelagem: previsão, clustering, séries temporais, ML causal e visão computacional.",
                 "Explicações Shapley e ICE, análise what-if, relatórios de equidade e um gerador de documentação de modelos.",
                 "Implantação flexível (SaaS, seu próprio tenant na nuvem ou Linux nas suas instalações, inclusive sem conexão) e uma edição gratuita para começar."]) +
             "<h3>Dataiku: pontos a considerar</h3>" + _ul([
                 "Não encontramos dados de terceiros ou alternativos incluídos; os dados vêm das suas fontes por meio dos conectores, além de geocodificação.",
                 "A Credit Scoring Solution exige um plugin, e não encontramos nela inferência de rejeitados nem estratégia de ponto de corte.",
                 "O apoio à decisão é a otimização genérica do limiar de classificação e a análise what-if; não encontramos ferramentas de política de crédito nem de impacto econômico.",
                 "Foi pensado principalmente para grandes empresas com muitos casos de IA entre equipes; os preços não são publicados."]) +
             "<h3>DataRobot: pontos fortes</h3>" + _ul([
                 "AutoML maduro com rankings de modelos, muitas famílias de algoritmos e restrições monotônicas em alguns modelos.",
                 "Uma plataforma e um construtor de agentes para equipes que querem criar e governar seus próprios agentes de IA.",
                 "Feature Discovery para construir variáveis a partir de tabelas relacionadas que você já tem.",
                 "Prediction Explanations (SHAP, XEMP) e modelos de documentação voltados ao SR 11-7, exportáveis para .docx.",
                 "Implantação desde SaaS até VPC autogerenciada e on-premise sem conexão, além de um teste gratuito de 30 dias."]) +
             "<h3>DataRobot: pontos a considerar</h3>" + _ul([
                 "Não encontramos enriquecimento nativo com dados de terceiros; você traz os seus dados.",
                 "A camada de decisão é a implantação, o monitoramento e a governança de modelos e agentes, então as regras e políticas de negócio ficam nos seus próprios processos.",
                 "Foi pensado principalmente para grandes empresas com equipes de ciência de dados e muitos projetos de IA e agentes; os preços não são publicados."])),
            ("Escolha o Dataiku se…", _choose(L, DK)),
            ("Escolha o DataRobot se…", _choose(L, DR)),
            ("Onde a Thorcast.AI se encaixa em risco de crédito",
             "<p>Dataiku e DataRobot são plataformas horizontais: atendem muitos setores e muitos tipos de IA. A Thorcast.AI é mais focada. É uma "
             "plataforma de análise preditiva para bancos, seguradoras, telecom e varejo, em que agentes de IA levam um modelo dos dados brutos até uma "
             "decisão de negócio:</p>"
             + _ul(["<strong>NORA</strong> prepara os dados, e <strong>MJÖ</strong> constrói e compara os modelos, explica-os em linguagem simples e redige relatórios prontos para auditoria.",
                    "A <strong>Data Enrichment Network</strong> condensa mais de 3.000 dados em 261 sinais (Core Signals, Deep Signals, Geo Intelligence e Credit Bureau). "
                    f'Em 68 modelos de 12 países, os dados alternativos elevaram o Gini em uma mediana de 35 % na experiência da nossa equipe fundadora (<a href="{_FAQ_GINI[L]}">como medimos</a>).',
                    "<strong>Champion–Challenger</strong> com impacto econômico e <strong>camadas de decisão</strong> transformam um score em uma política de crédito.",
                    "A preparação de dados, o treinamento e o scoring podem rodar na sua própria infraestrutura, então os dados sensíveis podem ficar lá. Uma prova de conceito leva cerca de uma hora."])
             + f'<p>Para ver o detalhe recurso por recurso, confira <a href="{vdk}">Thorcast.AI vs Dataiku</a> e <a href="{vdr}">Thorcast.AI vs DataRobot</a>.</p>'),
            ("Como decidir: uma avaliação em 5 passos",
             "<ol>"
             "<li><strong>Liste os casos de uso dos próximos 12 a 24 meses.</strong> Muitos projetos de IA em várias áreas apontam para uma plataforma horizontal; "
             "uma ou duas decisões de alto valor, como aprovação de crédito ou churn, apontam para uma ferramenta focada.</li>"
             "<li><strong>Defina quem vai fazer o trabalho.</strong> Liste os cientistas de dados, analistas e especialistas de negócio que vão construir e manter os "
             "modelos, e veja se a interface de cada plataforma (visual, código, agentes) combina com eles.</li>"
             "<li><strong>Faça o mesmo teste com os mesmos dados.</strong> Use um mesmo dataset histórico, o mesmo alvo, a mesma divisão temporal e as mesmas "
             "métricas (por exemplo Gini, KS ou lift). Os dois oferecem testes: 14 dias no Dataiku Cloud e 30 dias no DataRobot.</li>"
             "<li><strong>Compare a documentação e a implantação com as suas regras.</strong> Peça à equipe de risco de modelos ou de compliance que revise as "
             "explicações e os documentos gerados, e confirme a opção de implantação (SaaS, sua nuvem, on-premise, sem conexão) que a segurança exige.</li>"
             "<li><strong>Meça a decisão, não só o modelo.</strong> Estime quanto vale o modelo melhor em aprovações, perdas ou clientes retidos, e como o score "
             "vira uma regra em produção. Depois peça uma proposta por escrito a cada fornecedor, já que nenhum publica preços.</li>"
             "</ol>"),
        ],
        FAQ=[
            ("Qual é a principal diferença entre Dataiku e DataRobot?",
             "O Dataiku se concentra em um espaço colaborativo e governado para preparação de dados, machine learning, IA generativa e agentes entre muitas equipes, com receitas visuais e código. "
             "O DataRobot se concentra em um AutoML maduro e em uma plataforma para construir, operar e governar agentes de IA e modelos preditivos. Os dois rodam na nuvem ou nas suas instalações."),
            ("DataRobot vs Dataiku: qual é melhor para AutoML?",
             "Os dois oferecem AutoML com comparação de modelos. O DataRobot é conhecido pelo AutoML maduro, com rankings, muitas famílias de algoritmos e restrições monotônicas em alguns modelos. "
             "O Dataiku combina AutoML com ML visual para previsão, clustering, séries temporais, ML causal e visão computacional. Teste os dois com os mesmos dados e métricas."),
            ("Qual é mais fácil para usuários de negócio, Dataiku ou DataRobot?",
             "O Dataiku foi pensado para que especialistas de negócio, equipes de dados e TI trabalhem juntos, com receitas visuais e uma interface em linguagem natural chamada Cobuild. "
             "O DataRobot foi pensado principalmente para organizações com equipes de ciência de dados. Para comparar, faça um teste com as pessoas que vão usar a ferramenta."),
            ("Dataiku ou DataRobot incluem dados de terceiros?",
             "Na documentação não encontramos dados de terceiros ou alternativos incluídos em nenhum dos dois produtos. O Dataiku se conecta às suas fontes com dezenas de conectores e soma geocodificação; "
             "o Feature Discovery do DataRobot constrói variáveis a partir dos seus próprios datasets relacionados."),
            ("Dataiku e DataRobot podem rodar on-premise?",
             "Sim. O Dataiku roda como Dataiku Cloud, no seu próprio tenant de AWS, Azure ou GCP, ou como instalação Linux nas suas instalações, inclusive sem conexão à internet. "
             "O DataRobot roda como SaaS multi-tenant ou single-tenant, em uma VPC autogerenciada ou on-premise, inclusive sem conexão."),
            ("Dataiku e DataRobot servem para credit scoring?",
             "Os dois podem construir modelos de crédito. O Dataiku publica uma Credit Scoring Solution com binning WoE, filtro por IV e scorecard logístico que exige um plugin; não encontramos nela inferência de "
             "rejeitados nem estratégia de ponto de corte. O DataRobot oferece modelos de documentação voltados ao SR 11-7. Equipes focadas só em risco de crédito também podem avaliar ferramentas especializadas como a Thorcast.AI."),
        ],
        MORE=[(vdk, "Thorcast.AI vs Dataiku"), (vdr, "Thorcast.AI vs DataRobot"),
              (_ALT[L][0], "Alternativas ao Dataiku"), (_ALT[L][1], "Alternativas ao DataRobot"),
              (_GUIDE[L], "Como escolher software de credit scoring"), (_AUTOML[L], "Plataforma de AutoML para bancos e seguros"),
              (_DECIDE[L], "Software de decisão de crédito")],
    )


PAGES = {"en": _en(), "es": _es(), "pt": _pt()}
