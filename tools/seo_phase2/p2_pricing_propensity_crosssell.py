"""SEO phase 2 (2026-12-14): insurance pricing (predictive analytics), purchase propensity model
and cross-selling. Extends the existing dicts in place; worked examples and Thorcast sections are kept."""

MOD = "2026-12-14"

GINI = {"en": "gini-coefficient-credit-scoring.html", "es": "coeficiente-gini-scoring-crediticio.html",
        "pt": "coeficiente-gini-credit-scoring.html"}
LIFT = {"en": "lift-chart.html", "es": "curva-lift-modelo-predictivo.html", "pt": "curva-lift-modelo-preditivo.html"}
CLTV = {"en": "customer-lifetime-value-cltv.html", "es": "valor-de-vida-del-cliente-cltv.html",
        "pt": "valor-do-tempo-de-vida-do-cliente-cltv.html"}
PROP = {"en": "propensity-model.html", "es": "modelo-de-propension.html", "pt": "modelo-de-propensao.html"}
CROSS = {"en": "cross-sell-model.html", "es": "modelo-de-venta-cruzada.html", "pt": "modelo-de-venda-cruzada.html"}
FAQG = {"en": "faq.html#gini-uplift", "es": "preguntas-frecuentes.html#gini-uplift", "pt": "perguntas-frequentes.html#gini-uplift"}


def _add_li(html, li):
    i = html.rfind("</ul>")
    return html[:i] + f"<li>{li}</li>" + html[i:]


def _more(old, extra):
    seen = {f for f, _ in old}
    return list(old) + [x for x in extra if x[0] not in seen]


