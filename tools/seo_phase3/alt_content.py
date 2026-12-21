"""SEO phase 3 (2026-12-14): richer "Alternatives to <rival>" pages + FICO Platform / Provenir alternatives.
Used by tools/build_compare_faq.py (search "_A3"). Vendor facts ONLY from compare_content(_more).COMPARE
(`them` / `choose_them`, vendor sites checked November 2026). Thorcast facts = what thorcast.ai publishes.
Neutral, positive framing; no prices, no client names. No PAGES attribute on purpose
(the phase-3 standalone-page loop skips modules without PAGES)."""

LANGS = ["en", "es", "pt"]

ORDER = ["Thorcast.AI", "DataRobot", "Dataiku", "H2O.ai", "SAS Viya", "FICO Platform", "Provenir", "dotData", "Open-source Python / R"]

NEW_FILES = {
    "FICO Platform": {"en": "fico-alternatives.html", "es": "alternativas-a-fico.html", "pt": "alternativas-ao-fico.html"},
    "Provenir": {"en": "provenir-alternatives.html", "es": "alternativas-a-provenir.html", "pt": "alternativas-ao-provenir.html"},
}

NEW_RIVAL = {
    "FICO Platform": {
        "en": dict(why="Teams that use or evaluate FICO Platform often look for a faster way to build and challenge the predictive models behind their decisions, with automated modeling, alternative data built in and plain-language explanations, alongside or before a full decisioning suite.",
                   answer="Thorcast.AI builds the predictive model and connects it to the business decision: NORA prepares the data, MJÖ builds, compares and explains the models, 261 alternative data signals are built in, and decision layers and Champion–Challenger show approval, risk and economic impact for every cutoff."),
        "es": dict(why="Los equipos que usan o evalúan FICO Platform a menudo buscan una forma más rápida de construir y desafiar los modelos predictivos detrás de sus decisiones, con modelado automatizado, datos alternativos incluidos y explicaciones en lenguaje claro, junto a una suite de decisiones completa o antes de ella.",
                   answer="Thorcast.AI construye el modelo predictivo y lo conecta con la decisión de negocio: NORA prepara los datos, MJÖ construye, compara y explica los modelos, 261 señales de datos alternativos vienen incluidas, y las capas de decisión y Champion–Challenger muestran aprobación, riesgo e impacto económico para cada punto de corte."),
        "pt": dict(why="As equipes que usam ou avaliam a FICO Platform muitas vezes buscam uma forma mais rápida de construir e desafiar os modelos preditivos por trás das suas decisões, com modelagem automatizada, dados alternativos incluídos e explicações em linguagem clara, ao lado de uma suíte de decisão completa ou antes dela.",
                   answer="A Thorcast.AI constrói o modelo preditivo e o conecta à decisão de negócio: a NORA prepara os dados, o MJÖ constrói, compara e explica os modelos, 261 sinais de dados alternativos já vêm incluídos, e as camadas de decisão e o Champion–Challenger mostram aprovação, risco e impacto econômico para cada ponto de corte."),
    },
    "Provenir": {
        "en": dict(why="Teams that use or evaluate Provenir often want to build and challenge their own credit models in-house, with automated modeling, alternative data and plain-language explanations in the same place, before or alongside a real-time decisioning engine.",
                   answer="With Thorcast.AI, your team builds the model itself: NORA prepares the data, MJÖ builds, compares and explains the models and generates audit-ready reports, 261 alternative data signals are built in, and decision layers show approval, risk and economic impact for every cutoff."),
        "es": dict(why="Los equipos que usan o evalúan Provenir a menudo quieren construir y desafiar sus propios modelos de crédito internamente, con modelado automatizado, datos alternativos y explicaciones en lenguaje claro en un mismo lugar, antes de un motor de decisiones en tiempo real o junto a él.",
                   answer="Con Thorcast.AI, tu equipo construye el modelo por sí mismo: NORA prepara los datos, MJÖ construye, compara y explica los modelos y genera reportes listos para auditoría, 261 señales de datos alternativos vienen incluidas y las capas de decisión muestran aprobación, riesgo e impacto económico para cada punto de corte."),
        "pt": dict(why="As equipes que usam ou avaliam a Provenir muitas vezes querem construir e desafiar os próprios modelos de crédito internamente, com modelagem automatizada, dados alternativos e explicações em linguagem clara em um só lugar, antes de um motor de decisão em tempo real ou ao lado dele.",
                   answer="Com a Thorcast.AI, a sua equipe constrói o modelo por conta própria: a NORA prepara os dados, o MJÖ constrói, compara e explica os modelos e gera relatórios prontos para auditoria, 261 sinais de dados alternativos já vêm incluídos e as camadas de decisão mostram aprovação, risco e impacto econômico para cada ponto de corte."),
    },
}

