"""Phase-2 SEO content: credit scorecard pillar page (EN/ES/PT).

apply(GLC, TOPICS) mutates GLC.SCORECARD in place.
All points, odds and PD figures are computed here so the tables stay consistent.
"""
import math

MODIFIED = "2026-12-14"

# Scaling: 600 points = odds 50:1 (good:bad), PDO = 20  -> same as credit-cutoff-optimization.
PDO, TARGET_SCORE, TARGET_ODDS = 20, 600, 50
FACTOR = PDO / math.log(2)                                  # 28.85
OFFSET = TARGET_SCORE - FACTOR * math.log(TARGET_ODDS)      # 487.12
ALPHA = -3.18      # illustrative intercept of the logistic regression (models ln odds of bad)
N_VARS = 3

# (key, beta, [(bin key, WoE)])  WoE = ln(%good / %bad); beta is negative because the model predicts "bad".
VARS = [
    ("job", -0.90, [("lt1", -0.60), ("1to5", 0.05), ("gt5", 0.55)]),
    ("util", -0.95, [("lt30", 0.70), ("30to70", 0.00), ("gt70", -0.80)]),
    ("dlq", -0.85, [("d0", 0.45), ("d1", -0.50), ("d2", -1.30)]),
]

LABELS = {
    "en": {"job": "Time in current job", "lt1": "Less than 1 year", "1to5": "1 to 5 years", "gt5": "More than 5 years",
           "util": "Credit utilization", "lt30": "Below 30%", "30to70": "30% to 70%", "gt70": "Above 70%",
           "dlq": "Late payments, last 12 months", "d0": "None", "d1": "One", "d2": "Two or more"},
    "es": {"job": "Antigüedad laboral", "lt1": "Menos de 1 año", "1to5": "De 1 a 5 años", "gt5": "Más de 5 años",
           "util": "Uso de cupos", "lt30": "Menos de 30 %", "30to70": "De 30 % a 70 %", "gt70": "Más de 70 %",
           "dlq": "Atrasos en los últimos 12 meses", "d0": "Ninguno", "d1": "Uno", "d2": "Dos o más"},
    "pt": {"job": "Tempo no emprego atual", "lt1": "Menos de 1 ano", "1to5": "De 1 a 5 anos", "gt5": "Mais de 5 anos",
           "util": "Uso dos limites", "lt30": "Abaixo de 30%", "30to70": "De 30% a 70%", "gt70": "Acima de 70%",
           "dlq": "Atrasos nos últimos 12 meses", "d0": "Nenhum", "d1": "Um", "d2": "Dois ou mais"},
}

# Two illustrative applicants: bins chosen per variable.
APPLICANTS = {"A": ["1to5", "lt30", "d0"], "B": ["lt1", "gt70", "d1"]}


def _f(x, d, lang):
    s = f"{x:,.{d}f}"
    if lang != "en":
        s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def _pct(x, d, lang):
    return _f(x, d, lang) + (" %" if lang == "es" else "%")


def _points(beta, woe):
    return round(-(woe * beta + ALPHA / N_VARS) * FACTOR + OFFSET / N_VARS)


def _pts_lookup():
    return {b: _points(beta, w) for _, beta, bins in VARS for b, w in bins}


def _points_table(GLC, lang, head):
    L = LABELS[lang]
    rows = []
    for key, beta, bins in VARS:
        for i, (b, w) in enumerate(bins):
            rows.append([L[key] if i == 0 else "", L[b], _f(w, 2, lang).replace("-", "−"),
                         _f(beta, 2, lang).replace("-", "−") if i == 0 else "", f"<strong>{_points(beta, w)}</strong>"])
    return GLC.table(head, rows)


def _applicant(lang, name):
    P = _pts_lookup()
    bins = APPLICANTS[name]
    pts = [P[b] for b in bins]
    score = sum(pts)
    ln_odds = (score - OFFSET) / FACTOR
    odds = math.exp(ln_odds)
    pd = 100 / (1 + odds)
    return bins, pts, score, ln_odds, odds, pd


def _applicant_table(GLC, lang, head, rowlabels):
    L = LABELS[lang]
    rows = []
    data = {k: _applicant(lang, k) for k in APPLICANTS}
    for i, (key, _, _) in enumerate(VARS):
        rows.append([L[key]] + [f"{L[data[k][0][i]]}: {data[k][1][i]}" for k in APPLICANTS])
    rows.append([f"<strong>{rowlabels[0]}</strong>"] + [f"<strong>{data[k][2]}</strong>" for k in APPLICANTS])
    rows.append([rowlabels[1]] + [_f(data[k][3], 2, lang) for k in APPLICANTS])
    rows.append([rowlabels[2]] + [_f(data[k][4], 1, lang) + " : 1" for k in APPLICANTS])
    rows.append([f"<strong>{rowlabels[3]}</strong>"] + [f"<strong>{_pct(data[k][5], 1, lang)}</strong>" for k in APPLICANTS])
    return GLC.table(head, rows), data


def _odds_table(GLC, lang, head):
    rows = []
    for s in (560, 580, 600, 620, 640):
        odds = math.exp((s - OFFSET) / FACTOR)
        rows.append([str(s), _f(odds, 1 if odds < 20 else 0, lang) + " : 1", _pct(100 / (1 + odds), 1, lang)])
    return GLC.table(head, rows)


