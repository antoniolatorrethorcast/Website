"""Phase-2 SEO content: KS statistic and model calibration glossary pages (EN/ES/PT).

apply(GLC, TOPICS) mutates GLC.KS and GLC.CALIB in place.
"""
import html
from decimal import Decimal, ROUND_HALF_UP

MODIFIED = "2026-12-14"

PRE = ('<pre style="font-family:ui-monospace,Menlo,monospace;font-size:13px;line-height:1.5;background:var(--bg-card);'
       'border:1px solid var(--border-dark);border-radius:10px;padding:14px 16px;color:var(--text-white);'
       'overflow-x:auto;white-space:pre"><code>{}</code></pre>')

CODE = '''import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

def ks_table(df, score="score", bad="bad", n=10):
    """KS by decile. score: higher = riskier (e.g. a PD). bad: 1 = bad, 0 = good."""
    rank = df[score].rank(method="first", ascending=False)
    d = df.assign(band=pd.qcut(rank, n, labels=False) + 1)   # band 1 = riskiest
    t = d.groupby("band")[bad].agg(bads="sum", total="count")
    t["goods"] = t["total"] - t["bads"]
    t["cum_bads"] = t["bads"].cumsum() / t["bads"].sum()
    t["cum_goods"] = t["goods"].cumsum() / t["goods"].sum()
    t["ks"] = (t["cum_bads"] - t["cum_goods"]).abs()
    return t, 100 * t["ks"].max()

def ks_stat(score, bad):
    # record-level KS: same value as the decile table without the binning
    return 100 * ks_2samp(score[bad == 1], score[bad == 0]).statistic

def bootstrap_ks_diff(score_new, score_old, bad, n_boot=1000, seed=42):
    """95% interval for KS(new) - KS(old), resampling the same records."""
    rng = np.random.default_rng(seed)
    n = len(bad)
    diffs = []
    for _ in range(n_boot):
        i = rng.integers(0, n, n)
        diffs.append(ks_stat(score_new[i], bad[i]) - ks_stat(score_old[i], bad[i]))
    return np.percentile(diffs, [2.5, 97.5])
'''

# Illustrative decile data: 10,000 applicants, 1,000 per decile, 800 bads in total (riskiest first).
BADS = [250, 165, 115, 78, 58, 44, 33, 25, 18, 14]