# ---------- One profile per option (rendered on every page except the rival's own)
PROFILES = {
    "Thorcast.AI": {
        "en": dict(what="Predictive analytics platform for banks, insurers, telcos and retailers, where AI agents take a model from raw data to a business decision.",
                   best_for="Risk, retention and collections teams that need credit risk, churn, fraud or collections models with alternative data and the economic impact of each cutoff.",
                   strengths="NORA prepares the data and MJÖ builds, compares and explains the models; 261 alternative data signals are built in; decision layers and Champion–Challenger show the economic impact; it can run on your own infrastructure.",
                   consider="It focuses on banking, insurance, telco and retail use cases rather than general-purpose ML or generative AI projects. Getting started is through a proof of concept on your own sample, which takes about an hour."),
        "es": dict(what="Plataforma de analítica predictiva para bancos, aseguradoras, telcos y retail, donde agentes de IA llevan un modelo desde los datos crudos hasta una decisión de negocio.",
                   best_for="Equipos de riesgo, retención y cobranza que necesitan modelos de riesgo de crédito, fuga, fraude o cobranza con datos alternativos y el impacto económico de cada punto de corte.",
                   strengths="NORA prepara los datos y MJÖ construye, compara y explica los modelos; 261 señales de datos alternativos vienen incluidas; las capas de decisión y Champion–Challenger muestran el impacto económico; puede correr en tu propia infraestructura.",
                   consider="Se enfoca en casos de uso de banca, seguros, telco y retail, más que en machine learning de propósito general o proyectos de IA generativa. Se empieza con una prueba de concepto sobre tu propia muestra, que toma alrededor de una hora."),
        "pt": dict(what="Plataforma de análise preditiva para bancos, seguradoras, telcos e varejo, onde agentes de IA levam um modelo dos dados brutos até uma decisão de negócio.",
                   best_for="Equipes de risco, retenção e cobrança que precisam de modelos de risco de crédito, churn, fraude ou cobrança com dados alternativos e o impacto econômico de cada ponto de corte.",
                   strengths="A NORA prepara os dados e o MJÖ constrói, compara e explica os modelos; 261 sinais de dados alternativos já vêm incluídos; as camadas de decisão e o Champion–Challenger mostram o impacto econômico; pode rodar na sua própria infraestrutura.",
                   consider="O foco são casos de uso de bancos, seguros, telecom e varejo, e não machine learning de uso geral ou projetos de IA generativa. O começo é uma prova de conceito com a sua própria amostra, que leva cerca de uma hora."),
    },
    "DataRobot": {
        "en": dict(what="Enterprise platform to build, operate and govern AI agents and predictive models across industries.",
                   best_for="Large enterprises with data science teams that want one platform for many AI and agent projects.",
                   strengths="Mature AutoML with leaderboards and many algorithm families, an agent builder, SHAP and XEMP explanations, and SaaS, VPC, on-premise or air-gapped deployment.",
                   consider="It is designed mainly for experienced data science teams with existing data pipelines; we found no native third-party data enrichment in its documentation."),
        "es": dict(what="Plataforma empresarial para construir, operar y gobernar agentes de IA y modelos predictivos en distintas industrias.",
                   best_for="Grandes empresas con equipos de data science que quieren una sola plataforma para muchos proyectos de IA y de agentes.",
                   strengths="AutoML maduro con leaderboards y muchas familias de algoritmos, un constructor de agentes, explicaciones SHAP y XEMP, y despliegue SaaS, en VPC, en tus instalaciones o sin conexión a internet.",
                   consider="Está pensada sobre todo para equipos de data science con experiencia y pipelines de datos existentes; no encontramos enriquecimiento nativo con datos de terceros en su documentación."),
        "pt": dict(what="Plataforma corporativa para construir, operar e governar agentes de IA e modelos preditivos em vários setores.",
                   best_for="Grandes empresas com equipes de ciência de dados que querem uma só plataforma para muitos projetos de IA e de agentes.",
                   strengths="AutoML maduro com leaderboards e muitas famílias de algoritmos, um construtor de agentes, explicações SHAP e XEMP, e implantação SaaS, em VPC, nas suas instalações ou sem conexão à internet.",
                   consider="Foi pensada principalmente para equipes de ciência de dados experientes e com pipelines de dados já existentes; não encontramos enriquecimento nativo com dados de terceiros na documentação."),
    },
    "Dataiku": {
        "en": dict(what="Enterprise platform for data, machine learning, generative AI and agents, with orchestration and governance across teams.",
                   best_for="Large enterprises where business experts, data teams and IT work together on many AI use cases.",
                   strengths="Visual recipes or Python, R and SQL, AutoML and visual ML, an LLM Mesh across model providers, governance workflows, and a free self-installed edition.",
                   consider="Credit scoring comes as a packaged solution that requires a plugin; we found no reject inference, cutoff strategy or built-in third-party data in its documentation."),
        "es": dict(what="Plataforma empresarial para datos, machine learning, IA generativa y agentes, con orquestación y gobierno entre equipos.",
                   best_for="Grandes empresas donde expertos de negocio, equipos de datos y TI trabajan juntos en muchos casos de uso de IA.",
                   strengths="Recetas visuales o Python, R y SQL, AutoML y ML visual, un LLM Mesh entre proveedores de modelos, flujos de gobierno y una edición gratuita autoinstalable.",
                   consider="El scoring crediticio viene como una solución empaquetada que requiere un plugin; no encontramos inferencia de rechazados, estrategia de punto de corte ni datos de terceros incluidos en su documentación."),
        "pt": dict(what="Plataforma corporativa para dados, machine learning, IA generativa e agentes, com orquestração e governança entre equipes.",
                   best_for="Grandes empresas onde especialistas de negócio, equipes de dados e TI trabalham juntos em muitos casos de uso de IA.",
                   strengths="Receitas visuais ou Python, R e SQL, AutoML e ML visual, um LLM Mesh entre provedores de modelos, fluxos de governança e uma edição gratuita autoinstalável.",
                   consider="O credit scoring vem como uma solução empacotada que exige um plugin; não encontramos inferência de rejeitados, estratégia de ponto de corte nem dados de terceiros incluídos na documentação."),
    },
    "H2O.ai": {
        "en": dict(what="AI platform (H2O AI Cloud) with Driverless AI for AutoML, generative AI tooling and the open-source H2O-3.",
                   best_for="Data science teams that want a powerful AutoML engine and open-source options, often with sovereign or air-gapped requirements.",
                   strengths="Driverless AI with automatic feature engineering, free and open-source H2O-3, reason codes on every prediction, AutoDoc for model risk review, and cloud, hybrid or air-gapped deployment.",
                   consider="Data preparation beyond feature engineering is done by your team, and its credit page asks you to bring your own bureau and alternative data."),
        "es": dict(what="Plataforma de IA (H2O AI Cloud) con Driverless AI para AutoML, herramientas de IA generativa y H2O-3 de código abierto.",
                   best_for="Equipos de data science que quieren un motor de AutoML potente y opciones de código abierto, a menudo con requisitos soberanos o sin conexión a internet.",
                   strengths="Driverless AI con ingeniería de variables automática, H2O-3 gratuito y de código abierto, reason codes en cada predicción, AutoDoc para la revisión de riesgo de modelos y despliegue en la nube, híbrido o sin conexión.",
                   consider="La preparación de datos más allá de la ingeniería de variables la hace tu equipo, y su página de crédito pide que traigas tus propios datos de buró y alternativos."),
        "pt": dict(what="Plataforma de IA (H2O AI Cloud) com Driverless AI para AutoML, ferramentas de IA generativa e o H2O-3 de código aberto.",
                   best_for="Equipes de ciência de dados que querem um motor de AutoML potente e opções de código aberto, muitas vezes com requisitos soberanos ou sem conexão à internet.",
                   strengths="Driverless AI com engenharia de variáveis automática, H2O-3 gratuito e de código aberto, reason codes em cada predição, AutoDoc para a revisão de risco de modelos e implantação na nuvem, híbrida ou sem conexão.",
                   consider="A preparação de dados além da engenharia de variáveis fica com a sua equipe, e a página de crédito pede que você traga os seus próprios dados de bureau e alternativos."),
    },
    "SAS Viya": {
        "en": dict(what="Unified data and AI platform; its Risk Modeling offering covers credit risk model development and governance.",
                   best_for="Banks with established SAS teams and processes that want maximum control over traditional scorecards.",
                   strengths="The full traditional scorecard toolkit (interactive grouping, weight of evidence, reject inference, automated documentation), Model Studio autotuning, and cloud, hybrid, on-premise or air-gapped installs.",
                   consider="It is a broad programming and data management environment run by your team; we found no native third-party data enrichment on the Viya page."),
        "es": dict(what="Plataforma unificada de datos e IA; su oferta Risk Modeling cubre el desarrollo y el gobierno de modelos de riesgo de crédito.",
                   best_for="Bancos con equipos y procesos SAS consolidados que quieren el máximo control sobre los scorecards tradicionales.",
                   strengths="El kit completo de scorecard tradicional (agrupación interactiva, weight of evidence, inferencia de rechazados, documentación automatizada), autotuning en Model Studio e instalación en la nube, híbrida, en tus instalaciones o sin conexión a internet.",
                   consider="Es un entorno amplio de programación y gestión de datos que opera tu equipo; no encontramos enriquecimiento nativo con datos de terceros en la página de Viya."),
        "pt": dict(what="Plataforma unificada de dados e IA; a oferta Risk Modeling cobre o desenvolvimento e a governança de modelos de risco de crédito.",
                   best_for="Bancos com equipes e processos SAS consolidados que querem o máximo controle sobre os scorecards tradicionais.",
                   strengths="O kit completo de scorecard tradicional (agrupamento interativo, weight of evidence, inferência de rejeitados, documentação automatizada), autotuning no Model Studio e instalação na nuvem, híbrida, nas suas instalações ou sem conexão à internet.",
                   consider="É um ambiente amplo de programação e gestão de dados operado pela sua equipe; não encontramos enriquecimento nativo com dados de terceiros na página do Viya."),
    },
    "FICO Platform": {
        "en": dict(what="Enterprise decisioning platform that brings together data, AI models, decision logic, simulation and optimization with built-in governance.",
                   best_for="Regulated enterprises, mainly large banks, that need business users to author decision logic and run strategies at very large scale.",
                   strengths="Decision tables, trees, rulesets and scorecards, champion/challenger, digital-twin simulation and mathematical optimization, plus segmented scorecards, binning and reject inference.",
                   consider="We found no AutoML and no third-party data built into the platform (it connects to external providers, and the FICO Score is a separate product); access is by contact with FICO."),
        "es": dict(what="Plataforma empresarial de decisiones que reúne datos, modelos de IA, lógica de decisión, simulación y optimización con gobierno incluido.",
                   best_for="Empresas reguladas, sobre todo grandes bancos, que necesitan que los usuarios de negocio definan la lógica de decisión y ejecuten estrategias a muy gran escala.",
                   strengths="Tablas, árboles, reglas y scorecards de decisión, Campeón–Desafiante, simulación con gemelo digital y optimización matemática, además de scorecards segmentados, binning e inferencia de rechazados.",
                   consider="No encontramos AutoML ni datos de terceros incluidos en la plataforma (se conecta a proveedores externos y el FICO Score es un producto aparte); el acceso es contactando a FICO."),
        "pt": dict(what="Plataforma corporativa de decisões que reúne dados, modelos de IA, lógica de decisão, simulação e otimização com governança incluída.",
                   best_for="Empresas reguladas, principalmente grandes bancos, que precisam que os usuários de negócio definam a lógica de decisão e executem estratégias em escala muito grande.",
                   strengths="Tabelas, árvores, regras e scorecards de decisão, Campeão–Desafiante, simulação com gêmeo digital e otimização matemática, além de scorecards segmentados, binning e inferência de rejeitados.",
                   consider="Não encontramos AutoML nem dados de terceiros incluídos na plataforma (ela se conecta a provedores externos e o FICO Score é um produto à parte); o acesso é por contato com a FICO."),
    },
    "Provenir": {
        "en": dict(what="Decision intelligence platform for financial services that combines data, AI models and decisioning in one governed environment.",
                   best_for="Banks, fintechs and other lenders that need a real-time decisioning engine across origination, fraud and collections.",
                   strengths="Low-code decision flows with testing, simulation and champion/challenger, and a Data Marketplace with 120+ partners for credit, identity, fraud, alternative and bureau data.",
                   consider="We found no AutoML or dedicated scorecard-building tool; models are built with Provenir's data science team or imported from SAS, R or Excel."),
        "es": dict(what="Plataforma de inteligencia de decisiones para servicios financieros que combina datos, modelos de IA y decisiones en un entorno gobernado.",
                   best_for="Bancos, fintechs y otros prestamistas que necesitan un motor de decisiones en tiempo real para originación, fraude y cobranza.",
                   strengths="Flujos de decisión low-code con pruebas, simulación y Campeón–Desafiante, y un Data Marketplace con más de 120 socios para datos de crédito, identidad, fraude, alternativos y de buró.",
                   consider="No encontramos AutoML ni una herramienta dedicada para construir scorecards; los modelos se construyen con el equipo de data science de Provenir o se importan desde SAS, R o Excel."),
        "pt": dict(what="Plataforma de inteligência de decisões para serviços financeiros que combina dados, modelos de IA e decisões em um ambiente governado.",
                   best_for="Bancos, fintechs e outros credores que precisam de um motor de decisão em tempo real para originação, fraude e cobrança.",
                   strengths="Fluxos de decisão low-code com testes, simulação e Campeão–Desafiante, e um Data Marketplace com mais de 120 parceiros para dados de crédito, identidade, fraude, alternativos e de bureau.",
                   consider="Não encontramos AutoML nem uma ferramenta dedicada para construir scorecards; os modelos são construídos com a equipe de ciência de dados da Provenir ou importados do SAS, R ou Excel."),
    },
    "dotData": {
        "en": dict(what="Automated feature engineering and insight discovery, plus no-code AutoML (dotData Enterprise), MLOps (dotData Ops) and real-time scoring (dotData Stream).",
                   best_for="Data science and BI teams that want to mine many internal tables for new features and segments across industries.",
                   strengths="Automatic feature discovery across many tables, a Python interface for data scientists, natural-language explanations of each feature, and SaaS or private-cloud deployment.",
                   consider="Signals come from your own data, and we found no built-in third-party data, reject inference or credit cutoff strategy in its documentation."),
        "es": dict(what="Ingeniería de variables automatizada y descubrimiento de insights, más AutoML sin código (dotData Enterprise), MLOps (dotData Ops) y scoring en tiempo real (dotData Stream).",
                   best_for="Equipos de data science y BI que quieren explorar muchas tablas internas en busca de nuevas variables y segmentos, en cualquier industria.",
                   strengths="Descubrimiento automático de variables en muchas tablas, una interfaz en Python para data scientists, explicaciones en lenguaje natural de cada variable y despliegue SaaS o en nube privada.",
                   consider="Las señales salen de tus propios datos, y no encontramos datos de terceros incluidos, inferencia de rechazados ni estrategia de punto de corte de crédito en su documentación."),
        "pt": dict(what="Engenharia de variáveis automatizada e descoberta de insights, além de AutoML sem código (dotData Enterprise), MLOps (dotData Ops) e scoring em tempo real (dotData Stream).",
                   best_for="Equipes de ciência de dados e BI que querem explorar muitas tabelas internas em busca de novas variáveis e segmentos, em qualquer setor.",
                   strengths="Descoberta automática de variáveis em muitas tabelas, uma interface em Python para cientistas de dados, explicações em linguagem natural de cada variável e implantação SaaS ou em nuvem privada.",
                   consider="Os sinais vêm dos seus próprios dados, e não encontramos dados de terceiros incluídos, inferência de rejeitados nem estratégia de ponto de corte de crédito na documentação."),
    },
    "Open-source Python / R": {
        "en": dict(what="Free libraries such as scikit-learn, XGBoost, LightGBM and OptBinning, used from Python or R.",
                   best_for="Teams with experienced data scientists and engineers who want full control over every step.",
                   strengths="No license cost, a large community, a wide choice of algorithms and full visibility of the code.",
                   consider="Your team builds and maintains everything: data preparation, third-party data, documentation, deployment and monitoring."),
        "es": dict(what="Librerías gratuitas como scikit-learn, XGBoost, LightGBM y OptBinning, usadas desde Python o R.",
                   best_for="Equipos con data scientists e ingenieros con experiencia que quieren control total sobre cada paso.",
                   strengths="Sin costo de licencia, una comunidad grande, una amplia variedad de algoritmos y visibilidad completa del código.",
                   consider="Tu equipo construye y mantiene todo: preparación de datos, datos de terceros, documentación, despliegue y monitoreo."),
        "pt": dict(what="Bibliotecas gratuitas como scikit-learn, XGBoost, LightGBM e OptBinning, usadas a partir de Python ou R.",
                   best_for="Equipes com cientistas de dados e engenheiros experientes que querem controle total sobre cada etapa.",
                   strengths="Sem custo de licença, uma comunidade grande, uma ampla variedade de algoritmos e visibilidade completa do código.",
                   consider="A sua equipe constrói e mantém tudo: preparação de dados, dados de terceiros, documentação, implantação e monitoramento."),
    },
}

