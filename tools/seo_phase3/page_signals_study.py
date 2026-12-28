"""Study page (2026-12-28): Gini before and after alternative data, 146 credit models in 14 countries (EN/ES/PT).

Only aggregated figures: every group has 5 or more institutions. No institution names and no per-model results.
Three models whose combined Gini was below the prior one are excluded, and the page says so."""
import html as _h

DATE = "2026-12-28"
FILES = {"en": "alternative-data-gini-uplift-study.html", "es": "resultados-datos-alternativos-gini.html", "pt": "resultados-dados-alternativos-gini.html"}

# (models, institutions, prior Gini, combined Gini, median uplift %, median Gini points)
ROWS = {
    "S": [(19, 12, 0.38, 0.45, 12, 3.9), (51, 26, 0.3, 0.37, 25, 7.3), (46, 24, 0.24, 0.35, 24, 6.3), (10, 9, 0.22, 0.27, 33, 6.2), (20, 8, 0.36, 0.45, 24, 10.5)],
    "G": [(126, 49, 0.28, 0.39, 27, 6.6), (20, 12, 0.26, 0.36, 25, 6.2)],
    "K": [(17, 10, 0.14, 0.28, 67, 11.6), (26, 6, 0.3, 0.49, 45, 15.0), (38, 13, 0.31, 0.44, 30, 7.7), (32, 9, 0.25, 0.3, 10, 2.6), (33, 13, 0.33, 0.37, 13, 4.9)],
    "B": [(32, 22, 0.14, 0.26, 68, 9.9), (46, 24, 0.24, 0.32, 29, 7.1), (35, 17, 0.35, 0.41, 13, 5.0), (33, 15, 0.46, 0.55, 9, 5.0)],
    "H": [(62, 33, 0.25, 0.35, 34, 8.4), (84, 36, 0.33, 0.41, 15, 5.7)],
}

LABELS = {
    "en": {"S": ["With credit history", "Limited history", "No history", "Limited or no history", "Mixed or not stated"], "G": ["Core Signals", "Core + Deep Signals"],
           "K": ["South Africa", "Mexico", "Chile", "Brazil", "10 other countries"], "B": ["Below 0.20", "0.20 to 0.30", "0.30 to 0.40", "0.40 or higher"],
           "H": ["Marked Benchmark", "Unmarked Benchmark"], "first": {"S": "History", "G": "Signals", "K": "Country", "B": "Prior Gini", "H": "Group"},
           "cols": ["Models", "Institutions", "Prior Gini", "Combined Gini", "Median uplift", "Gini points"], "aria": "Median Gini uplift"},
    "es": {"S": ["Con historial", "Poco historial", "Sin historial", "Poco o sin historial", "Mixto o no indicado"], "G": ["Core Signals", "Core + Deep Signals"],
           "K": ["Sudáfrica", "México", "Chile", "Brasil", "Otros 10 países"], "B": ["Menos de 0,20", "0,20 a 0,30", "0,30 a 0,40", "0,40 o más"],
           "H": ["Marked Benchmark", "Unmarked Benchmark"], "first": {"S": "Historial", "G": "Señales", "K": "País", "B": "Gini previo", "H": "Grupo"},
           "cols": ["Modelos", "Instituciones", "Gini previo", "Gini combinado", "Mejora mediana", "Puntos de Gini"], "aria": "Mejora mediana del Gini"},
    "pt": {"S": ["Com histórico", "Pouco histórico", "Sem histórico", "Pouco ou nenhum histórico", "Misto ou não indicado"], "G": ["Core Signals", "Core + Deep Signals"],
           "K": ["África do Sul", "México", "Chile", "Brasil", "Outros 10 países"], "B": ["Menos de 0,20", "0,20 a 0,30", "0,30 a 0,40", "0,40 ou mais"],
           "H": ["Marked Benchmark", "Unmarked Benchmark"], "first": {"S": "Histórico", "G": "Sinais", "K": "País", "B": "Gini anterior", "H": "Grupo"},
           "cols": ["Modelos", "Instituições", "Gini anterior", "Gini combinado", "Ganho mediano", "Pontos de Gini"], "aria": "Ganho mediano do Gini"},
}

