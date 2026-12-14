"""SEO phase 2 (2026-12-14): reject-inference-analysis and credit-cutoff-optimization (EN/ES/PT).

REJECT: definition box, hard cutoff and fuzzy augmentation worked examples with formulas, the inflation
(extrapolation) factor, a method comparison table (parcelling, hard cutoff, fuzzy, reweighting), 6 FAQ.
CUTOFF: title led by "Credit Cutoff Optimization", score -> odds -> PD table (PDO 20, 600 = 50:1),
strategy curve table and how to read it, cutoffs by segment with a worked example, KS / bad rate /
calibration / swap set links. New CUTOFF sections go after the worked example (first cmp-table), so the
builder's calculator stays right after it.
All tables are computed here from the same illustrative inputs, so every number is consistent."""
import math

LANGS = ("en", "es", "pt")
MOD = "2026-12-14"


# ---------------------------------------------------------------- number formatting
def N(x, lang, d=0):
    s = f"{x:,.{d}f}"
    if lang != "en":
        s = s.replace(",", "\0").replace(".", ",").replace("\0", ".")
    return s


def P(x, lang, d=1):
    """x in percent units (18.75 -> '18.75%' / '18,75 %')."""
    return N(x, lang, d) + ("%" if lang == "en" else " %")


def _trim(x, lang, d):
    s = N(x, lang, d)
    sep = "." if lang == "en" else ","
    if sep in s:
        s = s.rstrip("0").rstrip(sep)
    return s


def _w(x, lang):
    """weights: at least 2 decimals (0.70, 0.895)."""
    return N(x, lang, 3 if round(x, 2) != round(x, 3) else 2)


def Pt(x, lang, d=2):
    """percent with trailing zeros removed (3.00 -> 3%, 10.50 -> 10.5%)."""
    return _trim(x, lang, d) + ("%" if lang == "en" else " %")


# ---------------------------------------------------------------- illustrative inputs
# Reject inference: same 5 bands as the existing parcelling example (approved, observed bad rate, declined).
RI_BANDS = [(4000, 2.0, 200), (3000, 4.0, 400), (2000, 7.0, 800), (800, 12.0, 1200), (200, 20.0, 1400)]
K = 1.5
# Cutoff: same economics as the existing worked example.
MARGIN, LOSS = 150, 650
# Score scale: 600 = 50:1 good:bad odds, PDO 20.
BASE_S, BASE_ODDS, PDO = 600, 50, 20
# Applicants per 20-point band (lower edge; None = below 500), PD taken at the band midpoint.
DIST = [(640, 700), (620, 900), (600, 1400), (580, 1700), (560, 1700), (540, 1400), (520, 1000), (500, 700), (None, 500)]


def odds_at(score):
    return BASE_ODDS * 2 ** ((score - BASE_S) / PDO)


def pd_at(score):
    return 1 / (1 + odds_at(score))


def score_for_odds(o):
    return BASE_S + PDO * math.log2(o / BASE_ODDS)


FACTOR = PDO / math.log(2)
OFFSET = BASE_S - FACTOR * math.log(BASE_ODDS)

# strategy curve
_curve = []
_cn = _cb = _cp = 0.0
for lo, n in DIST:
    mid = (lo + 10) if lo is not None else 490
    pd = pd_at(mid)
    _cn += n
    _cb += n * pd
    _cp += n * ((1 - pd) * MARGIN - pd * LOSS)
    _curve.append(dict(lo=lo, approve=_cn / 100, br=100 * _cb / _cn, mbr=100 * pd, profit=round(_cp, -2)))
_best = max(_curve, key=lambda r: r["profit"])
_c540 = next(r for r in _curve if r["lo"] == 540)
_c520 = next(r for r in _curve if r["lo"] == 520)
assert _best is _c520
BE_PD = 100 * MARGIN / (MARGIN + LOSS)
BE_ODDS = LOSS / MARGIN
BE_SCORE = score_for_odds(BE_ODDS)


# ---------------------------------------------------------------- helpers
def _links(GLC, TOPICS, lang):
    return dict(ks=GLC.KS[lang]["FILE"], br=GLC.BADRATE[lang]["FILE"], calib=GLC.CALIB[lang]["FILE"],
                swap=GLC.SWAPSET[lang]["FILE"], cutoff=TOPICS[lang].CUTOFF["FILE"], reject=TOPICS[lang].REJECT["FILE"])


def _sec(G, starts):
    return next(i for i, (h, _) in enumerate(G["SECTIONS"]) if h and h.startswith(starts))


