"""Credit risk and applied ML glossary (EN / ES / PT). Rendered by tools/build_compare_faq.py.
Each term page: short definition (DefinedTerm), sections, FAQ and related links. Thorcast claims must match the product
(Model Monitoring and Batch Scoring PSI, Date Vintages split, binning, Champion-Challenger with economic impact).
Only positive framing (Antonio, 2026-11-30)."""

DATE = "2026-11-30"


def table(head, rows):
    return ('<div class="cmp-wrap"><table class="cmp-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head)
            + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
            + "</tbody></table></div>")


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


FORMULA = '<p style="font-family:ui-monospace,Menlo,monospace;background:var(--bg-card);border:1px solid var(--border-dark);border-radius:10px;padding:14px 16px;color:var(--text-white)">{}</p>'

INDEX = {
    "en": dict(FILE="glossary.html", TITLE="Credit risk and machine learning glossary — Thorcast.AI",
               DESC="Plain-language definitions of credit risk and applied machine learning terms: PSI, weight of evidence, vintage analysis, champion–challenger and more, with formulas and examples.",
               H1="Credit risk and machine learning glossary", TAG="Glossary", CRUMB="Glossary",
               META="Definitions, formulas and worked examples · Updated November 2026",
               INTRO="<p>Short, practical definitions of the terms risk, collections and data teams use every day. Each entry has the formula, a worked example with illustrative figures, how to read the result and how it is done in Thorcast.AI.</p>",
               OPEN="Read the definition →"),
    "es": dict(FILE="glosario.html", TITLE="Glosario de riesgo de crédito y machine learning — Thorcast.AI",
               DESC="Definiciones claras de términos de riesgo de crédito y machine learning aplicado: PSI, peso de la evidencia (WoE), análisis de cosechas, champion–challenger y más, con fórmulas y ejemplos.",
               H1="Glosario de riesgo de crédito y machine learning", TAG="Glosario", CRUMB="Glosario",
               META="Definiciones, fórmulas y ejemplos resueltos · Actualizado en noviembre de 2026",
               INTRO="<p>Definiciones cortas y prácticas de los términos que usan a diario los equipos de riesgo, cobranza y datos. Cada término trae la fórmula, un ejemplo resuelto con cifras ilustrativas, cómo leer el resultado y cómo se hace en Thorcast.AI.</p>",
               OPEN="Ver la definición →"),
    "pt": dict(FILE="glossario.html", TITLE="Glossário de risco de crédito e machine learning — Thorcast.AI",
               DESC="Definições claras de termos de risco de crédito e machine learning aplicado: PSI, peso da evidência (WoE), análise de safras, champion–challenger e mais, com fórmulas e exemplos.",
               H1="Glossário de risco de crédito e machine learning", TAG="Glossário", CRUMB="Glossário",
               META="Definições, fórmulas e exemplos resolvidos · Atualizado em novembro de 2026",
               INTRO="<p>Definições curtas e práticas dos termos que as equipes de risco, cobrança e dados usam todos os dias. Cada termo traz a fórmula, um exemplo resolvido com números ilustrativos, como ler o resultado e como é feito na Thorcast.AI.</p>",
               OPEN="Ver a definição →"),
}