# ---------- Comparison table (one row per option)
TABLE_COLS = {
    "en": ["Type", "Deployment", "AutoML", "Credit-scorecard tooling", "Built-in third-party data", "Explainability"],
    "es": ["Tipo", "Despliegue", "AutoML", "Herramientas de scorecard de crédito", "Datos de terceros incluidos", "Explicabilidad"],
    "pt": ["Tipo", "Implantação", "AutoML", "Ferramentas de scorecard de crédito", "Dados de terceiros incluídos", "Explicabilidade"],
}

TABLE = {
    "Thorcast.AI": {
        "en": ["Predictive analytics platform with AI agents", "Thorcast Cloud, on premises or app", "Yes, MJÖ builds and compares models", "Gini, KS, cutoffs, Champion–Challenger", "Yes, 261 signals from 3,000+ data points", "Plain-language explanations, audit-ready reports"],
        "es": ["Analítica predictiva con agentes de IA", "Thorcast Cloud, tus instalaciones o app", "Sí, MJÖ construye y compara modelos", "Gini, KS, puntos de corte, Champion–Challenger", "Sí, 261 señales de 3.000+ datos", "Explicaciones en lenguaje claro, reportes para auditoría"],
        "pt": ["Análise preditiva com agentes de IA", "Thorcast Cloud, suas instalações ou app", "Sim, o MJÖ constrói e compara modelos", "Gini, KS, pontos de corte, Champion–Challenger", "Sim, 261 sinais de 3.000+ dados", "Explicações em linguagem clara, relatórios para auditoria"],
    },
    "DataRobot": {
        "en": ["Enterprise AI and agent platform", "SaaS, VPC, on-premise or air-gapped", "Yes, mature AutoML with leaderboards", "Monotonic constraints on some models", "Not found; you bring your own data", "SHAP, XEMP, SR 11-7 documentation templates"],
        "es": ["Plataforma empresarial de IA y agentes", "SaaS, VPC, local o sin conexión", "Sí, AutoML maduro con leaderboards", "Restricciones monotónicas en algunos modelos", "No encontrado; traes tus propios datos", "SHAP, XEMP, plantillas de documentación SR 11-7"],
        "pt": ["Plataforma corporativa de IA e agentes", "SaaS, VPC, local ou sem conexão", "Sim, AutoML maduro com leaderboards", "Restrições monotônicas em alguns modelos", "Não encontrado; você traz seus dados", "SHAP, XEMP, modelos de documentação SR 11-7"],
    },
    "Dataiku": {
        "en": ["Enterprise data, ML and AI platform", "SaaS, your cloud, on-premise or air-gapped", "Yes, AutoML and visual ML", "Credit Scoring Solution (plugin): WoE, scorecard", "Not found; many connectors, geocoding", "Shapley, ICE, what-if, Model Document Generator"],
        "es": ["Plataforma empresarial de datos, ML e IA", "SaaS, tu nube, local o sin conexión", "Sí, AutoML y ML visual", "Credit Scoring Solution (plugin): WoE, scorecard", "No encontrado; muchos conectores, geocodificación", "Shapley, ICE, what-if, Model Document Generator"],
        "pt": ["Plataforma corporativa de dados, ML e IA", "SaaS, sua nuvem, local ou sem conexão", "Sim, AutoML e ML visual", "Credit Scoring Solution (plugin): WoE, scorecard", "Não encontrado; muitos conectores, geocodificação", "Shapley, ICE, what-if, Model Document Generator"],
    },
    "H2O.ai": {
        "en": ["AI platform with AutoML and open source", "Managed cloud, hybrid, on-premise, air-gapped", "Yes, Driverless AI and H2O AutoML", "Not covered in our review", "Not found; bring your own bureau data", "Reason codes, Shapley, K-LIME, AutoDoc"],
        "es": ["Plataforma de IA con AutoML y código abierto", "Nube administrada, híbrido, local, sin conexión", "Sí, Driverless AI y H2O AutoML", "No cubierto en nuestra revisión", "No encontrado; traes tus datos de buró", "Reason codes, Shapley, K-LIME, AutoDoc"],
        "pt": ["Plataforma de IA com AutoML e código aberto", "Nuvem gerenciada, híbrida, local, sem conexão", "Sim, Driverless AI e H2O AutoML", "Não coberto na nossa revisão", "Não encontrado; você traz dados de bureau", "Reason codes, Shapley, K-LIME, AutoDoc"],
    },
    "SAS Viya": {
        "en": ["Unified data and AI platform", "Cloud, hybrid, on-premise or air-gapped", "Model Studio pipelines and autotuning", "Grouping, WoE, reject inference, documentation", "Not found on the Viya page", "PD, ICE, LIME, Shapley; model repository"],
        "es": ["Plataforma unificada de datos e IA", "Nube, híbrido, local o sin conexión", "Pipelines y autotuning en Model Studio", "Agrupación, WoE, inferencia de rechazados, documentación", "No encontrado en la página de Viya", "PD, ICE, LIME, Shapley; repositorio de modelos"],
        "pt": ["Plataforma unificada de dados e IA", "Nuvem, híbrida, local ou sem conexão", "Pipelines e autotuning no Model Studio", "Agrupamento, WoE, inferência de rejeitados, documentação", "Não encontrado na página do Viya", "PD, ICE, LIME, Shapley; repositório de modelos"],
    },
    "FICO Platform": {
        "en": ["Enterprise decisioning platform", "Cloud and on-premises", "Not found in its documentation", "Segmented scorecards, binning, reject inference", "Connects to providers; none built in found", "Decision-level explainability, interpretable ML"],
        "es": ["Plataforma empresarial de decisiones", "Nube y local", "No encontrado en su documentación", "Scorecards segmentados, binning, inferencia de rechazados", "Se conecta a proveedores; no encontramos incluidos", "Explicabilidad por decisión, ML interpretable"],
        "pt": ["Plataforma corporativa de decisões", "Nuvem e local", "Não encontrado na documentação", "Scorecards segmentados, binning, inferência de rejeitados", "Conecta-se a provedores; não encontramos incluídos", "Explicabilidade por decisão, ML interpretável"],
    },
    "Provenir": {
        "en": ["Decision intelligence platform for financial services", "Cloud PaaS with AWS, Azure, Google Cloud", "Not found in its documentation", "No scorecard-building tool found", "Data Marketplace, 120+ partners", "Model explainability, plain-language decision explanations"],
        "es": ["Inteligencia de decisiones para servicios financieros", "PaaS en la nube: AWS, Azure, Google Cloud", "No encontrado en su documentación", "No encontramos herramienta para construir scorecards", "Data Marketplace, más de 120 socios", "Explicabilidad de modelos, decisiones explicadas en lenguaje claro"],
        "pt": ["Inteligência de decisões para serviços financeiros", "PaaS na nuvem com AWS, Azure, Google Cloud", "Não encontrado na documentação", "Não encontramos ferramenta para construir scorecards", "Data Marketplace, mais de 120 parceiros", "Explicabilidade de modelos, decisões explicadas em linguagem clara"],
    },
    "dotData": {
        "en": ["Feature discovery and no-code AutoML", "SaaS, your AWS or Azure, laptop", "Yes, no-code AutoML", "Default-risk use cases; no reject inference found", "Not found; signals from your own data", "Natural-language feature explanations"],
        "es": ["Descubrimiento de variables y AutoML sin código", "SaaS, tu AWS o Azure, laptop", "Sí, AutoML sin código", "Riesgo de impago; inferencia de rechazados no encontrada", "No encontrado; señales de tus propios datos", "Explicaciones de variables en lenguaje natural"],
        "pt": ["Descoberta de variáveis e AutoML sem código", "SaaS, sua AWS ou Azure, notebook", "Sim, AutoML sem código", "Risco de default; inferência de rejeitados não encontrada", "Não encontrado; sinais dos seus próprios dados", "Explicações de variáveis em linguagem natural"],
    },
    "Open-source Python / R": {
        "en": ["Free open-source libraries", "Wherever your team runs it", "Available through libraries; you set it up", "Libraries such as OptBinning; you build the rest", "None; you source and integrate data", "Libraries such as SHAP; you document it"],
        "es": ["Librerías gratuitas de código abierto", "Donde tu equipo lo ejecute", "Disponible con librerías; tú lo configuras", "Librerías como OptBinning; tú construyes el resto", "Ninguno; tú consigues e integras los datos", "Librerías como SHAP; tú lo documentas"],
        "pt": ["Bibliotecas gratuitas de código aberto", "Onde a sua equipe executar", "Disponível com bibliotecas; você configura", "Bibliotecas como OptBinning; você constrói o resto", "Nenhum; você obtém e integra os dados", "Bibliotecas como SHAP; você documenta"],
    },
}