# ================================================================ REJECT
RI_TXT = {
    "en": dict(
        TITLE="Reject inference analysis: methods, formulas and example",
        H1="Reject inference analysis: methods, formulas and a worked example",
        DESC="Reject inference analysis step by step: parcelling, hard cutoff and fuzzy augmentation with formulas and examples, the inflation factor and validation.",
        META="Thorcast.AI · Updated December 14, 2026 · {m} min read",
        DEF=('<strong>Reject inference</strong> is the set of techniques that estimate how declined credit applicants would have performed '
             'had they been approved, and add them to the training data of a scorecard, to reduce the selection bias of a sample made only of '
             'approved loans. The main methods are parcelling, hard cutoff augmentation, fuzzy augmentation and reweighting.'),
        hc_h="Hard cutoff augmentation: worked example",
        hc_p1=('<p><strong>Hard cutoff augmentation</strong> (also called simple augmentation) gives every declined applicant one firm label '
               'from its inferred probability of default (PD). Choose a threshold, label as bad every declined applicant at or above it, and as good everyone else:</p>'),
        hc_f=("label<sub>i</sub> = bad if PD<sub>i</sub> ≥ PD<sub>c</sub>, otherwise good<br>"
              "a common choice of PD<sub>c</sub>: the threshold at which the number of bad labels equals Σ PD<sub>i</sub>, the expected number of bads among the declined"),
        hc_p2=("<p>With the same 4,000 declined applicants and inferred PDs as in the parcelling example, the expected number of bads is {tot}. "
               "Hard cutoff labels the {tot} declined applicants with the highest PD as bad. Because the bands are score ranges, all of them fall in band 5 (illustrative):</p>"),
        hc_head=["Band", "Declined", "Inferred PD", "Bads, parcelling (expected)", "Bads, hard cutoff"],
        hc_p3=("<p>The total is the same, the distribution is not. Hard cutoff says that no declined applicant in bands 1 to 4 would have defaulted "
               "and that more than half of band 5 ({b5}) would. It exaggerates the separation between goods and bads, so the final model looks more "
               "confident than the data justify. Use it as a quick baseline or a sensitivity check rather than as the final method.</p>"),
        fz_h="Fuzzy augmentation: worked example",
        fz_p1=("<p><strong>Fuzzy augmentation</strong> keeps the uncertainty instead of forcing a label. Each declined applicant enters the training "
               "data twice, once as good and once as bad, with weights that add up to the weight given to the declined population:</p>"),
        fz_f=("w<sub>good,i</sub> = w<sub>R</sub> × (1 − PD<sub>i</sub>)<br>w<sub>bad,i</sub> = w<sub>R</sub> × PD<sub>i</sub><br>"
              "approved applicants keep weight 1 · w<sub>R</sub> = weight of the declined population (1 = full weight)"),
        fz_p2=("<p>A declined applicant with an inferred PD of 30% becomes a good record with weight 0.70 and a bad record with weight 0.30. "
               "Across the 4,000 declined applicants, with w<sub>R</sub> = 1 (illustrative):</p>"),
        fz_head=["Band", "Declined", "Inferred PD", "Weight as good", "Weight as bad", "Weighted goods", "Weighted bads"],
        fz_p3=("<p>The weighted bads equal the expected bads of parcelling ({tot}), with no random draw: two runs give the same model. The training "
               "set has 18,000 rows but a total weight of 14,000 and the same 8.8% bad rate. With w<sub>R</sub> = 0.5 the declined applicants count half as "
               "much. Fuzzy augmentation needs a modeling tool that accepts sample weights, and calibrated PDs, because the weights are the PDs.</p>"),
        inf_h="The inflation (extrapolation) factor",
        inf_p1=("<p>Within the same score band, declined applicants are usually riskier than approved ones: the old policy declined them for reasons "
                "the preliminary score does not fully capture, such as policy rules, analyst judgment or information outside the model. The "
                "<strong>inflation factor</strong> k raises their PD. It can be applied to the bad rate or to the odds:</p>"),
        inf_f=("on the bad rate: PD<sub>R</sub> = k × BR<sub>A</sub><br>"
               "on the odds: PD<sub>R</sub> = k × BR<sub>A</sub> ÷ (1 − BR<sub>A</sub> + k × BR<sub>A</sub>)<br>"
               "BR<sub>A</sub> = observed bad rate of the approved in the band · k = 1 means the declined behave like the approved"),
        inf_head=["Band", "Bad rate of approved", "k = 1.5 on the bad rate", "k = 1.5 on the odds", "k = 2 on the odds"],
        inf_p2=("<p>The parcelling example used k = 1.5 on the bad rate. The odds version can never exceed 100%, so it is safer for high-risk bands "
                "and large factors. There is no standard value of k: justify it with bureau outcomes of declined applicants who got credit elsewhere, "
                "with a controlled test, or with business knowledge, and report the results for a range of values.</p>"
                "<p><strong>Extrapolation</strong> is the related approach for score regions with almost no approved applicants: fit the relationship "
                "between score and log-odds on the approved (close to linear on a well-built scorecard), extend it below the old cutoff, and apply k on "
                "top if the business evidence supports it.</p>"),
        cmp_h="Reject inference methods compared",
        cmp_head=["Method", "How the declined enter training", "Strength", "Watch out for", "When to use it"],
        cmp_rows=[
            ["Parcelling", "One row each, labeled good or bad at random in the inferred proportion of its band", "Simple; works with any modeling tool",
             "Random draw: results change with the seed; depends on the bands", "A preliminary score you trust and enough records per band"],
            ["Hard cutoff", "One row each, bad above a PD threshold and good below", "Easiest to explain and implement",
             "Overstates the separation; the model becomes overconfident", "Quick baseline or sensitivity check"],
            ["Fuzzy augmentation", "Two weighted rows each: good with weight 1 − PD, bad with weight PD", "Keeps the uncertainty; reproducible",
             "Needs sample weights and calibrated PDs", "Default choice when the tool supports weights"],
            ["Reweighting", "No new rows: the approved in each band are weighted up to also represent the declined", "Invents no outcomes",
             "Assumes k = 1; adds nothing where there are no approvals", "The old policy approved some applicants in every band"],
        ],
        rw_f="weight of an approved applicant in band b = (A<sub>b</sub> + R<sub>b</sub>) ÷ A<sub>b</sub> · A = approved, R = declined",
        rw_p=("<p>In the example, band 1 gets (4,000 + 200) ÷ 4,000 = 1.05 and band 5 gets (200 + 1,400) ÷ 200 = 8: 200 approved applicants now "
              "carry the weight of 1,600, which makes the model sensitive to a few cases, so cap the weights. Whichever method you choose, measure the "
              "result on real outcomes with the <a href=\"{ks}\">KS statistic</a> and Gini, check the <a href=\"{calib}\">calibration</a> of the final PDs, "
              "and compare the <a href=\"{br}\">bad rate</a> of swap-ins and swap-outs in a <a href=\"{swap}\">swap set analysis</a>.</p>"),
        band_lbl=["1 (lowest risk)", "2", "3", "4", "5 (highest risk)"],
        total="Total",
        faq_new=("What is the difference between hard cutoff and fuzzy augmentation?",
                 "Hard cutoff gives each declined applicant one label: bad if its inferred probability of default is above a threshold, good otherwise. "
                 "Fuzzy augmentation adds each declined applicant twice, as good with weight 1 − PD and as bad with weight PD, so it keeps the uncertainty "
                 "instead of forcing a label."),
    ),
    "es": dict(
        TITLE="Análisis de inferencia de rechazados: métodos y ejemplo",
        H1="Análisis de inferencia de rechazados: métodos, fórmulas y ejemplos",
        DESC="Análisis de inferencia de rechazados paso a paso: parcelling, corte duro y fuzzy augmentation con fórmulas y ejemplos, factor de inflación y validación.",
        META="Thorcast.AI · Actualizada el 14 de diciembre de 2026 · {m} min de lectura",
        DEF=('La <strong>inferencia de rechazados</strong> (reject inference) es el conjunto de técnicas que estiman cómo se habrían comportado los '
             'solicitantes de crédito rechazados si hubieran sido aprobados, y los suman a los datos de entrenamiento de un score para reducir el sesgo '
             'de selección de una muestra hecha solo de créditos aprobados. Los métodos principales son parcelling, corte duro (hard cutoff), '
             'fuzzy augmentation y reponderación.'),
        hc_h="Aumentación con corte duro (hard cutoff): ejemplo",
        hc_p1=('<p>La <strong>aumentación con corte duro</strong> (hard cutoff o simple augmentation) le asigna a cada rechazado una sola etiqueta '
               'firme a partir de su probabilidad de incumplimiento (PD) inferida. Se elige un umbral: los rechazados con PD igual o superior se marcan como malos, y el resto como buenos:</p>'),
        hc_f=("etiqueta<sub>i</sub> = malo si PD<sub>i</sub> ≥ PD<sub>c</sub>; si no, bueno<br>"
              "una elección habitual de PD<sub>c</sub>: el umbral con el que el número de malos marcados es igual a Σ PD<sub>i</sub>, los malos esperados entre los rechazados"),
        hc_p2=("<p>Con los mismos 4.000 rechazados y las PD inferidas del ejemplo de parcelling, los malos esperados son {tot}. El corte duro marca como "
               "malos a los {tot} rechazados con la PD más alta. Como los tramos son rangos de score, todos caen en el tramo 5 (cifras ilustrativas):</p>"),
        hc_head=["Tramo", "Rechazados", "PD inferida", "Malos con parcelling (esperados)", "Malos con corte duro"],
        hc_p3=("<p>El total es el mismo, pero la distribución no. El corte duro dice que ningún rechazado de los tramos 1 a 4 habría caído en "
               "incumplimiento y que más de la mitad del tramo 5 ({b5}) sí. Exagera la separación entre buenos y malos, y el modelo final parece más "
               "seguro de lo que los datos permiten. Úsalo como punto de partida rápido o como prueba de sensibilidad, no como método final.</p>"),
        fz_h="Fuzzy augmentation: ejemplo",
        fz_p1=("<p>La <strong>fuzzy augmentation</strong> (aumentación difusa) conserva la incertidumbre en vez de forzar una etiqueta. Cada rechazado "
               "entra dos veces a los datos de entrenamiento, una como bueno y otra como malo, con pesos que suman el peso asignado a la población rechazada:</p>"),
        fz_f=("w<sub>bueno,i</sub> = w<sub>R</sub> × (1 − PD<sub>i</sub>)<br>w<sub>malo,i</sub> = w<sub>R</sub> × PD<sub>i</sub><br>"
              "los aprobados mantienen peso 1 · w<sub>R</sub> = peso de la población rechazada (1 = peso completo)"),
        fz_p2=("<p>Un rechazado con PD inferida de 30 % se convierte en un registro bueno con peso 0,70 y uno malo con peso 0,30. Sobre los 4.000 "
               "rechazados, con w<sub>R</sub> = 1 (cifras ilustrativas):</p>"),
        fz_head=["Tramo", "Rechazados", "PD inferida", "Peso como bueno", "Peso como malo", "Buenos ponderados", "Malos ponderados"],
        fz_p3=("<p>Los malos ponderados igualan a los malos esperados del parcelling ({tot}), sin sorteo: dos corridas dan el mismo modelo. La muestra "
               "de entrenamiento tiene 18.000 filas, pero un peso total de 14.000 y la misma tasa de malos de 8,8 %. Con w<sub>R</sub> = 0,5, los rechazados "
               "pesan la mitad. La fuzzy augmentation requiere una herramienta de modelamiento que acepte pesos por registro y PD calibradas, porque los pesos son las PD.</p>"),
        inf_h="El factor de inflación (extrapolación)",
        inf_p1=("<p>Dentro de un mismo tramo de score, los rechazados suelen ser más riesgosos que los aprobados: la política anterior los rechazó por "
                "razones que el score preliminar no captura del todo, como reglas de política, el criterio del analista o información fuera del modelo. "
                "El <strong>factor de inflación</strong> k sube su PD. Se puede aplicar sobre la tasa de malos o sobre los odds:</p>"),
        inf_f=("sobre la tasa de malos: PD<sub>R</sub> = k × TM<sub>A</sub><br>"
               "sobre los odds: PD<sub>R</sub> = k × TM<sub>A</sub> ÷ (1 − TM<sub>A</sub> + k × TM<sub>A</sub>)<br>"
               "TM<sub>A</sub> = tasa de malos observada de los aprobados del tramo · k = 1 supone que los rechazados se comportan como los aprobados"),
        inf_head=["Tramo", "Tasa de malos de aprobados", "k = 1,5 sobre la tasa", "k = 1,5 sobre los odds", "k = 2 sobre los odds"],
        inf_p2=("<p>El ejemplo de parcelling usó k = 1,5 sobre la tasa de malos. La versión sobre los odds nunca supera el 100 %, así que es más "
                "segura en los tramos de alto riesgo y con factores grandes. No hay un valor estándar de k: justifícalo con el desempeño en el buró de "
                "rechazados que obtuvieron crédito en otra entidad, con una prueba controlada o con el conocimiento del negocio, y reporta los resultados para un rango de valores.</p>"
                "<p>La <strong>extrapolación</strong> es la variante para zonas de score casi sin aprobados: ajusta la relación entre score y log-odds en "
                "los aprobados (casi lineal en un score bien construido), extiéndela bajo el corte antiguo y aplica k encima si la evidencia del negocio lo respalda.</p>"),
        cmp_h="Comparación de métodos de inferencia de rechazados",
        cmp_head=["Método", "Cómo entran los rechazados", "Fortaleza", "Cuidado con", "Cuándo usarlo"],
        cmp_rows=[
            ["Parcelling", "Una fila cada uno, marcada como buena o mala al azar según la proporción inferida de su tramo", "Simple; funciona con cualquier herramienta",
             "Sorteo: el resultado cambia con la semilla; depende de los tramos", "Score preliminar confiable y suficientes registros por tramo"],
            ["Corte duro", "Una fila cada uno: malo sobre un umbral de PD y bueno bajo él", "El más fácil de explicar e implementar",
             "Exagera la separación; el modelo queda sobreconfiado", "Punto de partida rápido o prueba de sensibilidad"],
            ["Fuzzy augmentation", "Dos filas ponderadas cada uno: bueno con peso 1 − PD, malo con peso PD", "Conserva la incertidumbre; reproducible",
             "Requiere pesos por registro y PD calibradas", "Opción por defecto si la herramienta acepta pesos"],
            ["Reponderación", "Sin filas nuevas: los aprobados de cada tramo se ponderan para representar también a los rechazados", "No inventa desempeños",
             "Supone k = 1; no aporta donde no hay aprobados", "La política anterior aprobó a algunos solicitantes en todos los tramos"],
        ],
        rw_f="peso de un aprobado del tramo b = (A<sub>b</sub> + R<sub>b</sub>) ÷ A<sub>b</sub> · A = aprobados, R = rechazados",
        rw_p=("<p>En el ejemplo, el tramo 1 recibe (4.000 + 200) ÷ 4.000 = 1,05 y el tramo 5, (200 + 1.400) ÷ 200 = 8: 200 aprobados cargan con el "
              "peso de 1.600, lo que vuelve al modelo sensible a pocos casos, así que pon un tope a los pesos. Cualquiera sea el método, mide el resultado "
              "sobre desempeños reales con el <a href=\"{ks}\">estadístico KS</a> y el Gini, revisa la <a href=\"{calib}\">calibración</a> de las PD finales "
              "y compara la <a href=\"{br}\">tasa de malos</a> de swap-ins y swap-outs en un <a href=\"{swap}\">análisis de swap set</a>.</p>"),
        band_lbl=["1 (menor riesgo)", "2", "3", "4", "5 (mayor riesgo)"],
        total="Total",
        faq_new=("¿Qué diferencia hay entre el corte duro y la fuzzy augmentation?",
                 "El corte duro le da a cada rechazado una sola etiqueta: malo si su probabilidad de incumplimiento inferida supera un umbral y bueno si no. "
                 "La fuzzy augmentation suma a cada rechazado dos veces, como bueno con peso 1 − PD y como malo con peso PD, así que conserva la "
                 "incertidumbre en vez de forzar una etiqueta."),
    ),
    "pt": dict(
        TITLE="Análise de inferência de rejeitados: métodos e exemplo",
        H1="Análise de inferência de rejeitados: métodos, fórmulas e exemplos",
        DESC="Análise de inferência de rejeitados passo a passo: parcelling, corte rígido e fuzzy augmentation com fórmulas e exemplos, fator de inflação e validação.",
        META="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · {m} min de leitura",
        DEF=('A <strong>inferência de rejeitados</strong> (reject inference) é o conjunto de técnicas que estimam como os proponentes de crédito '
             'recusados teriam se comportado se tivessem sido aprovados, e os somam aos dados de treino de um score para reduzir o viés de seleção de '
             'uma amostra feita só de créditos aprovados. Os métodos principais são parcelling, corte rígido (hard cutoff), fuzzy augmentation e reponderação.'),
        hc_h="Aumentação com corte rígido (hard cutoff): exemplo",
        hc_p1=('<p>A <strong>aumentação com corte rígido</strong> (hard cutoff ou simple augmentation) dá a cada recusado um único rótulo firme a '
               'partir da sua probabilidade de inadimplência (PD) inferida. Escolhe-se um limite: os recusados com PD igual ou acima dele viram maus, e o resto, bons:</p>'),
        hc_f=("rótulo<sub>i</sub> = mau se PD<sub>i</sub> ≥ PD<sub>c</sub>; caso contrário, bom<br>"
              "uma escolha comum de PD<sub>c</sub>: o limite em que o número de maus rotulados é igual a Σ PD<sub>i</sub>, os maus esperados entre os recusados"),
        hc_p2=("<p>Com os mesmos 4.000 recusados e as PD inferidas do exemplo de parcelling, os maus esperados são {tot}. O corte rígido rotula como "
               "maus os {tot} recusados com a PD mais alta. Como as faixas são intervalos de score, todos caem na faixa 5 (cifras ilustrativas):</p>"),
        hc_head=["Faixa", "Recusados", "PD inferida", "Maus com parcelling (esperados)", "Maus com corte rígido"],
        hc_p3=("<p>O total é o mesmo, a distribuição não. O corte rígido diz que nenhum recusado das faixas 1 a 4 teria ficado inadimplente e que "
               "mais da metade da faixa 5 ({b5}) ficaria. Ele exagera a separação entre bons e maus, e o modelo final parece mais seguro do que os dados "
               "permitem. Use-o como ponto de partida rápido ou teste de sensibilidade, não como método final.</p>"),
        fz_h="Fuzzy augmentation: exemplo",
        fz_p1=("<p>A <strong>fuzzy augmentation</strong> (aumentação difusa) mantém a incerteza em vez de forçar um rótulo. Cada recusado entra duas "
               "vezes nos dados de treino, uma como bom e outra como mau, com pesos que somam o peso dado à população recusada:</p>"),
        fz_f=("w<sub>bom,i</sub> = w<sub>R</sub> × (1 − PD<sub>i</sub>)<br>w<sub>mau,i</sub> = w<sub>R</sub> × PD<sub>i</sub><br>"
              "os aprovados mantêm peso 1 · w<sub>R</sub> = peso da população recusada (1 = peso total)"),
        fz_p2=("<p>Um recusado com PD inferida de 30 % vira um registro bom com peso 0,70 e um mau com peso 0,30. Nos 4.000 recusados, com "
               "w<sub>R</sub> = 1 (cifras ilustrativas):</p>"),
        fz_head=["Faixa", "Recusados", "PD inferida", "Peso como bom", "Peso como mau", "Bons ponderados", "Maus ponderados"],
        fz_p3=("<p>Os maus ponderados igualam os maus esperados do parcelling ({tot}), sem sorteio: duas execuções dão o mesmo modelo. A base de "
               "treino tem 18.000 linhas, mas peso total de 14.000 e a mesma taxa de maus de 8,8 %. Com w<sub>R</sub> = 0,5, os recusados pesam a metade. "
               "A fuzzy augmentation exige uma ferramenta de modelagem que aceite pesos por registro e PD calibradas, porque os pesos são as PD.</p>"),
        inf_h="O fator de inflação (extrapolação)",
        inf_p1=("<p>Dentro da mesma faixa de score, os recusados costumam ser mais arriscados que os aprovados: a política anterior os recusou por "
                "motivos que o score preliminar não captura por completo, como regras de política, julgamento do analista ou informação fora do modelo. "
                "O <strong>fator de inflação</strong> k eleva a PD deles. Pode ser aplicado à taxa de maus ou às odds:</p>"),
        inf_f=("na taxa de maus: PD<sub>R</sub> = k × TM<sub>A</sub><br>"
               "nas odds: PD<sub>R</sub> = k × TM<sub>A</sub> ÷ (1 − TM<sub>A</sub> + k × TM<sub>A</sub>)<br>"
               "TM<sub>A</sub> = taxa de maus observada dos aprovados da faixa · k = 1 supõe que os recusados se comportam como os aprovados"),
        inf_head=["Faixa", "Taxa de maus dos aprovados", "k = 1,5 na taxa", "k = 1,5 nas odds", "k = 2 nas odds"],
        inf_p2=("<p>O exemplo de parcelling usou k = 1,5 na taxa de maus. A versão nas odds nunca passa de 100 %, por isso é mais segura nas faixas de "
                "alto risco e com fatores grandes. Não existe um valor padrão de k: justifique-o com o desempenho no bureau de recusados que obtiveram "
                "crédito em outra instituição, com um teste controlado ou com o conhecimento do negócio, e reporte os resultados para uma faixa de valores.</p>"
                "<p>A <strong>extrapolação</strong> é a variante para regiões de score quase sem aprovados: ajuste a relação entre score e log-odds nos "
                "aprovados (quase linear num score bem construído), estenda-a abaixo do corte antigo e aplique k por cima se a evidência do negócio sustentar.</p>"),
        cmp_h="Comparação dos métodos de inferência de rejeitados",
        cmp_head=["Método", "Como os recusados entram", "Ponto forte", "Cuidado com", "Quando usar"],
        cmp_rows=[
            ["Parcelling", "Uma linha cada, rotulada como boa ou má ao acaso na proporção inferida da sua faixa", "Simples; funciona com qualquer ferramenta",
             "Sorteio: o resultado muda com a semente; depende das faixas", "Score preliminar confiável e registros suficientes por faixa"],
            ["Corte rígido", "Uma linha cada: mau acima de um limite de PD e bom abaixo", "O mais fácil de explicar e implementar",
             "Exagera a separação; o modelo fica confiante demais", "Ponto de partida rápido ou teste de sensibilidade"],
            ["Fuzzy augmentation", "Duas linhas ponderadas cada: bom com peso 1 − PD, mau com peso PD", "Mantém a incerteza; reproduzível",
             "Exige pesos por registro e PD calibradas", "Escolha padrão quando a ferramenta aceita pesos"],
            ["Reponderação", "Sem linhas novas: os aprovados de cada faixa recebem peso para representar também os recusados", "Não inventa desempenhos",
             "Supõe k = 1; não ajuda onde não há aprovados", "A política anterior aprovou alguns proponentes em todas as faixas"],
        ],
        rw_f="peso de um aprovado da faixa b = (A<sub>b</sub> + R<sub>b</sub>) ÷ A<sub>b</sub> · A = aprovados, R = recusados",
        rw_p=("<p>No exemplo, a faixa 1 recebe (4.000 + 200) ÷ 4.000 = 1,05 e a faixa 5, (200 + 1.400) ÷ 200 = 8: 200 aprovados carregam o peso de "
              "1.600, o que deixa o modelo sensível a poucos casos, então limite os pesos. Seja qual for o método, meça o resultado em desempenhos reais "
              "com a <a href=\"{ks}\">estatística KS</a> e o Gini, confira a <a href=\"{calib}\">calibração</a> das PD finais e compare a "
              "<a href=\"{br}\">taxa de maus</a> de swap-ins e swap-outs numa <a href=\"{swap}\">análise de swap set</a>.</p>"),
        band_lbl=["1 (menor risco)", "2", "3", "4", "5 (maior risco)"],
        total="Total",
        faq_new=("Qual a diferença entre corte rígido e fuzzy augmentation?",
                 "O corte rígido dá a cada recusado um único rótulo: mau se a probabilidade de inadimplência inferida passa de um limite, bom se não. "
                 "A fuzzy augmentation inclui cada recusado duas vezes, como bom com peso 1 − PD e como mau com peso PD, e assim mantém a incerteza em "
                 "vez de forçar um rótulo."),
    ),
}


