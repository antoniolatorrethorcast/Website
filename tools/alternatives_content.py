"""'Alternatives to <rival>' pages (EN / ES / PT), rendered by tools/build_compare_faq.py.
Rival facts come from compare_content.COMPARE (vendor pages verified November 2026). Thorcast claims = what thorcast.ai publishes.
Only positive framing about Thorcast (Antonio, 2026-11-30); no TERRA, no prices."""

DATE = "2026-11-30"

FILES = {
    "DataRobot": {"en": "datarobot-alternatives.html", "es": "alternativas-a-datarobot.html", "pt": "alternativas-ao-datarobot.html"},
    "Dataiku": {"en": "dataiku-alternatives.html", "es": "alternativas-a-dataiku.html", "pt": "alternativas-ao-dataiku.html"},
    "H2O.ai": {"en": "h2o-ai-alternatives.html", "es": "alternativas-a-h2o-ai.html", "pt": "alternativas-ao-h2o-ai.html"},
    "SAS Viya": {"en": "sas-viya-alternatives.html", "es": "alternativas-a-sas-viya.html", "pt": "alternativas-ao-sas-viya.html"},
}

# Rival-specific copy: why teams compare it, and the short answer
RIVAL = {
    "DataRobot": {
        "en": dict(why="Teams that use or evaluate DataRobot often look for an option focused on a specific business problem, such as credit risk, churn or fraud, where data preparation, alternative data, the model and the business decision come together in one flow.",
                   answer="Thorcast.AI is a predictive analytics platform for banks, insurers, telcos and retailers. AI agents prepare the data, build and compare the models and explain them, alternative data is built in, and decision layers show the economic impact of every cutoff."),
        "es": dict(why="Los equipos que usan o evalúan DataRobot a menudo buscan una opción enfocada en un problema de negocio concreto, como riesgo de crédito, fuga o fraude, donde la preparación de datos, los datos alternativos, el modelo y la decisión de negocio se unen en un mismo flujo.",
                   answer="Thorcast.AI es una plataforma de analítica predictiva para bancos, aseguradoras, telcos y retail. Agentes de IA preparan los datos, construyen, comparan y explican los modelos, los datos alternativos vienen incluidos y las capas de decisión muestran el impacto económico de cada punto de corte."),
        "pt": dict(why="As equipes que usam ou avaliam o DataRobot muitas vezes buscam uma opção focada em um problema de negócio concreto, como risco de crédito, churn ou fraude, onde a preparação de dados, os dados alternativos, o modelo e a decisão de negócio se juntam em um só fluxo.",
                   answer="A Thorcast.AI é uma plataforma de análise preditiva para bancos, seguradoras, telcos e varejo. Agentes de IA preparam os dados, constroem, comparam e explicam os modelos, os dados alternativos já vêm incluídos e as camadas de decisão mostram o impacto econômico de cada ponto de corte."),
    },
    "Dataiku": {
        "en": dict(why="Teams that use or evaluate Dataiku often want a faster route for one high-value use case, such as a credit scorecard, a churn model or a collections model, with the cutoff strategy and its economic impact included, alongside their wider data platform.",
                   answer="Thorcast.AI takes a predictive model from raw data to a business decision in one place: NORA prepares the data, MJÖ builds and compares the models, alternative data is built in, and decision layers and Champion–Challenger show the economic impact before anything changes in production."),
        "es": dict(why="Los equipos que usan o evalúan Dataiku a menudo quieren una ruta más rápida para un caso de uso de alto valor, como un scorecard de crédito, un modelo de fuga o uno de cobranza, con la estrategia de punto de corte y su impacto económico incluidos, junto a su plataforma de datos más amplia.",
                   answer="Thorcast.AI lleva un modelo predictivo desde los datos crudos hasta una decisión de negocio en un solo lugar: NORA prepara los datos, MJÖ construye y compara los modelos, los datos alternativos vienen incluidos, y las capas de decisión y Champion–Challenger muestran el impacto económico antes de cambiar nada en producción."),
        "pt": dict(why="As equipes que usam ou avaliam o Dataiku muitas vezes querem um caminho mais rápido para um caso de uso de alto valor, como um scorecard de crédito, um modelo de churn ou de cobrança, com a estratégia de ponto de corte e o impacto econômico incluídos, ao lado da sua plataforma de dados mais ampla.",
                   answer="A Thorcast.AI leva um modelo preditivo dos dados brutos até uma decisão de negócio em um só lugar: a NORA prepara os dados, o MJÖ constrói e compara os modelos, os dados alternativos já vêm incluídos, e as camadas de decisão e o Champion–Challenger mostram o impacto econômico antes de mudar qualquer coisa em produção."),
    },
    "H2O.ai": {
        "en": dict(why="Teams that use or evaluate H2O.ai often look for a platform where business analysts, not only data scientists, can build and explain production-grade models, with alternative data and the business decision included.",
                   answer="With Thorcast.AI, analysts and data scientists ask in plain language and the agents do the technical work: NORA prepares the data and MJÖ builds, compares and explains the models. Alternative data is built in, and decision layers turn the score into a cutoff with its economic impact."),
        "es": dict(why="Los equipos que usan o evalúan H2O.ai a menudo buscan una plataforma donde los analistas de negocio, no solo los data scientists, puedan construir y explicar modelos de nivel productivo, con los datos alternativos y la decisión de negocio incluidos.",
                   answer="Con Thorcast.AI, analistas y data scientists preguntan en lenguaje natural y los agentes hacen el trabajo técnico: NORA prepara los datos y MJÖ construye, compara y explica los modelos. Los datos alternativos vienen incluidos y las capas de decisión convierten el score en un punto de corte con su impacto económico."),
        "pt": dict(why="As equipes que usam ou avaliam o H2O.ai muitas vezes buscam uma plataforma onde analistas de negócio, e não só cientistas de dados, possam construir e explicar modelos de nível produtivo, com os dados alternativos e a decisão de negócio incluídos.",
                   answer="Com a Thorcast.AI, analistas e cientistas de dados perguntam em linguagem natural e os agentes fazem o trabalho técnico: a NORA prepara os dados e o MJÖ constrói, compara e explica os modelos. Os dados alternativos já vêm incluídos e as camadas de decisão transformam o score em um ponto de corte com o seu impacto econômico."),
    },
    "SAS Viya": {
        "en": dict(why="Risk teams that use or evaluate SAS often look for a faster way to build and challenge credit models, with machine learning, alternative data and plain-language explanations, while keeping the evidence their validators expect.",
                   answer="Thorcast.AI builds credit risk models with Gini, KS and ROC, adds alternative data from an address, email or phone, and shows approval, risk and economic impact for every cutoff. Champion–Challenger compares a new model with your current scorecard, and MJÖ generates audit-ready reports."),
        "es": dict(why="Los equipos de riesgo que usan o evalúan SAS a menudo buscan una forma más rápida de construir y desafiar modelos de crédito, con machine learning, datos alternativos y explicaciones en lenguaje claro, manteniendo la evidencia que esperan sus validadores.",
                   answer="Thorcast.AI construye modelos de riesgo de crédito con Gini, KS y ROC, agrega datos alternativos a partir de una dirección, un email o un teléfono, y muestra aprobación, riesgo e impacto económico para cada punto de corte. Champion–Challenger compara un modelo nuevo con tu scorecard actual y MJÖ genera reportes listos para auditoría."),
        "pt": dict(why="As equipes de risco que usam ou avaliam o SAS muitas vezes buscam uma forma mais rápida de construir e desafiar modelos de crédito, com machine learning, dados alternativos e explicações em linguagem clara, mantendo a evidência que os validadores esperam.",
                   answer="A Thorcast.AI constrói modelos de risco de crédito com Gini, KS e ROC, soma dados alternativos a partir de um endereço, e-mail ou telefone, e mostra aprovação, risco e impacto econômico para cada ponto de corte. O Champion–Challenger compara um modelo novo com o seu scorecard atual e o MJÖ gera relatórios prontos para auditoria."),
    },
}