# Cross-links per language (files looked up in glossary_content / credit topics dicts).
LINKS = {
    "en": dict(woe="weight-of-evidence.html", gini="gini-coefficient-credit-scoring.html", ks="ks-statistic-credit-scoring.html",
               psi="population-stability-index.html", cutoff="credit-cutoff-optimization.html", swap="swap-set-analysis.html",
               reject="reject-inference-analysis.html", bad="bad-rate.html", calib="model-calibration.html",
               pd="probability-of-default.html", roll="roll-rate-analysis.html", vintage="vintage-analysis.html",
               collect="collections-model-propensity-to-pay.html", champ="champion-challenger.html", shap="shap-values.html",
               drift="model-drift.html", overfit="overfitting.html", alt="alternative-data-credit-scoring.html",
               thin="thin-file-credit-scoring.html", risk="credit-risk-model.html", faq="faq.html#gini-uplift",
               glossary="glossary.html"),
    "es": dict(woe="peso-de-la-evidencia-woe.html", gini="coeficiente-gini-scoring-crediticio.html", ks="estadistico-ks-kolmogorov-smirnov.html",
               psi="indice-de-estabilidad-poblacional.html", cutoff="optimizacion-punto-de-corte-credito.html", swap="analisis-swap-set.html",
               reject="analisis-inferencia-de-rechazados.html", bad="tasa-de-malos-bad-rate.html", calib="calibracion-de-modelos.html",
               pd="probabilidad-de-incumplimiento-pd.html", roll="tasas-de-rodamiento-roll-rate.html", vintage="analisis-de-cosechas-vintage.html",
               collect="modelo-de-cobranza-propension-a-pagar.html", champ="modelo-campeon-retador.html", shap="valores-shap-explicabilidad.html",
               drift="deriva-del-modelo-drift.html", overfit="sobreajuste-overfitting.html", alt="datos-alternativos-scoring-crediticio.html",
               thin="scoring-clientes-sin-historial-crediticio.html", risk="modelo-de-riesgo-de-credito.html", faq="preguntas-frecuentes.html#gini-uplift",
               glossary="glosario.html"),
    "pt": dict(woe="peso-da-evidencia-woe.html", gini="coeficiente-gini-credit-scoring.html", ks="estatistica-ks-kolmogorov-smirnov.html",
               psi="indice-de-estabilidade-populacional.html", cutoff="otimizacao-ponto-de-corte-credito.html", swap="analise-swap-set.html",
               reject="analise-inferencia-de-rejeitados.html", bad="taxa-de-maus-bad-rate.html", calib="calibracao-de-modelos.html",
               pd="probabilidade-de-inadimplencia-pd.html", roll="taxa-de-rolagem-roll-rate.html", vintage="analise-de-safras-vintage.html",
               collect="modelo-de-cobranca-propensao-a-pagar.html", champ="modelo-campeao-desafiante.html", shap="valores-shap-explicabilidade.html",
               drift="deriva-do-modelo-drift.html", overfit="overfitting-sobreajuste.html", alt="dados-alternativos-credit-scoring.html",
               thin="score-de-credito-clientes-sem-historico.html", risk="modelo-de-risco-de-credito.html", faq="perguntas-frequentes.html#gini-uplift",
               glossary="glossario.html"),
}


def _a(lang, key, text):
    return f'<a href="{LINKS[lang][key]}">{text}</a>'