# ---------- Answer-first "best alternative by need" (never the rival itself)
_TC = "Thorcast.AI"

TOP = {
    "DataRobot": {
        "en": [("Credit risk with built-in alternative data", _TC), ("One governed platform for data, ML and agents across many teams", "Dataiku"),
               ("Full control with your own data scientists", "Open-source Python / R or H2O-3"), ("Real-time credit decision flows", "Provenir or FICO Platform")],
        "es": [("Riesgo de crédito con datos alternativos incluidos", _TC), ("Una plataforma gobernada de datos, ML y agentes para muchos equipos", "Dataiku"),
               ("Control total con tus propios data scientists", "Python / R de código abierto o H2O-3"), ("Flujos de decisión de crédito en tiempo real", "Provenir o FICO Platform")],
        "pt": [("Risco de crédito com dados alternativos incluídos", _TC), ("Uma plataforma governada de dados, ML e agentes para muitas equipes", "Dataiku"),
               ("Controle total com os seus próprios cientistas de dados", "Python / R de código aberto ou H2O-3"), ("Fluxos de decisão de crédito em tempo real", "Provenir ou FICO Platform")],
    },
    "Dataiku": {
        "en": [("Credit risk with built-in alternative data", _TC), ("Enterprise AutoML and agent building from one vendor", "DataRobot"),
               ("Full control with your own data scientists", "Open-source Python / R or H2O-3"), ("Automated feature discovery across many internal tables", "dotData")],
        "es": [("Riesgo de crédito con datos alternativos incluidos", _TC), ("AutoML empresarial y construcción de agentes con un solo proveedor", "DataRobot"),
               ("Control total con tus propios data scientists", "Python / R de código abierto o H2O-3"), ("Descubrimiento automático de variables en muchas tablas internas", "dotData")],
        "pt": [("Risco de crédito com dados alternativos incluídos", _TC), ("AutoML corporativo e construção de agentes com um só fornecedor", "DataRobot"),
               ("Controle total com os seus próprios cientistas de dados", "Python / R de código aberto ou H2O-3"), ("Descoberta automática de variáveis em muitas tabelas internas", "dotData")],
    },
    "H2O.ai": {
        "en": [("Analysts building and explaining models in plain language, with alternative data", _TC), ("General-purpose ML across many teams", "Dataiku or DataRobot"),
               ("Traditional scorecard toolkit for an established risk team", "SAS Viya"), ("Real-time credit decision flows", "Provenir or FICO Platform")],
        "es": [("Analistas que construyen y explican modelos en lenguaje natural, con datos alternativos", _TC), ("Machine learning de propósito general para muchos equipos", "Dataiku o DataRobot"),
               ("Kit de scorecard tradicional para un equipo de riesgo consolidado", "SAS Viya"), ("Flujos de decisión de crédito en tiempo real", "Provenir o FICO Platform")],
        "pt": [("Analistas que constroem e explicam modelos em linguagem natural, com dados alternativos", _TC), ("Machine learning de uso geral para muitas equipes", "Dataiku ou DataRobot"),
               ("Kit de scorecard tradicional para uma equipe de risco consolidada", "SAS Viya"), ("Fluxos de decisão de crédito em tempo real", "Provenir ou FICO Platform")],
    },
    "SAS Viya": {
        "en": [("Challenger credit models with machine learning and built-in alternative data", _TC), ("Enterprise decisioning with segmented scorecards and reject inference", "FICO Platform"),
               ("General-purpose ML across many teams", "Dataiku or DataRobot"), ("Full control with your own data scientists", "Open-source Python / R")],
        "es": [("Modelos de crédito desafiantes con machine learning y datos alternativos incluidos", _TC), ("Decisiones empresariales con scorecards segmentados e inferencia de rechazados", "FICO Platform"),
               ("Machine learning de propósito general para muchos equipos", "Dataiku o DataRobot"), ("Control total con tus propios data scientists", "Python / R de código abierto")],
        "pt": [("Modelos de crédito desafiantes com machine learning e dados alternativos incluídos", _TC), ("Decisões corporativas com scorecards segmentados e inferência de rejeitados", "FICO Platform"),
               ("Machine learning de uso geral para muitas equipes", "Dataiku ou DataRobot"), ("Controle total com os seus próprios cientistas de dados", "Python / R de código aberto")],
    },
    "FICO Platform": {
        "en": [("Building credit models with AI agents and built-in alternative data", _TC), ("Low-code real-time decision flows with a data marketplace", "Provenir"),
               ("Traditional scorecard toolkit for an established risk team", "SAS Viya"), ("General-purpose ML across many teams", "Dataiku or DataRobot")],
        "es": [("Construir modelos de crédito con agentes de IA y datos alternativos incluidos", _TC), ("Flujos de decisión low-code en tiempo real con un marketplace de datos", "Provenir"),
               ("Kit de scorecard tradicional para un equipo de riesgo consolidado", "SAS Viya"), ("Machine learning de propósito general para muchos equipos", "Dataiku o DataRobot")],
        "pt": [("Construir modelos de crédito com agentes de IA e dados alternativos incluídos", _TC), ("Fluxos de decisão low-code em tempo real com um marketplace de dados", "Provenir"),
               ("Kit de scorecard tradicional para uma equipe de risco consolidada", "SAS Viya"), ("Machine learning de uso geral para muitas equipes", "Dataiku ou DataRobot")],
    },
    "Provenir": {
        "en": [("Building your own credit models with AI agents and built-in alternative data", _TC), ("Enterprise decisioning with optimization and segmented scorecards", "FICO Platform"),
               ("Traditional scorecard toolkit for an established risk team", "SAS Viya"), ("Full control with your own data scientists", "Open-source Python / R")],
        "es": [("Construir tus propios modelos de crédito con agentes de IA y datos alternativos incluidos", _TC), ("Decisiones empresariales con optimización y scorecards segmentados", "FICO Platform"),
               ("Kit de scorecard tradicional para un equipo de riesgo consolidado", "SAS Viya"), ("Control total con tus propios data scientists", "Python / R de código abierto")],
        "pt": [("Construir os seus próprios modelos de crédito com agentes de IA e dados alternativos incluídos", _TC), ("Decisões corporativas com otimização e scorecards segmentados", "FICO Platform"),
               ("Kit de scorecard tradicional para uma equipe de risco consolidada", "SAS Viya"), ("Controle total com os seus próprios cientistas de dados", "Python / R de código aberto")],
    },
}