def _reject(GLC, TOPICS, lang):
    T = RI_TXT[lang]
    L = _links(GLC, TOPICS, lang)
    F = GLC.FORMULA.format
    G = TOPICS[lang].REJECT
    inf = [K * br for _, br, _ in RI_BANDS]                      # % inferred PD (k on the bad rate)
    exp_b = [r * p / 100 for (_, _, r), p in zip(RI_BANDS, inf)]
    tot = round(sum(exp_b))
    tot_r = sum(r for _, _, r in RI_BANDS)
    # hard cutoff: the `tot` riskiest declined are bad -> fill from the highest-risk band down
    left, hard = tot, []
    for _, _, r in reversed(RI_BANDS):
        take = min(left, r)
        hard.insert(0, take)
        left -= take
    b5 = Pt(100 * hard[-1] / RI_BANDS[-1][2], lang, 1)
    hc_rows = [[T["band_lbl"][i], N(r, lang), Pt(inf[i], lang), N(exp_b[i], lang), N(hard[i], lang)] for i, (_, _, r) in enumerate(RI_BANDS)]
    hc_rows.append([T["total"], N(tot_r, lang), Pt(100 * tot / tot_r, lang, 1), N(tot, lang), N(sum(hard), lang)])
    fz_rows = [[T["band_lbl"][i], N(r, lang), Pt(inf[i], lang), _w(1 - inf[i] / 100, lang), _w(inf[i] / 100, lang),
                N(r * (1 - inf[i] / 100), lang), N(exp_b[i], lang)] for i, (_, _, r) in enumerate(RI_BANDS)]
    fz_rows.append([T["total"], N(tot_r, lang), Pt(100 * tot / tot_r, lang, 1), "", "", N(tot_r - tot, lang), N(tot, lang)])
    odd = lambda br, k: 100 * k * br / (1 - br + k * br)
    inf_rows = [[T["band_lbl"][i], Pt(br, lang), P(K * br, lang, 1), P(odd(br / 100, K), lang, 1), P(odd(br / 100, 2), lang, 1)]
                for i, (_, br, _) in enumerate(RI_BANDS)]
    new = [
        (T["hc_h"], T["hc_p1"] + F(T["hc_f"]) + T["hc_p2"].format(tot=N(tot, lang)) + GLC.table(T["hc_head"], hc_rows) + T["hc_p3"].format(b5=b5)),
        (T["fz_h"], T["fz_p1"] + F(T["fz_f"]) + T["fz_p2"] + GLC.table(T["fz_head"], fz_rows) + T["fz_p3"].format(tot=N(tot, lang))),
        (T["inf_h"], T["inf_p1"] + F(T["inf_f"]) + GLC.table(T["inf_head"], inf_rows) + T["inf_p2"]),
        (T["cmp_h"], GLC.table(T["cmp_head"], [[f"<strong>{r[0]}</strong>"] + r[1:] for r in T["cmp_rows"]]) + F(T["rw_f"]) + T["rw_p"].format(**L)),
    ]
    secs = list(G["SECTIONS"])
    i3 = next(i for i, (h, x) in enumerate(secs) if 'class="cmp-table"' in x)  # parcelling worked example (Step 3)
    secs[i3 + 1:i3 + 1] = new
    faq = list(G["FAQ"])
    if not any(q == T["faq_new"][0] for q, _ in faq):
        faq.append(T["faq_new"])
    G.update(TITLE=T["TITLE"], H1=T["H1"], DESC=T["DESC"], DEF=T["DEF"], SECTIONS=secs, FAQ=faq[:6], MODIFIED=MOD)
    G["META"] = T["META"].format(m=_read_min(G))