# ----------------------------------------------------------------------------------------------
# 1. PRICING
# ----------------------------------------------------------------------------------------------
def _pricing(GLC, TOPICS):
    T, F = GLC.table, GLC.FORMULA.format
    P = {
        "en": dict(
            TITLE="Predictive Analytics for Insurance Pricing: Claims Cost",
            H1="Predictive analytics for insurance pricing: predict the claims cost of each policy",
            DESC="Predictive analytics for insurance pricing: frequency × severity, pure premium and technical price with a worked "
                 "example, GLM vs gradient boosting, rating factors and data sources, and how to validate the model.",
            META="Thorcast.AI · Updated December 14, 2026 · 9 min read",
            DEF="<strong>Predictive analytics for insurance pricing</strong> uses historical policy and claims data to predict the "
                "expected annual claims cost of each policy or quote, known as the <strong>pure premium</strong> or <strong>loss "
                "cost</strong>. The insurer then adds expenses, commissions and margin to reach the technical price. The more accurately "
                "the pure premium separates good risks from bad ones, the less one group subsidizes the other.",
            INTRO="<p>Predictive analytics in insurance pricing answers one question for every policy: how much will it cost in claims? ",
            HOW=("How predictive analytics improves insurance pricing",
                 "<p>Traditional tariffs split the portfolio into a few cells (age band, vehicle group, region) and charge the average of "
                 "each cell. Predictive models keep the same actuarial logic but estimate the expected cost policy by policy:</p><ul>"
                 "<li><strong>Finer segmentation:</strong> the model combines dozens of rating factors at once instead of a handful of "
                 "one-way tables.</li><li><strong>Interactions:</strong> a young driver in a powerful car in a dense city is riskier than "
                 "the three effects added separately; tree-based models find these combinations in the data.</li><li><strong>New data "
                 "sources:</strong> telematics, location and external data add signal that a classic tariff cannot use.</li>"
                 "<li><strong>Less adverse selection:</strong> when the price follows the risk, good risks are not overcharged and stay, "
                 "and bad risks pay what they cost.</li><li><strong>Faster updates:</strong> retraining with the latest claims keeps the "
                 "tariff in line with inflation and changes in the portfolio.</li></ul>"),
            FREQ_ADD=lambda: (
                F("Frequency = claims ÷ exposure<br>Severity = claims cost ÷ claims<br>Pure premium = frequency × severity<br>"
                  "Technical premium = pure premium ÷ (1 − loadings)")
                + "<p><strong>Worked example (illustrative figures)</strong>, auto portfolio with total loadings of 30%:</p>"
                + T(["Segment", "Exposure (policy-years)", "Claims", "Frequency", "Severity (US$)", "Pure premium (US$)", "Technical premium (US$)"],
                    [["A: low risk", "10,000", "500", "0.050", "4,000", "200", "286"],
                     ["B: medium risk", "6,000", "480", "0.080", "5,000", "400", "571"],
                     ["C: high risk", "2,000", "240", "0.120", "6,500", "780", "1,114"],
                     ["<strong>Portfolio</strong>", "18,000", "1,220", "0.068", "4,885", "331", "473"]])
                + "<p>A single flat price of US$ 473 would overcharge segment A by about US$ 187 and undercharge segment C by about "
                  "US$ 641. Segment A customers can find a cheaper quote elsewhere and leave, while segment C stays: that is the "
                  "adverse selection a predictive pricing model avoids.</p>"),
            GLM=("GLM vs gradient boosting for insurance pricing",
                 "<p>Most pricing teams use one of two model families, often together:</p>"
                 + T(["", "GLM (Poisson / gamma / Tweedie, log link)", "Gradient boosting (LightGBM, XGBoost)"],
                     [["Interpretability", "Very high: one multiplicative relativity per factor level", "Lower by default; explained with SHAP values and partial dependence"],
                      ["Interactions", "Only those the analyst adds by hand", "Found automatically in the data"],
                      ["Non-linear effects", "Need bands or splines", "Handled natively"],
                      ["Regulatory filing", "Standard in many markets; easy to file as rating tables", "Accepted in some markets and lines; usually needs more documentation"],
                      ["Typical use", "Filed tariff, rate tables", "Risk discovery, underwriting scores, guiding GLM interactions, unregulated lines"]])
                 + "<p>A common approach is to train gradient boosting to find the strongest effects and interactions, then carry them into "
                   "the GLM that is filed, or to use the boosted model directly where regulation allows and document it with "
                   "explanations.</p>"),
            FACT=("Rating factors and data sources",
                  T(["Source", "Examples", "What it adds"],
                    [["Policy and insured", "Age, tenure, coverage, deductible, payment method, channel", "The base rating factors"],
                     ["Risk object", "Vehicle make, model and age; property type and construction; health plan", "Exposure to loss of what is insured"],
                     ["Claims history", "Past claims count and cost, time since the last claim", "One of the strongest predictors of future frequency"],
                     ["Telematics", "Kilometers driven, night driving, harsh braking, speeding", "Actual behavior instead of proxies"],
                     ["Geographic and location data", "Address, crime and theft rates, flood and weather exposure, distance to services", "Risk of the place where the object is used or located"],
                     ["External and alternative data", "Data enrichment from an email, phone or address", "Context for new customers with little history"]])
                  + "<p>Each market limits which factors may be used in a filed tariff (for example gender or some protected characteristics), "
                    "so the list of allowed variables is a compliance decision, not only a statistical one.</p>"),
            VAL_H="How to validate an insurance pricing model",
            VAL=lambda: (
                "<p>Three checks are standard, always on data the model has not seen and weighted by exposure. The table shows an "
                "illustrative result by decile of predicted pure premium, with equal exposure in each decile:</p>"
                + T(["Decile", "Predicted pure premium (US$)", "Actual pure premium (US$)", "Actual ÷ expected", "Lift vs average"],
                    [[str(i + 1), p, a, ae, l] for i, (p, a, ae, l) in enumerate(zip(
                        ["120", "170", "210", "250", "290", "330", "380", "440", "540", "760"],
                        ["126", "165", "214", "244", "297", "323", "391", "431", "552", "747"],
                        ["1.05", "0.97", "1.02", "0.98", "1.02", "0.98", "1.03", "0.98", "1.02", "0.98"],
                        ["0.36", "0.47", "0.61", "0.70", "0.85", "0.93", "1.12", "1.23", "1.58", "2.14"]))])
                + "<ul><li><strong>Lift by decile:</strong> the actual cost should rise steadily from the first to the last decile. Here the "
                  "most expensive decile costs 2.14 times the average (US$ 349) and about 5.9 times the cheapest one. See the "
                  f'<a href="{LIFT["en"]}">lift chart</a>.</li>'
                  "<li><strong>Gini of the pure premium:</strong> sort policies from lowest to highest predicted cost and plot cumulative "
                  "exposure against cumulative actual losses (the ordered Lorenz curve). The Gini is twice the area between that curve and "
                  "the diagonal; 0 means no separation. With the ten deciles above it is about 0.28. Compare it with the Gini of the "
                  f'current tariff on the same data. See the <a href="{GINI["en"]}">Gini coefficient</a>.</li>'
                  "<li><strong>Actual versus expected (A/E):</strong> the ratio should stay close to 1 in every decile and also by rating "
                  "factor (region, vehicle group, channel). A ratio far from 1 in a segment means it is under- or overpriced.</li></ul>"),
            TH_ADD=f'Across 68 models in 12 countries, alternative data raised the Gini by a median of 35% (<a href="{FAQG["en"]}">see the figure</a>); the Data Enrichment Network condenses more than 3,000 data points into 261 signals, including Geo Intelligence for location risk.',
            FAQ=[("What is predictive analytics in insurance pricing?",
                  "It is the use of statistical and machine learning models on historical policy and claims data to predict the expected "
                  "claims cost of each policy, so the price follows the risk."),
                 ("Is a GLM or gradient boosting better for insurance pricing?",
                  "Gradient boosting usually separates risk better because it finds interactions; a GLM is easier to explain and to file. "
                  "Many insurers use boosting to discover effects and a GLM for the filed tariff.")],
            MORE=[(LIFT["en"], "Lift chart"), (GINI["en"], "Gini coefficient")],
        ),
        "es": dict(
            TITLE="Analítica predictiva para pricing de seguros: prima pura",
            H1="Analítica predictiva para pricing de seguros: predecir el costo de siniestros de cada póliza",
            DESC="Analítica predictiva para pricing de seguros: frecuencia × severidad, prima pura y prima técnica con un ejemplo "
                 "resuelto, GLM vs gradient boosting, factores de tarificación y fuentes de datos, y cómo validar el modelo.",
            META="Thorcast.AI · Actualizado el 14 de diciembre de 2026 · 9 min de lectura",
            DEF="La <strong>analítica predictiva para pricing de seguros</strong> usa la historia de pólizas y siniestros para predecir el "
                "costo anual esperado de siniestros de cada póliza o cotización, la <strong>prima pura</strong> o <strong>loss "
                "cost</strong>. La aseguradora luego suma gastos, comisiones y margen para llegar a la prima técnica. Mientras mejor separe "
                "la prima pura los buenos riesgos de los malos, menos subsidia un grupo al otro.",
            INTRO="<p>La analítica predictiva en el pricing de seguros responde una pregunta para cada póliza: ¿cuánto costará en siniestros? ",
            HOW=("Cómo mejora la analítica predictiva el pricing de seguros",
                 "<p>Una tarifa tradicional divide la cartera en pocas celdas (tramo de edad, grupo de vehículo, región) y cobra el promedio "
                 "de cada celda. Los modelos predictivos mantienen la lógica actuarial, pero estiman el costo esperado póliza por póliza:</p><ul>"
                 "<li><strong>Segmentación más fina:</strong> el modelo combina decenas de factores a la vez, no solo unas pocas tablas de "
                 "una vía.</li><li><strong>Interacciones:</strong> un conductor joven con un auto potente en una ciudad densa es más riesgoso "
                 "que la suma de los tres efectos por separado; los modelos de árboles encuentran esas combinaciones.</li><li><strong>Nuevas "
                 "fuentes de datos:</strong> telemetría, ubicación y datos externos suman señal que una tarifa clásica no aprovecha.</li>"
                 "<li><strong>Menos selección adversa:</strong> cuando el precio sigue al riesgo, los buenos riesgos no pagan de más y se "
                 "quedan, y los malos pagan lo que cuestan.</li><li><strong>Actualización más rápida:</strong> reentrenar con los siniestros "
                 "más recientes mantiene la tarifa al día con la inflación y los cambios de la cartera.</li></ul>"),
            FREQ_ADD=lambda: (
                F("Frecuencia = siniestros ÷ exposición<br>Severidad = costo de siniestros ÷ siniestros<br>Prima pura = frecuencia × severidad<br>"
                  "Prima técnica = prima pura ÷ (1 − recargos)")
                + "<p><strong>Ejemplo resuelto (cifras ilustrativas)</strong>, cartera de autos con recargos totales de 30%:</p>"
                + T(["Segmento", "Exposición (años-póliza)", "Siniestros", "Frecuencia", "Severidad (US$)", "Prima pura (US$)", "Prima técnica (US$)"],
                    [["A: riesgo bajo", "10.000", "500", "0,050", "4.000", "200", "286"],
                     ["B: riesgo medio", "6.000", "480", "0,080", "5.000", "400", "571"],
                     ["C: riesgo alto", "2.000", "240", "0,120", "6.500", "780", "1.114"],
                     ["<strong>Cartera</strong>", "18.000", "1.220", "0,068", "4.885", "331", "473"]])
                + "<p>Un precio único de US$ 473 cobraría de más al segmento A unos US$ 187 y de menos al segmento C unos US$ 641. Los "
                  "clientes del segmento A encuentran una cotización más barata y se van, mientras el segmento C se queda: esa es la "
                  "selección adversa que evita un modelo de pricing predictivo.</p>"),
            GLM=("GLM vs gradient boosting para pricing de seguros",
                 "<p>La mayoría de los equipos de pricing usa una de dos familias de modelos, a menudo juntas:</p>"
                 + T(["", "GLM (Poisson / gamma / Tweedie, enlace log)", "Gradient boosting (LightGBM, XGBoost)"],
                     [["Interpretabilidad", "Muy alta: un relativo multiplicativo por nivel de cada factor", "Menor por defecto; se explica con valores SHAP y dependencia parcial"],
                      ["Interacciones", "Solo las que el analista agrega a mano", "Las encuentra solo en los datos"],
                      ["Efectos no lineales", "Requieren tramos o splines", "Los maneja directamente"],
                      ["Presentación al regulador", "Estándar en muchos mercados; fácil de presentar como tablas de tarifa", "Aceptado en algunos mercados y ramos; suele requerir más documentación"],
                      ["Uso típico", "Tarifa registrada, tablas de tarifa", "Descubrir riesgos, scores de suscripción, guiar interacciones del GLM, ramos no regulados"]])
                 + "<p>Un enfoque común es entrenar gradient boosting para encontrar los efectos e interacciones más fuertes y llevarlos al GLM "
                   "que se presenta, o usar el modelo de boosting directamente donde la regulación lo permite, documentado con "
                   "explicaciones.</p>"),
            FACT=("Factores de tarificación y fuentes de datos",
                  T(["Fuente", "Ejemplos", "Qué aporta"],
                    [["Póliza y asegurado", "Edad, antigüedad, cobertura, deducible, medio de pago, canal", "Los factores de tarifa base"],
                     ["Objeto asegurado", "Marca, modelo y año del vehículo; tipo y construcción del inmueble; plan de salud", "La exposición a pérdida de lo asegurado"],
                     ["Historia de siniestros", "Número y costo de siniestros pasados, tiempo desde el último", "Uno de los predictores más fuertes de la frecuencia futura"],
                     ["Telemetría", "Kilómetros recorridos, conducción nocturna, frenadas bruscas, excesos de velocidad", "Comportamiento real en vez de aproximaciones"],
                     ["Datos geográficos y de ubicación", "Dirección, tasas de robo y delitos, exposición a inundaciones y clima, distancia a servicios", "El riesgo del lugar donde se usa o está el bien"],
                     ["Datos externos y alternativos", "Enriquecimiento a partir de un e-mail, teléfono o dirección", "Contexto para clientes nuevos con poca historia"]])
                  + "<p>Cada mercado limita qué factores se pueden usar en una tarifa registrada (por ejemplo, el género u otras características "
                    "protegidas), así que la lista de variables permitidas es una decisión de cumplimiento, no solo estadística.</p>"),
            VAL_H="Cómo validar un modelo de pricing de seguros",
            VAL=lambda: (
                "<p>Hay tres revisiones estándar, siempre sobre datos que el modelo no vio y ponderadas por exposición. La tabla muestra un "
                "resultado ilustrativo por decil de prima pura predicha, con la misma exposición en cada decil:</p>"
                + T(["Decil", "Prima pura predicha (US$)", "Prima pura real (US$)", "Real ÷ esperado", "Lift vs promedio"],
                    [[str(i + 1), p, a, ae, l] for i, (p, a, ae, l) in enumerate(zip(
                        ["120", "170", "210", "250", "290", "330", "380", "440", "540", "760"],
                        ["126", "165", "214", "244", "297", "323", "391", "431", "552", "747"],
                        ["1,05", "0,97", "1,02", "0,98", "1,02", "0,98", "1,03", "0,98", "1,02", "0,98"],
                        ["0,36", "0,47", "0,61", "0,70", "0,85", "0,93", "1,12", "1,23", "1,58", "2,14"]))])
                + "<ul><li><strong>Lift por decil:</strong> el costo real debe subir de forma pareja del primer al último decil. Aquí el decil "
                  "más caro cuesta 2,14 veces el promedio (US$ 349) y unas 5,9 veces el más barato. Mira la "
                  f'<a href="{LIFT["es"]}">curva lift</a>.</li>'
                  "<li><strong>Gini de la prima pura:</strong> ordena las pólizas de menor a mayor costo predicho y grafica la exposición "
                  "acumulada contra las pérdidas reales acumuladas (la curva de Lorenz ordenada). El Gini es dos veces el área entre esa curva "
                  "y la diagonal; 0 significa que no separa. Con los diez deciles de arriba es cerca de 0,28. Compáralo con el Gini de la "
                  f'tarifa actual sobre los mismos datos. Mira el <a href="{GINI["es"]}">coeficiente de Gini</a>.</li>'
                  "<li><strong>Real versus esperado (A/E):</strong> la razón debe quedar cerca de 1 en cada decil y también por factor "
                  "(región, grupo de vehículo, canal). Una razón lejos de 1 en un segmento indica que está mal tarificado.</li></ul>"),
            TH_ADD=f'En 68 modelos de 12 países, los datos alternativos subieron el Gini en una mediana de 35% (<a href="{FAQG["es"]}">ver la cifra</a>); la Data Enrichment Network condensa más de 3.000 datos en 261 señales, incluida Geo Intelligence para el riesgo de ubicación.',
            FAQ=[("¿Qué es la analítica predictiva en el pricing de seguros?",
                  "Es el uso de modelos estadísticos y de machine learning sobre la historia de pólizas y siniestros para predecir el costo "
                  "esperado de siniestros de cada póliza, de modo que el precio siga al riesgo."),
                 ("¿Es mejor un GLM o gradient boosting para pricing de seguros?",
                  "Gradient boosting suele separar mejor el riesgo porque encuentra interacciones; un GLM es más fácil de explicar y de "
                  "presentar al regulador. Muchas aseguradoras usan boosting para descubrir efectos y un GLM para la tarifa registrada.")],
            MORE=[(LIFT["es"], "Curva lift"), (GINI["es"], "Coeficiente de Gini")],
        ),
        "pt": dict(
            TITLE="Análise preditiva para precificação de seguros: prêmio puro",
            H1="Análise preditiva para precificação de seguros: prever o custo de sinistros de cada apólice",
            DESC="Análise preditiva para precificação de seguros: frequência × severidade, prêmio puro e prêmio técnico com exemplo "
                 "resolvido, GLM vs gradient boosting, fatores de tarifação e fontes de dados, e como validar o modelo.",
            META="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · 9 min de leitura",
            DEF="A <strong>análise preditiva para precificação de seguros</strong> usa o histórico de apólices e sinistros para prever o "
                "custo anual esperado de sinistros de cada apólice ou cotação, o <strong>prêmio puro</strong> ou <strong>loss "
                "cost</strong>. A seguradora então soma despesas, comissões e margem para chegar ao prêmio técnico. Quanto melhor o prêmio "
                "puro separar os bons riscos dos ruins, menos um grupo subsidia o outro.",
            INTRO="<p>A análise preditiva na precificação de seguros responde a uma pergunta para cada apólice: quanto ela vai custar em sinistros? ",
            HOW=("Como a análise preditiva melhora a precificação de seguros",
                 "<p>Uma tarifa tradicional divide a carteira em poucas células (faixa etária, grupo de veículo, região) e cobra a média de "
                 "cada célula. Os modelos preditivos mantêm a lógica atuarial, mas estimam o custo esperado apólice por apólice:</p><ul>"
                 "<li><strong>Segmentação mais fina:</strong> o modelo combina dezenas de fatores ao mesmo tempo, não só algumas tabelas de "
                 "uma via.</li><li><strong>Interações:</strong> um motorista jovem com um carro potente em uma cidade densa é mais arriscado "
                 "que a soma dos três efeitos separados; os modelos de árvores encontram essas combinações.</li><li><strong>Novas fontes de "
                 "dados:</strong> telemetria, localização e dados externos somam sinal que uma tarifa clássica não aproveita.</li>"
                 "<li><strong>Menos seleção adversa:</strong> quando o preço acompanha o risco, os bons riscos não pagam a mais e ficam, e os "
                 "ruins pagam o que custam.</li><li><strong>Atualização mais rápida:</strong> retreinar com os sinistros mais recentes mantém "
                 "a tarifa em dia com a inflação e as mudanças da carteira.</li></ul>"),
            FREQ_ADD=lambda: (
                F("Frequência = sinistros ÷ exposição<br>Severidade = custo de sinistros ÷ sinistros<br>Prêmio puro = frequência × severidade<br>"
                  "Prêmio técnico = prêmio puro ÷ (1 − carregamentos)")
                + "<p><strong>Exemplo resolvido (números ilustrativos)</strong>, carteira de auto com carregamentos totais de 30%:</p>"
                + T(["Segmento", "Exposição (anos-apólice)", "Sinistros", "Frequência", "Severidade (US$)", "Prêmio puro (US$)", "Prêmio técnico (US$)"],
                    [["A: risco baixo", "10.000", "500", "0,050", "4.000", "200", "286"],
                     ["B: risco médio", "6.000", "480", "0,080", "5.000", "400", "571"],
                     ["C: risco alto", "2.000", "240", "0,120", "6.500", "780", "1.114"],
                     ["<strong>Carteira</strong>", "18.000", "1.220", "0,068", "4.885", "331", "473"]])
                + "<p>Um preço único de US$ 473 cobraria a mais do segmento A cerca de US$ 187 e a menos do segmento C cerca de US$ 641. Os "
                  "clientes do segmento A encontram uma cotação mais barata e saem, enquanto o segmento C fica: essa é a seleção adversa "
                  "que um modelo de precificação preditivo evita.</p>"),
            GLM=("GLM vs gradient boosting na precificação de seguros",
                 "<p>A maioria das equipes de precificação usa uma de duas famílias de modelos, muitas vezes juntas:</p>"
                 + T(["", "GLM (Poisson / gama / Tweedie, ligação log)", "Gradient boosting (LightGBM, XGBoost)"],
                     [["Interpretabilidade", "Muito alta: um relativo multiplicativo por nível de cada fator", "Menor por padrão; explicado com valores SHAP e dependência parcial"],
                      ["Interações", "Só as que o analista adiciona à mão", "Encontradas automaticamente nos dados"],
                      ["Efeitos não lineares", "Exigem faixas ou splines", "Tratados diretamente"],
                      ["Registro no regulador", "Padrão em muitos mercados; fácil de registrar como tabelas de tarifa", "Aceito em alguns mercados e ramos; costuma exigir mais documentação"],
                      ["Uso típico", "Tarifa registrada, tabelas de tarifa", "Descoberta de riscos, scores de subscrição, guiar interações do GLM, ramos não regulados"]])
                 + "<p>Uma abordagem comum é treinar gradient boosting para encontrar os efeitos e interações mais fortes e levá-los ao GLM "
                   "registrado, ou usar o modelo de boosting diretamente onde a regulação permite, documentado com explicações.</p>"),
            FACT=("Fatores de tarifação e fontes de dados",
                  T(["Fonte", "Exemplos", "O que acrescenta"],
                    [["Apólice e segurado", "Idade, tempo de casa, cobertura, franquia, forma de pagamento, canal", "Os fatores de tarifa básicos"],
                     ["Objeto segurado", "Marca, modelo e ano do veículo; tipo e construção do imóvel; plano de saúde", "A exposição a perda do que está segurado"],
                     ["Histórico de sinistros", "Número e custo de sinistros passados, tempo desde o último", "Um dos preditores mais fortes da frequência futura"],
                     ["Telemetria", "Quilômetros rodados, direção noturna, frenagens bruscas, excesso de velocidade", "Comportamento real em vez de aproximações"],
                     ["Dados geográficos e de localização", "Endereço, taxas de roubo e furto, exposição a enchentes e clima, distância a serviços", "O risco do lugar onde o bem é usado ou está"],
                     ["Dados externos e alternativos", "Enriquecimento a partir de um e-mail, telefone ou endereço", "Contexto para clientes novos com pouco histórico"]])
                  + "<p>Cada mercado limita quais fatores podem ser usados em uma tarifa registrada (por exemplo, gênero ou outras "
                    "características protegidas), então a lista de variáveis permitidas é uma decisão de compliance, não só estatística.</p>"),
            VAL_H="Como validar um modelo de precificação de seguros",
            VAL=lambda: (
                "<p>Há três verificações padrão, sempre em dados que o modelo não viu e ponderadas pela exposição. A tabela mostra um "
                "resultado ilustrativo por decil de prêmio puro previsto, com a mesma exposição em cada decil:</p>"
                + T(["Decil", "Prêmio puro previsto (US$)", "Prêmio puro real (US$)", "Real ÷ esperado", "Lift vs média"],
                    [[str(i + 1), p, a, ae, l] for i, (p, a, ae, l) in enumerate(zip(
                        ["120", "170", "210", "250", "290", "330", "380", "440", "540", "760"],
                        ["126", "165", "214", "244", "297", "323", "391", "431", "552", "747"],
                        ["1,05", "0,97", "1,02", "0,98", "1,02", "0,98", "1,03", "0,98", "1,02", "0,98"],
                        ["0,36", "0,47", "0,61", "0,70", "0,85", "0,93", "1,12", "1,23", "1,58", "2,14"]))])
                + "<ul><li><strong>Lift por decil:</strong> o custo real deve subir de forma regular do primeiro ao último decil. Aqui o decil "
                  "mais caro custa 2,14 vezes a média (US$ 349) e cerca de 5,9 vezes o mais barato. Veja a "
                  f'<a href="{LIFT["pt"]}">curva lift</a>.</li>'
                  "<li><strong>Gini do prêmio puro:</strong> ordene as apólices do menor ao maior custo previsto e plote a exposição "
                  "acumulada contra as perdas reais acumuladas (a curva de Lorenz ordenada). O Gini é duas vezes a área entre essa curva e "
                  "a diagonal; 0 significa que não separa. Com os dez decis acima ele fica perto de 0,28. Compare com o Gini da tarifa "
                  f'atual nos mesmos dados. Veja o <a href="{GINI["pt"]}">coeficiente de Gini</a>.</li>'
                  "<li><strong>Real versus esperado (A/E):</strong> a razão deve ficar perto de 1 em cada decil e também por fator (região, "
                  "grupo de veículo, canal). Uma razão longe de 1 em um segmento indica que ele está mal precificado.</li></ul>"),
            TH_ADD=f'Em 68 modelos de 12 países, os dados alternativos elevaram o Gini em uma mediana de 35% (<a href="{FAQG["pt"]}">ver o número</a>); a Data Enrichment Network condensa mais de 3.000 dados em 261 sinais, incluindo Geo Intelligence para o risco de localização.',
            FAQ=[("O que é análise preditiva na precificação de seguros?",
                  "É o uso de modelos estatísticos e de machine learning sobre o histórico de apólices e sinistros para prever o custo "
                  "esperado de sinistros de cada apólice, para que o preço acompanhe o risco."),
                 ("GLM ou gradient boosting: qual é melhor para precificação de seguros?",
                  "O gradient boosting costuma separar melhor o risco porque encontra interações; o GLM é mais fácil de explicar e de "
                  "registrar no regulador. Muitas seguradoras usam boosting para descobrir efeitos e um GLM para a tarifa registrada.")],
            MORE=[(LIFT["pt"], "Curva lift"), (GINI["pt"], "Coeficiente de Gini")],
        ),
    }
    for lang, c in P.items():
        d = TOPICS[lang].PRICING
        s = list(d["SECTIONS"])  # [intro, freq, ex1, ex2, technical, check, thorcast]
        intro = c["INTRO"] + s[0][1][3:]
        new = [(None, intro), c["HOW"], (s[1][0], s[1][1] + c["FREQ_ADD"]()), s[2], s[3], s[4], c["GLM"], c["FACT"],
               (c["VAL_H"], c["VAL"]() + s[5][1]), (s[6][0], _add_li(s[6][1], c["TH_ADD"]))]
        d.update(TITLE=c["TITLE"], H1=c["H1"], DESC=c["DESC"], META=c["META"], DEF=c["DEF"], MODIFIED=MOD, SECTIONS=new,
                 FAQ=c["FAQ"][:1] + list(d["FAQ"]) + c["FAQ"][1:], MORE=_more(d["MORE"], c["MORE"]))