def _r1(x):
    return Decimal(str(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def _num(x, lang, pct=False):
    """Format number; x is int or Decimal. pct adds % sign with the site's spacing per language."""
    if isinstance(x, int):
        s = f"{x:,}"
        if lang != "en":
            s = s.replace(",", ".")
    else:
        s = f"{x}"
        if lang != "en":
            s = s.replace(".", ",")
    if pct:
        s += " %" if lang == "es" else "%"
    return s


def _decile_rows(lang):
    total_b = sum(BADS)
    goods = [1000 - b for b in BADS]
    total_g = sum(goods)
    cb = cg = 0
    rows, kss = [], []
    for i, (b, g) in enumerate(zip(BADS, goods), 1):
        cb += b
        cg += g
        pb = _r1(100 * cb / total_b)
        pg = _r1(100 * cg / total_g)
        ks = _r1(100 * cb / total_b - 100 * cg / total_g)  # from unrounded shares (matches the calculator)
        kss.append(ks)
        rows.append([str(i), _num(g, lang), _num(b, lang), _num(_r1(b / 10), lang, True),
                     _num(pb, lang, True), _num(pg, lang, True), ks])
    best = max(kss)
    assert kss.count(best) == 1
    out = []
    for r in rows:
        ks = r[-1]
        cell = _num(ks, lang, True)
        out.append(r[:-1] + [f"<strong>{cell}</strong>" if ks == best else cell])
    return out, best


def _code():
    return PRE.format(html.escape(CODE.rstrip("\n"), quote=False))


def _ks(GLC):
    T, F, ul, ol = GLC.table, GLC.FORMULA, GLC.ul, GLC.ol
    out = {}

    # ---------------- EN ----------------
    rows, best = _decile_rows("en")
    en = dict(
        TITLE="KS Statistic in Credit Scoring: Formula and Example",
        H1="KS statistic in credit scoring (Kolmogorov–Smirnov)",
        DESC=("The KS statistic in credit scoring: formula, a 10-decile worked example, what a good KS is for "
              "application and behavior scorecards, KS vs Gini vs AUC, Python code and a bootstrap test."),
        SHORT=("The KS statistic in credit scoring (Kolmogorov–Smirnov) is the maximum distance between the "
               "cumulative distribution of bad customers and that of good customers across the score. The larger "
               "the gap, the better the score separates them; it is usually reported from 0 to 100."),
        SECTIONS=[
            ("How to calculate the KS statistic",
             F.format("KS = max over score bands | cumulative % of bads − cumulative % of goods | × 100")
             + "<p>The KS comes from the two-sample Kolmogorov–Smirnov test: it compares the score distribution of "
               "bads with the score distribution of goods. In credit scoring it is usually computed in four steps:</p>"
             + ol(["Sort the population from the riskiest score to the safest.",
                   "Cut it into bands, typically deciles (or keep every record for the exact value).",
                   "In each band, accumulate the share of all bads and the share of all goods seen so far.",
                   "Take the absolute difference band by band; the KS is the largest one."])
             + "<p>The KS is a property of the ranking only. Any monotonic transformation of the score, such as "
               "scaling it to points or <a href=\"model-calibration.html\">recalibrating</a> the probabilities, "
               "leaves it unchanged.</p>"),
            ("Worked example: KS by decile (illustrative figures)",
             "<p>10,000 applicants, 1,000 per decile, 800 of them bad (an overall "
             "<a href=\"bad-rate.html\">bad rate</a> of 8%). Decile 1 holds the riskiest scores.</p>"
             + T(["Decile", "Goods", "Bads", "Bad rate", "Cum. % bads", "Cum. % goods", "KS"], rows)
             + f"<p>The maximum gap is <strong>{best} points</strong>, after decile 3: the riskiest 30% of applicants "
               "hold 66.3% of the bads and only 26.8% of the goods. Decile 4 is close behind (39.1), which is normal: "
               "the KS curve is usually flat around its peak. The same table gives an AUC of 0.755 and a Gini of 0.51.</p>"
               "<p>The KS point is a useful first reference for a cutoff, but the final cutoff should come from the "
               "economics of each band; see <a href=\"credit-cutoff-optimization.html\">credit cutoff optimization</a>.</p>"),
            ("What is a good KS?",
             "<p>There is no universal threshold, because KS depends on the product, the population and how the "
             "bad definition was built. These ranges are common rules of thumb, not regulatory limits:</p>"
             + T(["Model type", "Typical KS (rule of thumb)", "Why"],
                 [["Application scorecard (new applicants)", "25 to 45", "Less information about the customer, often thin files"],
                  ["Application scorecard with bureau data", "35 to 50", "Repayment history adds strong signals"],
                  ["Behavior scorecard (existing customers)", "40 to 65", "Months of internal payment behavior"],
                  ["Collections / early delinquency", "45 to 70", "The event is close in time and already partly visible"]])
             + T(["KS", "Usual reading"],
                 [["Below 20", "Weak separation"], ["20 to 40", "Acceptable to good"],
                  ["40 to 60", "Very good"], ["Above 60 in an application model", "Unusually high: check for leakage"]])
             + "<p>Compare KS on the same population, period and bad definition. A KS that falls in monitoring, or a "
               "challenger with a higher KS, is more meaningful than the absolute value.</p>"),
            ("KS vs Gini vs AUC",
             T(["", "KS", "AUC", "Gini"],
               [["What it measures", "Largest gap between cumulative bads and goods", "Probability that a random bad scores riskier than a random good", "Separation over the whole score"],
                ["Range", "0 to 100", "0.5 (random) to 1", "0 (random) to 1"],
                ["Formula", "max |F<sub>bad</sub> − F<sub>good</sub>|", "Area under the ROC curve", "2 × AUC − 1"],
                ["Looks at", "One point of the score", "The whole ranking", "The whole ranking"],
                ["Example above", f"{best}", "0.755", "0.51"],
                ["Best for", "Locating where separation peaks; quick monitoring", "Comparing models", "Credit reporting and model comparison"]])
             + "<p>Gini and AUC are exact transformations of each other; KS is not. Two models with the same Gini can "
               "have different KS if one separates better in the middle of the score and the other in the tails. "
               "Report the three, as in a <a href=\"swap-set-analysis.html\">swap set analysis</a> or a champion–challenger review.</p>"),
            ("Calculating KS in Python",
             "<p>A decile table with pandas, the record-level KS with <code>scipy.stats.ks_2samp</code>, and the "
             "bootstrap used in the next section:</p>" + _code()
             + "<p>The decile KS is slightly lower than the record-level KS because binning hides part of the gap.</p>"),
            ("Did KS change significantly? A bootstrap test",
             "<p>A KS of 39 in development and 36 in monitoring may just be noise, especially with few bads. "
             "The p-value of <code>ks_2samp</code> does not answer that question: it only tests whether goods and bads "
             "have different score distributions. To test a change in KS:</p>"
             + ol(["Resample the records with replacement (1,000 times or more).",
                   "Compute the KS on each resample; for two models, compute both on the same resample and keep the difference.",
                   "Take the 2.5th and 97.5th percentiles as a 95% interval.",
                   "If the interval of the difference excludes zero, the change is unlikely to be noise."])
             + "<p>For two different periods, bootstrap each sample separately and compare the intervals. With "
               "<a href=\"reject-inference-analysis.html\">reject inference</a>, measure KS on the accepted, known-outcome "
               "population, so that the comparison is not distorted by inferred labels.</p>"),
            ("How Thorcast.AI helps",
             ul(["Every model comes with Gini, KS and ROC on test data, plus plain-language explanations from MJÖ.",
                 "Model Monitoring compares observed KS with the modeling value, alongside the score PSI.",
                 "Champion–Challenger reports AUC, Gini and KS for both models on the same records, with the economic impact.",
                 "The Data Enrichment Network adds 261 signals; across 68 models in 12 countries, alternative data raised "
                 "Gini by a median of 35% (<a href=\"faq.html#gini-uplift\">see the FAQ</a>)."])),
        ],
        FAQ=[
            ("What is the KS statistic in credit scoring?",
             "It is the maximum distance between the cumulative distributions of bad and good customers across the score. It shows how well the score separates the two groups at its best point, on a scale from 0 to 100."),
            ("What is a good KS for a credit scorecard?",
             "As a rule of thumb, application scorecards usually land between 25 and 45 (higher with bureau data), and behavior scorecards between 40 and 65. Very high values in an application model deserve a check for leakage."),
            ("What is the difference between KS and Gini?",
             "KS is the largest gap between cumulative bads and goods at one point of the score; Gini summarizes separation across the whole score and equals 2 × AUC − 1. They usually move together but can differ."),
            ("Is the KS point the best cutoff?",
             "It is where the score separates goods and bads the most, which is a useful reference. The best cutoff, though, comes from the economics of the product and your risk appetite."),
            ("Does recalibrating the model change the KS?",
             "No. Calibration changes the probability levels but keeps the order of customers, and KS depends only on that order."),
            ("How do I know if a drop in KS is significant?",
             "Bootstrap the records, compute KS on each resample and build a 95% interval. If the interval for the difference excludes zero, the drop is unlikely to be noise."),
        ],
        MORE=[("gini-coefficient-credit-scoring.html", "Gini coefficient"),
              ("credit-cutoff-optimization.html", "Credit cutoff optimization"),
              ("swap-set-analysis.html", "Swap set analysis"),
              ("reject-inference-analysis.html", "Reject inference analysis"),
              ("bad-rate.html", "Bad rate"),
              ("model-calibration.html", "Model calibration"),
              ("probability-of-default.html", "Probability of default (PD)"),
              ("glossary.html", "Full glossary")],
        MODIFIED=MODIFIED,
    )
    out["en"] = en

    # ---------------- ES ----------------
    rows, best = _decile_rows("es")
    bs = _num(best, "es")
    es = dict(
        TITLE="Estadístico KS en scoring crediticio: fórmula y ejemplo",
        H1="Estadístico KS en scoring crediticio (Kolmogorov–Smirnov)",
        DESC=("El estadístico KS en scoring crediticio: fórmula, ejemplo resuelto por deciles, qué KS es bueno en "
              "originación y comportamiento, KS vs Gini vs AUC, código en Python y prueba bootstrap."),
        SHORT=("El estadístico KS en scoring crediticio (Kolmogorov–Smirnov) es la máxima distancia entre la "
               "distribución acumulada de los clientes malos y la de los buenos a lo largo del score. Mientras mayor "
               "es la brecha, mejor los separa el score; suele informarse de 0 a 100."),
        SECTIONS=[
            ("Cómo se calcula el estadístico KS",
             F.format("KS = máx por tramo de score | % acumulado de malos − % acumulado de buenos | × 100")
             + "<p>El KS viene de la prueba de Kolmogorov–Smirnov para dos muestras: compara la distribución del score "
               "de los malos con la de los buenos. En scoring crediticio se calcula en cuatro pasos:</p>"
             + ol(["Ordena la población del score más riesgoso al más seguro.",
                   "Divídela en tramos, normalmente deciles (o usa cada registro para el valor exacto).",
                   "En cada tramo, acumula la proporción del total de malos y la del total de buenos vistos hasta ahí.",
                   "Calcula la diferencia absoluta tramo a tramo; el KS es la mayor."])
             + "<p>El KS depende solo del ordenamiento. Cualquier transformación monótona del score, como llevarlo a "
               "puntos o <a href=\"calibracion-de-modelos.html\">recalibrar</a> las probabilidades, no lo cambia.</p>"),
            ("Ejemplo resuelto: KS por decil (cifras ilustrativas)",
             "<p>10.000 solicitantes, 1.000 por decil, de los cuales 800 son malos (una "
             "<a href=\"tasa-de-malos-bad-rate.html\">tasa de malos</a> de 8 %). El decil 1 tiene los scores más riesgosos.</p>"
             + T(["Decil", "Buenos", "Malos", "Tasa de malos", "% acum. malos", "% acum. buenos", "KS"], rows)
             + f"<p>La brecha máxima es de <strong>{bs} puntos</strong>, después del decil 3: el 30 % más riesgoso de "
               "los solicitantes concentra el 66,3 % de los malos y solo el 26,8 % de los buenos. El decil 4 queda muy "
               "cerca (39,1), algo normal: la curva del KS suele ser plana en torno a su máximo. La misma tabla da un "
               "AUC de 0,755 y un Gini de 0,51.</p>"
               "<p>El punto del KS es una buena primera referencia para el corte, pero el corte final debe salir de la "
               "economía de cada tramo; revisa la <a href=\"optimizacion-punto-de-corte-credito.html\">optimización del "
               "punto de corte</a>.</p>"),
            ("¿Qué KS es bueno?",
             "<p>No hay un umbral universal, porque el KS depende del producto, de la población y de cómo se construyó "
             "la definición de malo. Estos rangos son reglas prácticas habituales, no límites regulatorios:</p>"
             + T(["Tipo de modelo", "KS típico (regla práctica)", "Por qué"],
                 [["Scorecard de originación (nuevos solicitantes)", "25 a 45", "Menos información del cliente, a menudo sin historial"],
                  ["Originación con datos de buró", "35 a 50", "El historial de pago aporta señales fuertes"],
                  ["Scorecard de comportamiento (clientes vigentes)", "40 a 65", "Meses de comportamiento de pago interno"],
                  ["Cobranza / mora temprana", "45 a 70", "El evento está cerca y ya se ve en parte"]])
             + T(["KS", "Lectura habitual"],
                 [["Menor que 20", "Separación débil"], ["Entre 20 y 40", "Aceptable a buena"],
                  ["Entre 40 y 60", "Muy buena"], ["Mayor que 60 en originación", "Inusualmente alta: revisa la fuga de información"]])
             + "<p>Compara el KS sobre la misma población, el mismo período y la misma definición de malo. Un KS que cae "
               "en el monitoreo, o un retador con mayor KS, dice más que el valor absoluto.</p>"),
            ("KS vs Gini vs AUC",
             T(["", "KS", "AUC", "Gini"],
               [["Qué mide", "Mayor brecha entre malos y buenos acumulados", "Probabilidad de que un malo al azar tenga peor score que un bueno al azar", "Separación en todo el score"],
                ["Rango", "0 a 100", "0,5 (azar) a 1", "0 (azar) a 1"],
                ["Fórmula", "máx |F<sub>malos</sub> − F<sub>buenos</sub>|", "Área bajo la curva ROC", "2 × AUC − 1"],
                ["Mira", "Un punto del score", "Todo el ordenamiento", "Todo el ordenamiento"],
                ["Ejemplo anterior", bs, "0,755", "0,51"],
                ["Sirve para", "Ubicar dónde la separación es máxima; monitoreo rápido", "Comparar modelos", "Reportes de riesgo y comparación de modelos"]])
             + "<p>El Gini y el AUC son transformaciones exactas uno del otro; el KS no. Dos modelos con el mismo Gini "
               "pueden tener KS distintos si uno separa mejor en el centro del score y el otro en las colas. Informa los "
               "tres, como en un <a href=\"analisis-swap-set.html\">análisis swap set</a> o en una revisión champion–challenger.</p>"),
            ("Cómo calcular el KS en Python",
             "<p>Una tabla por deciles con pandas, el KS a nivel de registro con <code>scipy.stats.ks_2samp</code> y el "
             "bootstrap de la sección siguiente:</p>" + _code()
             + "<p>El KS por deciles es algo menor que el KS por registro, porque agrupar oculta parte de la brecha.</p>"),
            ("¿Cambió el KS de forma significativa? Prueba bootstrap",
             "<p>Un KS de 39 en el desarrollo y de 36 en el monitoreo puede ser solo ruido, sobre todo con pocos malos. "
             "El valor p de <code>ks_2samp</code> no responde esa pregunta: solo prueba si buenos y malos tienen "
             "distribuciones de score distintas. Para probar un cambio en el KS:</p>"
             + ol(["Remuestrea los registros con reposición (1.000 veces o más).",
                   "Calcula el KS en cada remuestra; para dos modelos, calcula ambos sobre la misma remuestra y guarda la diferencia.",
                   "Toma los percentiles 2,5 y 97,5 como intervalo al 95 %.",
                   "Si el intervalo de la diferencia no incluye el cero, es poco probable que el cambio sea ruido."])
             + "<p>Para dos períodos distintos, haz el bootstrap de cada muestra por separado y compara los intervalos. "
               "Con <a href=\"analisis-inferencia-de-rechazados.html\">inferencia de rechazados</a>, mide el KS sobre los "
               "aceptados con resultado conocido, para que las etiquetas inferidas no distorsionen la comparación.</p>"),
            ("Cómo ayuda Thorcast.AI",
             ul(["Cada modelo trae Gini, KS y curva ROC sobre datos de prueba, más explicaciones en lenguaje claro de MJÖ.",
                 "Model Monitoring compara el KS observado con el del modelamiento, junto con el PSI del score.",
                 "Champion–Challenger informa AUC, Gini y KS de ambos modelos sobre los mismos registros, con el impacto económico.",
                 "La Data Enrichment Network suma 261 señales; en 68 modelos de 12 países, los datos alternativos subieron "
                 "el Gini en una mediana de 35 % (<a href=\"preguntas-frecuentes.html#gini-uplift\">ver preguntas frecuentes</a>)."])),
        ],
        FAQ=[
            ("¿Qué es el estadístico KS en scoring crediticio?",
             "Es la máxima distancia entre las distribuciones acumuladas de clientes malos y buenos a lo largo del score. Muestra qué tan bien separa el score a ambos grupos en su mejor punto, en una escala de 0 a 100."),
            ("¿Qué KS es bueno para un scorecard de crédito?",
             "Como regla práctica, los scorecards de originación suelen quedar entre 25 y 45 (más con datos de buró) y los de comportamiento entre 40 y 65. Los valores muy altos en originación merecen revisar si hay fuga de información."),
            ("¿Qué diferencia hay entre el KS y el Gini?",
             "El KS es la mayor brecha entre malos y buenos acumulados en un punto del score; el Gini resume la separación en todo el score y equivale a 2 × AUC − 1. Suelen moverse juntos, pero pueden diferir."),
            ("¿El punto del KS es el mejor punto de corte?",
             "Es donde el score más separa buenos de malos, lo que sirve de referencia. Pero el mejor corte sale de la economía del producto y de tu apetito de riesgo."),
            ("¿Recalibrar el modelo cambia el KS?",
             "No. La calibración cambia los niveles de probabilidad pero mantiene el orden de los clientes, y el KS depende solo de ese orden."),
            ("¿Cómo sé si una caída del KS es significativa?",
             "Remuestrea los registros con bootstrap, calcula el KS en cada remuestra y arma un intervalo al 95 %. Si el intervalo de la diferencia no incluye el cero, es poco probable que la caída sea ruido."),
        ],
        MORE=[("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"),
              ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"),
              ("analisis-swap-set.html", "Análisis swap set"),
              ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados"),
              ("tasa-de-malos-bad-rate.html", "Tasa de malos (bad rate)"),
              ("calibracion-de-modelos.html", "Calibración de modelos"),
              ("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"),
              ("glosario.html", "Glosario completo")],
        MODIFIED=MODIFIED,
    )
    out["es"] = es

    # ---------------- PT ----------------
    rows, best = _decile_rows("pt")
    bp = _num(best, "pt")
    pt = dict(
        TITLE="Estatística KS em credit scoring: fórmula e exemplo",
        H1="Estatística KS em credit scoring (Kolmogorov–Smirnov)",
        DESC=("A estatística KS em credit scoring: fórmula, exemplo resolvido por decis, que KS é bom em concessão e "
              "comportamento, KS vs Gini vs AUC, código em Python e teste bootstrap."),
        SHORT=("A estatística KS em credit scoring (Kolmogorov–Smirnov) é a distância máxima entre a distribuição "
               "acumulada dos clientes maus e a dos bons ao longo do score. Quanto maior a distância, melhor o score "
               "os separa; costuma ser informada de 0 a 100."),
        SECTIONS=[
            ("Como calcular a estatística KS",
             F.format("KS = máx por faixa de score | % acumulado de maus − % acumulado de bons | × 100")
             + "<p>O KS vem do teste de Kolmogorov–Smirnov para duas amostras: ele compara a distribuição do score dos "
               "maus com a dos bons. Em credit scoring, o cálculo tem quatro passos:</p>"
             + ol(["Ordene a população do score mais arriscado ao mais seguro.",
                   "Divida-a em faixas, normalmente decis (ou use cada registro para o valor exato).",
                   "Em cada faixa, acumule a proporção do total de maus e a do total de bons vistos até ali.",
                   "Calcule a diferença absoluta faixa a faixa; o KS é a maior."])
             + "<p>O KS depende só da ordenação. Qualquer transformação monotônica do score, como convertê-lo em pontos "
               "ou <a href=\"calibracao-de-modelos.html\">recalibrar</a> as probabilidades, não o altera.</p>"),
            ("Exemplo resolvido: KS por decil (números ilustrativos)",
             "<p>10.000 proponentes, 1.000 por decil, dos quais 800 são maus (uma "
             "<a href=\"taxa-de-maus-bad-rate.html\">taxa de maus</a> de 8%). O decil 1 tem os scores mais arriscados.</p>"
             + T(["Decil", "Bons", "Maus", "Taxa de maus", "% acum. maus", "% acum. bons", "KS"], rows)
             + f"<p>A distância máxima é de <strong>{bp} pontos</strong>, depois do decil 3: os 30% mais arriscados dos "
               "proponentes concentram 66,3% dos maus e só 26,8% dos bons. O decil 4 fica muito perto (39,1), o que é "
               "normal: a curva do KS costuma ser plana perto do máximo. A mesma tabela dá AUC de 0,755 e Gini de 0,51.</p>"
               "<p>O ponto do KS é uma boa primeira referência para o corte, mas o corte final deve vir da economia de "
               "cada faixa; veja a <a href=\"otimizacao-ponto-de-corte-credito.html\">otimização do ponto de corte</a>.</p>"),
            ("Que KS é bom?",
             "<p>Não existe um limite universal, porque o KS depende do produto, da população e de como a definição de "
             "mau foi construída. Estas faixas são regras práticas usuais, não limites regulatórios:</p>"
             + T(["Tipo de modelo", "KS típico (regra prática)", "Por quê"],
                 [["Scorecard de concessão (novos proponentes)", "25 a 45", "Menos informação do cliente, muitas vezes sem histórico"],
                  ["Concessão com dados de bureau", "35 a 50", "O histórico de pagamento traz sinais fortes"],
                  ["Scorecard comportamental (clientes ativos)", "40 a 65", "Meses de comportamento de pagamento interno"],
                  ["Cobrança / atraso inicial", "45 a 70", "O evento está próximo e já aparece em parte"]])
             + T(["KS", "Leitura usual"],
                 [["Abaixo de 20", "Separação fraca"], ["De 20 a 40", "Aceitável a boa"],
                  ["De 40 a 60", "Muito boa"], ["Acima de 60 em concessão", "Alta demais: verifique vazamento de informação"]])
             + "<p>Compare o KS na mesma população, no mesmo período e com a mesma definição de mau. Um KS que cai no "
               "monitoramento, ou um desafiante com KS maior, diz mais que o valor absoluto.</p>"),
            ("KS vs Gini vs AUC",
             T(["", "KS", "AUC", "Gini"],
               [["O que mede", "Maior distância entre maus e bons acumulados", "Probabilidade de um mau ao acaso ter score pior que um bom ao acaso", "Separação em todo o score"],
                ["Faixa", "0 a 100", "0,5 (acaso) a 1", "0 (acaso) a 1"],
                ["Fórmula", "máx |F<sub>maus</sub> − F<sub>bons</sub>|", "Área sob a curva ROC", "2 × AUC − 1"],
                ["Olha", "Um ponto do score", "Toda a ordenação", "Toda a ordenação"],
                ["Exemplo acima", bp, "0,755", "0,51"],
                ["Serve para", "Localizar onde a separação é máxima; monitoramento rápido", "Comparar modelos", "Relatórios de risco e comparação de modelos"]])
             + "<p>Gini e AUC são transformações exatas um do outro; o KS não. Dois modelos com o mesmo Gini podem ter KS "
               "diferentes se um separa melhor no meio do score e o outro nas pontas. Informe os três, como em uma "
               "<a href=\"analise-swap-set.html\">análise swap set</a> ou em uma revisão champion–challenger.</p>"),
            ("Como calcular o KS em Python",
             "<p>Uma tabela por decis com pandas, o KS por registro com <code>scipy.stats.ks_2samp</code> e o bootstrap "
             "da próxima seção:</p>" + _code()
             + "<p>O KS por decis é um pouco menor que o KS por registro, porque agrupar esconde parte da distância.</p>"),
            ("O KS mudou de forma significativa? Teste bootstrap",
             "<p>Um KS de 39 no desenvolvimento e de 36 no monitoramento pode ser só ruído, principalmente com poucos "
             "maus. O p-valor do <code>ks_2samp</code> não responde essa pergunta: ele só testa se bons e maus têm "
             "distribuições de score diferentes. Para testar uma mudança no KS:</p>"
             + ol(["Reamostre os registros com reposição (1.000 vezes ou mais).",
                   "Calcule o KS em cada reamostra; para dois modelos, calcule ambos na mesma reamostra e guarde a diferença.",
                   "Use os percentis 2,5 e 97,5 como intervalo de 95%.",
                   "Se o intervalo da diferença não incluir o zero, é pouco provável que a mudança seja ruído."])
             + "<p>Para dois períodos diferentes, faça o bootstrap de cada amostra separadamente e compare os intervalos. "
               "Com <a href=\"analise-inferencia-de-rejeitados.html\">inferência de rejeitados</a>, meça o KS nos aceitos "
               "com resultado conhecido, para que os rótulos inferidos não distorçam a comparação.</p>"),
            ("Como a Thorcast.AI ajuda",
             ul(["Cada modelo traz Gini, KS e curva ROC em dados de teste, além de explicações em linguagem clara do MJÖ.",
                 "O Model Monitoring compara o KS observado com o da modelagem, junto com o PSI do score.",
                 "O Champion–Challenger informa AUC, Gini e KS dos dois modelos nos mesmos registros, com o impacto econômico.",
                 "A Data Enrichment Network soma 261 sinais; em 68 modelos de 12 países, os dados alternativos elevaram o "
                 "Gini em uma mediana de 35% (<a href=\"perguntas-frequentes.html#gini-uplift\">ver perguntas frequentes</a>)."])),
        ],
        FAQ=[
            ("O que é a estatística KS em credit scoring?",
             "É a distância máxima entre as distribuições acumuladas de clientes maus e bons ao longo do score. Mostra quão bem o score separa os dois grupos no seu melhor ponto, numa escala de 0 a 100."),
            ("Que KS é bom para um scorecard de crédito?",
             "Como regra prática, scorecards de concessão costumam ficar entre 25 e 45 (mais com dados de bureau) e os comportamentais entre 40 e 65. Valores muito altos em concessão pedem verificar se há vazamento de informação."),
            ("Qual a diferença entre KS e Gini?",
             "O KS é a maior distância entre maus e bons acumulados em um ponto do score; o Gini resume a separação em todo o score e equivale a 2 × AUC − 1. Costumam andar juntos, mas podem diferir."),
            ("O ponto do KS é o melhor ponto de corte?",
             "É onde o score mais separa bons de maus, o que serve de referência. Mas o melhor corte vem da economia do produto e do seu apetite de risco."),
            ("Recalibrar o modelo muda o KS?",
             "Não. A calibração muda os níveis de probabilidade mas mantém a ordem dos clientes, e o KS depende só dessa ordem."),
            ("Como saber se uma queda do KS é significativa?",
             "Reamostre os registros com bootstrap, calcule o KS em cada reamostra e monte um intervalo de 95%. Se o intervalo da diferença não incluir o zero, é pouco provável que a queda seja ruído."),
        ],
        MORE=[("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"),
              ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"),
              ("analise-swap-set.html", "Análise swap set"),
              ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"),
              ("taxa-de-maus-bad-rate.html", "Taxa de maus (bad rate)"),
              ("calibracao-de-modelos.html", "Calibração de modelos"),
              ("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"),
              ("glossario.html", "Glossário completo")],
        MODIFIED=MODIFIED,
    )
    out["pt"] = pt
    return out


def _calib(GLC):
    T, F, ul, ol = GLC.table, GLC.FORMULA, GLC.ul, GLC.ol
    old = {l: GLC.CALIB[l] for l in ("en", "es", "pt")}
    # Keep the existing worked example (2/4, 5/9, 10/17) and the "How Thorcast.AI helps" section.
    ex = {l: old[l]["SECTIONS"][1][1] for l in old}
    helps = {l: old[l]["SECTIONS"][3] for l in old}
    out = {}

    # Reliability data (illustrative): bucket, n, avg predicted %, observed defaults.
    rel = [("0–2%", 4000, "1.2", 60), ("2–5%", 3000, "3.4", 123), ("5–10%", 1800, "7.2", 155),
           ("10–20%", 900, "14.1", 144), ("&gt; 20%", 300, "28.0", 91)]

    def rel_rows(lang):
        rows = []
        for b, n, p, d in rel:
            obs = _r1(100 * d / n)
            exp = _r1(n * float(p) / 100)
            pdec = Decimal(p)
            bl = b if lang == "en" else b.replace("%", " %" if lang == "es" else "%")
            rows.append([bl, _num(n, lang), _num(pdec, lang, True), _num(obs, lang, True),
                         _num(exp, lang), _num(d, lang)])
        tot_exp = _r1(sum(n * float(p) / 100 for _, n, p, _ in rel))
        rows.append(["Total" if lang != "pt" else "Total", _num(10000, lang),
                     _num(_r1(float(tot_exp) / 100), lang, True), _num(_r1(573 / 100), lang, True),
                     _num(tot_exp, lang), _num(573, lang)])
        return rows

    # ---------------- EN ----------------
    en = dict(
        TITLE="Model Calibration and Threshold Calibration in Credit",
        H1="Model calibration and threshold calibration",
        DESC=("Model calibration explained: reliability diagram, Brier score, Platt scaling vs isotonic regression, "
              "calibrating PD models to a long-run default rate, and threshold calibration for credit decisions."),
        SHORT=("Model calibration is the agreement between a model's predicted probabilities and observed "
               "frequencies: among customers with a predicted 5% default probability, about 5 in 100 actually default. "
               "Ranking well and being calibrated are different properties, and pricing, provisions and cutoffs need both."),
        SECTIONS=[
            ("How to check calibration: the reliability diagram",
             ul(["Group customers into buckets by predicted probability (for example deciles or fixed PD ranges).",
                 "Compare the average predicted probability with the observed event rate in each bucket.",
                 "Plot both on a reliability diagram (calibration curve): a calibrated model follows the diagonal; "
                 "points above it mean the model underestimates risk, points below mean it overestimates it.",
                 "Repeat on recent data: calibration drifts when the population or the economy changes."])
             + "<p>The same check as a table (illustrative figures, 10,000 loans):</p>"
             + T(["Predicted PD bucket", "Loans", "Avg. predicted PD", "Observed default rate", "Expected defaults", "Observed defaults"], rel_rows("en"))
             + "<p>Every bucket sits above the diagonal: the model expects 490.5 defaults and 573 occur, about 17% more. "
               "The gap is similar in all buckets, so the ranking is fine and a simple shift of the levels fixes most of it.</p>"),
            ("Brier score: one number for calibration and accuracy",
             F.format("Brier score = (1 / N) × Σ (p<sub>i</sub> − y<sub>i</sub>)²")
             + "<p>Here p<sub>i</sub> is the predicted probability and y<sub>i</sub> is 1 if the customer defaulted, 0 "
               "otherwise. Lower is better. A model that always predicts the portfolio average p̄ scores p̄ × (1 − p̄): "
               "0.0475 for a 5% default rate. Six illustrative loans:</p>"
             + T(["Loan", "Predicted PD", "Defaulted (y)", "(p − y)²"],
                 [["A", "0.02", "0", "0.0004"], ["B", "0.05", "0", "0.0025"], ["C", "0.10", "0", "0.0100"],
                  ["D", "0.30", "1", "0.4900"], ["E", "0.60", "0", "0.3600"], ["F", "0.80", "1", "0.0400"]])
             + "<p>Brier score = 0.9029 / 6 = 0.150. Because it mixes calibration and discrimination, compare it between "
               "models on the same data, and read it next to the reliability diagram.</p>"),
            ("Worked example (illustrative figures)", ex["en"]),
            ("Calibration methods: Platt scaling, isotonic regression and binning",
             T(["Method", "How it works", "When to use it"],
               [["Platt scaling", "Fits a logistic regression of the outcome on the model score", "Distortion with an S shape, small or medium calibration samples; typical for boosted trees and SVMs"],
                ["Isotonic regression", "Fits a free-form, non-decreasing step function", "Large samples (thousands of events); irregular distortions. Can overfit with few events"],
                ["Histogram binning", "Replaces each score with the observed rate of its bin", "Simple, transparent tables for a few score bands; loses resolution inside each bin"],
                ["Intercept adjustment", "Shifts all log-odds by a constant", "Only the average default rate changed, the shape is fine (as in the table above)"]])
             + "<p>Always fit the calibrator on data not used to train the model (a holdout or cross-validation folds), "
               "and check it on a third sample. None of these methods changes the order of customers, so Gini and "
               "<a href=\"ks-statistic-credit-scoring.html\">KS</a> stay the same.</p>"),
            ("Calibration in PD models: anchoring to a long-run default rate",
             "<p>A <a href=\"probability-of-default.html\">PD model</a> is usually developed on a few recent years, which may "
             "have been unusually good or bad. For capital and long-term pricing, banks calibrate the PD level to a "
             "long-run average of one-year default rates that covers a mix of good and bad years (internal-ratings "
             "frameworks ask for at least five years of data). Accounting provisions may instead need point-in-time PDs "
             "adjusted for the current outlook.</p>"
             "<p>Example (illustrative): the model averages 3.0% on the development sample, while the long-run average "
             "default rate is 4.0%. Shifting every log-odds by ln(0.04/0.96) − ln(0.03/0.97) ≈ +0.30 lifts the average PD "
             "to about 4.0%; then fine-tune the shift so the mean predicted PD equals the target exactly. Ranking, Gini "
             "and KS are unchanged; only the levels move.</p>"),
            ("Threshold calibration: choosing the decision threshold",
             "<p>Threshold calibration is choosing the probability above which you reject, review or price up, after "
             "the probabilities themselves are calibrated. With calibrated PDs, the break-even threshold follows from the "
             "economics:</p>"
             + F.format("Approve if PD &lt; G / (G + L)    G = profit on a good loan, L = loss on a bad loan")
             + "<p>With an illustrative profit of 180 per good loan and a loss of 1,500 per bad loan, the threshold is "
               "180 / 1,680 = 10.7%. Applied to the uncalibrated model of the reliability table, the same 10.7% would "
               "admit customers whose true default rate is closer to 12.5%, because the model underestimates risk. "
               "That is why the order matters: calibrate the probabilities first, then the threshold.</p>"
             + ul(["Other ways to set it: a target approval rate, a maximum <a href=\"bad-rate.html\">bad rate</a> among "
                   "approved customers, or capacity limits for manual review.",
                   "Check the customers who change decision with a <a href=\"swap-set-analysis.html\">swap set analysis</a>.",
                   "Use <a href=\"reject-inference-analysis.html\">reject inference</a> when past rejections hide outcomes near the threshold.",
                   "The full method is in <a href=\"credit-cutoff-optimization.html\">credit cutoff optimization</a>."])),
            helps["en"],
        ],
        FAQ=[
            ("What is model calibration?",
             "It is the agreement between predicted probabilities and observed frequencies. A calibrated model that predicts 5% for a group of customers sees about 5% of them default."),
            ("Does a high Gini mean the model is calibrated?",
             "No. Gini measures ranking; calibration measures whether the probability levels are right. A model can rank very well and still predict too few or too many defaults."),
            ("Platt scaling or isotonic regression?",
             "Platt scaling is safer with small calibration samples and S-shaped distortions. Isotonic regression is more flexible but needs thousands of events to avoid overfitting."),
            ("What is a good Brier score?",
             "There is no absolute value: it depends on the default rate. Compare it with the score of always predicting the average rate, p × (1 − p), and between models on the same data."),
            ("What is threshold calibration?",
             "Choosing the decision threshold on calibrated probabilities, for example approving when PD is below profit / (profit + loss), or meeting a target approval or bad rate."),
            ("Why does a model lose calibration?",
             "Because the population, the product, the policy or the economic cycle changed after the model was trained. Monitoring expected versus observed defaults catches it early."),
        ],
        MORE=[("probability-of-default.html", "Probability of default (PD)"),
              ("credit-cutoff-optimization.html", "Credit cutoff optimization"),
              ("ks-statistic-credit-scoring.html", "KS statistic"),
              ("bad-rate.html", "Bad rate"),
              ("swap-set-analysis.html", "Swap set analysis"),
              ("reject-inference-analysis.html", "Reject inference analysis"),
              ("model-drift.html", "Model drift"),
              ("gini-coefficient-credit-scoring.html", "Gini coefficient"),
              ("population-stability-index.html", "Population Stability Index (PSI)"),
              ("glossary.html", "Full glossary")],
        MODIFIED=MODIFIED,
    )
    out["en"] = en

    # ---------------- ES ----------------
    es = dict(
        TITLE="Calibración de modelos y calibración del umbral de decisión",
        H1="Calibración de modelos y calibración del umbral",
        DESC=("Calibración de modelos: diagrama de confiabilidad, Brier score, Platt scaling vs regresión isotónica, "
              "calibrar la PD a una tasa de incumplimiento de largo plazo y calibración del umbral de decisión."),
        SHORT=("La calibración de modelos es la coincidencia entre las probabilidades predichas y las frecuencias "
               "observadas: entre los clientes con 5 % de probabilidad de incumplimiento predicha, unos 5 de cada 100 "
               "incumplen de verdad. Ordenar bien y estar calibrado son propiedades distintas, y los precios, las "
               "provisiones y los puntos de corte necesitan ambas."),
        SECTIONS=[
            ("Cómo revisar la calibración: el diagrama de confiabilidad",
             ul(["Agrupa a los clientes en tramos según la probabilidad predicha (por ejemplo deciles o rangos fijos de PD).",
                 "Compara la probabilidad promedio predicha con la tasa de eventos observada en cada tramo.",
                 "Grafica ambas en un diagrama de confiabilidad (curva de calibración): un modelo calibrado sigue la "
                 "diagonal; los puntos sobre ella indican que el modelo subestima el riesgo y los puntos bajo ella, que lo sobreestima.",
                 "Repite con datos recientes: la calibración se desvía cuando cambian la población o la economía."])
             + "<p>La misma revisión en una tabla (cifras ilustrativas, 10.000 créditos):</p>"
             + T(["Tramo de PD predicha", "Créditos", "PD promedio predicha", "Tasa de incumplimiento observada", "Incumplimientos esperados", "Incumplimientos observados"], rel_rows("es"))
             + "<p>Todos los tramos quedan sobre la diagonal: el modelo espera 490,5 incumplimientos y ocurren 573, cerca "
               "de 17 % más. La brecha es parecida en todos los tramos, así que el orden está bien y un simple desplazamiento "
               "de los niveles corrige la mayor parte.</p>"),
            ("Brier score: un número para calibración y precisión",
             F.format("Brier score = (1 / N) × Σ (p<sub>i</sub> − y<sub>i</sub>)²")
             + "<p>Aquí p<sub>i</sub> es la probabilidad predicha e y<sub>i</sub> vale 1 si el cliente incumplió y 0 si no. "
               "Mientras más bajo, mejor. Un modelo que siempre predice el promedio de la cartera p̄ obtiene p̄ × (1 − p̄): "
               "0,0475 con una tasa de incumplimiento de 5 %. Seis créditos ilustrativos:</p>"
             + T(["Crédito", "PD predicha", "Incumplió (y)", "(p − y)²"],
                 [["A", "0,02", "0", "0,0004"], ["B", "0,05", "0", "0,0025"], ["C", "0,10", "0", "0,0100"],
                  ["D", "0,30", "1", "0,4900"], ["E", "0,60", "0", "0,3600"], ["F", "0,80", "1", "0,0400"]])
             + "<p>Brier score = 0,9029 / 6 = 0,150. Como mezcla calibración y discriminación, compáralo entre modelos "
               "sobre los mismos datos y léelo junto al diagrama de confiabilidad.</p>"),
            ("Ejemplo resuelto (cifras ilustrativas)", ex["es"]),
            ("Métodos de calibración: Platt scaling, regresión isotónica y binning",
             T(["Método", "Cómo funciona", "Cuándo usarlo"],
               [["Platt scaling", "Ajusta una regresión logística del resultado sobre el score del modelo", "Distorsión en forma de S, muestras de calibración pequeñas o medianas; típico en árboles con boosting y SVM"],
                ["Regresión isotónica", "Ajusta una función escalonada libre y no decreciente", "Muestras grandes (miles de eventos); distorsiones irregulares. Puede sobreajustar con pocos eventos"],
                ["Binning por histograma", "Reemplaza cada score por la tasa observada de su tramo", "Tablas simples y transparentes para pocos tramos de score; pierde resolución dentro de cada tramo"],
                ["Ajuste del intercepto", "Desplaza todos los log-odds en una constante", "Solo cambió la tasa promedio de incumplimiento y la forma está bien (como en la tabla anterior)"]])
             + "<p>Ajusta siempre el calibrador con datos que no se usaron para entrenar el modelo (una muestra de reserva o "
               "folds de validación cruzada) y revísalo en una tercera muestra. Ninguno de estos métodos cambia el orden de "
               "los clientes, así que el Gini y el <a href=\"estadistico-ks-kolmogorov-smirnov.html\">KS</a> se mantienen.</p>"),
            ("Calibración en modelos de PD: anclar a una tasa de incumplimiento de largo plazo",
             "<p>Un <a href=\"probabilidad-de-incumplimiento-pd.html\">modelo de PD</a> suele desarrollarse con pocos años "
             "recientes, que pueden haber sido inusualmente buenos o malos. Para capital y precios de largo plazo, los "
             "bancos calibran el nivel de la PD a un promedio de largo plazo de las tasas de incumplimiento a un año que "
             "cubra años buenos y malos (los marcos de calificaciones internas piden al menos cinco años de datos). Las "
             "provisiones contables, en cambio, pueden necesitar PD puntuales ajustadas a las perspectivas actuales.</p>"
             "<p>Ejemplo (ilustrativo): el modelo promedia 3,0 % en la muestra de desarrollo y la tasa de incumplimiento "
             "promedio de largo plazo es 4,0 %. Desplazar todos los log-odds en ln(0,04/0,96) − ln(0,03/0,97) ≈ +0,30 lleva la "
             "PD promedio a cerca de 4,0 %; luego se afina el desplazamiento para que la PD media predicha sea exactamente "
             "la meta. El orden, el Gini y el KS no cambian; solo se mueven los niveles.</p>"),
            ("Calibración del umbral: cómo elegir el umbral de decisión",
             "<p>La calibración del umbral consiste en elegir la probabilidad sobre la cual rechazas, derivas a revisión o "
             "subes el precio, una vez que las probabilidades ya están calibradas. Con PD calibradas, el umbral de "
             "equilibrio sale de la economía:</p>"
             + F.format("Aprobar si PD &lt; G / (G + L)    G = ganancia por crédito bueno, L = pérdida por crédito malo")
             + "<p>Con una ganancia ilustrativa de 180 por crédito bueno y una pérdida de 1.500 por crédito malo, el umbral "
               "es 180 / 1.680 = 10,7 %. Aplicado al modelo sin calibrar de la tabla de confiabilidad, ese mismo 10,7 % "
               "dejaría entrar clientes cuya tasa real de incumplimiento está más cerca de 12,5 %, porque el modelo "
               "subestima el riesgo. Por eso importa el orden: primero se calibran las probabilidades y después el umbral.</p>"
             + ul(["Otras formas de fijarlo: una tasa de aprobación meta, una <a href=\"tasa-de-malos-bad-rate.html\">tasa de "
                   "malos</a> máxima entre los aprobados o la capacidad de revisión manual.",
                   "Revisa los clientes que cambian de decisión con un <a href=\"analisis-swap-set.html\">análisis swap set</a>.",
                   "Usa la <a href=\"analisis-inferencia-de-rechazados.html\">inferencia de rechazados</a> cuando los rechazos "
                   "pasados ocultan resultados cerca del umbral.",
                   "El método completo está en la <a href=\"optimizacion-punto-de-corte-credito.html\">optimización del punto de corte</a>."])),
            helps["es"],
        ],
        FAQ=[
            ("¿Qué es la calibración de modelos?",
             "Es la coincidencia entre las probabilidades predichas y las frecuencias observadas. Un modelo calibrado que predice 5 % para un grupo de clientes ve incumplir a cerca del 5 % de ellos."),
            ("¿Un Gini alto significa que el modelo está calibrado?",
             "No. El Gini mide el ordenamiento; la calibración mide si los niveles de probabilidad son correctos. Un modelo puede ordenar muy bien y aun así predecir muy pocos o demasiados incumplimientos."),
            ("¿Platt scaling o regresión isotónica?",
             "Platt scaling es más seguro con muestras de calibración pequeñas y distorsiones en forma de S. La regresión isotónica es más flexible, pero necesita miles de eventos para no sobreajustar."),
            ("¿Qué Brier score es bueno?",
             "No hay un valor absoluto: depende de la tasa de incumplimiento. Compáralo con el de predecir siempre la tasa promedio, p × (1 − p), y entre modelos sobre los mismos datos."),
            ("¿Qué es la calibración del umbral?",
             "Es elegir el umbral de decisión sobre probabilidades calibradas, por ejemplo aprobar cuando la PD está bajo ganancia / (ganancia + pérdida), o cumplir una tasa de aprobación o de malos meta."),
            ("¿Por qué un modelo pierde calibración?",
             "Porque cambiaron la población, el producto, la política o el ciclo económico después de entrenar el modelo. Monitorear incumplimientos esperados versus observados lo detecta a tiempo."),
        ],
        MORE=[("probabilidad-de-incumplimiento-pd.html", "Probabilidad de incumplimiento (PD)"),
              ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte"),
              ("estadistico-ks-kolmogorov-smirnov.html", "Estadístico KS"),
              ("tasa-de-malos-bad-rate.html", "Tasa de malos (bad rate)"),
              ("analisis-swap-set.html", "Análisis swap set"),
              ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados"),
              ("deriva-del-modelo-drift.html", "Deriva del modelo (drift)"),
              ("coeficiente-gini-scoring-crediticio.html", "Coeficiente de Gini"),
              ("indice-de-estabilidad-poblacional.html", "Índice de estabilidad poblacional (PSI)"),
              ("glosario.html", "Glosario completo")],
        MODIFIED=MODIFIED,
    )
    out["es"] = es

    # ---------------- PT ----------------
    pt = dict(
        TITLE="Calibração de modelos e calibração do limiar de decisão",
        H1="Calibração de modelos e calibração do limiar",
        DESC=("Calibração de modelos: diagrama de confiabilidade, Brier score, Platt scaling vs regressão isotônica, "
              "calibrar a PD a uma taxa de inadimplência de longo prazo e calibração do limiar de decisão."),
        SHORT=("A calibração de modelos é a concordância entre as probabilidades previstas e as frequências observadas: "
               "entre os clientes com 5% de probabilidade de inadimplência prevista, cerca de 5 em 100 ficam "
               "inadimplentes de fato. Ordenar bem e estar calibrado são propriedades diferentes, e preço, provisões e "
               "pontos de corte precisam das duas."),
        SECTIONS=[
            ("Como verificar a calibração: o diagrama de confiabilidade",
             ul(["Agrupe os clientes em faixas pela probabilidade prevista (por exemplo decis ou intervalos fixos de PD).",
                 "Compare a probabilidade média prevista com a taxa de eventos observada em cada faixa.",
                 "Plote as duas em um diagrama de confiabilidade (curva de calibração): um modelo calibrado segue a "
                 "diagonal; pontos acima dela indicam que o modelo subestima o risco e pontos abaixo, que o superestima.",
                 "Repita com dados recentes: a calibração se desvia quando a população ou a economia mudam."])
             + "<p>A mesma verificação em uma tabela (números ilustrativos, 10.000 contratos):</p>"
             + T(["Faixa de PD prevista", "Contratos", "PD média prevista", "Taxa de inadimplência observada", "Inadimplências esperadas", "Inadimplências observadas"], rel_rows("pt"))
             + "<p>Todas as faixas ficam acima da diagonal: o modelo espera 490,5 inadimplências e ocorrem 573, cerca de 17% "
               "a mais. A diferença é parecida em todas as faixas, então a ordem está boa e um simples deslocamento dos "
               "níveis corrige a maior parte.</p>"),
            ("Brier score: um número para calibração e precisão",
             F.format("Brier score = (1 / N) × Σ (p<sub>i</sub> − y<sub>i</sub>)²")
             + "<p>Aqui p<sub>i</sub> é a probabilidade prevista e y<sub>i</sub> vale 1 se o cliente ficou inadimplente e 0 "
               "se não. Quanto menor, melhor. Um modelo que sempre prevê a média da carteira p̄ obtém p̄ × (1 − p̄): 0,0475 "
               "com uma taxa de inadimplência de 5%. Seis contratos ilustrativos:</p>"
             + T(["Contrato", "PD prevista", "Inadimpliu (y)", "(p − y)²"],
                 [["A", "0,02", "0", "0,0004"], ["B", "0,05", "0", "0,0025"], ["C", "0,10", "0", "0,0100"],
                  ["D", "0,30", "1", "0,4900"], ["E", "0,60", "0", "0,3600"], ["F", "0,80", "1", "0,0400"]])
             + "<p>Brier score = 0,9029 / 6 = 0,150. Como mistura calibração e discriminação, compare-o entre modelos nos "
               "mesmos dados e leia-o junto com o diagrama de confiabilidade.</p>"),
            ("Exemplo resolvido (números ilustrativos)", ex["pt"]),
            ("Métodos de calibração: Platt scaling, regressão isotônica e binning",
             T(["Método", "Como funciona", "Quando usar"],
               [["Platt scaling", "Ajusta uma regressão logística do resultado sobre o score do modelo", "Distorção em forma de S, amostras de calibração pequenas ou médias; típico em árvores com boosting e SVM"],
                ["Regressão isotônica", "Ajusta uma função em degraus livre e não decrescente", "Amostras grandes (milhares de eventos); distorções irregulares. Pode sobreajustar com poucos eventos"],
                ["Binning por histograma", "Substitui cada score pela taxa observada da sua faixa", "Tabelas simples e transparentes para poucas faixas de score; perde resolução dentro de cada faixa"],
                ["Ajuste do intercepto", "Desloca todos os log-odds por uma constante", "Só mudou a taxa média de inadimplência e a forma está boa (como na tabela acima)"]])
             + "<p>Ajuste sempre o calibrador com dados que não foram usados no treino do modelo (uma amostra de reserva ou "
               "folds de validação cruzada) e verifique-o em uma terceira amostra. Nenhum desses métodos muda a ordem dos "
               "clientes, então o Gini e o <a href=\"estatistica-ks-kolmogorov-smirnov.html\">KS</a> se mantêm.</p>"),
            ("Calibração em modelos de PD: ancorar a uma taxa de inadimplência de longo prazo",
             "<p>Um <a href=\"probabilidade-de-inadimplencia-pd.html\">modelo de PD</a> costuma ser desenvolvido com poucos "
             "anos recentes, que podem ter sido excepcionalmente bons ou ruins. Para capital e preço de longo prazo, os "
             "bancos calibram o nível da PD a uma média de longo prazo das taxas de inadimplência de um ano que cubra anos "
             "bons e ruins (os modelos de ratings internos pedem pelo menos cinco anos de dados). As provisões contábeis, "
             "por outro lado, podem exigir PDs pontuais ajustadas às perspectivas atuais.</p>"
             "<p>Exemplo (ilustrativo): o modelo tem média de 3,0% na amostra de desenvolvimento e a taxa de inadimplência "
             "média de longo prazo é 4,0%. Deslocar todos os log-odds em ln(0,04/0,96) − ln(0,03/0,97) ≈ +0,30 leva a PD "
             "média para perto de 4,0%; depois o deslocamento é ajustado para que a PD média prevista fique exatamente na "
             "meta. A ordem, o Gini e o KS não mudam; só os níveis se movem.</p>"),
            ("Calibração do limiar: como escolher o limiar de decisão",
             "<p>A calibração do limiar é escolher a probabilidade acima da qual você recusa, envia para análise ou aumenta "
             "o preço, depois que as probabilidades já estão calibradas. Com PDs calibradas, o limiar de equilíbrio vem da "
             "economia:</p>"
             + F.format("Aprovar se PD &lt; G / (G + L)    G = lucro por contrato bom, L = perda por contrato mau")
             + "<p>Com um lucro ilustrativo de 180 por contrato bom e uma perda de 1.500 por contrato mau, o limiar é "
               "180 / 1.680 = 10,7%. Aplicado ao modelo sem calibrar da tabela de confiabilidade, esse mesmo 10,7% deixaria "
               "entrar clientes cuja taxa real de inadimplência está mais perto de 12,5%, porque o modelo subestima o "
               "risco. Por isso a ordem importa: primeiro calibram-se as probabilidades, depois o limiar.</p>"
             + ul(["Outras formas de defini-lo: uma taxa de aprovação meta, uma <a href=\"taxa-de-maus-bad-rate.html\">taxa "
                   "de maus</a> máxima entre os aprovados ou a capacidade de análise manual.",
                   "Verifique os clientes que mudam de decisão com uma <a href=\"analise-swap-set.html\">análise swap set</a>.",
                   "Use a <a href=\"analise-inferencia-de-rejeitados.html\">inferência de rejeitados</a> quando recusas "
                   "passadas escondem resultados perto do limiar.",
                   "O método completo está na <a href=\"otimizacao-ponto-de-corte-credito.html\">otimização do ponto de corte</a>."])),
            helps["pt"],
        ],
        FAQ=[
            ("O que é calibração de modelos?",
             "É a concordância entre as probabilidades previstas e as frequências observadas. Um modelo calibrado que prevê 5% para um grupo de clientes vê cerca de 5% deles ficarem inadimplentes."),
            ("Um Gini alto significa que o modelo está calibrado?",
             "Não. O Gini mede a ordenação; a calibração mede se os níveis de probabilidade estão certos. Um modelo pode ordenar muito bem e ainda prever inadimplência de menos ou demais."),
            ("Platt scaling ou regressão isotônica?",
             "O Platt scaling é mais seguro com amostras de calibração pequenas e distorções em forma de S. A regressão isotônica é mais flexível, mas precisa de milhares de eventos para não sobreajustar."),
            ("Que Brier score é bom?",
             "Não há um valor absoluto: depende da taxa de inadimplência. Compare-o com o de prever sempre a taxa média, p × (1 − p), e entre modelos nos mesmos dados."),
            ("O que é calibração do limiar?",
             "É escolher o limiar de decisão sobre probabilidades calibradas, por exemplo aprovar quando a PD está abaixo de lucro / (lucro + perda), ou atingir uma taxa de aprovação ou de maus meta."),
            ("Por que um modelo perde calibração?",
             "Porque a população, o produto, a política ou o ciclo econômico mudaram depois do treino do modelo. Monitorar inadimplências esperadas versus observadas detecta isso a tempo."),
        ],
        MORE=[("probabilidade-de-inadimplencia-pd.html", "Probabilidade de inadimplência (PD)"),
              ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte"),
              ("estatistica-ks-kolmogorov-smirnov.html", "Estatística KS"),
              ("taxa-de-maus-bad-rate.html", "Taxa de maus (bad rate)"),
              ("analise-swap-set.html", "Análise swap set"),
              ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"),
              ("deriva-do-modelo-drift.html", "Deriva do modelo (drift)"),
              ("coeficiente-gini-credit-scoring.html", "Coeficiente de Gini"),
              ("indice-de-estabilidade-populacional.html", "Índice de estabilidade populacional (PSI)"),
              ("glossario.html", "Glossário completo")],
        MODIFIED=MODIFIED,
    )
    out["pt"] = pt
    return out


def apply(GLC, TOPICS):
    ks = _ks(GLC)
    cal = _calib(GLC)
    for lang in ("en", "es", "pt"):
        GLC.KS[lang].update(ks[lang])
        GLC.CALIB[lang].update(cal[lang])