# ================================================================ CUTOFF
CO_TXT = {
    "en": dict(
        TITLE="Credit Cutoff Optimization & Approval Cutoff Calculator",
        H1="Credit cutoff optimization: how to set the approval cutoff that maximizes profit",
        DESC="Credit cutoff optimization step by step: break-even PD formula, strategy curve, score-to-odds table, cutoffs by segment and a free calculator.",
        META="Thorcast.AI · Updated December 14, 2026 · {m} min read",
        def_old="</strong> is choosing the score threshold",
        def_new="</strong> (also called approval cutoff optimization) is choosing the score threshold",
        so_h="From score to odds to PD",
        so_p1=("<p>Most scorecards are scaled so that a fixed number of points doubles the odds. With the common convention of 600 points = "
               "odds of 50:1 (good:bad) and 20 points to double the odds (PDO = 20):</p>"),
        so_f=("Score = Offset + Factor × ln(odds)<br>Factor = PDO ÷ ln 2 = 20 ÷ 0.693 = {fac}<br>Offset = 600 − {fac} × ln 50 = {off}<br>"
              "odds = 50 × 2<sup>(Score − 600) ÷ 20</sup> · PD = 1 ÷ (1 + odds)"),
        so_head=["Score", "Odds (good:bad)", "PD"],
        so_p2=("<p>The break-even rule translates directly into a cutoff score. Break-even odds are loss ÷ margin: with the economics of the example "
               "(margin {m}, loss {l}) that is {l} ÷ {m} = {bo}:1, a PD of {bp}, and a score of 600 + 20 × log<sub>2</sub>({bo} ÷ 50) ≈ {bsx}. Approve {bs} "
               "and above. This holds only if the score is <a href=\"{calib}\">calibrated</a>: the scaling is a convention, so check the real odds at each "
               "score on recent outcomes, for example with the observed <a href=\"{br}\">bad rate</a> by score band.</p>"),
        sc_h="Reading the strategy curve",
        sc_p1=("<p>A strategy curve (or strategy table) shows what happens to the portfolio at every possible cutoff. Below, 10,000 applicants on the "
               "scale above, with the PD of each 20-point band taken at its midpoint and the same economics (margin {m}, loss {l}). All figures are "
               "illustrative:</p>"),
        sc_head=["Cutoff (approve score ≥)", "Approval rate", "Bad rate of approved", "Bad rate of the last band added", "Expected profit"],
        approve_all="Approve all",
        sc_read="<p>How to read it:</p>",
        sc_items=[
            "<strong>Approval rate and bad rate rise together</strong> as the cutoff falls. That trade-off alone does not choose the cutoff.",
            "<strong>Look at the marginal bad rate, not the average.</strong> At a cutoff of 520 the approved bad rate is {br520}, far below the "
            "break-even PD of {bp}, yet the last band added (520–539) defaults at {mbr520}, almost exactly at break-even, and adds only {gain} of profit. "
            "The average hides the marginal band.",
            "<strong>Profit peaks where the marginal PD crosses the break-even PD</strong>: between 540 and 520, consistent with the break-even score of "
            "{bsx} found above. Below 520 every band added loses money.",
            "<strong>The top of the curve is flat.</strong> A cutoff of 540 gives up {gain} of profit (less than {pct}) in exchange for {dappr} points "
            "less approval and a bad rate of {br540} instead of {br520}. Where the curve is flat, risk appetite, capital and volume goals decide.",
        ],
        swap_add=("<p>See <a href=\"{swap}\">swap set analysis</a> for the full method and how to read the swap-in and swap-out bad rates.</p>"),
        seg_p1="<p>Illustrative example on the same score scale and with the same margin ({m}), where only the loss on a default differs by segment:</p>",
        seg_head=["Segment", "Margin", "Loss on default", "Break-even PD", "Break-even odds", "Cutoff score"],
        seg_names=["Existing customers", "Blended (single cutoff)", "New customers, digital channel"],
        seg_p2=("<p>A single cutoff at {s1} declines profitable existing customers scoring {s0}–{s1m} and approves loss-making new customers "
                "scoring {s1}–{s2m}. Two conditions before splitting: the score must be calibrated in each segment (the same score has to mean the same "
                "PD, or each segment needs its own score-to-PD mapping), and each segment needs enough volume and defaults to measure its own bad rate.</p>"),
        ks_item=("Setting the cutoff at the score where the <a href=\"{ks}\">KS statistic</a> peaks. That point maximizes the separation between goods "
                 "and bads, not profit: it ignores margins and losses, so it matches the profit-optimal cutoff only by coincidence."),
    ),
    "es": dict(
        TITLE="Optimización del punto de corte en crédito + calculadora",
        H1="Optimización del punto de corte en crédito: cómo fijar el corte que maximiza la utilidad",
        DESC="Optimización del punto de corte paso a paso: PD de equilibrio, curva de estrategia, tabla score–odds–PD, cortes por segmento y calculadora gratuita.",
        META="Thorcast.AI · Actualizada el 14 de diciembre de 2026 · {m} min de lectura",
        def_old="<strong>Optimizar el punto de corte</strong> es elegir el umbral de score",
        def_new="La <strong>optimización del punto de corte</strong> en crédito (o del corte de aprobación) consiste en elegir el umbral de score",
        so_h="Del score a los odds y a la PD",
        so_p1=("<p>La mayoría de los scores se escalan para que un número fijo de puntos duplique los odds. Con la convención habitual de 600 puntos = "
               "odds de 50:1 (buenos:malos) y 20 puntos para duplicar los odds (PDO = 20):</p>"),
        so_f=("Score = Offset + Factor × ln(odds)<br>Factor = PDO ÷ ln 2 = 20 ÷ 0,693 = {fac}<br>Offset = 600 − {fac} × ln 50 = {off}<br>"
              "odds = 50 × 2<sup>(Score − 600) ÷ 20</sup> · PD = 1 ÷ (1 + odds)"),
        so_head=["Score", "Odds (buenos:malos)", "PD"],
        so_p2=("<p>La regla de equilibrio se traduce directamente en un score de corte. Los odds de equilibrio son pérdida ÷ margen: con la economía del "
               "ejemplo (margen {m}, pérdida {l}) dan {l} ÷ {m} = {bo}:1, una PD de {bp} y un score de 600 + 20 × log<sub>2</sub>({bo} ÷ 50) ≈ {bsx}. Se aprueba "
               "desde {bs}. Esto vale solo si el score está <a href=\"{calib}\">calibrado</a>: la escala es una convención, así que revisa los odds reales "
               "de cada score con desempeños recientes, por ejemplo con la <a href=\"{br}\">tasa de malos</a> observada por tramo de score.</p>"),
        sc_h="Cómo leer la curva de estrategia",
        sc_p1=("<p>Una curva (o tabla) de estrategia muestra qué le pasa a la cartera con cada punto de corte posible. Abajo, 10.000 solicitantes en la "
               "escala anterior, con la PD de cada tramo de 20 puntos tomada en su punto medio y la misma economía (margen {m}, pérdida {l}). Todas las "
               "cifras son ilustrativas:</p>"),
        sc_head=["Corte (aprueba score ≥)", "Tasa de aprobación", "Tasa de malos de aprobados", "Tasa de malos del último tramo", "Utilidad esperada"],
        approve_all="Aprobar a todos",
        sc_read="<p>Cómo leerla:</p>",
        sc_items=[
            "<strong>La tasa de aprobación y la tasa de malos suben juntas</strong> a medida que baja el corte. Esa relación por sí sola no elige el corte.",
            "<strong>Mira la tasa de malos marginal, no el promedio.</strong> Con corte en 520, la tasa de malos de los aprobados es {br520}, muy bajo la "
            "PD de equilibrio de {bp}; pero el último tramo sumado (520–539) cae en incumplimiento en un {mbr520}, casi justo en el equilibrio, y aporta "
            "apenas {gain} de utilidad. El promedio esconde al tramo marginal.",
            "<strong>La utilidad es máxima donde la PD marginal cruza la PD de equilibrio</strong>: entre 540 y 520, en línea con el score de equilibrio "
            "de {bsx} calculado arriba. Bajo 520, cada tramo sumado pierde dinero.",
            "<strong>La cima de la curva es plana.</strong> Un corte en 540 renuncia a {gain} de utilidad (menos de {pct}) a cambio de {dappr} puntos "
            "menos de aprobación y una tasa de malos de {br540} en vez de {br520}. Donde la curva es plana, deciden el apetito de riesgo, el capital y "
            "las metas de volumen.",
        ],
        swap_add=("<p>El método completo y cómo leer las tasas de malos de swap-ins y swap-outs están en <a href=\"{swap}\">análisis de swap set</a>.</p>"),
        seg_p1="<p>Ejemplo ilustrativo con la misma escala de score y el mismo margen ({m}), donde solo cambia la pérdida por incumplimiento según el segmento:</p>",
        seg_head=["Segmento", "Margen", "Pérdida por incumplimiento", "PD de equilibrio", "Odds de equilibrio", "Score de corte"],
        seg_names=["Clientes actuales", "Promedio (un solo corte)", "Clientes nuevos, canal digital"],
        seg_p2=("<p>Un solo corte en {s1} rechaza a clientes actuales rentables con score entre {s0} y {s1m}, y aprueba a clientes nuevos que pierden "
                "dinero con score entre {s1} y {s2m}. Dos condiciones antes de separar: el score debe estar calibrado en cada segmento (el mismo score tiene "
                "que significar la misma PD, o cada segmento necesita su propia relación score–PD), y cada segmento necesita volumen e incumplimientos "
                "suficientes para medir su propia tasa de malos.</p>"),
        ks_item=("Fijar el corte en el score donde el <a href=\"{ks}\">estadístico KS</a> es máximo. Ese punto maximiza la separación entre buenos y "
                 "malos, no la utilidad: ignora márgenes y pérdidas, así que coincide con el corte óptimo solo por casualidad."),
    ),
    "pt": dict(
        TITLE="Otimização do ponto de corte no crédito: guia e calculadora",
        H1="Otimização do ponto de corte no crédito: como definir o corte que maximiza o lucro",
        DESC="Otimização do ponto de corte passo a passo: PD de equilíbrio, curva de estratégia, tabela score–odds–PD, cortes por segmento e calculadora gratuita.",
        META="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · {m} min de leitura",
        def_old="<strong>Otimizar o ponto de corte</strong> é escolher o limite de score",
        def_new="A <strong>otimização do ponto de corte</strong> no crédito (ou do corte de aprovação) consiste em escolher o limite de score",
        so_h="Do score às odds e à PD",
        so_p1=("<p>A maioria dos scores é escalada para que um número fixo de pontos dobre as odds. Com a convenção comum de 600 pontos = odds de "
               "50:1 (bons:maus) e 20 pontos para dobrar as odds (PDO = 20):</p>"),
        so_f=("Score = Offset + Fator × ln(odds)<br>Fator = PDO ÷ ln 2 = 20 ÷ 0,693 = {fac}<br>Offset = 600 − {fac} × ln 50 = {off}<br>"
              "odds = 50 × 2<sup>(Score − 600) ÷ 20</sup> · PD = 1 ÷ (1 + odds)"),
        so_head=["Score", "Odds (bons:maus)", "PD"],
        so_p2=("<p>A regra de equilíbrio vira diretamente um score de corte. As odds de equilíbrio são perda ÷ margem: com a economia do exemplo "
               "(margem {m}, perda {l}) dão {l} ÷ {m} = {bo}:1, uma PD de {bp} e um score de 600 + 20 × log<sub>2</sub>({bo} ÷ 50) ≈ {bsx}. Aprova-se a partir "
               "de {bs}. Isso só vale se o score estiver <a href=\"{calib}\">calibrado</a>: a escala é uma convenção, então confira as odds reais de cada "
               "score com desempenhos recentes, por exemplo com a <a href=\"{br}\">taxa de maus</a> observada por faixa de score.</p>"),
        sc_h="Como ler a curva de estratégia",
        sc_p1=("<p>Uma curva (ou tabela) de estratégia mostra o que acontece com a carteira em cada ponto de corte possível. Abaixo, 10.000 proponentes "
               "na escala acima, com a PD de cada faixa de 20 pontos tomada no ponto médio e a mesma economia (margem {m}, perda {l}). Todas as cifras "
               "são ilustrativas:</p>"),
        sc_head=["Corte (aprova score ≥)", "Taxa de aprovação", "Taxa de maus dos aprovados", "Taxa de maus da última faixa", "Lucro esperado"],
        approve_all="Aprovar todos",
        sc_read="<p>Como ler:</p>",
        sc_items=[
            "<strong>A taxa de aprovação e a taxa de maus sobem juntas</strong> à medida que o corte desce. Essa relação sozinha não escolhe o corte.",
            "<strong>Olhe a taxa de maus marginal, não a média.</strong> Com corte em 520, a taxa de maus dos aprovados é {br520}, bem abaixo da PD de "
            "equilíbrio de {bp}; mas a última faixa incluída (520–539) fica inadimplente em {mbr520}, quase exatamente no equilíbrio, e acrescenta só "
            "{gain} de lucro. A média esconde a faixa marginal.",
            "<strong>O lucro é máximo onde a PD marginal cruza a PD de equilíbrio</strong>: entre 540 e 520, coerente com o score de equilíbrio de {bsx} "
            "calculado acima. Abaixo de 520, cada faixa incluída dá prejuízo.",
            "<strong>O topo da curva é plano.</strong> Um corte em 540 abre mão de {gain} de lucro (menos de {pct}) em troca de {dappr} pontos a menos "
            "de aprovação e uma taxa de maus de {br540} em vez de {br520}. Onde a curva é plana, decidem o apetite de risco, o capital e as metas de volume.",
        ],
        swap_add=("<p>O método completo e como ler as taxas de maus de swap-ins e swap-outs estão em <a href=\"{swap}\">análise de swap set</a>.</p>"),
        seg_p1="<p>Exemplo ilustrativo com a mesma escala de score e a mesma margem ({m}), em que só a perda na inadimplência muda por segmento:</p>",
        seg_head=["Segmento", "Margem", "Perda na inadimplência", "PD de equilíbrio", "Odds de equilíbrio", "Score de corte"],
        seg_names=["Clientes atuais", "Média (corte único)", "Clientes novos, canal digital"],
        seg_p2=("<p>Um corte único em {s1} recusa clientes atuais lucrativos com score entre {s0} e {s1m} e aprova clientes novos que dão prejuízo "
                "com score entre {s1} e {s2m}. Duas condições antes de separar: o score precisa estar calibrado em cada segmento (o mesmo score tem que "
                "significar a mesma PD, ou cada segmento precisa da sua própria relação score–PD), e cada segmento precisa de volume e inadimplências "
                "suficientes para medir a sua própria taxa de maus.</p>"),
        ks_item=("Definir o corte no score em que a <a href=\"{ks}\">estatística KS</a> é máxima. Esse ponto maximiza a separação entre bons e maus, "
                 "não o lucro: ignora margens e perdas, então só coincide com o corte ótimo por acaso."),
    ),
}