# ---------- Extra FAQ (appended after UI[lang]["faq"] of alternatives_content: is Thorcast an alternative / own infrastructure / how to try)
_OSS_A = {
    "en": "Open-source libraries such as scikit-learn, XGBoost, LightGBM and OptBinning are free, used from Python or R. Your team then builds and maintains the data preparation, third-party data, documentation, deployment and monitoring.",
    "es": "Las librerías de código abierto como scikit-learn, XGBoost, LightGBM y OptBinning son gratuitas y se usan desde Python o R. Luego tu equipo construye y mantiene la preparación de datos, los datos de terceros, la documentación, el despliegue y el monitoreo.",
    "pt": "Bibliotecas de código aberto como scikit-learn, XGBoost, LightGBM e OptBinning são gratuitas e usadas a partir de Python ou R. Depois a sua equipe constrói e mantém a preparação de dados, os dados de terceiros, a documentação, a implantação e o monitoramento.",
}
_CREDIT_A = {
    "en": "It depends on what you already have. To build and challenge credit models with alternative data built in and the economic impact of each cutoff, Thorcast.AI fits; across 68 models in 12 countries, alternative data raised Gini by a median of 35% in the founding team's experience. For a traditional scorecard toolkit, SAS Viya or FICO Platform; for real-time decision flows, Provenir or FICO Platform.",
    "es": "Depende de lo que ya tengas. Para construir y desafiar modelos de crédito con datos alternativos incluidos y el impacto económico de cada punto de corte, Thorcast.AI encaja; en 68 modelos en 12 países, los datos alternativos subieron el Gini en una mediana de 35% en la experiencia del equipo fundador. Para un kit de scorecard tradicional, SAS Viya o FICO Platform; para flujos de decisión en tiempo real, Provenir o FICO Platform.",
    "pt": "Depende do que você já tem. Para construir e desafiar modelos de crédito com dados alternativos incluídos e o impacto econômico de cada ponto de corte, a Thorcast.AI se encaixa; em 68 modelos em 12 países, os dados alternativos elevaram o Gini em uma mediana de 35% na experiência da equipe fundadora. Para um kit de scorecard tradicional, SAS Viya ou FICO Platform; para fluxos de decisão em tempo real, Provenir ou FICO Platform.",
}
_DVD = {
    "en": ("Dataiku vs DataRobot: what is the difference?",
           "Both are enterprise platforms for many AI use cases. Dataiku centers on one governed platform for data, machine learning, generative AI and agents, where business experts, data teams and IT work together, with visual recipes, an LLM Mesh and a free self-installed edition. DataRobot centers on mature AutoML and on building and governing AI agents, with SaaS, VPC or air-gapped deployment and a 30-day trial. In our review, neither includes built-in third-party data."),
    "es": ("Dataiku vs DataRobot: ¿cuál es la diferencia?",
           "Ambas son plataformas empresariales para muchos casos de uso de IA. Dataiku se centra en una plataforma gobernada para datos, machine learning, IA generativa y agentes, donde expertos de negocio, equipos de datos y TI trabajan juntos, con recetas visuales, un LLM Mesh y una edición gratuita autoinstalable. DataRobot se centra en un AutoML maduro y en construir y gobernar agentes de IA, con despliegue SaaS, en VPC o sin conexión a internet y una prueba de 30 días. En nuestra revisión, ninguna incluye datos de terceros."),
    "pt": ("Dataiku vs DataRobot: qual é a diferença?",
           "As duas são plataformas corporativas para muitos casos de uso de IA. O Dataiku se concentra em uma plataforma governada para dados, machine learning, IA generativa e agentes, onde especialistas de negócio, equipes de dados e TI trabalham juntos, com receitas visuais, um LLM Mesh e uma edição gratuita autoinstalável. O DataRobot se concentra em um AutoML maduro e em construir e governar agentes de IA, com implantação SaaS, em VPC ou sem conexão à internet e um teste de 30 dias. Na nossa revisão, nenhuma das duas inclui dados de terceiros."),
}
_FVP = {
    "en": ("FICO Platform vs Provenir: what is the difference?",
           "Both are decisioning platforms with rules, simulation and champion/challenger. FICO Platform adds mathematical optimization, digital-twin simulation and credit modeling with segmented scorecards, binning and reject inference. Provenir adds a Data Marketplace with 120+ partners and low-code real-time flows across origination, fraud and collections. In our review, neither offers AutoML."),
    "es": ("FICO Platform vs Provenir: ¿cuál es la diferencia?",
           "Ambas son plataformas de decisiones con reglas, simulación y Campeón–Desafiante. FICO Platform suma optimización matemática, simulación con gemelo digital y modelado de crédito con scorecards segmentados, binning e inferencia de rechazados. Provenir suma un Data Marketplace con más de 120 socios y flujos low-code en tiempo real para originación, fraude y cobranza. En nuestra revisión, ninguna ofrece AutoML."),
    "pt": ("FICO Platform vs Provenir: qual é a diferença?",
           "As duas são plataformas de decisão com regras, simulação e Campeão–Desafiante. A FICO Platform soma otimização matemática, simulação com gêmeo digital e modelagem de crédito com scorecards segmentados, binning e inferência de rejeitados. A Provenir soma um Data Marketplace com mais de 120 parceiros e fluxos low-code em tempo real para originação, fraude e cobrança. Na nossa revisão, nenhuma das duas oferece AutoML."),
}