# ----------------------------------------------------------------------------------------------
# 2. PROPENSITY (glossary)
# ----------------------------------------------------------------------------------------------
_DEC_BUY = [600, 290, 160, 110, 90, 75, 60, 50, 40, 25]


def _dec_rows(lang):
    dec = "." if lang == "en" else ","
    rows, cum = [], 0
    for i, b in enumerate(_DEC_BUY):
        cum += b
        rate = b / 5000
        val = rate * 150 - 2
        f = lambda x, n: f"{x:.{n}f}".replace(".", dec)
        rows.append([str(i + 1), "5,000" if lang == "en" else "5.000", str(b), f(rate * 100, 1) + "%", f(rate / 0.03, 2),
                     f(cum / 1500 * 100, 1) + "%", ("+" if val > 0 else "−") + f(abs(val), 2)])
    return rows


def _propensity(GLC, TOPICS):
    T, F, ol = GLC.table, GLC.FORMULA.format, GLC.ol
    P = {
        "en": dict(
            TITLE="Propensity Model: How to Build a Purchase Propensity Model",
            H1="Propensity model: how to build a purchase propensity model",
            DESC="What a propensity model is and how to build a purchase propensity model step by step: target, observation and "
                 "performance windows, variables, time-based validation, lift by decile, AUC and campaign size.",
            SHORT="A propensity model, such as a purchase propensity model, estimates how likely each customer is to take a specific "
                  "action in a set period: buying a product, responding to an offer, accepting a payment arrangement or paying a debt. It "
                  "ranks customers so that limited contacts and budget go where the action is most likely.",
            HOW_H="How to build a purchase propensity model, step by step",
            STEPS=[
                "<strong>Define the target.</strong> Write down exactly what counts as a purchase: which product, which channel, and "
                "whether a purchase that is cancelled within 30 days counts. The target is 1 if the customer bought in the performance "
                "window and 0 otherwise.",
                "<strong>Choose the observation and performance windows.</strong> Pick a snapshot date. Variables are built only from the "
                "observation window before it (for example the last 12 months); the target is measured in the performance window after it "
                "(for example the next 60 or 90 days). Using anything from after the snapshot is leakage and makes the model look better "
                "than it is.",
                "<strong>Build the variables.</strong> Recency, frequency and value of past purchases; products already held; tenure; "
                "channel usage and digital activity; responses to past campaigns; balances and payment behavior; demographics allowed by "
                "your policy; and external data when internal history is thin.",
                "<strong>Stack several snapshots.</strong> Repeat the snapshot each month to get more positives and to capture seasonality. "
                "A customer can appear in several snapshots, each with the data known at that date.",
                "<strong>Validate on time, not only at random.</strong> Train on the earlier snapshots (for example January to June) and "
                "test on later ones (July to September). This out-of-time test is the closest thing to how the model will be used.",
                "<strong>Read the lift by decile and the AUC</strong> (see below), and compare them with the list you use today.",
                "<strong>Turn scores into a campaign:</strong> decide how many customers to contact with costs, margins and capacity, and "
                "keep a random control group to measure the real effect.",
                "<strong>Monitor and retrain.</strong> Track the response rate by decile in each campaign and retrain when the ranking "
                "weakens or the product or offer changes.",
            ],
            WIN=T(["Window", "Example", "What goes in"],
                  [["Observation window", "Dec 1, 2025 to Nov 30, 2026", "Variables: everything known about the customer up to the snapshot"],
                   ["Snapshot date", "Nov 30, 2026", "The moment the score would have been calculated"],
                   ["Performance window", "Dec 1, 2026 to Feb 28, 2027 (90 days)", "Target: did the customer buy?"]]),
            LIFT_H="Lift by decile (illustrative)",
            LIFT_P="<p>Following the worked example above: 50,000 customers in ten deciles of 5,000 by score, 1,500 buyers (3%), contact "
                   "cost 2 and margin 150 per sale. Illustrative figures.</p>",
            LIFT_HEAD=["Decile", "Customers", "Buyers", "Purchase rate", "Lift", "Cumulative gains", "Value per contact"],
            LIFT_F=F("Lift (decile) = purchase rate in the decile ÷ overall purchase rate<br>Cumulative gains = buyers found so far ÷ all buyers"),
            LIFT_END=f'<p>The first decile buys at 4 times the average rate, and the top three deciles find 70% of all buyers with 30% of the contacts. See the <a href="{LIFT["en"]}">lift chart</a> for how to read the curve.</p>',
            AUC_H="AUC, explained briefly",
            AUC=f'<p>The <strong>AUC</strong> is the probability that a randomly chosen buyer gets a higher score than a randomly chosen non-buyer. 0.5 is a coin toss and 1.0 is a perfect ranking. It is related to the Gini by <strong>Gini = 2 × AUC − 1</strong> (see the <a href="{GINI["en"]}">Gini coefficient</a>). The AUC summarizes the whole ranking, but a campaign only uses the top: two models with the same AUC can differ in the first deciles, so read the lift table too, and compare with your current list on the same customers rather than against a universal threshold.</p>',
            USE_H="How to use the scores: top deciles and campaign size",
            USE=F("Contact if propensity × margin − contact cost > 0<br>Break-even propensity = contact cost ÷ margin = 2 ÷ 150 ≈ 1.33%")
                + "<p>In the table, deciles 1 to 6 are above the break-even rate. Contacting those 30,000 customers reaches 1,325 buyers "
                  "(88.3%) and earns 1,325 × 150 − 30,000 × 2 = <strong>138,750</strong>, against 1,500 × 150 − 50,000 × 2 = 125,000 for "
                  "contacting everyone. If the team can only make 15,000 contacts, take the first three deciles. The break-even rule needs "
                  "calibrated probabilities; if the scores only rank, use the observed rate of each decile instead. For the next step, "
                  f'choosing which product to offer, see the <a href="{CROSS["en"]}">cross-sell model</a>, and to weigh long-term value see '
                  f'<a href="{CLTV["en"]}">customer lifetime value</a>.</p>',
            FAQ=[("What is purchase propensity?",
                  "The probability that a customer buys a given product within a set period, for example the next 90 days, estimated from "
                  "what is known about the customer today."),
                 ("What is a good AUC for a propensity model?",
                  "There is no universal threshold. Judge it against the list you use today on the same customers, and look at the lift in "
                  "the top deciles, which is where the campaign acts."),
                 ("How long should the observation and performance windows be?",
                  "Long enough to capture the purchase cycle: often 6 to 12 months of history and a performance window of 30 to 90 days that "
                  "matches how long an offer stays active.")],
            MORE=[(CROSS["en"], "Cross-sell model")],
        ),
        "es": dict(
            TITLE="Modelo de propensión de compra: cómo construirlo paso a paso",
            H1="Modelo de propensión de compra: cómo construirlo paso a paso",
            DESC="Qué es un modelo de propensión y cómo construir un modelo de propensión de compra paso a paso: variable objetivo, "
                 "ventanas de observación y desempeño, variables, validación en el tiempo, lift por decil, AUC y tamaño de campaña.",
            SHORT="Un modelo de propensión de compra estima qué tan probable es que cada cliente compre un producto en un periodo dado; en "
                  "general, un modelo de propensión estima la probabilidad de cualquier acción específica, como responder a una oferta, "
                  "aceptar un acuerdo de pago o pagar una deuda. Ordena a los clientes para que los contactos y el presupuesto limitados "
                  "vayan donde la acción es más probable.",
            HOW_H="Cómo construir un modelo de propensión de compra, paso a paso",
            STEPS=[
                "<strong>Define la variable objetivo.</strong> Escribe qué cuenta exactamente como compra: qué producto, por qué canal y si "
                "una compra anulada dentro de 30 días cuenta. El objetivo vale 1 si el cliente compró en la ventana de desempeño y 0 si no.",
                "<strong>Elige las ventanas de observación y de desempeño.</strong> Fija una fecha de corte. Las variables se construyen "
                "solo con la ventana de observación anterior (por ejemplo, los últimos 12 meses); el objetivo se mide en la ventana de "
                "desempeño posterior (por ejemplo, los próximos 60 o 90 días). Usar algo posterior a la fecha de corte es fuga de "
                "información y hace que el modelo parezca mejor de lo que es.",
                "<strong>Construye las variables.</strong> Recencia, frecuencia y monto de compras pasadas; productos que ya tiene; "
                "antigüedad; uso de canales y actividad digital; respuesta a campañas anteriores; saldos y comportamiento de pago; datos "
                "demográficos permitidos por tu política; y datos externos cuando la historia interna es escasa.",
                "<strong>Apila varias fechas de corte.</strong> Repite el corte cada mes para tener más casos positivos y capturar la "
                "estacionalidad. Un cliente puede aparecer en varios cortes, cada uno con los datos conocidos a esa fecha.",
                "<strong>Valida en el tiempo, no solo al azar.</strong> Entrena con los cortes más antiguos (por ejemplo, enero a junio) y "
                "prueba con los posteriores (julio a septiembre). Esta prueba fuera de tiempo es lo más parecido a cómo se usará el modelo.",
                "<strong>Lee el lift por decil y el AUC</strong> (ver abajo), y compáralos con la lista que usas hoy.",
                "<strong>Convierte los scores en una campaña:</strong> decide a cuántos clientes contactar con costos, márgenes y capacidad, "
                "y deja un grupo de control al azar para medir el efecto real.",
                "<strong>Monitorea y reentrena.</strong> Sigue la tasa de respuesta por decil en cada campaña y reentrena cuando el orden se "
                "debilite o cambien el producto o la oferta.",
            ],
            WIN=T(["Ventana", "Ejemplo", "Qué contiene"],
                  [["Ventana de observación", "1 dic 2025 al 30 nov 2026", "Variables: todo lo que se sabe del cliente hasta la fecha de corte"],
                   ["Fecha de corte", "30 nov 2026", "El momento en que se habría calculado el score"],
                   ["Ventana de desempeño", "1 dic 2026 al 28 feb 2027 (90 días)", "Objetivo: ¿el cliente compró?"]]),
            LIFT_H="Lift por decil (cifras ilustrativas)",
            LIFT_P="<p>Siguiendo el ejemplo resuelto de arriba: 50.000 clientes en diez deciles de 5.000 según el score, 1.500 compradores "
                   "(3%), costo de contacto 2 y margen de 150 por venta. Cifras ilustrativas.</p>",
            LIFT_HEAD=["Decil", "Clientes", "Compradores", "Tasa de compra", "Lift", "Ganancia acumulada", "Valor por contacto"],
            LIFT_F=F("Lift (decil) = tasa de compra del decil ÷ tasa de compra total<br>Ganancia acumulada = compradores encontrados hasta ahí ÷ total de compradores"),
            LIFT_END=f'<p>El primer decil compra 4 veces la tasa promedio, y los tres primeros deciles encuentran el 70% de los compradores con el 30% de los contactos. Mira la <a href="{LIFT["es"]}">curva lift</a> para leer la curva.</p>',
            AUC_H="El AUC, en breve",
            AUC=f'<p>El <strong>AUC</strong> es la probabilidad de que un comprador elegido al azar tenga un score más alto que un no comprador elegido al azar. 0,5 es lanzar una moneda y 1,0 es un orden perfecto. Se relaciona con el Gini por <strong>Gini = 2 × AUC − 1</strong> (mira el <a href="{GINI["es"]}">coeficiente de Gini</a>). El AUC resume todo el orden, pero una campaña solo usa la parte alta: dos modelos con el mismo AUC pueden diferir en los primeros deciles, así que lee también la tabla de lift y compara con tu lista actual sobre los mismos clientes, no contra un umbral universal.</p>',
            USE_H="Cómo usar los scores: primeros deciles y tamaño de la campaña",
            USE=F("Contactar si propensión × margen − costo de contacto > 0<br>Propensión de equilibrio = costo de contacto ÷ margen = 2 ÷ 150 ≈ 1,33%")
                + "<p>En la tabla, los deciles 1 a 6 están sobre la tasa de equilibrio. Contactar a esos 30.000 clientes alcanza a 1.325 "
                  "compradores (88,3%) y deja 1.325 × 150 − 30.000 × 2 = <strong>138.750</strong>, contra 1.500 × 150 − 50.000 × 2 = "
                  "125.000 si se contacta a todos. Si el equipo solo puede hacer 15.000 contactos, toma los tres primeros deciles. La regla "
                  "de equilibrio necesita probabilidades calibradas; si los scores solo ordenan, usa la tasa observada de cada decil. Para el "
                  f'paso siguiente, elegir qué producto ofrecer, mira el <a href="{CROSS["es"]}">modelo de venta cruzada</a>, y para '
                  f'considerar el valor de largo plazo, el <a href="{CLTV["es"]}">valor de vida del cliente</a>.</p>',
            FAQ=[("¿Qué es la propensión de compra?",
                  "La probabilidad de que un cliente compre un producto dado dentro de un periodo, por ejemplo los próximos 90 días, "
                  "estimada con lo que se sabe del cliente hoy."),
                 ("¿Qué AUC es bueno para un modelo de propensión?",
                  "No hay un umbral universal. Júzgalo contra la lista que usas hoy sobre los mismos clientes, y mira el lift en los primeros "
                  "deciles, que es donde actúa la campaña."),
                 ("¿Qué largo deben tener las ventanas de observación y de desempeño?",
                  "Lo suficiente para capturar el ciclo de compra: a menudo 6 a 12 meses de historia y una ventana de desempeño de 30 a 90 "
                  "días, alineada con cuánto dura vigente la oferta.")],
            MORE=[(CROSS["es"], "Modelo de venta cruzada")],
        ),
        "pt": dict(
            TITLE="Modelo de propensão de compra: como construir passo a passo",
            H1="Modelo de propensão de compra: como construir passo a passo",
            DESC="O que é um modelo de propensão e como construir um modelo de propensão de compra passo a passo: variável-alvo, janelas "
                 "de observação e desempenho, variáveis, validação no tempo, lift por decil, AUC e tamanho da campanha.",
            SHORT="Um modelo de propensão de compra estima a probabilidade de cada cliente comprar um produto em um período definido; de "
                  "forma geral, um modelo de propensão estima a probabilidade de qualquer ação específica, como responder a uma oferta, "
                  "aceitar um acordo de pagamento ou pagar uma dívida. Ordena os clientes para que os contatos e o orçamento limitados vão "
                  "para onde a ação é mais provável.",
            HOW_H="Como construir um modelo de propensão de compra, passo a passo",
            STEPS=[
                "<strong>Defina a variável-alvo.</strong> Escreva exatamente o que conta como compra: qual produto, por qual canal e se uma "
                "compra cancelada em até 30 dias conta. O alvo vale 1 se o cliente comprou na janela de desempenho e 0 se não.",
                "<strong>Escolha as janelas de observação e de desempenho.</strong> Fixe uma data de corte. As variáveis são construídas só "
                "com a janela de observação anterior (por exemplo, os últimos 12 meses); o alvo é medido na janela de desempenho "
                "posterior (por exemplo, os próximos 60 ou 90 dias). Usar qualquer coisa posterior à data de corte é vazamento e faz o "
                "modelo parecer melhor do que é.",
                "<strong>Construa as variáveis.</strong> Recência, frequência e valor das compras passadas; produtos que já possui; tempo "
                "de relacionamento; uso de canais e atividade digital; resposta a campanhas anteriores; saldos e comportamento de "
                "pagamento; dados demográficos permitidos pela sua política; e dados externos quando o histórico interno é escasso.",
                "<strong>Empilhe várias datas de corte.</strong> Repita o corte todo mês para ter mais casos positivos e capturar a "
                "sazonalidade. Um cliente pode aparecer em vários cortes, cada um com os dados conhecidos naquela data.",
                "<strong>Valide no tempo, não só ao acaso.</strong> Treine com os cortes mais antigos (por exemplo, janeiro a junho) e "
                "teste com os posteriores (julho a setembro). Esse teste fora do tempo é o mais parecido com o uso real do modelo.",
                "<strong>Leia o lift por decil e o AUC</strong> (veja abaixo) e compare com a lista que você usa hoje.",
                "<strong>Transforme os scores em uma campanha:</strong> decida quantos clientes contatar com custos, margens e capacidade, e "
                "mantenha um grupo de controle aleatório para medir o efeito real.",
                "<strong>Monitore e retreine.</strong> Acompanhe a taxa de resposta por decil em cada campanha e retreine quando a ordenação "
                "enfraquecer ou o produto ou a oferta mudarem.",
            ],
            WIN=T(["Janela", "Exemplo", "O que entra"],
                  [["Janela de observação", "1º dez 2025 a 30 nov 2026", "Variáveis: tudo o que se sabe do cliente até a data de corte"],
                   ["Data de corte", "30 nov 2026", "O momento em que o score teria sido calculado"],
                   ["Janela de desempenho", "1º dez 2026 a 28 fev 2027 (90 dias)", "Alvo: o cliente comprou?"]]),
            LIFT_H="Lift por decil (números ilustrativos)",
            LIFT_P="<p>Seguindo o exemplo resolvido acima: 50.000 clientes em dez decis de 5.000 pelo score, 1.500 compradores (3%), custo "
                   "de contato 2 e margem de 150 por venda. Números ilustrativos.</p>",
            LIFT_HEAD=["Decil", "Clientes", "Compradores", "Taxa de compra", "Lift", "Ganho acumulado", "Valor por contato"],
            LIFT_F=F("Lift (decil) = taxa de compra do decil ÷ taxa de compra total<br>Ganho acumulado = compradores encontrados até ali ÷ total de compradores"),
            LIFT_END=f'<p>O primeiro decil compra 4 vezes a taxa média, e os três primeiros decis encontram 70% dos compradores com 30% dos contatos. Veja a <a href="{LIFT["pt"]}">curva lift</a> para ler a curva.</p>',
            AUC_H="O AUC, em poucas palavras",
            AUC=f'<p>O <strong>AUC</strong> é a probabilidade de um comprador escolhido ao acaso ter um score maior que um não comprador escolhido ao acaso. 0,5 é cara ou coroa e 1,0 é uma ordenação perfeita. Ele se relaciona com o Gini por <strong>Gini = 2 × AUC − 1</strong> (veja o <a href="{GINI["pt"]}">coeficiente de Gini</a>). O AUC resume toda a ordenação, mas uma campanha só usa o topo: dois modelos com o mesmo AUC podem diferir nos primeiros decis, então leia também a tabela de lift e compare com a sua lista atual nos mesmos clientes, não com um limite universal.</p>',
            USE_H="Como usar os scores: primeiros decis e tamanho da campanha",
            USE=F("Contatar se propensão × margem − custo de contato > 0<br>Propensão de equilíbrio = custo de contato ÷ margem = 2 ÷ 150 ≈ 1,33%")
                + "<p>Na tabela, os decis 1 a 6 estão acima da taxa de equilíbrio. Contatar esses 30.000 clientes alcança 1.325 compradores "
                  "(88,3%) e deixa 1.325 × 150 − 30.000 × 2 = <strong>138.750</strong>, contra 1.500 × 150 − 50.000 × 2 = 125.000 se todos "
                  "forem contatados. Se a equipe só pode fazer 15.000 contatos, fique com os três primeiros decis. A regra de equilíbrio "
                  "precisa de probabilidades calibradas; se os scores só ordenam, use a taxa observada de cada decil. Para o passo "
                  f'seguinte, escolher qual produto oferecer, veja o <a href="{CROSS["pt"]}">modelo de venda cruzada</a>, e para '
                  f'considerar o valor de longo prazo, o <a href="{CLTV["pt"]}">valor do tempo de vida do cliente</a>.</p>',
            FAQ=[("O que é propensão de compra?",
                  "A probabilidade de um cliente comprar um produto dado dentro de um período, por exemplo os próximos 90 dias, estimada com o "
                  "que se sabe do cliente hoje."),
                 ("Qual é um bom AUC para um modelo de propensão?",
                  "Não há um limite universal. Avalie contra a lista que você usa hoje nos mesmos clientes e olhe o lift nos primeiros "
                  "decis, que é onde a campanha atua."),
                 ("Qual deve ser o tamanho das janelas de observação e de desempenho?",
                  "O suficiente para capturar o ciclo de compra: muitas vezes 6 a 12 meses de histórico e uma janela de desempenho de 30 a 90 "
                  "dias, alinhada ao tempo em que a oferta fica ativa.")],
            MORE=[(CROSS["pt"], "Modelo de venda cruzada")],
        ),
    }
    for lang, c in P.items():
        d = GLC.PROPENSITY[lang]
        s = list(d["SECTIONS"])  # [common, worked example, how to build, thorcast]
        how = ol(c["STEPS"]) + c["WIN"]
        lift = c["LIFT_P"] + c["LIFT_F"] + T(c["LIFT_HEAD"], _dec_rows(lang)) + c["LIFT_END"]
        new = [s[0], s[1], (c["HOW_H"], how), (c["LIFT_H"], lift), (c["AUC_H"], c["AUC"]), (c["USE_H"], c["USE"]), s[3]]
        d.update(TITLE=c["TITLE"], H1=c["H1"], DESC=c["DESC"], SHORT=c["SHORT"], SECTIONS=new, MODIFIED=MOD,
                 FAQ=c["FAQ"][:1] + list(d["FAQ"]) + c["FAQ"][1:], MORE=_more(d["MORE"][:2], c["MORE"]) + list(d["MORE"][2:]))