_CSS = ("<style>.rk{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:20px;margin:28px 0}.rk b{display:block;font-size:34px;line-height:1.15;color:var(--text-white)}"
        ".rk span{font-size:14px;color:#b0b8c8}.rbs{margin:18px 0 22px}.rb{display:grid;grid-template-columns:180px 1fr 62px;gap:12px;align-items:center;padding:6px 0;font-size:15px;color:#b0b8c8}"
        ".rb i{display:block;height:16px;background:#338ced;border-radius:0 4px 4px 0}.rb b{color:var(--text-white)}"
        "@media(max-width:600px){.rb{grid-template-columns:108px 1fr 56px;gap:8px;font-size:14px}}</style>")


def _n(v, d, L):
    s = f"{v:.{d}f}"
    return s if L == "en" else s.replace(".", ",")


def pct(v, L):
    return f"+{v}" + (" %" if L == "es" else "%")


def block(k, L):
    T, rows = LABELS[L], ROWS[k]
    top = max(r[4] for r in rows)
    bars = "".join(f'<div class="rb"><span>{_h.escape(t)}</span><span><i style="width:{100 * r[4] / top:.1f}%"></i></span><b>{pct(r[4], L)}</b></div>' for t, r in zip(T[k], rows))
    body = "".join(f"<tr><td>{_h.escape(t)}</td><td>{r[0]}</td><td>{r[1]}</td><td>{_n(r[2], 2, L)}</td><td>{_n(r[3], 2, L)}</td><td>{pct(r[4], L)}</td><td>+{_n(r[5], 1, L)}</td></tr>" for t, r in zip(T[k], rows))
    return (f'<div class="rbs" role="img" aria-label="{T["aria"]}: {T["first"][k]}">{bars}</div><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>{T["first"][k]}</th>'
            + "".join(f"<th>{c}</th>" for c in T["cols"]) + f"</tr></thead><tbody>{body}</tbody></table></div>")


def _kpis(L, a, b, c, d):
    return (f'<div class="rk"><div><b>{pct(25, L)}</b><span>{a}</span></div><div><b>+{_n(6.6, 1, L)}</b><span>{b}</span></div>'
            f"<div><b>146</b><span>{c}</span></div><div><b>14</b><span>{d}</span></div></div>")


