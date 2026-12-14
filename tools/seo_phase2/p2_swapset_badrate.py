"""Phase 2 SEO: SWAPSET (swap set analysis) and BADRATE (bad rate) glossary pages, EN / ES / PT.
Extends the existing dicts in glossary_content; keeps their worked examples, Thorcast sections and MORE links.
All figures are illustrative and internally consistent:
  swap set: 10,000 applicants, 70% approval for both models; approve/approve 6,100 (342 bads), swap-outs 900 (118 bads),
            swap-ins 900 (38 bads, inferred), decline/decline 2,100 (420 bads, inferred).
  bad rate: 5 score bands, 10,000 accounts, 1,020 bads; KS = 39.2 between bands 2 and 3; break-even bad rate 13%.
"""

MODIFIED = "2026-12-14"


def _box(G, text):
    return G.FORMULA.format(text)


# =====================================================================================================  SWAP SET
def _swapset(G):
    t, ul, ol = G.table, G.ul, G.ol

    # ---------------------------------------------------------------- EN
    en = G.SWAPSET["en"]
    old = dict(en["SECTIONS"])
    en.update(
        TITLE="Swap set analysis: swap-in swap-out analysis guide",
        H1="Swap set analysis (swap-in swap-out analysis)",
        MODIFIED=MODIFIED,
        DESC="Swap set analysis explained: the 2×2 swap matrix, the formula for the net change in bad rate, a step-by-step method, how to estimate swap-ins and the swap-set Gini, with a worked example.",
        SHORT="Swap set analysis, also called swap-in swap-out analysis, compares the decisions of a current and a new credit model or policy on the same applicants and isolates the swap set: the applicants whose decision changes. Swap-ins were declined before and are approved now; swap-outs were approved before and are declined now. Comparing their bad rates shows where the gain of the new model really comes from.",
        SECTIONS=[
            ("Why the swap set matters", "<p>When a new scorecard replaces an old one, most applicants get the same decision from both: strong applicants are approved and weak ones declined either way. Those agreements cannot change your results. Only the swapped applicants can, so a swap set analysis focuses the comparison on the small group where the two models disagree. It answers the question a credit committee actually asks: <em>who do we stop approving, who do we start approving, and are we better off?</em></p>"),
            ("The swap matrix: a 2×2 table (illustrative figures)", "<p>10,000 applicants scored by both models, each cutoff set at a 70% approval rate:</p>"
             + t(["Current model ↓ / New model →", "New model approves", "New model declines"],
                 [["<strong>Current model approves</strong>", "Approved by both: 6,100 applicants, 342 bads, bad rate 5.6%", "<strong>Swap-outs:</strong> 900 applicants, 118 bads, bad rate 13.1%"],
                  ["<strong>Current model declines</strong>", "<strong>Swap-ins:</strong> 900 applicants, 38 bads, bad rate 4.2% (inferred)", "Declined by both: 2,100 applicants, about 420 bads, bad rate about 20% (inferred)"]])
             + "<p>Both models approve 7,000 applicants. The current model's approved book has 342 + 118 = 460 bads (6.6%); the new model's has 342 + 38 = 380 bads (5.4%). The diagonal is shared, so the whole difference comes from the off-diagonal cells: the swap set.</p>"),
            ("Formula: net change in bad rate at the same approval rate", _box(G, "ΔBad rate = (Bads<sub>swap-in</sub> − Bads<sub>swap-out</sub>) ÷ N<sub>approved</sub><br>With N<sub>swap-in</sub> = N<sub>swap-out</sub> = N<sub>swap</sub>:<br>ΔBad rate = (N<sub>swap</sub> ÷ N<sub>approved</sub>) × (Bad rate<sub>swap-in</sub> − Bad rate<sub>swap-out</sub>)")
             + "<p>In the example: (900 ÷ 7,000) × (4.2% − 13.1%) = 0.1286 × (−8.9 points) ≈ <strong>−1.1 percentage points</strong>, from 6.6% to 5.4%, a relative reduction of about 17% with no change in volume. The formula also shows the two levers: a larger swap set and a wider gap between swap-out and swap-in bad rates.</p>"),
            ("Step-by-step method", ol(["<strong>Fix the sample.</strong> Use the same applicants for both models, ideally an out-of-time period, with the same <a href=\"bad-rate.html\">bad definition</a> and performance window.",
                                        "<strong>Score both models</strong> (or apply both policies) to every applicant.",
                                        "<strong>Set comparable cutoffs</strong>, usually the same approval rate; alternatively, the same bad rate to measure extra approvals.",
                                        "<strong>Build the 2×2 matrix</strong> with counts, bads and bad rates per cell.",
                                        "<strong>Measure swap-outs</strong> on observed outcomes: the current policy approved them, so their performance is known.",
                                        "<strong>Estimate swap-ins</strong> with reject inference, since most were declined and have no observed outcome.",
                                        "<strong>Compute the net effect</strong>: change in bad rate, economic value and the swap-set Gini.",
                                        "<strong>Profile the swap set</strong>: segments, channels and the variables that drive the disagreement, so the change can be explained.",
                                        "<strong>Confirm live</strong> with a champion–challenger test on a small share of traffic before full rollout."])),
            ("How to estimate swap-in performance", "<p>Swap-ins are the hard part: the current policy declined them, so in historical data their outcome is usually missing. Common approaches:</p>"
             + ul(["<strong><a href=\"reject-inference-analysis.html\">Reject inference</a></strong> (parceling, fuzzy augmentation or reweighting) assigns an expected good/bad outcome to declined applicants.",
                   "<strong>Outcomes elsewhere:</strong> credit bureau data on how declined applicants paid similar loans with other lenders in the same window.",
                   "<strong>Below-cutoff test cells:</strong> a small, controlled share of applicants approved below the current cutoff gives observed swap-in performance.",
                   "<strong>Overrides:</strong> declined-then-approved cases give partial evidence, but they are a selected group; use them with care."])
             + "<p>Report the swap-in bad rate with its uncertainty. If the gain disappears under a reasonably pessimistic inference, the result is not robust.</p>"),
            ("The swap-set Gini", "<p>The swap-set Gini measures ranking quality only on the swapped applicants (swap-ins plus swap-outs). On the whole population both models can have a similar <a href=\"gini-coefficient-credit-scoring.html\">Gini</a>; on the swap set, the model that ranks the disagreements correctly shows a clearly positive value.</p>"
             + _box(G, "Swap-set Gini of a decision = TPR − FPR<br>TPR = swap-set bads it declines ÷ all swap-set bads; FPR = swap-set goods it declines ÷ all swap-set goods")
             + "<p>In the example the swap set has 156 bads (38 + 118) and 1,644 goods. The new model declines the swap-outs: TPR = 118 ÷ 156 = 75.6% and FPR = 782 ÷ 1,644 = 47.6%, so its swap-set Gini is about <strong>+28%</strong>; the current model gets the mirror value, about −28%. With continuous scores, compute the usual Gini (2 × AUC − 1) of each model restricted to the swap set. Because swap-in outcomes are partly inferred, so is the swap-set Gini.</p>"),
            ("Economic value of the swap (illustrative)", "<p>With a margin of 300 on a good loan and a loss of 2,000 on a bad one: swap-ins add 862 × 300 − 38 × 2,000 = <strong>182,600</strong>; swap-outs were worth 782 × 300 − 118 × 2,000 = <strong>−1,400</strong>. Replacing swap-outs with swap-ins is worth about 184,000 at the same volume. The <a href=\"credit-cutoff-optimization.html\">cutoff optimization</a> guide shows how to then choose the cutoff itself.</p>"),
            ("Swap-ins need care", old["Swap-ins need care"]),
            ("Same approval rate or same bad rate?", "<p>A swap set analysis at the same approval rate shows the gain as a lower bad rate. Set the new cutoff at the current bad rate instead, and the same gain appears as more approvals. Both are valid; state which one you use, and check the result with <a href=\"ks-statistic-credit-scoring.html\">KS</a>, Gini and <a href=\"model-calibration.html\">calibration</a> on the full population. With alternative data, Thorcast.AI has measured a <a href=\"faq.html#gini-uplift\">median Gini uplift of 35%</a> across 68 models in 12 countries; the swap set shows which applicants that uplift moves.</p>"),
            ("How Thorcast.AI helps", old["How Thorcast.AI helps"]),
        ],
        FAQ=[("What is swap set analysis?", "A comparison of two credit models or policies on the same applicants that focuses on the applicants whose decision changes: swap-ins and swap-outs. It shows whether the new model replaces risky approvals with safer ones."),
             ("What is a swap-in and a swap-out?", "A swap-in is an applicant declined by the current model or policy and approved by the new one. A swap-out is the opposite: approved by the current one and declined by the new one."),
             ("Why compare at the same approval rate?", "So that the difference reflects better ranking, not simply approving more or fewer applicants."),
             ("How do I know how swap-ins would have performed?", "With reject inference on historical data, bureau outcomes with other lenders or a small below-cutoff test cell and, before full rollout, a live test on a small share of applicants."),
             ("What is the swap-set Gini?", "The Gini coefficient computed only on swap-ins and swap-outs. It shows which model ranks the applicants they disagree on correctly; for a pure approve/decline decision it equals the true positive rate minus the false positive rate."),
             ("How big should the swap set be?", "There is no fixed size. A small swap set means the models mostly agree and the gain is limited; a large one means more change and more reliance on inferred swap-in outcomes. It needs enough bads in each cell for stable bad rates.")],
        MORE=[("ks-statistic-credit-scoring.html", "KS statistic"), ("credit-cutoff-optimization.html", "Credit cutoff optimization"), ("model-calibration.html", "Model calibration")] + en["MORE"],
    )

    # ---------------------------------------------------------------- ES
    es = G.SWAPSET["es"]
    old = dict(es["SECTIONS"])
    es.update(
        TITLE="Análisis de swap set: swap-in, swap-out y ejemplo",
        H1="Análisis de swap set (swap-in y swap-out)",
        MODIFIED=MODIFIED,
        DESC="Análisis de swap set (swap-in y swap-out): la matriz 2×2, la fórmula del cambio neto en la tasa de malos, el método paso a paso, cómo estimar los swap-in y el Gini del swap set, con un ejemplo.",
        SHORT="El análisis de swap set (swap-in y swap-out) compara las decisiones de un modelo o una política de crédito actual y una nueva sobre los mismos solicitantes y aísla el swap set: los solicitantes cuya decisión cambia. Los swap-in fueron rechazados antes y ahora se aprueban; los swap-out fueron aprobados antes y ahora se rechazan. Comparar sus tasas de malos muestra de dónde viene de verdad la ganancia del modelo nuevo.",
        SECTIONS=[
            ("Por qué importa el swap set", "<p>Cuando un scorecard nuevo reemplaza al anterior, la mayoría de los solicitantes recibe la misma decisión de ambos: los buenos perfiles se aprueban y los débiles se rechazan igual. Esos acuerdos no pueden cambiar los resultados. Solo los solicitantes que cambian de decisión pueden hacerlo, por eso el análisis de swap set concentra la comparación en el grupo pequeño donde los dos modelos discrepan. Responde la pregunta que de verdad hace un comité de crédito: <em>¿a quién dejamos de aprobar, a quién empezamos a aprobar y quedamos mejor?</em></p>"),
            ("La matriz de swap: una tabla 2×2 (cifras ilustrativas)", "<p>10.000 solicitantes puntuados con ambos modelos, cada punto de corte fijado en una tasa de aprobación de 70 %:</p>"
             + t(["Modelo actual ↓ / Modelo nuevo →", "El modelo nuevo aprueba", "El modelo nuevo rechaza"],
                 [["<strong>El modelo actual aprueba</strong>", "Aprobados por ambos: 6.100 solicitantes, 342 malos, tasa de malos 5,6 %", "<strong>Swap-out:</strong> 900 solicitantes, 118 malos, tasa de malos 13,1 %"],
                  ["<strong>El modelo actual rechaza</strong>", "<strong>Swap-in:</strong> 900 solicitantes, 38 malos, tasa de malos 4,2 % (inferida)", "Rechazados por ambos: 2.100 solicitantes, cerca de 420 malos, tasa de malos cerca de 20 % (inferida)"]])
             + "<p>Ambos modelos aprueban a 7.000 solicitantes. La cartera aprobada por el modelo actual tiene 342 + 118 = 460 malos (6,6 %); la del modelo nuevo, 342 + 38 = 380 malos (5,4 %). La diagonal es común, así que toda la diferencia viene de las celdas fuera de ella: el swap set.</p>"),
            ("Fórmula: cambio neto en la tasa de malos con la misma tasa de aprobación", _box(G, "ΔTasa de malos = (Malos<sub>swap-in</sub> − Malos<sub>swap-out</sub>) ÷ N<sub>aprobados</sub><br>Con N<sub>swap-in</sub> = N<sub>swap-out</sub> = N<sub>swap</sub>:<br>ΔTasa de malos = (N<sub>swap</sub> ÷ N<sub>aprobados</sub>) × (Tasa de malos<sub>swap-in</sub> − Tasa de malos<sub>swap-out</sub>)")
             + "<p>En el ejemplo: (900 ÷ 7.000) × (4,2 % − 13,1 %) = 0,1286 × (−8,9 puntos) ≈ <strong>−1,1 puntos porcentuales</strong>, de 6,6 % a 5,4 %, una baja relativa de cerca de 17 % sin cambiar el volumen. La fórmula también muestra las dos palancas: un swap set más grande y una brecha mayor entre la tasa de malos de los swap-out y la de los swap-in.</p>"),
            ("Método paso a paso", ol(["<strong>Fija la muestra.</strong> Usa los mismos solicitantes para ambos modelos, idealmente un período fuera de tiempo, con la misma <a href=\"tasa-de-malos-bad-rate.html\">definición de malo</a> y la misma ventana de desempeño.",
                                      "<strong>Puntúa con ambos modelos</strong> (o aplica ambas políticas) a cada solicitante.",
                                      "<strong>Fija puntos de corte comparables</strong>, normalmente la misma tasa de aprobación; o bien la misma tasa de malos, para medir aprobaciones adicionales.",
                                      "<strong>Arma la matriz 2×2</strong> con solicitantes, malos y tasa de malos por celda.",
                                      "<strong>Mide los swap-out</strong> con resultados observados: la política actual los aprobó, así que su desempeño se conoce.",
                                      "<strong>Estima los swap-in</strong> con inferencia de rechazados, porque la mayoría fue rechazada y no tiene resultado observado.",
                                      "<strong>Calcula el efecto neto</strong>: cambio en la tasa de malos, valor económico y Gini del swap set.",
                                      "<strong>Perfila el swap set</strong>: segmentos, canales y las variables que explican la discrepancia, para poder explicar el cambio.",
                                      "<strong>Confirma en vivo</strong> con una prueba champion–challenger sobre una parte pequeña del flujo antes de implementar del todo."])),
            ("Cómo estimar el desempeño de los swap-in", "<p>Los swap-in son la parte difícil: la política actual los rechazó, así que en los datos históricos su resultado suele faltar. Enfoques habituales:</p>"
             + ul(["<strong><a href=\"analisis-inferencia-de-rechazados.html\">Inferencia de rechazados</a></strong> (parceling, aumentación difusa o reponderación): asigna un resultado bueno/malo esperado a los rechazados.",
                   "<strong>Resultados en otras entidades:</strong> datos del buró de crédito sobre cómo pagaron los rechazados créditos similares con otros prestamistas en la misma ventana.",
                   "<strong>Celdas de prueba bajo el corte:</strong> una parte pequeña y controlada de solicitantes aprobados bajo el punto de corte actual entrega el desempeño observado de los swap-in.",
                   "<strong>Excepciones (overrides):</strong> los casos rechazados por el score y aprobados a mano dan evidencia parcial, pero son un grupo seleccionado; úsalos con cuidado."])
             + "<p>Informa la tasa de malos de los swap-in con su incertidumbre. Si la ganancia desaparece con una inferencia razonablemente pesimista, el resultado no es robusto.</p>"),
            ("El Gini del swap set", "<p>El Gini del swap set mide la calidad de ordenamiento solo sobre los solicitantes que cambian de decisión (swap-in más swap-out). En toda la población ambos modelos pueden tener un <a href=\"coeficiente-gini-scoring-crediticio.html\">Gini</a> parecido; en el swap set, el modelo que ordena bien los desacuerdos muestra un valor claramente positivo.</p>"
             + _box(G, "Gini del swap set de una decisión = TPR − FPR<br>TPR = malos del swap set que rechaza ÷ todos los malos del swap set; FPR = buenos del swap set que rechaza ÷ todos los buenos del swap set")
             + "<p>En el ejemplo el swap set tiene 156 malos (38 + 118) y 1.644 buenos. El modelo nuevo rechaza a los swap-out: TPR = 118 ÷ 156 = 75,6 % y FPR = 782 ÷ 1.644 = 47,6 %, así que su Gini en el swap set es de cerca de <strong>+28 %</strong>; el modelo actual obtiene el valor espejo, cerca de −28 %. Con scores continuos, calcula el Gini habitual (2 × AUC − 1) de cada modelo restringido al swap set. Como el resultado de los swap-in es en parte inferido, el Gini del swap set también lo es.</p>"),
            ("Valor económico del intercambio (ilustrativo)", "<p>Con un margen de 300 por crédito bueno y una pérdida de 2.000 por crédito malo: los swap-in suman 862 × 300 − 38 × 2.000 = <strong>182.600</strong>; los swap-out valían 782 × 300 − 118 × 2.000 = <strong>−1.400</strong>. Reemplazar los swap-out por los swap-in vale cerca de 184.000 con el mismo volumen. La guía de <a href=\"optimizacion-punto-de-corte-credito.html\">optimización del punto de corte</a> muestra cómo elegir después el corte mismo.</p>"),
            ("Los swap-in requieren cuidado", old["Los swap-in requieren cuidado"]),
            ("¿Misma tasa de aprobación o misma tasa de malos?", "<p>Un análisis de swap set con la misma tasa de aprobación muestra la ganancia como una tasa de malos más baja. Si en cambio fijas el corte nuevo en la tasa de malos actual, la misma ganancia aparece como más aprobaciones. Ambas lecturas son válidas; indica cuál usas y revisa el resultado con el <a href=\"estadistico-ks-kolmogorov-smirnov.html\">KS</a>, el Gini y la <a href=\"calibracion-de-modelos.html\">calibración</a> en toda la población. Con datos alternativos, Thorcast.AI midió una <a href=\"preguntas-frecuentes.html#gini-uplift\">mejora mediana de 35 % en el Gini</a> en 68 modelos de 12 países; el swap set muestra qué solicitantes mueve esa mejora.</p>"),
            ("Cómo ayuda Thorcast.AI", old["Cómo ayuda Thorcast.AI"]),
        ],
        FAQ=[("¿Qué es el análisis de swap set?", "Una comparación de dos modelos o políticas de crédito sobre los mismos solicitantes que se concentra en quienes cambian de decisión: los swap-in y los swap-out. Muestra si el modelo nuevo reemplaza aprobaciones riesgosas por otras más seguras."),
             ("¿Qué es un swap-in y un swap-out?", "Un swap-in es un solicitante rechazado por el modelo o la política actual y aprobado por el nuevo. Un swap-out es lo contrario: aprobado por el actual y rechazado por el nuevo."),
             ("¿Por qué comparar con la misma tasa de aprobación?", "Para que la diferencia refleje un mejor ordenamiento y no simplemente aprobar a más o a menos solicitantes."),
             ("¿Cómo sé cómo se habrían comportado los swap-in?", "Con inferencia de rechazados sobre datos históricos, resultados del buró con otros prestamistas o una celda de prueba bajo el corte y, antes de implementar del todo, una prueba en vivo con una parte pequeña de los solicitantes."),
             ("¿Qué es el Gini del swap set?", "El coeficiente de Gini calculado solo sobre los swap-in y los swap-out. Muestra qué modelo ordena bien a los solicitantes en los que discrepan; para una decisión pura de aprobar o rechazar equivale a la tasa de verdaderos positivos menos la de falsos positivos."),
             ("¿Qué tamaño debe tener el swap set?", "No hay un tamaño fijo. Un swap set pequeño indica que los modelos casi siempre coinciden y la ganancia es limitada; uno grande implica más cambio y más dependencia del resultado inferido de los swap-in. Necesita suficientes malos en cada celda para que las tasas sean estables.")],
        MORE=[("estadistico-ks-kolmogorov-smirnov.html", "Estadístico KS"), ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"), ("calibracion-de-modelos.html", "Calibración de modelos")] + es["MORE"],
    )

    # ---------------------------------------------------------------- PT
    pt = G.SWAPSET["pt"]
    old = dict(pt["SECTIONS"])
    pt.update(
        TITLE="Análise de swap set: swap-in, swap-out e exemplo",
        H1="Análise de swap set (swap-in e swap-out)",
        MODIFIED=MODIFIED,
        DESC="Análise de swap set (swap-in e swap-out): a matriz 2×2, a fórmula da variação líquida da taxa de maus, o método passo a passo, como estimar os swap-in e o Gini do swap set, com um exemplo.",
        SHORT="A análise de swap set (swap-in e swap-out) compara as decisões de um modelo ou de uma política de crédito atual e de uma nova sobre os mesmos proponentes e isola o swap set: os proponentes cuja decisão muda. Os swap-in foram recusados antes e agora são aprovados; os swap-out foram aprovados antes e agora são recusados. Comparar as taxas de maus deles mostra de onde vem de verdade o ganho do modelo novo.",
        SECTIONS=[
            ("Por que o swap set importa", "<p>Quando um scorecard novo substitui o anterior, a maioria dos proponentes recebe a mesma decisão dos dois: os perfis fortes são aprovados e os fracos recusados de qualquer jeito. Essas concordâncias não mudam os resultados. Só os proponentes que trocam de decisão mudam, por isso a análise de swap set concentra a comparação no grupo pequeno em que os dois modelos discordam. Ela responde à pergunta que um comitê de crédito realmente faz: <em>quem deixamos de aprovar, quem passamos a aprovar e ficamos melhor?</em></p>"),
            ("A matriz de swap: uma tabela 2×2 (números ilustrativos)", "<p>10.000 proponentes pontuados pelos dois modelos, cada ponto de corte fixado em uma taxa de aprovação de 70%:</p>"
             + t(["Modelo atual ↓ / Modelo novo →", "O modelo novo aprova", "O modelo novo recusa"],
                 [["<strong>O modelo atual aprova</strong>", "Aprovados pelos dois: 6.100 proponentes, 342 maus, taxa de maus 5,6%", "<strong>Swap-out:</strong> 900 proponentes, 118 maus, taxa de maus 13,1%"],
                  ["<strong>O modelo atual recusa</strong>", "<strong>Swap-in:</strong> 900 proponentes, 38 maus, taxa de maus 4,2% (inferida)", "Recusados pelos dois: 2.100 proponentes, cerca de 420 maus, taxa de maus de cerca de 20% (inferida)"]])
             + "<p>Os dois modelos aprovam 7.000 proponentes. A carteira aprovada pelo modelo atual tem 342 + 118 = 460 maus (6,6%); a do modelo novo, 342 + 38 = 380 maus (5,4%). A diagonal é comum, então toda a diferença vem das células fora dela: o swap set.</p>"),
            ("Fórmula: variação líquida da taxa de maus com a mesma taxa de aprovação", _box(G, "ΔTaxa de maus = (Maus<sub>swap-in</sub> − Maus<sub>swap-out</sub>) ÷ N<sub>aprovados</sub><br>Com N<sub>swap-in</sub> = N<sub>swap-out</sub> = N<sub>swap</sub>:<br>ΔTaxa de maus = (N<sub>swap</sub> ÷ N<sub>aprovados</sub>) × (Taxa de maus<sub>swap-in</sub> − Taxa de maus<sub>swap-out</sub>)")
             + "<p>No exemplo: (900 ÷ 7.000) × (4,2% − 13,1%) = 0,1286 × (−8,9 pontos) ≈ <strong>−1,1 ponto percentual</strong>, de 6,6% para 5,4%, uma queda relativa de cerca de 17% sem mudar o volume. A fórmula também mostra as duas alavancas: um swap set maior e uma diferença maior entre a taxa de maus dos swap-out e a dos swap-in.</p>"),
            ("Método passo a passo", ol(["<strong>Fixe a amostra.</strong> Use os mesmos proponentes para os dois modelos, de preferência um período fora do tempo, com a mesma <a href=\"taxa-de-maus-bad-rate.html\">definição de mau</a> e a mesma janela de desempenho.",
                                       "<strong>Pontue com os dois modelos</strong> (ou aplique as duas políticas) a cada proponente.",
                                       "<strong>Defina pontos de corte comparáveis</strong>, normalmente a mesma taxa de aprovação; ou a mesma taxa de maus, para medir aprovações adicionais.",
                                       "<strong>Monte a matriz 2×2</strong> com proponentes, maus e taxa de maus por célula.",
                                       "<strong>Meça os swap-out</strong> com resultados observados: a política atual os aprovou, então o desempenho deles é conhecido.",
                                       "<strong>Estime os swap-in</strong> com inferência de rejeitados, porque a maioria foi recusada e não tem resultado observado.",
                                       "<strong>Calcule o efeito líquido</strong>: variação da taxa de maus, valor econômico e Gini do swap set.",
                                       "<strong>Perfile o swap set</strong>: segmentos, canais e as variáveis que explicam a discordância, para conseguir explicar a mudança.",
                                       "<strong>Confirme ao vivo</strong> com um teste champion–challenger em uma parte pequena do fluxo antes da implantação completa."])),
            ("Como estimar o desempenho dos swap-in", "<p>Os swap-in são a parte difícil: a política atual os recusou, então nos dados históricos o resultado deles costuma faltar. Abordagens comuns:</p>"
             + ul(["<strong><a href=\"analise-inferencia-de-rejeitados.html\">Inferência de rejeitados</a></strong> (parceling, aumentação difusa ou reponderação): atribui um resultado bom/mau esperado aos recusados.",
                   "<strong>Resultados em outras instituições:</strong> dados do birô de crédito sobre como os recusados pagaram empréstimos parecidos com outros credores na mesma janela.",
                   "<strong>Células de teste abaixo do corte:</strong> uma parte pequena e controlada de proponentes aprovados abaixo do ponto de corte atual fornece o desempenho observado dos swap-in.",
                   "<strong>Exceções (overrides):</strong> casos recusados pelo score e aprovados manualmente dão evidência parcial, mas são um grupo selecionado; use com cuidado."])
             + "<p>Informe a taxa de maus dos swap-in com a sua incerteza. Se o ganho desaparece com uma inferência razoavelmente pessimista, o resultado não é robusto.</p>"),
            ("O Gini do swap set", "<p>O Gini do swap set mede a qualidade de ordenação só sobre os proponentes que trocam de decisão (swap-in mais swap-out). Na população inteira os dois modelos podem ter um <a href=\"coeficiente-gini-credit-scoring.html\">Gini</a> parecido; no swap set, o modelo que ordena bem as discordâncias mostra um valor claramente positivo.</p>"
             + _box(G, "Gini do swap set de uma decisão = TPR − FPR<br>TPR = maus do swap set que ela recusa ÷ todos os maus do swap set; FPR = bons do swap set que ela recusa ÷ todos os bons do swap set")
             + "<p>No exemplo o swap set tem 156 maus (38 + 118) e 1.644 bons. O modelo novo recusa os swap-out: TPR = 118 ÷ 156 = 75,6% e FPR = 782 ÷ 1.644 = 47,6%, então o Gini dele no swap set é de cerca de <strong>+28%</strong>; o modelo atual fica com o valor espelhado, cerca de −28%. Com scores contínuos, calcule o Gini usual (2 × AUC − 1) de cada modelo restrito ao swap set. Como o resultado dos swap-in é em parte inferido, o Gini do swap set também é.</p>"),
            ("Valor econômico da troca (ilustrativo)", "<p>Com margem de 300 por empréstimo bom e perda de 2.000 por empréstimo mau: os swap-in somam 862 × 300 − 38 × 2.000 = <strong>182.600</strong>; os swap-out valiam 782 × 300 − 118 × 2.000 = <strong>−1.400</strong>. Trocar os swap-out pelos swap-in vale cerca de 184.000 com o mesmo volume. O guia de <a href=\"otimizacao-ponto-de-corte-credito.html\">otimização do ponto de corte</a> mostra como escolher depois o próprio corte.</p>"),
            ("Os swap-in exigem cuidado", old["Os swap-in exigem cuidado"]),
            ("Mesma taxa de aprovação ou mesma taxa de maus?", "<p>Uma análise de swap set com a mesma taxa de aprovação mostra o ganho como uma taxa de maus menor. Se, em vez disso, você fixa o corte novo na taxa de maus atual, o mesmo ganho aparece como mais aprovações. As duas leituras são válidas; diga qual usa e confira o resultado com o <a href=\"estatistica-ks-kolmogorov-smirnov.html\">KS</a>, o Gini e a <a href=\"calibracao-de-modelos.html\">calibração</a> na população inteira. Com dados alternativos, a Thorcast.AI mediu uma <a href=\"perguntas-frequentes.html#gini-uplift\">melhora mediana de 35% no Gini</a> em 68 modelos de 12 países; o swap set mostra quais proponentes essa melhora move.</p>"),
            ("Como a Thorcast.AI ajuda", old["Como a Thorcast.AI ajuda"]),
        ],
        FAQ=[("O que é a análise de swap set?", "Uma comparação de dois modelos ou políticas de crédito sobre os mesmos proponentes que se concentra em quem troca de decisão: os swap-in e os swap-out. Mostra se o modelo novo troca aprovações arriscadas por outras mais seguras."),
             ("O que é um swap-in e um swap-out?", "Um swap-in é um proponente recusado pelo modelo ou pela política atual e aprovado pelo novo. Um swap-out é o contrário: aprovado pelo atual e recusado pelo novo."),
             ("Por que comparar com a mesma taxa de aprovação?", "Para que a diferença reflita uma ordenação melhor e não simplesmente aprovar mais ou menos proponentes."),
             ("Como sei como os swap-in teriam se comportado?", "Com inferência de rejeitados sobre dados históricos, resultados do birô com outros credores ou uma célula de teste abaixo do corte e, antes da implantação completa, um teste ao vivo com uma parte pequena dos proponentes."),
             ("O que é o Gini do swap set?", "O coeficiente de Gini calculado só sobre os swap-in e os swap-out. Mostra qual modelo ordena bem os proponentes em que eles discordam; para uma decisão pura de aprovar ou recusar, equivale à taxa de verdadeiros positivos menos a de falsos positivos."),
             ("Qual deve ser o tamanho do swap set?", "Não existe um tamanho fixo. Um swap set pequeno indica que os modelos quase sempre concordam e o ganho é limitado; um grande implica mais mudança e mais dependência do resultado inferido dos swap-in. Ele precisa de maus suficientes em cada célula para que as taxas sejam estáveis.")],
        MORE=[("estatistica-ks-kolmogorov-smirnov.html", "Estatística KS"), ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"), ("calibracao-de-modelos.html", "Calibração de modelos")] + pt["MORE"],
    )


# =====================================================================================================  BAD RATE
_BANDS = [("5", "750+", 2370, 50, "2.1", "2.1", "23.7"), ("4", "700–749", 2500, 120, "4.8", "3.5", "48.7"),
          ("3", "650–699", 2080, 180, "8.7", "5.0", "69.5"), ("2", "600–649", 1750, 280, "16.0", "7.2", "87.0"),
          ("1", "< 600", 1300, 390, "30.0", "10.2", "100.0")]


def _num(n, lang):
    s = f"{n:,}"
    return s if lang == "en" else s.replace(",", ".")


def _pct(x, lang):
    if lang == "en":
        return x + "%"
    return x.replace(".", ",") + (" %" if lang == "es" else "%")


def _band_table(G, lang, head):
    rows = [[b, r, _num(n, lang), _num(d, lang), _pct(br, lang), _pct(cbr, lang), _pct(ar, lang)] for b, r, n, d, br, cbr, ar in _BANDS]
    tot = {"en": "Total", "es": "Total", "pt": "Total"}[lang]
    rows.append([f"<strong>{tot}</strong>", "", _num(10000, lang), _num(1020, lang), _pct("10.2", lang), "", ""])
    return G.table(head, rows)


def _badrate(G):
    t, ul = G.table, G.ul

    # ---------------------------------------------------------------- EN
    en = G.BADRATE["en"]
    old = dict(en["SECTIONS"])
    en.update(
        TITLE="Bad rate in credit risk: formula, bands and examples",
        H1="Bad rate in credit risk",
        MODIFIED=MODIFIED,
        DESC="Bad rate in credit risk: the formula, a calculation by score band with cumulative bad rate, bad rate vs default and delinquency rate, how the bad definition changes it and bad rate at a cutoff.",
        SHORT="The bad rate is the share of accounts that turned out bad, according to a fixed definition (for example 90+ days past due) within a fixed performance window (for example 12 months). It is the basic measure of risk for a segment, a score band or the population approved at a cutoff, and it is the number behind cutoff decisions, swap sets and model monitoring.",
        SECTIONS=[
            ("Bad rate formula", _box(G, "Bad rate = Bad accounts ÷ (Good accounts + Bad accounts) × 100<br>Cumulative bad rate at a cutoff = Bads approved above the cutoff ÷ Accounts approved above the cutoff")
             + "<p>Count accounts from one cohort (for example, all loans booked in a quarter) and observe each one for the same window. Indeterminate accounts are usually excluded from both numerator and denominator during model development; say so when you report the number.</p>"),
            ("Defining bad", old["Defining bad"]),
            ("Calculation by score band (illustrative figures)", "<p>10,000 accounts booked in one year, observed for 12 months, bad = 90+ days past due. Bands from safest to riskiest:</p>"
             + _band_table(G, "en", ["Band", "Score", "Accounts", "Bads", "Bad rate", "Cumulative bad rate", "Cumulative approval rate"])
             + "<p>The bad rate rises steadily from 2.1% to 30.0%, which is what a model that ranks well looks like. The cumulative bad rate is the bad rate of the whole approved book if the cutoff sits at the bottom of that band. The same table gives the <a href=\"ks-statistic-credit-scoring.html\">KS statistic</a>: declining bands 1 and 2 catches 65.7% of bads and only 26.5% of goods, a gap of 39.2 points, the largest in the table.</p>"),
            ("Bad rate at a cutoff: cumulative and marginal", old["Cumulative and marginal bad rate (illustrative figures)"]
             + "<p>With a cutoff at 650 (bands 5 to 3), the lender approves 69.5% of applicants with a 5.0% bad rate. Lowering it to 600 adds band 2: approval rises to 87.0%, the cumulative bad rate to 7.2%, and the marginal bad rate of the added accounts is 16.0%.</p>"),
            ("Bad rate and economics", old["Bad rate and economics"]
             + "<p>The same rule rejects band 2: its 16.0% marginal bad rate is above the 13% break-even, so lowering the cutoff to 600 would add volume but lose money. The <a href=\"credit-cutoff-optimization.html\">cutoff optimization</a> guide develops this method.</p>"
             + _box(G, "Break-even bad rate = Margin per good ÷ (Margin per good + Loss per bad)")),
            ("Bad rate vs default rate vs delinquency rate", t(["Measure", "What it counts", "Typical use"],
                [["<strong>Bad rate</strong>", "Accounts in a cohort that meet the lender's own bad definition within a fixed window, ÷ accounts in the cohort.", "Scorecard development, cutoffs, swap sets, monitoring by score band."],
                 ["<strong>Default rate</strong>", "Borrowers that meet a formal default definition (commonly 90+ days past due or unlikely to pay) over a period, usually 12 months, ÷ borrowers at the start.", "<a href=\"probability-of-default.html\">PD</a> calibration, capital and provisions."],
                 ["<strong>Delinquency rate</strong>", "Accounts (or balances) past due at a date, for example 30+ days, ÷ the portfolio at that date. A snapshot; some will cure.", "Portfolio and collections reporting; see <a href=\"what-is-loan-delinquency.html\">loan delinquency</a>."],
                 ["<strong>Charge-off rate</strong>", "Balances written off in a period ÷ average balances.", "Losses and pricing; see <a href=\"charge-off-rate.html\">charge-off rate</a>."]])
             + "<p>The bad rate follows a cohort over time; the delinquency rate is a photo of the whole book on one day. They are not interchangeable, and a growing portfolio can show a falling delinquency rate while its cohorts' bad rates rise.</p>"),
            ("How the bad definition changes the number (illustrative)", "<p>The same 10,000 accounts give very different bad rates depending on the definition:</p>"
             + t(["Bad definition", "Bad rate"], [["Ever 30+ days past due in 12 months", "18.5%"], ["Ever 60+ days past due in 12 months", "13.0%"], ["Ever 90+ days past due in 12 months", "10.2%"], ["Ever 90+ days past due in 24 months", "13.8%"], ["Charged off within 12 months", "6.1%"]])
             + "<p>A looser event or a longer window raises the bad rate; excluding indeterminates raises it slightly because the denominator shrinks. Choose the definition with <a href=\"roll-rate-analysis.html\">roll rate analysis</a> (the stage after which most accounts do not cure) and <a href=\"vintage-analysis.html\">vintage analysis</a> (the window after which the bad rate stabilizes), then keep it fixed.</p>"),
            ("Count or balance", "<p>Bad rate is usually computed on accounts. A balance-weighted bad rate (bad balances ÷ total balances) is closer to losses and can differ a lot when large loans behave differently from small ones. Report which one you use.</p>"),
            ("How Thorcast.AI helps", old["How Thorcast.AI helps"]),
        ],
        FAQ=[("How do you calculate the bad rate?", "Divide the number of bad accounts by the number of good plus bad accounts in the same cohort and window, and multiply by 100. For example, 1,020 bads among 10,000 accounts is a 10.2% bad rate."),
             ("What is the difference between bad rate and default rate?", "They are often used interchangeably. Bad rate depends on the lender's own definition of bad; default rate usually follows a formal definition such as 90+ days past due."),
             ("Why does the bad rate depend on the window?", "Because loans keep going bad as they age. A 6-month bad rate is lower than a 12-month one for the same loans; vintage analysis shows how it grows."),
             ("What is a marginal bad rate?", "The bad rate of the last group of applicants added by moving the cutoff. It is the right measure for deciding whether to approve that group."),
             ("What is a good bad rate?", "There is no universal value. A bad rate is acceptable when it is below the break-even bad rate, margin per good ÷ (margin per good + loss per bad), which depends on the product's pricing and losses."),
             ("How is the bad rate related to KS and Gini?", "KS and Gini measure how well a score separates goods from bads; the bad rate by score band shows the same thing in business terms. A good model shows bad rates that rise steadily from the safest to the riskiest band.")],
        MORE=[("ks-statistic-credit-scoring.html", "KS statistic"), ("reject-inference-analysis.html", "Reject inference analysis"), ("model-calibration.html", "Model calibration")] + en["MORE"],
    )

    # ---------------------------------------------------------------- ES
    es = G.BADRATE["es"]
    old = dict(es["SECTIONS"])
    es.update(
        TITLE="Tasa de malos (bad rate): fórmula, cálculo y ejemplos",
        H1="Tasa de malos (bad rate) en riesgo de crédito",
        MODIFIED=MODIFIED,
        DESC="Tasa de malos (bad rate): la fórmula, el cálculo por tramo de score con tasa acumulada, la diferencia con la tasa de incumplimiento y de morosidad, cómo cambia según la definición de malo y en el punto de corte.",
        SHORT="La tasa de malos (bad rate) es la proporción de cuentas que resultaron malas según una definición fija (por ejemplo 90 o más días de mora) dentro de una ventana de desempeño fija (por ejemplo 12 meses). Es la medida básica de riesgo de un segmento, de un tramo de score o de la población aprobada en un punto de corte, y es el número detrás de las decisiones de corte, los swap sets y el monitoreo de modelos.",
        SECTIONS=[
            ("Fórmula de la tasa de malos", _box(G, "Tasa de malos = Cuentas malas ÷ (Cuentas buenas + Cuentas malas) × 100<br>Tasa de malos acumulada en un corte = Malos aprobados sobre el corte ÷ Cuentas aprobadas sobre el corte")
             + "<p>Cuenta las cuentas de una misma cohorte (por ejemplo, todos los créditos otorgados en un trimestre) y observa cada una durante la misma ventana. Los indeterminados suelen quedar fuera del numerador y del denominador durante el desarrollo del modelo; dilo cuando informes el número.</p>"),
            ("Definir qué es malo", old["Definir qué es malo"]),
            ("Cálculo por tramo de score (cifras ilustrativas)", "<p>10.000 cuentas otorgadas en un año, observadas durante 12 meses, malo = 90 o más días de mora. Tramos del más seguro al más riesgoso:</p>"
             + _band_table(G, "es", ["Tramo", "Score", "Cuentas", "Malos", "Tasa de malos", "Tasa de malos acumulada", "Tasa de aprobación acumulada"])
             + "<p>La tasa de malos sube de forma pareja de 2,1 % a 30,0 %, que es como se ve un modelo que ordena bien. La tasa acumulada es la tasa de malos de toda la cartera aprobada si el corte queda al final de ese tramo. La misma tabla entrega el <a href=\"estadistico-ks-kolmogorov-smirnov.html\">estadístico KS</a>: rechazar los tramos 1 y 2 captura el 65,7 % de los malos y solo el 26,5 % de los buenos, una distancia de 39,2 puntos, la mayor de la tabla.</p>"),
            ("Tasa de malos en el punto de corte: acumulada y marginal", old["Tasa de malos acumulada y marginal (cifras ilustrativas)"]
             + "<p>Con el corte en 650 (tramos 5 a 3), el prestamista aprueba al 69,5 % de los solicitantes con una tasa de malos de 5,0 %. Bajarlo a 600 suma el tramo 2: la aprobación sube a 87,0 %, la tasa acumulada a 7,2 % y la tasa marginal de las cuentas agregadas es 16,0 %.</p>"),
            ("Tasa de malos y economía", old["Tasa de malos y economía"]
             + "<p>La misma regla descarta el tramo 2: su tasa marginal de 16,0 % supera el equilibrio de 13 %, así que bajar el corte a 600 sumaría volumen pero perdería dinero. La guía de <a href=\"optimizacion-punto-de-corte-credito.html\">optimización del punto de corte</a> desarrolla este método.</p>"
             + _box(G, "Tasa de malos de equilibrio = Margen por bueno ÷ (Margen por bueno + Pérdida por malo)")),
            ("Tasa de malos, tasa de incumplimiento y tasa de morosidad", t(["Medida", "Qué cuenta", "Uso habitual"],
                [["<strong>Tasa de malos</strong>", "Cuentas de una cohorte que cumplen la definición de malo del propio prestamista dentro de una ventana fija, ÷ cuentas de la cohorte.", "Desarrollo de scorecards, puntos de corte, swap sets, monitoreo por tramo de score."],
                 ["<strong>Tasa de incumplimiento</strong>", "Deudores que cumplen una definición formal de incumplimiento (habitualmente 90 o más días de mora o improbabilidad de pago) en un período, normalmente 12 meses, ÷ deudores al inicio.", "Calibración de la <a href=\"probabilidad-de-incumplimiento-pd.html\">PD</a>, capital y provisiones."],
                 ["<strong>Tasa de morosidad</strong>", "Cuentas (o saldos) en mora a una fecha, por ejemplo 30 o más días, ÷ la cartera a esa fecha. Es una foto; parte de esas cuentas se normaliza.", "Reportes de cartera y cobranza; ver <a href=\"que-es-la-morosidad.html\">morosidad</a>."],
                 ["<strong>Tasa de castigo</strong>", "Saldos castigados en un período ÷ saldos promedio.", "Pérdidas y pricing; ver <a href=\"castigo-de-cartera-charge-off.html\">castigo de cartera</a>."]])
             + "<p>La tasa de malos sigue a una cohorte en el tiempo; la tasa de morosidad es una foto de toda la cartera en un día. No son intercambiables: una cartera que crece puede mostrar una morosidad a la baja mientras la tasa de malos de sus cohortes sube.</p>"),
            ("Cómo cambia el número según la definición de malo (ilustrativo)", "<p>Las mismas 10.000 cuentas dan tasas de malos muy distintas según la definición:</p>"
             + t(["Definición de malo", "Tasa de malos"], [["Alguna vez 30 o más días de mora en 12 meses", "18,5 %"], ["Alguna vez 60 o más días de mora en 12 meses", "13,0 %"], ["Alguna vez 90 o más días de mora en 12 meses", "10,2 %"], ["Alguna vez 90 o más días de mora en 24 meses", "13,8 %"], ["Castigada dentro de 12 meses", "6,1 %"]])
             + "<p>Un evento más laxo o una ventana más larga suben la tasa de malos; excluir los indeterminados la sube un poco porque el denominador se achica. Elige la definición con el <a href=\"tasas-de-rodamiento-roll-rate.html\">análisis de roll rate</a> (la etapa desde la cual la mayoría de las cuentas ya no se normaliza) y el <a href=\"analisis-de-cosechas-vintage.html\">análisis de cosechas</a> (la ventana desde la cual la tasa de malos se estabiliza), y luego mantenla fija.</p>"),
            ("Por cuentas o por saldo", "<p>La tasa de malos se suele calcular por cuentas. Una tasa ponderada por saldo (saldos malos ÷ saldos totales) se acerca más a las pérdidas y puede diferir bastante cuando los créditos grandes se comportan distinto de los chicos. Indica cuál usas.</p>"),
            ("Cómo ayuda Thorcast.AI", old["Cómo ayuda Thorcast.AI"]),
        ],
        FAQ=[("¿Cómo se calcula la tasa de malos?", "Se divide el número de cuentas malas por el número de cuentas buenas más malas de la misma cohorte y ventana, y se multiplica por 100. Por ejemplo, 1.020 malos entre 10.000 cuentas es una tasa de malos de 10,2 %."),
             ("¿Qué diferencia hay entre tasa de malos y tasa de incumplimiento?", "Se usan a menudo como sinónimos. La tasa de malos depende de la definición de malo de cada prestamista; la de incumplimiento suele seguir una definición formal, como 90 o más días de mora."),
             ("¿Por qué la tasa de malos depende de la ventana?", "Porque los créditos siguen cayendo en mora a medida que envejecen. La tasa de malos a 6 meses es menor que a 12 para los mismos créditos; el análisis de cosechas muestra cómo crece."),
             ("¿Qué es la tasa de malos marginal?", "La tasa de malos del último grupo de solicitantes que se suma al mover el punto de corte. Es la medida correcta para decidir si aprobar ese grupo."),
             ("¿Cuál es una buena tasa de malos?", "No hay un valor universal. Una tasa de malos es aceptable cuando está bajo la tasa de equilibrio, margen por bueno ÷ (margen por bueno + pérdida por malo), que depende del pricing y de las pérdidas del producto."),
             ("¿Qué relación tiene la tasa de malos con el KS y el Gini?", "El KS y el Gini miden qué tan bien un score separa a buenos de malos; la tasa de malos por tramo de score muestra lo mismo en términos de negocio. Un buen modelo muestra tasas de malos que suben de forma pareja del tramo más seguro al más riesgoso.")],
        MORE=[("estadistico-ks-kolmogorov-smirnov.html", "Estadístico KS"), ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados"), ("calibracion-de-modelos.html", "Calibración de modelos")] + es["MORE"],
    )

    # ---------------------------------------------------------------- PT
    pt = G.BADRATE["pt"]
    old = dict(pt["SECTIONS"])
    pt.update(
        TITLE="Taxa de maus (bad rate): fórmula, cálculo e exemplos",
        H1="Taxa de maus (bad rate) em risco de crédito",
        MODIFIED=MODIFIED,
        DESC="Taxa de maus (bad rate): a fórmula, o cálculo por faixa de score com taxa acumulada, a diferença para a taxa de default e de inadimplência, como muda com a definição de mau e no ponto de corte.",
        SHORT="A taxa de maus (bad rate) é a proporção de contas que se revelaram más segundo uma definição fixa (por exemplo 90 ou mais dias de atraso) dentro de uma janela de desempenho fixa (por exemplo 12 meses). É a medida básica de risco de um segmento, de uma faixa de score ou da população aprovada em um ponto de corte, e é o número por trás das decisões de corte, dos swap sets e do monitoramento de modelos.",
        SECTIONS=[
            ("Fórmula da taxa de maus", _box(G, "Taxa de maus = Contas más ÷ (Contas boas + Contas más) × 100<br>Taxa de maus acumulada em um corte = Maus aprovados acima do corte ÷ Contas aprovadas acima do corte")
             + "<p>Conte as contas de uma mesma coorte (por exemplo, todos os empréstimos concedidos em um trimestre) e observe cada uma durante a mesma janela. Os indeterminados costumam ficar fora do numerador e do denominador durante o desenvolvimento do modelo; diga isso ao informar o número.</p>"),
            ("Definir o que é mau", old["Definir o que é mau"]),
            ("Cálculo por faixa de score (números ilustrativos)", "<p>10.000 contas concedidas em um ano, observadas por 12 meses, mau = 90 ou mais dias de atraso. Faixas da mais segura à mais arriscada:</p>"
             + _band_table(G, "pt", ["Faixa", "Score", "Contas", "Maus", "Taxa de maus", "Taxa de maus acumulada", "Taxa de aprovação acumulada"])
             + "<p>A taxa de maus sobe de forma regular de 2,1% para 30,0%, que é como se parece um modelo que ordena bem. A taxa acumulada é a taxa de maus de toda a carteira aprovada se o corte ficar no fim daquela faixa. A mesma tabela dá a <a href=\"estatistica-ks-kolmogorov-smirnov.html\">estatística KS</a>: recusar as faixas 1 e 2 captura 65,7% dos maus e só 26,5% dos bons, uma distância de 39,2 pontos, a maior da tabela.</p>"),
            ("Taxa de maus no ponto de corte: acumulada e marginal", old["Taxa de maus acumulada e marginal (números ilustrativos)"]
             + "<p>Com o corte em 650 (faixas 5 a 3), o credor aprova 69,5% dos proponentes com taxa de maus de 5,0%. Baixá-lo para 600 soma a faixa 2: a aprovação sobe para 87,0%, a taxa acumulada para 7,2% e a taxa marginal das contas adicionadas é 16,0%.</p>"),
            ("Taxa de maus e economia", old["Taxa de maus e economia"]
             + "<p>A mesma regra descarta a faixa 2: a taxa marginal de 16,0% fica acima do equilíbrio de 13%, então baixar o corte para 600 traria volume mas perderia dinheiro. O guia de <a href=\"otimizacao-ponto-de-corte-credito.html\">otimização do ponto de corte</a> desenvolve esse método.</p>"
             + _box(G, "Taxa de maus de equilíbrio = Margem por bom ÷ (Margem por bom + Perda por mau)")),
            ("Taxa de maus, taxa de default e taxa de inadimplência", t(["Medida", "O que conta", "Uso comum"],
                [["<strong>Taxa de maus</strong>", "Contas de uma coorte que atendem à definição de mau do próprio credor dentro de uma janela fixa, ÷ contas da coorte.", "Desenvolvimento de scorecards, pontos de corte, swap sets, monitoramento por faixa de score."],
                 ["<strong>Taxa de default</strong>", "Devedores que atendem a uma definição formal de default (geralmente 90 ou mais dias de atraso ou improbabilidade de pagamento) em um período, normalmente 12 meses, ÷ devedores no início.", "Calibração da <a href=\"probabilidade-de-inadimplencia-pd.html\">PD</a>, capital e provisões."],
                 ["<strong>Taxa de inadimplência (atraso)</strong>", "Contas (ou saldos) em atraso em uma data, por exemplo 30 ou mais dias, ÷ a carteira nessa data. É uma foto; parte dessas contas se regulariza.", "Relatórios de carteira e cobrança; veja <a href=\"o-que-e-inadimplencia.html\">inadimplência</a>."],
                 ["<strong>Taxa de baixa a prejuízo</strong>", "Saldos baixados a prejuízo em um período ÷ saldos médios.", "Perdas e precificação; veja <a href=\"baixa-a-prejuizo-charge-off.html\">baixa a prejuízo</a>."]])
             + "<p>A taxa de maus acompanha uma coorte ao longo do tempo; a taxa de atraso é uma foto da carteira inteira em um dia. Elas não são intercambiáveis: uma carteira que cresce pode mostrar atraso em queda enquanto a taxa de maus das suas coortes sobe.</p>"),
            ("Como o número muda com a definição de mau (ilustrativo)", "<p>As mesmas 10.000 contas dão taxas de maus muito diferentes conforme a definição:</p>"
             + t(["Definição de mau", "Taxa de maus"], [["Alguma vez 30 ou mais dias de atraso em 12 meses", "18,5%"], ["Alguma vez 60 ou mais dias de atraso em 12 meses", "13,0%"], ["Alguma vez 90 ou mais dias de atraso em 12 meses", "10,2%"], ["Alguma vez 90 ou mais dias de atraso em 24 meses", "13,8%"], ["Baixada a prejuízo em até 12 meses", "6,1%"]])
             + "<p>Um evento mais frouxo ou uma janela mais longa sobem a taxa de maus; excluir os indeterminados a sobe um pouco porque o denominador diminui. Escolha a definição com a <a href=\"taxa-de-rolagem-roll-rate.html\">análise de roll rate</a> (o estágio a partir do qual a maioria das contas não se regulariza mais) e a <a href=\"analise-de-safras-vintage.html\">análise de safras</a> (a janela a partir da qual a taxa de maus se estabiliza), e depois mantenha-a fixa.</p>"),
            ("Por contas ou por saldo", "<p>A taxa de maus costuma ser calculada por contas. Uma taxa ponderada por saldo (saldos maus ÷ saldos totais) fica mais perto das perdas e pode diferir bastante quando empréstimos grandes se comportam diferente dos pequenos. Informe qual você usa.</p>"),
            ("Como a Thorcast.AI ajuda", old["Como a Thorcast.AI ajuda"]),
        ],
        FAQ=[("Como se calcula a taxa de maus?", "Divida o número de contas más pelo número de contas boas mais más da mesma coorte e janela, e multiplique por 100. Por exemplo, 1.020 maus em 10.000 contas é uma taxa de maus de 10,2%."),
             ("Qual a diferença entre taxa de maus e taxa de inadimplência?", "Muitas vezes são usadas como sinônimos. A taxa de maus depende da definição de mau de cada credor; a de inadimplência (default) costuma seguir uma definição formal, como 90 ou mais dias de atraso."),
             ("Por que a taxa de maus depende da janela?", "Porque os empréstimos continuam entrando em atraso à medida que envelhecem. A taxa de maus em 6 meses é menor que em 12 para os mesmos empréstimos; a análise de safras mostra como ela cresce."),
             ("O que é a taxa de maus marginal?", "A taxa de maus do último grupo de proponentes somado ao mover o ponto de corte. É a medida certa para decidir se aprovar esse grupo."),
             ("Qual é uma boa taxa de maus?", "Não existe um valor universal. Uma taxa de maus é aceitável quando fica abaixo da taxa de equilíbrio, margem por bom ÷ (margem por bom + perda por mau), que depende da precificação e das perdas do produto."),
             ("Qual a relação da taxa de maus com o KS e o Gini?", "O KS e o Gini medem quão bem um score separa bons de maus; a taxa de maus por faixa de score mostra o mesmo em termos de negócio. Um bom modelo mostra taxas de maus que sobem de forma regular da faixa mais segura para a mais arriscada.")],
        MORE=[("estatistica-ks-kolmogorov-smirnov.html", "Estatística KS"), ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"), ("calibracao-de-modelos.html", "Calibração de modelos")] + pt["MORE"],
    )


def apply(GLC, TOPICS):
    _swapset(GLC)
    _badrate(GLC)