def _q_free(n):
    return {"en": f"Is there a free or open-source {n} alternative?", "es": f"¿Hay una alternativa gratuita o de código abierto a {n}?",
            "pt": f"Existe uma alternativa gratuita ou de código aberto ao {n}?"}


def _q_credit(n):
    return {"en": f"Which {n} alternative is best for credit risk?", "es": f"¿Qué alternativa a {n} es mejor para riesgo de crédito?",
            "pt": f"Qual alternativa ao {n} é melhor para risco de crédito?"}


_EXTRA_FREE = {  # vendor-specific sentence added to the open-source answer (facts from `start`)
    "DataRobot": {"en": " Among commercial options, H2O-3 is free and open source and Dataiku has a free self-installed edition.",
                  "es": " Entre las opciones comerciales, H2O-3 es gratuito y de código abierto, y Dataiku tiene una edición gratuita autoinstalable.",
                  "pt": " Entre as opções comerciais, o H2O-3 é gratuito e de código aberto, e o Dataiku tem uma edição gratuita autoinstalável."},
    "Dataiku": {"en": " H2O-3 is also free and open source. Dataiku itself offers a free self-installed edition and a 14-day cloud trial.",
                "es": " H2O-3 también es gratuito y de código abierto. Dataiku ofrece una edición gratuita autoinstalable y una prueba en la nube de 14 días.",
                "pt": " O H2O-3 também é gratuito e de código aberto. O próprio Dataiku oferece uma edição gratuita autoinstalável e um teste na nuvem de 14 dias."},
    "H2O.ai": {"en": " H2O.ai's own H2O-3 is free and open source, and Dataiku has a free self-installed edition.",
               "es": " El propio H2O-3 de H2O.ai es gratuito y de código abierto, y Dataiku tiene una edición gratuita autoinstalable.",
               "pt": " O próprio H2O-3 da H2O.ai é gratuito e de código aberto, e o Dataiku tem uma edição gratuita autoinstalável."},
    "SAS Viya": {"en": " For credit scorecards, OptBinning covers binning and weight of evidence; reject inference and validation documentation are up to your team.",
                 "es": " Para scorecards de crédito, OptBinning cubre el binning y el weight of evidence; la inferencia de rechazados y la documentación de validación quedan en manos de tu equipo.",
                 "pt": " Para scorecards de crédito, o OptBinning cobre o binning e o weight of evidence; a inferência de rejeitados e a documentação de validação ficam por conta da sua equipe."},
    "FICO Platform": {"en": " Decision rules, simulation and optimization would also have to be built by your team.",
                      "es": " Las reglas de decisión, la simulación y la optimización también tendría que construirlas tu equipo.",
                      "pt": " As regras de decisão, a simulação e a otimização também teriam de ser construídas pela sua equipe."},
    "Provenir": {"en": " Real-time decision flows and integrations with data providers would also have to be built by your team.",
                 "es": " Los flujos de decisión en tiempo real y las integraciones con proveedores de datos también tendría que construirlos tu equipo.",
                 "pt": " Os fluxos de decisão em tempo real e as integrações com provedores de dados também teriam de ser construídos pela sua equipe."},
}