UI = {
    "en": dict(
        title="{n} alternatives for predictive analytics and credit risk (2026)", h1="{n} alternatives",
        desc="Looking for a {n} alternative? Compare the main types of alternatives and see how Thorcast.AI takes a predictive model from raw data to a business decision, with AI agents and alternative data built in.",
        tag="ALTERNATIVES", meta="Thorcast.AI · Updated November 2026", crumb="{n} alternatives",
        why_h="Why teams look for a {n} alternative", types_h="Types of alternatives",
        types=[("Other enterprise AI and ML platforms", "Broad platforms for many AI projects across industries, such as {others}."),
               ("Cloud ML services", "Managed services from the large cloud providers (AWS SageMaker, Azure Machine Learning, Google Vertex AI), for teams that build and operate their own pipelines."),
               ("Open-source libraries", "scikit-learn, XGBoost, LightGBM and MLflow, for teams with the engineering capacity to assemble and maintain the stack."),
               ("Platforms focused on a business decision", "Tools built around a specific outcome, such as approving credit, retaining customers or recovering debt. Thorcast.AI is in this group.")],
        us_h="Thorcast.AI as a {n} alternative", glance_h="Thorcast.AI and {n} at a glance",
        eval_h="How to evaluate an alternative in one week",
        eval=["Pick one use case with a clear business result, such as approvals, losses, churn or recoveries.",
              "Use the same historical sample and the same target definition for every option.",
              "Compare ranking (Gini, KS), the result at the cutoff and the economic impact, not only accuracy.",
              "Check how long each option took from raw data to a decision you could defend before a committee.",
              "With Thorcast.AI, a proof of concept with your own sample takes about an hour."],
        faq_h="Frequently asked questions", more_h="Keep reading",
        faq=[("Is Thorcast.AI a {n} alternative?", "{answer}"),
             ("Can Thorcast.AI run on my own infrastructure?", "Yes. Thorcast runs in Thorcast Cloud, on your premises or in the app, and data preparation, training and scoring can run on your infrastructure, so sensitive data can stay there."),
             ("How do I try Thorcast.AI?", "With a one-hour proof of concept on your own sample: we enrich it, train a challenger model and compare it with your current score. Write to info@thorcast.ai.")],
        vs="Full comparison: Thorcast.AI vs {n}", src="Sources ({n}, checked November 2026): ",
        tm=". Vendor capabilities change; check their site for the latest. {tm}"),
    "es": dict(
        title="Alternativas a {n} para analítica predictiva y riesgo de crédito (2026)", h1="Alternativas a {n}",
        desc="¿Buscas una alternativa a {n}? Compara los tipos de alternativas y mira cómo Thorcast.AI lleva un modelo predictivo desde los datos crudos hasta una decisión de negocio, con agentes de IA y datos alternativos incluidos.",
        tag="ALTERNATIVAS", meta="Thorcast.AI · Actualizado en noviembre de 2026", crumb="Alternativas a {n}",
        why_h="Por qué los equipos buscan una alternativa a {n}", types_h="Tipos de alternativas",
        types=[("Otras plataformas empresariales de IA y ML", "Plataformas amplias para muchos proyectos de IA en distintas industrias, como {others}."),
               ("Servicios de ML en la nube", "Servicios administrados de los grandes proveedores de nube (AWS SageMaker, Azure Machine Learning, Google Vertex AI), para equipos que construyen y operan sus propios pipelines."),
               ("Librerías de código abierto", "scikit-learn, XGBoost, LightGBM y MLflow, para equipos con capacidad de ingeniería para armar y mantener el stack."),
               ("Plataformas enfocadas en una decisión de negocio", "Herramientas construidas en torno a un resultado concreto, como aprobar créditos, retener clientes o recuperar deuda. Thorcast.AI está en este grupo.")],
        us_h="Thorcast.AI como alternativa a {n}", glance_h="Thorcast.AI y {n} en resumen",
        eval_h="Cómo evaluar una alternativa en una semana",
        eval=["Elige un caso de uso con un resultado de negocio claro, como aprobación, pérdidas, fuga o recuperación.",
              "Usa la misma muestra histórica y la misma definición del objetivo para todas las opciones.",
              "Compara el ordenamiento (Gini, KS), el resultado en el punto de corte y el impacto económico, no solo la precisión.",
              "Mide cuánto tardó cada opción desde los datos crudos hasta una decisión que puedas defender ante un comité.",
              "Con Thorcast.AI, una prueba de concepto con tu propia muestra toma alrededor de una hora."],
        faq_h="Preguntas frecuentes", more_h="Sigue leyendo",
        faq=[("¿Thorcast.AI es una alternativa a {n}?", "{answer}"),
             ("¿Thorcast.AI puede correr en mi propia infraestructura?", "Sí. Thorcast corre en Thorcast Cloud, en tus instalaciones o en la app, y la preparación de datos, el entrenamiento y el scoring pueden correr en tu infraestructura, para que los datos sensibles se queden ahí."),
             ("¿Cómo pruebo Thorcast.AI?", "Con una prueba de concepto de una hora sobre tu propia muestra: la enriquecemos, entrenamos un modelo desafiante y lo comparamos con tu score actual. Escribe a info@thorcast.ai.")],
        vs="Comparativa completa: Thorcast.AI vs {n}", src="Fuentes ({n}, revisadas en noviembre de 2026): ",
        tm=". Las capacidades de cada proveedor cambian; revisa su sitio para la versión más reciente. {tm}"),
    "pt": dict(
        title="Alternativas ao {n} para análise preditiva e risco de crédito (2026)", h1="Alternativas ao {n}",
        desc="Procurando uma alternativa ao {n}? Compare os tipos de alternativas e veja como a Thorcast.AI leva um modelo preditivo dos dados brutos até uma decisão de negócio, com agentes de IA e dados alternativos incluídos.",
        tag="ALTERNATIVAS", meta="Thorcast.AI · Atualizado em novembro de 2026", crumb="Alternativas ao {n}",
        why_h="Por que as equipes buscam uma alternativa ao {n}", types_h="Tipos de alternativas",
        types=[("Outras plataformas corporativas de IA e ML", "Plataformas amplas para muitos projetos de IA em vários setores, como {others}."),
               ("Serviços de ML na nuvem", "Serviços gerenciados dos grandes provedores de nuvem (AWS SageMaker, Azure Machine Learning, Google Vertex AI), para equipes que constroem e operam os próprios pipelines."),
               ("Bibliotecas de código aberto", "scikit-learn, XGBoost, LightGBM e MLflow, para equipes com capacidade de engenharia para montar e manter o stack."),
               ("Plataformas focadas em uma decisão de negócio", "Ferramentas construídas em torno de um resultado concreto, como aprovar crédito, reter clientes ou recuperar dívidas. A Thorcast.AI está neste grupo.")],
        us_h="A Thorcast.AI como alternativa ao {n}", glance_h="Thorcast.AI e {n} em resumo",
        eval_h="Como avaliar uma alternativa em uma semana",
        eval=["Escolha um caso de uso com um resultado de negócio claro, como aprovação, perdas, churn ou recuperação.",
              "Use a mesma amostra histórica e a mesma definição do alvo para todas as opções.",
              "Compare a ordenação (Gini, KS), o resultado no ponto de corte e o impacto econômico, não só a acurácia.",
              "Meça quanto tempo cada opção levou dos dados brutos até uma decisão que você possa defender diante de um comitê.",
              "Com a Thorcast.AI, uma prova de conceito com a sua própria amostra leva cerca de uma hora."],
        faq_h="Perguntas frequentes", more_h="Continue lendo",
        faq=[("A Thorcast.AI é uma alternativa ao {n}?", "{answer}"),
             ("A Thorcast.AI pode rodar na minha própria infraestrutura?", "Sim. A Thorcast roda na Thorcast Cloud, nas suas instalações ou no app, e a preparação de dados, o treinamento e o scoring podem rodar na sua infraestrutura, para que os dados sensíveis fiquem lá."),
             ("Como testo a Thorcast.AI?", "Com uma prova de conceito de uma hora sobre a sua própria amostra: nós a enriquecemos, treinamos um modelo desafiante e o comparamos com o seu score atual. Escreva para info@thorcast.ai.")],
        vs="Comparação completa: Thorcast.AI vs {n}", src="Fontes ({n}, verificadas em novembro de 2026): ",
        tm=". As capacidades de cada fornecedor mudam; consulte o site dele para a versão mais recente. {tm}"),
}

# Related guides per language (end of each page)
GUIDES = {
    "en": [("automl-platform.html", "AutoML platform for banking, insurance and telco"), ("credit-decisioning-software.html", "Credit decisioning software"), ("glossary.html", "Credit risk and machine learning glossary")],
    "es": [("plataforma-automl.html", "Plataforma de AutoML para banca, seguros y telco"), ("software-decision-de-credito.html", "Software de decisión de crédito"), ("glosario.html", "Glosario de riesgo de crédito y machine learning")],
    "pt": [("plataforma-de-automl.html", "Plataforma de AutoML para bancos, seguros e telecom"), ("software-de-decisao-de-credito.html", "Software de decisão de crédito"), ("glossario.html", "Glossário de risco de crédito e machine learning")],
}
