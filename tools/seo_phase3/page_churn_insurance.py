"""SEO phase 3 (2026-12-14): churn management in insurance (EN/ES/PT).

Targets "churn management in insurance" / "gestión del churn en seguros" / "gestão de churn em seguros".
Covers lapse, non-renewal, surrender and cancellation by line; lapse rate by policy year and persistency
(13th / 25th month) with a worked cohort; why customers leave; a renewal-window model with observation and
performance windows; an illustrative decile table (lapse rate, lift, cumulative capture, value per contact);
retention economics (value saved = P(churn) x uplift x CLTV - cost); control groups; good practice; how
Thorcast.AI helps (allowed facts only). All numbers are computed here from the same illustrative inputs."""

LANGS = ("en", "es", "pt")


# ---------------------------------------------------------------- number formatting
def N(x, lang, d=0):
    s = f"{x:,.{d}f}"
    if lang != "en":
        s = s.replace(",", "\0").replace(".", ",").replace("\0", ".")
    return s


def P(x, lang, d=1):
    return N(x, lang, d) + ("%" if lang == "en" else " %")


def M(x, lang, d=0):
    cur = "$" if lang == "en" else "US$ "
    return ("−" if x < 0 else "") + cur + N(abs(x), lang, d)


# ---------------------------------------------------------------- illustrative inputs
# Persistency cohort: 1,000 policies issued, in force at the start of each policy year.
COHORT = [1000, 870, 790, 735]
P13 = 100 * COHORT[1] / COHORT[0]
P25 = 100 * COHORT[2] / COHORT[0]
YEARS = [(i + 1, COHORT[i], COHORT[i] - COHORT[i + 1], 100 * (COHORT[i] - COHORT[i + 1]) / COHORT[i]) for i in range(3)]

# Renewal model: 10,000 policies due for renewal, 1,000 per decile, observed lapse rate (%) by score decile.
PER_DEC = 1000
RATES = [38, 24, 17, 13, 10, 8, 6, 4, 3, 2]
AVG = sum(RATES) / len(RATES)  # 12.5
UPLIFT, CLTV, COST = 0.25, 900, 40
BE = 100 * COST / (UPLIFT * CLTV)  # break-even P(churn) in %
_rows, _cum = [], 0
for i, r in enumerate(RATES):
    _cum += r
    _rows.append(dict(d=i + 1, lapses=r * PER_DEC // 100, rate=r, lift=r / AVG, cum=100 * _cum / sum(RATES),
                      val=r / 100 * UPLIFT * CLTV - COST))
TOP = [x for x in _rows if x["val"] > 0]
TOP_VALUE = sum(x["val"] for x in TOP) * PER_DEC
RANDOM_VAL = AVG / 100 * UPLIFT * CLTV - COST
D1 = _rows[0]
assert len(TOP) == 2 and abs(AVG - 12.5) < 1e-9 and RANDOM_VAL < 0

PRE = ('<pre style="font-family:ui-monospace,Menlo,monospace;font-size:13px;line-height:1.5;background:var(--bg-card);'
       'border:1px solid var(--border-dark);border-radius:10px;padding:14px 16px;color:var(--text-white);'
       'overflow-x:auto;white-space:pre"><code>{}</code></pre>')