_SPECIFIC = {
    "DataRobot": {
        "en": [("Does DataRobot include alternative data?", "We found no native third-party data enrichment in DataRobot's documentation; you bring your own data, and Feature Discovery joins and aggregates your related datasets. Thorcast.AI includes 261 alternative data signals built from 3,000+ data points."), _DVD["en"]],
        "es": [("¿DataRobot incluye datos alternativos?", "No encontramos enriquecimiento nativo con datos de terceros en la documentación de DataRobot; traes tus propios datos, y Feature Discovery une y agrega tus conjuntos de datos relacionados. Thorcast.AI incluye 261 señales de datos alternativos construidas a partir de 3.000+ datos."), _DVD["es"]],
        "pt": [("O DataRobot inclui dados alternativos?", "Não encontramos enriquecimento nativo com dados de terceiros na documentação do DataRobot; você traz os seus próprios dados, e o Feature Discovery une e agrega os seus conjuntos de dados relacionados. A Thorcast.AI inclui 261 sinais de dados alternativos construídos a partir de 3.000+ dados."), _DVD["pt"]],
    },
    "Dataiku": {
        "en": [_DVD["en"]], "es": [_DVD["es"]], "pt": [_DVD["pt"]],
    },
    "H2O.ai": {
        "en": [("Which H2O.ai alternative suits business analysts?", "Thorcast.AI is built so that analysts and data scientists ask in plain language while the agents do the technical work: NORA prepares the data and MJÖ builds, compares and explains the models. Dataiku also offers visual recipes for business experts working alongside data teams.")],
        "es": [("¿Qué alternativa a H2O.ai sirve para analistas de negocio?", "Thorcast.AI está pensada para que analistas y data scientists pregunten en lenguaje natural mientras los agentes hacen el trabajo técnico: NORA prepara los datos y MJÖ construye, compara y explica los modelos. Dataiku también ofrece recetas visuales para expertos de negocio que trabajan junto a los equipos de datos.")],
        "pt": [("Qual alternativa ao H2O.ai serve para analistas de negócio?", "A Thorcast.AI foi pensada para que analistas e cientistas de dados perguntem em linguagem natural enquanto os agentes fazem o trabalho técnico: a NORA prepara os dados e o MJÖ constrói, compara e explica os modelos. O Dataiku também oferece receitas visuais para especialistas de negócio que trabalham ao lado das equipes de dados.")],
    },
    "SAS Viya": {
        "en": [("Is there a SAS alternative for credit scoring?", "Yes. Thorcast.AI builds credit risk models with Gini, KS and ROC, adds alternative data and shows approval, risk and economic impact for every cutoff, and MJÖ generates audit-ready reports. FICO Platform offers segmented scorecards, binning and reject inference inside a decisioning suite, and open-source libraries such as OptBinning let your own team build scorecards."),
               ("Can I compare a new model with my current SAS scorecard?", "Yes. Thorcast.AI's Champion–Challenger compares a new model with your current scorecard on the same sample and shows the economic impact before anything changes in production.")],
        "es": [("¿Hay una alternativa a SAS para scoring crediticio?", "Sí. Thorcast.AI construye modelos de riesgo de crédito con Gini, KS y ROC, agrega datos alternativos y muestra aprobación, riesgo e impacto económico para cada punto de corte, y MJÖ genera reportes listos para auditoría. FICO Platform ofrece scorecards segmentados, binning e inferencia de rechazados dentro de una suite de decisiones, y librerías de código abierto como OptBinning permiten que tu propio equipo construya scorecards."),
               ("¿Puedo comparar un modelo nuevo con mi scorecard actual de SAS?", "Sí. Champion–Challenger de Thorcast.AI compara un modelo nuevo con tu scorecard actual sobre la misma muestra y muestra el impacto económico antes de cambiar nada en producción.")],
        "pt": [("Existe uma alternativa ao SAS para credit scoring?", "Sim. A Thorcast.AI constrói modelos de risco de crédito com Gini, KS e ROC, soma dados alternativos e mostra aprovação, risco e impacto econômico para cada ponto de corte, e o MJÖ gera relatórios prontos para auditoria. A FICO Platform oferece scorecards segmentados, binning e inferência de rejeitados dentro de uma suíte de decisão, e bibliotecas de código aberto como o OptBinning permitem que a sua própria equipe construa scorecards."),
               ("Posso comparar um modelo novo com o meu scorecard atual do SAS?", "Sim. O Champion–Challenger da Thorcast.AI compara um modelo novo com o seu scorecard atual sobre a mesma amostra e mostra o impacto econômico antes de mudar qualquer coisa em produção.")],
    },
    "FICO Platform": {
        "en": [("Is the FICO Score part of FICO Platform?", "No. According to FICO's own pages, the FICO Score is a separate product; FICO Platform connects to external data providers, and we found no third-party data built into the platform."), _FVP["en"]],
        "es": [("¿El FICO Score es parte de FICO Platform?", "No. Según las propias páginas de FICO, el FICO Score es un producto aparte; FICO Platform se conecta a proveedores de datos externos y no encontramos datos de terceros incluidos en la plataforma."), _FVP["es"]],
        "pt": [("O FICO Score faz parte da FICO Platform?", "Não. Segundo as próprias páginas da FICO, o FICO Score é um produto à parte; a FICO Platform se conecta a provedores de dados externos e não encontramos dados de terceiros incluídos na plataforma."), _FVP["pt"]],
    },
    "Provenir": {
        "en": [("Can I build my own credit models instead of using Provenir's data science team?", "Yes. With Thorcast.AI your team builds the models: NORA prepares the data, MJÖ builds, compares and explains them, and Champion–Challenger compares the new model with your current one, including the economic impact."), _FVP["en"]],
        "es": [("¿Puedo construir mis propios modelos de crédito en lugar de usar el equipo de data science de Provenir?", "Sí. Con Thorcast.AI tu equipo construye los modelos: NORA prepara los datos, MJÖ los construye, compara y explica, y Champion–Challenger compara el modelo nuevo con el actual, incluido el impacto económico."), _FVP["es"]],
        "pt": [("Posso construir os meus próprios modelos de crédito em vez de usar a equipe de ciência de dados da Provenir?", "Sim. Com a Thorcast.AI a sua equipe constrói os modelos: a NORA prepara os dados, o MJÖ os constrói, compara e explica, e o Champion–Challenger compara o modelo novo com o atual, incluindo o impacto econômico."), _FVP["pt"]],
    },
}

EXTRA_FAQ = {}
for _r in ["DataRobot", "Dataiku", "H2O.ai", "SAS Viya", "FICO Platform", "Provenir"]:
    EXTRA_FAQ[_r] = {}
    for _l in LANGS:
        _items = [(_q_free(_r)[_l], _OSS_A[_l] + _EXTRA_FREE[_r][_l])]
        if _r != "SAS Viya":  # SAS gets its own credit-scoring question instead
            _items.append((_q_credit(_r)[_l], _CREDIT_A[_l]))
        _items += _SPECIFIC[_r][_l]
        EXTRA_FAQ[_r][_l] = _items

# ---------- <title> (≤ 60 chars, search phrase first)
TITLES = {
    "DataRobot": {"en": "DataRobot Alternatives and Competitors (2026)", "es": "Alternativas a DataRobot: competidores y opciones (2026)",
                  "pt": "Alternativas ao DataRobot: concorrentes e opções (2026)"},
    "Dataiku": {"en": "Dataiku Alternatives and Competitors (2026)", "es": "Alternativas a Dataiku: competidores y opciones (2026)",
                "pt": "Alternativas ao Dataiku: concorrentes e opções (2026)"},
    "H2O.ai": {"en": "H2O.ai Alternatives and Competitors (2026)", "es": "Alternativas a H2O.ai: competidores y opciones (2026)",
               "pt": "Alternativas ao H2O.ai: concorrentes e opções (2026)"},
    "SAS Viya": {"en": "SAS Viya Alternatives for Credit Scoring (2026)", "es": "Alternativas a SAS Viya: scoring crediticio (2026)",
                 "pt": "Alternativas ao SAS Viya: credit scoring (2026)"},
    "FICO Platform": {"en": "FICO Platform Alternatives for Credit Decisions (2026)", "es": "Alternativas a FICO Platform: decisión de crédito (2026)",
                      "pt": "Alternativas ao FICO Platform: decisão de crédito (2026)"},
    "Provenir": {"en": "Provenir Alternatives for Credit Decisioning (2026)", "es": "Alternativas a Provenir: decisión de crédito (2026)",
                 "pt": "Alternativas ao Provenir: decisão de crédito (2026)"},
}

