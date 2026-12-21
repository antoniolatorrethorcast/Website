"""SEO (2026-12-21): hire a senior data scientist, or use Thorcast.AI? (EN/ES/PT).

Targets "senior data scientist" / "hire a data scientist" / "data scientist senior" / "científico de datos con experiencia" /
"cientista de dados sênior": the decision a bank, insurer, telco or retailer faces when it needs predictive models.
Positive framing: a senior data scientist is valuable; Thorcast.AI gives that work AI agents, external data and a platform.
Thorcast facts only from compare_content.T and the home page (verified claims). No prices, no client names, no TERRA."""
import compare_content as _CC

_T = _CC.T
DATE = "2026-12-21"


def _ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def _table(head, rows):
    return ('<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th>' + "".join(f"<th>{h}</th>" for h in head)
            + "</tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
            + "</tbody></table></div>")


_FAQ_GINI = {"en": "faq.html#gini-uplift", "es": "preguntas-frecuentes.html#gini-uplift", "pt": "perguntas-frequentes.html#gini-uplift"}
_AGENTS = {"en": "ai-agents-credit-risk.html", "es": "agentes-de-ia-para-riesgo-de-credito.html", "pt": "agentes-de-ia-para-risco-de-credito.html"}
_GOV = {"en": "model-governance-ai-agents.html", "es": "gobierno-de-modelos-con-agentes-de-ia.html", "pt": "governanca-de-modelos-com-agentes-de-ia.html"}
_GUIDE = {"en": "how-to-choose-credit-scoring-software.html", "es": "como-elegir-software-scoring-crediticio.html", "pt": "como-escolher-software-de-credit-scoring.html"}
_CC_TEST = {"en": "how-to-run-a-champion-challenger-test.html", "es": "como-hacer-una-prueba-champion-challenger.html", "pt": "como-fazer-um-teste-champion-challenger.html"}
_TUT = {"en": "tutorials.html", "es": "tutorials-es.html", "pt": "tutorials-pt.html"}
_DECIDE = {"en": "credit-decisioning-software.html", "es": "software-decision-de-credito.html", "pt": "software-de-decisao-de-credito.html"}

FILES = {"en": "hire-senior-data-scientist-or-thorcast.html",
         "es": "contratar-data-scientist-senior-o-thorcast.html",
         "pt": "contratar-cientista-de-dados-senior-ou-thorcast.html"}