# ----------------------------------------------------------------------------------------------
# 3. CROSSSELL
# ----------------------------------------------------------------------------------------------
def _crosssell(GLC, TOPICS):
    T = GLC.table
    P = {
        "en": dict(
            TITLE="Cross-Sell Model: What Cross-Selling Is, With Examples",
            H1="Cross-sell model: what cross-selling is and who to offer the next product",
            DESC="Cross-selling is offering a current customer a different, complementary product. Retail, banking and insurance "
                 "examples, cross-selling vs upselling, and how a cross-sell model finds who buys because of the offer.",
            META="Thorcast.AI · Updated December 14, 2026 · 8 min read",
            DEF="<strong>Cross-selling is</strong> offering a customer who already buys from you a different product that complements "
                "what they have. A familiar retail example is the phone case and charger offered when you buy a phone. In banking it is "
                "the credit card offered to a checking account holder; in insurance, home insurance offered to an auto policyholder. A "
                "<strong>cross-sell model</strong> ranks current customers by how likely they are to buy that additional product when "
                "they receive an offer, and the best models aim at the sales the offer <em>causes</em>.",
            WHAT=("What cross-selling is, with everyday examples",
                  "<p>Cross-selling is everywhere in retail: the supermarket that puts chips next to the drinks, the online store that "
                  "shows \"frequently bought together\", the fast-food counter that asks if you want fries with the burger. The product is "
                  "different from the one being bought, but it makes sense together with it.</p><p>Financial services do the same with "
                  "more data and higher stakes. Selling to an existing customer usually costs less than winning a new one, and customers "
                  "with more products tend to stay longer, which raises their "
                  f'<a href="{CLTV["en"]}">customer lifetime value</a>. The risk is the opposite: offers that are irrelevant or too '
                  "frequent wear out the relationship. That is why the question is not only <em>what</em> to offer, but <em>who</em> to "
                  "offer it to and <em>when</em>.</p>"),
            VS=("Cross-selling vs upselling",
                T(["", "Cross-selling", "Upselling"],
                  [["What is offered", "A different, complementary product", "A better or bigger version of the same product"],
                   ["Retail example", "A case and charger with a new phone", "The phone with more storage"],
                   ["Banking example", "A credit card for a checking account customer", "A higher credit limit or a premium card"],
                   ["Insurance example", "Home insurance for an auto policyholder", "Comprehensive cover instead of third-party only"],
                   ["Main goal", "More products per customer", "More value per product"],
                   ["Model", "Propensity or uplift for each new product", "Propensity or uplift for the upgrade"]])
                + "<p>Both are often handled together in a <strong>next best offer</strong>: for each customer, the product or upgrade "
                  "with the highest expected value, or no offer at all.</p>"),
            EX=("Cross-selling examples in banking and insurance",
                T(["Customer has", "Offer", "Signal that suggests the timing"],
                  [["Checking account", "Credit card", "Steady income deposits and card-like spending through other channels"],
                   ["Credit card", "Pre-approved personal loan", "High revolving balance or large installment purchases"],
                   ["Mortgage", "Home and credit life insurance", "New loan disbursed, change of address"],
                   ["Payroll account", "Savings or investment product", "Balance that stays high after payday"],
                   ["Auto insurance", "Home insurance", "Long tenure, claims-free, owns a home"],
                   ["Life insurance", "Health insurance", "Family changes, new dependants"],
                   ["Bank customer (bancassurance)", "Life, home or travel insurance", "Loan origination, travel spending on the card"]])
                + "<p>Each row is a separate prediction: the probability that this customer buys this product within a set period if "
                  f'they receive the offer. The <a href="{PROP["en"]}">purchase propensity model</a> explains how to build one.</p>'),
            BUILD=("How to build a cross-sell model",
                   GLC.ol(["<strong>Pick the product and the population:</strong> customers who do not have the product yet and are eligible for it.",
                           "<strong>Define the target:</strong> bought the product within, for example, 90 days of the offer or of the snapshot date.",
                           "<strong>Use only what was known before the offer:</strong> products held, balances, transactions, tenure, channel activity and past responses, plus external data when history is thin.",
                           "<strong>Train and validate on a later period,</strong> and read the lift in the top deciles, not only the AUC.",
                           "<strong>Keep a control group</strong> in every campaign so the next model can learn the incremental effect, not just the response."])
                   + "<p>With several products, one model per product gives a probability for each; multiplying by the margin of each product and choosing the highest expected value per customer is the simplest next best offer.</p>"),
            UP_ADD="<p><strong>Worked example (illustrative figures)</strong>, with a random control group, margin 150 per sale and contact cost 2:</p>"
                   + T(["Score band", "Buys with offer", "Buys without offer (control)", "Incremental", "Incremental value per contact"],
                       [["Top 10%", "10%", "6%", "+4 pts", "0.04 × 150 − 2 = <strong>+4.0</strong>"],
                        ["Next 20%", "5%", "2%", "+3 pts", "0.03 × 150 − 2 = <strong>+2.5</strong>"],
                        ["Rest", "2%", "1.5%", "+0.5 pts", "0.005 × 150 − 2 = <strong>−1.25</strong>"]])
                   + "<p>The top band responds most, but more than half of its buyers would have bought anyway; measuring against "
                     "the control group shows the value the campaign really adds.</p>",
            HOWMANY_ADD=f' Read the ranking with the <a href="{LIFT["en"]}">lift chart</a>.',
            FAQ=[("What is cross-selling?",
                  "Offering a current customer a different product that complements what they already have, such as a credit card to a "
                  "checking account holder or home insurance to an auto policyholder."),
                 ("What are examples of cross-selling in banking?",
                  "A credit card for checking account holders, a pre-approved loan for card customers, home and credit life insurance with a "
                  "mortgage, and investments for payroll customers.")],
            MORE=[(LIFT["en"], "Lift and cumulative gains")],
        ),
        "es": dict(
            TITLE="Modelo de venta cruzada: qué es la venta cruzada y ejemplos",
            H1="Modelo de venta cruzada: qué es la venta cruzada y a quién ofrecer el siguiente producto",
            DESC="La venta cruzada es ofrecer a un cliente actual un producto distinto y complementario. Ejemplos en retail, banca y "
                 "seguros, venta cruzada vs upselling, y cómo un modelo encuentra a quién compra gracias a la oferta.",
            META="Thorcast.AI · Actualizado el 14 de diciembre de 2026 · 8 min de lectura",
            DEF="<strong>La venta cruzada es</strong> ofrecer a un cliente que ya te compra un producto distinto que complementa lo que "
                "tiene. Un ejemplo conocido en retail es la carcasa y el cargador que te ofrecen al comprar un celular. En banca es la "
                "tarjeta de crédito ofrecida a quien tiene cuenta corriente; en seguros, el seguro de hogar ofrecido a quien tiene seguro "
                "automotriz. Un <strong>modelo de venta cruzada</strong> ordena a los clientes actuales según qué tan probable es que "
                "compren ese producto adicional al recibir una oferta, y los mejores modelos apuntan a las ventas que la oferta "
                "<em>causa</em>.",
            WHAT=("Qué es la venta cruzada, con ejemplos cotidianos",
                  "<p>La venta cruzada está en todo el retail: el supermercado que pone las papas fritas junto a las bebidas, la tienda "
                  "online que muestra \"comprados juntos habitualmente\", el local de comida rápida que pregunta si quieres papas con la "
                  "hamburguesa. El producto es distinto del que se compra, pero tiene sentido junto a él.</p><p>Los servicios financieros "
                  "hacen lo mismo con más datos y más en juego. Vender a un cliente actual suele costar menos que conseguir uno nuevo, y "
                  "los clientes con más productos tienden a quedarse más tiempo, lo que sube su "
                  f'<a href="{CLTV["es"]}">valor de vida del cliente</a>. El riesgo es el contrario: ofertas irrelevantes o demasiado '
                  "frecuentes desgastan la relación. Por eso la pregunta no es solo <em>qué</em> ofrecer, sino <em>a quién</em> y "
                  "<em>cuándo</em>.</p>"),
            VS=("Venta cruzada vs upselling",
                T(["", "Venta cruzada", "Upselling"],
                  [["Qué se ofrece", "Un producto distinto y complementario", "Una versión mejor o mayor del mismo producto"],
                   ["Ejemplo en retail", "Carcasa y cargador con un celular nuevo", "El celular con más memoria"],
                   ["Ejemplo en banca", "Tarjeta de crédito para un cliente con cuenta corriente", "Más cupo o una tarjeta de mayor categoría"],
                   ["Ejemplo en seguros", "Seguro de hogar para quien tiene seguro automotriz", "Cobertura total en vez de solo responsabilidad civil"],
                   ["Objetivo principal", "Más productos por cliente", "Más valor por producto"],
                   ["Modelo", "Propensión o uplift para cada producto nuevo", "Propensión o uplift para la mejora"]])
                + "<p>Ambos suelen manejarse juntos en una <strong>siguiente mejor oferta</strong>: para cada cliente, el producto o la "
                  "mejora de mayor valor esperado, o ninguna oferta.</p>"),
            EX=("Ejemplos de venta cruzada en bancos y seguros",
                T(["El cliente tiene", "Oferta", "Señal que sugiere el momento"],
                  [["Cuenta corriente", "Tarjeta de crédito", "Abonos de ingresos estables y gasto con tarjetas de otros bancos"],
                   ["Tarjeta de crédito", "Crédito de consumo preaprobado", "Saldo rotativo alto o compras grandes en cuotas"],
                   ["Crédito hipotecario", "Seguro de hogar y de desgravamen", "Crédito recién desembolsado, cambio de dirección"],
                   ["Cuenta sueldo", "Ahorro o inversión", "Saldo que se mantiene alto después del pago de sueldo"],
                   ["Seguro automotriz", "Seguro de hogar", "Antigüedad larga, sin siniestros, vivienda propia"],
                   ["Seguro de vida", "Seguro de salud", "Cambios familiares, nuevas cargas"],
                   ["Cliente del banco (bancaseguros)", "Seguro de vida, hogar o viaje", "Otorgamiento de un crédito, gastos de viaje con la tarjeta"]])
                + "<p>Cada fila es una predicción distinta: la probabilidad de que este cliente compre este producto en un periodo dado "
                  f'si recibe la oferta. El <a href="{PROP["es"]}">modelo de propensión de compra</a> explica cómo construirla.</p>'),
            BUILD=("Cómo construir un modelo de venta cruzada",
                   GLC.ol(["<strong>Elige el producto y la población:</strong> clientes que aún no tienen el producto y pueden acceder a él.",
                           "<strong>Define el objetivo:</strong> compró el producto dentro de, por ejemplo, 90 días desde la oferta o desde la fecha de corte.",
                           "<strong>Usa solo lo que se sabía antes de la oferta:</strong> productos, saldos, transacciones, antigüedad, uso de canales y respuestas pasadas, más datos externos cuando la historia es escasa.",
                           "<strong>Entrena y valida en un periodo posterior,</strong> y lee el lift en los primeros deciles, no solo el AUC.",
                           "<strong>Deja un grupo de control</strong> en cada campaña para que el siguiente modelo aprenda el efecto incremental y no solo la respuesta."])
                   + "<p>Con varios productos, un modelo por producto entrega una probabilidad para cada uno; multiplicarla por el margen de cada producto y elegir el mayor valor esperado por cliente es la siguiente mejor oferta más simple.</p>"),
            UP_ADD="<p><strong>Ejemplo resuelto (cifras ilustrativas)</strong>, con un grupo de control al azar, margen de 150 por venta y costo de contacto de 2:</p>"
                   + T(["Tramo de score", "Compra con oferta", "Compra sin oferta (control)", "Incremental", "Valor incremental por contacto"],
                       [["10% superior", "10%", "6%", "+4 pts", "0,04 × 150 − 2 = <strong>+4,0</strong>"],
                        ["Siguiente 20%", "5%", "2%", "+3 pts", "0,03 × 150 − 2 = <strong>+2,5</strong>"],
                        ["Resto", "2%", "1,5%", "+0,5 pts", "0,005 × 150 − 2 = <strong>−1,25</strong>"]])
                   + "<p>El tramo superior es el que más responde, pero más de la mitad de sus compradores habría comprado igual; medir "
                     "contra el grupo de control muestra el valor que la campaña realmente agrega.</p>",
            HOWMANY_ADD=f' Lee el orden con la <a href="{LIFT["es"]}">curva lift</a>.',
            FAQ=[("¿Qué es la venta cruzada?",
                  "Ofrecer a un cliente actual un producto distinto que complementa lo que ya tiene, como una tarjeta de crédito a quien "
                  "tiene cuenta corriente o un seguro de hogar a quien tiene seguro automotriz."),
                 ("¿Qué ejemplos de venta cruzada hay en banca?",
                  "Tarjeta de crédito para clientes con cuenta corriente, crédito preaprobado para clientes con tarjeta, seguros de hogar y "
                  "desgravamen con el hipotecario, e inversiones para clientes con cuenta sueldo.")],
            MORE=[(LIFT["es"], "Lift y ganancias acumuladas")],
        ),
        "pt": dict(
            TITLE="Modelo de venda cruzada: o que é venda cruzada e exemplos",
            H1="Modelo de venda cruzada: o que é venda cruzada e a quem oferecer o próximo produto",
            DESC="Venda cruzada é oferecer a um cliente atual um produto diferente e complementar. Exemplos no varejo, em bancos e "
                 "seguros, venda cruzada x upselling, e como um modelo encontra quem compra por causa da oferta.",
            META="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · 8 min de leitura",
            DEF="<strong>Venda cruzada é</strong> oferecer a um cliente que já compra de você um produto diferente, que complementa o que "
                "ele tem. Um exemplo conhecido no varejo é a capinha e o carregador oferecidos na compra de um celular. Em bancos, é o "
                "cartão de crédito oferecido a quem tem conta corrente; em seguros, o seguro residencial oferecido a quem tem seguro auto. "
                "Um <strong>modelo de venda cruzada</strong> ordena os clientes atuais pela probabilidade de comprarem esse produto "
                "adicional ao receber uma oferta, e os melhores modelos miram as vendas que a oferta <em>causa</em>.",
            WHAT=("O que é venda cruzada, com exemplos do dia a dia",
                  "<p>A venda cruzada está em todo o varejo: o supermercado que coloca o salgadinho ao lado das bebidas, a loja online que "
                  "mostra \"compre junto\", a lanchonete que pergunta se você quer batata frita com o hambúrguer. O produto é diferente do "
                  "que está sendo comprado, mas faz sentido junto com ele.</p><p>Os serviços financeiros fazem o mesmo com mais dados e "
                  "mais em jogo. Vender para um cliente atual costuma custar menos do que conquistar um novo, e clientes com mais produtos "
                  "tendem a ficar mais tempo, o que aumenta o "
                  f'<a href="{CLTV["pt"]}">valor do tempo de vida do cliente</a>. O risco é o oposto: ofertas irrelevantes ou frequentes '
                  "demais desgastam o relacionamento. Por isso a pergunta não é só <em>o que</em> oferecer, mas <em>a quem</em> e "
                  "<em>quando</em>.</p>"),
            VS=("Venda cruzada x upselling",
                T(["", "Venda cruzada", "Upselling"],
                  [["O que se oferece", "Um produto diferente e complementar", "Uma versão melhor ou maior do mesmo produto"],
                   ["Exemplo no varejo", "Capinha e carregador com um celular novo", "O celular com mais armazenamento"],
                   ["Exemplo em bancos", "Cartão de crédito para quem tem conta corrente", "Limite maior ou um cartão de categoria superior"],
                   ["Exemplo em seguros", "Seguro residencial para quem tem seguro auto", "Cobertura compreensiva em vez de só terceiros"],
                   ["Objetivo principal", "Mais produtos por cliente", "Mais valor por produto"],
                   ["Modelo", "Propensão ou uplift para cada produto novo", "Propensão ou uplift para o upgrade"]])
                + "<p>Os dois costumam ser tratados juntos em uma <strong>próxima melhor oferta</strong>: para cada cliente, o produto ou "
                  "o upgrade de maior valor esperado, ou nenhuma oferta.</p>"),
            EX=("Exemplos de venda cruzada em bancos e seguros",
                T(["O cliente tem", "Oferta", "Sinal que sugere o momento"],
                  [["Conta corrente", "Cartão de crédito", "Créditos de renda estáveis e gastos com cartões de outros bancos"],
                   ["Cartão de crédito", "Crédito pessoal pré-aprovado", "Saldo rotativo alto ou compras grandes parceladas"],
                   ["Crédito imobiliário", "Seguro residencial e prestamista", "Crédito recém-liberado, mudança de endereço"],
                   ["Conta salário", "Poupança ou investimento", "Saldo que fica alto depois do pagamento do salário"],
                   ["Seguro auto", "Seguro residencial", "Muito tempo de casa, sem sinistros, imóvel próprio"],
                   ["Seguro de vida", "Plano ou seguro saúde", "Mudanças na família, novos dependentes"],
                   ["Cliente do banco (bancassurance)", "Seguro de vida, residencial ou viagem", "Contratação de um crédito, gastos de viagem no cartão"]])
                + "<p>Cada linha é uma previsão diferente: a probabilidade de este cliente comprar este produto em um período definido "
                  f'se receber a oferta. O <a href="{PROP["pt"]}">modelo de propensão de compra</a> explica como construí-la.</p>'),
            BUILD=("Como construir um modelo de venda cruzada",
                   GLC.ol(["<strong>Escolha o produto e a população:</strong> clientes que ainda não têm o produto e podem contratá-lo.",
                           "<strong>Defina o alvo:</strong> comprou o produto em até, por exemplo, 90 dias da oferta ou da data de corte.",
                           "<strong>Use só o que se sabia antes da oferta:</strong> produtos, saldos, transações, tempo de relacionamento, uso de canais e respostas passadas, mais dados externos quando o histórico é escasso.",
                           "<strong>Treine e valide em um período posterior</strong> e leia o lift nos primeiros decis, não só o AUC.",
                           "<strong>Mantenha um grupo de controle</strong> em cada campanha para que o próximo modelo aprenda o efeito incremental, não só a resposta."])
                   + "<p>Com vários produtos, um modelo por produto dá uma probabilidade para cada um; multiplicá-la pela margem de cada produto e escolher o maior valor esperado por cliente é a próxima melhor oferta mais simples.</p>"),
            UP_ADD="<p><strong>Exemplo resolvido (números ilustrativos)</strong>, com um grupo de controle aleatório, margem de 150 por venda e custo de contato de 2:</p>"
                   + T(["Faixa de score", "Compra com oferta", "Compra sem oferta (controle)", "Incremental", "Valor incremental por contato"],
                       [["10% superiores", "10%", "6%", "+4 p.p.", "0,04 × 150 − 2 = <strong>+4,0</strong>"],
                        ["Próximos 20%", "5%", "2%", "+3 p.p.", "0,03 × 150 − 2 = <strong>+2,5</strong>"],
                        ["Restante", "2%", "1,5%", "+0,5 p.p.", "0,005 × 150 − 2 = <strong>−1,25</strong>"]])
                   + "<p>A faixa superior é a que mais responde, mas mais da metade dos seus compradores teria comprado de qualquer "
                     "jeito; medir contra o grupo de controle mostra o valor que a campanha realmente acrescenta.</p>",
            HOWMANY_ADD=f' Leia a ordenação com a <a href="{LIFT["pt"]}">curva lift</a>.',
            FAQ=[("O que é venda cruzada?",
                  "Oferecer a um cliente atual um produto diferente que complementa o que ele já tem, como um cartão de crédito para quem "
                  "tem conta corrente ou um seguro residencial para quem tem seguro auto."),
                 ("Quais são exemplos de venda cruzada em bancos?",
                  "Cartão de crédito para clientes com conta corrente, crédito pré-aprovado para clientes com cartão, seguros residencial e "
                  "prestamista com o crédito imobiliário, e investimentos para clientes com conta salário.")],
            MORE=[(LIFT["pt"], "Lift e ganhos acumulados")],
        ),
    }
    for lang, c in P.items():
        d = TOPICS[lang].CROSSSELL
        s = list(d["SECTIONS"])  # [uplift, banking, other industries, how many, thorcast]
        hm = s[3][1]
        hm = hm[:hm.rfind("</p>")] + c["HOWMANY_ADD"] + "</p>"
        new = [c["WHAT"], c["VS"], c["EX"], c["BUILD"], (s[0][0], s[0][1] + c["UP_ADD"]), s[1], s[2], (s[3][0], hm), s[4]]
        d.update(TITLE=c["TITLE"], H1=c["H1"], DESC=c["DESC"], META=c["META"], DEF=c["DEF"], MODIFIED=MOD, SECTIONS=new,
                 FAQ=c["FAQ"] + list(d["FAQ"]), MORE=_more(d["MORE"], c["MORE"]))


def apply(GLC, TOPICS):
    _pricing(GLC, TOPICS)
    _propensity(GLC, TOPICS)
    _crosssell(GLC, TOPICS)