def _tbl(head, rows):
    return ('<div class="cmp-wrap"><table class="cmp-table"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def _year_table(lang, head):
    return _tbl(head, [(str(y), N(n, lang), N(l, lang), P(r, lang)) for y, n, l, r in YEARS])


def _dec_table(lang, head):
    return _tbl(head, [(str(x["d"]), N(PER_DEC, lang), N(x["lapses"], lang), P(x["rate"], lang, 0), N(x["lift"], lang, 2),
                        P(x["cum"], lang), M(x["val"], lang, 2)) for x in _rows])


_LINKS = {
    "en": dict(guide="how-to-predict-customer-churn-banking-insurance-telco.html", soft="churn-prediction-software.html", what="what-is-churn.html",
               cltv="customer-lifetime-value-cltv.html", pricing="insurance-pricing-claims-cost-model.html", model="customer-churn-prediction-model.html",
               gini="faq.html#gini-uplift"),
    "es": dict(guide="como-predecir-churn-banca-seguros-telco.html", soft="software-prediccion-churn.html", what="que-es-churn.html",
               cltv="valor-de-vida-del-cliente-cltv.html", pricing="pricing-de-seguros-costo-de-siniestros.html", model="modelo-churn-fuga-clientes.html",
               gini="preguntas-frecuentes.html#gini-uplift"),
    "pt": dict(guide="como-prever-churn-bancos-seguros-telecom.html", soft="software-de-previsao-de-churn.html", what="o-que-e-churn.html",
               cltv="valor-do-tempo-de-vida-do-cliente-cltv.html", pricing="precificacao-de-seguros-custo-de-sinistros.html", model="modelo-de-churn-clientes.html",
               gini="perguntas-frequentes.html#gini-uplift"),
}


def _ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


# ---------------------------------------------------------------- EN
def _en():
    L, K = "en", _LINKS["en"]
    return dict(
        FILE="churn-management-insurance.html",
        TITLE="Churn Management in Insurance: Measure, Predict, Retain",
        DESC="Churn management in insurance: lapse and persistency formulas, why policyholders leave, renewal churn models, retention economics and control groups.",
        H1="Churn management in insurance: how to measure, predict and reduce lapses",
        TAG="GUIDE",
        META="Thorcast.AI · Updated December 14, 2026 · 9 min read",
        CRUMB="Churn management in insurance",
        ABOUT="Churn management in insurance",
        DEF=("Churn management in insurance is the work of measuring which policies lapse, cancel or do not renew, predicting which ones are at risk "
             "before the renewal date, and spending retention budget only where it saves more customer lifetime value than it costs."),
        INTRO=(f'<p>In insurance, churn rarely looks like a customer closing an account. It shows up as a premium that is not paid, a renewal offer that is '
               f'not accepted or a policy surrendered for its cash value. This guide explains how to measure it, why policyholders leave, how to build a '
               f'renewal churn model and how to turn scores into retention actions that pay for themselves. For the general definition, see '
               f'<a href="{K["what"]}">what is churn</a>; for banking and telco as well, see our <a href="{K["guide"]}">guide to predicting customer churn</a>.</p>'),
        SECTIONS=[
            ("What churn means in insurance",
             "<p>Insurers use several words for a customer who leaves, and each line of business has its own pattern:</p>"
             + _ul(["<strong>Lapse:</strong> the policy ends because the premium was not paid within the grace period. Typical of life and other regular-premium policies.",
                    "<strong>Non-renewal:</strong> an annual policy reaches its renewal date and the customer does not renew, often after a price change. Typical of auto and home.",
                    "<strong>Surrender:</strong> the policyholder ends a life or savings policy early and takes its cash value.",
                    "<strong>Mid-term cancellation:</strong> the customer cancels before the end of the term, for example after selling the car or the house, or after switching to a competitor."])
             + _tbl(["Line", "Main churn event", "When the risk peaks"],
                    [("Auto", "Non-renewal, mid-term cancellation", "Around the renewal date and after a price increase"),
                     ("Home", "Non-renewal", "At renewal, and when the customer moves or refinances"),
                     ("Life", "Lapse, surrender", "In the first policy years, and when household income falls"),
                     ("Health", "Cancellation or switch at renewal", "At renewal and open enrollment periods")])
             + "<p>Define churn per line before you build anything. A model that mixes auto non-renewals with life surrenders learns two different behaviors at once.</p>"),
            ("How to measure it: lapse rate and persistency",
             "<p>The <strong>lapse rate by policy year</strong> is the number of policies that lapse during a policy year divided by the policies in force at the start of that year. "
             "Measuring by policy year matters because lapse is usually highest early in the life of a policy and falls afterwards.</p>"
             "<p><strong>Persistency</strong> is the mirror image, measured on a cohort of policies issued in the same period:</p>"
             + PRE.format("13th-month persistency = policies (or premium) still in force in month 13\n"
                          "                         ÷ policies (or premium) issued in the cohort\n\n"
                          "25th-month persistency = in force in month 25 ÷ issued in the cohort\n\n"
                          "Exclude deaths, maturities and other exits that are not a customer decision.")
             + f"<p>Illustrative example: a cohort of {N(COHORT[0], L)} life policies has {N(COHORT[1], L)} in force in month 13 and {N(COHORT[2], L)} in month 25, "
             f"so 13th-month persistency is {P(P13, L)} and 25th-month persistency is {P(P25, L)}. By policy year:</p>"
             + _year_table(L, ["Policy year", "In force at start", "Lapses in the year", "Lapse rate"])
             + "<p>Track both counts and premium. Losing many small policies and losing a few large ones can give the same count-based rate and very different revenue impact.</p>"),
            ("Why policyholders leave",
             _ul(["<strong>Price at renewal.</strong> A renewal premium that rises faster than the customer expects is the most common trigger in auto and home. "
                  f'Understanding the expected claims cost behind the price helps; see <a href="{K["pricing"]}">insurance pricing and claims cost models</a>.',
                  "<strong>Claims experience.</strong> A slow, disputed or declined claim often comes a few months before a non-renewal.",
                  "<strong>Service.</strong> Hard-to-reach support, billing errors or a failed payment that nobody follows up on.",
                  "<strong>Life changes.</strong> Selling a car, moving house, a change in income, or a policy that no longer fits the household.",
                  "<strong>Competition and channel.</strong> Comparison sites and brokers make switching easy at every renewal."])),
            ("Predicting churn: data and the renewal-window model",
             "<p>The most useful insurance churn model answers a precise question: <em>of the policies renewing in the next 60 to 90 days, which ones will not renew?</em> "
             "That gives the retention team time to act before the renewal date.</p>"
             "<p><strong>Data</strong> usually comes from the policy system (product, coverage, tenure, premium and its change at renewal), billing (payment method, missed or late payments), "
             "claims (number, amounts, time to settle, declined claims), contact history (complaints, calls, channel), and the customer's other policies with the insurer. "
             "Only use data you are allowed to use for this purpose.</p>"
             "<p><strong>Windows.</strong> Pick a snapshot date for each policy, for example 90 days before renewal. The <em>observation window</em> is the history before the snapshot, "
             "say the previous 12 months, from which you build the features. The <em>performance window</em> runs from the snapshot to shortly after the renewal date, and the target is "
             "whether the policy renewed. Never let information from the performance window leak into the features, and validate on later renewal months than you trained on.</p>"
             "<p>Illustrative result on 10,000 policies due for renewal, with an average non-renewal rate of "
             f"{P(AVG, L)}. Deciles are sorted from highest to lowest predicted risk; lift is the decile's lapse rate divided by the average. "
             "The last column applies the retention formula from the next section.</p>"
             + _dec_table(L, ["Decile", "Policies", "Lapses", "Lapse rate", "Lift", "Cumulative share of lapses", "Value per contacted policy"])
             + f"<p>The top decile lapses at {P(D1['rate'], L, 0)}, a lift of {N(D1['lift'], L, 2)}, and the top two deciles hold {P(_rows[1]['cum'], L)} of all lapses. "
             f'Choosing a tool to build this kind of model is covered in <a href="{K["soft"]}">churn prediction software</a>.</p>'),
            ("Turning scores into retention actions",
             "<p>A score answers <em>who is at risk</em>. Retention also needs <em>who is worth contacting</em> and <em>with what</em>: a call from an advisor, a review of coverage, "
             "a payment plan, or a discount. A simple economic rule ties these together:</p>"
             + PRE.format("value saved per contacted policy = P(churn) × uplift × CLTV − cost of the action\n\n"
                          "P(churn) : predicted probability that the policy will not renew\n"
                          "uplift   : share of would-be churners the action keeps\n"
                          "CLTV     : customer lifetime value kept if the customer stays\n"
                          "cost     : contact cost plus the cost of any offer")
             + f"<p>In the illustrative table, uplift is {N(UPLIFT * 100, L)}%, CLTV is {M(CLTV, L)} and cost is {M(COST, L)} per contacted policy. "
             f"The action breaks even at P(churn) = cost ÷ (uplift × CLTV) = {P(BE, L)}. Only deciles 1 and 2 clear it, for an expected value of {M(TOP_VALUE, L)} on "
             f"{N(PER_DEC * len(TOP), L)} contacts. Contacting a random {N(PER_DEC * len(TOP), L)} policies instead would lose {M(-RANDOM_VAL, L, 2)} per contact. "
             f'To estimate CLTV, see <a href="{K["cltv"]}">customer lifetime value (CLTV)</a>.</p>'
             "<p>Two cautions. A discount offered to customers who would have renewed anyway is a cost, so focus on customers the action can actually change. "
             "And the uplift is an assumption until you measure it.</p>"
             "<h3>Measure with a control group</h3>"
             "<p>Hold out a random share of the targeted policies, for example 10% to 20%, and do not contact them. After the renewal date, compare renewal rates between "
             "contacted and held-out policies in the same deciles. The difference is the real uplift; plug it back into the formula and adjust who you contact and what you offer.</p>"),
            ("Good practice",
             _ul(["<strong>Fair pricing rules.</strong> In some markets, for example the UK since 2022 for home and motor, renewal prices may not exceed the equivalent price for a new customer. "
                  "Check local rules before using a retention model to set renewal prices.",
                  "<strong>Consent and contact preferences.</strong> Use personal data only with a valid legal basis and respect opt-outs for calls, email and messages.",
                  "<strong>Protected characteristics.</strong> Do not use attributes that local law or your own policy excludes, and check outcomes for unintended differences between groups.",
                  "<strong>Explainability.</strong> Retention teams act more consistently when each score comes with its main reasons, such as a large price increase or a recent declined claim.",
                  "<strong>Monitoring.</strong> Re-check the model after major price changes or new products, since both can shift who leaves."])),
            ("How Thorcast.AI helps",
             "<p>Thorcast.AI is a predictive analytics platform for banks, insurers, telcos and retailers. For churn in insurance:</p>"
             + _ul(["<strong>NORA</strong>, an AI agent, prepares policy, billing and claims data for modeling.",
                    "<strong>MJÖ</strong> builds and compares models, explains them in plain language and writes audit-ready reports.",
                    "The <strong>Data Enrichment Network</strong> adds external context: 3,000+ data points condensed into 261 signals (Core Signals, Deep Signals, Geo Intelligence and Credit Bureau).",
                    "<strong>Champion–Challenger</strong> with economic impact compares models by the value they create, and <strong>decision layers</strong> turn scores into contact rules.",
                    "Data preparation, training and scoring can run on your own infrastructure, so sensitive policyholder data can stay there. A proof of concept takes about an hour."])),
        ],
        FAQ=[
            ("What is churn management in insurance?",
             "It is measuring which policies lapse, cancel or do not renew, predicting which ones are at risk before the renewal date, and acting on the ones where retention saves more lifetime value than it costs."),
            ("What is the difference between lapse and churn in insurance?",
             "Churn is the general term for a customer leaving. Lapse is one form of it: the policy ends because the premium was not paid within the grace period. Non-renewal, surrender and mid-term cancellation are the other common forms."),
            ("How do you calculate 13th-month persistency?",
             "Divide the policies, or premium, still in force in month 13 by the policies, or premium, issued in the same cohort, excluding deaths and maturities. "
             f"For example, {N(COHORT[1], L)} in force out of {N(COHORT[0], L)} issued gives {P(P13, L)}."),
            ("When should an insurer score policies for churn?",
             "Score them before the renewal date, typically 60 to 90 days ahead, so there is time to contact the customer, review the coverage or adjust the offer before the decision is made."),
            ("How do you know if a retention campaign worked?",
             "Keep a random control group that is not contacted and compare its renewal rate with the contacted group in the same risk deciles. The difference is the uplift caused by the campaign."),
            ("Should every high-risk policyholder get a discount?",
             "No. A discount only pays when P(churn) × uplift × CLTV is larger than its cost. Low-value policies or customers who would renew anyway can cost more than they save, and other actions, such as a coverage review, may work better."),
        ],
        MORE=[(K["guide"], "How to predict customer churn in banking, insurance and telco"), (K["soft"], "Churn prediction software: how to choose"),
              (K["what"], "What is churn? Formula and calculator"), (K["cltv"], "Customer lifetime value (CLTV): formula and example"),
              (K["pricing"], "Predictive analytics for insurance pricing and claims cost"), (K["model"], "Churn model: AI customer churn prediction")],
    )


# ---------------------------------------------------------------- ES
def _es():
    L, K = "es", _LINKS["es"]
    return dict(
        FILE="gestion-de-churn-en-seguros.html",
        TITLE="Gestión del churn en seguros: medir, predecir y retener",
        DESC="Gestión del churn en seguros: caducidad y persistencia, por qué se van los asegurados, modelos de renovación, economía de la retención y grupos de control.",
        H1="Gestión del churn en seguros: cómo medir, predecir y reducir la caducidad",
        TAG="GUÍA",
        META="Thorcast.AI · Actualizada el 14 de diciembre de 2026 · 9 min de lectura",
        CRUMB="Gestión del churn en seguros",
        ABOUT="Gestión del churn en seguros",
        DEF=("La gestión del churn en seguros consiste en medir qué pólizas caducan, se anulan o no se renuevan, predecir cuáles están en riesgo antes de la "
             "fecha de renovación y gastar el presupuesto de retención solo donde salva más valor de vida del cliente de lo que cuesta."),
        INTRO=(f'<p>En seguros, el churn casi nunca se ve como un cliente que cierra una cuenta. Aparece como una prima impaga, una oferta de renovación que no '
               f'se acepta o una póliza rescatada por su valor. Esta guía explica cómo medirlo, por qué se van los asegurados, cómo construir un modelo de '
               f'churn en la renovación y cómo convertir los scores en acciones de retención que se pagan solas. Para la definición general, revisa '
               f'<a href="{K["what"]}">qué es el churn</a>; para banca y telco, nuestra <a href="{K["guide"]}">guía para predecir la fuga de clientes</a>.</p>'),
        SECTIONS=[
            ("Qué significa churn en seguros",
             "<p>Las aseguradoras usan varias palabras para un cliente que se va, y cada ramo tiene su propio patrón:</p>"
             + _ul(["<strong>Caducidad (lapse):</strong> la póliza termina porque la prima no se pagó dentro del período de gracia. Típica de vida y otras pólizas de prima periódica.",
                    "<strong>No renovación:</strong> una póliza anual llega a su vencimiento y el cliente no la renueva, muchas veces después de un cambio de precio. Típica de autos y hogar.",
                    "<strong>Rescate:</strong> el asegurado termina antes de tiempo una póliza de vida o ahorro y retira su valor de rescate.",
                    "<strong>Anulación anticipada:</strong> el cliente cancela antes del fin de la vigencia, por ejemplo al vender el auto o la casa, o al cambiarse a otra compañía."])
             + _tbl(["Ramo", "Principal evento de churn", "Cuándo sube el riesgo"],
                    [("Autos", "No renovación, anulación anticipada", "Cerca de la renovación y tras un alza de precio"),
                     ("Hogar", "No renovación", "En la renovación y cuando el cliente se muda o refinancia"),
                     ("Vida", "Caducidad, rescate", "En los primeros años de la póliza y cuando cae el ingreso del hogar"),
                     ("Salud", "Anulación o cambio en la renovación", "En la renovación y en los períodos de cambio de plan")])
             + "<p>Define el churn por ramo antes de construir cualquier cosa. Un modelo que mezcla no renovaciones de autos con rescates de vida aprende dos comportamientos distintos a la vez.</p>"),
            ("Cómo medirlo: tasa de caducidad y persistencia",
             "<p>La <strong>tasa de caducidad por año de póliza</strong> es el número de pólizas que caducan durante un año de póliza dividido por las pólizas vigentes al inicio de ese año. "
             "Medir por año de póliza importa porque la caducidad suele ser más alta al comienzo de la vida de la póliza y baja después.</p>"
             "<p>La <strong>persistencia</strong> es la otra cara, medida sobre una cohorte de pólizas emitidas en el mismo período:</p>"
             + PRE.format("Persistencia al mes 13 = pólizas (o prima) vigentes en el mes 13\n"
                          "                         ÷ pólizas (o prima) emitidas en la cohorte\n\n"
                          "Persistencia al mes 25 = vigentes en el mes 25 ÷ emitidas en la cohorte\n\n"
                          "Excluye fallecimientos, vencimientos y otras salidas que no son decisión del cliente.")
             + f"<p>Ejemplo ilustrativo: una cohorte de {N(COHORT[0], L)} pólizas de vida tiene {N(COHORT[1], L)} vigentes en el mes 13 y {N(COHORT[2], L)} en el mes 25, "
             f"así que la persistencia al mes 13 es {P(P13, L)} y al mes 25 es {P(P25, L)}. Por año de póliza:</p>"
             + _year_table(L, ["Año de póliza", "Vigentes al inicio", "Caducadas en el año", "Tasa de caducidad"])
             + "<p>Sigue tanto la cantidad como la prima. Perder muchas pólizas pequeñas o unas pocas grandes puede dar la misma tasa por cantidad y un impacto muy distinto en ingresos.</p>"),
            ("Por qué se van los asegurados",
             _ul(["<strong>El precio en la renovación.</strong> Una prima de renovación que sube más de lo que el cliente espera es el gatillo más común en autos y hogar. "
                  f'Entender el costo esperado de siniestros detrás del precio ayuda; revisa <a href="{K["pricing"]}">pricing de seguros y modelos de costo de siniestros</a>.',
                  "<strong>La experiencia con un siniestro.</strong> Un siniestro lento, discutido o rechazado suele aparecer pocos meses antes de una no renovación.",
                  "<strong>El servicio.</strong> Atención difícil de contactar, errores de cobro o un pago fallido que nadie siguió.",
                  "<strong>Cambios de vida.</strong> Vender el auto, mudarse, un cambio de ingresos o una póliza que ya no calza con el hogar.",
                  "<strong>Competencia y canal.</strong> Los comparadores y corredores facilitan el cambio en cada renovación."])),
            ("Predecir el churn: datos y modelo de ventana de renovación",
             "<p>El modelo de churn más útil en seguros responde una pregunta precisa: <em>de las pólizas que renuevan en los próximos 60 a 90 días, ¿cuáles no se renovarán?</em> "
             "Eso le da tiempo al equipo de retención para actuar antes del vencimiento.</p>"
             "<p>Los <strong>datos</strong> suelen venir del sistema de pólizas (producto, coberturas, antigüedad, prima y su cambio en la renovación), cobranza (medio de pago, pagos atrasados o fallidos), "
             "siniestros (cantidad, montos, tiempo de liquidación, rechazos), historial de contacto (reclamos, llamadas, canal) y las otras pólizas del cliente con la aseguradora. "
             "Usa solo datos que estés autorizado a usar con este fin.</p>"
             "<p><strong>Ventanas.</strong> Elige una fecha de corte por póliza, por ejemplo 90 días antes de la renovación. La <em>ventana de observación</em> es la historia antes del corte, "
             "digamos los 12 meses previos, con la que construyes las variables. La <em>ventana de desempeño</em> va desde el corte hasta poco después del vencimiento, y el objetivo es "
             "si la póliza se renovó. Nunca dejes que información de la ventana de desempeño se filtre a las variables, y valida con meses de renovación posteriores a los de entrenamiento.</p>"
             "<p>Resultado ilustrativo sobre 10.000 pólizas por renovar, con una tasa promedio de no renovación de "
             f"{P(AVG, L)}. Los deciles van del mayor al menor riesgo predicho; el lift es la tasa del decil dividida por el promedio. "
             "La última columna aplica la fórmula de retención de la sección siguiente.</p>"
             + _dec_table(L, ["Decil", "Pólizas", "Caducadas", "Tasa de caducidad", "Lift", "% acumulado de caducidades", "Valor por póliza contactada"])
             + f"<p>El primer decil caduca en un {P(D1['rate'], L, 0)}, un lift de {N(D1['lift'], L, 2)}, y los dos primeros deciles concentran el {P(_rows[1]['cum'], L)} de todas las caducidades. "
             f'Cómo elegir una herramienta para construir este modelo está en <a href="{K["soft"]}">software de predicción de churn</a>.</p>'),
            ("De los scores a las acciones de retención",
             "<p>Un score responde <em>quién está en riesgo</em>. La retención también necesita saber <em>a quién vale la pena contactar</em> y <em>con qué</em>: una llamada de un asesor, una revisión "
             "de coberturas, un plan de pago o un descuento. Una regla económica simple une todo:</p>"
             + PRE.format("valor salvado por póliza contactada = P(churn) × uplift × CLTV − costo de la acción\n\n"
                          "P(churn) : probabilidad predicha de que la póliza no se renueve\n"
                          "uplift   : proporción de los que se irían que la acción retiene\n"
                          "CLTV     : valor de vida del cliente que se conserva si se queda\n"
                          "costo    : costo del contacto más el de cualquier oferta")
             + f"<p>En la tabla ilustrativa, el uplift es {N(UPLIFT * 100, L)} %, el CLTV es {M(CLTV, L)} y el costo es {M(COST, L)} por póliza contactada. "
             f"La acción está en equilibrio cuando P(churn) = costo ÷ (uplift × CLTV) = {P(BE, L)}. Solo los deciles 1 y 2 lo superan, con un valor esperado de {M(TOP_VALUE, L)} en "
             f"{N(PER_DEC * len(TOP), L)} contactos. Contactar en cambio {N(PER_DEC * len(TOP), L)} pólizas al azar perdería {M(-RANDOM_VAL, L, 2)} por contacto. "
             f'Para estimar el CLTV, revisa <a href="{K["cltv"]}">valor de vida del cliente (CLTV)</a>.</p>'
             "<p>Dos advertencias. Un descuento a clientes que igual iban a renovar es un costo, así que enfócate en los clientes que la acción realmente puede cambiar. "
             "Y el uplift es un supuesto hasta que lo midas.</p>"
             "<h3>Mide con un grupo de control</h3>"
             "<p>Separa al azar una parte de las pólizas objetivo, por ejemplo entre 10 % y 20 %, y no las contactes. Después de la renovación, compara las tasas de renovación entre "
             "pólizas contactadas y de control en los mismos deciles. La diferencia es el uplift real; vuelve a ponerlo en la fórmula y ajusta a quién contactas y qué ofreces.</p>"),
            ("Buenas prácticas",
             _ul(["<strong>Reglas de precio justo.</strong> En algunos mercados, por ejemplo el Reino Unido desde 2022 para hogar y autos, el precio de renovación no puede superar el precio equivalente para un cliente nuevo. "
                  "Revisa las reglas locales antes de usar un modelo de retención para fijar precios de renovación.",
                  "<strong>Consentimiento y preferencias de contacto.</strong> Usa datos personales solo con una base legal válida y respeta las exclusiones de llamadas, email y mensajes.",
                  "<strong>Características protegidas.</strong> No uses atributos que la ley local o tu propia política excluyan, y revisa los resultados para detectar diferencias no deseadas entre grupos.",
                  "<strong>Explicabilidad.</strong> Los equipos de retención actúan de forma más consistente cuando cada score viene con sus razones principales, como un alza fuerte de precio o un siniestro rechazado reciente.",
                  "<strong>Monitoreo.</strong> Revisa el modelo después de cambios de precio importantes o productos nuevos, porque ambos pueden cambiar quién se va."])),
            ("Cómo ayuda Thorcast.AI",
             "<p>Thorcast.AI es una plataforma de analítica predictiva para bancos, aseguradoras, telcos y retail. Para el churn en seguros:</p>"
             + _ul(["<strong>NORA</strong>, un agente de IA, prepara los datos de pólizas, cobranza y siniestros para modelar.",
                    "<strong>MJÖ</strong> construye y compara modelos, los explica en lenguaje simple y redacta reportes listos para auditoría.",
                    "La <strong>Data Enrichment Network</strong> suma contexto externo: más de 3.000 datos condensados en 261 señales (Core Signals, Deep Signals, Geo Intelligence y Credit Bureau).",
                    "<strong>Champion–Challenger</strong> con impacto económico compara modelos por el valor que generan, y las <strong>capas de decisión</strong> convierten los scores en reglas de contacto.",
                    "La preparación de datos, el entrenamiento y el scoring pueden correr en tu propia infraestructura, así que los datos sensibles de los asegurados pueden quedarse ahí. Una prueba de concepto toma alrededor de una hora."])),
        ],
        FAQ=[
            ("¿Qué es la gestión del churn en seguros?",
             "Es medir qué pólizas caducan, se anulan o no se renuevan, predecir cuáles están en riesgo antes de la renovación y actuar sobre aquellas en que retener salva más valor de vida del cliente de lo que cuesta."),
            ("¿Cuál es la diferencia entre caducidad y churn en seguros?",
             "Churn es el término general para un cliente que se va. La caducidad es una de sus formas: la póliza termina porque la prima no se pagó dentro del período de gracia. La no renovación, el rescate y la anulación anticipada son las otras formas comunes."),
            ("¿Cómo se calcula la persistencia al mes 13?",
             "Divide las pólizas, o la prima, vigentes en el mes 13 por las pólizas, o la prima, emitidas en la misma cohorte, excluyendo fallecimientos y vencimientos. "
             f"Por ejemplo, {N(COHORT[1], L)} vigentes de {N(COHORT[0], L)} emitidas dan {P(P13, L)}."),
            ("¿Cuándo debe una aseguradora calcular el score de churn de sus pólizas?",
             "Antes de la renovación, normalmente entre 60 y 90 días antes, para tener tiempo de contactar al cliente, revisar la cobertura o ajustar la oferta antes de que decida."),
            ("¿Cómo saber si una campaña de retención funcionó?",
             "Mantén un grupo de control al azar que no se contacta y compara su tasa de renovación con la del grupo contactado en los mismos deciles de riesgo. La diferencia es el uplift que causó la campaña."),
            ("¿Hay que darle un descuento a todo asegurado de alto riesgo?",
             "No. Un descuento solo se paga cuando P(churn) × uplift × CLTV supera su costo. Las pólizas de bajo valor o los clientes que igual renovarían pueden costar más de lo que salvan, y otras acciones, como una revisión de coberturas, pueden funcionar mejor."),
        ],
        MORE=[(K["guide"], "Cómo predecir la fuga de clientes en banca, seguros y telco"), (K["soft"], "Software de predicción de churn: cómo elegir"),
              (K["what"], "Qué es el churn: fórmula y calculadora"), (K["cltv"], "Valor de vida del cliente (CLTV): fórmula y ejemplo"),
              (K["pricing"], "Analítica predictiva para pricing de seguros y costo de siniestros"), (K["model"], "Modelo de churn: predicción de fuga de clientes con IA")],
    )


# ---------------------------------------------------------------- PT
def _pt():
    L, K = "pt", _LINKS["pt"]
    return dict(
        FILE="gestao-de-churn-em-seguros.html",
        TITLE="Gestão de churn em seguros: medir, prever e reter",
        DESC="Gestão de churn em seguros: caducidade e persistência, por que os segurados saem, modelos de renovação, economia da retenção e grupos de controle.",
        H1="Gestão de churn em seguros: como medir, prever e reduzir a caducidade",
        TAG="GUIA",
        META="Thorcast.AI · Atualizado em 14 de dezembro de 2026 · 9 min de leitura",
        CRUMB="Gestão de churn em seguros",
        ABOUT="Gestão de churn em seguros",
        DEF=("A gestão de churn em seguros é medir quais apólices caducam, são canceladas ou não são renovadas, prever quais estão em risco antes da data "
             "de renovação e gastar o orçamento de retenção só onde ele salva mais valor do tempo de vida do cliente do que custa."),
        INTRO=(f'<p>Em seguros, o churn quase nunca aparece como um cliente encerrando uma conta. Ele aparece como um prêmio não pago, uma oferta de renovação '
               f'não aceita ou uma apólice resgatada pelo seu valor. Este guia explica como medir, por que os segurados saem, como construir um modelo de '
               f'churn na renovação e como transformar scores em ações de retenção que se pagam. Para a definição geral, veja '
               f'<a href="{K["what"]}">o que é churn</a>; para bancos e telecom, nosso <a href="{K["guide"]}">guia para prever o churn de clientes</a>.</p>'),
        SECTIONS=[
            ("O que significa churn em seguros",
             "<p>As seguradoras usam vários termos para um cliente que sai, e cada ramo tem seu próprio padrão:</p>"
             + _ul(["<strong>Caducidade (lapse):</strong> a apólice termina porque o prêmio não foi pago dentro do prazo de tolerância. Típica de vida e de outras apólices de prêmio periódico.",
                    "<strong>Não renovação:</strong> uma apólice anual chega ao vencimento e o cliente não renova, muitas vezes depois de uma mudança de preço. Típica de auto e residencial.",
                    "<strong>Resgate:</strong> o segurado encerra antes do prazo uma apólice de vida ou previdência e retira o valor de resgate.",
                    "<strong>Cancelamento antecipado:</strong> o cliente cancela antes do fim da vigência, por exemplo ao vender o carro ou o imóvel, ou ao trocar de seguradora."])
             + _tbl(["Ramo", "Principal evento de churn", "Quando o risco aumenta"],
                    [("Auto", "Não renovação, cancelamento antecipado", "Perto da renovação e após um aumento de preço"),
                     ("Residencial", "Não renovação", "Na renovação e quando o cliente se muda ou refinancia"),
                     ("Vida", "Caducidade, resgate", "Nos primeiros anos da apólice e quando a renda da família cai"),
                     ("Saúde", "Cancelamento ou troca na renovação", "Na renovação e nos períodos de troca de plano")])
             + "<p>Defina o churn por ramo antes de construir qualquer coisa. Um modelo que mistura não renovações de auto com resgates de vida aprende dois comportamentos diferentes ao mesmo tempo.</p>"),
            ("Como medir: taxa de caducidade e persistência",
             "<p>A <strong>taxa de caducidade por ano de apólice</strong> é o número de apólices que caducam durante um ano de apólice dividido pelas apólices vigentes no início desse ano. "
             "Medir por ano de apólice importa porque a caducidade costuma ser maior no começo da vida da apólice e cair depois.</p>"
             "<p>A <strong>persistência</strong> é o outro lado, medida sobre uma coorte de apólices emitidas no mesmo período:</p>"
             + PRE.format("Persistência no 13º mês = apólices (ou prêmio) vigentes no mês 13\n"
                          "                          ÷ apólices (ou prêmio) emitidas na coorte\n\n"
                          "Persistência no 25º mês = vigentes no mês 25 ÷ emitidas na coorte\n\n"
                          "Exclua óbitos, vencimentos e outras saídas que não são decisão do cliente.")
             + f"<p>Exemplo ilustrativo: uma coorte de {N(COHORT[0], L)} apólices de vida tem {N(COHORT[1], L)} vigentes no mês 13 e {N(COHORT[2], L)} no mês 25, "
             f"então a persistência no 13º mês é {P(P13, L)} e no 25º mês é {P(P25, L)}. Por ano de apólice:</p>"
             + _year_table(L, ["Ano da apólice", "Vigentes no início", "Caducadas no ano", "Taxa de caducidade"])
             + "<p>Acompanhe tanto a quantidade quanto o prêmio. Perder muitas apólices pequenas ou poucas grandes pode dar a mesma taxa por quantidade e um impacto muito diferente na receita.</p>"),
            ("Por que os segurados saem",
             _ul(["<strong>Preço na renovação.</strong> Um prêmio de renovação que sobe mais do que o cliente espera é o gatilho mais comum em auto e residencial. "
                  f'Entender o custo esperado de sinistros por trás do preço ajuda; veja <a href="{K["pricing"]}">precificação de seguros e modelos de custo de sinistros</a>.',
                  "<strong>Experiência com sinistro.</strong> Um sinistro lento, contestado ou negado costuma aparecer poucos meses antes de uma não renovação.",
                  "<strong>Atendimento.</strong> Suporte difícil de acessar, erros de cobrança ou um pagamento que falhou e ninguém acompanhou.",
                  "<strong>Mudanças de vida.</strong> Vender o carro, mudar de casa, uma mudança de renda ou uma apólice que já não serve para a família.",
                  "<strong>Concorrência e canal.</strong> Comparadores e corretores facilitam a troca a cada renovação."])),
            ("Prever o churn: dados e modelo da janela de renovação",
             "<p>O modelo de churn mais útil em seguros responde a uma pergunta precisa: <em>das apólices que renovam nos próximos 60 a 90 dias, quais não serão renovadas?</em> "
             "Isso dá tempo para a equipe de retenção agir antes do vencimento.</p>"
             "<p>Os <strong>dados</strong> costumam vir do sistema de apólices (produto, coberturas, tempo de casa, prêmio e sua variação na renovação), da cobrança (meio de pagamento, pagamentos atrasados ou falhos), "
             "de sinistros (quantidade, valores, tempo de regulação, negativas), do histórico de contato (reclamações, ligações, canal) e das outras apólices do cliente na seguradora. "
             "Use apenas dados que você tem autorização para usar com essa finalidade.</p>"
             "<p><strong>Janelas.</strong> Escolha uma data de corte por apólice, por exemplo 90 dias antes da renovação. A <em>janela de observação</em> é o histórico antes do corte, "
             "digamos os 12 meses anteriores, com o qual você constrói as variáveis. A <em>janela de desempenho</em> vai do corte até pouco depois do vencimento, e o alvo é "
             "se a apólice foi renovada. Nunca deixe informação da janela de desempenho vazar para as variáveis, e valide com meses de renovação posteriores aos do treino.</p>"
             "<p>Resultado ilustrativo sobre 10.000 apólices a renovar, com taxa média de não renovação de "
             f"{P(AVG, L)}. Os decis vão do maior para o menor risco previsto; o lift é a taxa do decil dividida pela média. "
             "A última coluna aplica a fórmula de retenção da próxima seção.</p>"
             + _dec_table(L, ["Decil", "Apólices", "Caducadas", "Taxa de caducidade", "Lift", "% acumulado das caducidades", "Valor por apólice contatada"])
             + f"<p>O primeiro decil caduca {P(D1['rate'], L, 0)}, um lift de {N(D1['lift'], L, 2)}, e os dois primeiros decis concentram {P(_rows[1]['cum'], L)} de todas as caducidades. "
             f'Como escolher uma ferramenta para construir esse modelo está em <a href="{K["soft"]}">software de previsão de churn</a>.</p>'),
            ("Dos scores às ações de retenção",
             "<p>Um score responde <em>quem está em risco</em>. A retenção também precisa saber <em>quem vale a pena contatar</em> e <em>com o quê</em>: uma ligação de um consultor, uma revisão "
             "de coberturas, um parcelamento ou um desconto. Uma regra econômica simples junta tudo:</p>"
             + PRE.format("valor salvo por apólice contatada = P(churn) × uplift × CLTV − custo da ação\n\n"
                          "P(churn) : probabilidade prevista de a apólice não ser renovada\n"
                          "uplift   : parcela dos que sairiam que a ação retém\n"
                          "CLTV     : valor do tempo de vida do cliente mantido se ele ficar\n"
                          "custo    : custo do contato mais o de qualquer oferta")
             + f"<p>Na tabela ilustrativa, o uplift é {N(UPLIFT * 100, L)} %, o CLTV é {M(CLTV, L)} e o custo é {M(COST, L)} por apólice contatada. "
             f"A ação empata quando P(churn) = custo ÷ (uplift × CLTV) = {P(BE, L)}. Só os decis 1 e 2 passam desse ponto, com valor esperado de {M(TOP_VALUE, L)} em "
             f"{N(PER_DEC * len(TOP), L)} contatos. Contatar {N(PER_DEC * len(TOP), L)} apólices ao acaso perderia {M(-RANDOM_VAL, L, 2)} por contato. "
             f'Para estimar o CLTV, veja <a href="{K["cltv"]}">valor do tempo de vida do cliente (CLTV)</a>.</p>'
             "<p>Dois cuidados. Um desconto para clientes que renovariam de qualquer forma é custo, então foque nos clientes que a ação realmente consegue mudar. "
             "E o uplift é uma suposição até você medi-lo.</p>"
             "<h3>Meça com um grupo de controle</h3>"
             "<p>Separe ao acaso uma parte das apólices-alvo, por exemplo de 10 % a 20 %, e não as contate. Depois da renovação, compare as taxas de renovação entre "
             "apólices contatadas e de controle nos mesmos decis. A diferença é o uplift real; coloque-o de volta na fórmula e ajuste quem você contata e o que oferece.</p>"),
            ("Boas práticas",
             _ul(["<strong>Regras de preço justo.</strong> Em alguns mercados, por exemplo no Reino Unido desde 2022 para residencial e auto, o preço de renovação não pode superar o preço equivalente para um cliente novo. "
                  "Verifique as regras locais antes de usar um modelo de retenção para definir preços de renovação.",
                  "<strong>Consentimento e preferências de contato.</strong> Use dados pessoais só com uma base legal válida (no Brasil, conforme a LGPD) e respeite as recusas de ligações, e-mail e mensagens.",
                  "<strong>Características protegidas.</strong> Não use atributos que a lei local ou a sua própria política excluam, e verifique os resultados em busca de diferenças indesejadas entre grupos.",
                  "<strong>Explicabilidade.</strong> As equipes de retenção agem de forma mais consistente quando cada score vem com seus motivos principais, como um aumento forte de preço ou um sinistro negado recente.",
                  "<strong>Monitoramento.</strong> Revise o modelo depois de mudanças de preço importantes ou de produtos novos, porque ambos podem mudar quem sai."])),
            ("Como a Thorcast.AI ajuda",
             "<p>A Thorcast.AI é uma plataforma de análise preditiva para bancos, seguradoras, telecom e varejo. Para o churn em seguros:</p>"
             + _ul(["<strong>NORA</strong>, um agente de IA, prepara os dados de apólices, cobrança e sinistros para a modelagem.",
                    "<strong>MJÖ</strong> constrói e compara modelos, explica-os em linguagem simples e redige relatórios prontos para auditoria.",
                    "A <strong>Data Enrichment Network</strong> soma contexto externo: mais de 3.000 dados condensados em 261 sinais (Core Signals, Deep Signals, Geo Intelligence e Credit Bureau).",
                    "<strong>Champion–Challenger</strong> com impacto econômico compara modelos pelo valor que geram, e as <strong>camadas de decisão</strong> transformam scores em regras de contato.",
                    "A preparação de dados, o treinamento e o scoring podem rodar na sua própria infraestrutura, então os dados sensíveis dos segurados podem ficar lá. Uma prova de conceito leva cerca de uma hora."])),
        ],
        FAQ=[
            ("O que é gestão de churn em seguros?",
             "É medir quais apólices caducam, são canceladas ou não são renovadas, prever quais estão em risco antes da renovação e agir sobre aquelas em que reter salva mais valor do tempo de vida do cliente do que custa."),
            ("Qual é a diferença entre caducidade e churn em seguros?",
             "Churn é o termo geral para um cliente que sai. A caducidade é uma das formas: a apólice termina porque o prêmio não foi pago dentro do prazo de tolerância. Não renovação, resgate e cancelamento antecipado são as outras formas comuns."),
            ("Como se calcula a persistência no 13º mês?",
             "Divida as apólices, ou o prêmio, vigentes no mês 13 pelas apólices, ou prêmio, emitidas na mesma coorte, excluindo óbitos e vencimentos. "
             f"Por exemplo, {N(COHORT[1], L)} vigentes de {N(COHORT[0], L)} emitidas dão {P(P13, L)}."),
            ("Quando uma seguradora deve calcular o score de churn das apólices?",
             "Antes da renovação, normalmente de 60 a 90 dias antes, para ter tempo de contatar o cliente, revisar a cobertura ou ajustar a oferta antes da decisão."),
            ("Como saber se uma campanha de retenção funcionou?",
             "Mantenha um grupo de controle aleatório que não é contatado e compare a taxa de renovação dele com a do grupo contatado nos mesmos decis de risco. A diferença é o uplift causado pela campanha."),
            ("Todo segurado de alto risco deve receber desconto?",
             "Não. Um desconto só se paga quando P(churn) × uplift × CLTV é maior que o custo. Apólices de baixo valor ou clientes que renovariam de qualquer forma podem custar mais do que salvam, e outras ações, como uma revisão de coberturas, podem funcionar melhor."),
        ],
        MORE=[(K["guide"], "Como prever o churn de clientes em bancos, seguros e telecom"), (K["soft"], "Software de previsão de churn: como escolher"),
              (K["what"], "O que é churn: fórmula e calculadora"), (K["cltv"], "Valor do tempo de vida do cliente (CLTV): fórmula e exemplo"),
              (K["pricing"], "Análise preditiva para precificação de seguros e custo de sinistros"), (K["model"], "Modelo de churn: previsão de perda de clientes com IA")],
    )


PAGES = {"en": _en(), "es": _es(), "pt": _pt()}