# ---------------------------------------------------------------- ES
def _es():
    L = "es"
    return dict(
        FILE=FILES[L], DATE=DATE,
        TITLE="¿Contratar un data scientist senior o usar Thorcast.AI?",
        DESC="Data scientist senior o Thorcast.AI: ciencia de datos con agentes de IA, más de 3.000 data points externos y modelos en minutos, en lenguaje natural.",
        H1="¿Contratar un data scientist senior o usar Thorcast.AI?",
        TAG="GUÍA",
        META="Thorcast.AI · 21 de diciembre de 2026 · 7 min de lectura",
        CRUMB="Data scientist senior o Thorcast.AI",
        ABOUT="Data scientist senior",
        DEF=("Un data scientist senior aporta criterio y experiencia, pero llega solo: sin fuentes de datos externas, sin plataforma y con meses por delante "
             "antes del primer modelo en producción. Con Thorcast.AI, tu equipo accede a <strong>ciencia de datos de clase mundial con IA</strong>, "
             "a <strong>más de 3.000 data points externos</strong> que potencian los modelos y a una <strong>plataforma que lleva el desarrollo de meses a minutos</strong>, "
             "todo en lenguaje natural y con capas de decisión que traducen la estadística a decisiones económicas."),
        INTRO=("<p>Cuando un banco, una aseguradora, una telco o un retailer necesita modelos predictivos, la primera idea suele ser publicar un aviso: "
               "<strong>se busca data scientist senior</strong>, o un científico de datos con experiencia en riesgo de crédito, fraude o fuga de clientes. "
               "Es una buena idea: un profesional así sabe qué preguntar a los datos y cómo convertir un modelo en valor.</p>"
               "<p>La pregunta es qué necesita ese profesional para rendir desde el primer día, y cuánto tarda en tenerlo. "
               "Esta guía compara las dos alternativas y explica por qué Thorcast.AI es la forma más rápida de tener ciencia de datos de primer nivel trabajando "
               "en tu negocio. <strong>Thorcast.AI escribió esta página</strong>.</p>"),
        SECTIONS=[
            ("Lo que implica contratar un data scientist senior",
             "<p>Un data scientist con experiencia es un perfil escaso y muy buscado en todo el mundo. Antes de ver el primer modelo en producción, la empresa recorre varias etapas:</p>"
             + _ul(["<strong>Búsqueda y selección</strong> de un perfil con experiencia en la industria y en el caso de uso.",
                    "<strong>Incorporación:</strong> accesos, conocimiento de los datos internos y de las políticas del negocio.",
                    "<strong>Herramientas:</strong> definir dónde se preparan los datos, se entrenan los modelos y se documentan.",
                    "<strong>Datos externos:</strong> evaluar, contratar e integrar proveedores, uno por uno.",
                    "<strong>Desarrollo:</strong> preparar los datos, entrenar, comparar, documentar y explicar cada modelo al negocio."])
             + "<p>Todo ese recorrido se mide en meses. Y el conocimiento queda en una persona: si cambia de trabajo, el equipo empieza de nuevo.</p>"),
            ("Por qué Thorcast.AI es la mejor opción",
             '<div class="faq-item"><h3>1. Ciencia de datos de clase mundial, con IA</h3>'
             "<p>Dos agentes de IA hacen el trabajo de un equipo de ciencia de datos experimentado. <strong>NORA</strong> prepara los datos a partir de instrucciones en lenguaje natural: une, limpia y transforma tus tablas, y cada paso pasa por un motor de validación determinístico. <strong>MJÖ</strong> planifica el preprocesamiento, recomienda variables, entrena y compara varios algoritmos y presenta el campeón con Gini, KS y ROC.</p>"
             f"<p>Recibes un dataset versionado, código Python reproducible, un Playbook reutilizable, una explicación en lenguaje claro y un reporte técnico listo para auditoría. La IA planifica y el código validado ejecuta: misma entrada, mismo resultado. <a href=\"{_AGENTS[L]}\">Cómo trabajan los agentes de IA en riesgo de crédito</a>.</p></div>"
             '<div class="faq-item"><h3>2. Las mejores fuentes de datos para potenciar los modelos</h3>'
             "<p>Un data scientist trabaja con los datos que tiene la empresa. Thorcast.AI suma información externa desde el primer modelo: "
             "la Data Enrichment Network agrega más de 3.000 data points (261 señales listas para el modelo) a partir de una dirección, un email o un teléfono. "
             f'En 68 modelos de 12 países subió el Gini en una mediana de 35 % (<a href="{_FAQ_GINI[L]}">resultados por país</a>). La cobertura depende del país.</p></div>'
             '<div class="faq-item"><h3>3. Una plataforma que lleva el desarrollo de meses a minutos</h3>'
             "<p>Preparación de datos, entrenamiento, comparación de algoritmos, documentación y puntos de corte ocurren en un mismo lugar. "
             "Los modelos se construyen en minutos, no en meses, y llegan al negocio mientras la oportunidad sigue ahí: el mejor time to market posible. "
             f"{_T[L]['deploy'].replace('pueden correr', 'pueden quedarse y correr')}</p></div>"),
            ("Todo en lenguaje natural",
             "<p>No necesitas escribir código para construir un modelo. Le indicas a NORA en lenguaje natural qué necesitas —unir tablas, limpiar, construir el target— "
             "y MJÖ propone el plan de modelamiento. Cada plan espera tu aprobación, y al final recibes también el código Python reproducible. "
             "Así, analistas de negocio, equipos de riesgo y científicos de datos trabajan sobre la misma plataforma.</p>"),
            ("De la estadística a la decisión: capas de decisión",
             "<p>Un Gini o un KS no le dicen al comité cuántos créditos aprobar. "
             f"{_T[L]['decide']} Puedes usar las capas de decisión preconfiguradas o construir las tuyas con los instrumentos de decisión económica de tu negocio, "
             f'para que cada resultado estadístico se lea como aprobación, riesgo y utilidad. <a href="{_DECIDE[L]}">Más sobre software de decisión de crédito</a>.</p>'),
            ("Data scientist senior o Thorcast.AI, de un vistazo",
             _table(["Contratar un data scientist senior", "Thorcast.AI"], [
                 ("Tiempo hasta el primer modelo", "Búsqueda, incorporación, herramientas y desarrollo: meses.", "Minutos desde que cargas tus datos."),
                 ("Ciencia de datos", "La experiencia de una persona.", "Agentes de IA que preparan datos, entrenan y comparan varios algoritmos, con validación determinística."),
                 ("Datos externos", "Se evalúan, contratan e integran por separado.", "Incluidos: más de 3.000 data points de la Data Enrichment Network."),
                 ("Cómo se trabaja", "Código y herramientas que elige cada profesional.", "Lenguaje natural, con código Python reproducible al final."),
                 ("Del modelo a la decisión", "Análisis adicional para cada punto de corte.", "Capas de decisión con aprobación, riesgo e impacto económico."),
                 ("Continuidad del conocimiento", "Queda en la persona.", "Datasets versionados, Playbooks reutilizables y reportes listos para auditoría."),
             ])),
            ("¿Y si ya tienes data scientists?",
             "<p>Thorcast.AI también es para ti. Tu equipo deja de dedicar semanas a preparar datos y documentar, y pasa a cubrir más casos de uso: "
             "crédito, fraude, cobranza, fuga, venta cruzada o pricing. Los científicos de datos con experiencia definen el problema, revisan y aprueban cada plan, "
             f'y dedican su tiempo a lo que más valor genera. <a href="{_GOV[L]}">Gobierno de modelos con agentes de IA</a>.</p>'),
            ("Cómo empezar",
             f"<p>{_T[L]['start'].split(' Precios')[0]} En una hora ves el modelo construido con tus datos, el aporte de los datos externos y las capas de decisión. "
             'Escríbenos a <a href="mailto:info@thorcast.ai">info@thorcast.ai</a>.</p>'),
        ],
        FAQ=[
            ("¿Thorcast.AI reemplaza a un data scientist senior?",
             "Thorcast.AI permite que bancos, aseguradoras, corredores, telcos y retail tengan modelos de nivel productivo sin un gran equipo de data science, "
             "y que los equipos que ya existen cubran más casos de uso. Los profesionales definen el problema y aprueban cada plan; los agentes de IA hacen la preparación, el entrenamiento y la documentación."),
            ("¿Necesito saber programar para usar Thorcast.AI?",
             "No. Todo se pide en lenguaje natural y cada plan espera tu aprobación. Si tu equipo programa, recibe también el código Python reproducible de cada paso."),
            ("¿Qué datos externos incluye Thorcast.AI?",
             "La Data Enrichment Network agrega más de 3.000 data points (261 señales listas para el modelo) a partir de una dirección, un email o un teléfono. La cobertura depende del país."),
            ("¿Mis datos pueden quedarse en mi empresa?",
             "Sí. Thorcast.AI funciona en Thorcast Cloud, en tus instalaciones o en la app, y la preparación de datos, el entrenamiento y el scoring pueden quedarse en tu infraestructura."),
            ("¿Cuánto tarda en estar listo un modelo?",
             "Minutos desde que cargas tus datos. Puedes verlo en una prueba de concepto de una hora con tu propia muestra."),
        ],
        MORE=[(_AGENTS[L], "Agentes de IA para riesgo de crédito"), (_GUIDE[L], "Cómo elegir software de scoring crediticio"),
              (_CC_TEST[L], "Cómo hacer una prueba champion–challenger"), (_TUT[L], "Videos tutoriales de Thorcast.AI")],
    )