def _cutoff(GLC, TOPICS, lang):
    T = CO_TXT[lang]
    L = _links(GLC, TOPICS, lang)
    F = GLC.FORMULA.format
    G = TOPICS[lang].CUTOFF
    bs = math.ceil(BE_SCORE)
    common = dict(m=N(MARGIN, lang), l=N(LOSS, lang), bo=N(BE_ODDS, lang, 2), bp=P(BE_PD, lang, 2), bs=bs, bsx=N(BE_SCORE, lang, 1), **L)
    # score -> odds -> PD
    so_rows = []
    for s in range(500, 661, 20):
        o = odds_at(s)
        so_rows.append([str(s), (N(o, lang, 1) if o < 20 else N(o, lang)) + ":1", P(100 * pd_at(s), lang, 2)])
    so = (T["so_p1"] + F(T["so_f"].format(fac=N(FACTOR, lang, 2), off=N(OFFSET, lang, 2))) + GLC.table(T["so_head"], so_rows)
          + T["so_p2"].format(**common))
    # strategy curve
    sc_rows = []
    for r in _curve:
        cut = str(r["lo"]) if r["lo"] is not None else T["approve_all"]
        row = [cut, Pt(r["approve"], lang, 0), P(r["br"], lang, 1), P(r["mbr"], lang, 1), N(r["profit"], lang)]
        if r is _best:
            row = [f"<strong>{c}</strong>" for c in row]
        sc_rows.append(row)
    gain = _c520["profit"] - _c540["profit"]
    vals = dict(common, br520=P(_c520["br"], lang, 1), br540=P(_c540["br"], lang, 1), mbr520=P(_c520["mbr"], lang, 1),
                gain=N(gain, lang), pct=Pt(math.ceil(1000 * gain / _c520["profit"]) / 10, lang, 1),
                dappr=N(_c520["approve"] - _c540["approve"], lang))
    sc = (T["sc_p1"].format(**common) + GLC.table(T["sc_head"], sc_rows) + T["sc_read"]
          + GLC.ul([x.format(**vals) for x in T["sc_items"]]))
    # segments
    seg_rows, seg_s = [], []
    for name, loss in zip(T["seg_names"], (450, 650, 850)):
        s = math.ceil(score_for_odds(loss / MARGIN))
        seg_s.append(s)
        seg_rows.append([name, N(MARGIN, lang), N(loss, lang), Pt(100 * MARGIN / (MARGIN + loss), lang, 2), N(loss / MARGIN, lang, 1) + ":1", str(s)])
    seg = (T["seg_p1"].format(**common) + GLC.table(T["seg_head"], seg_rows)
           + T["seg_p2"].format(s0=seg_s[0], s1=seg_s[1], s1m=seg_s[1] - 1, s2m=seg_s[2] - 1))

    secs = list(G["SECTIONS"])
    i2 = next(i for i, (h, x) in enumerate(secs) if 'class="cmp-table"' in x)  # worked example; calculator goes right after it
    i4 = next(i for i, (h, _) in enumerate(secs) if h and "swap" in h.lower())  # Step 4 swap set; Step 5 (segments) follows
    h4, x4 = secs[i4]
    assert "swap" in h4.lower(), h4
    secs[i4] = (h4, x4 + T["swap_add"].format(**L))
    h5, x5 = secs[i4 + 1]
    secs[i4 + 1] = (h5, x5 + seg)
    im = len(secs) - 2   # "Common mistakes" (before "How Thorcast handles it")
    hm, xm = secs[im]
    assert xm.startswith("<ul>") and xm.endswith("</ul>"), hm
    secs[im] = (hm, xm[:-5] + "<li>" + T["ks_item"].format(**L) + "</li></ul>")
    secs[i2 + 1:i2 + 1] = [(T["so_h"], so), (T["sc_h"], sc)]
    assert T["def_old"] in G["DEF"], lang
    G.update(TITLE=T["TITLE"], H1=T["H1"], DESC=T["DESC"], DEF=G["DEF"].replace(T["def_old"], T["def_new"], 1),
             SECTIONS=secs, MODIFIED=MOD)
    G["META"] = T["META"].format(m=_read_min(G))


# ---------------------------------------------------------------- shared
def _read_min(G):
    import re
    txt = " ".join([G.get("DEF", "")] + [(h or "") + " " + x for h, x in G["SECTIONS"]] + [q + " " + a for q, a in G["FAQ"]])
    words = len(re.sub(r"<[^>]+>", " ", txt).split())
    return max(1, round(words / 220))


def apply(GLC, TOPICS):
    for lang in LANGS:
        if TOPICS[lang].REJECT.get("MODIFIED") != MOD:
            _reject(GLC, TOPICS, lang)
        if TOPICS[lang].CUTOFF.get("MODIFIED") != MOD:
            _cutoff(GLC, TOPICS, lang)