def _en(GLC, old):
    a = lambda k, t: _a("en", k, t)
    F = _f(FACTOR, 2, "en"); O = _f(OFFSET, 2, "en")
    util_lt30 = _points(-0.95, 0.70)
    app_tbl, data = _applicant_table(GLC, "en", ["", "Applicant A", "Applicant B"],
                                     ["Total score", "ln(odds) = (Score − Offset) ÷ Factor", "Odds good : bad", "PD = 1 ÷ (1 + odds)"])
    A, B = data["A"], data["B"]
    how_helps = old["SECTIONS"][-1][1]
    sections = [
        ("What is a credit scorecard?",
         "<p>A credit scorecard is the model; the credit score is the number it produces for one applicant. Each characteristic "
         "(time in job, credit utilization, past late payments…) is split into ranges called <em>attributes</em>, and each attribute "
         "carries a number of points. Adding the points gives a score, and every score maps to odds of being a good customer and to a "
         f"{a('pd', 'probability of default (PD)')}. Because a credit officer can read the table and see why an applicant scored what "
         "they scored, the scorecard has been the standard format for application decisions for decades.</p>"),
        ("How a credit scorecard is built, step by step",
         GLC.ol([
             f"<strong>Define the target.</strong> Decide what a “bad” is, for example 90+ days past due within 12 months of opening. "
             f"{a('roll', 'Roll rates')} and {a('vintage', 'vintage curves')} help choose the definition and the performance window; the "
             f"{a('bad', 'bad rate')} of the sample follows from it.",
             "<strong>Build the sample.</strong> Take accounts opened over a stable period, keep an out-of-time window for validation and "
             f"exclude cases that do not belong (fraud, staff, deceased). Rejected applicants have no outcome; "
             f"{a('reject', 'reject inference')} estimates how they would have performed.",
             "<strong>Fine classing.</strong> Cut each variable into many small ranges (often 10 to 20) and look at the bad rate in each.",
             "<strong>Coarse classing.</strong> Merge neighboring ranges into a few attributes with enough cases, a clear risk order and a "
             "logical trend.",
             f"<strong>WoE and IV.</strong> Replace each attribute with its {a('woe', 'weight of evidence')}, ln(% of goods ÷ % of bads), "
             "and rank variables by information value: below 0.02 not useful, 0.02–0.1 weak, 0.1–0.3 medium, above 0.3 strong.",
             "<strong>Logistic regression.</strong> Fit the model on the WoE-transformed variables, usually with stepwise or regularized "
             f"selection, and drop variables with unexpected signs or strong correlation to avoid {a('overfit', 'overfitting')}.",
             "<strong>Scaling.</strong> Turn coefficients into points with the PDO formula below.",
             f"<strong>Validation.</strong> Check ranking with the {a('gini', 'Gini coefficient')} and the {a('ks', 'KS statistic')}, "
             f"check {a('calib', 'calibration')} (predicted vs observed bad rate by band) and repeat on the out-of-time sample.",
             f"<strong>Cutoff.</strong> Choose the approval score with {a('cutoff', 'cutoff optimization')}, weighing approval rate, bad "
             f"rate and profit, and review who changes decision with a {a('swap', 'swap set analysis')}.",
             f"<strong>Monitoring.</strong> Track the {a('psi', 'population stability index (PSI)')} of the score and of each variable, "
             f"and the bad rate by score band, to catch {a('drift', 'drift')} before it costs money.",
         ])),
        ("Points scaling with PDO",
         "<p>Scaling fixes two things: which score corresponds to which odds, and how many points double the odds (PDO, points to "
         "double the odds). The odds here are good : bad.</p>"
         + GLC.FORMULA.format("Score = Offset + Factor × ln(odds)<br>Factor = PDO ÷ ln(2)<br>"
                              "Offset = Target score − Factor × ln(target odds)")
         + f"<p><strong>Example (illustrative):</strong> with 600 points = odds of 50 : 1 and PDO = 20, Factor = 20 ÷ 0.6931 = {F} and "
           f"Offset = 600 − {F} × ln(50) = 600 − {F} × 3.912 = {O}. These are the same parameters used on the "
           f"{a('cutoff', 'credit cutoff optimization')} page. Every 20 points the odds double and the PD roughly halves:</p>"
         + _odds_table(GLC, "en", ["Score", "Odds good : bad", "Probability of default"])),
        ("Example: a points table for three variables (illustrative)",
         "<p>The logistic regression predicts ln(odds of bad) = α + Σ β<sub>i</sub> × WoE<sub>i</sub>. Since WoE is defined with goods "
         "in the numerator, the coefficients β are negative. To spread the intercept α evenly over the n variables, each attribute "
         "gets:</p>"
         + GLC.FORMULA.format("Points = −(WoE × β + α ÷ n) × Factor + Offset ÷ n")
         + f"<p>With α = −3.18 (a portfolio with about 4% bads), n = 3, Factor = {F} and Offset = {O}:</p>"
         + _points_table(GLC, "en", ["Variable", "Attribute", "WoE", "Coefficient β", "Points"])
         + f"<p>For utilization below 30%: −(0.70 × (−0.95) + (−3.18 ÷ 3)) × {F} + {O} ÷ 3 = 1.725 × {F} + 162.37 = "
           f"<strong>{util_lt30}</strong> points. An attribute with WoE = 0 (average risk) is worth 193 points, so a fully average "
           "applicant scores about 579, which is odds of 24 : 1, a PD near 4%: exactly the portfolio the intercept describes. "
           "Points are rounded to whole numbers, as on most production scorecards.</p>"),
        ("Example: from total score to odds and PD",
         "<p>Two illustrative applicants. Add the points, convert the score back to odds with the scaling formula and then to PD:</p>"
         + app_tbl
         + f"<p>Applicant A scores {A[2]}, above the 600 reference, so the odds are better than 50 : 1 and the PD is about "
           f"{_pct(A[5], 1, 'en')}. Applicant B scores {B[2]}: odds of {_f(B[4], 1, 'en')} : 1, a PD near {_pct(B[5], 0, 'en')}. "
           "The same table tells the credit officer why: short time in the job, high utilization and a recent late payment.</p>"),
        ("Application, behavioral and collections scorecards",
         GLC.table(["Type", "When it is used", "Typical data", "Decision it supports"], [
             ["Application", "At origination, for new applicants", "Application form, credit bureau, alternative data",
              "Approve or decline, limit, price"],
             ["Behavioral", "Monthly, for existing customers", "Payment history, utilization, balances, transactions",
              "Limit increases, renewals, cross-sell, early warning"],
             ["Collections", "Once an account is past due", "Days past due, contact history, promises to pay",
              f"Who to call first, which treatment ({a('collect', 'collections model')})"],
         ])
         + f"<p>For applicants with little credit history, {a('thin', 'thin-file scoring')} and "
           f"{a('alt', 'alternative data')} add the information the bureau lacks.</p>"),
        ("Scorecards vs machine learning models",
         GLC.table(["Criterion", "Points scorecard (logistic regression)", "Machine learning (e.g. gradient boosting)"], [
             ["Explainability", "Direct: each attribute has visible points", f"Needs tools such as {a('shap', 'SHAP values')} for reason codes"],
             ["Accuracy (ranking)", "Good with well-built bins; captures mostly linear effects",
              "Often higher, because it captures non-linear effects and interactions"],
             ["Regulatory acceptance", "Long track record with regulators and credit committees",
              "Accepted when documented, explained and monitored"],
             ["Data needs", "Works with modest samples", "Benefits from more records and more variables"],
             ["Implementation", "A points table that any system can apply", "Needs a scoring service or exported model"],
         ])
         + f"<p>Many lenders keep the scorecard as champion and test a machine learning challenger on the same data with "
           f"{a('champ', 'Champion–Challenger')}, then choose on ranking, stability, explainability and economic impact. Across 68 "
           f"models in 12 countries, adding alternative data raised the Gini by a median of 35% ({a('faq', 'see the FAQ')}).</p>"),
        ("How Thorcast.AI helps",
         how_helps.replace("</ul>", "<li>NORA prepares and checks the data; MJÖ explains the model in plain language and produces "
                                    "audit-ready reports.</li></ul>")),
    ]
    faq = list(old["FAQ"]) + [
        ("How is a scorecard score converted into a probability of default?",
         "Reverse the scaling: ln(odds) = (score − Offset) ÷ Factor, odds = e^ln(odds), and PD = 1 ÷ (1 + odds). With 600 points = 50:1 "
         "and PDO 20, a score of 600 means odds of 50 to 1 and a PD of about 2.0%."),
        ("How many variables does a credit scorecard have?",
         "Typically 8 to 15 characteristics, each with 3 to 8 attributes. Fewer variables make the scorecard easier to explain; more "
         "can add ranking power if they bring new information and stay stable."),
        ("How do you know a scorecard needs to be rebuilt?",
         "Monitor the population stability index of the score and its variables, and the Gini, KS and bad rate by band on recent "
         "vintages. A PSI above 0.25 or a sustained drop in Gini are the usual signals to recalibrate or redevelop."),
    ]
    more = [
        (LINKS["en"]["woe"], "Weight of evidence (WoE)"), (LINKS["en"]["gini"], "Gini coefficient"),
        (LINKS["en"]["ks"], "KS statistic"), (LINKS["en"]["psi"], "Population stability index (PSI)"),
        (LINKS["en"]["cutoff"], "Credit cutoff optimization"), (LINKS["en"]["swap"], "Swap set analysis"),
        (LINKS["en"]["reject"], "Reject inference"), (LINKS["en"]["bad"], "Bad rate"),
        (LINKS["en"]["calib"], "Model calibration"), (LINKS["en"]["pd"], "Probability of default (PD)"),
        (LINKS["en"]["collect"], "Collections model"), (LINKS["en"]["glossary"], "Full glossary"),
    ]
    return dict(
        TITLE="Credit Scorecard: How It Works, Points and Example",
        H1="Credit scorecard: how it works, points scaling and a worked example",
        DESC="Credit scorecard explained: how it is built step by step (WoE, logistic regression, Gini, KS, cutoff), PDO points "
             "scaling formula, a points table example and scorecard vs machine learning.",
        SHORT="A credit scorecard is a statistical model that gives points to each characteristic of an applicant and adds them "
              "into a score that ranks the risk of default. Each score maps to odds of being a good customer, so lenders can read, "
              "explain and apply it easily. Most scorecards are built with logistic regression on binned variables and scaled "
              "with points to double the odds (PDO).",
        SECTIONS=sections, FAQ=faq, MORE=more, MODIFIED=MODIFIED,
    )


