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
              ("how-to-choose-credit-scoring-software.html", "How to choose credit scoring software"), ("automl-platform.html", "AutoML platform for banking, insurance and telco"), ("glossary.html", "Full glossary")]),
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
              ("como-elegir-software-scoring-crediticio.html", "Cómo elegir software de scoring crediticio"), ("plataforma-automl.html", "Plataforma de AutoML para banca, seguros y telco"), ("glosario.html", "Glosario completo")]),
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
              ("como-escolher-software-de-credit-scoring.html", "Como escolher software de credit scoring"), ("plataforma-de-automl.html", "Plataforma de AutoML para bancos, seguros e telecom"), ("glossario.html", "Glossário completo")]),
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
        MORE=[("population-stability-index.html", "Population Stability Index (PSI)"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"),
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
        MORE=[("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"),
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
        MORE=[("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"),
              ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"), ("software-de-decisao-de-credito.html", "Software de decisão de crédito"), ("glossario.html", "Glossário completo")]),
}

TERMS = [PSI, WOE, VINTAGE, CHAMP]