# ---------------------------------------------------------------- PSI
PSI = {
    "en": dict(
        FILE="population-stability-index.html", TERM="Population Stability Index (PSI)",
        TITLE="Population Stability Index (PSI): formula, thresholds and example",
        DESC="What the Population Stability Index (PSI) is, how to calculate it step by step, how to read 0.10 and 0.25, and how to use it to monitor credit scores and model variables.",
        SHORT="The Population Stability Index (PSI) measures how much the distribution of a score or a variable has shifted between a reference population (usually the one the model was built on) and a current population. A low PSI means the model is still seeing the kind of customers it was trained on.",
        SECTIONS=[
            ("How PSI is calculated",
             "<p>Split the reference score into bands (deciles are the usual choice), freeze those cut points, and count what share of each population falls in every band. Then add up, band by band:</p>"
             + FORMULA.format("PSI = Σ (Actual% − Expected%) × ln(Actual% ÷ Expected%)")
             + "<p><strong>Expected%</strong> is the share of the reference population in the band and <strong>Actual%</strong> the share of the current one. Each term is always zero or positive, so shifts in opposite directions never cancel out.</p>"),
            ("Worked example (illustrative figures)",
             "<p>A score with four bands that held 25% of applicants each at development. Six months later the bands hold 15%, 20%, 30% and 35%:</p>"
             + table(["Band", "Expected %", "Actual %", "Contribution"],
                     [["1 (lowest risk)", "25%", "15%", "0.051"], ["2", "25%", "20%", "0.011"], ["3", "25%", "30%", "0.009"],
                      ["4 (highest risk)", "25%", "35%", "0.034"], ["<strong>Total PSI</strong>", "", "", "<strong>0.105</strong>"]])
             + "<p>A PSI of 0.105 sits just above 0.10: the applicant mix is moving toward riskier bands and is worth watching before it starts to affect approvals or losses.</p>"),
            ("How to read the result",
             table(["PSI", "Reading", "Usual action"],
                   [["Below 0.10", "Stable", "Keep monitoring"], ["0.10 to 0.25", "Moderate shift", "Watch closely and check which variables move"],
                    ["Above 0.25", "Material shift", "Review the model and consider recalibrating or retraining"]])
             + "<p>These thresholds are a market convention, not a law. Read PSI together with performance (Gini, KS, bad rate by band): a population can shift while the model still ranks well, and the opposite can also happen.</p>"),
            ("PSI for variables (CSI)",
             "<p>The same formula applied to each input variable is often called the Characteristic Stability Index (CSI). When the score PSI rises, the variable-level PSI shows where the change comes from: a new channel, a campaign, a policy change or a data source that changed format.</p>"),
            ("How Thorcast.AI helps",
             ul(["<strong>Model Monitoring</strong> compares the modeling population with an observed scored dataset and reports the score PSI on frozen reference bins, the PSI of every input variable (stable, watch or drift, at 0.10 and 0.25) and observed Gini, AUC and KS.",
                 "It ends with a clear recommendation: <em>Stable</em>, <em>Watch closely</em> or <em>Recalibration recommended</em>.",
                 "<strong>Batch Scoring</strong> shows the score PSI and the PSI per variable for every new file before you use the scores, along with missing-value changes.",
                 "When a recalibration is needed, you train a challenger and compare it with the current model in <a href=\"champion-challenger.html\">Champion–Challenger</a>."])),
        ],
        FAQ=[("What is a good PSI value?", "Below 0.10 is usually considered stable, 0.10 to 0.25 a moderate shift worth investigating, and above 0.25 a material shift that calls for a model review."),
             ("How many bins should I use for PSI?", "Ten bins (deciles of the reference score) is the most common choice. Keep the same frozen cut points every time so results are comparable month to month, and avoid bins with very few records."),
             ("What is the difference between PSI and CSI?", "They use the same formula. PSI usually refers to the score and CSI to each input variable; together they show whether the population changed and which variables explain it.")],
        MORE=[("weight-of-evidence.html", "Weight of evidence (WoE) and information value"), ("vintage-analysis.html", "Vintage analysis"),
              ("champion-challenger.html", "Champion–challenger"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="indice-de-estabilidad-poblacional.html", TERM="Índice de estabilidad poblacional (PSI)",
        TITLE="PSI (índice de estabilidad poblacional): fórmula, umbrales y ejemplo",
        DESC="Qué es el PSI (Population Stability Index), cómo se calcula paso a paso, cómo leer 0,10 y 0,25 y cómo usarlo para monitorear scores de crédito y variables del modelo.",
        SHORT="El índice de estabilidad poblacional (PSI, por Population Stability Index) mide cuánto cambió la distribución de un score o de una variable entre una población de referencia (normalmente con la que se construyó el modelo) y una población actual. Un PSI bajo indica que el modelo sigue viendo el tipo de clientes con el que fue entrenado.",
        SECTIONS=[
            ("Cómo se calcula el PSI",
             "<p>Se divide el score de referencia en tramos (lo habitual son deciles), se congelan esos cortes y se cuenta qué porcentaje de cada población cae en cada tramo. Luego se suma, tramo por tramo:</p>"
             + FORMULA.format("PSI = Σ (Actual% − Esperado%) × ln(Actual% ÷ Esperado%)")
             + "<p><strong>Esperado%</strong> es la proporción de la población de referencia en el tramo y <strong>Actual%</strong> la de la población actual. Cada término es siempre cero o positivo, así que los cambios en sentidos opuestos no se compensan.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)",
             "<p>Un score con cuatro tramos que en el desarrollo tenían el 25 % de los solicitantes cada uno. Seis meses después tienen 15 %, 20 %, 30 % y 35 %:</p>"
             + table(["Tramo", "Esperado %", "Actual %", "Aporte"],
                     [["1 (menor riesgo)", "25 %", "15 %", "0,051"], ["2", "25 %", "20 %", "0,011"], ["3", "25 %", "30 %", "0,009"],
                      ["4 (mayor riesgo)", "25 %", "35 %", "0,034"], ["<strong>PSI total</strong>", "", "", "<strong>0,105</strong>"]])
             + "<p>Un PSI de 0,105 queda justo sobre 0,10: la mezcla de solicitantes se está moviendo hacia los tramos más riesgosos y conviene vigilarla antes de que afecte las aprobaciones o las pérdidas.</p>"),
            ("Cómo leer el resultado",
             table(["PSI", "Lectura", "Acción habitual"],
                   [["Menor que 0,10", "Estable", "Seguir monitoreando"], ["Entre 0,10 y 0,25", "Cambio moderado", "Vigilar de cerca y revisar qué variables se mueven"],
                    ["Mayor que 0,25", "Cambio importante", "Revisar el modelo y evaluar recalibrar o reentrenar"]])
             + "<p>Estos umbrales son una convención del mercado, no una regla fija. Lee el PSI junto con el desempeño (Gini, KS, tasa de malos por tramo): la población puede cambiar y el modelo seguir ordenando bien, y también puede pasar lo contrario.</p>"),
            ("PSI de variables (CSI)",
             "<p>La misma fórmula aplicada a cada variable de entrada suele llamarse índice de estabilidad de características (CSI). Cuando sube el PSI del score, el PSI por variable muestra de dónde viene el cambio: un canal nuevo, una campaña, un cambio de política o una fuente de datos que cambió de formato.</p>"),
            ("Cómo ayuda Thorcast.AI",
             ul(["<strong>Model Monitoring</strong> compara la población de modelamiento con un archivo observado ya puntuado y entrega el PSI del score sobre tramos de referencia congelados, el PSI de cada variable (estable, vigilar o deriva, con umbrales 0,10 y 0,25) y el Gini, el AUC y el KS observados.",
                 "Termina con una recomendación clara: <em>Estable</em>, <em>Vigilar de cerca</em> o <em>Se recomienda recalibrar</em>.",
                 "<strong>Batch Scoring</strong> muestra el PSI del score y el de cada variable en cada archivo nuevo antes de usar los puntajes, junto con los cambios en valores faltantes.",
                 "Si hace falta recalibrar, entrenas un modelo retador y lo comparas con el actual en <a href=\"modelo-campeon-retador.html\">Champion–Challenger</a>."])),
        ],
        FAQ=[("¿Qué valor de PSI es bueno?", "Bajo 0,10 se considera estable; entre 0,10 y 0,25, un cambio moderado que conviene investigar, y sobre 0,25, un cambio importante que pide revisar el modelo."),
             ("¿Cuántos tramos usar para el PSI?", "Lo más común son diez tramos (deciles del score de referencia). Usa siempre los mismos cortes congelados para comparar mes a mes y evita tramos con muy pocos registros."),
             ("¿Qué diferencia hay entre PSI y CSI?", "Usan la misma fórmula. El PSI suele referirse al score y el CSI a cada variable de entrada; juntos muestran si la población cambió y qué variables lo explican.")],
        MORE=[("peso-de-la-evidencia-woe.html", "Peso de la evidencia (WoE) y valor de información"), ("analisis-de-cosechas-vintage.html", "Análisis de cosechas (vintage)"),
              ("modelo-campeon-retador.html", "Champion–challenger"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="indice-de-estabilidade-populacional.html", TERM="Índice de estabilidade populacional (PSI)",
        TITLE="PSI (índice de estabilidade populacional): fórmula, limites e exemplo",
        DESC="O que é o PSI (Population Stability Index), como calcular passo a passo, como ler 0,10 e 0,25 e como usá-lo para monitorar scores de crédito e variáveis do modelo.",
        SHORT="O índice de estabilidade populacional (PSI, de Population Stability Index) mede o quanto a distribuição de um score ou de uma variável mudou entre uma população de referência (normalmente a usada para construir o modelo) e uma população atual. Um PSI baixo indica que o modelo continua vendo o tipo de cliente com o qual foi treinado.",
        SECTIONS=[
            ("Como o PSI é calculado",
             "<p>Divide-se o score de referência em faixas (o usual são decis), congelam-se esses cortes e conta-se a porcentagem de cada população em cada faixa. Depois soma-se, faixa por faixa:</p>"
             + FORMULA.format("PSI = Σ (Atual% − Esperado%) × ln(Atual% ÷ Esperado%)")
             + "<p><strong>Esperado%</strong> é a proporção da população de referência na faixa e <strong>Atual%</strong> a da população atual. Cada termo é sempre zero ou positivo, então mudanças em sentidos opostos não se compensam.</p>"),
            ("Exemplo resolvido (números ilustrativos)",
             "<p>Um score com quatro faixas que no desenvolvimento tinham 25% dos proponentes cada uma. Seis meses depois têm 15%, 20%, 30% e 35%:</p>"
             + table(["Faixa", "Esperado %", "Atual %", "Contribuição"],
                     [["1 (menor risco)", "25%", "15%", "0,051"], ["2", "25%", "20%", "0,011"], ["3", "25%", "30%", "0,009"],
                      ["4 (maior risco)", "25%", "35%", "0,034"], ["<strong>PSI total</strong>", "", "", "<strong>0,105</strong>"]])
             + "<p>Um PSI de 0,105 fica logo acima de 0,10: o mix de proponentes está indo para as faixas mais arriscadas e vale acompanhar antes que afete as aprovações ou as perdas.</p>"),
            ("Como ler o resultado",
             table(["PSI", "Leitura", "Ação usual"],
                   [["Abaixo de 0,10", "Estável", "Seguir monitorando"], ["De 0,10 a 0,25", "Mudança moderada", "Acompanhar de perto e ver quais variáveis se movem"],
                    ["Acima de 0,25", "Mudança relevante", "Revisar o modelo e avaliar recalibrar ou retreinar"]])
             + "<p>Esses limites são uma convenção de mercado, não uma regra fixa. Leia o PSI junto com o desempenho (Gini, KS, taxa de maus por faixa): a população pode mudar e o modelo continuar ordenando bem, e o contrário também acontece.</p>"),
            ("PSI de variáveis (CSI)",
             "<p>A mesma fórmula aplicada a cada variável de entrada costuma ser chamada de índice de estabilidade de características (CSI). Quando o PSI do score sobe, o PSI por variável mostra de onde vem a mudança: um canal novo, uma campanha, uma mudança de política ou uma fonte de dados que mudou de formato.</p>"),
            ("Como a Thorcast.AI ajuda",
             ul(["<strong>Model Monitoring</strong> compara a população de modelagem com um arquivo observado já pontuado e entrega o PSI do score sobre faixas de referência congeladas, o PSI de cada variável (estável, atenção ou deriva, com limites 0,10 e 0,25) e o Gini, o AUC e o KS observados.",
                 "Termina com uma recomendação clara: <em>Estável</em>, <em>Acompanhar de perto</em> ou <em>Recalibração recomendada</em>.",
                 "<strong>Batch Scoring</strong> mostra o PSI do score e o de cada variável em cada arquivo novo antes de usar as pontuações, junto com as mudanças em valores ausentes.",
                 "Se for preciso recalibrar, você treina um modelo desafiante e o compara com o atual no <a href=\"modelo-campeao-desafiante.html\">Champion–Challenger</a>."])),
        ],
        FAQ=[("Qual é um bom valor de PSI?", "Abaixo de 0,10 é considerado estável; de 0,10 a 0,25, uma mudança moderada que vale investigar; acima de 0,25, uma mudança relevante que pede revisão do modelo."),
             ("Quantas faixas usar no PSI?", "O mais comum são dez faixas (decis do score de referência). Use sempre os mesmos cortes congelados para comparar mês a mês e evite faixas com poucos registros."),
             ("Qual a diferença entre PSI e CSI?", "Usam a mesma fórmula. O PSI costuma se referir ao score e o CSI a cada variável de entrada; juntos mostram se a população mudou e quais variáveis explicam isso.")],
        MORE=[("peso-da-evidencia-woe.html", "Peso da evidência (WoE) e valor de informação"), ("analise-de-safras-vintage.html", "Análise de safras (vintage)"),
              ("modelo-campeao-desafiante.html", "Champion–challenger"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- WoE / IV
WOE = {
    "en": dict(
        FILE="weight-of-evidence.html", TERM="Weight of evidence (WoE) and information value (IV)",
        TITLE="Weight of evidence (WoE) and information value (IV): formula and example",
        DESC="What weight of evidence (WoE) and information value (IV) are, how to calculate them by bin, how to read IV and how they are used in credit scorecards.",
        SHORT="Weight of evidence (WoE) measures, for each group (bin) of a variable, how strongly it separates good from bad customers: WoE = ln(% of goods ÷ % of bads). Information value (IV) adds those differences up into one number that ranks how predictive the whole variable is.",
        SECTIONS=[
            ("How WoE and IV are calculated",
             "<p>Group the variable into bins, count goods and bads in each one, and compute each bin's share of all goods and of all bads:</p>"
             + FORMULA.format("WoE = ln(% goods ÷ % bads) &nbsp;·&nbsp; IV = Σ (% goods − % bads) × WoE")
             + "<p>A positive WoE means the bin has relatively more good customers; a negative WoE, more bad ones. In a scorecard each bin is replaced by its WoE, which turns the variable into a monotonic, easy-to-explain input for a logistic regression.</p>"),
            ("Worked example (illustrative figures)",
             "<p>Time in current job for 1,000 loans: 900 goods and 100 bads.</p>"
             + table(["Bin", "Goods", "Bads", "Bad rate", "% goods", "% bads", "WoE", "IV"],
                     [["Under 1 year", "150", "40", "21.1%", "16.7%", "40.0%", "−0.88", "0.204"],
                      ["1 to 5 years", "400", "40", "9.1%", "44.4%", "40.0%", "0.11", "0.005"],
                      ["Over 5 years", "350", "20", "5.4%", "38.9%", "20.0%", "0.66", "0.126"],
                      ["<strong>Total</strong>", "900", "100", "10.0%", "", "", "", "<strong>0.335</strong>"]])
             + "<p>WoE rises steadily with time in the job, which matches business intuition, and the IV of 0.335 marks the variable as strong.</p>"),
            ("How to read information value",
             table(["IV", "Predictive power"],
                   [["Below 0.02", "Not useful"], ["0.02 to 0.10", "Weak"], ["0.10 to 0.30", "Medium"], ["0.30 to 0.50", "Strong"],
                    ["Above 0.50", "Very strong: check it is not leaking the outcome"]])
             + "<p>A very high IV is often a sign of target leakage, such as a variable that is only filled in after the loan defaults.</p>"),
            ("Good practice",
             ul(["Use bins with enough records and enough bads (a common rule is at least 5% of the sample per bin).",
                 "Look for a monotonic trend that makes business sense, and merge bins that break it.",
                 "Give missing values their own bin: missingness is often a signal.",
                 "Compute WoE on the training data only and apply the same bins to validation and production."])),
            ("How Thorcast.AI helps",
             ul(["When preparing data you can bin any numerical variable by equal width, equal frequency, optimal cut points or manual breakpoints; manual bins are the ones regulatory scorecards with WoE usually need.",
                 "MJÖ, the modeling agent, explains the trade-offs of each encoding, including target-encoded WoE for categories with many values, and watches for leakage.",
                 "AutoML also trains algorithms such as gradient boosting that capture non-linear relationships directly, so you can compare a WoE scorecard with a challenger model on the same data.",
                 "Each model comes with Gini, KS, ROC and plain-language explanations ready for validation."])),
        ],
        FAQ=[("What is the difference between WoE and IV?", "WoE is calculated for each bin and says in which direction and how strongly that bin separates goods from bads. IV sums those differences into one number per variable to rank predictive power."),
             ("Why do scorecards use WoE?", "Replacing each bin by its WoE makes the variable monotonic and linear in the log-odds, which suits logistic regression and makes each points allocation easy to explain to validators and regulators."),
             ("Is a higher IV always better?", "No. Above about 0.5 the variable may be leaking information about the outcome; check how and when it is captured before using it.")],
        MORE=[("population-stability-index.html", "Population Stability Index (PSI)"), ("vintage-analysis.html", "Vintage analysis"),
              ("how-to-choose-credit-scoring-software.html", "Credit scoring software: how to choose"), ("automl-platform.html", "AutoML platform for banking, insurance and telco"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="peso-de-la-evidencia-woe.html", TERM="Peso de la evidencia (WoE) y valor de información (IV)",
        TITLE="Peso de la evidencia (WoE) y valor de información (IV): fórmula y ejemplo",
        DESC="Qué son el peso de la evidencia (WoE) y el valor de información (IV), cómo calcularlos por tramo, cómo leer el IV y cómo se usan en los scorecards de crédito.",
        SHORT="El peso de la evidencia (WoE, por weight of evidence) mide, para cada grupo (tramo) de una variable, cuánto separa a los buenos de los malos clientes: WoE = ln(% de buenos ÷ % de malos). El valor de información (IV) suma esas diferencias en un solo número que ordena cuán predictiva es la variable completa.",
        SECTIONS=[
            ("Cómo se calculan el WoE y el IV",
             "<p>Se agrupa la variable en tramos, se cuentan buenos y malos en cada uno y se calcula qué parte de todos los buenos y de todos los malos cae en cada tramo:</p>"
             + FORMULA.format("WoE = ln(% buenos ÷ % malos) &nbsp;·&nbsp; IV = Σ (% buenos − % malos) × WoE")
             + "<p>Un WoE positivo indica que el tramo tiene relativamente más buenos clientes; uno negativo, más malos. En un scorecard cada tramo se reemplaza por su WoE, lo que convierte la variable en una entrada monótona y fácil de explicar para una regresión logística.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)",
             "<p>Antigüedad laboral en 1.000 créditos: 900 buenos y 100 malos.</p>"
             + table(["Tramo", "Buenos", "Malos", "Tasa de malos", "% buenos", "% malos", "WoE", "IV"],
                     [["Menos de 1 año", "150", "40", "21,1 %", "16,7 %", "40,0 %", "−0,88", "0,204"],
                      ["De 1 a 5 años", "400", "40", "9,1 %", "44,4 %", "40,0 %", "0,11", "0,005"],
                      ["Más de 5 años", "350", "20", "5,4 %", "38,9 %", "20,0 %", "0,66", "0,126"],
                      ["<strong>Total</strong>", "900", "100", "10,0 %", "", "", "", "<strong>0,335</strong>"]])
             + "<p>El WoE sube de forma ordenada con la antigüedad, lo que coincide con la intuición del negocio, y el IV de 0,335 indica una variable fuerte.</p>"),
            ("Cómo leer el valor de información",
             table(["IV", "Poder predictivo"],
                   [["Menor que 0,02", "No sirve"], ["Entre 0,02 y 0,10", "Débil"], ["Entre 0,10 y 0,30", "Medio"], ["Entre 0,30 y 0,50", "Fuerte"],
                    ["Mayor que 0,50", "Muy fuerte: revisa que no esté filtrando el resultado"]])
             + "<p>Un IV muy alto suele ser señal de fuga del objetivo (target leakage), por ejemplo una variable que solo se completa cuando el crédito ya cayó en mora.</p>"),
            ("Buenas prácticas",
             ul(["Usa tramos con suficientes registros y suficientes malos (una regla común es al menos el 5 % de la muestra por tramo).",
                 "Busca una tendencia monótona que tenga sentido de negocio y une los tramos que la rompan.",
                 "Deja los valores faltantes en un tramo propio: que falte un dato suele ser una señal.",
                 "Calcula el WoE solo con los datos de entrenamiento y aplica los mismos tramos en validación y producción."])),
            ("Cómo ayuda Thorcast.AI",
             ul(["Al preparar los datos puedes agrupar cualquier variable numérica por ancho igual, frecuencia igual, cortes óptimos o cortes manuales; los manuales son los que suelen necesitar los scorecards regulatorios con WoE.",
                 "MJÖ, el agente de modelamiento, explica las ventajas de cada codificación, incluido el WoE codificado por objetivo para categorías con muchos valores, y vigila la fuga de información.",
                 "AutoML también entrena algoritmos como gradient boosting, que captan relaciones no lineales directamente, así puedes comparar un scorecard con WoE con un modelo retador sobre los mismos datos.",
                 "Cada modelo trae Gini, KS, curva ROC y explicaciones en lenguaje claro, listos para la validación."])),
        ],
        FAQ=[("¿Qué diferencia hay entre WoE e IV?", "El WoE se calcula por tramo y dice en qué sentido y con qué fuerza ese tramo separa buenos de malos. El IV suma esas diferencias en un número por variable para ordenar su poder predictivo."),
             ("¿Por qué los scorecards usan WoE?", "Reemplazar cada tramo por su WoE deja la variable monótona y lineal en el logaritmo de las chances, lo que calza con la regresión logística y hace fácil explicar los puntajes a validadores y reguladores."),
             ("¿Un IV más alto siempre es mejor?", "No. Sobre 0,5 aproximadamente la variable puede estar filtrando información del resultado; revisa cómo y cuándo se captura antes de usarla.")],
        MORE=[("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"), ("analisis-de-cosechas-vintage.html", "Análisis de cosechas (vintage)"),
              ("como-elegir-software-scoring-crediticio.html", "Software de scoring crediticio: cómo elegir"), ("plataforma-automl.html", "Plataforma de AutoML para banca, seguros y telco"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="peso-da-evidencia-woe.html", TERM="Peso da evidência (WoE) e valor de informação (IV)",
        TITLE="Peso da evidência (WoE) e valor de informação (IV): fórmula e exemplo",
        DESC="O que são o peso da evidência (WoE) e o valor de informação (IV), como calculá-los por faixa, como ler o IV e como são usados em scorecards de crédito.",
        SHORT="O peso da evidência (WoE, de weight of evidence) mede, para cada grupo (faixa) de uma variável, o quanto ele separa bons de maus clientes: WoE = ln(% de bons ÷ % de maus). O valor de informação (IV) soma essas diferenças em um único número que ordena o quão preditiva é a variável inteira.",
        SECTIONS=[
            ("Como o WoE e o IV são calculados",
             "<p>Agrupa-se a variável em faixas, contam-se bons e maus em cada uma e calcula-se a parte de todos os bons e de todos os maus que cai em cada faixa:</p>"
             + FORMULA.format("WoE = ln(% bons ÷ % maus) &nbsp;·&nbsp; IV = Σ (% bons − % maus) × WoE")
             + "<p>Um WoE positivo indica que a faixa tem relativamente mais bons clientes; um negativo, mais maus. Em um scorecard cada faixa é substituída pelo seu WoE, o que transforma a variável em uma entrada monotônica e fácil de explicar para uma regressão logística.</p>"),
            ("Exemplo resolvido (números ilustrativos)",
             "<p>Tempo no emprego atual em 1.000 empréstimos: 900 bons e 100 maus.</p>"
             + table(["Faixa", "Bons", "Maus", "Taxa de maus", "% bons", "% maus", "WoE", "IV"],
                     [["Menos de 1 ano", "150", "40", "21,1%", "16,7%", "40,0%", "−0,88", "0,204"],
                      ["De 1 a 5 anos", "400", "40", "9,1%", "44,4%", "40,0%", "0,11", "0,005"],
                      ["Mais de 5 anos", "350", "20", "5,4%", "38,9%", "20,0%", "0,66", "0,126"],
                      ["<strong>Total</strong>", "900", "100", "10,0%", "", "", "", "<strong>0,335</strong>"]])
             + "<p>O WoE sobe de forma ordenada com o tempo no emprego, o que bate com a intuição do negócio, e o IV de 0,335 indica uma variável forte.</p>"),
            ("Como ler o valor de informação",
             table(["IV", "Poder preditivo"],
                   [["Abaixo de 0,02", "Não serve"], ["De 0,02 a 0,10", "Fraco"], ["De 0,10 a 0,30", "Médio"], ["De 0,30 a 0,50", "Forte"],
                    ["Acima de 0,50", "Muito forte: verifique se não está vazando o resultado"]])
             + "<p>Um IV muito alto costuma ser sinal de vazamento do alvo (target leakage), por exemplo uma variável que só é preenchida quando o empréstimo já entrou em atraso.</p>"),
            ("Boas práticas",
             ul(["Use faixas com registros e maus suficientes (uma regra comum é pelo menos 5% da amostra por faixa).",
                 "Busque uma tendência monotônica que faça sentido para o negócio e junte as faixas que a quebrem.",
                 "Deixe os valores ausentes em uma faixa própria: a ausência de um dado costuma ser um sinal.",
                 "Calcule o WoE só com os dados de treino e aplique as mesmas faixas na validação e na produção."])),
            ("Como a Thorcast.AI ajuda",
             ul(["Ao preparar os dados você pode agrupar qualquer variável numérica por largura igual, frequência igual, cortes ótimos ou cortes manuais; os manuais são os que os scorecards regulatórios com WoE costumam exigir.",
                 "MJÖ, o agente de modelagem, explica as vantagens de cada codificação, incluindo o WoE codificado pelo alvo para categorias com muitos valores, e vigia o vazamento de informação.",
                 "O AutoML também treina algoritmos como gradient boosting, que captam relações não lineares diretamente, para você comparar um scorecard com WoE com um modelo desafiante nos mesmos dados.",
                 "Cada modelo traz Gini, KS, curva ROC e explicações em linguagem clara, prontos para a validação."])),
        ],
        FAQ=[("Qual a diferença entre WoE e IV?", "O WoE é calculado por faixa e diz em que sentido e com que força essa faixa separa bons de maus. O IV soma essas diferenças em um número por variável para ordenar o poder preditivo."),
             ("Por que os scorecards usam WoE?", "Substituir cada faixa pelo seu WoE deixa a variável monotônica e linear no log das chances, o que combina com a regressão logística e facilita explicar os pontos a validadores e reguladores."),
             ("Um IV maior é sempre melhor?", "Não. Acima de 0,5, aproximadamente, a variável pode estar vazando informação do resultado; verifique como e quando ela é capturada antes de usá-la.")],
        MORE=[("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"), ("analise-de-safras-vintage.html", "Análise de safras (vintage)"),
              ("como-escolher-software-de-credit-scoring.html", "Software de credit scoring: como escolher"), ("plataforma-de-automl.html", "Plataforma de AutoML para bancos, seguros e telecom"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Vintage
VINTAGE = {
    "en": dict(
        FILE="vintage-analysis.html", TERM="Vintage analysis",
        TITLE="Vintage analysis in credit risk: how it works, with an example",
        DESC="What vintage analysis is, how to build a vintage curve by months on book, how to compare loan cohorts and how it helps spot changes in credit quality early.",
        SHORT="Vintage analysis groups loans by the month (or quarter) they were originated, the vintage, and follows each group's delinquency or default rate as it ages, measured in months on book (MOB). Comparing cohorts at the same age shows whether recent originations are better or worse than earlier ones.",
        SECTIONS=[
            ("How a vintage curve is built",
             ul(["Choose the cohort: all loans disbursed in the same month.",
                 "Choose the event: for example 30+ or 90+ days past due, or charge-off.",
                 "For each cohort and each month on book, divide the loans (or balances) that reached the event by the loans originated in that cohort.",
                 "Plot one line per cohort with months on book on the horizontal axis."])
             + FORMULA.format("Vintage rate (cohort c, month m) = loans of c that reached the event by month m ÷ loans originated in c")),
            ("Worked example (illustrative figures)",
             "<p>Cumulative share of loans that reached 30+ days past due:</p>"
             + table(["Cohort", "MOB 3", "MOB 6", "MOB 9"],
                     [["January", "1.2%", "2.8%", "3.9%"], ["February", "1.3%", "3.0%", "4.1%"], ["March", "1.9%", "4.2%", "—"], ["April", "2.0%", "—", "—"]])
             + "<p>At the same age, March and April are clearly worse than January and February. Something changed in originations in March, such as a channel, a campaign or the cutoff, and it shows up months before it would in the total portfolio delinquency rate.</p>"),
            ("Why it beats the portfolio delinquency rate",
             "<p>The total delinquency rate mixes young and old loans: a portfolio that grows fast looks healthier than it is, because new loans have not had time to fall behind. Vintage analysis compares like with like, so it separates the effect of growth from a real change in quality.</p>"),
            ("Vintages when building a model",
             "<p>The same idea applies to validation: train the model on older vintages and test it on the most recent ones (an out-of-time test). It is the closest check to how the model will behave once it is deployed.</p>"),
            ("How Thorcast.AI helps",
             ul(["When you split the data you can choose <strong>Date Vintages</strong>: the model trains on older vintages and is tested on more recent ones, with a guided date split that shows the monthly density.",
                 "<strong>Model Monitoring</strong> accepts a cohort date column to follow observed performance by vintage, alongside the score PSI and observed Gini, AUC and KS.",
                 "If recent vintages deteriorate, decision layers show the effect of moving the cutoff on approvals, risk and economic impact."])),
        ],
        FAQ=[("What does months on book (MOB) mean?", "The number of months since the loan was disbursed. Vintage curves compare cohorts at the same MOB so that young and old loans are not mixed."),
             ("Which event should I track in a vintage analysis?", "It depends on the product: 30+ days past due gives an early signal, 90+ days past due or charge-off are closer to the final loss. Many teams track both."),
             ("How is vintage analysis different from roll rates?", "Vintage analysis follows cohorts of originations over time; roll rates measure how balances move between delinquency buckets from one month to the next. They answer different questions and complement each other.")],
        MORE=[("what-is-loan-delinquency.html", "What is loan delinquency and how to predict it"), ("population-stability-index.html", "Population Stability Index (PSI)"),
              ("champion-challenger.html", "Champion–challenger"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="analisis-de-cosechas-vintage.html", TERM="Análisis de cosechas (vintage)",
        TITLE="Análisis de cosechas (vintage) en riesgo de crédito: qué es y ejemplo",
        DESC="Qué es el análisis de cosechas o vintage, cómo construir la curva por meses desde el desembolso, cómo comparar cohortes de créditos y cómo ayuda a detectar a tiempo cambios en la calidad.",
        SHORT="El análisis de cosechas (vintage analysis) agrupa los créditos por el mes (o trimestre) en que se otorgaron, la cosecha, y sigue la tasa de mora o de incumplimiento de cada grupo a medida que envejece, medida en meses desde el desembolso (MOB, por months on book). Comparar cosechas a la misma edad muestra si lo otorgado hace poco es mejor o peor que lo anterior.",
        SECTIONS=[
            ("Cómo se construye la curva de cosechas",
             ul(["Elige la cohorte: todos los créditos desembolsados en un mismo mes.",
                 "Elige el evento: por ejemplo 30 o más días de mora, 90 o más días, o castigo.",
                 "Para cada cosecha y cada mes desde el desembolso, divide los créditos (o saldos) que llegaron al evento por los créditos otorgados en esa cosecha.",
                 "Dibuja una línea por cosecha, con los meses desde el desembolso en el eje horizontal."])
             + FORMULA.format("Tasa de la cosecha c en el mes m = créditos de c que llegaron al evento hasta el mes m ÷ créditos otorgados en c")),
            ("Ejemplo resuelto (cifras ilustrativas)",
             "<p>Porcentaje acumulado de créditos que llegaron a 30 o más días de mora:</p>"
             + table(["Cosecha", "MOB 3", "MOB 6", "MOB 9"],
                     [["Enero", "1,2 %", "2,8 %", "3,9 %"], ["Febrero", "1,3 %", "3,0 %", "4,1 %"], ["Marzo", "1,9 %", "4,2 %", "—"], ["Abril", "2,0 %", "—", "—"]])
             + "<p>A la misma edad, marzo y abril son claramente peores que enero y febrero. Algo cambió en las colocaciones de marzo, como un canal, una campaña o el punto de corte, y se ve meses antes de que aparezca en la tasa de mora de toda la cartera.</p>"),
            ("Por qué es mejor que la mora de la cartera",
             "<p>La tasa de mora total mezcla créditos nuevos y antiguos: una cartera que crece rápido se ve más sana de lo que es, porque los créditos nuevos todavía no han tenido tiempo de atrasarse. El análisis de cosechas compara lo comparable, así separa el efecto del crecimiento de un cambio real en la calidad.</p>"),
            ("Las cosechas al construir un modelo",
             "<p>La misma idea sirve para validar: se entrena el modelo con cosechas antiguas y se prueba con las más recientes (prueba fuera de tiempo). Es lo más parecido a cómo se comportará el modelo una vez en producción.</p>"),
            ("Cómo ayuda Thorcast.AI",
             ul(["Al dividir los datos puedes elegir <strong>Date Vintages</strong>: el modelo se entrena con cosechas antiguas y se prueba con las más recientes, con una división por fecha guiada que muestra la densidad mensual.",
                 "<strong>Model Monitoring</strong> acepta una columna de fecha de cohorte para seguir el desempeño observado por cosecha, junto con el PSI del score y el Gini, el AUC y el KS observados.",
                 "Si las cosechas recientes empeoran, las capas de decisión muestran el efecto de mover el punto de corte en aprobaciones, riesgo e impacto económico."])),
        ],
        FAQ=[("¿Qué significa MOB (meses desde el desembolso)?", "Es el número de meses desde que se desembolsó el crédito. Las curvas de cosechas comparan cohortes al mismo MOB para no mezclar créditos nuevos y antiguos."),
             ("¿Qué evento conviene seguir en un análisis de cosechas?", "Depende del producto: 30 o más días de mora da una señal temprana; 90 o más días o el castigo están más cerca de la pérdida final. Muchos equipos siguen ambos."),
             ("¿En qué se diferencia de las tasas de rodamiento (roll rates)?", "El análisis de cosechas sigue cohortes de colocaciones en el tiempo; las tasas de rodamiento miden cómo pasan los saldos entre tramos de mora de un mes al siguiente. Responden preguntas distintas y se complementan.")],
        MORE=[("que-es-la-morosidad.html", "Qué es la morosidad y cómo predecirla"), ("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"),
              ("modelo-campeon-retador.html", "Champion–challenger"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="analise-de-safras-vintage.html", TERM="Análise de safras (vintage)",
        TITLE="Análise de safras (vintage) em risco de crédito: o que é e exemplo",
        DESC="O que é a análise de safras ou vintage, como construir a curva por meses desde a concessão, como comparar coortes de empréstimos e como ela ajuda a detectar cedo mudanças na qualidade.",
        SHORT="A análise de safras (vintage analysis) agrupa os empréstimos pelo mês (ou trimestre) em que foram concedidos, a safra, e acompanha a taxa de atraso ou de inadimplência de cada grupo à medida que envelhece, medida em meses desde a concessão (MOB, de months on book). Comparar safras na mesma idade mostra se o que foi concedido recentemente é melhor ou pior que o anterior.",
        SECTIONS=[
            ("Como a curva de safras é construída",
             ul(["Escolha a coorte: todos os empréstimos liberados no mesmo mês.",
                 "Escolha o evento: por exemplo 30 ou mais dias de atraso, 90 ou mais dias, ou baixa a prejuízo.",
                 "Para cada safra e cada mês desde a concessão, divida os empréstimos (ou saldos) que chegaram ao evento pelos empréstimos concedidos na safra.",
                 "Desenhe uma linha por safra, com os meses desde a concessão no eixo horizontal."])
             + FORMULA.format("Taxa da safra c no mês m = empréstimos de c que chegaram ao evento até o mês m ÷ empréstimos concedidos em c")),
            ("Exemplo resolvido (números ilustrativos)",
             "<p>Porcentagem acumulada de empréstimos que chegaram a 30 ou mais dias de atraso:</p>"
             + table(["Safra", "MOB 3", "MOB 6", "MOB 9"],
                     [["Janeiro", "1,2%", "2,8%", "3,9%"], ["Fevereiro", "1,3%", "3,0%", "4,1%"], ["Março", "1,9%", "4,2%", "—"], ["Abril", "2,0%", "—", "—"]])
             + "<p>Na mesma idade, março e abril são claramente piores que janeiro e fevereiro. Algo mudou nas concessões de março, como um canal, uma campanha ou o ponto de corte, e isso aparece meses antes de chegar à taxa de inadimplência da carteira toda.</p>"),
            ("Por que é melhor que a inadimplência da carteira",
             "<p>A taxa de inadimplência total mistura empréstimos novos e antigos: uma carteira que cresce rápido parece mais saudável do que é, porque os empréstimos novos ainda não tiveram tempo de atrasar. A análise de safras compara o que é comparável e separa o efeito do crescimento de uma mudança real na qualidade.</p>"),
            ("Safras na construção de um modelo",
             "<p>A mesma ideia serve para validar: treina-se o modelo com safras antigas e testa-se com as mais recentes (teste fora do tempo). É o mais próximo de como o modelo vai se comportar em produção.</p>"),
            ("Como a Thorcast.AI ajuda",
             ul(["Ao dividir os dados você pode escolher <strong>Date Vintages</strong>: o modelo treina com safras antigas e é testado com as mais recentes, com uma divisão por data guiada que mostra a densidade mensal.",
                 "<strong>Model Monitoring</strong> aceita uma coluna de data de coorte para acompanhar o desempenho observado por safra, junto com o PSI do score e o Gini, o AUC e o KS observados.",
                 "Se as safras recentes pioram, as camadas de decisão mostram o efeito de mover o ponto de corte em aprovações, risco e impacto econômico."])),
        ],
        FAQ=[("O que significa MOB (meses desde a concessão)?", "É o número de meses desde que o empréstimo foi liberado. As curvas de safras comparam coortes no mesmo MOB para não misturar empréstimos novos e antigos."),
             ("Qual evento acompanhar em uma análise de safras?", "Depende do produto: 30 ou mais dias de atraso dá um sinal precoce; 90 ou mais dias ou a baixa a prejuízo estão mais perto da perda final. Muitas equipes acompanham os dois."),
             ("Qual a diferença para as taxas de rolagem (roll rates)?", "A análise de safras acompanha coortes de concessões ao longo do tempo; as taxas de rolagem medem como os saldos passam entre faixas de atraso de um mês para o outro. Respondem perguntas diferentes e se complementam.")],
        MORE=[("o-que-e-inadimplencia.html", "O que é inadimplência e como prevê-la"), ("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"),
              ("modelo-campeao-desafiante.html", "Champion–challenger"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Champion-challenger
CHAMP = {
    "en": dict(
        FILE="champion-challenger.html", TERM="Champion–challenger",
        TITLE="Champion–challenger testing for credit and risk models",
        DESC="What a champion–challenger test is, how to compare a new model with the one in production on performance and economic impact, and how to decide when to replace it.",
        SHORT="Champion–challenger is the practice of comparing the model or strategy currently in use (the champion) with one or more alternatives (the challengers) under the same conditions, and replacing the champion only when a challenger shows a better result that matters to the business.",
        SECTIONS=[
            ("Two ways to run it",
             table(["Approach", "How it works", "When it fits"],
                   [["Offline comparison (backtest)", "Both models score the same historical applicants with known outcomes, and you compare ranking, bad rate at the cutoff and economic result.", "Before changing anything in production. Fast and without risk to customers."],
                    ["Live test (traffic split)", "A share of new applicants, for example 10% to 20%, is decided with the challenger and the rest with the champion.", "When you need proof in real conditions, such as a new policy or channel."]])),
            ("What to compare",
             ul(["<strong>Ranking power:</strong> Gini, KS and AUC on the same population.",
                 "<strong>Decision at the cutoff:</strong> approval rate and bad rate when both models approve the same number of applicants, and the swap set (who one approves and the other rejects).",
                 "<strong>Economic impact:</strong> margin, losses and net result in money, not only in model metrics.",
                 "<strong>Stability and explainability:</strong> PSI, and whether the main drivers make business sense."])),
            ("Worked example (illustrative figures)",
             table(["", "Champion", "Challenger"],
                   [["Gini on the same test set", "0.37", "0.50"], ["Bad rate at 60% approval", "8.1%", "6.4%"], ["Approval at the same 7% bad rate", "52%", "64%"]])
             + "<p>The challenger ranks better, so the business can approve more at the same risk or keep approvals and lower losses. The decision is taken on the money each option produces, not only on the Gini.</p>"),
            ("Good practice",
             ul(["Compare on the same population, the same period and the same definition of bad.",
                 "Fix the decision rule before looking at the results.",
                 "Check the swap set: it explains where the gain comes from.",
                 "Keep the comparison report as evidence for validation and audit."])),
            ("How Thorcast.AI helps",
             ul(["<strong>Champion–Challenger</strong> compares your current model, or the score you already use, with the models trained in Thorcast on the same data, and measures the economic impact of each one.",
                 "It calculates the result with the economics of your product: lump-sum and amortizing loans, fraud, lead qualification, propensity to buy and cross-sell, in your currency.",
                 "It produces a comparison report ready to share with risk committees and validators.",
                 "In a proof of concept you enrich a sample, train a challenger and compare it with your current score in about an hour."])),
        ],
        FAQ=[("What is a champion model?", "The model or strategy currently making decisions in production. A challenger replaces it only when it shows a better result that matters to the business."),
             ("How long should a live champion–challenger test run?", "Long enough for the outcome to mature: for an early signal such as 30+ days past due, usually several months of originations. An offline comparison on historical data gives an answer in hours."),
             ("Can I compare against a bureau score?", "Yes. Any score you already use can be the champion, as long as it is available for the same applicants and period as the challenger.")],
        MORE=[("how-to-run-a-champion-challenger-test.html", "How to run a champion–challenger test (step-by-step guide)"), ("population-stability-index.html", "Population Stability Index (PSI)"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"),
              ("reject-inference-analysis.html", "Reject inference analysis"), ("credit-decisioning-software.html", "Credit decisioning software"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="modelo-campeon-retador.html", TERM="Champion–challenger (modelo campeón y retador)",
        TITLE="Champion–challenger: cómo comparar modelos de crédito y riesgo",
        DESC="Qué es una prueba champion–challenger (campeón y retador), cómo comparar un modelo nuevo con el que está en producción por desempeño e impacto económico, y cómo decidir cuándo reemplazarlo.",
        SHORT="Champion–challenger (campeón y retador) es la práctica de comparar el modelo o la estrategia que se usa hoy (el campeón) con una o más alternativas (los retadores) en las mismas condiciones, y reemplazar al campeón solo cuando un retador muestra un mejor resultado que importa al negocio.",
        SECTIONS=[
            ("Dos formas de hacerlo",
             table(["Enfoque", "Cómo funciona", "Cuándo calza"],
                   [["Comparación sobre datos históricos (backtest)", "Ambos modelos puntúan a los mismos solicitantes históricos con resultado conocido y se compara el ordenamiento, la tasa de malos en el corte y el resultado económico.", "Antes de cambiar algo en producción. Rápido y sin riesgo para los clientes."],
                    ["Prueba en vivo (división del flujo)", "Una parte de los nuevos solicitantes, por ejemplo del 10 % al 20 %, se decide con el retador y el resto con el campeón.", "Cuando necesitas evidencia en condiciones reales, como una política o un canal nuevos."]])),
            ("Qué comparar",
             ul(["<strong>Poder de ordenamiento:</strong> Gini, KS y AUC sobre la misma población.",
                 "<strong>Decisión en el corte:</strong> tasa de aprobación y tasa de malos cuando ambos modelos aprueban la misma cantidad de solicitantes, y el swap set (a quién aprueba uno y rechaza el otro).",
                 "<strong>Impacto económico:</strong> margen, pérdidas y resultado neto en dinero, no solo en métricas del modelo.",
                 "<strong>Estabilidad y explicabilidad:</strong> PSI y si las variables principales tienen sentido de negocio."])),
            ("Ejemplo resuelto (cifras ilustrativas)",
             table(["", "Campeón", "Retador"],
                   [["Gini sobre el mismo conjunto de prueba", "0,37", "0,50"], ["Tasa de malos con 60 % de aprobación", "8,1 %", "6,4 %"], ["Aprobación con la misma tasa de malos de 7 %", "52 %", "64 %"]])
             + "<p>El retador ordena mejor, así el negocio puede aprobar más con el mismo riesgo o mantener las aprobaciones y bajar las pérdidas. La decisión se toma por el dinero que produce cada opción, no solo por el Gini.</p>"),
            ("Buenas prácticas",
             ul(["Compara sobre la misma población, el mismo período y la misma definición de malo.",
                 "Fija la regla de decisión antes de mirar los resultados.",
                 "Revisa el swap set: explica de dónde viene la ganancia.",
                 "Guarda el reporte de la comparación como evidencia para validación y auditoría."])),
            ("Cómo ayuda Thorcast.AI",
             ul(["<strong>Champion–Challenger</strong> compara tu modelo actual, o el score que ya usas, con los modelos entrenados en Thorcast sobre los mismos datos, y mide el impacto económico de cada uno.",
                 "Calcula el resultado con la economía de tu producto: créditos de pago único y en cuotas, fraude, calificación de leads, propensión de compra y venta cruzada, en tu moneda.",
                 "Genera un reporte de la comparación listo para compartir con comités de riesgo y validadores.",
                 "En una prueba de concepto enriqueces una muestra, entrenas un retador y lo comparas con tu score actual en alrededor de una hora."])),
        ],
        FAQ=[("¿Qué es un modelo campeón?", "El modelo o la estrategia que hoy toma las decisiones en producción. Un retador lo reemplaza solo cuando muestra un mejor resultado que importa al negocio."),
             ("¿Cuánto debe durar una prueba champion–challenger en vivo?", "Lo necesario para que madure el resultado: con una señal temprana como 30 o más días de mora, normalmente varios meses de colocaciones. Una comparación sobre datos históricos da una respuesta en horas."),
             ("¿Puedo comparar contra un score de buró?", "Sí. Cualquier score que ya uses puede ser el campeón, siempre que esté disponible para los mismos solicitantes y el mismo período que el retador.")],
        MORE=[("como-hacer-una-prueba-champion-challenger.html", "Cómo hacer una prueba champion–challenger (guía paso a paso)"), ("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"),
              ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados"), ("software-decision-de-credito.html", "Software de decisión de crédito"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="modelo-campeao-desafiante.html", TERM="Champion–challenger (modelo campeão e desafiante)",
        TITLE="Champion–challenger: como comparar modelos de crédito e risco",
        DESC="O que é um teste champion–challenger (campeão e desafiante), como comparar um modelo novo com o que está em produção por desempenho e impacto econômico, e como decidir quando substituí-lo.",
        SHORT="Champion–challenger (campeão e desafiante) é a prática de comparar o modelo ou a estratégia usada hoje (o campeão) com uma ou mais alternativas (os desafiantes) nas mesmas condições, e substituir o campeão só quando um desafiante mostra um resultado melhor que importa para o negócio.",
        SECTIONS=[
            ("Duas formas de fazer",
             table(["Abordagem", "Como funciona", "Quando se encaixa"],
                   [["Comparação em dados históricos (backtest)", "Os dois modelos pontuam os mesmos proponentes históricos com resultado conhecido e compara-se a ordenação, a taxa de maus no corte e o resultado econômico.", "Antes de mudar algo em produção. Rápido e sem risco para os clientes."],
                    ["Teste ao vivo (divisão do fluxo)", "Uma parte dos novos proponentes, por exemplo de 10% a 20%, é decidida com o desafiante e o resto com o campeão.", "Quando você precisa de evidência em condições reais, como uma política ou um canal novos."]])),
            ("O que comparar",
             ul(["<strong>Poder de ordenação:</strong> Gini, KS e AUC na mesma população.",
                 "<strong>Decisão no corte:</strong> taxa de aprovação e taxa de maus quando os dois modelos aprovam a mesma quantidade de proponentes, e o swap set (quem um aprova e o outro recusa).",
                 "<strong>Impacto econômico:</strong> margem, perdas e resultado líquido em dinheiro, não só em métricas do modelo.",
                 "<strong>Estabilidade e explicabilidade:</strong> PSI e se as variáveis principais fazem sentido para o negócio."])),
            ("Exemplo resolvido (números ilustrativos)",
             table(["", "Campeão", "Desafiante"],
                   [["Gini no mesmo conjunto de teste", "0,37", "0,50"], ["Taxa de maus com 60% de aprovação", "8,1%", "6,4%"], ["Aprovação com a mesma taxa de maus de 7%", "52%", "64%"]])
             + "<p>O desafiante ordena melhor, então o negócio pode aprovar mais com o mesmo risco ou manter as aprovações e reduzir as perdas. A decisão é tomada pelo dinheiro que cada opção gera, não só pelo Gini.</p>"),
            ("Boas práticas",
             ul(["Compare na mesma população, no mesmo período e com a mesma definição de mau.",
                 "Fixe a regra de decisão antes de olhar os resultados.",
                 "Revise o swap set: ele explica de onde vem o ganho.",
                 "Guarde o relatório da comparação como evidência para validação e auditoria."])),
            ("Como a Thorcast.AI ajuda",
             ul(["<strong>Champion–Challenger</strong> compara o seu modelo atual, ou o score que você já usa, com os modelos treinados na Thorcast sobre os mesmos dados, e mede o impacto econômico de cada um.",
                 "Calcula o resultado com a economia do seu produto: empréstimos de pagamento único e parcelados, fraude, qualificação de leads, propensão de compra e venda cruzada, na sua moeda.",
                 "Gera um relatório da comparação pronto para compartilhar com comitês de risco e validadores.",
                 "Em uma prova de conceito você enriquece uma amostra, treina um desafiante e o compara com o seu score atual em cerca de uma hora."])),
        ],
        FAQ=[("O que é um modelo campeão?", "O modelo ou a estratégia que hoje toma as decisões em produção. Um desafiante o substitui só quando mostra um resultado melhor que importa para o negócio."),
             ("Quanto tempo deve durar um teste champion–challenger ao vivo?", "O necessário para o resultado amadurecer: com um sinal precoce como 30 ou mais dias de atraso, normalmente vários meses de concessões. Uma comparação em dados históricos dá uma resposta em horas."),
             ("Posso comparar com um score de bureau?", "Sim. Qualquer score que você já usa pode ser o campeão, desde que esteja disponível para os mesmos proponentes e o mesmo período do desafiante.")],
        MORE=[("como-fazer-um-teste-champion-challenger.html", "Como fazer um teste champion–challenger (guia passo a passo)"), ("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"),
              ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"), ("software-de-decisao-de-credito.html", "Software de decisão de crédito"), ("glossario.html", "Glossário completo")]),
}


# ---------------------------------------------------------------- Credit risk model
RISKMODEL = {
    "en": dict(
        FILE="credit-risk-model.html", TERM="Credit risk model",
        TITLE="Credit risk model: what it is, PD, LGD, EAD and how it is built",
        DESC="What a credit risk model is, the difference between PD, LGD and EAD, the main model types (application, behavioral, collections), how one is built and validated, and how it drives lending decisions.",
        SHORT="A credit risk model estimates how likely a borrower is to fail to repay, and how much would be lost if that happens. Its output, usually a score or a probability of default (PD), is what lenders use to approve, price, set limits and manage collections.",
        SECTIONS=[
            ("PD, LGD and EAD",
             table(["Component", "Question it answers", "Typical output"],
                   [["PD: probability of default", "How likely is this borrower to default within a horizon, often 12 months?", "A probability or a score"],
                    ["LGD: loss given default", "If they default, what share of the exposure is lost after recoveries?", "A percentage"],
                    ["EAD: exposure at default", "How much will be owed at the moment of default?", "An amount"]])
             + FORMULA.format("Expected loss = PD × LGD × EAD")
             + "<p><strong>Example (illustrative figures):</strong> a loan with a PD of 4%, an LGD of 45% and an EAD of 10,000 has an expected loss of 0.04 × 0.45 × 10,000 = 180. Summed over the portfolio, this figure feeds pricing and provisions.</p>"),
            ("Main types of credit risk models",
             ul(["<strong>Application (origination) scoring:</strong> decides whom to approve, using the application, the bureau and alternative data.",
                 "<strong>Behavioral scoring:</strong> updates the risk of existing customers from how they use and repay their products; it drives limit increases and cross-sell.",
                 "<strong>Collections models:</strong> rank overdue accounts by propensity to pay, so the team calls first where it recovers more.",
                 "<strong>LGD and EAD models:</strong> estimate loss severity and exposure, mainly for provisions and capital."])),
            ("How a credit risk model is built",
             ul(["Define the target: for example 90+ days past due within 12 months, on loans with enough time on book.",
                 "Prepare the data: one row per application at the moment of the decision, with no information from the future (no leakage).",
                 "Split out of time: train on older vintages, test on the most recent.",
                 "Train and compare algorithms: logistic regression scorecards with WoE, gradient boosting and others.",
                 "Validate: ranking (Gini, KS, AUC), calibration, stability (PSI) and explainability.",
                 "Turn the score into a decision: a cutoff and decision layers, with the economic impact of each option.",
                 "Monitor and challenge: track PSI and performance, and compare new challengers against the champion."])),
            ("How Thorcast.AI helps",
             ul(["NORA, the data preparation agent, cleans and normalizes the data, and the Data Enrichment Network adds alternative data from an email, a phone or an address.",
                 "MJÖ plans the preprocessing, recommends variables, trains and compares several algorithms and presents the champion with Gini, KS and ROC, plus plain-language explanations and audit-ready reports.",
                 "Decision layers show approval, risk and economic impact for every cutoff; Champion–Challenger compares the new model with your current score.",
                 "Model Monitoring tracks PSI and observed performance; data preparation, training and scoring can run on your own infrastructure, so sensitive data can stay there."])),
        ],
        FAQ=[("What is the difference between a credit score and a credit risk model?", "The model is the method that estimates risk; the score is its output for each borrower. A bureau score is a generic model's output, while an in-house model is built on the lender's own customers and products."),
             ("Which metrics are used to evaluate a credit risk model?", "Gini, KS and AUC for ranking power, calibration to check that predicted and observed default rates match, PSI for stability, and the approval and bad rate at the chosen cutoff."),
             ("How often should a credit risk model be updated?", "When monitoring shows a material shift (for example a PSI above 0.25) or a drop in performance, or when the product, channel or policy changes. Many lenders review their models at least once a year.")],
        MORE=[("population-stability-index.html", "Population Stability Index (PSI)"), ("weight-of-evidence.html", "Weight of evidence (WoE) and information value"),
              ("alternative-data-credit-scoring.html", "Alternative data credit scoring"), ("ai-credit-scoring.html", "AI credit scoring"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="modelo-de-riesgo-de-credito.html", TERM="Modelo de riesgo de crédito",
        TITLE="Modelo de riesgo de crédito: qué es, PD, LGD, EAD y cómo se construye",
        DESC="Qué es un modelo de riesgo de crédito, la diferencia entre PD, LGD y EAD, los tipos de modelo (originación, comportamiento, cobranza), cómo se construye y valida, y cómo guía las decisiones de crédito.",
        SHORT="Un modelo de riesgo de crédito estima qué tan probable es que un deudor no pague y cuánto se perdería si eso ocurre. Su resultado, normalmente un score o una probabilidad de incumplimiento (PD), es lo que usan los prestamistas para aprobar, fijar precio y cupo, y gestionar la cobranza.",
        SECTIONS=[
            ("PD, LGD y EAD",
             table(["Componente", "Qué pregunta responde", "Resultado típico"],
                   [["PD: probabilidad de incumplimiento", "¿Qué tan probable es que este deudor caiga en incumplimiento en un horizonte, a menudo 12 meses?", "Una probabilidad o un score"],
                    ["LGD: pérdida dado el incumplimiento", "Si incumple, ¿qué parte de la exposición se pierde después de las recuperaciones?", "Un porcentaje"],
                    ["EAD: exposición al incumplimiento", "¿Cuánto deberá en el momento del incumplimiento?", "Un monto"]])
             + FORMULA.format("Pérdida esperada = PD × LGD × EAD")
             + "<p><strong>Ejemplo (cifras ilustrativas):</strong> un crédito con PD de 4 %, LGD de 45 % y EAD de 10.000 tiene una pérdida esperada de 0,04 × 0,45 × 10.000 = 180. Sumada en toda la cartera, esta cifra alimenta el precio y las provisiones.</p>"),
            ("Tipos principales de modelos de riesgo de crédito",
             ul(["<strong>Scoring de originación (admisión):</strong> decide a quién aprobar con la solicitud, el buró y datos alternativos.",
                 "<strong>Scoring de comportamiento:</strong> actualiza el riesgo de los clientes actuales según cómo usan y pagan sus productos; guía los aumentos de cupo y la venta cruzada.",
                 "<strong>Modelos de cobranza:</strong> ordenan las cuentas atrasadas por propensión a pagar, para que el equipo llame primero donde recupera más.",
                 "<strong>Modelos de LGD y EAD:</strong> estiman la severidad de la pérdida y la exposición, sobre todo para provisiones y capital."])),
            ("Cómo se construye un modelo de riesgo de crédito",
             ul(["Define el objetivo: por ejemplo 90 o más días de mora dentro de 12 meses, en créditos con suficiente antigüedad.",
                 "Prepara los datos: una fila por solicitud en el momento de la decisión, sin información del futuro (sin fuga).",
                 "Divide en el tiempo: entrena con cosechas antiguas y prueba con las más recientes.",
                 "Entrena y compara algoritmos: scorecards de regresión logística con WoE, gradient boosting y otros.",
                 "Valida: ordenamiento (Gini, KS, AUC), calibración, estabilidad (PSI) y explicabilidad.",
                 "Convierte el score en una decisión: un punto de corte y capas de decisión, con el impacto económico de cada opción.",
                 "Monitorea y desafía: sigue el PSI y el desempeño, y compara nuevos retadores contra el campeón."])),
            ("Cómo ayuda Thorcast.AI",
             ul(["NORA, el agente de preparación de datos, limpia y normaliza los datos, y la red de enriquecimiento agrega datos alternativos a partir de un email, un teléfono o una dirección.",
                 "MJÖ planifica el preprocesamiento, recomienda variables, entrena y compara varios algoritmos y presenta al campeón con Gini, KS y curva ROC, más explicaciones en lenguaje claro y reportes listos para auditoría.",
                 "Las capas de decisión muestran aprobación, riesgo e impacto económico para cada punto de corte; Champion–Challenger compara el modelo nuevo con tu score actual.",
                 "Model Monitoring sigue el PSI y el desempeño observado; la preparación de datos, el entrenamiento y el scoring pueden correr en tu propia infraestructura, para que los datos sensibles se queden ahí."])),
        ],
        FAQ=[("¿Qué diferencia hay entre un score de crédito y un modelo de riesgo de crédito?", "El modelo es el método que estima el riesgo; el score es su resultado para cada deudor. Un score de buró es el resultado de un modelo genérico, mientras que un modelo propio se construye con los clientes y productos de cada prestamista."),
             ("¿Con qué métricas se evalúa un modelo de riesgo de crédito?", "Gini, KS y AUC para el poder de ordenamiento, calibración para verificar que la mora predicha y la observada coincidan, PSI para la estabilidad, y la aprobación y la tasa de malos en el punto de corte elegido."),
             ("¿Cada cuánto conviene actualizar un modelo de riesgo de crédito?", "Cuando el monitoreo muestra un cambio importante (por ejemplo un PSI sobre 0,25) o una caída del desempeño, o cuando cambian el producto, el canal o la política. Muchos prestamistas revisan sus modelos al menos una vez al año.")],
        MORE=[("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"), ("peso-de-la-evidencia-woe.html", "Peso de la evidencia (WoE) y valor de información"),
              ("datos-alternativos-scoring-crediticio.html", "Datos alternativos para scoring crediticio"), ("scoring-crediticio-ia.html", "Scoring crediticio con IA"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="modelo-de-risco-de-credito.html", TERM="Modelo de risco de crédito",
        TITLE="Modelo de risco de crédito: o que é, PD, LGD, EAD e como é construído",
        DESC="O que é um modelo de risco de crédito, a diferença entre PD, LGD e EAD, os tipos de modelo (concessão, comportamento, cobrança), como é construído e validado, e como orienta as decisões de crédito.",
        SHORT="Um modelo de risco de crédito estima a probabilidade de um tomador não pagar e quanto se perderia se isso acontecer. O resultado, normalmente um score ou uma probabilidade de inadimplência (PD), é o que os credores usam para aprovar, precificar, definir limites e gerir a cobrança.",
        SECTIONS=[
            ("PD, LGD e EAD",
             table(["Componente", "Que pergunta responde", "Resultado típico"],
                   [["PD: probabilidade de inadimplência", "Qual a probabilidade de este tomador ficar inadimplente em um horizonte, muitas vezes 12 meses?", "Uma probabilidade ou um score"],
                    ["LGD: perda dada a inadimplência", "Se ficar inadimplente, que parte da exposição se perde depois das recuperações?", "Uma porcentagem"],
                    ["EAD: exposição na inadimplência", "Quanto estará devendo no momento da inadimplência?", "Um valor"]])
             + FORMULA.format("Perda esperada = PD × LGD × EAD")
             + "<p><strong>Exemplo (números ilustrativos):</strong> um empréstimo com PD de 4%, LGD de 45% e EAD de 10.000 tem perda esperada de 0,04 × 0,45 × 10.000 = 180. Somado na carteira, esse número alimenta o preço e as provisões.</p>"),
            ("Principais tipos de modelos de risco de crédito",
             ul(["<strong>Score de concessão:</strong> decide quem aprovar com a proposta, o bureau e dados alternativos.",
                 "<strong>Score comportamental:</strong> atualiza o risco dos clientes atuais pelo uso e pagamento dos produtos; orienta aumentos de limite e venda cruzada.",
                 "<strong>Modelos de cobrança:</strong> ordenam as contas em atraso por propensão a pagar, para a equipe ligar primeiro onde recupera mais.",
                 "<strong>Modelos de LGD e EAD:</strong> estimam a severidade da perda e a exposição, principalmente para provisões e capital."])),
            ("Como um modelo de risco de crédito é construído",
             ul(["Defina o alvo: por exemplo 90 ou mais dias de atraso em 12 meses, em empréstimos com tempo suficiente de carteira.",
                 "Prepare os dados: uma linha por proposta no momento da decisão, sem informação do futuro (sem vazamento).",
                 "Divida no tempo: treine com safras antigas e teste com as mais recentes.",
                 "Treine e compare algoritmos: scorecards de regressão logística com WoE, gradient boosting e outros.",
                 "Valide: ordenação (Gini, KS, AUC), calibração, estabilidade (PSI) e explicabilidade.",
                 "Transforme o score em decisão: um ponto de corte e camadas de decisão, com o impacto econômico de cada opção.",
                 "Monitore e desafie: acompanhe o PSI e o desempenho, e compare novos desafiantes com o campeão."])),
            ("Como a Thorcast.AI ajuda",
             ul(["NORA, o agente de preparação de dados, limpa e normaliza os dados, e a rede de enriquecimento soma dados alternativos a partir de um e-mail, um telefone ou um endereço.",
                 "O MJÖ planeja o pré-processamento, recomenda variáveis, treina e compara vários algoritmos e apresenta o campeão com Gini, KS e curva ROC, além de explicações em linguagem clara e relatórios prontos para auditoria.",
                 "As camadas de decisão mostram aprovação, risco e impacto econômico para cada ponto de corte; o Champion–Challenger compara o modelo novo com o seu score atual.",
                 "O Model Monitoring acompanha o PSI e o desempenho observado; a preparação de dados, o treinamento e o scoring podem rodar na sua própria infraestrutura, para que os dados sensíveis fiquem lá."])),
        ],
        FAQ=[("Qual a diferença entre um score de crédito e um modelo de risco de crédito?", "O modelo é o método que estima o risco; o score é o resultado para cada tomador. Um score de bureau é o resultado de um modelo genérico, enquanto um modelo próprio é construído com os clientes e produtos de cada credor."),
             ("Quais métricas avaliam um modelo de risco de crédito?", "Gini, KS e AUC para o poder de ordenação, calibração para verificar se a inadimplência prevista e a observada batem, PSI para a estabilidade, e a aprovação e a taxa de maus no ponto de corte escolhido."),
             ("Com que frequência atualizar um modelo de risco de crédito?", "Quando o monitoramento mostra uma mudança relevante (por exemplo um PSI acima de 0,25) ou queda de desempenho, ou quando mudam o produto, o canal ou a política. Muitos credores revisam seus modelos pelo menos uma vez por ano.")],
        MORE=[("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"), ("peso-da-evidencia-woe.html", "Peso da evidência (WoE) e valor de informação"),
              ("dados-alternativos-credit-scoring.html", "Dados alternativos para credit scoring"), ("credit-scoring-com-ia.html", "Credit scoring com IA"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Alternative data credit scoring
ALTDATA = {
    "en": dict(
        FILE="alternative-data-credit-scoring.html", TERM="Alternative data credit scoring",
        TITLE="Alternative Data Credit Scoring: How It Works",
        DESC="How alternative data credit scoring works, which data sources it uses, how it scores thin-file customers and good practice for consent and fairness.",
        SHORT="Alternative data credit scoring adds information beyond the traditional credit bureau, such as digital, contact, location or transactional signals, to a credit risk model. It helps lenders assess thin-file and new-to-credit applicants and sharpens the risk ranking of customers the bureau already knows.",
        SECTIONS=[
            ("Common types of alternative data",
             table(["Family", "Examples", "What it adds"],
                   [["Contact data quality", "Whether an email or phone is valid, its age and carrier", "Consistency and stability of the applicant's identity"],
                    ["Digital footprint", "Which types of platforms an email or phone is linked to", "Signals for people with little or no credit history"],
                    ["Location", "Area profile, points of interest and access around an address", "Context of where the person lives or the business operates"],
                    ["Transactional and payments", "Account flows, bill and utility payments, when the customer shares them", "Capacity and payment habits"]])),
            ("Why lenders use it",
             ul(["<strong>Thin-file and new-to-credit customers:</strong> people with little bureau history can be ranked on other evidence instead of being declined by default.",
                 "<strong>Better ranking for everyone:</strong> new signals often add lift on top of the bureau, so the same approval rate comes with fewer bad loans.",
                 "<strong>Earlier signals:</strong> some sources update faster than bureau records.",
                 "<strong>Fewer manual reviews:</strong> more applicants get a confident automatic decision."])),
            ("How to measure its value",
             "<p>The value of alternative data is measured, not assumed: train a challenger with the new signals and compare it with the current model on the same population.</p>"
             + ul(["Gini and KS overall and, above all, in the thin-file segment.",
                   "Approval and bad rate at the same cutoff, and the swap set.",
                   "Economic impact: more good loans approved and losses avoided, net of the cost of the data.",
                   "Stability over time (PSI) before putting the signals into production."])),
            ("Good practice",
             ul(["Use data obtained lawfully and with the consent your market requires.",
                 "Check fairness: the model should not act as a proxy for protected characteristics.",
                 "Keep every variable explainable, so adverse decisions can be justified to the customer and the regulator.",
                 "Enrich at the moment of the decision, with the same sources you will use in production."])),
            ("Using alternative data in underwriting",
             "<p>In underwriting, alternative data enters at the moment of the decision. Lenders usually deliver it in one of two ways:</p>"
             + ul(["<strong>At application time:</strong> the origination system sends the applicant's keys (email, phone, address) to an alternative credit scoring API and receives the signals or the score in seconds.",
                   "<strong>In batches:</strong> a list of customers or prospects is enriched and scored at once, for pre-approved offers, limit increases or portfolio reviews."])
             + "<p>Either way, the score feeds a decision layer: a cutoff, or rules by segment, that turns risk into approve, review or decline.</p>"),
            ("How Thorcast.AI helps",
             ul(["Every record already has a key (an email, a phone, an address) and the Data Enrichment Network turns it into model-ready signals: more than 3,000 data points condensed into 261 signals.",
                 "You choose which families to add: Core Signals (area profile and essential email and phone attributes), Deep Signals (the digital footprint behind an email or phone), Geo Intelligence and Credit Bureau.",
                 "In a proof of concept you enrich a sample, train a challenger and measure in about an hour how much your current score improves, with Champion–Challenger and its economic impact.",
                 "MJÖ explains each variable in plain language and generates audit-ready reports; data preparation, training and scoring can run on your own infrastructure, so sensitive data can stay there."])),
        ],
        FAQ=[("What is a thin-file customer?", "An applicant with little or no credit history at the bureau, such as a young adult, a recent immigrant or someone who has always paid in cash. Traditional scores cannot rank them well."),
             ("Does alternative data replace the credit bureau?", "No. It usually complements the bureau: the bureau remains the strongest source where it has history, and alternative data adds signals where the bureau sees little or nothing."),
             ("Is alternative data credit scoring explainable?", "Yes, when each signal has a clear meaning and the model reports which variables drove each decision. That is what lets the lender explain a decline to the customer and the regulator.")],
        MORE=[("thin-file-credit-scoring.html", "Thin-file credit scoring: step-by-step guide"), ("credit-risk-model.html", "Credit risk model"), ("champion-challenger.html", "Champion–challenger"),
              ("reject-inference-analysis.html", "Reject inference analysis"), ("ai-credit-scoring.html", "AI credit scoring"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="datos-alternativos-scoring-crediticio.html", TERM="Datos alternativos para scoring crediticio",
        TITLE="Scoring crediticio con datos alternativos",
        DESC="Cómo funciona el scoring crediticio con datos alternativos, qué fuentes usa, cómo evalúa a clientes sin historial y buenas prácticas de consentimiento.",
        SHORT="El scoring crediticio con datos alternativos suma a un modelo de riesgo información que va más allá del buró tradicional, como señales digitales, de contacto, de ubicación o transaccionales. Ayuda a evaluar a solicitantes sin historial o nuevos al crédito y afina el ordenamiento de los clientes que el buró ya conoce.",
        SECTIONS=[
            ("Tipos comunes de datos alternativos",
             table(["Familia", "Ejemplos", "Qué aporta"],
                   [["Calidad del contacto", "Si un email o un teléfono es válido, su antigüedad y su operador", "Consistencia y estabilidad de la identidad del solicitante"],
                    ["Huella digital", "A qué tipos de plataformas está vinculado un email o un teléfono", "Señales para personas con poco o ningún historial crediticio"],
                    ["Ubicación", "Perfil del área, puntos de interés y accesos alrededor de una dirección", "Contexto de dónde vive la persona u opera el negocio"],
                    ["Transacciones y pagos", "Flujos de cuenta y pagos de cuentas y servicios, cuando el cliente los comparte", "Capacidad y hábitos de pago"]])),
            ("Por qué los usan los prestamistas",
             ul(["<strong>Clientes sin historial o nuevos al crédito:</strong> las personas con poco historial en el buró pueden evaluarse con otra evidencia en vez de rechazarse por defecto.",
                 "<strong>Mejor ordenamiento para todos:</strong> las señales nuevas suelen sumar poder sobre el buró, así la misma tasa de aprobación viene con menos créditos malos.",
                 "<strong>Señales más tempranas:</strong> algunas fuentes se actualizan más rápido que los registros del buró.",
                 "<strong>Menos revisiones manuales:</strong> más solicitantes reciben una decisión automática con confianza."])),
            ("Cómo medir su valor",
             "<p>El valor de los datos alternativos se mide, no se supone: entrena un retador con las señales nuevas y compáralo con el modelo actual sobre la misma población.</p>"
             + ul(["Gini y KS en total y, sobre todo, en el segmento sin historial.",
                   "Aprobación y tasa de malos con el mismo punto de corte, y el swap set.",
                   "Impacto económico: más créditos buenos aprobados y pérdidas evitadas, descontado el costo de los datos.",
                   "Estabilidad en el tiempo (PSI) antes de llevar las señales a producción."])),
            ("Buenas prácticas",
             ul(["Usa datos obtenidos de forma lícita y con el consentimiento que exige tu mercado.",
                 "Revisa la equidad: el modelo no debe actuar como sustituto de características protegidas.",
                 "Mantén cada variable explicable, para poder justificar ante el cliente y el regulador una decisión negativa.",
                 "Enriquece en el momento de la decisión, con las mismas fuentes que usarás en producción."])),
            ("Datos alternativos en la originación",
             "<p>En la originación, los datos alternativos entran en el momento de la decisión. Normalmente se entregan de una de dos formas:</p>"
             + ul(["<strong>En la solicitud:</strong> el sistema de originación envía las llaves del solicitante (email, teléfono, dirección) a una API de scoring con datos alternativos y recibe las señales o el score en segundos.",
                   "<strong>En lotes:</strong> una lista de clientes o prospectos se enriquece y se puntúa de una vez, para ofertas preaprobadas, aumentos de cupo o revisiones de cartera."])
             + "<p>En ambos casos el score alimenta una capa de decisión: un punto de corte, o reglas por segmento, que convierte el riesgo en aprobar, revisar o rechazar.</p>"),
            ("Cómo ayuda Thorcast.AI",
             ul(["Cada registro ya tiene una llave (un email, un teléfono, una dirección) y la red de enriquecimiento la convierte en señales listas para el modelo: más de 3.000 data points condensados en 261 señales.",
                 "Tú eliges qué familias agregar: Core Signals (perfil del área y atributos esenciales del email y el teléfono), Deep Signals (la huella digital detrás de un email o un teléfono), Geo Intelligence y Credit Bureau.",
                 "En una prueba de concepto enriqueces una muestra, entrenas un retador y mides en alrededor de una hora cuánto mejora tu score actual, con Champion–Challenger y su impacto económico.",
                 "MJÖ explica cada variable en lenguaje claro y genera reportes listos para auditoría; la preparación de datos, el entrenamiento y el scoring pueden correr en tu propia infraestructura, para que los datos sensibles se queden ahí."])),
        ],
        FAQ=[("¿Qué es un cliente sin historial (thin-file)?", "Un solicitante con poco o ningún historial crediticio en el buró, como un adulto joven, un inmigrante reciente o alguien que siempre ha pagado en efectivo. Los scores tradicionales no logran ordenarlo bien."),
             ("¿Los datos alternativos reemplazan al buró?", "No. Normalmente lo complementan: el buró sigue siendo la fuente más fuerte donde tiene historial, y los datos alternativos suman señales donde el buró ve poco o nada."),
             ("¿El scoring con datos alternativos es explicable?", "Sí, cuando cada señal tiene un significado claro y el modelo informa qué variables pesaron en cada decisión. Eso es lo que permite explicar un rechazo al cliente y al regulador.")],
        MORE=[("scoring-clientes-sin-historial-crediticio.html", "Scoring para clientes sin historial crediticio: guía paso a paso"), ("modelo-de-riesgo-de-credito.html", "Modelo de riesgo de crédito"), ("modelo-campeon-retador.html", "Champion–challenger"),
              ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados"), ("scoring-crediticio-ia.html", "Scoring crediticio con IA"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="dados-alternativos-credit-scoring.html", TERM="Dados alternativos para credit scoring",
        TITLE="Credit scoring com dados alternativos",
        DESC="Como funciona o credit scoring com dados alternativos, que fontes usa, como avalia clientes sem histórico e boas práticas de consentimento.",
        SHORT="O credit scoring com dados alternativos soma a um modelo de risco informações além do bureau tradicional, como sinais digitais, de contato, de localização ou transacionais. Ajuda a avaliar proponentes sem histórico ou novos no crédito e refina a ordenação dos clientes que o bureau já conhece.",
        SECTIONS=[
            ("Tipos comuns de dados alternativos",
             table(["Família", "Exemplos", "O que agrega"],
                   [["Qualidade do contato", "Se um e-mail ou telefone é válido, sua idade e operadora", "Consistência e estabilidade da identidade do proponente"],
                    ["Pegada digital", "A que tipos de plataformas um e-mail ou telefone está vinculado", "Sinais para pessoas com pouco ou nenhum histórico de crédito"],
                    ["Localização", "Perfil da região, pontos de interesse e acessos ao redor de um endereço", "Contexto de onde a pessoa mora ou o negócio opera"],
                    ["Transações e pagamentos", "Fluxos de conta e pagamentos de contas e serviços, quando o cliente os compartilha", "Capacidade e hábitos de pagamento"]])),
            ("Por que os credores usam",
             ul(["<strong>Clientes sem histórico ou novos no crédito:</strong> pessoas com pouco histórico no bureau podem ser avaliadas por outra evidência em vez de serem recusadas por padrão.",
                 "<strong>Melhor ordenação para todos:</strong> os sinais novos costumam somar poder ao bureau, então a mesma taxa de aprovação vem com menos empréstimos ruins.",
                 "<strong>Sinais mais cedo:</strong> algumas fontes se atualizam mais rápido que os registros do bureau.",
                 "<strong>Menos revisões manuais:</strong> mais proponentes recebem uma decisão automática com confiança."])),
            ("Como medir o valor",
             "<p>O valor dos dados alternativos se mede, não se supõe: treine um desafiante com os sinais novos e compare-o com o modelo atual na mesma população.</p>"
             + ul(["Gini e KS no total e, principalmente, no segmento sem histórico.",
                   "Aprovação e taxa de maus com o mesmo ponto de corte, e o swap set.",
                   "Impacto econômico: mais empréstimos bons aprovados e perdas evitadas, descontado o custo dos dados.",
                   "Estabilidade no tempo (PSI) antes de levar os sinais para produção."])),
            ("Boas práticas",
             ul(["Use dados obtidos de forma lícita e com o consentimento que o seu mercado exige.",
                 "Verifique a equidade: o modelo não deve funcionar como substituto de características protegidas.",
                 "Mantenha cada variável explicável, para justificar ao cliente e ao regulador uma decisão negativa.",
                 "Enriqueça no momento da decisão, com as mesmas fontes que usará em produção."])),
            ("Dados alternativos na concessão",
             "<p>Na concessão de crédito, os dados alternativos entram no momento da decisão. Normalmente são entregues de uma de duas formas:</p>"
             + ul(["<strong>Na proposta:</strong> o sistema de originação envia as chaves do proponente (e-mail, telefone, endereço) a uma API de credit scoring com dados alternativos e recebe os sinais ou o score em segundos.",
                   "<strong>Em lotes:</strong> uma lista de clientes ou prospects é enriquecida e pontuada de uma vez, para ofertas pré-aprovadas, aumentos de limite ou revisões de carteira."])
             + "<p>Nos dois casos o score alimenta uma camada de decisão: um ponto de corte, ou regras por segmento, que transforma o risco em aprovar, revisar ou recusar.</p>"),
            ("Como a Thorcast.AI ajuda",
             ul(["Cada registro já tem uma chave (um e-mail, um telefone, um endereço) e a rede de enriquecimento a transforma em sinais prontos para o modelo: mais de 3.000 data points condensados em 261 sinais.",
                 "Você escolhe quais famílias somar: Core Signals (perfil da região e atributos essenciais do e-mail e do telefone), Deep Signals (a pegada digital por trás de um e-mail ou telefone), Geo Intelligence e Credit Bureau.",
                 "Em uma prova de conceito você enriquece uma amostra, treina um desafiante e mede em cerca de uma hora quanto o seu score atual melhora, com o Champion–Challenger e o impacto econômico.",
                 "O MJÖ explica cada variável em linguagem clara e gera relatórios prontos para auditoria; a preparação de dados, o treinamento e o scoring podem rodar na sua própria infraestrutura, para que os dados sensíveis fiquem lá."])),
        ],
        FAQ=[("O que é um cliente sem histórico (thin-file)?", "Um proponente com pouco ou nenhum histórico de crédito no bureau, como um adulto jovem, um imigrante recente ou alguém que sempre pagou em dinheiro. Os scores tradicionais não conseguem ordená-lo bem."),
             ("Os dados alternativos substituem o bureau?", "Não. Normalmente o complementam: o bureau continua sendo a fonte mais forte onde há histórico, e os dados alternativos somam sinais onde o bureau vê pouco ou nada."),
             ("O credit scoring com dados alternativos é explicável?", "Sim, quando cada sinal tem um significado claro e o modelo informa quais variáveis pesaram em cada decisão. É isso que permite explicar uma recusa ao cliente e ao regulador.")],
        MORE=[("score-de-credito-clientes-sem-historico.html", "Score de crédito para clientes sem histórico: guia passo a passo"), ("modelo-de-risco-de-credito.html", "Modelo de risco de crédito"), ("modelo-campeao-desafiante.html", "Champion–challenger"),
              ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"), ("credit-scoring-com-ia.html", "Credit scoring com IA"), ("glossario.html", "Glossário completo")]),
}


# Shared worked example: 5 score bands, worst first, 1,000 bads and 9,000 goods. AUC 0.75, Gini 0.50, KS 0.383.
BANDS = [("1", "400", "900", "30.8", "40.0", "10.0", "30.0"), ("2", "250", "1,500", "14.3", "65.0", "26.7", "38.3"),
         ("3", "180", "1,900", "8.7", "83.0", "47.8", "35.2"), ("4", "110", "2,200", "4.8", "94.0", "72.2", "21.8"),
         ("5", "60", "2,500", "2.3", "100.0", "100.0", "0.0")]


def loc(x, lang):
    if lang == "en":
        return x
    return x.replace(",", "X").replace(".", ",").replace("X", ".")


def bands(lang, ks_col):
    head = {"en": ["Band (worst first)", "Bads", "Goods", "Bad rate", "Cum. % bads", "Cum. % goods"],
            "es": ["Tramo (peor primero)", "Malos", "Buenos", "Tasa de malos", "% acum. malos", "% acum. buenos"],
            "pt": ["Faixa (pior primeiro)", "Maus", "Bons", "Taxa de maus", "% acum. maus", "% acum. bons"]}[lang]
    pct = "%" if lang != "es" else " %"
    if ks_col:
        head = head + [{"en": "Difference (KS)", "es": "Diferencia (KS)", "pt": "Diferença (KS)"}[lang]]
    rows = []
    for b in BANDS:
        r = [b[0], loc(b[1], lang), loc(b[2], lang)] + [loc(v, lang) + pct for v in b[3:6]]
        if ks_col:
            v = loc(b[6], lang) + pct
            r.append(f"<strong>{v}</strong>" if b[0] == "2" else v)
        rows.append(r)
    return table(head, rows)




# ---------------------------------------------------------------- Gini
GINI = {
    "en": dict(
        FILE="gini-coefficient-credit-scoring.html", TERM="Gini coefficient (credit scoring)",
        TITLE="Gini coefficient in credit scoring: formula, AUC and what is a good value",
        DESC="What the Gini coefficient means for a credit score, how it relates to AUC (Gini = 2 × AUC − 1), a worked example by score band, typical values and how to read it.",
        SHORT="In credit scoring, the Gini coefficient measures how well a score separates good from bad customers: 0 means the score ranks no better than chance and 1 means perfect separation. It equals 2 × AUC − 1 and is the most common single number used to compare credit models.",
        SECTIONS=[
            ("Formula", FORMULA.format("Gini = 2 × AUC − 1") + "<p>AUC is the area under the ROC curve: the probability that a randomly chosen bad customer gets a worse score than a randomly chosen good one. An AUC of 0.75 is a Gini of 0.50. The Gini is also known as the accuracy ratio, the area between the model's cumulative accuracy profile (CAP) and the random line, relative to a perfect model.</p>"),
            ("Worked example (illustrative figures)", "<p>A score split into five bands, from the riskiest to the safest, over 1,000 bads and 9,000 goods:</p>" + bands("en", False)
             + "<p>The riskiest band holds 40% of the bads but only 10% of the goods. Plotting cumulative bads against cumulative goods gives an AUC of 0.75, so the Gini is 0.50. The same table gives a KS of 38.3 (see <a href=\"ks-statistic-credit-scoring.html\">KS statistic</a>).</p>"),
            ("What is a good Gini?", table(["Gini (application scorecard)", "Usual reading"], [["Below 0.30", "Weak ranking"], ["0.30 to 0.45", "Acceptable"], ["0.45 to 0.60", "Good"], ["Above 0.60", "Very good: check there is no leakage"]])
             + "<p>The right level depends on the product and the data: behavioral and collections models usually reach higher values than application models, and thin-file segments lower ones. Compare models on the same population and period, and look at the Gini on recent, out-of-time data.</p>"),
            ("What Gini does not tell you", ul(["Whether probabilities are calibrated: a model can rank well and still predict too many or too few defaults.",
                                               "The result at your cutoff: two models with a similar Gini can differ where you actually approve.",
                                               "The economic impact: that comes from the decision at each cutoff."])),
            ("How Thorcast.AI helps", ul(["MJÖ trains and compares several algorithms and presents the champion with Gini, KS and ROC on test data.",
                                          "Model Monitoring compares observed Gini, AUC and KS with the modeling values, so you see when ranking power falls.",
                                          "Champion–Challenger compares the Gini of your current score and a new model on the same records, and decision layers show the economic impact at every cutoff."])),
        ],
        FAQ=[("How do I convert AUC to Gini?", "Gini = 2 × AUC − 1. An AUC of 0.80 is a Gini of 0.60; an AUC of 0.50, a random model, is a Gini of 0."),
             ("Is the Gini in credit scoring the same as the Gini index of income inequality?", "They share the name and the idea of an area under a Lorenz-type curve, but they measure different things. In credit scoring it measures how well a score separates goods from bads."),
             ("Why did my Gini fall in production?", "Usually because the population changed (check the PSI), the outcome definition differs, or the model learned from information that is not available at decision time.")],
        MORE=[("ks-statistic-credit-scoring.html", "KS statistic"), ("probability-of-default.html", "Probability of default (PD)"), ("champion-challenger.html", "Champion–challenger"),
              ("population-stability-index.html", "Population Stability Index (PSI)"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="coeficiente-gini-scoring-crediticio.html", TERM="Coeficiente de Gini (scoring crediticio)",
        TITLE="Coeficiente de Gini en scoring crediticio: fórmula, AUC y qué valor es bueno",
        DESC="Qué significa el coeficiente de Gini en un score de crédito, cómo se relaciona con el AUC (Gini = 2 × AUC − 1), un ejemplo resuelto por tramo de score, valores habituales y cómo leerlo.",
        SHORT="En scoring crediticio, el coeficiente de Gini mide qué tan bien un score separa a los buenos de los malos clientes: 0 significa que ordena igual que el azar y 1, separación perfecta. Es igual a 2 × AUC − 1 y es el número más usado para comparar modelos de crédito.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("Gini = 2 × AUC − 1") + "<p>El AUC es el área bajo la curva ROC: la probabilidad de que un cliente malo elegido al azar tenga peor score que uno bueno elegido al azar. Un AUC de 0,75 equivale a un Gini de 0,50. El Gini también se conoce como accuracy ratio: el área entre la curva de precisión acumulada (CAP) del modelo y la línea del azar, relativa a la de un modelo perfecto.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)", "<p>Un score dividido en cinco tramos, del más riesgoso al más seguro, sobre 1.000 malos y 9.000 buenos:</p>" + bands("es", False)
             + "<p>El tramo más riesgoso concentra el 40 % de los malos y solo el 10 % de los buenos. Al graficar los malos acumulados contra los buenos acumulados se obtiene un AUC de 0,75, así que el Gini es 0,50. La misma tabla da un KS de 38,3 (ver <a href=\"estadistico-ks-kolmogorov-smirnov.html\">estadístico KS</a>).</p>"),
            ("¿Qué Gini es bueno?", table(["Gini (scorecard de originación)", "Lectura habitual"], [["Menor que 0,30", "Ordenamiento débil"], ["Entre 0,30 y 0,45", "Aceptable"], ["Entre 0,45 y 0,60", "Bueno"], ["Mayor que 0,60", "Muy bueno: revisa que no haya fuga de información"]])
             + "<p>El nivel adecuado depende del producto y de los datos: los modelos de comportamiento y de cobranza suelen llegar a valores más altos que los de originación, y los segmentos sin historial a valores más bajos. Compara modelos sobre la misma población y el mismo período, y mira el Gini en datos recientes, fuera del tiempo de entrenamiento.</p>"),
            ("Lo que el Gini no te dice", ul(["Si las probabilidades están calibradas: un modelo puede ordenar bien y aun así predecir demasiados o muy pocos incumplimientos.",
                                              "El resultado en tu punto de corte: dos modelos con un Gini parecido pueden diferir justo donde apruebas.",
                                              "El impacto económico: ese sale de la decisión en cada punto de corte."])),
            ("Cómo ayuda Thorcast.AI", ul(["MJÖ entrena y compara varios algoritmos y presenta al campeón con Gini, KS y curva ROC sobre datos de prueba.",
                                           "Model Monitoring compara el Gini, el AUC y el KS observados con los del modelamiento, para que veas cuándo cae el poder de ordenamiento.",
                                           "Champion–Challenger compara el Gini de tu score actual y el de un modelo nuevo sobre los mismos registros, y las capas de decisión muestran el impacto económico en cada punto de corte."])),
        ],
        FAQ=[("¿Cómo convierto el AUC en Gini?", "Gini = 2 × AUC − 1. Un AUC de 0,80 es un Gini de 0,60; un AUC de 0,50, un modelo al azar, es un Gini de 0."),
             ("¿El Gini del scoring es el mismo índice de Gini de la desigualdad de ingresos?", "Comparten el nombre y la idea de un área bajo una curva tipo Lorenz, pero miden cosas distintas. En scoring mide qué tan bien un score separa buenos de malos."),
             ("¿Por qué cayó mi Gini en producción?", "Normalmente porque cambió la población (revisa el PSI), la definición del resultado es distinta, o el modelo aprendió de información que no está disponible al momento de decidir.")],
        MORE=[("estadistico-ks-kolmogorov-smirnov.html", "Estadístico KS"), ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("modelo-campeon-retador.html", "Champion–challenger"),
              ("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="coeficiente-gini-credit-scoring.html", TERM="Coeficiente de Gini (credit scoring)",
        TITLE="Coeficiente de Gini em credit scoring: fórmula, AUC e que valor é bom",
        DESC="O que o coeficiente de Gini significa em um score de crédito, como se relaciona com o AUC (Gini = 2 × AUC − 1), um exemplo resolvido por faixa de score, valores usuais e como lê-lo.",
        SHORT="Em credit scoring, o coeficiente de Gini mede o quanto um score separa bons de maus clientes: 0 significa que ordena igual ao acaso e 1, separação perfeita. É igual a 2 × AUC − 1 e é o número mais usado para comparar modelos de crédito.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("Gini = 2 × AUC − 1") + "<p>O AUC é a área sob a curva ROC: a probabilidade de um cliente mau escolhido ao acaso ter score pior que um bom escolhido ao acaso. Um AUC de 0,75 equivale a um Gini de 0,50. O Gini também é conhecido como accuracy ratio: a área entre a curva de precisão acumulada (CAP) do modelo e a linha do acaso, relativa à de um modelo perfeito.</p>"),
            ("Exemplo resolvido (números ilustrativos)", "<p>Um score dividido em cinco faixas, da mais arriscada à mais segura, sobre 1.000 maus e 9.000 bons:</p>" + bands("pt", False)
             + "<p>A faixa mais arriscada concentra 40% dos maus e só 10% dos bons. Ao plotar os maus acumulados contra os bons acumulados obtém-se um AUC de 0,75, então o Gini é 0,50. A mesma tabela dá um KS de 38,3 (veja <a href=\"estatistica-ks-kolmogorov-smirnov.html\">estatística KS</a>).</p>"),
            ("Que Gini é bom?", table(["Gini (scorecard de concessão)", "Leitura usual"], [["Abaixo de 0,30", "Ordenação fraca"], ["De 0,30 a 0,45", "Aceitável"], ["De 0,45 a 0,60", "Bom"], ["Acima de 0,60", "Muito bom: verifique se não há vazamento de informação"]])
             + "<p>O nível adequado depende do produto e dos dados: modelos comportamentais e de cobrança costumam chegar a valores mais altos que os de concessão, e segmentos sem histórico a valores mais baixos. Compare modelos na mesma população e no mesmo período, e olhe o Gini em dados recentes, fora do tempo de treino.</p>"),
            ("O que o Gini não diz", ul(["Se as probabilidades estão calibradas: um modelo pode ordenar bem e ainda prever inadimplência demais ou de menos.",
                                         "O resultado no seu ponto de corte: dois modelos com Gini parecido podem diferir justamente onde você aprova.",
                                         "O impacto econômico: ele vem da decisão em cada ponto de corte."])),
            ("Como a Thorcast.AI ajuda", ul(["O MJÖ treina e compara vários algoritmos e apresenta o campeão com Gini, KS e curva ROC em dados de teste.",
                                             "O Model Monitoring compara o Gini, o AUC e o KS observados com os da modelagem, para você ver quando o poder de ordenação cai.",
                                             "O Champion–Challenger compara o Gini do seu score atual e o de um modelo novo nos mesmos registros, e as camadas de decisão mostram o impacto econômico em cada ponto de corte."])),
        ],
        FAQ=[("Como converto AUC em Gini?", "Gini = 2 × AUC − 1. Um AUC de 0,80 é um Gini de 0,60; um AUC de 0,50, um modelo ao acaso, é um Gini de 0."),
             ("O Gini do credit scoring é o mesmo índice de Gini da desigualdade de renda?", "Compartilham o nome e a ideia de uma área sob uma curva tipo Lorenz, mas medem coisas diferentes. Em credit scoring mede o quanto um score separa bons de maus."),
             ("Por que meu Gini caiu em produção?", "Normalmente porque a população mudou (veja o PSI), a definição do resultado é diferente, ou o modelo aprendeu com informação que não está disponível no momento da decisão.")],
        MORE=[("estatistica-ks-kolmogorov-smirnov.html", "Estatística KS"), ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("modelo-campeao-desafiante.html", "Champion–challenger"),
              ("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- KS
KS = {
    "en": dict(
        FILE="ks-statistic-credit-scoring.html", TERM="KS statistic (Kolmogorov–Smirnov)",
        TITLE="KS statistic in credit scoring: how to calculate and read it",
        DESC="What the Kolmogorov–Smirnov (KS) statistic means for a credit score, how to calculate it from cumulative goods and bads, a worked example, typical values and how it differs from Gini.",
        SHORT="The KS (Kolmogorov–Smirnov) statistic is the maximum distance between the cumulative distribution of bad customers and that of good customers across the score. The larger the gap, the better the score separates them; it is usually reported from 0 to 100.",
        SECTIONS=[
            ("How KS is calculated", FORMULA.format("KS = max | cumulative % of bads − cumulative % of goods |")
             + "<p>Sort the score from riskiest to safest, accumulate the share of bads and the share of goods band by band (or record by record), and take the largest difference. The point where it happens is a natural reference for the cutoff.</p>"),
            ("Worked example (illustrative figures)", "<p>The same five bands used for the <a href=\"gini-coefficient-credit-scoring.html\">Gini example</a>:</p>" + bands("en", True)
             + "<p>The maximum gap is 38.3 points, after band 2: the riskiest 30.5% of applicants hold 65% of the bads and only 26.7% of the goods. The same score has a Gini of 0.50.</p>"),
            ("How to read KS", table(["KS", "Usual reading"], [["Below 20", "Weak separation"], ["20 to 40", "Acceptable to good"], ["40 to 60", "Very good"], ["Above 60", "Unusually high: check for leakage"]])
             + "<p>KS looks at a single point of the score, while Gini summarizes the whole ranking. Report both, and compare them on the same population and period.</p>"),
            ("How Thorcast.AI helps", ul(["Every model comes with Gini, KS and ROC on test data, plus plain-language explanations from MJÖ.",
                                          "Model Monitoring compares observed KS with the modeling value, alongside the score PSI.",
                                          "Champion–Challenger reports AUC, Gini and KS for both models on the same records."])),
        ],
        FAQ=[("What is a good KS for a credit scorecard?", "For application scorecards, values between 30 and 50 are common. Behavioral and collections models often reach higher values. Very high values deserve a check for leakage."),
             ("What is the difference between KS and Gini?", "KS is the largest gap between cumulative bads and goods at one point of the score; Gini summarizes separation across the whole score. They usually move together but can differ."),
             ("Is the KS point the best cutoff?", "It is where the score separates goods and bads the most, which is a useful reference. The best cutoff, though, comes from the economics of the product and your risk appetite.")],
        MORE=[("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("probability-of-default.html", "Probability of default (PD)"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="estadistico-ks-kolmogorov-smirnov.html", TERM="Estadístico KS (Kolmogorov–Smirnov)",
        TITLE="Estadístico KS en scoring crediticio: cómo calcularlo y leerlo",
        DESC="Qué significa el estadístico KS (Kolmogorov–Smirnov) en un score de crédito, cómo calcularlo con los buenos y malos acumulados, un ejemplo resuelto, valores habituales y en qué se diferencia del Gini.",
        SHORT="El estadístico KS (Kolmogorov–Smirnov) es la máxima distancia entre la distribución acumulada de los clientes malos y la de los buenos a lo largo del score. Mientras mayor es la brecha, mejor los separa el score; suele informarse de 0 a 100.",
        SECTIONS=[
            ("Cómo se calcula el KS", FORMULA.format("KS = máx | % acumulado de malos − % acumulado de buenos |")
             + "<p>Ordena el score del más riesgoso al más seguro, acumula la proporción de malos y la de buenos tramo a tramo (o registro a registro) y toma la mayor diferencia. El punto donde ocurre es una referencia natural para el punto de corte.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)", "<p>Los mismos cinco tramos del <a href=\"coeficiente-gini-scoring-crediticio.html\">ejemplo del Gini</a>:</p>" + bands("es", True)
             + "<p>La brecha máxima es de 38,3 puntos, después del tramo 2: el 30,5 % más riesgoso de los solicitantes concentra el 65 % de los malos y solo el 26,7 % de los buenos. El mismo score tiene un Gini de 0,50.</p>"),
            ("Cómo leer el KS", table(["KS", "Lectura habitual"], [["Menor que 20", "Separación débil"], ["Entre 20 y 40", "Aceptable a buena"], ["Entre 40 y 60", "Muy buena"], ["Mayor que 60", "Inusualmente alta: revisa la fuga de información"]])
             + "<p>El KS mira un solo punto del score, mientras que el Gini resume todo el ordenamiento. Informa ambos y compáralos sobre la misma población y el mismo período.</p>"),
            ("Cómo ayuda Thorcast.AI", ul(["Cada modelo trae Gini, KS y curva ROC sobre datos de prueba, más explicaciones en lenguaje claro de MJÖ.",
                                           "Model Monitoring compara el KS observado con el del modelamiento, junto con el PSI del score.",
                                           "Champion–Challenger informa AUC, Gini y KS de ambos modelos sobre los mismos registros."])),
        ],
        FAQ=[("¿Qué KS es bueno para un scorecard de crédito?", "En scorecards de originación son comunes valores entre 30 y 50. Los modelos de comportamiento y de cobranza suelen llegar más alto. Los valores muy altos merecen revisar si hay fuga de información."),
             ("¿Qué diferencia hay entre el KS y el Gini?", "El KS es la mayor brecha entre malos y buenos acumulados en un punto del score; el Gini resume la separación en todo el score. Suelen moverse juntos, pero pueden diferir."),
             ("¿El punto del KS es el mejor punto de corte?", "Es donde el score más separa buenos de malos, lo que sirve de referencia. Pero el mejor corte sale de la economía del producto y de tu apetito de riesgo.")],
        MORE=[("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="estatistica-ks-kolmogorov-smirnov.html", TERM="Estatística KS (Kolmogorov–Smirnov)",
        TITLE="Estatística KS em credit scoring: como calcular e ler",
        DESC="O que a estatística KS (Kolmogorov–Smirnov) significa em um score de crédito, como calculá-la com os bons e maus acumulados, um exemplo resolvido, valores usuais e a diferença para o Gini.",
        SHORT="A estatística KS (Kolmogorov–Smirnov) é a distância máxima entre a distribuição acumulada dos clientes maus e a dos bons ao longo do score. Quanto maior a distância, melhor o score os separa; costuma ser informada de 0 a 100.",
        SECTIONS=[
            ("Como o KS é calculado", FORMULA.format("KS = máx | % acumulado de maus − % acumulado de bons |")
             + "<p>Ordene o score do mais arriscado ao mais seguro, acumule a proporção de maus e a de bons faixa a faixa (ou registro a registro) e pegue a maior diferença. O ponto onde ela ocorre é uma referência natural para o ponto de corte.</p>"),
            ("Exemplo resolvido (números ilustrativos)", "<p>As mesmas cinco faixas do <a href=\"coeficiente-gini-credit-scoring.html\">exemplo do Gini</a>:</p>" + bands("pt", True)
             + "<p>A distância máxima é de 38,3 pontos, depois da faixa 2: os 30,5% mais arriscados dos proponentes concentram 65% dos maus e só 26,7% dos bons. O mesmo score tem Gini de 0,50.</p>"),
            ("Como ler o KS", table(["KS", "Leitura usual"], [["Abaixo de 20", "Separação fraca"], ["De 20 a 40", "Aceitável a boa"], ["De 40 a 60", "Muito boa"], ["Acima de 60", "Alta demais: verifique vazamento de informação"]])
             + "<p>O KS olha um único ponto do score, enquanto o Gini resume toda a ordenação. Informe os dois e compare-os na mesma população e no mesmo período.</p>"),
            ("Como a Thorcast.AI ajuda", ul(["Cada modelo traz Gini, KS e curva ROC em dados de teste, além de explicações em linguagem clara do MJÖ.",
                                             "O Model Monitoring compara o KS observado com o da modelagem, junto com o PSI do score.",
                                             "O Champion–Challenger informa AUC, Gini e KS dos dois modelos nos mesmos registros."])),
        ],
        FAQ=[("Que KS é bom para um scorecard de crédito?", "Em scorecards de concessão são comuns valores entre 30 e 50. Modelos comportamentais e de cobrança costumam ir mais alto. Valores muito altos pedem verificar se há vazamento de informação."),
             ("Qual a diferença entre KS e Gini?", "O KS é a maior distância entre maus e bons acumulados em um ponto do score; o Gini resume a separação em todo o score. Costumam andar juntos, mas podem diferir."),
             ("O ponto do KS é o melhor ponto de corte?", "É onde o score mais separa bons de maus, o que serve de referência. Mas o melhor corte vem da economia do produto e do seu apetite de risco.")],
        MORE=[("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Roll rate
ROLL = {
    "en": dict(
        FILE="roll-rate-analysis.html", TERM="Roll rate analysis",
        TITLE="Roll rate analysis: how delinquent balances flow to loss",
        DESC="What a roll rate is, how to calculate roll rates between delinquency buckets, a worked example of the flow to 90+ days, how to use them for collections and provisions, and how they differ from vintage analysis.",
        SHORT="A roll rate is the share of balances (or accounts) in one delinquency bucket that moves to the next, worse bucket a month later, for example from 1–30 to 31–60 days past due. Chaining roll rates shows how much of today's current portfolio is likely to reach serious delinquency or loss.",
        SECTIONS=[
            ("How roll rates are calculated", FORMULA.format("Roll rate (bucket k → k+1) = balance in bucket k+1 this month that was in bucket k last month ÷ balance in bucket k last month")
             + "<p>Compute it for every step: current to 1–30 days, 1–30 to 31–60, 31–60 to 61–90 and 61–90 to 90+. Track it monthly and by product, channel or segment.</p>"),
            ("Worked example (illustrative figures)", table(["Step", "Roll rate"], [["Current → 1–30 days", "4%"], ["1–30 → 31–60 days", "30%"], ["31–60 → 61–90 days", "50%"], ["61–90 → 90+ days", "70%"],
                                                                                    ["<strong>Flow from current to 90+</strong>", "<strong>4% × 30% × 50% × 70% = 0.42%</strong>"]])
             + "<p>About 0.42% of the current balance reaches 90+ days four months later. On a current portfolio of 10,000,000 that is roughly 42,000 per monthly cohort. If collections lowers the 1–30 → 31–60 roll from 30% to 25%, the flow to 90+ falls by a sixth, to 0.35%.</p>"),
            ("How roll rates are used", ul(["<strong>Collections:</strong> the early buckets are where action changes the most; roll rates show where to put the team's capacity.",
                                            "<strong>Forecasting and provisions:</strong> chained roll rates project how today's delinquency will turn into tomorrow's losses.",
                                            "<strong>Early warning:</strong> a rise in the first roll (current → 1–30) often appears before the delinquency rate moves."])),
            ("Roll rates and vintage analysis", "<p>Roll rates follow balances between buckets from one month to the next; <a href=\"vintage-analysis.html\">vintage analysis</a> follows cohorts of originations as they age. Roll rates tell collections where to act; vintages tell origination whether new loans are better or worse. Together they explain most changes in delinquency.</p>"),
            ("How Thorcast.AI helps", ul(["Collections models rank overdue accounts by propensity to pay, contact success and acceptance of a payment arrangement, so the team calls first where it lowers the roll the most.",
                                          "Decision layers for collections show the recovered value and the cost of each strategy at every cutoff.",
                                          "Champion–Challenger compares a new collections strategy with the current one before changing anything in production."])),
        ],
        FAQ=[("What is a good roll rate?", "It depends on the product and the bucket. What matters most is the trend: a rising first roll, from current to 1–30 days, is an early signal that deserves attention."),
             ("Should roll rates be calculated on balances or on accounts?", "Both are useful. Balance-based roll rates feed loss and provision forecasts; account-based roll rates help plan collections capacity."),
             ("What is a cure rate?", "The share of balances that move back to current or to a better bucket. Roll rates and cure rates together describe the full flow of the portfolio.")],
        MORE=[("vintage-analysis.html", "Vintage analysis"), ("collections-model-propensity-to-pay.html", "Collections model: propensity to pay"), ("what-is-loan-delinquency.html", "What is loan delinquency"), ("probability-of-default.html", "Probability of default (PD)"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="tasas-de-rodamiento-roll-rate.html", TERM="Tasas de rodamiento (roll rate)",
        TITLE="Tasas de rodamiento (roll rate): cómo fluye la mora hacia la pérdida",
        DESC="Qué es una tasa de rodamiento o roll rate, cómo calcularla entre tramos de mora, un ejemplo resuelto del flujo hacia 90 días, cómo usarla en cobranza y provisiones, y en qué se diferencia del análisis de cosechas.",
        SHORT="Una tasa de rodamiento (roll rate) es la proporción de saldos (o cuentas) de un tramo de mora que pasa al tramo siguiente, peor, un mes después; por ejemplo, de 1–30 a 31–60 días de atraso. Encadenar las tasas muestra qué parte de la cartera al día hoy probablemente llegará a mora grave o a pérdida.",
        SECTIONS=[
            ("Cómo se calcula la tasa de rodamiento", FORMULA.format("Roll rate (tramo k → k+1) = saldo en el tramo k+1 este mes que estaba en el tramo k el mes pasado ÷ saldo en el tramo k el mes pasado")
             + "<p>Calcúlala para cada paso: al día a 1–30 días, 1–30 a 31–60, 31–60 a 61–90 y 61–90 a más de 90. Síguela mes a mes y por producto, canal o segmento.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Paso", "Roll rate"], [["Al día → 1–30 días", "4 %"], ["1–30 → 31–60 días", "30 %"], ["31–60 → 61–90 días", "50 %"], ["61–90 → más de 90 días", "70 %"],
                                                                                 ["<strong>Flujo de al día a más de 90</strong>", "<strong>4 % × 30 % × 50 % × 70 % = 0,42 %</strong>"]])
             + "<p>Alrededor del 0,42 % del saldo al día llega a más de 90 días cuatro meses después. En una cartera al día de 10.000.000 son unos 42.000 por cohorte mensual. Si la cobranza baja el rodamiento de 1–30 a 31–60 del 30 % al 25 %, el flujo a más de 90 cae en un sexto, a 0,35 %.</p>"),
            ("Para qué se usan", ul(["<strong>Cobranza:</strong> los primeros tramos son donde la gestión cambia más el resultado; las tasas muestran dónde poner la capacidad del equipo.",
                                     "<strong>Proyecciones y provisiones:</strong> las tasas encadenadas proyectan cómo la mora de hoy se convertirá en las pérdidas de mañana.",
                                     "<strong>Alerta temprana:</strong> una subida del primer rodamiento (al día → 1–30) suele aparecer antes de que se mueva la tasa de mora."])),
            ("Rodamiento y análisis de cosechas", "<p>Las tasas de rodamiento siguen los saldos entre tramos de un mes al siguiente; el <a href=\"analisis-de-cosechas-vintage.html\">análisis de cosechas</a> sigue cohortes de colocaciones a medida que envejecen. El rodamiento le dice a la cobranza dónde actuar; las cosechas le dicen a la originación si los créditos nuevos son mejores o peores. Juntos explican la mayoría de los cambios en la mora.</p>"),
            ("Cómo ayuda Thorcast.AI", ul(["Los modelos de cobranza ordenan las cuentas atrasadas por propensión a pagar, éxito de contacto y aceptación de un acuerdo de pago, para que el equipo llame primero donde más baja el rodamiento.",
                                           "Las capas de decisión de cobranza muestran el valor recuperado y el costo de cada estrategia en cada punto de corte.",
                                           "Champion–Challenger compara una estrategia de cobranza nueva con la actual antes de cambiar nada en producción."])),
        ],
        FAQ=[("¿Qué roll rate es bueno?", "Depende del producto y del tramo. Lo que más importa es la tendencia: un primer rodamiento que sube, de al día a 1–30 días, es una señal temprana que merece atención."),
             ("¿Conviene calcular las tasas sobre saldos o sobre cuentas?", "Ambas sirven. Las tasas sobre saldos alimentan las proyecciones de pérdida y provisiones; las tasas sobre cuentas ayudan a planificar la capacidad de cobranza."),
             ("¿Qué es la tasa de cura?", "La proporción de saldos que vuelve al día o a un tramo mejor. Las tasas de rodamiento y de cura juntas describen el flujo completo de la cartera.")],
        MORE=[("analisis-de-cosechas-vintage.html", "Análisis de cosechas (vintage)"), ("modelo-de-cobranza-propension-a-pagar.html", "Modelo de cobranza: propensión a pagar"), ("que-es-la-morosidad.html", "Qué es la morosidad"), ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="taxa-de-rolagem-roll-rate.html", TERM="Taxa de rolagem (roll rate)",
        TITLE="Taxa de rolagem (roll rate): como o atraso flui para a perda",
        DESC="O que é a taxa de rolagem ou roll rate, como calculá-la entre faixas de atraso, um exemplo resolvido do fluxo para 90 dias, como usá-la em cobrança e provisões, e a diferença para a análise de safras.",
        SHORT="A taxa de rolagem (roll rate) é a proporção de saldos (ou contas) de uma faixa de atraso que passa para a faixa seguinte, pior, um mês depois; por exemplo, de 1–30 para 31–60 dias de atraso. Encadear as taxas mostra que parte da carteira em dia hoje provavelmente chegará a atraso grave ou a perda.",
        SECTIONS=[
            ("Como a taxa de rolagem é calculada", FORMULA.format("Roll rate (faixa k → k+1) = saldo na faixa k+1 este mês que estava na faixa k no mês passado ÷ saldo na faixa k no mês passado")
             + "<p>Calcule para cada passo: em dia para 1–30 dias, 1–30 para 31–60, 31–60 para 61–90 e 61–90 para mais de 90. Acompanhe mês a mês e por produto, canal ou segmento.</p>"),
            ("Exemplo resolvido (números ilustrativos)", table(["Passo", "Roll rate"], [["Em dia → 1–30 dias", "4%"], ["1–30 → 31–60 dias", "30%"], ["31–60 → 61–90 dias", "50%"], ["61–90 → mais de 90 dias", "70%"],
                                                                                    ["<strong>Fluxo de em dia para mais de 90</strong>", "<strong>4% × 30% × 50% × 70% = 0,42%</strong>"]])
             + "<p>Cerca de 0,42% do saldo em dia chega a mais de 90 dias quatro meses depois. Em uma carteira em dia de 10.000.000 são uns 42.000 por coorte mensal. Se a cobrança reduz a rolagem de 1–30 para 31–60 de 30% para 25%, o fluxo para mais de 90 cai um sexto, para 0,35%.</p>"),
            ("Para que serve", ul(["<strong>Cobrança:</strong> as primeiras faixas são onde a ação muda mais o resultado; as taxas mostram onde colocar a capacidade da equipe.",
                                   "<strong>Projeções e provisões:</strong> as taxas encadeadas projetam como o atraso de hoje vira a perda de amanhã.",
                                   "<strong>Alerta precoce:</strong> uma alta da primeira rolagem (em dia → 1–30) costuma aparecer antes de a taxa de inadimplência se mover."])),
            ("Rolagem e análise de safras", "<p>As taxas de rolagem acompanham os saldos entre faixas de um mês para o outro; a <a href=\"analise-de-safras-vintage.html\">análise de safras</a> acompanha coortes de concessões à medida que envelhecem. A rolagem diz à cobrança onde agir; as safras dizem à concessão se os empréstimos novos são melhores ou piores. Juntas explicam a maior parte das mudanças na inadimplência.</p>"),
            ("Como a Thorcast.AI ajuda", ul(["Os modelos de cobrança ordenam as contas em atraso por propensão a pagar, sucesso de contato e aceitação de um acordo de pagamento, para a equipe ligar primeiro onde mais reduz a rolagem.",
                                             "As camadas de decisão de cobrança mostram o valor recuperado e o custo de cada estratégia em cada ponto de corte.",
                                             "O Champion–Challenger compara uma estratégia de cobrança nova com a atual antes de mudar qualquer coisa em produção."])),
        ],
        FAQ=[("Que roll rate é bom?", "Depende do produto e da faixa. O que mais importa é a tendência: uma primeira rolagem subindo, de em dia para 1–30 dias, é um sinal precoce que merece atenção."),
             ("Calcular as taxas sobre saldos ou sobre contas?", "As duas servem. As taxas sobre saldos alimentam as projeções de perda e provisões; as taxas sobre contas ajudam a planejar a capacidade de cobrança."),
             ("O que é a taxa de cura?", "A proporção de saldos que volta a ficar em dia ou a uma faixa melhor. As taxas de rolagem e de cura juntas descrevem o fluxo completo da carteira.")],
        MORE=[("analise-de-safras-vintage.html", "Análise de safras (vintage)"), ("modelo-de-cobranca-propensao-a-pagar.html", "Modelo de cobrança: propensão a pagar"), ("o-que-e-inadimplencia.html", "O que é inadimplência"), ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- PD
PD = {
    "en": dict(
        FILE="probability-of-default.html", TERM="Probability of default (PD)",
        TITLE="Probability of default (PD): definition, calibration and uses",
        DESC="What probability of default (PD) is, how a score becomes a PD, how to check calibration band by band, how PD is used in pricing, cutoffs and provisions (12-month and lifetime PD), and its link to expected loss.",
        SHORT="Probability of default (PD) is the likelihood that a borrower defaults within a set horizon, usually 12 months, where default is a defined event such as 90+ days past due. It is the core output of a credit risk model and, with LGD and EAD, gives the expected loss.",
        SECTIONS=[
            ("Defining default and horizon", ul(["<strong>Event:</strong> often 90 or more days past due, a write-off or a restructuring; the definition must match how the business and the regulator measure it.",
                                                  "<strong>Horizon:</strong> 12 months is the usual choice for origination; provisions may also need the PD over the whole life of the loan.",
                                                  "<strong>Population:</strong> the accounts the PD applies to, for example new applicants or the current portfolio."])),
            ("From a score to a PD", "<p>Many models, such as logistic regression or gradient boosting, produce a probability directly. A scorecard expresses the same information in points, linked to the odds of being good:</p>"
             + FORMULA.format("PD = 1 ÷ (1 + odds of good) &nbsp;·&nbsp; Expected loss = PD × LGD × EAD")
             + '<p>A model that ranks well (high <a href="gini-coefficient-credit-scoring.html">Gini</a>) is not automatically calibrated. Calibration means that a predicted PD of 5% turns out to be about 5 defaults per 100.</p>'),
            ("Calibration check (illustrative figures)", table(["Score band", "Predicted PD", "Observed default rate"], [["A", "1.0%", "1.2%"], ["B", "2.5%", "2.4%"], ["C", "5.0%", "5.3%"], ["D", "10.0%", "9.6%"], ["E", "20.0%", "21.0%"]])
             + "<p>Predicted and observed rates are close in every band, so the model is well calibrated for this period. When they drift apart, recalibrate the PD before using it for pricing or provisions.</p>"),
            ("How PD is used", ul(["<strong>Approval and cutoffs:</strong> approve while the expected margin covers the expected loss.",
                                   "<strong>Pricing and limits:</strong> higher PD, higher price or a smaller limit.",
                                   "<strong>Provisions:</strong> under IFRS 9, 12-month PD for performing loans and lifetime PD when credit risk has increased significantly.",
                                   "<strong>Capital:</strong> under internal-ratings approaches, PD feeds the capital requirement."])),
            ("How Thorcast.AI helps", ul(["For credit-risk models the score is the probability of the bad event, so decision layers can turn it into approval, risk and economic impact at every cutoff.",
                                          "MJÖ reports Gini, KS and ROC and explains the main drivers of each model in plain language.",
                                          "Model Monitoring compares modeling and observed bad rates by score decile, which shows when the PD needs recalibration, alongside the score PSI."])),
        ],
        FAQ=[("What is the difference between PD and a credit score?", "A score ranks borrowers; a PD states the probability of default in a defined period. A score becomes a PD once it is calibrated against observed defaults."),
             ("What is the difference between 12-month PD and lifetime PD?", "12-month PD covers defaults in the next year; lifetime PD covers the remaining life of the loan. IFRS 9 uses 12-month PD for performing loans and lifetime PD once credit risk has increased significantly."),
             ("How often should PD be recalibrated?", "When observed default rates drift away from predicted ones, when the population shifts (rising PSI), or at least once a year as part of model review.")],
        MORE=[("credit-risk-model.html", "Credit risk model (PD, LGD, EAD)"), ("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("roll-rate-analysis.html", "Roll rate analysis"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="probabilidad-de-incumplimiento-pd.html", TERM="Probabilidad de incumplimiento (PD)",
        TITLE="Probabilidad de incumplimiento (PD): definición, calibración y usos",
        DESC="Qué es la probabilidad de incumplimiento (PD), cómo un score se convierte en PD, cómo revisar la calibración tramo a tramo, cómo se usa en precios, puntos de corte y provisiones (PD a 12 meses y de por vida) y su relación con la pérdida esperada.",
        SHORT="La probabilidad de incumplimiento (PD, por probability of default) es la probabilidad de que un deudor caiga en incumplimiento dentro de un horizonte definido, normalmente 12 meses, donde el incumplimiento es un evento definido, como 90 o más días de mora. Es el resultado central de un modelo de riesgo de crédito y, junto con la LGD y la EAD, da la pérdida esperada.",
        SECTIONS=[
            ("Definir el incumplimiento y el horizonte", ul(["<strong>Evento:</strong> a menudo 90 o más días de mora, un castigo o una reestructuración; la definición debe coincidir con cómo lo miden el negocio y el regulador.",
                                                            "<strong>Horizonte:</strong> 12 meses es lo habitual en originación; las provisiones pueden necesitar además la PD para toda la vida del crédito.",
                                                            "<strong>Población:</strong> las cuentas a las que se aplica la PD, por ejemplo nuevos solicitantes o la cartera vigente."])),
            ("De un score a una PD", "<p>Muchos modelos, como la regresión logística o el gradient boosting, entregan directamente una probabilidad. Un scorecard expresa la misma información en puntos, ligados a las chances de ser bueno:</p>"
             + FORMULA.format("PD = 1 ÷ (1 + chances de ser bueno) &nbsp;·&nbsp; Pérdida esperada = PD × LGD × EAD")
             + '<p>Un modelo que ordena bien (<a href="coeficiente-gini-scoring-crediticio.html">Gini</a> alto) no está automáticamente calibrado. Calibración significa que una PD predicha de 5 % termina siendo unos 5 incumplimientos de cada 100.</p>'),
            ("Revisión de calibración (cifras ilustrativas)", table(["Tramo de score", "PD predicha", "Tasa de incumplimiento observada"], [["A", "1,0 %", "1,2 %"], ["B", "2,5 %", "2,4 %"], ["C", "5,0 %", "5,3 %"], ["D", "10,0 %", "9,6 %"], ["E", "20,0 %", "21,0 %"]])
             + "<p>Las tasas predichas y observadas están cerca en todos los tramos, así que el modelo está bien calibrado para este período. Cuando se separan, recalibra la PD antes de usarla en precios o provisiones.</p>"),
            ("Para qué se usa la PD", ul(["<strong>Aprobación y puntos de corte:</strong> aprobar mientras el margen esperado cubra la pérdida esperada.",
                                         "<strong>Precios y cupos:</strong> a mayor PD, mayor precio o menor cupo.",
                                         "<strong>Provisiones:</strong> bajo IFRS 9, PD a 12 meses para créditos sin deterioro y PD de por vida cuando el riesgo de crédito aumentó significativamente.",
                                         "<strong>Capital:</strong> en los enfoques de calificaciones internas, la PD alimenta el requerimiento de capital."])),
            ("Cómo ayuda Thorcast.AI", ul(["En los modelos de riesgo de crédito el score es la probabilidad del evento malo, así que las capas de decisión pueden convertirlo en aprobación, riesgo e impacto económico en cada punto de corte.",
                                           "MJÖ informa Gini, KS y curva ROC y explica en lenguaje claro las variables principales de cada modelo.",
                                           "Model Monitoring compara la tasa de malos del modelamiento y la observada por decil de score, lo que muestra cuándo hay que recalibrar la PD, junto con el PSI del score."])),
        ],
        FAQ=[("¿Qué diferencia hay entre la PD y un score de crédito?", "Un score ordena a los deudores; la PD indica la probabilidad de incumplimiento en un período definido. Un score se convierte en PD cuando se calibra contra los incumplimientos observados."),
             ("¿Qué diferencia hay entre la PD a 12 meses y la PD de por vida?", "La PD a 12 meses cubre los incumplimientos del próximo año; la PD de por vida cubre el resto de la vida del crédito. IFRS 9 usa la PD a 12 meses para créditos sin deterioro y la de por vida cuando el riesgo aumentó significativamente."),
             ("¿Cada cuánto se recalibra la PD?", "Cuando las tasas de incumplimiento observadas se alejan de las predichas, cuando la población cambia (PSI que sube) o al menos una vez al año como parte de la revisión del modelo.")],
        MORE=[("modelo-de-riesgo-de-credito.html", "Modelo de riesgo de crédito (PD, LGD, EAD)"), ("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("tasas-de-rodamiento-roll-rate.html", "Tasas de rodamiento (roll rate)"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="probabilidade-de-inadimplencia-pd.html", TERM="Probabilidade de inadimplência (PD)",
        TITLE="Probabilidade de inadimplência (PD): definição, calibração e usos",
        DESC="O que é a probabilidade de inadimplência (PD), como um score vira PD, como verificar a calibração faixa a faixa, como é usada em preço, pontos de corte e provisões (PD de 12 meses e de vida inteira) e a relação com a perda esperada.",
        SHORT="A probabilidade de inadimplência (PD, de probability of default) é a probabilidade de um tomador ficar inadimplente dentro de um horizonte definido, normalmente 12 meses, onde a inadimplência é um evento definido, como 90 ou mais dias de atraso. É o resultado central de um modelo de risco de crédito e, junto com a LGD e a EAD, dá a perda esperada.",
        SECTIONS=[
            ("Definir a inadimplência e o horizonte", ul(["<strong>Evento:</strong> muitas vezes 90 ou mais dias de atraso, uma baixa a prejuízo ou uma reestruturação; a definição deve coincidir com a forma como o negócio e o regulador medem.",
                                                          "<strong>Horizonte:</strong> 12 meses é o usual na concessão; as provisões podem exigir também a PD para toda a vida do empréstimo.",
                                                          "<strong>População:</strong> as contas às quais a PD se aplica, por exemplo novos proponentes ou a carteira vigente."])),
            ("De um score a uma PD", "<p>Muitos modelos, como a regressão logística ou o gradient boosting, entregam diretamente uma probabilidade. Um scorecard expressa a mesma informação em pontos, ligados às chances de ser bom:</p>"
             + FORMULA.format("PD = 1 ÷ (1 + chances de ser bom) &nbsp;·&nbsp; Perda esperada = PD × LGD × EAD")
             + '<p>Um modelo que ordena bem (<a href="coeficiente-gini-credit-scoring.html">Gini</a> alto) não está automaticamente calibrado. Calibração significa que uma PD prevista de 5% resulta em cerca de 5 inadimplências a cada 100.</p>'),
            ("Verificação de calibração (números ilustrativos)", table(["Faixa de score", "PD prevista", "Taxa de inadimplência observada"], [["A", "1,0%", "1,2%"], ["B", "2,5%", "2,4%"], ["C", "5,0%", "5,3%"], ["D", "10,0%", "9,6%"], ["E", "20,0%", "21,0%"]])
             + "<p>As taxas previstas e observadas estão próximas em todas as faixas, então o modelo está bem calibrado para este período. Quando se afastam, recalibre a PD antes de usá-la em preço ou provisões.</p>"),
            ("Para que serve a PD", ul(["<strong>Aprovação e pontos de corte:</strong> aprovar enquanto a margem esperada cobre a perda esperada.",
                                        "<strong>Preço e limites:</strong> quanto maior a PD, maior o preço ou menor o limite.",
                                        "<strong>Provisões:</strong> pelo IFRS 9, PD de 12 meses para créditos sem deterioração e PD de vida inteira quando o risco de crédito aumentou significativamente.",
                                        "<strong>Capital:</strong> nas abordagens de classificação interna, a PD alimenta o requerimento de capital."])),
            ("Como a Thorcast.AI ajuda", ul(["Nos modelos de risco de crédito o score é a probabilidade do evento ruim, então as camadas de decisão podem transformá-lo em aprovação, risco e impacto econômico em cada ponto de corte.",
                                             "O MJÖ informa Gini, KS e curva ROC e explica em linguagem clara as principais variáveis de cada modelo.",
                                             "O Model Monitoring compara a taxa de maus da modelagem e a observada por decil de score, o que mostra quando é preciso recalibrar a PD, junto com o PSI do score."])),
        ],
        FAQ=[("Qual a diferença entre PD e score de crédito?", "Um score ordena os tomadores; a PD indica a probabilidade de inadimplência em um período definido. Um score vira PD quando é calibrado contra as inadimplências observadas."),
             ("Qual a diferença entre PD de 12 meses e PD de vida inteira?", "A PD de 12 meses cobre as inadimplências do próximo ano; a de vida inteira cobre o restante da vida do empréstimo. O IFRS 9 usa a PD de 12 meses para créditos sem deterioração e a de vida inteira quando o risco aumentou significativamente."),
             ("Com que frequência recalibrar a PD?", "Quando as taxas de inadimplência observadas se afastam das previstas, quando a população muda (PSI subindo) ou pelo menos uma vez por ano na revisão do modelo.")],
        MORE=[("modelo-de-risco-de-credito.html", "Modelo de risco de crédito (PD, LGD, EAD)"), ("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("taxa-de-rolagem-roll-rate.html", "Taxa de rolagem (roll rate)"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("glossario.html", "Glossário completo")]),
}



# ---------------------------------------------------------------- Scorecard
SCORECARD = {
    "en": dict(
        FILE="credit-scorecard.html", TERM="Credit scorecard",
        TITLE="Credit scorecard: how points, odds and PD work",
        DESC="What a credit scorecard is, how attributes become points, how points relate to odds and probability of default (points to double the odds), a worked example and how scorecards compare with machine learning models.",
        SHORT="A credit scorecard turns the characteristics of an applicant into points and adds them up into a score. Each score corresponds to odds of being a good customer, so lenders can read, explain and apply it easily. Most scorecards are built with logistic regression on binned variables.",
        SECTIONS=[
            ("How a scorecard is built", ul(["Bin each variable into groups (for example age 18–24, 25–29, 30–39…), often using <a href=\"weight-of-evidence.html\">weight of evidence</a>.",
                                             "Fit a logistic regression on the binned variables.",
                                             "Scale the coefficients into points, so that a chosen score has chosen odds and a fixed number of points doubles the odds (PDO).",
                                             "Validate ranking (Gini, KS), calibration and stability before use."])),
            ("Points, odds and PD", FORMULA.format("Score = Offset + Factor × ln(odds) &nbsp;·&nbsp; Factor = PDO ÷ ln(2)")
             + "<p><strong>Example (illustrative):</strong> a scorecard scaled so that 600 points means odds of 50 to 1, and every 20 points doubles the odds (Factor 28.85, Offset 487.1).</p>"
             + table(["Score", "Odds good : bad", "Probability of default"], [["560", "12.5 : 1", "7.4%"], ["580", "25 : 1", "3.8%"], ["600", "50 : 1", "2.0%"], ["620", "100 : 1", "1.0%"], ["640", "200 : 1", "0.5%"]])
             + "<p>An applicant with 300 base points, 70 for age 30–39, 80 for more than five years in the job, 90 for using less than 30% of their limits and 60 for no late payments in 12 months scores 600: odds of 50 to 1, about a 2% chance of default.</p>"),
            ("Scorecards and machine learning", "<p>A scorecard is easy to read and explain, which is why regulators and credit committees know it well. Machine learning models such as gradient boosting often rank better because they capture non-linear relationships and interactions. Many lenders compare both on the same data and choose on ranking, stability, explainability and economic impact.</p>"),
            ("How Thorcast.AI helps", ul(["AutoML trains regularized logistic regressions (ridge, lasso and elastic net) alongside random forests, XGBoost, LightGBM and CatBoost, and MJÖ presents the champion with Gini, KS and ROC.",
                                          "When preparing data you can bin variables by equal width, equal frequency, optimal or manual cut points.",
                                          "Champion–Challenger shows the scorecard of each model by quintiles, deciles or vigintiles, with the event rate per band, and compares your current scorecard with a new model."])),
        ],
        FAQ=[("What does PDO mean in a scorecard?", "Points to double the odds: how many points must be added for the odds of being good to double. With a PDO of 20, a customer with 620 points has twice the odds of one with 600."),
             ("Is a scorecard the same as a credit score?", "The scorecard is the model, the table of points; the credit score is the total each applicant gets from it."),
             ("Do scorecards still make sense with machine learning?", "Yes, as a transparent benchmark and where regulation favors them. Comparing a scorecard with a machine learning challenger on the same data shows what each one adds.")],
        MORE=[("weight-of-evidence.html", "Weight of evidence (WoE)"), ("probability-of-default.html", "Probability of default (PD)"), ("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="que-es-un-scorecard-de-credito.html", TERM="Scorecard de crédito",
        TITLE="Scorecard de crédito: cómo funcionan los puntos, las chances y la PD",
        DESC="Qué es un scorecard de crédito, cómo los atributos se convierten en puntos, cómo se relacionan los puntos con las chances y la probabilidad de incumplimiento (puntos para duplicar las chances), un ejemplo resuelto y cómo se compara con machine learning.",
        SHORT="Un scorecard de crédito convierte las características de un solicitante en puntos y los suma en un puntaje. Cada puntaje corresponde a unas chances de ser buen cliente, así el prestamista puede leerlo, explicarlo y aplicarlo con facilidad. La mayoría se construye con regresión logística sobre variables agrupadas en tramos.",
        SECTIONS=[
            ("Cómo se construye un scorecard", ul(["Agrupa cada variable en tramos (por ejemplo edad 18–24, 25–29, 30–39…), a menudo con el <a href=\"peso-de-la-evidencia-woe.html\">peso de la evidencia</a>.",
                                                   "Ajusta una regresión logística sobre las variables agrupadas.",
                                                   "Escala los coeficientes a puntos, de modo que un puntaje elegido tenga unas chances elegidas y una cantidad fija de puntos duplique las chances (PDO).",
                                                   "Valida el ordenamiento (Gini, KS), la calibración y la estabilidad antes de usarlo."])),
            ("Puntos, chances y PD", FORMULA.format("Puntaje = Offset + Factor × ln(chances) &nbsp;·&nbsp; Factor = PDO ÷ ln(2)")
             + "<p><strong>Ejemplo (ilustrativo):</strong> un scorecard escalado para que 600 puntos signifiquen chances de 50 a 1, y cada 20 puntos dupliquen las chances (Factor 28,85, Offset 487,1).</p>"
             + table(["Puntaje", "Chances bueno : malo", "Probabilidad de incumplimiento"], [["560", "12,5 : 1", "7,4 %"], ["580", "25 : 1", "3,8 %"], ["600", "50 : 1", "2,0 %"], ["620", "100 : 1", "1,0 %"], ["640", "200 : 1", "0,5 %"]])
             + "<p>Un solicitante con 300 puntos base, 70 por tener entre 30 y 39 años, 80 por más de cinco años en su trabajo, 90 por usar menos del 30 % de sus cupos y 60 por no tener atrasos en 12 meses suma 600: chances de 50 a 1, cerca de 2 % de probabilidad de incumplimiento.</p>"),
            ("Scorecards y machine learning", "<p>Un scorecard es fácil de leer y de explicar, por eso los reguladores y los comités de crédito lo conocen bien. Los modelos de machine learning como gradient boosting suelen ordenar mejor porque captan relaciones no lineales e interacciones. Muchos prestamistas comparan ambos sobre los mismos datos y eligen por ordenamiento, estabilidad, explicabilidad e impacto económico.</p>"),
            ("Cómo ayuda Thorcast.AI", ul(["AutoML entrena regresiones logísticas regularizadas (ridge, lasso y elastic net) junto con random forest, XGBoost, LightGBM y CatBoost, y MJÖ presenta al campeón con Gini, KS y curva ROC.",
                                           "Al preparar los datos puedes agrupar variables por ancho igual, frecuencia igual, cortes óptimos o manuales.",
                                           "Champion–Challenger muestra el scorecard de cada modelo por quintiles, deciles o veintiles, con la tasa de eventos por tramo, y compara tu scorecard actual con un modelo nuevo."])),
        ],
        FAQ=[("¿Qué significa PDO en un scorecard?", "Puntos para duplicar las chances: cuántos puntos hay que sumar para que las chances de ser bueno se dupliquen. Con un PDO de 20, un cliente con 620 puntos tiene el doble de chances que uno con 600."),
             ("¿Un scorecard es lo mismo que un score de crédito?", "El scorecard es el modelo, la tabla de puntos; el score es el total que cada solicitante obtiene con él."),
             ("¿Siguen teniendo sentido los scorecards con machine learning?", "Sí, como referencia transparente y donde la regulación los favorece. Comparar un scorecard con un retador de machine learning sobre los mismos datos muestra cuánto aporta cada uno.")],
        MORE=[("peso-de-la-evidencia-woe.html", "Peso de la evidencia (WoE)"), ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="o-que-e-scorecard-de-credito.html", TERM="Scorecard de crédito",
        TITLE="Scorecard de crédito: como funcionam os pontos, as chances e a PD",
        DESC="O que é um scorecard de crédito, como os atributos viram pontos, como os pontos se relacionam com as chances e a probabilidade de inadimplência (pontos para dobrar as chances), um exemplo resolvido e como se compara ao machine learning.",
        SHORT="Um scorecard de crédito transforma as características de um proponente em pontos e os soma em uma pontuação. Cada pontuação corresponde a chances de ser bom cliente, então o credor pode lê-la, explicá-la e aplicá-la com facilidade. A maioria é construída com regressão logística sobre variáveis agrupadas em faixas.",
        SECTIONS=[
            ("Como um scorecard é construído", ul(["Agrupe cada variável em faixas (por exemplo idade 18–24, 25–29, 30–39…), muitas vezes com o <a href=\"peso-da-evidencia-woe.html\">peso da evidência</a>.",
                                                  "Ajuste uma regressão logística sobre as variáveis agrupadas.",
                                                  "Escale os coeficientes em pontos, de modo que uma pontuação escolhida tenha chances escolhidas e um número fixo de pontos dobre as chances (PDO).",
                                                  "Valide a ordenação (Gini, KS), a calibração e a estabilidade antes de usar."])),
            ("Pontos, chances e PD", FORMULA.format("Pontuação = Offset + Fator × ln(chances) &nbsp;·&nbsp; Fator = PDO ÷ ln(2)")
             + "<p><strong>Exemplo (ilustrativo):</strong> um scorecard escalado para que 600 pontos signifiquem chances de 50 para 1, e cada 20 pontos dobrem as chances (Fator 28,85, Offset 487,1).</p>"
             + table(["Pontuação", "Chances bom : mau", "Probabilidade de inadimplência"], [["560", "12,5 : 1", "7,4%"], ["580", "25 : 1", "3,8%"], ["600", "50 : 1", "2,0%"], ["620", "100 : 1", "1,0%"], ["640", "200 : 1", "0,5%"]])
             + "<p>Um proponente com 300 pontos base, 70 por ter entre 30 e 39 anos, 80 por mais de cinco anos no emprego, 90 por usar menos de 30% dos seus limites e 60 por não ter atrasos em 12 meses soma 600: chances de 50 para 1, cerca de 2% de probabilidade de inadimplência.</p>"),
            ("Scorecards e machine learning", "<p>Um scorecard é fácil de ler e de explicar, por isso reguladores e comitês de crédito o conhecem bem. Modelos de machine learning como gradient boosting costumam ordenar melhor porque captam relações não lineares e interações. Muitos credores comparam os dois nos mesmos dados e escolhem por ordenação, estabilidade, explicabilidade e impacto econômico.</p>"),
            ("Como a Thorcast.AI ajuda", ul(["O AutoML treina regressões logísticas regularizadas (ridge, lasso e elastic net) junto com random forest, XGBoost, LightGBM e CatBoost, e o MJÖ apresenta o campeão com Gini, KS e curva ROC.",
                                             "Ao preparar os dados você pode agrupar variáveis por largura igual, frequência igual, cortes ótimos ou manuais.",
                                             "O Champion–Challenger mostra o scorecard de cada modelo por quintis, decis ou vintis, com a taxa de eventos por faixa, e compara o seu scorecard atual com um modelo novo."])),
        ],
        FAQ=[("O que significa PDO em um scorecard?", "Pontos para dobrar as chances: quantos pontos é preciso somar para que as chances de ser bom dobrem. Com PDO de 20, um cliente com 620 pontos tem o dobro das chances de um com 600."),
             ("Scorecard é o mesmo que score de crédito?", "O scorecard é o modelo, a tabela de pontos; o score é o total que cada proponente obtém com ele."),
             ("Scorecards ainda fazem sentido com machine learning?", "Sim, como referência transparente e onde a regulação os favorece. Comparar um scorecard com um desafiante de machine learning nos mesmos dados mostra quanto cada um agrega.")],
        MORE=[("peso-da-evidencia-woe.html", "Peso da evidência (WoE)"), ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- LGD
LGD = {
    "en": dict(
        FILE="loss-given-default.html", TERM="Loss given default (LGD)",
        TITLE="Loss given default (LGD): formula, example and how it is modeled",
        DESC="What loss given default (LGD) is, how to calculate it from recoveries, costs and discounting, a worked example, what drives it and how it combines with PD and EAD into expected loss.",
        SHORT="Loss given default (LGD) is the share of the exposure a lender loses when a borrower defaults, after recoveries and collection costs. It equals one minus the recovery rate and, with PD and EAD, determines expected loss.",
        SECTIONS=[
            ("Formula", FORMULA.format("LGD = 1 − (present value of recoveries − collection costs) ÷ EAD &nbsp;·&nbsp; Expected loss = PD × LGD × EAD")
             + "<p>Recoveries are discounted to the date of default because money recovered two years later is worth less. Costs include collections staff, agencies and legal fees.</p>"),
            ("Worked example (illustrative figures)", table(["Item", "Amount"], [["Exposure at default (EAD)", "10,000"], ["Recoveries over 18 months", "6,500"], ["Present value of recoveries", "6,000"], ["Collection costs", "−500"], ["Net recovery", "5,500 (55%)"], ["<strong>LGD</strong>", "<strong>45%</strong>"]])
             + "<p>With a PD of 4%, the expected loss of this loan is 0.04 × 0.45 × 10,000 = 180.</p>"),
            ("What drives LGD", ul(["<strong>Collateral:</strong> secured loans, such as mortgages or auto loans, usually have a much lower LGD than unsecured consumer credit.",
                                    "<strong>Seniority and guarantees.</strong>",
                                    "<strong>Collections strategy:</strong> who is contacted, when and with which offer changes how much is recovered.",
                                    "<strong>Economic cycle:</strong> recoveries tend to fall in downturns, which is why regulators ask for downturn LGD."])),
            ("How Thorcast.AI helps", ul(["AutoML trains regression models (linear, Huber, random forest, XGBoost, LightGBM and CatBoost), which suit continuous targets such as the recovery rate or the amount recovered.",
                                          "Collections models rank overdue accounts by propensity to pay, contact success and acceptance of a payment arrangement, the levers that lower LGD.",
                                          "Decision layers for collections show recovered value and cost for each strategy at every cutoff."])),
        ],
        FAQ=[("What is a typical LGD?", "It depends on the product and collateral. Secured loans often have LGDs well below 30%, while unsecured consumer credit can exceed 60%. Measure it on your own recoveries."),
             ("What is the difference between LGD and recovery rate?", "They are complements: LGD = 1 − recovery rate, where the recovery rate is net of costs and discounted."),
             ("What is downturn LGD?", "The LGD expected in an economic downturn, when recoveries are usually lower. Capital models under internal-ratings approaches require it.")],
        MORE=[("credit-risk-model.html", "Credit risk model (PD, LGD, EAD)"), ("probability-of-default.html", "Probability of default (PD)"), ("roll-rate-analysis.html", "Roll rate analysis"), ("collections-model-propensity-to-pay.html", "Collections model"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="perdida-dado-el-incumplimiento-lgd.html", TERM="Pérdida dado el incumplimiento (LGD)",
        TITLE="Pérdida dado el incumplimiento (LGD): fórmula, ejemplo y cómo se modela",
        DESC="Qué es la pérdida dado el incumplimiento (LGD), cómo calcularla a partir de recuperaciones, costos y descuento, un ejemplo resuelto, qué la determina y cómo se combina con la PD y la EAD en la pérdida esperada.",
        SHORT="La pérdida dado el incumplimiento (LGD, por loss given default) es la parte de la exposición que pierde el prestamista cuando un deudor incumple, después de las recuperaciones y los costos de cobranza. Es igual a uno menos la tasa de recuperación y, junto con la PD y la EAD, determina la pérdida esperada.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("LGD = 1 − (valor presente de las recuperaciones − costos de cobranza) ÷ EAD &nbsp;·&nbsp; Pérdida esperada = PD × LGD × EAD")
             + "<p>Las recuperaciones se descuentan a la fecha del incumplimiento porque el dinero recuperado dos años después vale menos. Los costos incluyen el equipo de cobranza, las agencias y los gastos legales.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Concepto", "Monto"], [["Exposición al incumplimiento (EAD)", "10.000"], ["Recuperaciones en 18 meses", "6.500"], ["Valor presente de las recuperaciones", "6.000"], ["Costos de cobranza", "−500"], ["Recuperación neta", "5.500 (55 %)"], ["<strong>LGD</strong>", "<strong>45 %</strong>"]])
             + "<p>Con una PD de 4 %, la pérdida esperada de este crédito es 0,04 × 0,45 × 10.000 = 180.</p>"),
            ("Qué determina la LGD", ul(["<strong>Garantías:</strong> los créditos con garantía, como hipotecarios o automotrices, suelen tener una LGD mucho menor que el crédito de consumo sin garantía.",
                                        "<strong>Prelación y avales.</strong>",
                                        "<strong>Estrategia de cobranza:</strong> a quién se contacta, cuándo y con qué oferta cambia cuánto se recupera.",
                                        "<strong>Ciclo económico:</strong> las recuperaciones tienden a caer en las crisis, por eso los reguladores piden una LGD de recesión (downturn)."])),
            ("Cómo ayuda Thorcast.AI", ul(["AutoML entrena modelos de regresión (lineal, Huber, random forest, XGBoost, LightGBM y CatBoost), adecuados para objetivos continuos como la tasa de recuperación o el monto recuperado.",
                                           "Los modelos de cobranza ordenan las cuentas atrasadas por propensión a pagar, éxito de contacto y aceptación de un acuerdo de pago, las palancas que bajan la LGD.",
                                           "Las capas de decisión de cobranza muestran el valor recuperado y el costo de cada estrategia en cada punto de corte."])),
        ],
        FAQ=[("¿Cuál es una LGD típica?", "Depende del producto y de la garantía. Los créditos con garantía suelen tener LGD muy por debajo del 30 %, mientras que el consumo sin garantía puede superar el 60 %. Mídela con tus propias recuperaciones."),
             ("¿Qué diferencia hay entre LGD y tasa de recuperación?", "Son complementarias: LGD = 1 − tasa de recuperación, donde la tasa de recuperación es neta de costos y descontada."),
             ("¿Qué es la LGD de recesión (downturn)?", "La LGD esperada en una crisis económica, cuando las recuperaciones suelen ser menores. La exigen los modelos de capital de los enfoques de calificaciones internas.")],
        MORE=[("modelo-de-riesgo-de-credito.html", "Modelo de riesgo de crédito (PD, LGD, EAD)"), ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("tasas-de-rodamiento-roll-rate.html", "Tasas de rodamiento (roll rate)"), ("modelo-de-cobranza-propension-a-pagar.html", "Modelo de cobranza"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="perda-dada-a-inadimplencia-lgd.html", TERM="Perda dada a inadimplência (LGD)",
        TITLE="Perda dada a inadimplência (LGD): fórmula, exemplo e como é modelada",
        DESC="O que é a perda dada a inadimplência (LGD), como calculá-la a partir de recuperações, custos e desconto, um exemplo resolvido, o que a determina e como se combina com a PD e a EAD na perda esperada.",
        SHORT="A perda dada a inadimplência (LGD, de loss given default) é a parte da exposição que o credor perde quando um tomador fica inadimplente, depois das recuperações e dos custos de cobrança. É igual a um menos a taxa de recuperação e, junto com a PD e a EAD, determina a perda esperada.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("LGD = 1 − (valor presente das recuperações − custos de cobrança) ÷ EAD &nbsp;·&nbsp; Perda esperada = PD × LGD × EAD")
             + "<p>As recuperações são descontadas para a data da inadimplência porque o dinheiro recuperado dois anos depois vale menos. Os custos incluem a equipe de cobrança, as agências e as despesas jurídicas.</p>"),
            ("Exemplo resolvido (números ilustrativos)", table(["Item", "Valor"], [["Exposição na inadimplência (EAD)", "10.000"], ["Recuperações em 18 meses", "6.500"], ["Valor presente das recuperações", "6.000"], ["Custos de cobrança", "−500"], ["Recuperação líquida", "5.500 (55%)"], ["<strong>LGD</strong>", "<strong>45%</strong>"]])
             + "<p>Com PD de 4%, a perda esperada deste empréstimo é 0,04 × 0,45 × 10.000 = 180.</p>"),
            ("O que determina a LGD", ul(["<strong>Garantias:</strong> empréstimos com garantia, como imobiliário ou de veículos, costumam ter LGD bem menor que o crédito pessoal sem garantia.",
                                          "<strong>Senioridade e avais.</strong>",
                                          "<strong>Estratégia de cobrança:</strong> quem é contatado, quando e com qual oferta muda quanto se recupera.",
                                          "<strong>Ciclo econômico:</strong> as recuperações tendem a cair nas crises, por isso os reguladores pedem a LGD de recessão (downturn)."])),
            ("Como a Thorcast.AI ajuda", ul(["O AutoML treina modelos de regressão (linear, Huber, random forest, XGBoost, LightGBM e CatBoost), adequados para alvos contínuos como a taxa de recuperação ou o valor recuperado.",
                                             "Os modelos de cobrança ordenam as contas em atraso por propensão a pagar, sucesso de contato e aceitação de um acordo de pagamento, as alavancas que reduzem a LGD.",
                                             "As camadas de decisão de cobrança mostram o valor recuperado e o custo de cada estratégia em cada ponto de corte."])),
        ],
        FAQ=[("Qual é uma LGD típica?", "Depende do produto e da garantia. Empréstimos com garantia costumam ter LGD bem abaixo de 30%, enquanto o crédito pessoal sem garantia pode passar de 60%. Meça com as suas próprias recuperações."),
             ("Qual a diferença entre LGD e taxa de recuperação?", "São complementares: LGD = 1 − taxa de recuperação, sendo a taxa de recuperação líquida de custos e descontada."),
             ("O que é a LGD de recessão (downturn)?", "A LGD esperada em uma crise econômica, quando as recuperações costumam ser menores. Os modelos de capital das abordagens de classificação interna a exigem.")],
        MORE=[("modelo-de-risco-de-credito.html", "Modelo de risco de crédito (PD, LGD, EAD)"), ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("taxa-de-rolagem-roll-rate.html", "Taxa de rolagem (roll rate)"), ("modelo-de-cobranca-propensao-a-pagar.html", "Modelo de cobrança"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Target leakage
LEAKAGE = {
    "en": dict(
        FILE="target-leakage.html", TERM="Target leakage",
        TITLE="Target leakage in machine learning: examples and how to prevent it",
        DESC="What target leakage is, typical leaky variables in credit, churn and fraud models, warning signs such as an AUC above 0.95, a worked example and how to prevent it.",
        SHORT="Target leakage happens when a model is trained with information that would not be available at the moment of the decision, usually because it is recorded after the outcome. The model looks excellent in testing and then fails in production.",
        SECTIONS=[
            ("Typical leaky variables", table(["Model", "Leaky variable", "Why it leaks"], [["Credit origination", "Days past due, collections flag", "They only exist after the loan is granted and goes bad"], ["Credit origination", "Charge-off amount, account closing date", "They describe the outcome itself"], ["Churn", "Cancellation request date, retention offer accepted", "They are recorded during the exit"], ["Fraud", "Chargeback flag", "It is the confirmation of the fraud"]])),
            ("Warning signs", ul(["An AUC above 0.95, or a Gini above 0.90, on an application model.", "One variable explains almost all the predictive power.", "A large drop in performance between the test set and production.", "Variables whose names describe what happens after the decision: <em>days_past_due</em>, <em>closed_date</em>, <em>charge_off_amount</em>."])),
            ("Worked example (illustrative figures)", table(["", "Gini in test", "Gini in production"], [["With a leaky variable (collections flag)", "0.92", "0.41"], ["Without it", "0.48", "0.46"]])
             + "<p>The leaky model looked far better in testing and was worse in production. The clean model kept almost all its power once deployed.</p>"),
            ("How to prevent it", ul(["Build every row as a snapshot at the decision date: only information known at that moment.", "Split out of time: train on older periods and test on the most recent.", "Review every variable whose importance is unusually high.", "Enrich with external data as it was at the decision date, not as it is today."])),
            ("How Thorcast.AI helps", ul(["MJÖ scans for leakage candidates, such as columns whose names suggest information recorded after the decision, and asks you to review or disable them before training.", "It flags metrics that are too good to be true, such as an AUC above 0.95.", "The Date Vintages split trains on older periods and tests on the most recent ones, and Model Monitoring shows when production performance falls below the modeling values."])),
        ],
        FAQ=[("What is the difference between target leakage and overfitting?", "Overfitting means the model memorizes noise in the training data. Target leakage means it uses information it will not have at decision time. Both inflate test results, but leakage can survive a correct train–test split."),
             ("Can target leakage happen with external data?", "Yes, if the external data is taken as it is today instead of as it was at the moment of each decision."),
             ("How do I check a model for leakage?", "Look at the most important variables and ask, for each one, whether you would know its value at the moment of the decision. Then compare test and recent out-of-time results.")],
        MORE=[("vintage-analysis.html", "Vintage analysis"), ("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("weight-of-evidence.html", "Weight of evidence (WoE)"), ("automl-platform.html", "AutoML platform"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="fuga-de-informacion-target-leakage.html", TERM="Fuga de información del objetivo (target leakage)",
        TITLE="Fuga de información (target leakage) en machine learning: ejemplos y cómo evitarla",
        DESC="Qué es la fuga de información del objetivo (target leakage), variables típicas que filtran el resultado en modelos de crédito, fuga y fraude, señales de alerta como un AUC sobre 0,95, un ejemplo resuelto y cómo evitarla.",
        SHORT="La fuga de información del objetivo (target leakage) ocurre cuando un modelo se entrena con información que no estaría disponible en el momento de la decisión, normalmente porque se registra después del resultado. El modelo se ve excelente en la prueba y luego falla en producción.",
        SECTIONS=[
            ("Variables que suelen filtrar el resultado", table(["Modelo", "Variable con fuga", "Por qué filtra"], [["Originación de crédito", "Días de mora, marca de cobranza", "Solo existen después de otorgado el crédito y de que cae en mora"], ["Originación de crédito", "Monto castigado, fecha de cierre de la cuenta", "Describen el propio resultado"], ["Fuga de clientes", "Fecha de solicitud de baja, oferta de retención aceptada", "Se registran durante la salida"], ["Fraude", "Marca de contracargo", "Es la confirmación del fraude"]])),
            ("Señales de alerta", ul(["Un AUC sobre 0,95, o un Gini sobre 0,90, en un modelo de originación.", "Una variable explica casi todo el poder predictivo.", "Una gran caída del desempeño entre la prueba y producción.", "Variables cuyo nombre describe lo que pasa después de la decisión: <em>dias_mora</em>, <em>fecha_cierre</em>, <em>monto_castigado</em>."])),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["", "Gini en prueba", "Gini en producción"], [["Con una variable con fuga (marca de cobranza)", "0,92", "0,41"], ["Sin ella", "0,48", "0,46"]])
             + "<p>El modelo con fuga se veía mucho mejor en la prueba y fue peor en producción. El modelo limpio conservó casi todo su poder una vez desplegado.</p>"),
            ("Cómo evitarla", ul(["Arma cada fila como una foto a la fecha de la decisión: solo la información conocida en ese momento.", "Divide en el tiempo: entrena con períodos antiguos y prueba con los más recientes.", "Revisa toda variable con una importancia inusualmente alta.", "Enriquece con datos externos tal como estaban a la fecha de la decisión, no como están hoy."])),
            ("Cómo ayuda Thorcast.AI", ul(["MJÖ busca candidatas a fuga, como columnas cuyo nombre sugiere información registrada después de la decisión, y te pide revisarlas o desactivarlas antes de entrenar.", "Avisa cuando una métrica es demasiado buena para ser cierta, como un AUC sobre 0,95.", "La división Date Vintages entrena con períodos antiguos y prueba con los más recientes, y Model Monitoring muestra cuándo el desempeño en producción cae bajo el del modelamiento."])),
        ],
        FAQ=[("¿Qué diferencia hay entre fuga de información y sobreajuste?", "El sobreajuste es cuando el modelo memoriza ruido de los datos de entrenamiento. La fuga es cuando usa información que no tendrá al momento de decidir. Ambos inflan los resultados de prueba, pero la fuga puede sobrevivir a una división correcta entre entrenamiento y prueba."),
             ("¿Puede haber fuga con datos externos?", "Sí, si los datos externos se toman como están hoy en lugar de como estaban en el momento de cada decisión."),
             ("¿Cómo reviso si un modelo tiene fuga?", "Mira las variables más importantes y pregúntate, para cada una, si conocerías su valor en el momento de la decisión. Luego compara los resultados de prueba con los de un período reciente fuera de muestra.")],
        MORE=[("analisis-de-cosechas-vintage.html", "Análisis de cosechas (vintage)"), ("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("peso-de-la-evidencia-woe.html", "Peso de la evidencia (WoE)"), ("plataforma-automl.html", "Plataforma de AutoML"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="vazamento-de-dados-target-leakage.html", TERM="Vazamento do alvo (target leakage)",
        TITLE="Vazamento de dados (target leakage) em machine learning: exemplos e como evitar",
        DESC="O que é o vazamento do alvo (target leakage), variáveis típicas que vazam o resultado em modelos de crédito, churn e fraude, sinais de alerta como um AUC acima de 0,95, um exemplo resolvido e como evitar.",
        SHORT="O vazamento do alvo (target leakage) acontece quando um modelo é treinado com informação que não estaria disponível no momento da decisão, normalmente porque é registrada depois do resultado. O modelo parece excelente no teste e depois falha em produção.",
        SECTIONS=[
            ("Variáveis que costumam vazar o resultado", table(["Modelo", "Variável com vazamento", "Por que vaza"], [["Concessão de crédito", "Dias de atraso, marca de cobrança", "Só existem depois de o crédito ser concedido e entrar em atraso"], ["Concessão de crédito", "Valor baixado a prejuízo, data de encerramento da conta", "Descrevem o próprio resultado"], ["Churn", "Data do pedido de cancelamento, oferta de retenção aceita", "São registradas durante a saída"], ["Fraude", "Marca de chargeback", "É a confirmação da fraude"]])),
            ("Sinais de alerta", ul(["Um AUC acima de 0,95, ou um Gini acima de 0,90, em um modelo de concessão.", "Uma variável explica quase todo o poder preditivo.", "Uma grande queda de desempenho entre o teste e a produção.", "Variáveis cujo nome descreve o que acontece depois da decisão: <em>dias_atraso</em>, <em>data_encerramento</em>, <em>valor_prejuizo</em>."])),
            ("Exemplo resolvido (números ilustrativos)", table(["", "Gini no teste", "Gini em produção"], [["Com uma variável com vazamento (marca de cobrança)", "0,92", "0,41"], ["Sem ela", "0,48", "0,46"]])
             + "<p>O modelo com vazamento parecia muito melhor no teste e foi pior em produção. O modelo limpo manteve quase todo o seu poder depois de implantado.</p>"),
            ("Como evitar", ul(["Monte cada linha como uma foto na data da decisão: só a informação conhecida naquele momento.", "Divida no tempo: treine com períodos antigos e teste com os mais recentes.", "Revise toda variável com importância anormalmente alta.", "Enriqueça com dados externos como estavam na data da decisão, não como estão hoje."])),
            ("Como a Thorcast.AI ajuda", ul(["O MJÖ procura candidatas a vazamento, como colunas cujo nome sugere informação registrada depois da decisão, e pede para você revisá-las ou desativá-las antes de treinar.", "Avisa quando uma métrica é boa demais para ser verdade, como um AUC acima de 0,95.", "A divisão Date Vintages treina com períodos antigos e testa com os mais recentes, e o Model Monitoring mostra quando o desempenho em produção cai abaixo do da modelagem."])),
        ],
        FAQ=[("Qual a diferença entre vazamento e overfitting?", "Overfitting é quando o modelo memoriza ruído dos dados de treino. Vazamento é quando usa informação que não terá no momento da decisão. Os dois inflam os resultados de teste, mas o vazamento pode sobreviver a uma divisão correta entre treino e teste."),
             ("Pode haver vazamento com dados externos?", "Sim, se os dados externos forem usados como estão hoje em vez de como estavam no momento de cada decisão."),
             ("Como verifico se um modelo tem vazamento?", "Olhe as variáveis mais importantes e pergunte, para cada uma, se você saberia o valor dela no momento da decisão. Depois compare os resultados de teste com os de um período recente fora da amostra.")],
        MORE=[("analise-de-safras-vintage.html", "Análise de safras (vintage)"), ("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("peso-da-evidencia-woe.html", "Peso da evidência (WoE)"), ("plataforma-de-automl.html", "Plataforma de AutoML"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Lift
LIFT = {
    "en": dict(
        FILE="lift-chart.html", TERM="Lift (lift chart and gains)",
        TITLE="Lift chart and cumulative gains: how to read model lift",
        DESC="What lift means for a predictive model, how to calculate lift and cumulative gains by decile, a worked churn example (top 20% captures 50% of churners) and how to use lift to size campaigns.",
        SHORT="Lift measures how many times more events a model finds in a group of customers than random selection would. A lift of 3 in the top 10% means that group has three times the average event rate, for example three times as many customers about to churn.",
        SECTIONS=[
            ("Formula", FORMULA.format("Lift (top x%) = event rate in the top x% ÷ overall event rate &nbsp;·&nbsp; Cumulative gain (top x%) = share of all events found in the top x%")),
            ("Worked example (illustrative figures)", "<p>A churn model scores 100,000 customers, 5% of whom will leave.</p>"
             + table(["Customers contacted (ranked by score)", "Share of churners found", "Lift"], [["Top 10%", "30%", "3.0"], ["Top 20%", "50%", "2.5"], ["Top 30%", "62%", "2.1"], ["Top 50%", "80%", "1.6"], ["All", "100%", "1.0"]])
             + "<p>Contacting the top 20% reaches half of the customers who would leave, with a fifth of the effort. Whether to stop at 20% or go to 30% depends on the cost of the offer and the value of each customer kept.</p>"),
            ("How lift is used", ul(["<strong>Campaign sizing:</strong> retention, cross-sell and collections teams decide how many customers to contact.", "<strong>Model comparison:</strong> two models with a similar AUC can differ in the top deciles, where the budget is spent.", "<strong>Business case:</strong> lift turns a model metric into extra customers retained, sold or recovered."])),
            ("How Thorcast.AI helps", ul(["Champion–Challenger shows the event rate of each model by quintiles, deciles or vigintiles, and a differential scorecard band by band.", "Decision layers for churn, propensity to buy, cross-sell and collections turn the ranking into the expected return at every cutoff.", "MJÖ explains in plain language which customers the model ranks first and why."])),
        ],
        FAQ=[("What is a good lift?", "It depends on the use case. In churn and cross-sell, a lift of 2 to 4 in the top decile is common. Compare it with your current selection method, not only with random selection."),
             ("What is the difference between lift and cumulative gains?", "Gains show the share of all events captured up to a point; lift divides that share by the share of customers contacted. Both come from the same ranking."),
             ("Is lift better than AUC?", "They answer different questions. AUC summarizes the whole ranking; lift focuses on the top groups where campaigns act.")],
        MORE=[("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("ks-statistic-credit-scoring.html", "KS statistic"), ("what-is-churn.html", "What is churn"), ("churn-prediction-software.html", "Churn prediction software"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="curva-lift-modelo-predictivo.html", TERM="Lift (curva lift y ganancias)",
        TITLE="Curva lift y ganancias acumuladas: cómo leer el lift de un modelo",
        DESC="Qué significa el lift en un modelo predictivo, cómo calcular el lift y las ganancias acumuladas por decil, un ejemplo de fuga de clientes (el 20 % superior concentra el 50 % de las bajas) y cómo usarlo para dimensionar campañas.",
        SHORT="El lift mide cuántas veces más eventos encuentra un modelo en un grupo de clientes que una selección al azar. Un lift de 3 en el 10 % superior significa que ese grupo tiene el triple de la tasa promedio de eventos, por ejemplo el triple de clientes a punto de irse.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("Lift (x % superior) = tasa de eventos en el x % superior ÷ tasa de eventos total &nbsp;·&nbsp; Ganancia acumulada (x % superior) = parte de todos los eventos encontrada en el x % superior")),
            ("Ejemplo resuelto (cifras ilustrativas)", "<p>Un modelo de fuga puntúa a 100.000 clientes, de los cuales el 5 % se irá.</p>"
             + table(["Clientes contactados (ordenados por score)", "Parte de las bajas encontradas", "Lift"], [["10 % superior", "30 %", "3,0"], ["20 % superior", "50 %", "2,5"], ["30 % superior", "62 %", "2,1"], ["50 % superior", "80 %", "1,6"], ["Todos", "100 %", "1,0"]])
             + "<p>Contactar al 20 % superior llega a la mitad de los clientes que se irían, con un quinto del esfuerzo. Parar en 20 % o llegar a 30 % depende del costo de la oferta y del valor de cada cliente retenido.</p>"),
            ("Para qué se usa", ul(["<strong>Dimensionar campañas:</strong> los equipos de retención, venta cruzada y cobranza deciden a cuántos clientes contactar.", "<strong>Comparar modelos:</strong> dos modelos con un AUC parecido pueden diferir en los primeros deciles, donde se gasta el presupuesto.", "<strong>Caso de negocio:</strong> el lift convierte una métrica del modelo en clientes adicionales retenidos, vendidos o recuperados."])),
            ("Cómo ayuda Thorcast.AI", ul(["Champion–Challenger muestra la tasa de eventos de cada modelo por quintiles, deciles o veintiles, y un scorecard diferencial tramo a tramo.", "Las capas de decisión de fuga, propensión de compra, venta cruzada y cobranza convierten el ordenamiento en el retorno esperado en cada punto de corte.", "MJÖ explica en lenguaje claro a qué clientes ordena primero el modelo y por qué."])),
        ],
        FAQ=[("¿Qué lift es bueno?", "Depende del caso de uso. En fuga y venta cruzada es común un lift de 2 a 4 en el primer decil. Compáralo con tu método de selección actual, no solo con el azar."),
             ("¿Qué diferencia hay entre lift y ganancias acumuladas?", "Las ganancias muestran la parte de todos los eventos capturada hasta un punto; el lift divide esa parte por la proporción de clientes contactados. Ambos salen del mismo ordenamiento."),
             ("¿El lift es mejor que el AUC?", "Responden preguntas distintas. El AUC resume todo el ordenamiento; el lift se enfoca en los primeros grupos, donde actúan las campañas.")],
        MORE=[("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("estadistico-ks-kolmogorov-smirnov.html", "Estadístico KS"), ("que-es-churn.html", "Qué es el churn"), ("software-prediccion-churn.html", "Software de predicción de churn"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="curva-lift-modelo-preditivo.html", TERM="Lift (curva lift e ganhos)",
        TITLE="Curva lift e ganhos acumulados: como ler o lift de um modelo",
        DESC="O que significa o lift em um modelo preditivo, como calcular o lift e os ganhos acumulados por decil, um exemplo de churn (os 20% do topo concentram 50% dos cancelamentos) e como usá-lo para dimensionar campanhas.",
        SHORT="O lift mede quantas vezes mais eventos um modelo encontra em um grupo de clientes do que uma seleção ao acaso. Um lift de 3 nos 10% do topo significa que esse grupo tem o triplo da taxa média de eventos, por exemplo o triplo de clientes prestes a sair.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("Lift (x% do topo) = taxa de eventos nos x% do topo ÷ taxa de eventos total &nbsp;·&nbsp; Ganho acumulado (x% do topo) = parte de todos os eventos encontrada nos x% do topo")),
            ("Exemplo resolvido (números ilustrativos)", "<p>Um modelo de churn pontua 100.000 clientes, dos quais 5% vão sair.</p>"
             + table(["Clientes contatados (ordenados pelo score)", "Parte dos cancelamentos encontrada", "Lift"], [["10% do topo", "30%", "3,0"], ["20% do topo", "50%", "2,5"], ["30% do topo", "62%", "2,1"], ["50% do topo", "80%", "1,6"], ["Todos", "100%", "1,0"]])
             + "<p>Contatar os 20% do topo alcança metade dos clientes que sairiam, com um quinto do esforço. Parar em 20% ou ir até 30% depende do custo da oferta e do valor de cada cliente retido.</p>"),
            ("Para que serve", ul(["<strong>Dimensionar campanhas:</strong> as equipes de retenção, venda cruzada e cobrança decidem quantos clientes contatar.", "<strong>Comparar modelos:</strong> dois modelos com AUC parecido podem diferir nos primeiros decis, onde o orçamento é gasto.", "<strong>Caso de negócio:</strong> o lift transforma uma métrica do modelo em clientes adicionais retidos, vendidos ou recuperados."])),
            ("Como a Thorcast.AI ajuda", ul(["O Champion–Challenger mostra a taxa de eventos de cada modelo por quintis, decis ou vintis, e um scorecard diferencial faixa a faixa.", "As camadas de decisão de churn, propensão de compra, venda cruzada e cobrança transformam a ordenação no retorno esperado em cada ponto de corte.", "O MJÖ explica em linguagem clara quais clientes o modelo ordena primeiro e por quê."])),
        ],
        FAQ=[("Que lift é bom?", "Depende do caso de uso. Em churn e venda cruzada é comum um lift de 2 a 4 no primeiro decil. Compare com o seu método de seleção atual, não só com o acaso."),
             ("Qual a diferença entre lift e ganhos acumulados?", "Os ganhos mostram a parte de todos os eventos capturada até um ponto; o lift divide essa parte pela proporção de clientes contatados. Os dois vêm da mesma ordenação."),
             ("O lift é melhor que o AUC?", "Respondem perguntas diferentes. O AUC resume toda a ordenação; o lift foca nos primeiros grupos, onde as campanhas atuam.")],
        MORE=[("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("estatistica-ks-kolmogorov-smirnov.html", "Estatística KS"), ("o-que-e-churn.html", "O que é churn"), ("software-de-previsao-de-churn.html", "Software de previsão de churn"), ("glossario.html", "Glossário completo")]),
}



# ---------------------------------------------------------------- Calibration
CALIB = {
    "en": dict(
        FILE="model-calibration.html", TERM="Model calibration",
        TITLE="Model calibration: when predicted probabilities match reality",
        DESC="What model calibration means, how to check it band by band and with a calibration curve, a worked example of a model that underestimates risk, and how Platt scaling and isotonic regression fix it.",
        SHORT="A model is calibrated when its predicted probabilities match observed frequencies: among customers with a predicted 5% default probability, about 5 in 100 actually default. Ranking well and being calibrated are different properties, and pricing, provisions and cutoffs need both.",
        SECTIONS=[
            ("How to check calibration", ul(["Group customers into bands by predicted probability (for example deciles).", "Compare the average predicted probability with the observed event rate in each band.", "Plot both on a calibration curve: a calibrated model follows the diagonal.", "Repeat on recent data: calibration drifts when the population or the economy changes."])),
            ("Worked example (illustrative figures)", table(["Band", "Predicted default rate", "Observed default rate"], [["Low risk", "2%", "4%"], ["Medium risk", "5%", "9%"], ["High risk", "10%", "17%"]])
             + "<p>The model ranks correctly, since each band is riskier than the previous one, but it underestimates risk by almost half. Priced on these probabilities, the portfolio would be underpriced and under-provisioned. Recalibrating keeps the ranking and corrects the levels.</p>"),
            ("How to recalibrate", ul(["<strong>Platt scaling:</strong> fits a logistic curve that maps the model's scores to corrected probabilities.", "<strong>Isotonic regression:</strong> a flexible, monotonic mapping, useful with enough data.", "<strong>Intercept adjustment:</strong> shifts all probabilities when only the average default rate changed."])
             + "<p>Recalibration does not change the order of customers, so Gini and KS stay the same.</p>"),
            ("How Thorcast.AI helps", ul(["The evaluation metrics of every classification model include a calibration chart, next to Gini, KS, ROC and scorebands.", "Reject inference offers Platt scaling or isotonic regression to calibrate probabilities.", "Model Monitoring compares modeling and observed bad rates by score decile and recommends recalibration when both the population and the model's performance have moved."])),
        ],
        FAQ=[("Does a high Gini mean the model is calibrated?", "No. Gini measures ranking; calibration measures whether the probability levels are right. A model can rank very well and still predict too few or too many defaults."),
             ("When does calibration matter most?", "Whenever you act on the probability itself: pricing, provisions, expected-loss calculations and cutoffs based on economics."),
             ("Why does a model lose calibration?", "Because the population, the product, the policy or the economic cycle changed after the model was trained.")],
        MORE=[("probability-of-default.html", "Probability of default (PD)"), ("model-drift.html", "Model drift"), ("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("population-stability-index.html", "Population Stability Index (PSI)"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="calibracion-de-modelos.html", TERM="Calibración de modelos",
        TITLE="Calibración de modelos: cuando las probabilidades coinciden con la realidad",
        DESC="Qué significa calibrar un modelo, cómo revisarlo tramo a tramo y con una curva de calibración, un ejemplo de un modelo que subestima el riesgo y cómo lo corrigen Platt scaling y la regresión isotónica.",
        SHORT="Un modelo está calibrado cuando sus probabilidades predichas coinciden con las frecuencias observadas: entre los clientes con 5 % de probabilidad de incumplimiento predicha, unos 5 de cada 100 incumplen de verdad. Ordenar bien y estar calibrado son propiedades distintas, y los precios, las provisiones y los puntos de corte necesitan ambas.",
        SECTIONS=[
            ("Cómo revisar la calibración", ul(["Agrupa a los clientes en tramos según la probabilidad predicha (por ejemplo deciles).", "Compara la probabilidad promedio predicha con la tasa de eventos observada en cada tramo.", "Grafica ambas en una curva de calibración: un modelo calibrado sigue la diagonal.", "Repite con datos recientes: la calibración se desvía cuando cambian la población o la economía."])),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Tramo", "Incumplimiento predicho", "Incumplimiento observado"], [["Riesgo bajo", "2 %", "4 %"], ["Riesgo medio", "5 %", "9 %"], ["Riesgo alto", "10 %", "17 %"]])
             + "<p>El modelo ordena bien, porque cada tramo es más riesgoso que el anterior, pero subestima el riesgo en casi la mitad. Con estos precios la cartera quedaría subvalorada y con provisiones insuficientes. Recalibrar mantiene el orden y corrige los niveles.</p>"),
            ("Cómo recalibrar", ul(["<strong>Platt scaling:</strong> ajusta una curva logística que transforma los scores del modelo en probabilidades corregidas.", "<strong>Regresión isotónica:</strong> una transformación flexible y monótona, útil cuando hay suficientes datos.", "<strong>Ajuste del intercepto:</strong> desplaza todas las probabilidades cuando solo cambió la tasa promedio de incumplimiento."])
             + "<p>Recalibrar no cambia el orden de los clientes, así que el Gini y el KS se mantienen.</p>"),
            ("Cómo ayuda Thorcast.AI", ul(["Las métricas de evaluación de cada modelo de clasificación incluyen un gráfico de calibración, junto al Gini, el KS, la curva ROC y los tramos de score.", "La inferencia de rechazados ofrece Platt scaling o regresión isotónica para calibrar las probabilidades.", "Model Monitoring compara la tasa de malos del modelamiento y la observada por decil de score, y recomienda recalibrar cuando se movieron tanto la población como el desempeño del modelo."])),
        ],
        FAQ=[("¿Un Gini alto significa que el modelo está calibrado?", "No. El Gini mide el ordenamiento; la calibración mide si los niveles de probabilidad son correctos. Un modelo puede ordenar muy bien y aun así predecir muy pocos o demasiados incumplimientos."),
             ("¿Cuándo importa más la calibración?", "Siempre que actúas sobre la probabilidad misma: precios, provisiones, cálculos de pérdida esperada y puntos de corte basados en la economía."),
             ("¿Por qué un modelo pierde calibración?", "Porque cambiaron la población, el producto, la política o el ciclo económico después de entrenar el modelo.")],
        MORE=[("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("deriva-del-modelo-drift.html", "Deriva del modelo (drift)"), ("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="calibracao-de-modelos.html", TERM="Calibração de modelos",
        TITLE="Calibração de modelos: quando as probabilidades batem com a realidade",
        DESC="O que significa calibrar um modelo, como verificar faixa a faixa e com uma curva de calibração, um exemplo de modelo que subestima o risco e como o Platt scaling e a regressão isotônica o corrigem.",
        SHORT="Um modelo está calibrado quando as probabilidades previstas batem com as frequências observadas: entre os clientes com 5% de probabilidade de inadimplência prevista, cerca de 5 em 100 ficam inadimplentes de fato. Ordenar bem e estar calibrado são propriedades diferentes, e preço, provisões e pontos de corte precisam das duas.",
        SECTIONS=[
            ("Como verificar a calibração", ul(["Agrupe os clientes em faixas pela probabilidade prevista (por exemplo decis).", "Compare a probabilidade média prevista com a taxa de eventos observada em cada faixa.", "Plote as duas em uma curva de calibração: um modelo calibrado segue a diagonal.", "Repita com dados recentes: a calibração se desvia quando a população ou a economia mudam."])),
            ("Exemplo resolvido (números ilustrativos)", table(["Faixa", "Inadimplência prevista", "Inadimplência observada"], [["Risco baixo", "2%", "4%"], ["Risco médio", "5%", "9%"], ["Risco alto", "10%", "17%"]])
             + "<p>O modelo ordena bem, porque cada faixa é mais arriscada que a anterior, mas subestima o risco em quase metade. Com esses preços a carteira ficaria subprecificada e com provisões insuficientes. Recalibrar mantém a ordem e corrige os níveis.</p>"),
            ("Como recalibrar", ul(["<strong>Platt scaling:</strong> ajusta uma curva logística que transforma os scores do modelo em probabilidades corrigidas.", "<strong>Regressão isotônica:</strong> uma transformação flexível e monotônica, útil quando há dados suficientes.", "<strong>Ajuste do intercepto:</strong> desloca todas as probabilidades quando só mudou a taxa média de inadimplência."])
             + "<p>Recalibrar não muda a ordem dos clientes, então o Gini e o KS se mantêm.</p>"),
            ("Como a Thorcast.AI ajuda", ul(["As métricas de avaliação de cada modelo de classificação incluem um gráfico de calibração, ao lado do Gini, do KS, da curva ROC e das faixas de score.", "A inferência de rejeitados oferece Platt scaling ou regressão isotônica para calibrar as probabilidades.", "O Model Monitoring compara a taxa de maus da modelagem e a observada por decil de score, e recomenda recalibrar quando mudaram tanto a população quanto o desempenho do modelo."])),
        ],
        FAQ=[("Um Gini alto significa que o modelo está calibrado?", "Não. O Gini mede a ordenação; a calibração mede se os níveis de probabilidade estão certos. Um modelo pode ordenar muito bem e ainda prever inadimplência de menos ou demais."),
             ("Quando a calibração importa mais?", "Sempre que você age sobre a própria probabilidade: preço, provisões, cálculos de perda esperada e pontos de corte baseados na economia."),
             ("Por que um modelo perde calibração?", "Porque a população, o produto, a política ou o ciclo econômico mudaram depois do treino do modelo.")],
        MORE=[("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("deriva-do-modelo-drift.html", "Deriva do modelo (drift)"), ("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Confusion matrix
CONFUSION = {
    "en": dict(
        FILE="confusion-matrix.html", TERM="Confusion matrix",
        TITLE="Confusion matrix: precision, recall and accuracy with a credit example",
        DESC="What a confusion matrix is, how true and false positives and negatives give precision, recall, specificity and accuracy, a worked credit example at a cutoff, and why accuracy misleads with rare events.",
        SHORT="A confusion matrix compares a model's yes/no decisions at a given threshold with what actually happened: true positives, false positives, false negatives and true negatives. Precision, recall, specificity and accuracy all come from these four counts.",
        SECTIONS=[
            ("The four cells", table(["", "Actually bad (event)", "Actually good"], [["Flagged as bad", "True positive (TP)", "False positive (FP)"], ["Flagged as good", "False negative (FN)", "True negative (TN)"]])
             + FORMULA.format("Precision = TP ÷ (TP + FP) &nbsp;·&nbsp; Recall = TP ÷ (TP + FN) &nbsp;·&nbsp; Accuracy = (TP + TN) ÷ total")),
            ("Worked example (illustrative figures)", "<p>10,000 applicants, 1,000 of them bad. The model flags the riskiest 20%, 2,000 applicants:</p>"
             + table(["", "Actually bad", "Actually good"], [["Flagged as bad (declined)", "600", "1,400"], ["Flagged as good (approved)", "400", "7,600"]])
             + "<p>Recall is 60%: the model catches 600 of the 1,000 bads. Precision is 30%: 3 in 10 declined applicants would have been bad. Accuracy is 82%. Note that declining nobody would give 90% accuracy and catch no bads, so accuracy alone is misleading when events are rare.</p>"),
            ("The threshold is a business decision", "<p>Moving the threshold trades false positives for false negatives. In credit a false positive is a good customer declined (lost margin) and a false negative is a bad loan approved (a loss). The right threshold is where the cost of both errors, weighted by their frequency, is lowest.</p>"),
            ("How Thorcast.AI helps", ul(["The evaluation metrics of every classification model include the confusion matrix with an editable decision threshold, plus accuracy, precision, recall and F1.", "Champion–Challenger shows both models' confusion matrices at the same operating point (the top X% by risk) and the marginal matrix of differences, with a verdict on which classifies better.", "Decision layers turn each threshold into approval, risk and economic impact."])),
        ],
        FAQ=[("What is the difference between precision and recall?", "Precision: of those flagged as events, how many really were. Recall: of all real events, how many the model flagged."),
             ("Why is accuracy misleading for credit or fraud?", "Because events are rare. If 2% of transactions are fraud, a model that flags nothing is 98% accurate and useless."),
             ("Which threshold should I use?", "The one that minimizes the combined cost of false positives and false negatives for your business, not the default 0.5.")],
        MORE=[("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("lift-chart.html", "Lift and cumulative gains"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("how-to-run-a-champion-challenger-test.html", "How to run a champion–challenger test"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="matriz-de-confusion.html", TERM="Matriz de confusión",
        TITLE="Matriz de confusión: precisión, sensibilidad y exactitud con un ejemplo de crédito",
        DESC="Qué es una matriz de confusión, cómo los verdaderos y falsos positivos y negativos dan la precisión, la sensibilidad (recall), la especificidad y la exactitud, un ejemplo de crédito en un punto de corte y por qué la exactitud engaña con eventos poco frecuentes.",
        SHORT="Una matriz de confusión compara las decisiones sí/no de un modelo en un umbral dado con lo que realmente pasó: verdaderos positivos, falsos positivos, falsos negativos y verdaderos negativos. La precisión, la sensibilidad, la especificidad y la exactitud salen de esos cuatro conteos.",
        SECTIONS=[
            ("Las cuatro celdas", table(["", "Realmente malo (evento)", "Realmente bueno"], [["Marcado como malo", "Verdadero positivo (VP)", "Falso positivo (FP)"], ["Marcado como bueno", "Falso negativo (FN)", "Verdadero negativo (VN)"]])
             + FORMULA.format("Precisión = VP ÷ (VP + FP) &nbsp;·&nbsp; Sensibilidad = VP ÷ (VP + FN) &nbsp;·&nbsp; Exactitud = (VP + VN) ÷ total")),
            ("Ejemplo resuelto (cifras ilustrativas)", "<p>10.000 solicitantes, 1.000 de ellos malos. El modelo marca al 20 % más riesgoso, 2.000 solicitantes:</p>"
             + table(["", "Realmente malo", "Realmente bueno"], [["Marcado como malo (rechazado)", "600", "1.400"], ["Marcado como bueno (aprobado)", "400", "7.600"]])
             + "<p>La sensibilidad es 60 %: el modelo detecta 600 de los 1.000 malos. La precisión es 30 %: 3 de cada 10 rechazados habrían sido malos. La exactitud es 82 %. Ojo: no rechazar a nadie daría 90 % de exactitud sin detectar ningún malo, por eso la exactitud sola engaña cuando los eventos son poco frecuentes.</p>"),
            ("El umbral es una decisión de negocio", "<p>Mover el umbral cambia falsos positivos por falsos negativos. En crédito, un falso positivo es un buen cliente rechazado (margen perdido) y un falso negativo es un crédito malo aprobado (una pérdida). El umbral correcto es donde el costo de ambos errores, ponderado por su frecuencia, es menor.</p>"),
            ("Cómo ayuda Thorcast.AI", ul(["Las métricas de evaluación de cada modelo de clasificación incluyen la matriz de confusión con un umbral de decisión editable, más exactitud, precisión, sensibilidad y F1.", "Champion–Challenger muestra las matrices de confusión de ambos modelos en el mismo punto de operación (el X % de mayor riesgo) y la matriz marginal de diferencias, con un veredicto sobre cuál clasifica mejor.", "Las capas de decisión convierten cada umbral en aprobación, riesgo e impacto económico."])),
        ],
        FAQ=[("¿Qué diferencia hay entre precisión y sensibilidad?", "Precisión: de los marcados como evento, cuántos lo eran de verdad. Sensibilidad (recall): de todos los eventos reales, cuántos marcó el modelo."),
             ("¿Por qué la exactitud engaña en crédito o fraude?", "Porque los eventos son poco frecuentes. Si el 2 % de las transacciones es fraude, un modelo que no marca nada tiene 98 % de exactitud y no sirve."),
             ("¿Qué umbral debo usar?", "El que minimiza el costo combinado de falsos positivos y falsos negativos para tu negocio, no el 0,5 por defecto.")],
        MORE=[("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("curva-lift-modelo-predictivo.html", "Lift y ganancias acumuladas"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("como-hacer-una-prueba-champion-challenger.html", "Cómo hacer una prueba champion–challenger"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="matriz-de-confusao.html", TERM="Matriz de confusão",
        TITLE="Matriz de confusão: precisão, sensibilidade e acurácia com um exemplo de crédito",
        DESC="O que é uma matriz de confusão, como os verdadeiros e falsos positivos e negativos dão a precisão, a sensibilidade (recall), a especificidade e a acurácia, um exemplo de crédito em um ponto de corte e por que a acurácia engana com eventos raros.",
        SHORT="Uma matriz de confusão compara as decisões sim/não de um modelo em um limiar dado com o que realmente aconteceu: verdadeiros positivos, falsos positivos, falsos negativos e verdadeiros negativos. A precisão, a sensibilidade, a especificidade e a acurácia saem dessas quatro contagens.",
        SECTIONS=[
            ("As quatro células", table(["", "Realmente mau (evento)", "Realmente bom"], [["Marcado como mau", "Verdadeiro positivo (VP)", "Falso positivo (FP)"], ["Marcado como bom", "Falso negativo (FN)", "Verdadeiro negativo (VN)"]])
             + FORMULA.format("Precisão = VP ÷ (VP + FP) &nbsp;·&nbsp; Sensibilidade = VP ÷ (VP + FN) &nbsp;·&nbsp; Acurácia = (VP + VN) ÷ total")),
            ("Exemplo resolvido (números ilustrativos)", "<p>10.000 proponentes, 1.000 deles maus. O modelo marca os 20% mais arriscados, 2.000 proponentes:</p>"
             + table(["", "Realmente mau", "Realmente bom"], [["Marcado como mau (recusado)", "600", "1.400"], ["Marcado como bom (aprovado)", "400", "7.600"]])
             + "<p>A sensibilidade é 60%: o modelo detecta 600 dos 1.000 maus. A precisão é 30%: 3 em cada 10 recusados teriam sido maus. A acurácia é 82%. Atenção: não recusar ninguém daria 90% de acurácia sem detectar nenhum mau, por isso a acurácia sozinha engana quando os eventos são raros.</p>"),
            ("O limiar é uma decisão de negócio", "<p>Mover o limiar troca falsos positivos por falsos negativos. Em crédito, um falso positivo é um bom cliente recusado (margem perdida) e um falso negativo é um empréstimo ruim aprovado (uma perda). O limiar certo é onde o custo dos dois erros, ponderado pela frequência, é menor.</p>"),
            ("Como a Thorcast.AI ajuda", ul(["As métricas de avaliação de cada modelo de classificação incluem a matriz de confusão com um limiar de decisão editável, além de acurácia, precisão, sensibilidade e F1.", "O Champion–Challenger mostra as matrizes de confusão dos dois modelos no mesmo ponto de operação (os X% de maior risco) e a matriz marginal de diferenças, com um veredito sobre qual classifica melhor.", "As camadas de decisão transformam cada limiar em aprovação, risco e impacto econômico."])),
        ],
        FAQ=[("Qual a diferença entre precisão e sensibilidade?", "Precisão: dos marcados como evento, quantos eram de verdade. Sensibilidade (recall): de todos os eventos reais, quantos o modelo marcou."),
             ("Por que a acurácia engana em crédito ou fraude?", "Porque os eventos são raros. Se 2% das transações são fraude, um modelo que não marca nada tem 98% de acurácia e não serve."),
             ("Que limiar devo usar?", "O que minimiza o custo combinado de falsos positivos e falsos negativos para o seu negócio, não o 0,5 padrão.")],
        MORE=[("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("curva-lift-modelo-preditivo.html", "Lift e ganhos acumulados"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("como-fazer-um-teste-champion-challenger.html", "Como fazer um teste champion–challenger"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Model drift
DRIFT = {
    "en": dict(
        FILE="model-drift.html", TERM="Model drift",
        TITLE="Model drift: data drift vs concept drift and how to detect them",
        DESC="What model drift is, the difference between data drift and concept drift, how to detect them with PSI and observed Gini, a worked example and what to do: watch, recalibrate or retrain.",
        SHORT="Model drift is the loss of a model's accuracy over time because the world it was trained on has changed. Data drift means the inputs changed, such as a new customer mix; concept drift means the relationship between inputs and outcome changed, such as the same profile defaulting more in a downturn.",
        SECTIONS=[
            ("Types of drift", table(["Type", "What changes", "How to detect it"], [["Data (population) drift", "The distribution of the inputs or the score", "PSI of the score and of each variable; changes in missing values"], ["Concept drift", "The relationship between inputs and outcome", "Observed Gini, KS and bad rate by band versus development"], ["Label drift", "The overall event rate", "Observed bad rate versus expected"]])),
            ("Worked example (illustrative figures)", table(["Check", "At development", "Six months later"], [["Score PSI", "—", "0.08 (stable)"], ["Gini", "0.48", "0.36"], ["Bad rate", "6%", "8%"]])
             + "<p>The customer mix barely moved, yet the model ranks worse and defaults rose: a sign of concept drift, often caused by an economic change or a new fraud pattern. Here the answer is to retrain with recent data, not just to recalibrate.</p>"),
            ("What to do", ul(["<strong>Watch:</strong> small shifts with stable performance.", "<strong>Recalibrate:</strong> the ranking holds but the probability levels moved.", "<strong>Retrain or challenge:</strong> ranking power fell; train a new model on recent data and compare it with a champion–challenger test."])),
            ("How Thorcast.AI helps", ul(["Model Monitoring compares the modeling population with an observed scored dataset: score PSI on frozen reference bins, PSI of every variable (stable, watch or drift) and observed Gini, AUC and KS.", "It judges population drift and model decay separately and returns Stable, Watch closely or Recalibration recommended; recalibration is recommended when both have moved.", "Batch Scoring flags missing-value changes of 5 points or more and the PSI of each variable before the scores are used."])),
        ],
        FAQ=[("What is the difference between data drift and concept drift?", "Data drift: the inputs changed. Concept drift: the same inputs now lead to different outcomes. Data drift shows in the PSI; concept drift shows in performance."),
             ("How often should I monitor for drift?", "With every new scored batch for the population checks, and monthly or quarterly for performance, as soon as outcomes have matured."),
             ("Can drift be detected before outcomes are known?", "Data drift, yes, through PSI and missing values. Concept drift needs observed outcomes, so early proxies such as first payment default help.")],
        MORE=[("population-stability-index.html", "Population Stability Index (PSI)"), ("model-calibration.html", "Model calibration"), ("champion-challenger.html", "Champion–challenger"), ("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="deriva-del-modelo-drift.html", TERM="Deriva del modelo (drift)",
        TITLE="Deriva del modelo (drift): deriva de datos frente a deriva de concepto y cómo detectarlas",
        DESC="Qué es la deriva del modelo (drift), la diferencia entre deriva de datos y deriva de concepto, cómo detectarlas con el PSI y el Gini observado, un ejemplo resuelto y qué hacer: vigilar, recalibrar o reentrenar.",
        SHORT="La deriva del modelo (drift) es la pérdida de precisión de un modelo con el tiempo porque cambió el mundo con el que fue entrenado. La deriva de datos significa que cambiaron las entradas, como una nueva mezcla de clientes; la deriva de concepto, que cambió la relación entre las entradas y el resultado, como el mismo perfil incumpliendo más en una crisis.",
        SECTIONS=[
            ("Tipos de deriva", table(["Tipo", "Qué cambia", "Cómo detectarla"], [["Deriva de datos (población)", "La distribución de las entradas o del score", "PSI del score y de cada variable; cambios en valores faltantes"], ["Deriva de concepto", "La relación entre las entradas y el resultado", "Gini, KS y tasa de malos por tramo observados frente al desarrollo"], ["Deriva de la etiqueta", "La tasa de eventos total", "Tasa de malos observada frente a la esperada"]])),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Revisión", "En el desarrollo", "Seis meses después"], [["PSI del score", "—", "0,08 (estable)"], ["Gini", "0,48", "0,36"], ["Tasa de malos", "6 %", "8 %"]])
             + "<p>La mezcla de clientes casi no se movió, pero el modelo ordena peor y los incumplimientos subieron: señal de deriva de concepto, a menudo causada por un cambio económico o un nuevo patrón de fraude. Aquí la respuesta es reentrenar con datos recientes, no solo recalibrar.</p>"),
            ("Qué hacer", ul(["<strong>Vigilar:</strong> cambios pequeños con desempeño estable.", "<strong>Recalibrar:</strong> el ordenamiento se mantiene, pero los niveles de probabilidad se movieron.", "<strong>Reentrenar o desafiar:</strong> cayó el poder de ordenamiento; entrena un modelo nuevo con datos recientes y compáralo con una prueba champion–challenger."])),
            ("Cómo ayuda Thorcast.AI", ul(["Model Monitoring compara la población de modelamiento con un archivo observado ya puntuado: PSI del score sobre tramos de referencia congelados, PSI de cada variable (estable, vigilar o deriva) y Gini, AUC y KS observados.", "Evalúa por separado la deriva de la población y el deterioro del modelo, y entrega Estable, Vigilar de cerca o Se recomienda recalibrar; recomienda recalibrar cuando ambos se movieron.", "Batch Scoring avisa de cambios de 5 puntos o más en valores faltantes y muestra el PSI de cada variable antes de usar los puntajes."])),
        ],
        FAQ=[("¿Qué diferencia hay entre deriva de datos y deriva de concepto?", "Deriva de datos: cambiaron las entradas. Deriva de concepto: las mismas entradas ahora llevan a resultados distintos. La primera se ve en el PSI; la segunda, en el desempeño."),
             ("¿Cada cuánto conviene monitorear la deriva?", "Con cada nuevo lote puntuado para las revisiones de población, y mensual o trimestralmente para el desempeño, apenas maduren los resultados."),
             ("¿Se puede detectar la deriva antes de conocer los resultados?", "La deriva de datos sí, con el PSI y los valores faltantes. La de concepto necesita resultados observados, por eso ayudan señales tempranas como el incumplimiento de la primera cuota.")],
        MORE=[("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"), ("calibracion-de-modelos.html", "Calibración de modelos"), ("modelo-campeon-retador.html", "Champion–challenger"), ("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="deriva-do-modelo-drift.html", TERM="Deriva do modelo (drift)",
        TITLE="Deriva do modelo (drift): deriva de dados versus deriva de conceito e como detectá-las",
        DESC="O que é a deriva do modelo (drift), a diferença entre deriva de dados e deriva de conceito, como detectá-las com o PSI e o Gini observado, um exemplo resolvido e o que fazer: acompanhar, recalibrar ou retreinar.",
        SHORT="A deriva do modelo (drift) é a perda de precisão de um modelo ao longo do tempo porque o mundo em que ele foi treinado mudou. A deriva de dados significa que as entradas mudaram, como um novo mix de clientes; a deriva de conceito, que a relação entre as entradas e o resultado mudou, como o mesmo perfil ficando mais inadimplente em uma crise.",
        SECTIONS=[
            ("Tipos de deriva", table(["Tipo", "O que muda", "Como detectar"], [["Deriva de dados (população)", "A distribuição das entradas ou do score", "PSI do score e de cada variável; mudanças em valores ausentes"], ["Deriva de conceito", "A relação entre as entradas e o resultado", "Gini, KS e taxa de maus por faixa observados versus o desenvolvimento"], ["Deriva do rótulo", "A taxa de eventos total", "Taxa de maus observada versus a esperada"]])),
            ("Exemplo resolvido (números ilustrativos)", table(["Verificação", "No desenvolvimento", "Seis meses depois"], [["PSI do score", "—", "0,08 (estável)"], ["Gini", "0,48", "0,36"], ["Taxa de maus", "6%", "8%"]])
             + "<p>O mix de clientes quase não mudou, mas o modelo ordena pior e a inadimplência subiu: sinal de deriva de conceito, muitas vezes causada por uma mudança econômica ou um novo padrão de fraude. Aqui a resposta é retreinar com dados recentes, não só recalibrar.</p>"),
            ("O que fazer", ul(["<strong>Acompanhar:</strong> mudanças pequenas com desempenho estável.", "<strong>Recalibrar:</strong> a ordenação se mantém, mas os níveis de probabilidade mudaram.", "<strong>Retreinar ou desafiar:</strong> o poder de ordenação caiu; treine um modelo novo com dados recentes e compare-o com um teste champion–challenger."])),
            ("Como a Thorcast.AI ajuda", ul(["O Model Monitoring compara a população de modelagem com um arquivo observado já pontuado: PSI do score sobre faixas de referência congeladas, PSI de cada variável (estável, atenção ou deriva) e Gini, AUC e KS observados.", "Avalia separadamente a deriva da população e a degradação do modelo, e entrega Estável, Acompanhar de perto ou Recalibração recomendada; recomenda recalibrar quando os dois mudaram.", "O Batch Scoring avisa sobre mudanças de 5 pontos ou mais em valores ausentes e mostra o PSI de cada variável antes de usar as pontuações."])),
        ],
        FAQ=[("Qual a diferença entre deriva de dados e deriva de conceito?", "Deriva de dados: as entradas mudaram. Deriva de conceito: as mesmas entradas agora levam a resultados diferentes. A primeira aparece no PSI; a segunda, no desempenho."),
             ("Com que frequência monitorar a deriva?", "A cada novo lote pontuado para as verificações de população, e mensal ou trimestralmente para o desempenho, assim que os resultados amadurecerem."),
             ("Dá para detectar a deriva antes de conhecer os resultados?", "A deriva de dados sim, pelo PSI e pelos valores ausentes. A de conceito precisa de resultados observados, por isso ajudam sinais precoces como a inadimplência da primeira parcela.")],
        MORE=[("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"), ("calibracao-de-modelos.html", "Calibração de modelos"), ("modelo-campeao-desafiante.html", "Champion–challenger"), ("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- SHAP
SHAP = {
    "en": dict(
        FILE="shap-values.html", TERM="SHAP values",
        TITLE="SHAP values: how to explain each prediction of a model",
        DESC="What SHAP values are, how they split a prediction into the contribution of each variable, a worked credit example with a waterfall, global versus local explanations and how they help with adverse action reasons.",
        SHORT="SHAP (SHapley Additive exPlanations) values split a single prediction into the contribution of each variable, starting from the model's average prediction. They come from game theory and add up exactly to the prediction, which makes them a standard way to explain machine learning models.",
        SECTIONS=[
            ("How SHAP works", FORMULA.format("Prediction = base value + Σ SHAP value of each variable")
             + "<p>The base value is the average prediction across the data. Each SHAP value is how much that variable moved this customer's prediction up or down, averaged fairly over all the ways the variables could be combined. For many classifiers SHAP is computed on the log-odds scale and then read as a push toward more or less risk.</p>"),
            ("Worked example (illustrative figures)", "<p>An applicant's predicted default probability is 15%, against an average of 10%. In probability points:</p>"
             + table(["Variable", "Value", "Contribution"], [["Base value (average)", "", "10.0"], ["Credit utilization", "85%", "+6.0"], ["Late payments in 12 months", "2", "+4.0"], ["Time with the bank", "8 years", "−3.0"], ["Verified income", "Above median", "−2.0"], ["<strong>Prediction</strong>", "", "<strong>15.0</strong>"]])
             + "<p>The two main reasons for the higher risk are high utilization and recent late payments, which is exactly what a decline letter or a credit analyst needs.</p>"),
            ("Global and local explanations", ul(["<strong>Local:</strong> the waterfall of one customer, as above; the basis for reason codes.", "<strong>Global:</strong> the summary plot of all customers, which shows which variables matter most and in which direction.", "Both help validators check that the model behaves as the business expects."])),
            ("How Thorcast.AI helps", ul(["The interpretation tab of every model includes feature importance and SHAP (summary and waterfall), partial dependence and ICE curves, and coefficients for linear models.", "MJÖ explains the results in plain language and generates audit-ready reports.", "Models trained on alternative data are explained with the same tools, so each new signal can be justified."])),
        ],
        FAQ=[("Are SHAP values the same as feature importance?", "Global SHAP importance is one way to measure feature importance, but SHAP also explains each individual prediction, which classic importance does not."),
             ("Can SHAP be used for adverse action reasons?", "Yes. The variables that pushed a declined applicant's risk up the most are natural candidates for the reasons given to the customer, reviewed by the credit team."),
             ("Does SHAP work for any model?", "Yes. It has fast exact versions for tree models and approximations for other models.")],
        MORE=[("credit-scorecard.html", "Credit scorecard"), ("target-leakage.html", "Target leakage"), ("alternative-data-credit-scoring.html", "Alternative data credit scoring"), ("automl-platform.html", "AutoML platform"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="valores-shap-explicabilidad.html", TERM="Valores SHAP",
        TITLE="Valores SHAP: cómo explicar cada predicción de un modelo",
        DESC="Qué son los valores SHAP, cómo dividen una predicción en el aporte de cada variable, un ejemplo de crédito con gráfico de cascada, explicaciones globales y locales, y cómo ayudan a justificar un rechazo.",
        SHORT="Los valores SHAP (SHapley Additive exPlanations) dividen una predicción individual en el aporte de cada variable, partiendo de la predicción promedio del modelo. Vienen de la teoría de juegos y suman exactamente la predicción, por eso son una forma estándar de explicar modelos de machine learning.",
        SECTIONS=[
            ("Cómo funciona SHAP", FORMULA.format("Predicción = valor base + Σ valor SHAP de cada variable")
             + "<p>El valor base es la predicción promedio sobre los datos. Cada valor SHAP es cuánto subió o bajó esa variable la predicción de este cliente, promediado de forma justa sobre todas las combinaciones posibles de variables. En muchos clasificadores SHAP se calcula en escala de log-odds y se lee como un empuje hacia más o menos riesgo.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)", "<p>La probabilidad de incumplimiento predicha de un solicitante es 15 %, frente a un promedio de 10 %. En puntos porcentuales:</p>"
             + table(["Variable", "Valor", "Aporte"], [["Valor base (promedio)", "", "10,0"], ["Uso del cupo", "85 %", "+6,0"], ["Atrasos en 12 meses", "2", "+4,0"], ["Antigüedad con el banco", "8 años", "−3,0"], ["Ingreso verificado", "Sobre la mediana", "−2,0"], ["<strong>Predicción</strong>", "", "<strong>15,0</strong>"]])
             + "<p>Las dos razones principales del mayor riesgo son el alto uso del cupo y los atrasos recientes, justo lo que necesita una carta de rechazo o un analista de crédito.</p>"),
            ("Explicaciones globales y locales", ul(["<strong>Locales:</strong> la cascada de un cliente, como la de arriba; la base de los códigos de razón.", "<strong>Globales:</strong> el gráfico resumen de todos los clientes, que muestra qué variables importan más y en qué dirección.", "Ambas ayudan a los validadores a comprobar que el modelo se comporta como espera el negocio."])),
            ("Cómo ayuda Thorcast.AI", ul(["La pestaña de interpretación de cada modelo incluye importancia de variables y SHAP (resumen y cascada), dependencia parcial y curvas ICE, y coeficientes en los modelos lineales.", "MJÖ explica los resultados en lenguaje claro y genera reportes listos para auditoría.", "Los modelos entrenados con datos alternativos se explican con las mismas herramientas, así cada señal nueva se puede justificar."])),
        ],
        FAQ=[("¿Los valores SHAP son lo mismo que la importancia de variables?", "La importancia SHAP global es una forma de medir la importancia de variables, pero SHAP además explica cada predicción individual, algo que la importancia clásica no hace."),
             ("¿Se puede usar SHAP para explicar un rechazo?", "Sí. Las variables que más subieron el riesgo de un solicitante rechazado son candidatas naturales para las razones que se le comunican, revisadas por el equipo de crédito."),
             ("¿SHAP funciona con cualquier modelo?", "Sí. Tiene versiones exactas y rápidas para modelos de árboles y aproximaciones para otros modelos.")],
        MORE=[("que-es-un-scorecard-de-credito.html", "Scorecard de crédito"), ("fuga-de-informacion-target-leakage.html", "Fuga de información (target leakage)"), ("datos-alternativos-scoring-crediticio.html", "Datos alternativos para scoring crediticio"), ("plataforma-automl.html", "Plataforma de AutoML"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="valores-shap-explicabilidade.html", TERM="Valores SHAP",
        TITLE="Valores SHAP: como explicar cada previsão de um modelo",
        DESC="O que são os valores SHAP, como dividem uma previsão na contribuição de cada variável, um exemplo de crédito com gráfico de cascata, explicações globais e locais, e como ajudam a justificar uma recusa.",
        SHORT="Os valores SHAP (SHapley Additive exPlanations) dividem uma previsão individual na contribuição de cada variável, partindo da previsão média do modelo. Vêm da teoria dos jogos e somam exatamente a previsão, por isso são uma forma padrão de explicar modelos de machine learning.",
        SECTIONS=[
            ("Como o SHAP funciona", FORMULA.format("Previsão = valor base + Σ valor SHAP de cada variável")
             + "<p>O valor base é a previsão média nos dados. Cada valor SHAP é o quanto aquela variável subiu ou baixou a previsão deste cliente, com uma média justa sobre todas as combinações possíveis de variáveis. Em muitos classificadores o SHAP é calculado na escala de log-odds e lido como um empurrão para mais ou menos risco.</p>"),
            ("Exemplo resolvido (números ilustrativos)", "<p>A probabilidade de inadimplência prevista de um proponente é 15%, contra uma média de 10%. Em pontos percentuais:</p>"
             + table(["Variável", "Valor", "Contribuição"], [["Valor base (média)", "", "10,0"], ["Uso do limite", "85%", "+6,0"], ["Atrasos em 12 meses", "2", "+4,0"], ["Tempo de relacionamento", "8 anos", "−3,0"], ["Renda comprovada", "Acima da mediana", "−2,0"], ["<strong>Previsão</strong>", "", "<strong>15,0</strong>"]])
             + "<p>As duas principais razões do risco maior são o alto uso do limite e os atrasos recentes, exatamente o que uma carta de recusa ou um analista de crédito precisa.</p>"),
            ("Explicações globais e locais", ul(["<strong>Locais:</strong> a cascata de um cliente, como a de cima; a base dos códigos de motivo.", "<strong>Globais:</strong> o gráfico resumo de todos os clientes, que mostra quais variáveis importam mais e em que direção.", "As duas ajudam os validadores a verificar que o modelo se comporta como o negócio espera."])),
            ("Como a Thorcast.AI ajuda", ul(["A aba de interpretação de cada modelo inclui importância das variáveis e SHAP (resumo e cascata), dependência parcial e curvas ICE, e coeficientes nos modelos lineares.", "O MJÖ explica os resultados em linguagem clara e gera relatórios prontos para auditoria.", "Os modelos treinados com dados alternativos são explicados com as mesmas ferramentas, então cada sinal novo pode ser justificado."])),
        ],
        FAQ=[("Valores SHAP são o mesmo que importância das variáveis?", "A importância SHAP global é uma forma de medir a importância das variáveis, mas o SHAP também explica cada previsão individual, o que a importância clássica não faz."),
             ("Dá para usar SHAP para explicar uma recusa?", "Sim. As variáveis que mais aumentaram o risco de um proponente recusado são candidatas naturais aos motivos comunicados a ele, revisados pela equipe de crédito."),
             ("O SHAP funciona com qualquer modelo?", "Sim. Tem versões exatas e rápidas para modelos de árvores e aproximações para outros modelos.")],
        MORE=[("o-que-e-scorecard-de-credito.html", "Scorecard de crédito"), ("vazamento-de-dados-target-leakage.html", "Vazamento do alvo (target leakage)"), ("dados-alternativos-credit-scoring.html", "Dados alternativos para credit scoring"), ("plataforma-de-automl.html", "Plataforma de AutoML"), ("glossario.html", "Glossário completo")]),
}



# ---------------------------------------------------------------- EAD
EAD = {
    "en": dict(
        FILE="exposure-at-default.html", TERM="Exposure at default (EAD)",
        TITLE="Exposure at default (EAD): formula, credit conversion factor and example",
        DESC="What exposure at default (EAD) is, how to estimate it for loans and revolving credit with a credit conversion factor (CCF), a worked credit card example and how it combines with PD and LGD.",
        SHORT="Exposure at default (EAD) is the amount a borrower is expected to owe at the moment of default. For an installment loan it is close to the outstanding balance; for credit cards and credit lines it also includes part of the unused limit, because borrowers tend to draw more before defaulting.",
        SECTIONS=[
            ("Formula", FORMULA.format("EAD = drawn balance + CCF × undrawn limit &nbsp;·&nbsp; Expected loss = PD × LGD × EAD")
             + "<p>The credit conversion factor (CCF) is the share of the unused limit expected to be drawn by the time of default. It is estimated from the history of accounts that defaulted.</p>"),
            ("Worked example (illustrative figures)", table(["Item", "Amount"], [["Credit card limit", "5,000"], ["Balance today", "2,000"], ["Unused limit", "3,000"], ["CCF", "60%"], ["<strong>EAD</strong>", "<strong>2,000 + 0.60 × 3,000 = 3,800</strong>"]])
             + "<p>Using only today's balance would understate the exposure by almost half.</p>"),
            ("What drives EAD", ul(["<strong>Product type:</strong> revolving credit has higher conversion than amortizing loans.", "<strong>Limit management:</strong> reducing unused limits for risky customers lowers EAD.", "<strong>Customer behavior:</strong> borrowers in difficulty tend to use their available credit."])),
            ("How Thorcast.AI helps", ul(["AutoML trains regression models (linear, Huber, random forest, XGBoost, LightGBM and CatBoost) for continuous targets such as the balance at default or the share of the limit used.", "Behavioral and risk models help decide limit increases and decreases, the main lever on EAD.", "Decision layers for lump-sum, annuity and amortizing loans calculate the economic result with your product's figures."])),
        ],
        FAQ=[("What is a credit conversion factor (CCF)?", "The share of the unused limit that is expected to be drawn by the time of default. A CCF of 60% means 60% of the available credit is used before default."),
             ("Is EAD the same as the outstanding balance?", "For an amortizing loan it is close. For revolving credit it is usually higher, because part of the unused limit is drawn before default."),
             ("How does EAD fit into expected loss?", "Expected loss = PD × LGD × EAD: the probability of default, the share lost and the amount exposed.")],
        MORE=[("credit-risk-model.html", "Credit risk model (PD, LGD, EAD)"), ("loss-given-default.html", "Loss given default (LGD)"), ("probability-of-default.html", "Probability of default (PD)"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="exposicion-al-incumplimiento-ead.html", TERM="Exposición al incumplimiento (EAD)",
        TITLE="Exposición al incumplimiento (EAD): fórmula, factor de conversión y ejemplo",
        DESC="Qué es la exposición al incumplimiento (EAD), cómo estimarla en créditos y líneas rotativas con un factor de conversión de crédito (CCF), un ejemplo con tarjeta de crédito y cómo se combina con la PD y la LGD.",
        SHORT="La exposición al incumplimiento (EAD, por exposure at default) es el monto que se espera que deba un deudor en el momento del incumplimiento. En un crédito en cuotas es cercano al saldo vigente; en tarjetas y líneas de crédito incluye además parte del cupo no usado, porque los deudores tienden a girar más antes de incumplir.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("EAD = saldo utilizado + CCF × cupo disponible &nbsp;·&nbsp; Pérdida esperada = PD × LGD × EAD")
             + "<p>El factor de conversión de crédito (CCF) es la parte del cupo no usado que se espera girar antes del incumplimiento. Se estima con la historia de las cuentas que incumplieron.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Concepto", "Monto"], [["Cupo de la tarjeta", "5.000"], ["Saldo hoy", "2.000"], ["Cupo disponible", "3.000"], ["CCF", "60 %"], ["<strong>EAD</strong>", "<strong>2.000 + 0,60 × 3.000 = 3.800</strong>"]])
             + "<p>Usar solo el saldo de hoy subestimaría la exposición en casi la mitad.</p>"),
            ("Qué determina la EAD", ul(["<strong>Tipo de producto:</strong> el crédito rotativo tiene más conversión que los créditos en cuotas.", "<strong>Gestión de cupos:</strong> bajar los cupos disponibles de clientes riesgosos reduce la EAD.", "<strong>Comportamiento del cliente:</strong> los deudores con dificultades tienden a usar el crédito disponible."])),
            ("Cómo ayuda Thorcast.AI", ul(["AutoML entrena modelos de regresión (lineal, Huber, random forest, XGBoost, LightGBM y CatBoost) para objetivos continuos como el saldo al incumplir o la parte del cupo usada.", "Los modelos de comportamiento y de riesgo ayudan a decidir aumentos y rebajas de cupo, la principal palanca sobre la EAD.", "Las capas de decisión para créditos de pago único, anualidades y créditos amortizables calculan el resultado económico con las cifras de tu producto."])),
        ],
        FAQ=[("¿Qué es el factor de conversión de crédito (CCF)?", "La parte del cupo no usado que se espera girar antes del incumplimiento. Un CCF de 60 % significa que se usa el 60 % del crédito disponible antes de incumplir."),
             ("¿La EAD es lo mismo que el saldo vigente?", "En un crédito amortizable se parece. En el crédito rotativo suele ser mayor, porque parte del cupo disponible se gira antes del incumplimiento."),
             ("¿Cómo entra la EAD en la pérdida esperada?", "Pérdida esperada = PD × LGD × EAD: la probabilidad de incumplimiento, la parte que se pierde y el monto expuesto.")],
        MORE=[("modelo-de-riesgo-de-credito.html", "Modelo de riesgo de crédito (PD, LGD, EAD)"), ("perdida-dado-el-incumplimiento-lgd.html", "Pérdida dado el incumplimiento (LGD)"), ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="exposicao-na-inadimplencia-ead.html", TERM="Exposição na inadimplência (EAD)",
        TITLE="Exposição na inadimplência (EAD): fórmula, fator de conversão e exemplo",
        DESC="O que é a exposição na inadimplência (EAD), como estimá-la em empréstimos e linhas rotativas com um fator de conversão de crédito (CCF), um exemplo com cartão de crédito e como se combina com a PD e a LGD.",
        SHORT="A exposição na inadimplência (EAD, de exposure at default) é o valor que se espera que um tomador deva no momento da inadimplência. Em um empréstimo parcelado é próxima do saldo devedor; em cartões e linhas de crédito inclui também parte do limite não usado, porque os tomadores tendem a sacar mais antes de ficar inadimplentes.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("EAD = saldo utilizado + CCF × limite disponível &nbsp;·&nbsp; Perda esperada = PD × LGD × EAD")
             + "<p>O fator de conversão de crédito (CCF) é a parte do limite não usado que se espera ser sacada até a inadimplência. É estimado com o histórico das contas que ficaram inadimplentes.</p>"),
            ("Exemplo resolvido (números ilustrativos)", table(["Item", "Valor"], [["Limite do cartão", "5.000"], ["Saldo hoje", "2.000"], ["Limite disponível", "3.000"], ["CCF", "60%"], ["<strong>EAD</strong>", "<strong>2.000 + 0,60 × 3.000 = 3.800</strong>"]])
             + "<p>Usar só o saldo de hoje subestimaria a exposição em quase metade.</p>"),
            ("O que determina a EAD", ul(["<strong>Tipo de produto:</strong> o crédito rotativo tem mais conversão que os empréstimos parcelados.", "<strong>Gestão de limites:</strong> reduzir os limites disponíveis de clientes arriscados diminui a EAD.", "<strong>Comportamento do cliente:</strong> tomadores com dificuldades tendem a usar o crédito disponível."])),
            ("Como a Thorcast.AI ajuda", ul(["O AutoML treina modelos de regressão (linear, Huber, random forest, XGBoost, LightGBM e CatBoost) para alvos contínuos como o saldo na inadimplência ou a parte do limite usada.", "Os modelos comportamentais e de risco ajudam a decidir aumentos e reduções de limite, a principal alavanca sobre a EAD.", "As camadas de decisão para empréstimos de pagamento único, anuidades e empréstimos amortizáveis calculam o resultado econômico com os números do seu produto."])),
        ],
        FAQ=[("O que é o fator de conversão de crédito (CCF)?", "A parte do limite não usado que se espera ser sacada até a inadimplência. Um CCF de 60% significa que 60% do crédito disponível é usado antes da inadimplência."),
             ("A EAD é o mesmo que o saldo devedor?", "Em um empréstimo amortizável é parecida. No crédito rotativo costuma ser maior, porque parte do limite disponível é sacada antes da inadimplência."),
             ("Como a EAD entra na perda esperada?", "Perda esperada = PD × LGD × EAD: a probabilidade de inadimplência, a parte perdida e o valor exposto.")],
        MORE=[("modelo-de-risco-de-credito.html", "Modelo de risco de crédito (PD, LGD, EAD)"), ("perda-dada-a-inadimplencia-lgd.html", "Perda dada a inadimplência (LGD)"), ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Charge-off
CHARGEOFF = {
    "en": dict(
        FILE="charge-off-rate.html", TERM="Charge-off (and charge-off rate)",
        TITLE="Charge-off rate: definition, formula and net charge-offs",
        DESC="What a charge-off is, how to calculate the gross and net charge-off rate, a worked example, how charge-offs relate to delinquency and provisions, and what happens to a debt after it is charged off.",
        SHORT="A charge-off is the accounting write-off of a loan the lender no longer expects to collect, usually after a set number of days past due. The charge-off rate measures written-off balances as a share of the average portfolio, and the net rate subtracts later recoveries.",
        SECTIONS=[
            ("Formula", FORMULA.format("Gross charge-off rate = balances written off in the period ÷ average outstanding balance &nbsp;·&nbsp; Net = (write-offs − recoveries) ÷ average balance")),
            ("Worked example (illustrative figures)", table(["Item", "Amount"], [["Balances written off in 12 months", "1,800,000"], ["Recoveries on charged-off accounts", "300,000"], ["Average outstanding balance", "60,000,000"], ["Gross charge-off rate", "3.0%"], ["<strong>Net charge-off rate</strong>", "<strong>2.5%</strong>"]])),
            ("Charge-offs, delinquency and provisions", ul(["Delinquency is the early signal; charge-offs are the final loss that ends the delinquency path.", "Roll rates and vintage curves forecast how much of today's delinquency will become tomorrow's charge-offs.", "Provisions are booked earlier, as expected losses; the charge-off uses the provision already set aside.", "Charging off does not cancel the debt: collection can continue and recoveries reduce the net loss."])),
            ("How Thorcast.AI helps", ul(["Credit risk models estimate the probability of default before the loan is granted, so fewer loans reach charge-off.", "Collections models rank overdue accounts by propensity to pay, contact success and acceptance of a payment arrangement, which lowers the flow to charge-off.", "Decision layers show approval, risk and economic impact at every cutoff, including expected losses."])),
        ],
        FAQ=[("When is a loan charged off?", "It depends on the product, the regulator and the lender's policy; for many consumer loans it happens after a fixed number of days past due, such as 120 or 180."),
             ("Does a charge-off mean the borrower no longer owes the money?", "No. It is an accounting recognition of the loss. The debt still exists and collection can continue."),
             ("What is the difference between gross and net charge-offs?", "Gross counts everything written off; net subtracts what is later recovered on those accounts.")],
        MORE=[("what-is-loan-delinquency.html", "What is loan delinquency"), ("roll-rate-analysis.html", "Roll rate analysis"), ("vintage-analysis.html", "Vintage analysis"), ("loss-given-default.html", "Loss given default (LGD)"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="castigo-de-cartera-charge-off.html", TERM="Castigo de cartera (charge-off)",
        TITLE="Castigo de cartera (charge-off): definición, fórmula y castigo neto",
        DESC="Qué es el castigo de cartera (charge-off), cómo calcular la tasa de castigo bruta y neta, un ejemplo resuelto, su relación con la morosidad y las provisiones, y qué pasa con la deuda después del castigo.",
        SHORT="El castigo (charge-off) es el registro contable de la pérdida de un crédito que el prestamista ya no espera cobrar, normalmente después de una cantidad definida de días de mora. La tasa de castigo mide los saldos castigados como proporción de la cartera promedio, y la tasa neta descuenta las recuperaciones posteriores.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("Tasa de castigo bruta = saldos castigados en el período ÷ saldo promedio de la cartera &nbsp;·&nbsp; Neta = (castigos − recuperaciones) ÷ saldo promedio")),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Concepto", "Monto"], [["Saldos castigados en 12 meses", "1.800.000"], ["Recuperaciones de cuentas castigadas", "300.000"], ["Saldo promedio de la cartera", "60.000.000"], ["Tasa de castigo bruta", "3,0 %"], ["<strong>Tasa de castigo neta</strong>", "<strong>2,5 %</strong>"]])),
            ("Castigos, morosidad y provisiones", ul(["La morosidad es la señal temprana; el castigo es la pérdida final con la que termina el camino de la mora.", "Las tasas de rodamiento y las curvas de cosechas proyectan cuánto de la mora de hoy será castigo mañana.", "Las provisiones se registran antes, como pérdida esperada; el castigo usa la provisión ya constituida.", "Castigar no extingue la deuda: la cobranza puede seguir y las recuperaciones bajan la pérdida neta."])),
            ("Cómo ayuda Thorcast.AI", ul(["Los modelos de riesgo de crédito estiman la probabilidad de incumplimiento antes de otorgar, así menos créditos llegan al castigo.", "Los modelos de cobranza ordenan las cuentas atrasadas por propensión a pagar, éxito de contacto y aceptación de un acuerdo de pago, lo que reduce el flujo hacia el castigo.", "Las capas de decisión muestran aprobación, riesgo e impacto económico en cada punto de corte, incluidas las pérdidas esperadas."])),
        ],
        FAQ=[("¿Cuándo se castiga un crédito?", "Depende del producto, del regulador y de la política del prestamista; en muchos créditos de consumo ocurre tras una cantidad fija de días de mora, como 120 o 180."),
             ("¿El castigo significa que el deudor ya no debe?", "No. Es el reconocimiento contable de la pérdida. La deuda sigue existiendo y la cobranza puede continuar."),
             ("¿Qué diferencia hay entre castigo bruto y neto?", "El bruto cuenta todo lo castigado; el neto descuenta lo que después se recupera de esas cuentas.")],
        MORE=[("que-es-la-morosidad.html", "Qué es la morosidad"), ("tasas-de-rodamiento-roll-rate.html", "Tasas de rodamiento (roll rate)"), ("analisis-de-cosechas-vintage.html", "Análisis de cosechas (vintage)"), ("perdida-dado-el-incumplimiento-lgd.html", "Pérdida dado el incumplimiento (LGD)"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="baixa-a-prejuizo-charge-off.html", TERM="Baixa a prejuízo (charge-off)",
        TITLE="Baixa a prejuízo (charge-off): definição, fórmula e baixa líquida",
        DESC="O que é a baixa a prejuízo (charge-off), como calcular a taxa de baixa bruta e líquida, um exemplo resolvido, a relação com a inadimplência e as provisões, e o que acontece com a dívida depois da baixa.",
        SHORT="A baixa a prejuízo (charge-off) é o registro contábil da perda de um empréstimo que o credor não espera mais receber, normalmente depois de um número definido de dias de atraso. A taxa de baixa mede os saldos baixados como proporção da carteira média, e a taxa líquida desconta as recuperações posteriores.",
        SECTIONS=[
            ("Fórmula", FORMULA.format("Taxa de baixa bruta = saldos baixados no período ÷ saldo médio da carteira &nbsp;·&nbsp; Líquida = (baixas − recuperações) ÷ saldo médio")),
            ("Exemplo resolvido (números ilustrativos)", table(["Item", "Valor"], [["Saldos baixados em 12 meses", "1.800.000"], ["Recuperações de contas baixadas", "300.000"], ["Saldo médio da carteira", "60.000.000"], ["Taxa de baixa bruta", "3,0%"], ["<strong>Taxa de baixa líquida</strong>", "<strong>2,5%</strong>"]])),
            ("Baixas, inadimplência e provisões", ul(["A inadimplência é o sinal precoce; a baixa é a perda final que encerra o caminho do atraso.", "As taxas de rolagem e as curvas de safras projetam quanto da inadimplência de hoje vira baixa amanhã.", "As provisões são registradas antes, como perda esperada; a baixa usa a provisão já constituída.", "Baixar não extingue a dívida: a cobrança pode continuar e as recuperações reduzem a perda líquida."])),
            ("Como a Thorcast.AI ajuda", ul(["Os modelos de risco de crédito estimam a probabilidade de inadimplência antes da concessão, então menos empréstimos chegam à baixa.", "Os modelos de cobrança ordenam as contas em atraso por propensão a pagar, sucesso de contato e aceitação de um acordo de pagamento, o que reduz o fluxo para a baixa.", "As camadas de decisão mostram aprovação, risco e impacto econômico em cada ponto de corte, incluindo as perdas esperadas."])),
        ],
        FAQ=[("Quando um empréstimo é baixado a prejuízo?", "Depende do produto, do regulador e da política do credor; em muitos créditos ao consumidor acontece depois de um número fixo de dias de atraso, como 120 ou 180."),
             ("A baixa significa que o tomador não deve mais?", "Não. É o reconhecimento contábil da perda. A dívida continua existindo e a cobrança pode continuar."),
             ("Qual a diferença entre baixa bruta e líquida?", "A bruta conta tudo o que foi baixado; a líquida desconta o que depois é recuperado dessas contas.")],
        MORE=[("o-que-e-inadimplencia.html", "O que é inadimplência"), ("taxa-de-rolagem-roll-rate.html", "Taxa de rolagem (roll rate)"), ("analise-de-safras-vintage.html", "Análise de safras (vintage)"), ("perda-dada-a-inadimplencia-lgd.html", "Perda dada a inadimplência (LGD)"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Swap set
SWAPSET = {
    "en": dict(
        FILE="swap-set-analysis.html", TERM="Swap set analysis",
        TITLE="Swap set analysis: swap-ins, swap-outs and the real gain of a new model",
        DESC="What a swap set is, how swap-ins and swap-outs explain the gain of a new credit model or policy, a worked example and how to read it at the same approval rate.",
        SHORT="When a new model or policy replaces the current one, most applicants get the same decision. The swap set is the group whose decision changes: swap-ins (declined before, approved now) and swap-outs (approved before, declined now). Comparing their bad rates shows where the gain really comes from.",
        SECTIONS=[
            ("How to build it", ul(["Score the same applicants with the current and the new model.", "Apply each model's cutoff, ideally at the same approval rate.", "Split applicants into four groups: approved by both, declined by both, swap-ins and swap-outs.", "Compare the bad rate and the value of swap-ins and swap-outs."])),
            ("Worked example (illustrative figures)", table(["Group", "Applicants", "Bad rate"], [["Approved by both", "6,100", "5.6%"], ["Swap-outs (approved only by the current model)", "900", "13.1%"], ["Swap-ins (approved only by the new model)", "900", "4.2%"], ["Declined by both", "2,100", "—"]])
             + "<p>At the same approval rate, the new model drops 900 applicants with a 13.1% bad rate and takes 900 with 4.2%. The whole improvement comes from that exchange.</p>"),
            ("Swap-ins need care", "<p>Swap-ins were declined in the past, so their outcome is often unknown. <a href=\"reject-inference-analysis.html\">Reject inference</a> estimates it, and a live test with a small share of traffic confirms it.</p>"),
            ("How Thorcast.AI helps", ul(["Champion–Challenger compares both models at the same operating point (the top X% by risk), with both confusion matrices and the marginal matrix of differences.", "The differential scorecard shows, band by band, where the new model sends more or fewer events.", "The Decision Layer sheet computes the economic result of both models at the cutoff."])),
        ],
        FAQ=[("What is a swap-in?", "An applicant declined by the current model or policy and approved by the new one."),
             ("Why compare at the same approval rate?", "So that the difference reflects better ranking, not simply approving more or fewer applicants."),
             ("How do I know how swap-ins would have performed?", "With reject inference on historical data and, before full rollout, a live test on a small share of applicants.")],
        MORE=[("how-to-run-a-champion-challenger-test.html", "How to run a champion–challenger test"), ("champion-challenger.html", "Champion–challenger"), ("reject-inference-analysis.html", "Reject inference analysis"), ("bad-rate.html", "Bad rate"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="analisis-swap-set.html", TERM="Análisis de swap set",
        TITLE="Análisis de swap set: swap-in, swap-out y la ganancia real de un modelo nuevo",
        DESC="Qué es el swap set, cómo los swap-in y swap-out explican la ganancia de un modelo o una política de crédito nueva, un ejemplo resuelto y cómo leerlo con la misma tasa de aprobación.",
        SHORT="Cuando un modelo o una política nueva reemplaza a la actual, la mayoría de los solicitantes recibe la misma decisión. El swap set es el grupo cuya decisión cambia: los swap-in (rechazados antes, aprobados ahora) y los swap-out (aprobados antes, rechazados ahora). Comparar sus tasas de malos muestra de dónde viene de verdad la ganancia.",
        SECTIONS=[
            ("Cómo armarlo", ul(["Puntúa a los mismos solicitantes con el modelo actual y con el nuevo.", "Aplica el punto de corte de cada modelo, idealmente con la misma tasa de aprobación.", "Divide a los solicitantes en cuatro grupos: aprobados por ambos, rechazados por ambos, swap-in y swap-out.", "Compara la tasa de malos y el valor de los swap-in y los swap-out."])),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Grupo", "Solicitantes", "Tasa de malos"], [["Aprobados por ambos", "6.100", "5,6 %"], ["Swap-out (aprobados solo por el modelo actual)", "900", "13,1 %"], ["Swap-in (aprobados solo por el modelo nuevo)", "900", "4,2 %"], ["Rechazados por ambos", "2.100", "—"]])
             + "<p>Con la misma tasa de aprobación, el modelo nuevo deja fuera a 900 solicitantes con 13,1 % de malos y toma a 900 con 4,2 %. Toda la mejora viene de ese intercambio.</p>"),
            ("Los swap-in requieren cuidado", "<p>Los swap-in fueron rechazados en el pasado, así que muchas veces no se conoce su resultado. La <a href=\"analisis-inferencia-de-rechazados.html\">inferencia de rechazados</a> lo estima, y una prueba en vivo con una parte pequeña del flujo lo confirma.</p>"),
            ("Cómo ayuda Thorcast.AI", ul(["Champion–Challenger compara ambos modelos en el mismo punto de operación (el X % de mayor riesgo), con las dos matrices de confusión y la matriz marginal de diferencias.", "El scorecard diferencial muestra, tramo a tramo, dónde el modelo nuevo concentra más o menos eventos.", "La hoja de capas de decisión calcula el resultado económico de ambos modelos en el punto de corte."])),
        ],
        FAQ=[("¿Qué es un swap-in?", "Un solicitante rechazado por el modelo o la política actual y aprobado por el nuevo."),
             ("¿Por qué comparar con la misma tasa de aprobación?", "Para que la diferencia refleje un mejor ordenamiento y no simplemente aprobar a más o a menos solicitantes."),
             ("¿Cómo sé cómo se habrían comportado los swap-in?", "Con inferencia de rechazados sobre datos históricos y, antes de implementar del todo, una prueba en vivo con una parte pequeña de los solicitantes.")],
        MORE=[("como-hacer-una-prueba-champion-challenger.html", "Cómo hacer una prueba champion–challenger"), ("modelo-campeon-retador.html", "Champion–challenger"), ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados"), ("tasa-de-malos-bad-rate.html", "Tasa de malos (bad rate)"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="analise-swap-set.html", TERM="Análise de swap set",
        TITLE="Análise de swap set: swap-in, swap-out e o ganho real de um modelo novo",
        DESC="O que é o swap set, como os swap-in e swap-out explicam o ganho de um modelo ou de uma política de crédito nova, um exemplo resolvido e como lê-lo com a mesma taxa de aprovação.",
        SHORT="Quando um modelo ou uma política nova substitui a atual, a maioria dos proponentes recebe a mesma decisão. O swap set é o grupo cuja decisão muda: os swap-in (recusados antes, aprovados agora) e os swap-out (aprovados antes, recusados agora). Comparar as taxas de maus deles mostra de onde vem de verdade o ganho.",
        SECTIONS=[
            ("Como montar", ul(["Pontue os mesmos proponentes com o modelo atual e com o novo.", "Aplique o ponto de corte de cada modelo, de preferência com a mesma taxa de aprovação.", "Divida os proponentes em quatro grupos: aprovados pelos dois, recusados pelos dois, swap-in e swap-out.", "Compare a taxa de maus e o valor dos swap-in e dos swap-out."])),
            ("Exemplo resolvido (números ilustrativos)", table(["Grupo", "Proponentes", "Taxa de maus"], [["Aprovados pelos dois", "6.100", "5,6%"], ["Swap-out (aprovados só pelo modelo atual)", "900", "13,1%"], ["Swap-in (aprovados só pelo modelo novo)", "900", "4,2%"], ["Recusados pelos dois", "2.100", "—"]])
             + "<p>Com a mesma taxa de aprovação, o modelo novo deixa de fora 900 proponentes com 13,1% de maus e aprova 900 com 4,2%. Toda a melhora vem dessa troca.</p>"),
            ("Os swap-in exigem cuidado", "<p>Os swap-in foram recusados no passado, então muitas vezes o resultado deles não é conhecido. A <a href=\"analise-inferencia-de-rejeitados.html\">inferência de rejeitados</a> o estima, e um teste ao vivo com uma parte pequena do fluxo o confirma.</p>"),
            ("Como a Thorcast.AI ajuda", ul(["O Champion–Challenger compara os dois modelos no mesmo ponto de operação (os X% de maior risco), com as duas matrizes de confusão e a matriz marginal de diferenças.", "O scorecard diferencial mostra, faixa a faixa, onde o modelo novo concentra mais ou menos eventos.", "A aba de camadas de decisão calcula o resultado econômico dos dois modelos no ponto de corte."])),
        ],
        FAQ=[("O que é um swap-in?", "Um proponente recusado pelo modelo ou pela política atual e aprovado pelo novo."),
             ("Por que comparar com a mesma taxa de aprovação?", "Para que a diferença reflita uma ordenação melhor e não simplesmente aprovar mais ou menos proponentes."),
             ("Como sei como os swap-in teriam se comportado?", "Com inferência de rejeitados sobre dados históricos e, antes da implantação completa, um teste ao vivo com uma parte pequena dos proponentes.")],
        MORE=[("como-fazer-um-teste-champion-challenger.html", "Como fazer um teste champion–challenger"), ("modelo-campeao-desafiante.html", "Champion–challenger"), ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"), ("taxa-de-maus-bad-rate.html", "Taxa de maus (bad rate)"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Overfitting
OVERFIT = {
    "en": dict(
        FILE="overfitting.html", TERM="Overfitting",
        TITLE="Overfitting in machine learning: how to detect and prevent it",
        DESC="What overfitting is, how to spot it by comparing train and test results and with learning curves, a worked credit example, and the main ways to prevent it: regularization, simpler models, cross-validation and out-of-time tests.",
        SHORT="Overfitting happens when a model learns the noise and quirks of its training data instead of the general pattern. It shows excellent results on the data it was trained on and much weaker results on new data.",
        SECTIONS=[
            ("How to spot it", ul(["A large gap between train and test metrics, for example Gini 0.72 in training and 0.45 in testing.", "A learning curve where the training score stays far above the validation score.", "Results that change a lot between cross-validation folds.", "Many variables or very deep trees for a small amount of data."])),
            ("Worked example (illustrative figures)", table(["Model", "Gini in training", "Gini in testing"], [["Deep trees, 300 variables", "0.72", "0.45"], ["Regularized, 40 variables", "0.52", "0.49"]])
             + "<p>The second model looks worse in training but is better where it matters: on applicants it has never seen.</p>"),
            ("How to prevent it", ul(["<strong>Regularization:</strong> ridge, lasso or elastic net in linear models; depth, leaf size and learning rate limits in tree models.", "<strong>Fewer, better variables.</strong>", "<strong>Cross-validation</strong> when data is limited, and an <strong>out-of-time test</strong> when the model will be used in the future.", "<strong>More data</strong>, for example by adding alternative data instead of adding more derived variables."])),
            ("How Thorcast.AI helps", ul(["The evaluation tab shows metrics for train, test and train + test side by side, plus a learning curve.", "You can split by random percentage, by date vintages or with cross-validation (2 to 20 folds) when there are fewer rows.", "AutoML includes regularized logistic regressions and tuned tree models, and MJÖ flags metrics that look too good to be true."])),
        ],
        FAQ=[("What is the difference between overfitting and underfitting?", "Overfitting learns too much of the training data, including noise; underfitting learns too little and misses real patterns. Both perform poorly on new data."),
             ("Is a small gap between train and test normal?", "Yes. Some gap is expected; what matters is that it is small and that test performance is stable over time."),
             ("Does more data always fix overfitting?", "It helps a lot, but the variables and the model's complexity still need to match the size and quality of the data.")],
        MORE=[("target-leakage.html", "Target leakage"), ("gini-coefficient-credit-scoring.html", "Gini coefficient"), ("model-drift.html", "Model drift"), ("automl-platform.html", "AutoML platform"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="sobreajuste-overfitting.html", TERM="Sobreajuste (overfitting)",
        TITLE="Sobreajuste (overfitting) en machine learning: cómo detectarlo y evitarlo",
        DESC="Qué es el sobreajuste (overfitting), cómo detectarlo comparando resultados de entrenamiento y prueba y con curvas de aprendizaje, un ejemplo de crédito y las principales formas de evitarlo: regularización, modelos más simples, validación cruzada y pruebas fuera de tiempo.",
        SHORT="El sobreajuste (overfitting) ocurre cuando un modelo aprende el ruido y las particularidades de sus datos de entrenamiento en lugar del patrón general. Muestra resultados excelentes en los datos con que se entrenó y mucho más débiles en datos nuevos.",
        SECTIONS=[
            ("Cómo detectarlo", ul(["Una gran diferencia entre las métricas de entrenamiento y de prueba, por ejemplo Gini 0,72 en entrenamiento y 0,45 en prueba.", "Una curva de aprendizaje en la que el resultado de entrenamiento queda muy por encima del de validación.", "Resultados que cambian mucho entre los pliegues de la validación cruzada.", "Muchas variables o árboles muy profundos para pocos datos."])),
            ("Ejemplo resuelto (cifras ilustrativas)", table(["Modelo", "Gini en entrenamiento", "Gini en prueba"], [["Árboles profundos, 300 variables", "0,72", "0,45"], ["Regularizado, 40 variables", "0,52", "0,49"]])
             + "<p>El segundo modelo se ve peor en entrenamiento pero es mejor donde importa: con solicitantes que nunca ha visto.</p>"),
            ("Cómo evitarlo", ul(["<strong>Regularización:</strong> ridge, lasso o elastic net en modelos lineales; límites de profundidad, tamaño de hoja y tasa de aprendizaje en modelos de árboles.", "<strong>Menos variables y mejores.</strong>", "<strong>Validación cruzada</strong> cuando hay pocos datos, y una <strong>prueba fuera de tiempo</strong> cuando el modelo se usará en el futuro.", "<strong>Más datos</strong>, por ejemplo sumando datos alternativos en lugar de más variables derivadas."])),
            ("Cómo ayuda Thorcast.AI", ul(["La pestaña de evaluación muestra las métricas de entrenamiento, prueba y entrenamiento + prueba lado a lado, más una curva de aprendizaje.", "Puedes dividir por porcentaje aleatorio, por cosechas de fecha o con validación cruzada (de 2 a 20 pliegues) cuando hay menos filas.", "AutoML incluye regresiones logísticas regularizadas y modelos de árboles ajustados, y MJÖ avisa de métricas que parecen demasiado buenas para ser ciertas."])),
        ],
        FAQ=[("¿Qué diferencia hay entre sobreajuste y subajuste?", "El sobreajuste aprende demasiado de los datos de entrenamiento, incluido el ruido; el subajuste aprende muy poco y pierde patrones reales. Ambos rinden mal con datos nuevos."),
             ("¿Es normal una pequeña diferencia entre entrenamiento y prueba?", "Sí. Algo de diferencia es esperable; lo importante es que sea pequeña y que el desempeño en prueba sea estable en el tiempo."),
             ("¿Más datos siempre corrigen el sobreajuste?", "Ayudan mucho, pero las variables y la complejidad del modelo deben seguir acordes al tamaño y la calidad de los datos.")],
        MORE=[("fuga-de-informacion-target-leakage.html", "Fuga de información (target leakage)"), ("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"), ("deriva-del-modelo-drift.html", "Deriva del modelo (drift)"), ("plataforma-automl.html", "Plataforma de AutoML"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="overfitting-sobreajuste.html", TERM="Overfitting (sobreajuste)",
        TITLE="Overfitting em machine learning: como detectar e evitar",
        DESC="O que é overfitting (sobreajuste), como detectá-lo comparando resultados de treino e teste e com curvas de aprendizado, um exemplo de crédito e as principais formas de evitá-lo: regularização, modelos mais simples, validação cruzada e testes fora do tempo.",
        SHORT="O overfitting (sobreajuste) acontece quando um modelo aprende o ruído e as particularidades dos dados de treino em vez do padrão geral. Mostra resultados excelentes nos dados em que foi treinado e bem mais fracos em dados novos.",
        SECTIONS=[
            ("Como detectar", ul(["Uma grande diferença entre as métricas de treino e de teste, por exemplo Gini 0,72 no treino e 0,45 no teste.", "Uma curva de aprendizado em que o resultado de treino fica bem acima do de validação.", "Resultados que mudam muito entre as dobras da validação cruzada.", "Muitas variáveis ou árvores muito profundas para poucos dados."])),
            ("Exemplo resolvido (números ilustrativos)", table(["Modelo", "Gini no treino", "Gini no teste"], [["Árvores profundas, 300 variáveis", "0,72", "0,45"], ["Regularizado, 40 variáveis", "0,52", "0,49"]])
             + "<p>O segundo modelo parece pior no treino, mas é melhor onde importa: em proponentes que nunca viu.</p>"),
            ("Como evitar", ul(["<strong>Regularização:</strong> ridge, lasso ou elastic net em modelos lineares; limites de profundidade, tamanho de folha e taxa de aprendizado em modelos de árvores.", "<strong>Menos variáveis e melhores.</strong>", "<strong>Validação cruzada</strong> quando há poucos dados, e um <strong>teste fora do tempo</strong> quando o modelo será usado no futuro.", "<strong>Mais dados</strong>, por exemplo somando dados alternativos em vez de mais variáveis derivadas."])),
            ("Como a Thorcast.AI ajuda", ul(["A aba de avaliação mostra as métricas de treino, teste e treino + teste lado a lado, além de uma curva de aprendizado.", "Você pode dividir por porcentagem aleatória, por safras de data ou com validação cruzada (de 2 a 20 dobras) quando há menos linhas.", "O AutoML inclui regressões logísticas regularizadas e modelos de árvores ajustados, e o MJÖ avisa sobre métricas que parecem boas demais para ser verdade."])),
        ],
        FAQ=[("Qual a diferença entre overfitting e underfitting?", "O overfitting aprende demais dos dados de treino, incluindo o ruído; o underfitting aprende de menos e perde padrões reais. Os dois vão mal em dados novos."),
             ("É normal uma pequena diferença entre treino e teste?", "Sim. Alguma diferença é esperada; o importante é que seja pequena e que o desempenho no teste seja estável no tempo."),
             ("Mais dados sempre corrigem o overfitting?", "Ajudam muito, mas as variáveis e a complexidade do modelo precisam continuar de acordo com o tamanho e a qualidade dos dados.")],
        MORE=[("vazamento-de-dados-target-leakage.html", "Vazamento do alvo (target leakage)"), ("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"), ("deriva-do-modelo-drift.html", "Deriva do modelo (drift)"), ("plataforma-de-automl.html", "Plataforma de AutoML"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- CLTV
CLTV = {
    "en": dict(
        FILE="customer-lifetime-value-cltv.html", TERM="Customer lifetime value (CLTV)",
        TITLE="Customer lifetime value (CLTV): formula, example and use in retention",
        DESC="What customer lifetime value (CLTV) is, a simple formula with retention and discount rate, a worked example, and how CLTV decides whether a retention offer, a credit approval or a cross-sell campaign pays off.",
        SHORT="Customer lifetime value (CLTV) is the total margin a customer is expected to bring over the whole relationship, net of costs and usually discounted to today. It tells a business how much it is worth spending to win, keep or grow each customer.",
        SECTIONS=[
            ("A simple formula", FORMULA.format("CLTV ≈ annual margin × 1 ÷ (1 − retention rate) &nbsp;·&nbsp; discounted: margin × (1 + d) ÷ (1 + d − retention)")
             + "<p><strong>Example (illustrative):</strong> a margin of 240 a year and 80% annual retention give an expected lifetime of 5 years and a CLTV of about 1,200; discounted at 10% a year, about 880.</p>"),
            ("CLTV in a retention decision (illustrative figures)", FORMULA.format("Value of contacting = churn probability × CLTV × offer success rate − offer cost")
             + table(["Customer", "Churn probability", "Value of contacting"], [["High risk", "30%", "0.30 × 1,200 × 25% − 40 = <strong>+50</strong>"], ["Low risk", "10%", "0.10 × 1,200 × 25% − 40 = <strong>−10</strong>"]])
             + "<p>It pays to contact the first customer and not the second. The same logic sets how many customers a campaign should reach.</p>"),
            ("Where CLTV is used", ul(["<strong>Retention:</strong> how much an offer to keep each customer is worth.", "<strong>Origination:</strong> the value of approving a customer goes beyond the first loan.", "<strong>Cross-sell and acquisition:</strong> how much to spend to win or grow each segment."])),
            ("How Thorcast.AI helps", ul(["The Churn &amp; attrition decision layer calculates, band by band, the expected value recovered per contacted customer from the churn probability, an editable CLTV per score band, the offer cost and its success rate.", "Propensity-to-buy and cross-sell decision layers turn propensity into expected return at every cutoff.", "Champion–Challenger compares the economic result of two models with the same inputs."])),
        ],
        FAQ=[("What is the difference between CLTV and revenue per customer?", "CLTV uses margin, not revenue, and covers the whole expected relationship, not one period."),
             ("Should CLTV be discounted?", "For long relationships, yes: a margin received in five years is worth less than one received today."),
             ("Can CLTV differ by risk band?", "Yes. Riskier or less engaged customers often have shorter relationships and lower CLTV, which is why it is useful to set it per score band.")],
        MORE=[("what-is-churn.html", "What is churn"), ("propensity-model.html", "Propensity model"), ("lift-chart.html", "Lift and cumulative gains"), ("churn-prediction-software.html", "Churn prediction software"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="valor-de-vida-del-cliente-cltv.html", TERM="Valor de vida del cliente (CLTV)",
        TITLE="Valor de vida del cliente (CLTV): fórmula, ejemplo y uso en retención",
        DESC="Qué es el valor de vida del cliente (CLTV), una fórmula simple con retención y tasa de descuento, un ejemplo resuelto, y cómo el CLTV decide si conviene una oferta de retención, una aprobación de crédito o una campaña de venta cruzada.",
        SHORT="El valor de vida del cliente (CLTV, por customer lifetime value) es el margen total que se espera que un cliente aporte durante toda la relación, neto de costos y normalmente descontado a hoy. Indica cuánto vale la pena gastar para ganar, retener o hacer crecer a cada cliente.",
        SECTIONS=[
            ("Una fórmula simple", FORMULA.format("CLTV ≈ margen anual × 1 ÷ (1 − tasa de retención) &nbsp;·&nbsp; descontado: margen × (1 + d) ÷ (1 + d − retención)")
             + "<p><strong>Ejemplo (ilustrativo):</strong> un margen de 240 al año y una retención anual de 80 % dan una vida esperada de 5 años y un CLTV de unos 1.200; descontado al 10 % anual, unos 880.</p>"),
            ("El CLTV en una decisión de retención (cifras ilustrativas)", FORMULA.format("Valor de contactar = probabilidad de fuga × CLTV × tasa de éxito de la oferta − costo de la oferta")
             + table(["Cliente", "Probabilidad de fuga", "Valor de contactar"], [["Riesgo alto", "30 %", "0,30 × 1.200 × 25 % − 40 = <strong>+50</strong>"], ["Riesgo bajo", "10 %", "0,10 × 1.200 × 25 % − 40 = <strong>−10</strong>"]])
             + "<p>Conviene contactar al primer cliente y no al segundo. La misma lógica fija a cuántos clientes debe llegar una campaña.</p>"),
            ("Dónde se usa el CLTV", ul(["<strong>Retención:</strong> cuánto vale una oferta para retener a cada cliente.", "<strong>Originación:</strong> el valor de aprobar a un cliente va más allá del primer crédito.", "<strong>Venta cruzada y adquisición:</strong> cuánto gastar para ganar o hacer crecer cada segmento."])),
            ("Cómo ayuda Thorcast.AI", ul(["La capa de decisión de fuga de clientes (Churn &amp; attrition) calcula, tramo a tramo, el valor esperado recuperado por cliente contactado a partir de la probabilidad de fuga, un CLTV editable por tramo de score, el costo de la oferta y su tasa de éxito.", "Las capas de decisión de propensión de compra y venta cruzada convierten la propensión en retorno esperado en cada punto de corte.", "Champion–Challenger compara el resultado económico de dos modelos con los mismos supuestos."])),
        ],
        FAQ=[("¿Qué diferencia hay entre el CLTV y el ingreso por cliente?", "El CLTV usa margen, no ingreso, y abarca toda la relación esperada, no un solo período."),
             ("¿Conviene descontar el CLTV?", "En relaciones largas, sí: un margen que llega en cinco años vale menos que uno que llega hoy."),
             ("¿El CLTV puede variar por tramo de riesgo?", "Sí. Los clientes más riesgosos o menos comprometidos suelen tener relaciones más cortas y un CLTV menor, por eso es útil fijarlo por tramo de score.")],
        MORE=[("que-es-churn.html", "Qué es el churn"), ("modelo-de-propension.html", "Modelo de propensión"), ("curva-lift-modelo-predictivo.html", "Lift y ganancias acumuladas"), ("software-prediccion-churn.html", "Software de predicción de churn"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="valor-do-tempo-de-vida-do-cliente-cltv.html", TERM="Valor do tempo de vida do cliente (CLTV)",
        TITLE="Valor do tempo de vida do cliente (CLTV): fórmula, exemplo e uso na retenção",
        DESC="O que é o valor do tempo de vida do cliente (CLTV), uma fórmula simples com retenção e taxa de desconto, um exemplo resolvido, e como o CLTV decide se vale a pena uma oferta de retenção, uma aprovação de crédito ou uma campanha de venda cruzada.",
        SHORT="O valor do tempo de vida do cliente (CLTV, de customer lifetime value) é a margem total que se espera que um cliente traga durante todo o relacionamento, líquida de custos e normalmente descontada para hoje. Indica quanto vale a pena gastar para ganhar, reter ou fazer crescer cada cliente.",
        SECTIONS=[
            ("Uma fórmula simples", FORMULA.format("CLTV ≈ margem anual × 1 ÷ (1 − taxa de retenção) &nbsp;·&nbsp; descontado: margem × (1 + d) ÷ (1 + d − retenção)")
             + "<p><strong>Exemplo (ilustrativo):</strong> uma margem de 240 por ano e retenção anual de 80% dão uma vida esperada de 5 anos e um CLTV de cerca de 1.200; descontado a 10% ao ano, cerca de 880.</p>"),
            ("O CLTV em uma decisão de retenção (números ilustrativos)", FORMULA.format("Valor de contatar = probabilidade de churn × CLTV × taxa de sucesso da oferta − custo da oferta")
             + table(["Cliente", "Probabilidade de churn", "Valor de contatar"], [["Risco alto", "30%", "0,30 × 1.200 × 25% − 40 = <strong>+50</strong>"], ["Risco baixo", "10%", "0,10 × 1.200 × 25% − 40 = <strong>−10</strong>"]])
             + "<p>Vale a pena contatar o primeiro cliente e não o segundo. A mesma lógica define quantos clientes uma campanha deve alcançar.</p>"),
            ("Onde o CLTV é usado", ul(["<strong>Retenção:</strong> quanto vale uma oferta para reter cada cliente.", "<strong>Concessão:</strong> o valor de aprovar um cliente vai além do primeiro empréstimo.", "<strong>Venda cruzada e aquisição:</strong> quanto gastar para ganhar ou fazer crescer cada segmento."])),
            ("Como a Thorcast.AI ajuda", ul(["A camada de decisão de churn (Churn &amp; attrition) calcula, faixa a faixa, o valor esperado recuperado por cliente contatado a partir da probabilidade de churn, um CLTV editável por faixa de score, o custo da oferta e a taxa de sucesso.", "As camadas de decisão de propensão de compra e venda cruzada transformam a propensão em retorno esperado em cada ponto de corte.", "O Champion–Challenger compara o resultado econômico de dois modelos com as mesmas premissas."])),
        ],
        FAQ=[("Qual a diferença entre CLTV e receita por cliente?", "O CLTV usa margem, não receita, e cobre todo o relacionamento esperado, não um único período."),
             ("Deve-se descontar o CLTV?", "Em relacionamentos longos, sim: uma margem recebida daqui a cinco anos vale menos que uma recebida hoje."),
             ("O CLTV pode variar por faixa de risco?", "Sim. Clientes mais arriscados ou menos engajados costumam ter relacionamentos mais curtos e CLTV menor, por isso é útil defini-lo por faixa de score.")],
        MORE=[("o-que-e-churn.html", "O que é churn"), ("modelo-de-propensao.html", "Modelo de propensão"), ("curva-lift-modelo-preditivo.html", "Lift e ganhos acumulados"), ("software-de-previsao-de-churn.html", "Software de previsão de churn"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Propensity
PROPENSITY = {
    "en": dict(
        FILE="propensity-model.html", TERM="Propensity model",
        TITLE="Propensity model: predicting who will buy, respond or pay",
        DESC="What a propensity model is, common types (propensity to buy, cross-sell, respond, pay), how to build one, a worked cross-sell example with contact cost and margin, and how to choose how many customers to contact.",
        SHORT="A propensity model estimates how likely each customer is to take a specific action, such as buying a product, responding to an offer, accepting a payment arrangement or paying a debt. It ranks customers so that limited contacts and budget go where the action is most likely.",
        SECTIONS=[
            ("Common propensity models", table(["Model", "Action predicted", "Typical use"], [["Propensity to buy", "Buys a given product", "Acquisition and upsell"], ["Cross-sell", "Adds a second product", "Campaigns to the current base"], ["Propensity to pay", "Pays an overdue debt", "Collections prioritization"], ["Lead qualification", "A lead becomes a customer", "Sales team focus"]])),
            ("Worked example (illustrative figures)", "<p>A bank offers a second product to 50,000 customers. The average take-up rate is 3%; contacting costs 2 and each sale brings a margin of 150.</p>"
             + table(["Group", "Take-up rate", "Value per contact"], [["Top 10% by propensity", "12%", "0.12 × 150 − 2 = <strong>+16.0</strong>"], ["Average customer", "3%", "0.03 × 150 − 2 = <strong>+2.5</strong>"], ["Bottom 50%", "1%", "0.01 × 150 − 2 = <strong>−0.5</strong>"]])
             + "<p>Contacting the bottom half loses money; focusing on the top groups multiplies the return of the campaign.</p>"),
            ("How to build one", ul(["Define the action and the time window, for example a purchase within 60 days of the offer.", "Use the customer's history as it was before the offer, to avoid leakage.", "Validate ranking with lift and gains in the top deciles, not only AUC.", "Choose how many customers to contact from the economics: contact cost, margin and capacity."])),
            ("How Thorcast.AI helps", ul(["MJÖ builds and compares propensity models and explains which signals drive each score.", "Decision layers for lead qualification, propensity to buy, cross-sell and propensity to pay turn the score into expected return at every cutoff.", "Alternative data from an email, phone or address adds signals for customers with little history."])),
        ],
        FAQ=[("What is the difference between a propensity model and a churn model?", "A churn model is a propensity model for one action: leaving. The same method applies to buying, responding or paying."),
             ("How do I measure a propensity model?", "With lift and cumulative gains in the top deciles and, after the campaign, with a control group that was not contacted."),
             ("How many customers should I contact?", "Until the expected value of one more contact, propensity × margin − cost, stops being positive or the team's capacity runs out.")],
        MORE=[("lift-chart.html", "Lift and cumulative gains"), ("customer-lifetime-value-cltv.html", "Customer lifetime value (CLTV)"), ("collections-model-propensity-to-pay.html", "Collections model: propensity to pay"), ("confusion-matrix.html", "Confusion matrix"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="modelo-de-propension.html", TERM="Modelo de propensión",
        TITLE="Modelo de propensión: predecir quién comprará, responderá o pagará",
        DESC="Qué es un modelo de propensión, sus tipos más comunes (propensión de compra, venta cruzada, respuesta, pago), cómo construirlo, un ejemplo de venta cruzada con costo de contacto y margen, y cómo decidir a cuántos clientes contactar.",
        SHORT="Un modelo de propensión estima qué tan probable es que cada cliente realice una acción específica, como comprar un producto, responder a una oferta, aceptar un acuerdo de pago o pagar una deuda. Ordena a los clientes para que los contactos y el presupuesto limitados vayan donde la acción es más probable.",
        SECTIONS=[
            ("Modelos de propensión comunes", table(["Modelo", "Acción que predice", "Uso típico"], [["Propensión de compra", "Compra un producto dado", "Adquisición y upsell"], ["Venta cruzada", "Suma un segundo producto", "Campañas a la base actual"], ["Propensión a pagar", "Paga una deuda atrasada", "Priorización de cobranza"], ["Calificación de leads", "Un lead se convierte en cliente", "Foco del equipo comercial"]])),
            ("Ejemplo resuelto (cifras ilustrativas)", "<p>Un banco ofrece un segundo producto a 50.000 clientes. La tasa promedio de contratación es 3 %; contactar cuesta 2 y cada venta deja un margen de 150.</p>"
             + table(["Grupo", "Tasa de contratación", "Valor por contacto"], [["10 % de mayor propensión", "12 %", "0,12 × 150 − 2 = <strong>+16,0</strong>"], ["Cliente promedio", "3 %", "0,03 × 150 − 2 = <strong>+2,5</strong>"], ["50 % de menor propensión", "1 %", "0,01 × 150 − 2 = <strong>−0,5</strong>"]])
             + "<p>Contactar a la mitad inferior pierde dinero; enfocarse en los primeros grupos multiplica el retorno de la campaña.</p>"),
            ("Cómo construirlo", ul(["Define la acción y la ventana de tiempo, por ejemplo una compra dentro de los 60 días posteriores a la oferta.", "Usa la historia del cliente tal como estaba antes de la oferta, para evitar fuga de información.", "Valida el ordenamiento con lift y ganancias en los primeros deciles, no solo con el AUC.", "Decide a cuántos clientes contactar según la economía: costo de contacto, margen y capacidad."])),
            ("Cómo ayuda Thorcast.AI", ul(["MJÖ construye y compara modelos de propensión y explica qué señales determinan cada score.", "Las capas de decisión de calificación de leads, propensión de compra, venta cruzada y propensión a pagar convierten el score en retorno esperado en cada punto de corte.", "Los datos alternativos a partir de un email, un teléfono o una dirección suman señales para clientes con poco historial."])),
        ],
        FAQ=[("¿Qué diferencia hay entre un modelo de propensión y uno de fuga?", "Un modelo de fuga es un modelo de propensión para una acción: irse. El mismo método sirve para comprar, responder o pagar."),
             ("¿Cómo mido un modelo de propensión?", "Con lift y ganancias acumuladas en los primeros deciles y, después de la campaña, con un grupo de control que no fue contactado."),
             ("¿A cuántos clientes debo contactar?", "Hasta que el valor esperado de un contacto más, propensión × margen − costo, deje de ser positivo o se acabe la capacidad del equipo.")],
        MORE=[("curva-lift-modelo-predictivo.html", "Lift y ganancias acumuladas"), ("valor-de-vida-del-cliente-cltv.html", "Valor de vida del cliente (CLTV)"), ("modelo-de-cobranza-propension-a-pagar.html", "Modelo de cobranza: propensión a pagar"), ("matriz-de-confusion.html", "Matriz de confusión"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="modelo-de-propensao.html", TERM="Modelo de propensão",
        TITLE="Modelo de propensão: prever quem vai comprar, responder ou pagar",
        DESC="O que é um modelo de propensão, os tipos mais comuns (propensão de compra, venda cruzada, resposta, pagamento), como construí-lo, um exemplo de venda cruzada com custo de contato e margem, e como decidir quantos clientes contatar.",
        SHORT="Um modelo de propensão estima a probabilidade de cada cliente realizar uma ação específica, como comprar um produto, responder a uma oferta, aceitar um acordo de pagamento ou pagar uma dívida. Ordena os clientes para que os contatos e o orçamento limitados vão para onde a ação é mais provável.",
        SECTIONS=[
            ("Modelos de propensão comuns", table(["Modelo", "Ação que prevê", "Uso típico"], [["Propensão de compra", "Compra um produto dado", "Aquisição e upsell"], ["Venda cruzada", "Soma um segundo produto", "Campanhas para a base atual"], ["Propensão a pagar", "Paga uma dívida em atraso", "Priorização da cobrança"], ["Qualificação de leads", "Um lead vira cliente", "Foco da equipe comercial"]])),
            ("Exemplo resolvido (números ilustrativos)", "<p>Um banco oferece um segundo produto a 50.000 clientes. A taxa média de contratação é 3%; contatar custa 2 e cada venda deixa uma margem de 150.</p>"
             + table(["Grupo", "Taxa de contratação", "Valor por contato"], [["10% de maior propensão", "12%", "0,12 × 150 − 2 = <strong>+16,0</strong>"], ["Cliente médio", "3%", "0,03 × 150 − 2 = <strong>+2,5</strong>"], ["50% de menor propensão", "1%", "0,01 × 150 − 2 = <strong>−0,5</strong>"]])
             + "<p>Contatar a metade inferior perde dinheiro; focar nos primeiros grupos multiplica o retorno da campanha.</p>"),
            ("Como construir", ul(["Defina a ação e a janela de tempo, por exemplo uma compra em até 60 dias depois da oferta.", "Use o histórico do cliente como estava antes da oferta, para evitar vazamento.", "Valide a ordenação com lift e ganhos nos primeiros decis, não só com o AUC.", "Decida quantos clientes contatar pela economia: custo de contato, margem e capacidade."])),
            ("Como a Thorcast.AI ajuda", ul(["O MJÖ constrói e compara modelos de propensão e explica quais sinais determinam cada score.", "As camadas de decisão de qualificação de leads, propensão de compra, venda cruzada e propensão a pagar transformam o score em retorno esperado em cada ponto de corte.", "Os dados alternativos a partir de um e-mail, telefone ou endereço somam sinais para clientes com pouco histórico."])),
        ],
        FAQ=[("Qual a diferença entre um modelo de propensão e um de churn?", "Um modelo de churn é um modelo de propensão para uma ação: sair. O mesmo método serve para comprar, responder ou pagar."),
             ("Como meço um modelo de propensão?", "Com lift e ganhos acumulados nos primeiros decis e, depois da campanha, com um grupo de controle que não foi contatado."),
             ("Quantos clientes devo contatar?", "Até que o valor esperado de mais um contato, propensão × margem − custo, deixe de ser positivo ou acabe a capacidade da equipe.")],
        MORE=[("curva-lift-modelo-preditivo.html", "Lift e ganhos acumulados"), ("valor-do-tempo-de-vida-do-cliente-cltv.html", "Valor do tempo de vida do cliente (CLTV)"), ("modelo-de-cobranca-propensao-a-pagar.html", "Modelo de cobrança: propensão a pagar"), ("matriz-de-confusao.html", "Matriz de confusão"), ("glossario.html", "Glossário completo")]),
}

# ---------------------------------------------------------------- Bad rate
BADRATE = {
    "en": dict(
        FILE="bad-rate.html", TERM="Bad rate",
        TITLE="Bad Rate in Credit Risk: Definition & Example",
        DESC="What bad rate means in credit risk, how to calculate it, cumulative vs marginal bad rate at a cutoff, and a worked example by score band.",
        SHORT="The bad rate is the share of accounts that turned out bad, according to a fixed definition (for example 90+ days past due) within a fixed window (for example 12 months). It is the basic measure of risk for a segment, a score band or the population approved at a cutoff.",
        SECTIONS=[
            ("Defining bad", ul(["<strong>Event:</strong> for example 60+ or 90+ days past due, a charge-off or a restructuring.", "<strong>Window:</strong> how long each account is observed, for example 12 months from origination.", "<strong>Indeterminates:</strong> accounts that are neither clearly good nor bad are often left out of model development.", "Keep the same definition when comparing models, periods or vendors."])),
            ("Cumulative and marginal bad rate (illustrative figures)", "<p>Score bands from safest to riskiest:</p>"
             + table(["Approved bands", "Applicants approved", "Bads", "Cumulative bad rate", "Marginal bad rate of the last band"], [["Bands 5 and 4", "4,870", "170", "3.5%", "4.8%"], ["Bands 5, 4 and 3", "6,950", "350", "5.0%", "8.7%"]])
             + "<p>Adding band 3 lifts the cumulative bad rate only from 3.5% to 5.0%, but the applicants added have a bad rate of 8.7%. Cutoff decisions should look at the marginal bad rate: it is the risk of the customers you are actually adding.</p>"),
            ("Bad rate and economics", "<p>Whether an 8.7% marginal bad rate is acceptable depends on the margin of a good loan and the loss on a bad one. With a margin of 300 and a loss of 2,000, a band breaks even at about a 13% bad rate (300 ÷ 2,300), so band 3 still adds value.</p>"),
            ("How Thorcast.AI helps", ul(["Every model shows the event rate by score band (5, 10 or 20 bands) on test data.", "Decision layers show approval, bad rate and economic impact at every cutoff, so the marginal decision is visible.", "Model Monitoring compares modeling and observed bad rates by score decile."])),
        ],
        FAQ=[("What is the difference between bad rate and default rate?", "They are often used interchangeably. Bad rate depends on the lender's own definition of bad; default rate usually follows a formal definition such as 90+ days past due."),
             ("Why does the bad rate depend on the window?", "Because loans keep going bad as they age. A 6-month bad rate is lower than a 12-month one for the same loans; vintage analysis shows how it grows."),
             ("What is a marginal bad rate?", "The bad rate of the last group of applicants added by moving the cutoff. It is the right measure for deciding whether to approve that group.")],
        MORE=[("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("probability-of-default.html", "Probability of default (PD)"), ("vintage-analysis.html", "Vintage analysis"), ("swap-set-analysis.html", "Swap set analysis"), ("glossary.html", "Full glossary")]),
    "es": dict(
        FILE="tasa-de-malos-bad-rate.html", TERM="Tasa de malos (bad rate)",
        TITLE="Tasa de malos (bad rate): definición y ejemplo",
        DESC="Qué es la tasa de malos (bad rate), cómo calcularla, la diferencia entre la tasa acumulada y la marginal en un punto de corte y un ejemplo por tramo de score.",
        SHORT="La tasa de malos (bad rate) es la proporción de cuentas que resultaron malas según una definición fija (por ejemplo 90 o más días de mora) dentro de una ventana fija (por ejemplo 12 meses). Es la medida básica de riesgo de un segmento, de un tramo de score o de la población aprobada en un punto de corte.",
        SECTIONS=[
            ("Definir qué es malo", ul(["<strong>Evento:</strong> por ejemplo 60 o 90 días de mora o más, un castigo o una reestructuración.", "<strong>Ventana:</strong> cuánto tiempo se observa cada cuenta, por ejemplo 12 meses desde el otorgamiento.", "<strong>Indeterminados:</strong> las cuentas que no son claramente buenas ni malas suelen quedar fuera del desarrollo del modelo.", "Mantén la misma definición al comparar modelos, períodos o proveedores."])),
            ("Tasa de malos acumulada y marginal (cifras ilustrativas)", "<p>Tramos de score del más seguro al más riesgoso:</p>"
             + table(["Tramos aprobados", "Solicitantes aprobados", "Malos", "Tasa de malos acumulada", "Tasa de malos marginal del último tramo"], [["Tramos 5 y 4", "4.870", "170", "3,5 %", "4,8 %"], ["Tramos 5, 4 y 3", "6.950", "350", "5,0 %", "8,7 %"]])
             + "<p>Sumar el tramo 3 sube la tasa acumulada solo de 3,5 % a 5,0 %, pero los solicitantes agregados tienen una tasa de malos de 8,7 %. Las decisiones de punto de corte deben mirar la tasa marginal: es el riesgo de los clientes que de verdad estás sumando.</p>"),
            ("Tasa de malos y economía", "<p>Que una tasa marginal de 8,7 % sea aceptable depende del margen de un crédito bueno y de la pérdida de uno malo. Con un margen de 300 y una pérdida de 2.000, un tramo queda en equilibrio con una tasa de malos de cerca de 13 % (300 ÷ 2.300), así que el tramo 3 todavía suma valor.</p>"),
            ("Cómo ayuda Thorcast.AI", ul(["Cada modelo muestra la tasa de eventos por tramo de score (5, 10 o 20 tramos) en los datos de prueba.", "Las capas de decisión muestran aprobación, tasa de malos e impacto económico en cada punto de corte, así la decisión marginal queda a la vista.", "Model Monitoring compara la tasa de malos del modelamiento y la observada por decil de score."])),
        ],
        FAQ=[("¿Qué diferencia hay entre tasa de malos y tasa de incumplimiento?", "Se usan a menudo como sinónimos. La tasa de malos depende de la definición de malo de cada prestamista; la de incumplimiento suele seguir una definición formal, como 90 o más días de mora."),
             ("¿Por qué la tasa de malos depende de la ventana?", "Porque los créditos siguen cayendo en mora a medida que envejecen. La tasa de malos a 6 meses es menor que a 12 para los mismos créditos; el análisis de cosechas muestra cómo crece."),
             ("¿Qué es la tasa de malos marginal?", "La tasa de malos del último grupo de solicitantes que se suma al mover el punto de corte. Es la medida correcta para decidir si aprobar ese grupo.")],
        MORE=[("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"), ("analisis-de-cosechas-vintage.html", "Análisis de cosechas (vintage)"), ("analisis-swap-set.html", "Análisis de swap set"), ("glosario.html", "Glosario completo")]),
    "pt": dict(
        FILE="taxa-de-maus-bad-rate.html", TERM="Taxa de maus (bad rate)",
        TITLE="Taxa de maus (bad rate): definição e exemplo",
        DESC="O que é a taxa de maus (bad rate), como calculá-la, a diferença entre a taxa acumulada e a marginal em um ponto de corte e um exemplo por faixa de score.",
        SHORT="A taxa de maus (bad rate) é a proporção de contas que se revelaram más segundo uma definição fixa (por exemplo 90 ou mais dias de atraso) dentro de uma janela fixa (por exemplo 12 meses). É a medida básica de risco de um segmento, de uma faixa de score ou da população aprovada em um ponto de corte.",
        SECTIONS=[
            ("Definir o que é mau", ul(["<strong>Evento:</strong> por exemplo 60 ou 90 dias de atraso ou mais, uma baixa a prejuízo ou uma reestruturação.", "<strong>Janela:</strong> por quanto tempo cada conta é observada, por exemplo 12 meses desde a concessão.", "<strong>Indeterminados:</strong> as contas que não são claramente boas nem más costumam ficar fora do desenvolvimento do modelo.", "Mantenha a mesma definição ao comparar modelos, períodos ou fornecedores."])),
            ("Taxa de maus acumulada e marginal (números ilustrativos)", "<p>Faixas de score da mais segura à mais arriscada:</p>"
             + table(["Faixas aprovadas", "Proponentes aprovados", "Maus", "Taxa de maus acumulada", "Taxa de maus marginal da última faixa"], [["Faixas 5 e 4", "4.870", "170", "3,5%", "4,8%"], ["Faixas 5, 4 e 3", "6.950", "350", "5,0%", "8,7%"]])
             + "<p>Somar a faixa 3 sobe a taxa acumulada só de 3,5% para 5,0%, mas os proponentes adicionados têm taxa de maus de 8,7%. As decisões de ponto de corte devem olhar a taxa marginal: é o risco dos clientes que você realmente está somando.</p>"),
            ("Taxa de maus e economia", "<p>Se uma taxa marginal de 8,7% é aceitável depende da margem de um empréstimo bom e da perda de um mau. Com margem de 300 e perda de 2.000, uma faixa fica em equilíbrio com taxa de maus de cerca de 13% (300 ÷ 2.300), então a faixa 3 ainda agrega valor.</p>"),
            ("Como a Thorcast.AI ajuda", ul(["Cada modelo mostra a taxa de eventos por faixa de score (5, 10 ou 20 faixas) nos dados de teste.", "As camadas de decisão mostram aprovação, taxa de maus e impacto econômico em cada ponto de corte, então a decisão marginal fica visível.", "O Model Monitoring compara a taxa de maus da modelagem e a observada por decil de score."])),
        ],
        FAQ=[("Qual a diferença entre taxa de maus e taxa de inadimplência?", "Muitas vezes são usadas como sinônimos. A taxa de maus depende da definição de mau de cada credor; a de inadimplência costuma seguir uma definição formal, como 90 ou mais dias de atraso."),
             ("Por que a taxa de maus depende da janela?", "Porque os empréstimos continuam entrando em atraso à medida que envelhecem. A taxa de maus em 6 meses é menor que em 12 para os mesmos empréstimos; a análise de safras mostra como ela cresce."),
             ("O que é a taxa de maus marginal?", "A taxa de maus do último grupo de proponentes somado ao mover o ponto de corte. É a medida certa para decidir se aprovar esse grupo.")],
        MORE=[("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"), ("analise-de-safras-vintage.html", "Análise de safras (vintage)"), ("analise-swap-set.html", "Análise de swap set"), ("glossario.html", "Glossário completo")]),
}

TERMS = [PSI, WOE, VINTAGE, CHAMP, RISKMODEL, ALTDATA, GINI, KS, ROLL, PD, SCORECARD, LGD, LEAKAGE, LIFT, CALIB, CONFUSION, DRIFT, SHAP, EAD, CHARGEOFF, SWAPSET, OVERFIT, CLTV, PROPENSITY, BADRATE]


# ---------------------------------------------------------------- 2026-12-14: alternative data page becomes a full guide
# Search Console (3 months to 14/12): "alternative credit scoring" pos 33, "alternative data credit scoring" pos 37,
# "alternative credit scoring api" pos 20. The 816-word glossary entry was too thin against long guides.
def _altdata_expand():
    def sec(lang, head):
        return next(x for h, x in ALTDATA[lang]["SECTIONS"] if h == head)

    # ---------- EN
    E = ALTDATA["en"]
    E.update(
        TITLE="Alternative Credit Scoring: How Alternative Data Works (2026 Guide)",
        H1="Alternative credit scoring: how alternative data works (2026 guide)",
        DESC="Alternative credit scoring explained: how alternative data works, its sources, measured lift, regulation and consent, API and batch delivery, and use cases.",
        MODIFIED="2026-12-14")
    E["SECTIONS"] = [
        ("How alternative credit scoring works, step by step",
         ol(["<strong>Start from a key you already have.</strong> An email, a phone number, an address or a tax ID from the application or the customer file.",
             "<strong>Enrich it.</strong> The key is matched to alternative data sources and turned into model-ready signals: contact quality, digital footprint, location, and transactions when the customer shares them.",
             "<strong>Train or update the model.</strong> The new signals are combined with the bureau and your internal history in a credit risk model, usually a scorecard or a gradient-boosted model.",
             "<strong>Measure the lift.</strong> The new model is compared with the current one on the same population before anything changes in production.",
             "<strong>Decide.</strong> The score feeds a decision layer (a cutoff, or rules by segment) that turns risk into approve, review or decline.",
             "<strong>Monitor.</strong> Signal stability and model performance are tracked, because alternative sources can change over time."])),
        ("Common types of alternative data",
         table(["Family", "Examples", "What it adds"],
               [["Contact data quality", "Whether an email or phone is valid, its age and carrier", "Consistency and stability of the applicant's identity"],
                ["Digital footprint", "Which types of platforms an email or phone is linked to", "Signals for people with little or no credit history"],
                ["Location", "Area profile, points of interest and access around an address", "Context of where the person lives or the business operates"],
                ["Telco and utility payments", "Mobile top-ups, phone, electricity or water bills paid on time", "Payment discipline outside the credit system"],
                ["Open banking and cash flow", "Account balances, income and spending patterns, when the customer shares them", "Capacity to pay and income stability"],
                ["Public and business records", "Company registration, tax status, court or property records where the law allows it", "Formality and stability, especially for small businesses"]])),
        ("Alternative vs traditional credit scoring",
         table(["", "Traditional credit scoring", "Alternative credit scoring"],
               [["Main source", "Credit bureau history", "Bureau plus non-credit signals"],
                ["Who it can score", "People and businesses with a credit history", "Also thin-file and new-to-credit applicants"],
                ["Update speed", "As fast as lenders report to the bureau", "Some signals update in days"],
                ["Explainability", "Well understood by validators", "Explainable when every signal has a clear meaning"],
                ["Best use", "Customers the bureau knows well", "Complementing the bureau where it sees little or nothing"]])),
        ("Why lenders use it", sec("en", "Why lenders use it")),
        ("How much does alternative data improve a credit model?",
         "<p>It depends on the portfolio and on how much history the bureau already has. Where the bureau is thin, the gain is usually largest. "
         "As a reference, across 68 models in 12 countries, adding alternative data raised the Gini by a median of 35% "
         '(the founding team’s experience; <a href="faq.html#gini-uplift">how it was measured</a>).</p>'
         "<p>The only number that matters for a lender is its own: measure it on your data with a challenger model, as described below.</p>"),
        ("How to measure its value", sec("en", "How to measure its value")),
        ("Alternative credit scoring API and batch delivery",
         "<p>In underwriting, alternative data enters at the moment of the decision. Lenders usually deliver it in one of two ways:</p>"
         + ul(["<strong>Real time, through an API:</strong> the origination system sends the applicant's keys (email, phone, address) to an alternative credit scoring API and receives the signals or the score in seconds, inside the application flow.",
               "<strong>In batches:</strong> a list of customers or prospects is enriched and scored at once, for pre-approved offers, limit increases, portfolio reviews or collections."])
         + "<p>When you evaluate an alternative credit scoring API, ask for: response time, coverage in your country, which signals come back and their meaning, "
           "how consent is recorded, and whether the same sources are used in training and in production. A model trained on one set of signals and fed another in production loses its lift.</p>"),
        ("Use cases",
         ul(['<strong>Thin-file origination:</strong> approve young adults, migrants and people who have always paid in cash. See the <a href="thin-file-credit-scoring.html">thin-file credit scoring guide</a>.',
             "<strong>Pre-approved offers:</strong> score a prospect list before the campaign, not after.",
             "<strong>Credit line management:</strong> decide limit increases with fresher signals than the last bureau report.",
             '<strong>Collections:</strong> prioritize who to contact and which agreement to offer. See the <a href="collections-model-propensity-to-pay.html">collections model guide</a>.',
             "<strong>Small business lending:</strong> combine business records, location and the owner's profile when financial statements are scarce.",
             '<strong>Insurance underwriting:</strong> the same signals help price and select risks. See <a href="group-life-credit-life-underwriting.html">group life and credit life underwriting</a>.'])),
        ("Regulation, consent and fairness",
         "<p>Alternative data is regulated like any other credit data. In the United States, the Fair Credit Reporting Act applies when data is used to decide on credit, "
         "and the Equal Credit Opportunity Act requires lenders to give the main reasons for an adverse decision. In Latin America and Europe, data protection laws "
         "set how personal data is collected and which consent is required. Good practice everywhere:</p>"
         + sec("en", "Good practice")),
        ("How Thorcast.AI helps", sec("en", "How Thorcast.AI helps")),
    ]
    E["FAQ"] = [("How does alternative credit scoring work?", "It adds signals beyond the credit bureau, such as contact data quality, digital footprint, location or shared transactions, to a credit risk model. The model is trained on your own history, its lift is measured against the current score, and the result feeds the approval decision."),
                ("What is an alternative credit scoring API?", "A service that receives an applicant's keys, such as an email, a phone or an address, and returns alternative data signals or a score in seconds, so the origination system can use them inside the application flow.")] + E["FAQ"] + [
                ("Is alternative credit scoring legal?", "Yes, when the data is obtained lawfully, with the consent your market requires, and used under credit and data protection rules. Lenders must still be able to explain an adverse decision to the customer.")]
    E["MORE"] = [("how-to-choose-credit-scoring-software.html", "Credit scoring software: how to choose"), ("blog-06.html", "Alternative data for credit scoring in Latin America")] + E["MORE"]

    # ---------- ES
    S = ALTDATA["es"]
    S.update(
        TITLE="Scoring crediticio con datos alternativos: guía 2026",
        H1="Scoring crediticio con datos alternativos: cómo funciona (guía 2026)",
        DESC="Scoring crediticio con datos alternativos: cómo funciona, fuentes, mejora medida, regulación y consentimiento, entrega por API o por lotes y casos de uso.",
        MODIFIED="2026-12-14")
    S["SECTIONS"] = [
        ("Cómo funciona el scoring crediticio alternativo, paso a paso",
         ol(["<strong>Parte de una llave que ya tienes.</strong> Un email, un teléfono, una dirección o un RUT de la solicitud o de la ficha del cliente.",
             "<strong>Enriquécela.</strong> La llave se cruza con fuentes de datos alternativos y se convierte en señales listas para modelar: calidad del contacto, huella digital, ubicación y transacciones cuando el cliente las comparte.",
             "<strong>Entrena o actualiza el modelo.</strong> Las señales nuevas se combinan con el buró y tu historial interno en un modelo de riesgo de crédito, normalmente un scorecard o un modelo de gradient boosting.",
             "<strong>Mide la mejora.</strong> El modelo nuevo se compara con el actual sobre la misma población antes de cambiar nada en producción.",
             "<strong>Decide.</strong> El score alimenta una capa de decisión (un punto de corte o reglas por segmento) que convierte el riesgo en aprobar, revisar o rechazar.",
             "<strong>Monitorea.</strong> Se sigue la estabilidad de las señales y el desempeño del modelo, porque las fuentes alternativas pueden cambiar con el tiempo."])),
        ("Tipos comunes de datos alternativos",
         table(["Familia", "Ejemplos", "Qué aporta"],
               [["Calidad del contacto", "Si un email o un teléfono es válido, su antigüedad y su operador", "Consistencia y estabilidad de la identidad del solicitante"],
                ["Huella digital", "A qué tipos de plataformas está vinculado un email o un teléfono", "Señales para personas con poco o ningún historial crediticio"],
                ["Ubicación", "Perfil del área, puntos de interés y accesos alrededor de una dirección", "Contexto de dónde vive la persona u opera el negocio"],
                ["Pagos de telco y servicios", "Recargas, cuentas de teléfono, luz o agua pagadas a tiempo", "Disciplina de pago fuera del sistema de crédito"],
                ["Open banking y flujo de caja", "Saldos, ingresos y patrones de gasto, cuando el cliente los comparte", "Capacidad de pago y estabilidad de ingresos"],
                ["Registros públicos y de empresas", "Inscripción de la empresa, situación tributaria, registros judiciales o de propiedad donde la ley lo permite", "Formalidad y estabilidad, sobre todo en pymes"]])),
        ("Scoring alternativo vs scoring tradicional",
         table(["", "Scoring tradicional", "Scoring alternativo"],
               [["Fuente principal", "Historial en el buró", "Buró más señales no crediticias"],
                ["A quién puede evaluar", "Personas y empresas con historial crediticio", "También a clientes sin historial o nuevos al crédito"],
                ["Velocidad de actualización", "Tan rápida como los prestamistas reportan al buró", "Algunas señales se actualizan en días"],
                ["Explicabilidad", "Bien conocida por los validadores", "Explicable cuando cada señal tiene un significado claro"],
                ["Mejor uso", "Clientes que el buró conoce bien", "Complementar al buró donde ve poco o nada"]])),
        ("Por qué los usan los prestamistas", sec("es", "Por qué los usan los prestamistas")),
        ("¿Cuánto mejora un modelo de crédito con datos alternativos?",
         "<p>Depende de la cartera y de cuánto historial tiene ya el buró. Donde el buró ve poco, la mejora suele ser mayor. "
         "Como referencia, en 68 modelos de 12 países, sumar datos alternativos subió el Gini en una mediana de 35 % "
         '(experiencia del equipo fundador; <a href="preguntas-frecuentes.html#gini-uplift">cómo se midió</a>).</p>'
         "<p>El único número que importa para un prestamista es el suyo: mídelo con tus datos y un modelo retador, como se explica abajo.</p>"),
        ("Cómo medir su valor", sec("es", "Cómo medir su valor")),
        ("API de scoring alternativo y entrega por lotes",
         "<p>En la originación, los datos alternativos entran en el momento de la decisión. Los prestamistas suelen usarlos de una de dos formas:</p>"
         + ul(["<strong>En tiempo real, por API:</strong> el sistema de originación envía las llaves del solicitante (email, teléfono, dirección) a una API de scoring alternativo y recibe las señales o el score en segundos, dentro del flujo de la solicitud.",
               "<strong>Por lotes:</strong> una lista de clientes o prospectos se enriquece y se puntúa de una vez, para ofertas preaprobadas, aumentos de cupo, revisiones de cartera o cobranza."])
         + "<p>Al evaluar una API de scoring alternativo, pregunta por: tiempo de respuesta, cobertura en tu país, qué señales devuelve y qué significa cada una, "
           "cómo se registra el consentimiento y si se usan las mismas fuentes en el entrenamiento y en producción. Un modelo entrenado con unas señales y alimentado con otras en producción pierde su mejora.</p>"),
        ("Casos de uso",
         ul(['<strong>Originación sin historial:</strong> aprobar a jóvenes, migrantes y personas que siempre han pagado en efectivo. Revisa la <a href="scoring-clientes-sin-historial-crediticio.html">guía de scoring de clientes sin historial</a>.',
             "<strong>Ofertas preaprobadas:</strong> puntuar la lista de prospectos antes de la campaña, no después.",
             "<strong>Gestión de cupos:</strong> decidir aumentos de cupo con señales más recientes que el último reporte del buró.",
             '<strong>Cobranza:</strong> priorizar a quién contactar y qué acuerdo ofrecer. Revisa la <a href="modelo-de-cobranza-propension-a-pagar.html">guía de modelos de cobranza</a>.',
             "<strong>Crédito a pymes:</strong> combinar registros de la empresa, ubicación y perfil del dueño cuando hay pocos estados financieros.",
             "<strong>Suscripción de seguros:</strong> las mismas señales ayudan a tarificar y seleccionar riesgos."])),
        ("Regulación, consentimiento y equidad",
         "<p>Los datos alternativos se regulan como cualquier otro dato de crédito. Las leyes de protección de datos de cada país definen cómo se recolectan los datos personales "
         "y qué consentimiento se necesita, y las normas de crédito exigen poder explicar al cliente los motivos principales de una decisión negativa. Buenas prácticas en cualquier mercado:</p>"
         + sec("es", "Buenas prácticas")),
        ("Cómo ayuda Thorcast.AI", sec("es", "Cómo ayuda Thorcast.AI")),
    ]
    S["FAQ"] = [("¿Cómo funciona el scoring crediticio alternativo?", "Suma a un modelo de riesgo de crédito señales que van más allá del buró, como la calidad del contacto, la huella digital, la ubicación o las transacciones compartidas. El modelo se entrena con tu propio historial, su mejora se mide contra el score actual y el resultado alimenta la decisión de aprobación."),
                ("¿Qué es una API de scoring alternativo?", "Un servicio que recibe las llaves de un solicitante, como un email, un teléfono o una dirección, y devuelve en segundos señales de datos alternativos o un score, para que el sistema de originación las use dentro del flujo de la solicitud.")] + S["FAQ"] + [
                ("¿Es legal el scoring crediticio con datos alternativos?", "Sí, cuando los datos se obtienen de forma lícita, con el consentimiento que exige tu mercado, y se usan dentro de las normas de crédito y de protección de datos. El prestamista igual debe poder explicar al cliente una decisión negativa.")]
    S["MORE"] = [("como-elegir-software-scoring-crediticio.html", "Software de scoring crediticio: cómo elegir"), ("blog-06-es.html", "Datos alternativos para scoring crediticio en América Latina")] + S["MORE"]

    # ---------- PT
    P = ALTDATA["pt"]
    P.update(
        TITLE="Credit scoring com dados alternativos: guia 2026",
        H1="Credit scoring com dados alternativos: como funciona (guia 2026)",
        DESC="Credit scoring com dados alternativos: como funciona, fontes, ganho medido, regulação e consentimento, entrega por API ou em lote e casos de uso.",
        MODIFIED="2026-12-14")
    P["SECTIONS"] = [
        ("Como funciona o credit scoring alternativo, passo a passo",
         ol(["<strong>Comece por uma chave que você já tem.</strong> Um email, um telefone, um endereço ou um CPF/CNPJ da proposta ou do cadastro do cliente.",
             "<strong>Enriqueça.</strong> A chave é cruzada com fontes de dados alternativos e vira sinais prontos para modelagem: qualidade do contato, pegada digital, localização e transações quando o cliente as compartilha.",
             "<strong>Treine ou atualize o modelo.</strong> Os novos sinais são combinados com o bureau e o seu histórico interno em um modelo de risco de crédito, normalmente um scorecard ou um modelo de gradient boosting.",
             "<strong>Meça o ganho.</strong> O novo modelo é comparado com o atual na mesma população antes de qualquer mudança em produção.",
             "<strong>Decida.</strong> O score alimenta uma camada de decisão (um ponto de corte ou regras por segmento) que transforma risco em aprovar, revisar ou recusar.",
             "<strong>Monitore.</strong> A estabilidade dos sinais e o desempenho do modelo são acompanhados, porque as fontes alternativas podem mudar com o tempo."])),
        ("Tipos comuns de dados alternativos",
         table(["Família", "Exemplos", "O que acrescenta"],
               [["Qualidade do contato", "Se um email ou telefone é válido, sua idade e operadora", "Consistência e estabilidade da identidade do proponente"],
                ["Pegada digital", "A que tipos de plataformas um email ou telefone está vinculado", "Sinais para pessoas com pouco ou nenhum histórico de crédito"],
                ["Localização", "Perfil da região, pontos de interesse e acessos em torno de um endereço", "Contexto de onde a pessoa mora ou o negócio opera"],
                ["Pagamentos de telecom e serviços", "Recargas, contas de telefone, luz ou água pagas em dia", "Disciplina de pagamento fora do sistema de crédito"],
                ["Open finance e fluxo de caixa", "Saldos, renda e padrões de gasto, quando o cliente os compartilha", "Capacidade de pagamento e estabilidade da renda"],
                ["Registros públicos e de empresas", "Cadastro da empresa, situação fiscal, registros judiciais ou de imóveis onde a lei permite", "Formalidade e estabilidade, sobretudo em PMEs"]])),
        ("Credit scoring alternativo vs tradicional",
         table(["", "Credit scoring tradicional", "Credit scoring alternativo"],
               [["Fonte principal", "Histórico no bureau", "Bureau mais sinais não creditícios"],
                ["Quem consegue avaliar", "Pessoas e empresas com histórico de crédito", "Também clientes sem histórico ou novos no crédito"],
                ["Velocidade de atualização", "Tão rápida quanto os credores informam ao bureau", "Alguns sinais se atualizam em dias"],
                ["Explicabilidade", "Bem conhecida pelos validadores", "Explicável quando cada sinal tem um significado claro"],
                ["Melhor uso", "Clientes que o bureau conhece bem", "Complementar o bureau onde ele vê pouco ou nada"]])),
        ("Por que os credores usam", sec("pt", "Por que os credores usam")),
        ("Quanto os dados alternativos melhoram um modelo de crédito?",
         "<p>Depende da carteira e de quanto histórico o bureau já tem. Onde o bureau vê pouco, o ganho costuma ser maior. "
         "Como referência, em 68 modelos de 12 países, somar dados alternativos elevou o Gini em uma mediana de 35% "
         '(experiência do time fundador; <a href="perguntas-frequentes.html#gini-uplift">como foi medido</a>).</p>'
         "<p>O único número que importa para um credor é o dele: meça com os seus dados e um modelo desafiante, como explicado abaixo.</p>"),
        ("Como medir o valor", sec("pt", "Como medir o valor")),
        ("API de credit scoring alternativo e entrega em lote",
         "<p>Na concessão, os dados alternativos entram no momento da decisão. Os credores costumam usá-los de uma de duas formas:</p>"
         + ul(["<strong>Em tempo real, por API:</strong> o sistema de concessão envia as chaves do proponente (email, telefone, endereço) a uma API de credit scoring alternativo e recebe os sinais ou o score em segundos, dentro do fluxo da proposta.",
               "<strong>Em lote:</strong> uma lista de clientes ou prospects é enriquecida e pontuada de uma vez, para ofertas pré-aprovadas, aumentos de limite, revisões de carteira ou cobrança."])
         + "<p>Ao avaliar uma API de credit scoring alternativo, pergunte: tempo de resposta, cobertura no seu país, quais sinais retornam e o significado de cada um, "
           "como o consentimento é registrado e se as mesmas fontes são usadas no treino e em produção. Um modelo treinado com uns sinais e alimentado com outros em produção perde o ganho.</p>"),
        ("Casos de uso",
         ul(['<strong>Concessão sem histórico:</strong> aprovar jovens, migrantes e pessoas que sempre pagaram em dinheiro. Veja o <a href="score-de-credito-clientes-sem-historico.html">guia de score para clientes sem histórico</a>.',
             "<strong>Ofertas pré-aprovadas:</strong> pontuar a lista de prospects antes da campanha, não depois.",
             "<strong>Gestão de limites:</strong> decidir aumentos de limite com sinais mais recentes que o último relatório do bureau.",
             '<strong>Cobrança:</strong> priorizar quem contatar e qual acordo oferecer. Veja o <a href="modelo-de-cobranca-propensao-a-pagar.html">guia de modelos de cobrança</a>.',
             "<strong>Crédito para PMEs:</strong> combinar registros da empresa, localização e perfil do dono quando há poucas demonstrações financeiras.",
             "<strong>Subscrição de seguros:</strong> os mesmos sinais ajudam a precificar e selecionar riscos."])),
        ("Regulação, consentimento e equidade",
         "<p>Os dados alternativos são regulados como qualquer outro dado de crédito. No Brasil, a LGPD define como os dados pessoais são coletados e tratados, "
         "e as regras de crédito exigem que o credor consiga explicar ao cliente os principais motivos de uma recusa. Boas práticas em qualquer mercado:</p>"
         + sec("pt", "Boas práticas")),
        ("Como a Thorcast.AI ajuda", sec("pt", "Como a Thorcast.AI ajuda")),
    ]
    P["FAQ"] = [("Como funciona o credit scoring alternativo?", "Ele soma a um modelo de risco de crédito sinais além do bureau, como qualidade do contato, pegada digital, localização ou transações compartilhadas. O modelo é treinado com o seu próprio histórico, o ganho é medido contra o score atual e o resultado alimenta a decisão de aprovação."),
                ("O que é uma API de credit scoring alternativo?", "Um serviço que recebe as chaves de um proponente, como email, telefone ou endereço, e devolve em segundos sinais de dados alternativos ou um score, para que o sistema de concessão os use dentro do fluxo da proposta.")] + P["FAQ"] + [
                ("O credit scoring com dados alternativos é legal?", "Sim, quando os dados são obtidos de forma lícita, com o consentimento que o seu mercado exige, e usados dentro das regras de crédito e de proteção de dados. O credor ainda precisa conseguir explicar ao cliente uma recusa.")]
    P["MORE"] = [("como-escolher-software-de-credit-scoring.html", "Software de credit scoring: como escolher"), ("blog-06-pt.html", "Dados alternativos para credit scoring na América Latina")] + P["MORE"]


def ol(items):
    return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


_altdata_expand()