def _es(GLC, old):
    a = lambda k, t: _a("es", k, t)
    F = _f(FACTOR, 2, "es"); O = _f(OFFSET, 2, "es")
    util_lt30 = _points(-0.95, 0.70)
    app_tbl, data = _applicant_table(GLC, "es", ["", "Solicitante A", "Solicitante B"],
                                     ["Puntaje total", "ln(chances) = (Puntaje − Offset) ÷ Factor", "Chances bueno : malo",
                                      "PD = 1 ÷ (1 + chances)"])
    A, B = data["A"], data["B"]
    how_helps = old["SECTIONS"][-1][1]
    sections = [
        ("¿Qué es un scorecard de crédito?",
         "<p>El scorecard de crédito es el modelo; el score o puntaje es el número que entrega para cada solicitante. Cada "
         "característica (antigüedad laboral, uso de cupos, atrasos pasados…) se divide en tramos llamados <em>atributos</em>, y cada "
         "atributo vale una cantidad de puntos. La suma da el puntaje, y cada puntaje equivale a unas chances de ser buen cliente y a "
         f"una {a('pd', 'probabilidad de incumplimiento (PD)')}. Como un analista de crédito puede leer la tabla y ver por qué alguien "
         "obtuvo su puntaje, el scorecard es desde hace décadas el formato estándar para decidir solicitudes.</p>"),
        ("Cómo se construye un scorecard de crédito, paso a paso",
         GLC.ol([
             "<strong>Definir el objetivo.</strong> Decidir qué es un “malo”, por ejemplo 90 días o más de mora dentro de los 12 meses "
             f"desde el otorgamiento. Las {a('roll', 'tasas de rodamiento')} y las {a('vintage', 'cosechas')} ayudan a elegir la "
             f"definición y la ventana de desempeño; de ahí sale la {a('bad', 'tasa de malos')} de la muestra.",
             "<strong>Armar la muestra.</strong> Tomar operaciones de un período estable, reservar una ventana fuera de tiempo para "
             "validar y excluir casos que no corresponden (fraude, empleados, fallecidos). Los rechazados no tienen desempeño; la "
             f"{a('reject', 'inferencia de rechazados')} estima cómo se habrían comportado.",
             "<strong>Agrupación fina.</strong> Cortar cada variable en muchos tramos pequeños (a menudo 10 a 20) y mirar la tasa de "
             "malos en cada uno.",
             "<strong>Agrupación gruesa.</strong> Unir tramos vecinos en pocos atributos, con casos suficientes, un orden de riesgo claro "
             "y una tendencia lógica.",
             f"<strong>WoE e IV.</strong> Reemplazar cada atributo por su {a('woe', 'peso de la evidencia')}, ln(% de buenos ÷ % de "
             "malos), y ordenar las variables por valor de información: bajo 0,02 no sirve, 0,02–0,1 débil, 0,1–0,3 medio, sobre 0,3 "
             "fuerte.",
             "<strong>Regresión logística.</strong> Ajustar el modelo sobre las variables transformadas a WoE, con selección paso a paso "
             "o regularizada, y descartar variables con signos inesperados o muy correlacionadas para evitar el "
             f"{a('overfit', 'sobreajuste')}.",
             "<strong>Escalamiento.</strong> Convertir los coeficientes en puntos con la fórmula de PDO que sigue.",
             f"<strong>Validación.</strong> Revisar el ordenamiento con el {a('gini', 'coeficiente de Gini')} y el "
             f"{a('ks', 'estadístico KS')}, revisar la {a('calib', 'calibración')} (tasa de malos predicha vs observada por tramo) y "
             "repetir en la muestra fuera de tiempo.",
             f"<strong>Punto de corte.</strong> Elegir el puntaje de aprobación con la {a('cutoff', 'optimización del punto de corte')}, "
             "equilibrando aprobación, tasa de malos y rentabilidad, y revisar quién cambia de decisión con un "
             f"{a('swap', 'análisis swap set')}.",
             f"<strong>Monitoreo.</strong> Seguir el {a('psi', 'índice de estabilidad poblacional (PSI)')} del puntaje y de cada "
             f"variable, y la tasa de malos por tramo, para detectar la {a('drift', 'deriva')} antes de que cueste dinero.",
         ])),
        ("Escalamiento de puntos con PDO",
         "<p>El escalamiento fija dos cosas: qué puntaje corresponde a qué chances, y cuántos puntos duplican las chances (PDO, "
         "<em>points to double the odds</em>). Las chances se expresan como buenos : malos.</p>"
         + GLC.FORMULA.format("Puntaje = Offset + Factor × ln(chances)<br>Factor = PDO ÷ ln(2)<br>"
                              "Offset = Puntaje objetivo − Factor × ln(chances objetivo)")
         + f"<p><strong>Ejemplo (ilustrativo):</strong> con 600 puntos = chances de 50 : 1 y PDO = 20, Factor = 20 ÷ 0,6931 = {F} y "
           f"Offset = 600 − {F} × ln(50) = 600 − {F} × 3,912 = {O}. Son los mismos parámetros de la página de "
           f"{a('cutoff', 'optimización del punto de corte')}. Cada 20 puntos las chances se duplican y la PD cae a cerca de la "
           "mitad:</p>"
         + _odds_table(GLC, "es", ["Puntaje", "Chances bueno : malo", "Probabilidad de incumplimiento"])),
        ("Ejemplo: tabla de puntos con tres variables (ilustrativo)",
         "<p>La regresión logística predice ln(chances de malo) = α + Σ β<sub>i</sub> × WoE<sub>i</sub>. Como el WoE pone a los "
         "buenos en el numerador, los coeficientes β son negativos. Para repartir el intercepto α en partes iguales entre las n "
         "variables, cada atributo recibe:</p>"
         + GLC.FORMULA.format("Puntos = −(WoE × β + α ÷ n) × Factor + Offset ÷ n")
         + f"<p>Con α = −3,18 (una cartera con cerca de 4 % de malos), n = 3, Factor = {F} y Offset = {O}:</p>"
         + _points_table(GLC, "es", ["Variable", "Atributo", "WoE", "Coeficiente β", "Puntos"])
         + f"<p>Para uso de cupos bajo 30 %: −(0,70 × (−0,95) + (−3,18 ÷ 3)) × {F} + {O} ÷ 3 = 1,725 × {F} + 162,37 = "
           f"<strong>{util_lt30}</strong> puntos. Un atributo con WoE = 0 (riesgo promedio) vale 193 puntos, así que un solicitante "
           "promedio en todo suma cerca de 579: chances de 24 : 1, una PD cercana a 4 %, justo la cartera que describe el intercepto. "
           "Los puntos se redondean a enteros, como en la mayoría de los scorecards en producción.</p>"),
        ("Ejemplo: del puntaje total a chances y PD",
         "<p>Dos solicitantes ilustrativos. Se suman los puntos, el puntaje se vuelve a convertir en chances con la fórmula de "
         "escalamiento y luego en PD:</p>"
         + app_tbl
         + f"<p>El solicitante A suma {A[2]}, sobre la referencia de 600, así que sus chances superan 50 : 1 y su PD es cerca de "
           f"{_pct(A[5], 1, 'es')}. El solicitante B suma {B[2]}: chances de {_f(B[4], 1, 'es')} : 1, una PD cercana a "
           f"{_pct(B[5], 0, 'es')}. La misma tabla le muestra al analista el porqué: poca antigüedad laboral, uso alto de cupos y un "
           "atraso reciente.</p>"),
        ("Scorecards de originación, comportamiento y cobranza",
         GLC.table(["Tipo", "Cuándo se usa", "Datos típicos", "Decisión que apoya"], [
             ["Originación (application)", "Al otorgar, para solicitantes nuevos", "Solicitud, buró de crédito, datos alternativos",
              "Aprobar o rechazar, cupo, precio"],
             ["Comportamiento (behavioral)", "Mensual, para clientes vigentes", "Historial de pagos, uso de cupos, saldos, transacciones",
              "Aumentos de cupo, renovaciones, venta cruzada, alerta temprana"],
             ["Cobranza (collections)", "Cuando la cuenta entra en mora", "Días de mora, historial de contacto, promesas de pago",
              f"A quién llamar primero y con qué gestión ({a('collect', 'modelo de cobranza')})"],
         ])
         + f"<p>Para solicitantes con poco historial, el {a('thin', 'scoring sin historial crediticio')} y los "
           f"{a('alt', 'datos alternativos')} aportan la información que el buró no tiene.</p>"),
        ("Scorecard vs modelos de machine learning",
         GLC.table(["Criterio", "Scorecard de puntos (regresión logística)", "Machine learning (p. ej. gradient boosting)"], [
             ["Explicabilidad", "Directa: cada atributo tiene puntos visibles",
              f"Requiere herramientas como los {a('shap', 'valores SHAP')} para dar motivos"],
             ["Precisión (ordenamiento)", "Buena con tramos bien hechos; capta sobre todo efectos lineales",
              "Suele ser mayor, porque capta efectos no lineales e interacciones"],
             ["Aceptación regulatoria", "Larga trayectoria con reguladores y comités de crédito",
              "Aceptado cuando está documentado, explicado y monitoreado"],
             ["Necesidad de datos", "Funciona con muestras moderadas", "Aprovecha más registros y más variables"],
             ["Implementación", "Una tabla de puntos que cualquier sistema aplica", "Requiere un servicio de scoring o un modelo exportado"],
         ])
         + "<p>Muchos prestamistas mantienen el scorecard como campeón y prueban un retador de machine learning sobre los mismos "
           f"datos con {a('champ', 'Champion–Challenger')}, y eligen por ordenamiento, estabilidad, explicabilidad e impacto económico. "
           "En 68 modelos de 12 países, sumar datos alternativos subió el Gini en una mediana de 35 % "
           f"({a('faq', 'ver preguntas frecuentes')}).</p>"),
        ("Cómo ayuda Thorcast.AI",
         how_helps.replace("</ul>", "<li>NORA prepara y revisa los datos; MJÖ explica el modelo en lenguaje simple y genera reportes "
                                    "listos para auditoría.</li></ul>")),
    ]
    faq = list(old["FAQ"]) + [
        ("¿Cómo se convierte el puntaje de un scorecard en probabilidad de incumplimiento?",
         "Se invierte el escalamiento: ln(chances) = (puntaje − Offset) ÷ Factor, chances = e^ln(chances) y PD = 1 ÷ (1 + chances). "
         "Con 600 puntos = 50:1 y PDO 20, un puntaje de 600 equivale a chances de 50 a 1 y una PD cercana a 2,0 %."),
        ("¿Cuántas variables tiene un scorecard de crédito?",
         "Normalmente entre 8 y 15 características, cada una con 3 a 8 atributos. Menos variables lo hacen más fácil de explicar; más "
         "variables suman poder de ordenamiento si aportan información nueva y se mantienen estables."),
        ("¿Cómo saber si hay que reconstruir un scorecard?",
         "Se monitorea el índice de estabilidad poblacional del puntaje y de sus variables, y el Gini, el KS y la tasa de malos por "
         "tramo en las cosechas recientes. Un PSI sobre 0,25 o una caída sostenida del Gini son las señales habituales para "
         "recalibrar o redesarrollar."),
    ]
    more = [
        (LINKS["es"]["woe"], "Peso de la evidencia (WoE)"), (LINKS["es"]["gini"], "Coeficiente de Gini"),
        (LINKS["es"]["ks"], "Estadístico KS"), (LINKS["es"]["psi"], "Índice de estabilidad poblacional (PSI)"),
        (LINKS["es"]["cutoff"], "Optimización del punto de corte"), (LINKS["es"]["swap"], "Análisis swap set"),
        (LINKS["es"]["reject"], "Inferencia de rechazados"), (LINKS["es"]["bad"], "Tasa de malos"),
        (LINKS["es"]["calib"], "Calibración de modelos"), (LINKS["es"]["pd"], "Probabilidad de incumplimiento (PD)"),
        (LINKS["es"]["collect"], "Modelo de cobranza"), (LINKS["es"]["glossary"], "Glosario completo"),
    ]
    return dict(
        TITLE="Scorecard de crédito: cómo funciona, puntos y ejemplo",
        H1="Scorecard de crédito: cómo funciona, escalamiento de puntos y un ejemplo resuelto",
        DESC="Scorecard de crédito explicado: cómo se construye paso a paso (WoE, regresión logística, Gini, KS, punto de corte), "
             "fórmula de puntos con PDO, una tabla de puntos de ejemplo y scorecard vs machine learning.",
        SHORT="Un scorecard de crédito es un modelo estadístico que asigna puntos a cada característica de un solicitante y los suma "
              "en un puntaje que ordena el riesgo de incumplimiento. Cada puntaje corresponde a unas chances de ser buen cliente, "
              "así el prestamista puede leerlo, explicarlo y aplicarlo con facilidad. La mayoría se construye con regresión "
              "logística sobre variables agrupadas en tramos y se escala con puntos para duplicar las chances (PDO).",
        SECTIONS=sections, FAQ=faq, MORE=more, MODIFIED=MODIFIED,
    )