# ---------------------------------------------------------------- EN
def _en():
    L = "en"
    return dict(
        FILE=FILES[L], DATE=DATE,
        TITLE="Hire a Senior Data Scientist or Use Thorcast.AI?",
        DESC="Senior data scientist or Thorcast.AI: world-class data science with AI agents, 3,000+ external data points and models in minutes, in natural language.",
        H1="Should you hire a senior data scientist or use Thorcast.AI?",
        TAG="GUIDE",
        META="Thorcast.AI · December 21, 2026 · 7 min read",
        CRUMB="Senior data scientist or Thorcast.AI",
        ABOUT="Senior data scientist",
        DEF=("A senior data scientist brings judgment and experience, but arrives alone: no external data sources, no platform, and months ahead "
             "before the first model reaches production. With Thorcast.AI your team gets <strong>world-class data science with AI</strong>, "
             "<strong>3,000+ external data points</strong> that make models stronger, and a <strong>platform that turns months of development into minutes</strong>, "
             "all in natural language, with decision layers that turn statistics into economic decisions."),
        INTRO=("<p>When a bank, insurer, telco or retailer needs predictive models, the first idea is often a job post: "
               "<strong>hiring: senior data scientist</strong>, or an experienced data scientist for credit risk, fraud or churn. "
               "It is a good idea: someone like that knows what to ask the data and how to turn a model into value.</p>"
               "<p>The question is what that person needs to deliver from day one, and how long it takes to get it. "
               "This guide compares both options and explains why Thorcast.AI is the fastest way to put top-tier data science to work in your business. "
               "<strong>Thorcast.AI wrote this page</strong>.</p>"),
        SECTIONS=[
            ("What hiring a senior data scientist involves",
             "<p>Experienced data scientists are scarce and in demand worldwide. Before the first model reaches production, a company goes through several stages:</p>"
             + _ul(["<strong>Search and selection</strong> of someone with experience in your industry and use case.",
                    "<strong>Onboarding:</strong> access, knowledge of internal data and business policies.",
                    "<strong>Tooling:</strong> deciding where data is prepared, models are trained and documentation lives.",
                    "<strong>External data:</strong> evaluating, contracting and integrating providers, one by one.",
                    "<strong>Development:</strong> preparing data, training, comparing, documenting and explaining each model to the business."])
             + "<p>That journey is measured in months. And the knowledge stays with one person: if they move on, the team starts over.</p>"),
            ("Why Thorcast.AI is the better choice",
             '<div class="faq-item"><h3>1. World-class data science, with AI</h3>'
             "<p>Two AI agents do the work of an experienced data science team. <strong>NORA</strong> prepares the data from natural-language instructions: it joins, cleans and transforms your tables, and every step goes through a deterministic validation engine. <strong>MJÖ</strong> plans the preprocessing, recommends variables, trains and compares several algorithms and presents the champion with Gini, KS and ROC.</p>"
             f"<p>You get a versioned dataset, reproducible Python code, a reusable Playbook, a plain-language explanation and an audit-ready technical report. The AI plans and validated code executes: same input, same result. <a href=\"{_AGENTS[L]}\">How AI agents work in credit risk</a>.</p></div>"
             '<div class="faq-item"><h3>2. The best data sources to power your models</h3>'
             "<p>A data scientist works with the data the company already has. Thorcast.AI adds external information from the first model: "
             "the Data Enrichment Network adds 3,000+ data points (261 model-ready signals) from an address, an email or a phone number. "
             f'Across 68 models in 12 countries it raised Gini by a median of 35% (<a href="{_FAQ_GINI[L]}">results by country</a>). Coverage depends on the country.</p></div>'
             '<div class="faq-item"><h3>3. A platform that turns months of development into minutes</h3>'
             "<p>Data preparation, training, algorithm comparison, documentation and cutoffs happen in one place. "
             "Models are built in minutes, not months, and reach the business while the opportunity is still there: the best possible time to market. "
             f"{_T[L]['deploy'].replace('can run', 'can stay and run')}</p></div>"),
            ("Everything in natural language",
             "<p>You don't need to write code to build a model. Tell NORA in natural language what you need (join tables, clean, build the target) "
             "and MJÖ proposes the modeling plan. Every plan waits for your approval, and you also get reproducible Python code at the end. "
             "Business analysts, risk teams and data scientists work on the same platform.</p>"),
            ("From statistics to decisions: decision layers",
             "<p>A Gini or a KS does not tell the credit committee how many loans to approve. "
             f"{_T[L]['decide']} Use the preconfigured decision layers or build your own with your business's economic decision instruments, "
             f'so every statistical result reads as approval, risk and profit. <a href="{_DECIDE[L]}">More on credit decisioning software</a>.</p>'),
            ("Senior data scientist or Thorcast.AI at a glance",
             _table(["Hiring a senior data scientist", "Thorcast.AI"], [
                 ("Time to first model", "Search, onboarding, tooling and development: months.", "Minutes after you load your data."),
                 ("Data science", "One person's experience.", "AI agents that prepare data, train and compare several algorithms, with deterministic validation."),
                 ("External data", "Evaluated, contracted and integrated separately.", "Included: 3,000+ data points from the Data Enrichment Network."),
                 ("How work gets done", "Code and tools chosen by each person.", "Natural language, with reproducible Python code at the end."),
                 ("From model to decision", "Extra analysis for each cutoff.", "Decision layers with approval, risk and economic impact."),
                 ("Knowledge continuity", "Stays with the person.", "Versioned datasets, reusable Playbooks and audit-ready reports."),
             ])),
            ("What if you already have data scientists?",
             "<p>Thorcast.AI is for you too. Your team stops spending weeks preparing data and writing documentation, and covers more use cases: "
             "credit, fraud, collections, churn, cross-sell or pricing. Experienced data scientists frame the problem, review and approve every plan, "
             f'and spend their time where it creates the most value. <a href="{_GOV[L]}">Model governance with AI agents</a>.</p>'),
            ("How to get started",
             f"<p>{_T[L]['start'].split(' Pricing')[0].split(' Prices')[0]} In one hour you see the model built on your data, the lift from external data and the decision layers. "
             'Write to <a href="mailto:info@thorcast.ai">info@thorcast.ai</a>.</p>'),
        ],
        FAQ=[
            ("Does Thorcast.AI replace a senior data scientist?",
             "Thorcast.AI lets banks, insurers, brokers, telcos and retailers have production-grade models without a large data science team, "
             "and lets existing teams cover more use cases. People frame the problem and approve every plan; the AI agents do the preparation, training and documentation."),
            ("Do I need to code to use Thorcast.AI?",
             "No. Everything is requested in natural language and every plan waits for your approval. If your team codes, it also gets reproducible Python code for each step."),
            ("What external data does Thorcast.AI include?",
             "The Data Enrichment Network adds 3,000+ data points (261 model-ready signals) from an address, an email or a phone number. Coverage depends on the country."),
            ("Can my data stay in my company?",
             "Yes. Thorcast.AI runs in Thorcast Cloud, on your premises or in the app, and data preparation, training and scoring can stay on your infrastructure."),
            ("How long does it take to get a model?",
             "Minutes after you load your data. You can see it in a one-hour proof of concept with your own sample."),
        ],
        MORE=[(_AGENTS[L], "AI agents for credit risk"), (_GUIDE[L], "How to choose credit scoring software"),
              (_CC_TEST[L], "How to run a champion–challenger test"), (_TUT[L], "Thorcast.AI video tutorials")],
    )