PAGES = {
    "es": {
        "FILE": FILES["es"], "DATE": DATE, "ABOUT": "Datos alternativos en modelos de riesgo de crédito",
        "TITLE": "Estudio mundial de Gini con Core Signals y Deep Signals",
        "DESC": "Resultados de 146 modelos de crédito en 14 países: cuánto sube el Gini al sumar datos alternativos, por historial crediticio, país y calidad del modelo previo.",
        "TAG": "ESTUDIO · DATOS ALTERNATIVOS", "META": "Thorcast.AI · Diciembre de 2026", "CRUMB": "Estudio con Core Signals y Deep Signals",
        "H1": "Estudio de mejora del rendimiento predictivo en el mundo usando Core Signals y Deep Signals de Thorcast",
        "INTRO": _CSS + '<p style="font-size:18px">¿Cuánto mejora un modelo de crédito cuando se le suman datos alternativos? Reunimos 146 modelos de 14 países en los que se midió el Gini antes y después de agregarlos.</p>'
                 "<p>Son modelos de riesgo de crédito para originación y comportamiento, más algunos de cobranza. Cubren tarjetas, préstamos personales y de consumo, crédito automotriz, pymes y planes de telefonía. La plataforma también construye modelos de fraude, que no forman parte de esta muestra.</p>"
                 + _kpis("es", "mejora mediana del Gini", "puntos de Gini (mediana)", "modelos de crédito", "países"),
        "SECTIONS": [
            ("Ayudan más donde hay menos historial", "<p>Cuando el buró sabe poco del cliente, los datos alternativos aportan información que el modelo no tenía. En clientes con historial la mejora es menor, porque el modelo ya parte de una base más fuerte.</p>" + block("S", "es")),
            ("Resultados por tipo de señal", "<p>Las dos configuraciones superaron al modelo previo de la institución. Se midieron en carteras y países distintos, así que esta tabla no compara una con otra.</p>" + block("G", "es")),
            ("Resultados obtenidos con datos reales, no ideales", "<p>Core Signals y Deep Signals se generan a partir del email, el teléfono y la dirección de cada cliente. Su capacidad predictiva depende, en parte, de la calidad de esos datos y de cuántos clientes los tienen.</p>"
             "<p>En la práctica, esos datos rara vez están completos al momento de modelar. Salvo excepciones, los modelos de esta muestra se construyeron sin tener los tres datos para el 100 % de la base de entrenamiento. Los resultados reflejan la información que cada institución tenía disponible, con sus vacíos y dificultades.</p>"
             "<p><strong>Con email, teléfono y dirección completos y de buena calidad, cabe esperar resultados mejores.</strong> Esta muestra no mide esa diferencia por separado; una prueba de concepto permite verla en tu cartera.</p>"),
            ("Resultados por país", "<p>Mostramos por separado los países con cinco o más instituciones. Los demás van agrupados.</p>" + block("K", "es")),
            ("Una tecnología geográficamente agnóstica", "<p>El método es el mismo en cualquier mercado. En nuestra experiencia, lo que más pesa en el resultado no es el país en sí, sino cuánta información hay disponible de los clientes para construir el modelo predictivo. Por eso, países con condiciones semejantes pueden esperar resultados de un orden similar.</p>"
             "<p>Las diferencias de la tabla reflejan carteras, datos disponibles y modelos de partida distintos. No son una clasificación de países.</p>"),
            ("Cuanto más débil el modelo actual, mayor la mejora", "<p>Con un Gini previo menor que 0,20, la mejora mediana fue de 68 %. Con 0,40 o más, fue de 9 %. Parte de la diferencia es aritmética, porque la base es más pequeña; por eso conviene mirar también los puntos de Gini.</p>" + block("B", "es")),
            ("Marked Benchmark y Unmarked Benchmark", "<p>Algunos de los modelos llevan una marca en el registro de origen. Mostramos los dos grupos por separado; ambos forman parte del total.</p>" + block("H", "es")),
            ("Cómo se midió", "<ul><li><strong>Mejora:</strong> Gini combinado dividido por el Gini previo de la institución, menos uno. Gini previo y Gini combinado son las medianas de cada grupo.</li>"
             "<li><strong>Mediana, no promedio:</strong> unos pocos modelos partían de un Gini casi nulo y habrían inflado el promedio.</li>"
             "<li><strong>Exclusiones:</strong> de 149 modelos con ambas mediciones se excluyeron 3, de Sudáfrica, cuyo Gini combinado era menor que el previo. Con ellos, la mediana total seguiría en 25 % y la de Sudáfrica sería de 48 %.</li>"
             "<li><strong>Instituciones:</strong> cada buró de crédito cuenta como una, aunque reúna datos de varias.</li>"
             "<li><strong>Origen:</strong> los resultados provienen de la experiencia del equipo fundador de Thorcast.AI en modelos de crédito. Los que tienen fecha registrada se desarrollaron entre 2014 y 2024, antes de Thorcast.AI, con señales de los tipos que hoy corresponden a Core Signals y Deep Signals.</li></ul>"),
            ("Qué significa para tu cartera", "<p>Estos resultados son una referencia, no una promesa. La forma de saber cuánto mejora tu modelo es medirlo: se enriquece una muestra tuya, se entrena un modelo desafiante y se compara con tu score actual.</p>"),
        ],
        "FAQ": [
            ("¿Cuánto mejora el Gini con datos alternativos?", "En 146 modelos de crédito de 14 países, sumar datos alternativos subió el Gini en una mediana de 25 %, equivalente a 6,6 puntos de Gini."),
            ("¿En qué clientes ayudan más los datos alternativos?", "En los que tienen poco o ningún historial crediticio. La mejora mediana fue de 25 % con poco historial y de 24 % sin historial, frente a 12 % en clientes con historial."),
            ("¿Mejora también un modelo que ya es bueno?", "Sí, aunque menos. Cuando el Gini previo era de 0,40 o más, la mejora mediana fue de 9 %, es decir, 5 puntos de Gini."),
            ("¿Puedo esperar el mismo resultado en mi cartera?", "Si tu mercado tiene condiciones semejantes, puedes esperar un resultado de un orden similar. La cifra exacta depende de cuántos clientes tienen email, teléfono y dirección, de la calidad de esos datos, del segmento y del modelo actual. Una prueba de concepto lo mide con tu propia muestra."),
        ],
        "MORE": [("datos-alternativos-scoring-crediticio.html", "Datos alternativos para scoring crediticio"), ("scoring-clientes-sin-historial-crediticio.html", "Scoring de clientes sin historial crediticio")],
    },
    "en": {
        "FILE": FILES["en"], "DATE": DATE, "ABOUT": "Alternative data in credit risk models",
        "TITLE": "Global Gini study: Core Signals and Deep Signals",
        "DESC": "Results from 146 credit models in 14 countries: how much Gini rises when alternative data is added, by credit history, country and strength of the prior model.",
        "TAG": "STUDY · ALTERNATIVE DATA", "META": "Thorcast.AI · December 2026", "CRUMB": "Core Signals and Deep Signals study",
        "H1": "Global study of predictive performance gains using Thorcast Core Signals and Deep Signals",
        "INTRO": _CSS + '<p style="font-size:18px">How much does a credit model improve when alternative data is added? We brought together 146 models from 14 countries where Gini was measured before and after adding it.</p>'
                 "<p>They are credit risk models for origination and behavior, plus a few for collections. They cover cards, personal and consumer loans, auto loans, small businesses and phone plans. The platform also builds fraud models, which are not part of this sample.</p>"
                 + _kpis("en", "median Gini uplift", "Gini points (median)", "credit models", "countries"),
        "SECTIONS": [
            ("They help most where there is less history", "<p>When the bureau knows little about a customer, alternative data brings information the model did not have. For customers with credit history the uplift is smaller, because the model already starts from a stronger base.</p>" + block("S", "en")),
            ("Results by type of signal", "<p>Both configurations beat the institution's prior model. They were measured on different portfolios and countries, so this table does not compare one with the other.</p>" + block("G", "en")),
            ("Results from real data, not ideal data", "<p>Core Signals and Deep Signals are generated from each customer's email, phone and address. Their predictive power depends, in part, on the quality of that data and on how many customers have it.</p>"
             "<p>In practice, that data is rarely complete when a model is built. With few exceptions, the models in this sample were built without all three data points for 100% of the training set. The results reflect the information each institution had available, gaps and difficulties included.</p>"
             "<p><strong>With complete, good-quality email, phone and address data, better results can be expected.</strong> This sample does not measure that difference separately; a proof of concept lets you see it on your portfolio.</p>"),
            ("Results by country", "<p>Countries with five or more institutions are shown separately. The rest are grouped.</p>" + block("K", "en")),
            ("A geographically agnostic technology", "<p>The method is the same in any market. In our experience, what weighs most on the result is not the country itself but how much customer information is available to build the predictive model. Countries with similar conditions can therefore expect results of a similar order.</p>"
             "<p>The differences in the table reflect different portfolios, available data and starting models. They are not a ranking of countries.</p>"),
            ("The weaker the current model, the larger the uplift", "<p>With a prior Gini below 0.20, the median uplift was 68%. At 0.40 or higher, it was 9%. Part of the difference is arithmetic, because the base is smaller, so it is worth looking at Gini points too.</p>" + block("B", "en")),
            ("Marked Benchmark and Unmarked Benchmark", "<p>Some of the models carry a mark in the source record. We show the two groups separately; both are part of the total.</p>" + block("H", "en")),
            ("How it was measured", "<ul><li><strong>Uplift:</strong> combined Gini divided by the institution's prior Gini, minus one. Prior Gini and combined Gini are the medians of each group.</li>"
             "<li><strong>Median, not average:</strong> a few models started from a Gini close to zero and would have inflated the average.</li>"
             "<li><strong>Exclusions:</strong> of 149 models with both measurements, 3 from South Africa were excluded because their combined Gini was below the prior one. Including them, the overall median would still be 25% and South Africa's would be 48%.</li>"
             "<li><strong>Institutions:</strong> each credit bureau counts as one, even if it pools data from several.</li>"
             "<li><strong>Source:</strong> the results come from the Thorcast.AI founding team's experience in credit models. Those with a recorded date were developed between 2014 and 2024, before Thorcast.AI, with signals of the types that today correspond to Core Signals and Deep Signals.</li></ul>"),
            ("What it means for your portfolio", "<p>These results are a reference, not a promise. The way to know how much your model improves is to measure it: a sample of yours is enriched, a challenger model is trained and it is compared with your current score.</p>"),
        ],
        "FAQ": [
            ("How much does Gini improve with alternative data?", "Across 146 credit models in 14 countries, adding alternative data raised Gini by a median of 25%, equal to 6.6 Gini points."),
            ("Which customers benefit most from alternative data?", "Those with little or no credit history. The median uplift was 25% with limited history and 24% with no history, versus 12% for customers with credit history."),
            ("Does a model that is already good improve too?", "Yes, although less. When the prior Gini was 0.40 or higher, the median uplift was 9%, or 5 Gini points."),
            ("Can I expect the same result on my portfolio?", "If your market has similar conditions, you can expect a result of a similar order. The exact figure depends on how many customers have an email, phone and address, on the quality of that data, on the segment and on the current model. A proof of concept measures it on your own sample."),
        ],
        "MORE": [("alternative-data-credit-scoring.html", "Alternative data for credit scoring"), ("thin-file-credit-scoring.html", "Thin-file credit scoring")],
    },
    "pt": {
        "FILE": FILES["pt"], "DATE": DATE, "ABOUT": "Dados alternativos em modelos de risco de crédito",
        "TITLE": "Estudo mundial de Gini com Core Signals e Deep Signals",
        "DESC": "Resultados de 146 modelos de crédito em 14 países: quanto o Gini sobe ao somar dados alternativos, por histórico de crédito, país e força do modelo anterior.",
        "TAG": "ESTUDO · DADOS ALTERNATIVOS", "META": "Thorcast.AI · Dezembro de 2026", "CRUMB": "Estudo com Core Signals e Deep Signals",
        "H1": "Estudo de melhoria do desempenho preditivo no mundo usando Core Signals e Deep Signals da Thorcast",
        "INTRO": _CSS + '<p style="font-size:18px">Quanto melhora um modelo de crédito quando se somam dados alternativos? Reunimos 146 modelos de 14 países em que o Gini foi medido antes e depois de adicioná-los.</p>'
                 "<p>São modelos de risco de crédito para originação e comportamento, além de alguns de cobrança. Cobrem cartões, empréstimos pessoais e de consumo, crédito automotivo, pequenas e médias empresas e planos de telefonia. A plataforma também constrói modelos de fraude, que não fazem parte desta amostra.</p>"
                 + _kpis("pt", "ganho mediano do Gini", "pontos de Gini (mediana)", "modelos de crédito", "países"),
        "SECTIONS": [
            ("Ajudam mais onde há menos histórico", "<p>Quando o bureau sabe pouco sobre o cliente, os dados alternativos trazem informação que o modelo não tinha. Em clientes com histórico o ganho é menor, porque o modelo já parte de uma base mais forte.</p>" + block("S", "pt")),
            ("Resultados por tipo de sinal", "<p>As duas configurações superaram o modelo anterior da instituição. Foram medidas em carteiras e países diferentes, então esta tabela não compara uma com a outra.</p>" + block("G", "pt")),
            ("Resultados obtidos com dados reais, não ideais", "<p>Core Signals e Deep Signals são gerados a partir do e-mail, do telefone e do endereço de cada cliente. Sua capacidade preditiva depende, em parte, da qualidade desses dados e de quantos clientes os têm.</p>"
             "<p>Na prática, esses dados raramente estão completos no momento de modelar. Salvo exceções, os modelos desta amostra foram construídos sem ter os três dados para 100% da base de treinamento. Os resultados refletem a informação que cada instituição tinha disponível, com suas lacunas e dificuldades.</p>"
             "<p><strong>Com e-mail, telefone e endereço completos e de boa qualidade, é de se esperar resultados melhores.</strong> Esta amostra não mede essa diferença separadamente; uma prova de conceito permite vê-la na sua carteira.</p>"),
            ("Resultados por país", "<p>Mostramos separadamente os países com cinco ou mais instituições. Os demais estão agrupados.</p>" + block("K", "pt")),
            ("Uma tecnologia geograficamente agnóstica", "<p>O método é o mesmo em qualquer mercado. Em nossa experiência, o que mais pesa no resultado não é o país em si, mas quanta informação há disponível dos clientes para construir o modelo preditivo. Por isso, países com condições semelhantes podem esperar resultados de uma ordem similar.</p>"
             "<p>As diferenças da tabela refletem carteiras, dados disponíveis e modelos de partida diferentes. Não são uma classificação de países.</p>"),
            ("Quanto mais fraco o modelo atual, maior o ganho", "<p>Com um Gini anterior menor que 0,20, o ganho mediano foi de 68%. Com 0,40 ou mais, foi de 9%. Parte da diferença é aritmética, porque a base é menor; por isso convém olhar também os pontos de Gini.</p>" + block("B", "pt")),
            ("Marked Benchmark e Unmarked Benchmark", "<p>Alguns dos modelos têm uma marca no registro de origem. Mostramos os dois grupos separadamente; ambos fazem parte do total.</p>" + block("H", "pt")),
            ("Como foi medido", "<ul><li><strong>Ganho:</strong> Gini combinado dividido pelo Gini anterior da instituição, menos um. Gini anterior e Gini combinado são as medianas de cada grupo.</li>"
             "<li><strong>Mediana, não média:</strong> alguns poucos modelos partiam de um Gini quase nulo e teriam inflado a média.</li>"
             "<li><strong>Exclusões:</strong> de 149 modelos com as duas medições, foram excluídos 3, da África do Sul, cujo Gini combinado era menor que o anterior. Com eles, a mediana total continuaria em 25% e a da África do Sul seria de 48%.</li>"
             "<li><strong>Instituições:</strong> cada bureau de crédito conta como uma, ainda que reúna dados de várias.</li>"
             "<li><strong>Origem:</strong> os resultados vêm da experiência da equipe fundadora da Thorcast.AI em modelos de crédito. Os que têm data registrada foram desenvolvidos entre 2014 e 2024, antes da Thorcast.AI, com sinais dos tipos que hoje correspondem a Core Signals e Deep Signals.</li></ul>"),
            ("O que significa para a sua carteira", "<p>Estes resultados são uma referência, não uma promessa. A forma de saber quanto o seu modelo melhora é medir: uma amostra sua é enriquecida, um modelo desafiante é treinado e comparado com o seu score atual.</p>"),
        ],
        "FAQ": [
            ("Quanto o Gini melhora com dados alternativos?", "Em 146 modelos de crédito de 14 países, somar dados alternativos elevou o Gini em uma mediana de 25%, equivalente a 6,6 pontos de Gini."),
            ("Em quais clientes os dados alternativos ajudam mais?", "Naqueles com pouco ou nenhum histórico de crédito. O ganho mediano foi de 25% com pouco histórico e de 24% sem histórico, contra 12% em clientes com histórico."),
            ("Um modelo que já é bom também melhora?", "Sim, embora menos. Quando o Gini anterior era de 0,40 ou mais, o ganho mediano foi de 9%, ou seja, 5 pontos de Gini."),
            ("Posso esperar o mesmo resultado na minha carteira?", "Se o seu mercado tem condições semelhantes, você pode esperar um resultado de uma ordem similar. O número exato depende de quantos clientes têm e-mail, telefone e endereço, da qualidade desses dados, do segmento e do modelo atual. Uma prova de conceito mede isso com a sua própria amostra."),
        ],
        "MORE": [("dados-alternativos-credit-scoring.html", "Dados alternativos para credit scoring"), ("score-de-credito-clientes-sem-historico.html", "Score de crédito para clientes sem histórico")],
    },
}