def _pt(GLC, old):
    a = lambda k, t: _a("pt", k, t)
    F = _f(FACTOR, 2, "pt"); O = _f(OFFSET, 2, "pt")
    util_lt30 = _points(-0.95, 0.70)
    app_tbl, data = _applicant_table(GLC, "pt", ["", "Proponente A", "Proponente B"],
                                     ["Pontuação total", "ln(chances) = (Pontuação − Offset) ÷ Fator", "Chances bom : mau",
                                      "PD = 1 ÷ (1 + chances)"])
    A, B = data["A"], data["B"]
    how_helps = old["SECTIONS"][-1][1]
    sections = [
        ("O que é um scorecard de crédito?",
         "<p>O scorecard de crédito é o modelo; o score, ou pontuação, é o número que ele gera para cada proponente. Cada "
         "característica (tempo no emprego, uso dos limites, atrasos passados…) é dividida em faixas chamadas <em>atributos</em>, e "
         "cada atributo vale um número de pontos. A soma dá a pontuação, e cada pontuação corresponde a chances de ser bom cliente e a "
         f"uma {a('pd', 'probabilidade de inadimplência (PD)')}. Como o analista de crédito consegue ler a tabela e entender por que "
         "alguém obteve aquela pontuação, o scorecard é há décadas o formato padrão para decidir propostas.</p>"),
        ("Como um scorecard de crédito é construído, passo a passo",
         GLC.ol([
             "<strong>Definir o alvo.</strong> Decidir o que é um “mau”, por exemplo 90 dias ou mais de atraso nos 12 meses após a "
             f"concessão. A {a('roll', 'taxa de rolagem')} e as {a('vintage', 'safras')} ajudam a escolher a definição e a janela de "
             f"desempenho; dela sai a {a('bad', 'taxa de maus')} da amostra.",
             "<strong>Montar a amostra.</strong> Pegar contratos de um período estável, reservar uma janela fora do tempo para validar e "
             "excluir casos que não pertencem (fraude, funcionários, falecidos). Os rejeitados não têm desempenho; a "
             f"{a('reject', 'inferência de rejeitados')} estima como teriam se comportado.",
             "<strong>Agrupamento fino.</strong> Cortar cada variável em muitas faixas pequenas (muitas vezes 10 a 20) e olhar a taxa de "
             "maus em cada uma.",
             "<strong>Agrupamento grosso.</strong> Juntar faixas vizinhas em poucos atributos, com casos suficientes, uma ordem de risco "
             "clara e uma tendência lógica.",
             f"<strong>WoE e IV.</strong> Substituir cada atributo pelo seu {a('woe', 'peso da evidência')}, ln(% de bons ÷ % de "
             "maus), e ordenar as variáveis pelo valor da informação: abaixo de 0,02 não serve, 0,02–0,1 fraca, 0,1–0,3 média, acima "
             "de 0,3 forte.",
             "<strong>Regressão logística.</strong> Ajustar o modelo sobre as variáveis transformadas em WoE, com seleção stepwise ou "
             "regularizada, e descartar variáveis com sinais inesperados ou muito correlacionadas para evitar "
             f"{a('overfit', 'overfitting')}.",
             "<strong>Escalonamento.</strong> Transformar os coeficientes em pontos com a fórmula de PDO abaixo.",
             f"<strong>Validação.</strong> Verificar a ordenação com o {a('gini', 'coeficiente de Gini')} e a "
             f"{a('ks', 'estatística KS')}, verificar a {a('calib', 'calibração')} (taxa de maus prevista vs observada por faixa) e "
             "repetir na amostra fora do tempo.",
             f"<strong>Ponto de corte.</strong> Escolher a pontuação de aprovação com a {a('cutoff', 'otimização do ponto de corte')}, "
             "equilibrando aprovação, taxa de maus e rentabilidade, e revisar quem muda de decisão com uma "
             f"{a('swap', 'análise swap set')}.",
             f"<strong>Monitoramento.</strong> Acompanhar o {a('psi', 'índice de estabilidade populacional (PSI)')} da pontuação e de "
             f"cada variável, e a taxa de maus por faixa, para detectar a {a('drift', 'deriva')} antes que custe dinheiro.",
         ])),
        ("Escalonamento de pontos com PDO",
         "<p>O escalonamento fixa duas coisas: qual pontuação corresponde a quais chances, e quantos pontos dobram as chances (PDO, "
         "<em>points to double the odds</em>). As chances são expressas como bons : maus.</p>"
         + GLC.FORMULA.format("Pontuação = Offset + Fator × ln(chances)<br>Fator = PDO ÷ ln(2)<br>"
                              "Offset = Pontuação-alvo − Fator × ln(chances-alvo)")
         + f"<p><strong>Exemplo (ilustrativo):</strong> com 600 pontos = chances de 50 : 1 e PDO = 20, Fator = 20 ÷ 0,6931 = {F} e "
           f"Offset = 600 − {F} × ln(50) = 600 − {F} × 3,912 = {O}. São os mesmos parâmetros da página de "
           f"{a('cutoff', 'otimização do ponto de corte')}. A cada 20 pontos as chances dobram e a PD cai para cerca da metade:</p>"
         + _odds_table(GLC, "pt", ["Pontuação", "Chances bom : mau", "Probabilidade de inadimplência"])),
        ("Exemplo: tabela de pontos com três variáveis (ilustrativo)",
         "<p>A regressão logística prevê ln(chances de mau) = α + Σ β<sub>i</sub> × WoE<sub>i</sub>. Como o WoE coloca os bons no "
         "numerador, os coeficientes β são negativos. Para dividir o intercepto α igualmente entre as n variáveis, cada atributo "
         "recebe:</p>"
         + GLC.FORMULA.format("Pontos = −(WoE × β + α ÷ n) × Fator + Offset ÷ n")
         + f"<p>Com α = −3,18 (uma carteira com cerca de 4% de maus), n = 3, Fator = {F} e Offset = {O}:</p>"
         + _points_table(GLC, "pt", ["Variável", "Atributo", "WoE", "Coeficiente β", "Pontos"])
         + f"<p>Para uso dos limites abaixo de 30%: −(0,70 × (−0,95) + (−3,18 ÷ 3)) × {F} + {O} ÷ 3 = 1,725 × {F} + 162,37 = "
           f"<strong>{util_lt30}</strong> pontos. Um atributo com WoE = 0 (risco médio) vale 193 pontos, então um proponente médio "
           "em tudo soma cerca de 579: chances de 24 : 1, uma PD perto de 4%, exatamente a carteira que o intercepto descreve. Os "
           "pontos são arredondados para inteiros, como na maioria dos scorecards em produção.</p>"),
        ("Exemplo: da pontuação total às chances e à PD",
         "<p>Dois proponentes ilustrativos. Somam-se os pontos, a pontuação volta a ser chances com a fórmula de escalonamento e "
         "depois PD:</p>"
         + app_tbl
         + f"<p>O proponente A soma {A[2]}, acima da referência de 600, então suas chances passam de 50 : 1 e a PD fica em cerca de "
           f"{_pct(A[5], 1, 'pt')}. O proponente B soma {B[2]}: chances de {_f(B[4], 1, 'pt')} : 1, uma PD perto de "
           f"{_pct(B[5], 0, 'pt')}. A mesma tabela mostra ao analista o porquê: pouco tempo no emprego, uso alto dos limites e um "
           "atraso recente.</p>"),
        ("Scorecards de concessão, comportamento e cobrança",
         GLC.table(["Tipo", "Quando é usado", "Dados típicos", "Decisão que apoia"], [
             ["Concessão (application)", "Na originação, para novos proponentes", "Proposta, bureau de crédito, dados alternativos",
              "Aprovar ou recusar, limite, preço"],
             ["Comportamento (behavioral)", "Mensal, para clientes ativos", "Histórico de pagamentos, uso dos limites, saldos, transações",
              "Aumento de limite, renovações, venda cruzada, alerta precoce"],
             ["Cobrança (collections)", "Quando a conta entra em atraso", "Dias de atraso, histórico de contato, promessas de pagamento",
              f"Quem acionar primeiro e com qual tratamento ({a('collect', 'modelo de cobrança')})"],
         ])
         + f"<p>Para proponentes com pouco histórico, o {a('thin', 'score para clientes sem histórico')} e os "
           f"{a('alt', 'dados alternativos')} trazem a informação que o bureau não tem.</p>"),
        ("Scorecard vs modelos de machine learning",
         GLC.table(["Critério", "Scorecard de pontos (regressão logística)", "Machine learning (ex.: gradient boosting)"], [
             ["Explicabilidade", "Direta: cada atributo tem pontos visíveis",
              f"Precisa de ferramentas como os {a('shap', 'valores SHAP')} para dar motivos"],
             ["Precisão (ordenação)", "Boa com faixas bem construídas; capta sobretudo efeitos lineares",
              "Costuma ser maior, porque capta efeitos não lineares e interações"],
             ["Aceitação regulatória", "Longo histórico com reguladores e comitês de crédito",
              "Aceito quando documentado, explicado e monitorado"],
             ["Necessidade de dados", "Funciona com amostras moderadas", "Aproveita mais registros e mais variáveis"],
             ["Implementação", "Uma tabela de pontos que qualquer sistema aplica", "Precisa de um serviço de scoring ou modelo exportado"],
         ])
         + "<p>Muitos credores mantêm o scorecard como campeão e testam um desafiante de machine learning nos mesmos dados com "
           f"{a('champ', 'Champion–Challenger')}, escolhendo por ordenação, estabilidade, explicabilidade e impacto econômico. Em 68 "
           f"modelos de 12 países, somar dados alternativos elevou o Gini em uma mediana de 35% ({a('faq', 'ver perguntas frequentes')}).</p>"),
        ("Como a Thorcast.AI ajuda",
         how_helps.replace("</ul>", "<li>A NORA prepara e revisa os dados; o MJÖ explica o modelo em linguagem simples e gera "
                                    "relatórios prontos para auditoria.</li></ul>")),
    ]
    faq = list(old["FAQ"]) + [
        ("Como a pontuação de um scorecard vira probabilidade de inadimplência?",
         "Inverte-se o escalonamento: ln(chances) = (pontuação − Offset) ÷ Fator, chances = e^ln(chances) e PD = 1 ÷ (1 + chances). "
         "Com 600 pontos = 50:1 e PDO 20, uma pontuação de 600 equivale a chances de 50 para 1 e PD de cerca de 2,0%."),
        ("Quantas variáveis tem um scorecard de crédito?",
         "Normalmente de 8 a 15 características, cada uma com 3 a 8 atributos. Menos variáveis deixam o scorecard mais fácil de "
         "explicar; mais variáveis somam poder de ordenação se trazem informação nova e se mantêm estáveis."),
        ("Como saber se um scorecard precisa ser reconstruído?",
         "Monitore o índice de estabilidade populacional da pontuação e das variáveis, e o Gini, o KS e a taxa de maus por faixa nas "
         "safras recentes. PSI acima de 0,25 ou queda sustentada do Gini são os sinais habituais para recalibrar ou redesenvolver."),
    ]
    more = [
        (LINKS["pt"]["woe"], "Peso da evidência (WoE)"), (LINKS["pt"]["gini"], "Coeficiente de Gini"),
        (LINKS["pt"]["ks"], "Estatística KS"), (LINKS["pt"]["psi"], "Índice de estabilidade populacional (PSI)"),
        (LINKS["pt"]["cutoff"], "Otimização do ponto de corte"), (LINKS["pt"]["swap"], "Análise swap set"),
        (LINKS["pt"]["reject"], "Inferência de rejeitados"), (LINKS["pt"]["bad"], "Taxa de maus"),
        (LINKS["pt"]["calib"], "Calibração de modelos"), (LINKS["pt"]["pd"], "Probabilidade de inadimplência (PD)"),
        (LINKS["pt"]["collect"], "Modelo de cobrança"), (LINKS["pt"]["glossary"], "Glossário completo"),
    ]
    return dict(
        TITLE="Scorecard de crédito: como funciona, pontos e exemplo",
        H1="Scorecard de crédito: como funciona, escalonamento de pontos e um exemplo resolvido",
        DESC="Scorecard de crédito explicado: como é construído passo a passo (WoE, regressão logística, Gini, KS, ponto de corte), "
             "fórmula de pontos com PDO, uma tabela de pontos de exemplo e scorecard vs machine learning.",
        SHORT="Um scorecard de crédito é um modelo estatístico que atribui pontos a cada característica de um proponente e os soma "
              "em uma pontuação que ordena o risco de inadimplência. Cada pontuação corresponde a chances de ser bom cliente, então "
              "o credor pode lê-la, explicá-la e aplicá-la com facilidade. A maioria é construída com regressão logística sobre "
              "variáveis agrupadas em faixas e escalada com pontos para dobrar as chances (PDO).",
        SECTIONS=sections, FAQ=faq, MORE=more, MODIFIED=MODIFIED,
    )


def apply(GLC, TOPICS):
    S = GLC.SCORECARD
    for lang, fn in (("en", _en), ("es", _es), ("pt", _pt)):
        S[lang].update(fn(GLC, S[lang]))