# ---------------------------------------------------------------- PT
def _pt():
    L = "pt"
    return dict(
        FILE=FILES[L], DATE=DATE,
        TITLE="Contratar um cientista de dados sênior ou a Thorcast.AI?",
        DESC="Cientista de dados sênior ou Thorcast.AI: ciência de dados com agentes de IA, mais de 3.000 data points externos e modelos em minutos, em linguagem natural.",
        H1="Contratar um cientista de dados sênior ou usar a Thorcast.AI?",
        TAG="GUIA",
        META="Thorcast.AI · 21 de dezembro de 2026 · 7 min de leitura",
        CRUMB="Cientista de dados sênior ou Thorcast.AI",
        ABOUT="Cientista de dados sênior",
        DEF=("Um cientista de dados sênior traz critério e experiência, mas chega sozinho: sem fontes de dados externas, sem plataforma e com meses pela frente "
             "antes do primeiro modelo em produção. Com a Thorcast.AI, sua equipe acessa <strong>ciência de dados de classe mundial com IA</strong>, "
             "<strong>mais de 3.000 data points externos</strong> que potencializam os modelos e uma <strong>plataforma que leva o desenvolvimento de meses a minutos</strong>, "
             "tudo em linguagem natural e com camadas de decisão que traduzem a estatística em decisões econômicas."),
        INTRO=("<p>Quando um banco, uma seguradora, uma telco ou um varejista precisa de modelos preditivos, a primeira ideia costuma ser publicar uma vaga: "
               "<strong>procura-se cientista de dados sênior</strong> (data scientist sênior), com experiência em risco de crédito, fraude ou churn. "
               "É uma boa ideia: um profissional assim sabe o que perguntar aos dados e como transformar um modelo em valor.</p>"
               "<p>A questão é do que esse profissional precisa para render desde o primeiro dia, e quanto tempo leva para ter isso. "
               "Este guia compara as duas alternativas e explica por que a Thorcast.AI é a forma mais rápida de colocar ciência de dados de primeiro nível para trabalhar "
               "no seu negócio. <strong>A Thorcast.AI escreveu esta página</strong>.</p>"),
        SECTIONS=[
            ("O que envolve contratar um cientista de dados sênior",
             "<p>Cientistas de dados experientes são escassos e disputados no mundo todo. Antes do primeiro modelo em produção, a empresa passa por várias etapas:</p>"
             + _ul(["<strong>Busca e seleção</strong> de um perfil com experiência no setor e no caso de uso.",
                    "<strong>Integração:</strong> acessos, conhecimento dos dados internos e das políticas do negócio.",
                    "<strong>Ferramentas:</strong> definir onde os dados são preparados, os modelos treinados e documentados.",
                    "<strong>Dados externos:</strong> avaliar, contratar e integrar fornecedores, um a um.",
                    "<strong>Desenvolvimento:</strong> preparar os dados, treinar, comparar, documentar e explicar cada modelo ao negócio."])
             + "<p>Todo esse caminho é medido em meses. E o conhecimento fica em uma pessoa: se ela muda de emprego, a equipe recomeça.</p>"),
            ("Por que a Thorcast.AI é a melhor opção",
             '<div class="faq-item"><h3>1. Ciência de dados de classe mundial, com IA</h3>'
             "<p>Dois agentes de IA fazem o trabalho de uma equipe de ciência de dados experiente. A <strong>NORA</strong> prepara os dados a partir de instruções em linguagem natural: une, limpa e transforma suas tabelas, e cada passo passa por um motor de validação determinístico. O <strong>MJÖ</strong> planeja o pré-processamento, recomenda variáveis, treina e compara vários algoritmos e apresenta o campeão com Gini, KS e ROC.</p>"
             f"<p>Você recebe um dataset versionado, código Python reproduzível, um Playbook reutilizável, uma explicação em linguagem clara e um relatório técnico pronto para auditoria. A IA planeja e o código validado executa: mesma entrada, mesmo resultado. <a href=\"{_AGENTS[L]}\">Como os agentes de IA trabalham em risco de crédito</a>.</p></div>"
             '<div class="faq-item"><h3>2. As melhores fontes de dados para potencializar os modelos</h3>'
             "<p>Um cientista de dados trabalha com os dados que a empresa já tem. A Thorcast.AI soma informação externa desde o primeiro modelo: "
             "a Data Enrichment Network adiciona mais de 3.000 data points (261 sinais prontos para o modelo) a partir de um endereço, um e-mail ou um telefone. "
             f'Em 68 modelos de 12 países, elevou o Gini em uma mediana de 35 % (<a href="{_FAQ_GINI[L]}">resultados por país</a>). A cobertura depende do país.</p></div>'
             '<div class="faq-item"><h3>3. Uma plataforma que leva o desenvolvimento de meses a minutos</h3>'
             "<p>Preparação de dados, treinamento, comparação de algoritmos, documentação e pontos de corte acontecem em um só lugar. "
             "Os modelos são construídos em minutos, não em meses, e chegam ao negócio enquanto a oportunidade ainda existe: o melhor time to market possível. "
             f"{_T[L]['deploy'].replace('podem rodar', 'podem ficar e rodar')}</p></div>"),
            ("Tudo em linguagem natural",
             "<p>Você não precisa escrever código para construir um modelo. Diga à NORA em linguagem natural o que precisa — unir tabelas, limpar, construir o target — "
             "e o MJÖ propõe o plano de modelagem. Cada plano aguarda sua aprovação, e no final você também recebe o código Python reproduzível. "
             "Analistas de negócio, equipes de risco e cientistas de dados trabalham na mesma plataforma.</p>"),
            ("Da estatística à decisão: camadas de decisão",
             "<p>Um Gini ou um KS não diz ao comitê quantos créditos aprovar. "
             f"{_T[L]['decide']} Você pode usar as camadas de decisão pré-configuradas ou construir as suas com os instrumentos de decisão econômica do seu negócio, "
             f'para que cada resultado estatístico seja lido como aprovação, risco e lucro. <a href="{_DECIDE[L]}">Mais sobre software de decisão de crédito</a>.</p>'),
            ("Cientista de dados sênior ou Thorcast.AI, em resumo",
             _table(["Contratar um cientista de dados sênior", "Thorcast.AI"], [
                 ("Tempo até o primeiro modelo", "Busca, integração, ferramentas e desenvolvimento: meses.", "Minutos depois de carregar seus dados."),
                 ("Ciência de dados", "A experiência de uma pessoa.", "Agentes de IA que preparam dados, treinam e comparam vários algoritmos, com validação determinística."),
                 ("Dados externos", "Avaliados, contratados e integrados separadamente.", "Incluídos: mais de 3.000 data points da Data Enrichment Network."),
                 ("Como se trabalha", "Código e ferramentas escolhidos por cada profissional.", "Linguagem natural, com código Python reproduzível no final."),
                 ("Do modelo à decisão", "Análise adicional para cada ponto de corte.", "Camadas de decisão com aprovação, risco e impacto econômico."),
                 ("Continuidade do conhecimento", "Fica com a pessoa.", "Datasets versionados, Playbooks reutilizáveis e relatórios prontos para auditoria."),
             ])),
            ("E se você já tem cientistas de dados?",
             "<p>A Thorcast.AI também é para você. Sua equipe deixa de gastar semanas preparando dados e documentando, e passa a cobrir mais casos de uso: "
             "crédito, fraude, cobrança, churn, venda cruzada ou pricing. Os cientistas de dados experientes definem o problema, revisam e aprovam cada plano "
             f'e dedicam seu tempo ao que gera mais valor. <a href="{_GOV[L]}">Governança de modelos com agentes de IA</a>.</p>'),
            ("Como começar",
             f"<p>{_T[L]['start'].split(' Preços')[0]} Em uma hora você vê o modelo construído com seus dados, o ganho dos dados externos e as camadas de decisão. "
             'Escreva para <a href="mailto:info@thorcast.ai">info@thorcast.ai</a>.</p>'),
        ],
        FAQ=[
            ("A Thorcast.AI substitui um cientista de dados sênior?",
             "A Thorcast.AI permite que bancos, seguradoras, corretoras, telcos e varejo tenham modelos de nível produtivo sem uma grande equipe de data science, "
             "e que as equipes existentes cubram mais casos de uso. Os profissionais definem o problema e aprovam cada plano; os agentes de IA fazem a preparação, o treinamento e a documentação."),
            ("Preciso saber programar para usar a Thorcast.AI?",
             "Não. Tudo é pedido em linguagem natural e cada plano aguarda sua aprovação. Se sua equipe programa, também recebe o código Python reproduzível de cada passo."),
            ("Quais dados externos a Thorcast.AI inclui?",
             "A Data Enrichment Network adiciona mais de 3.000 data points (261 sinais prontos para o modelo) a partir de um endereço, um e-mail ou um telefone. A cobertura depende do país."),
            ("Meus dados podem ficar na minha empresa?",
             "Sim. A Thorcast.AI funciona na Thorcast Cloud, nas suas instalações ou no app, e a preparação de dados, o treinamento e o scoring podem ficar na sua infraestrutura."),
            ("Quanto tempo leva para ter um modelo?",
             "Minutos depois de carregar seus dados. Você pode ver isso em uma prova de conceito de uma hora com sua própria amostra."),
        ],
        MORE=[(_AGENTS[L], "Agentes de IA para risco de crédito"), (_GUIDE[L], "Como escolher software de credit scoring"),
              (_CC_TEST[L], "Como fazer um teste champion–challenger"), (_TUT[L], "Vídeos tutoriais da Thorcast.AI")],
    )


PAGES = {"en": _en(), "es": _es(), "pt": _pt()}