UI = {
    "en": dict(best="Best for:", strengths="Strengths:", consider="To consider:", vs_link="Thorcast.AI vs {n}: full comparison",
               top_h="Quick answer: the best alternative by need", list_h="{n} alternatives, one by one", table_h="{n} and its alternatives compared",
               table_note="Vendor facts from each vendor's own website and documentation, reviewed November 2026. Thorcast.AI is the author of this page.",
               how_h="How we chose these alternatives",
               how=("<p>We included the options that teams evaluate for the same job: building predictive models and turning them into business decisions. Each one had to meet these criteria:</p><ul>"
                    "<li><strong>Same problem space:</strong> predictive modeling, credit risk or decisioning for banks, insurers, telcos and retailers.</li>"
                    "<li><strong>Verifiable documentation:</strong> every vendor fact comes from the vendor's own website and documentation, reviewed in November 2026; where we did not find a capability, we say so instead of saying it does not exist.</li>"
                    "<li><strong>Deployment options:</strong> SaaS, your own cloud, on premises or air-gapped.</li>"
                    "<li><strong>Who runs it:</strong> data scientists, business analysts, risk teams or IT.</li></ul>"
                    "<p>Thorcast.AI wrote this page and is one of the options listed. Each profile links to a full comparison with its sources so you can check the details.</p>"),
               meta="Thorcast.AI · Updated December 14, 2026 · 12 min read"),
    "es": dict(best="Ideal para:", strengths="Fortalezas:", consider="A considerar:", vs_link="Thorcast.AI vs {n}: comparativa completa",
               top_h="Respuesta rápida: la mejor alternativa según tu necesidad", list_h="Alternativas a {n}, una por una", table_h="{n} y sus alternativas comparadas",
               table_note="Datos de cada proveedor tomados de su propio sitio web y documentación, revisados en noviembre de 2026. Thorcast.AI es autora de esta página.",
               how_h="Cómo elegimos estas alternativas",
               how=("<p>Incluimos las opciones que los equipos evalúan para el mismo trabajo: construir modelos predictivos y convertirlos en decisiones de negocio. Cada una tuvo que cumplir estos criterios:</p><ul>"
                    "<li><strong>Mismo problema:</strong> modelado predictivo, riesgo de crédito o decisiones para bancos, aseguradoras, telcos y retail.</li>"
                    "<li><strong>Documentación verificable:</strong> cada dato de un proveedor sale de su propio sitio web y documentación, revisados en noviembre de 2026; cuando no encontramos una capacidad, lo decimos así en lugar de afirmar que no existe.</li>"
                    "<li><strong>Opciones de despliegue:</strong> SaaS, tu propia nube, tus instalaciones o sin conexión a internet.</li>"
                    "<li><strong>Quién la opera:</strong> data scientists, analistas de negocio, equipos de riesgo o TI.</li></ul>"
                    "<p>Thorcast.AI escribió esta página y es una de las opciones listadas. Cada perfil enlaza a una comparativa completa con sus fuentes para que puedas revisar los detalles.</p>"),
               meta="Thorcast.AI · Actualizado el 14 de diciembre de 2026 · 12 min de lectura"),
    "pt": dict(best="Ideal para:", strengths="Pontos fortes:", consider="A considerar:", vs_link="Thorcast.AI vs {n}: comparação completa",
               top_h="Resposta rápida: a melhor alternativa para cada necessidade", list_h="Alternativas ao {n}, uma a uma", table_h="{n} e as suas alternativas comparadas",
               table_note="Dados de cada fornecedor tirados do próprio site e da documentação dele, revisados em novembro de 2026. A Thorcast.AI é a autora desta página.",
               how_h="Como escolhemos estas alternativas",
               how=("<p>Incluímos as opções que as equipes avaliam para o mesmo trabalho: construir modelos preditivos e transformá-los em decisões de negócio. Cada uma teve de cumprir estes critérios:</p><ul>"
                    "<li><strong>Mesmo problema:</strong> modelagem preditiva, risco de crédito ou decisões para bancos, seguradoras, telcos e varejo.</li>"
                    "<li><strong>Documentação verificável:</strong> cada dado de um fornecedor vem do próprio site e da documentação dele, revisados em novembro de 2026; quando não encontramos uma capacidade, dizemos isso em vez de afirmar que ela não existe.</li>"
                    "<li><strong>Opções de implantação:</strong> SaaS, a sua própria nuvem, as suas instalações ou sem conexão à internet.</li>"
                    "<li><strong>Quem opera:</strong> cientistas de dados, analistas de negócio, equipes de risco ou TI.</li></ul>"
                    "<p>A Thorcast.AI escreveu esta página e é uma das opções listadas. Cada perfil leva a uma comparação completa com as fontes, para você conferir os detalhes.</p>"),
               meta="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · 12 min de leitura"),
}

# ---------- Extra "Keep reading" links on every alternatives page
MORE = {
    "en": [("dataiku-vs-datarobot.html", "Dataiku vs DataRobot: differences and how to choose"),
           ("how-to-choose-credit-scoring-software.html", "How to choose credit scoring software"),
           ("hire-senior-data-scientist-or-thorcast.html", "Hire a senior data scientist or use Thorcast.AI?")],
    "es": [("dataiku-vs-datarobot-es.html", "Dataiku vs DataRobot: diferencias y cómo elegir"),
           ("como-elegir-software-scoring-crediticio.html", "Cómo elegir software de scoring crediticio"),
           ("contratar-data-scientist-senior-o-thorcast.html", "¿Contratar un data scientist senior o usar Thorcast.AI?")],
    "pt": [("dataiku-vs-datarobot-pt.html", "Dataiku vs DataRobot: diferenças e como escolher"),
           ("como-escolher-software-de-credit-scoring.html", "Como escolher software de credit scoring"),
           ("contratar-cientista-de-dados-senior-ou-thorcast.html", "Contratar um cientista de dados sênior ou usar a Thorcast.AI?")],
}

# FICO Model Builder / Analytics Workbench (fico.com product pages now lead to FICO Platform › AI Models; checked 2026-12-14)
_FMB_FAQ = {
    "en": ("Where are FICO Model Builder and FICO Analytics Workbench today?",
           "FICO's product pages for FICO Model Builder and FICO Analytics Workbench now lead to the AI Models capability of FICO Platform, which covers segmented scorecards, binning and reject inference. If you are looking for another way to build credit scorecards, Thorcast.AI builds and compares credit risk models with Gini, KS and ROC, sets cutoffs with their economic impact and has alternative data built in."),
    "es": ("¿Dónde están hoy FICO Model Builder y FICO Analytics Workbench?",
           "Las páginas de producto de FICO Model Builder y FICO Analytics Workbench en el sitio de FICO hoy llevan a la capacidad AI Models de FICO Platform, que incluye scorecards segmentados, binning y reject inference. Si buscas otra forma de construir scorecards de crédito, Thorcast.AI construye y compara modelos de riesgo de crédito con Gini, KS y ROC, define puntos de corte con su impacto económico y trae datos alternativos incluidos."),
    "pt": ("Onde estão hoje o FICO Model Builder e o FICO Analytics Workbench?",
           "As páginas de produto do FICO Model Builder e do FICO Analytics Workbench no site da FICO hoje levam à capacidade AI Models da FICO Platform, que inclui scorecards segmentados, binning e reject inference. Se você busca outra forma de construir scorecards de crédito, a Thorcast.AI constrói e compara modelos de risco de crédito com Gini, KS e ROC, define pontos de corte com seu impacto econômico e traz dados alternativos incluídos."),
}
for _l, _qa in _FMB_FAQ.items():
    EXTRA_FAQ["FICO Platform"][_l] = list(EXTRA_FAQ["FICO Platform"][_l]) + [_qa]
