"""Guía en español: cómo elegir software de scoring crediticio (2026-11-24).
Hechos de terceros = los ya verificados para las comparativas (tools/compare_content.py, 23/11/2026).
Hechos de Thorcast = lo que thorcast.ai ya publica. No publicar precios aquí."""

FILE = "como-elegir-software-scoring-crediticio.html"
DATE = "2026-11-24"

TITLE = "Software de scoring crediticio: cómo elegir el adecuado (2026) — Thorcast.AI"
DESC = ("Software de scoring crediticio comparado: Python, SAS, FICO, Provenir, DataRobot y plataformas con agentes de IA, "
        "diez criterios, una prueba de concepto justa y señales de alerta.")
H1 = "Software de scoring crediticio: cómo elegir el adecuado (guía 2026)"
TAG = "GUÍA"
META = "Thorcast.AI · Actualizada el 14 de diciembre de 2026 · 12 min de lectura"
CRUMB = "Software de scoring crediticio"

INTRO = (
    "<p>Elegir una herramienta de scoring crediticio es una decisión que dura años: define qué tan rápido puedes "
    "lanzar un modelo nuevo, cuánto riesgo aceptas en cada aprobación y qué tan fácil es explicarle cada decisión a tu "
    "regulador. Esta guía es para equipos de riesgo, analítica y crédito de bancos, financieras, fintechs, retail "
    "financiero, aseguradoras y telcos que están comparando opciones.</p>"
    "<p><strong>Transparencia:</strong> esta guía la escribe Thorcast.AI, que es uno de los proveedores. Los datos de otros proveedores salen de "
    "sus propios sitios y documentación, revisados en noviembre de 2026, y enlazamos las fuentes en nuestras comparativas.</p>"
)

BEFORE_H = "Antes de mirar proveedores: define el problema"
BEFORE = [
    ("Qué decisión quieres mejorar", "Originación, comportamiento (aumentos de cupo, renovaciones), cobranza o fraude en solicitudes. Cada una tiene datos, horizontes y métricas distintas; una herramienta buena para una no siempre lo es para otra."),
    ("Cuál es tu punto de partida", "Un score de buró, un scorecard propio, reglas manuales o nada. Lo que tienes hoy es el modelo contra el que vas a comparar todo lo nuevo."),
    ("Quién va a operar la herramienta", "Un equipo de data science con experiencia, analistas de riesgo que no programan o una mezcla. Es la pregunta que más descarta opciones."),
    ("Dónde deben vivir los datos", "Nube del proveedor, tu nube o tus propios servidores. Si tus políticas no permiten que los datos salgan, descártalo desde el inicio."),
    ("Qué te exige el regulador", "Documentación de desarrollo y validación, explicación de cada rechazo, monitoreo periódico. Pide ejemplos reales de esos entregables, no solo la promesa."),
]

TYPES_H = "Los cinco tipos de herramientas"
TYPES_P = "<p>Casi todo lo que vas a encontrar cae en una de estas cinco familias. Cada una tiene un lugar; el error más común es comparar herramientas de familias distintas como si resolvieran lo mismo.</p>"
TYPES = [
    ("1. Desarrollo propio en Python o R",
     "Tu equipo construye con librerías de código abierto (por ejemplo scikit-learn, LightGBM, XGBoost u OptBinning para scorecards).",
     "Control total y costo de licencias cero.",
     "Todo depende de las personas: preparación de datos, documentación, despliegue y monitoreo hay que construirlos y mantenerlos. Los plazos se miden en meses.",
     "tienes un equipo de data science sólido y estable, y tiempo para construir la plataforma alrededor de los modelos."),
    ("2. Suites estadísticas tradicionales",
     'El ejemplo más conocido es SAS (Viya y Risk Modeling), con agrupación interactiva, weight of evidence, inferencia de rechazados y documentación automática.',
     "El estándar con el que muchos validadores y reguladores están familiarizados; máximo control sobre el scorecard clásico.",
     "Requiere un equipo formado en la herramienta; el ciclo completo de un modelo nuevo suele tomar semanas o meses.",
     'tu gobierno de modelos ya está construido sobre esa suite. Ver <a href="thorcast-vs-sas-es.html">Thorcast.AI vs SAS Viya</a>.'),
    ("3. Plataformas de AutoML y machine learning empresarial",
     'Por ejemplo DataRobot, H2O.ai y Dataiku: entrenan y comparan muchos algoritmos, explican predicciones y despliegan modelos para muchos casos de uso.',
     "Mucha potencia de modelamiento y gobierno para equipos de data science que manejan varios proyectos de IA.",
     "Están pensadas sobre todo para data scientists, y en su documentación no encontramos datos de terceros incluidos: los datos los aportas tú.",
     'tienes un equipo de data science con experiencia y pipelines de datos existentes. Ver <a href="thorcast-vs-datarobot-es.html">vs DataRobot</a> <a href="thorcast-vs-h2o-es.html">vs H2O.ai</a> y <a href="thorcast-vs-dataiku-es.html">vs Dataiku</a>.'),
    ("4. Scores y motores de decisión de burós y proveedores de originación",
     "Scores genéricos de buró y motores de reglas para ejecutar la política de crédito en tiempo real, como FICO Platform o Provenir.",
     "Rápidos de poner en marcha y con datos de buró incluidos.",
     "Un score genérico no aprende de tu cartera ni de tus clientes; personalizarlo suele ser un proyecto aparte.",
     'necesitas empezar a decidir ya, con poco historial propio, o ya tienes el modelo y te falta el motor para ejecutarlo. Ver <a href="thorcast-vs-fico-es.html">vs FICO Platform</a> y <a href="thorcast-vs-provenir-es.html">vs Provenir</a>.'),
    ("5. Plataformas de analítica predictiva con agentes de IA y datos incluidos",
     "La categoría más nueva, donde está Thorcast.AI: agentes de IA que preparan los datos y construyen los modelos a partir de instrucciones en lenguaje natural, con datos alternativos incluidos y capas de decisión con impacto económico.",
     "Del dato crudo a un modelo en producción en horas, sin necesitar un gran equipo de data science.",
     "Son más nuevas que las suites tradicionales; pide ver los reportes técnicos y prueba con tus propios datos antes de decidir.",
     'quieres modelos propios de nivel productivo, sumar datos alternativos y cubrir más casos con el mismo equipo. Ver <a href="para-quien-es.html">para quién es Thorcast.AI</a>.'),
]

CRIT_H = "Diez criterios para evaluar, y qué preguntarle a cada proveedor"
CRIT = [
    ("Desempeño fuera de muestra", "¿Qué Gini y KS obtiene en una partición temporal (cosechas posteriores al entrenamiento), no solo en una muestra aleatoria?",
     "Solo muestran resultados de entrenamiento o de una partición aleatoria."),
    ("Datos alternativos", "¿Qué datos además de los míos puede sumar, con qué cobertura en mi país y con qué base legal?",
     "Hablan de “miles de variables” sin decir la cobertura en tu país."),
    ("Explicabilidad", "¿Cómo explico un rechazo puntual? ¿Qué entrega para la validación del modelo?",
     "No hay un reporte técnico de ejemplo que puedas ver antes de comprar."),
    ("Reproducibilidad", "Si entreno dos veces con los mismos datos, ¿obtengo el mismo modelo? ¿Queda el código o el plan versionado?",
     "Resultados que cambian entre ejecuciones sin explicación."),
    ("Del score a la decisión", "¿Puedo ver aprobación, riesgo y utilidad para cada punto de corte?",
     "Entregan un score y la política “la defines tú” en una planilla aparte."),
    ("Preparación de datos", "¿Quién une y limpia las tablas de origen, y cuánto tiempo toma?",
     "La demo empieza con un dataset ya limpio y nunca con tus tablas reales."),
    ("Despliegue y dónde viven los datos", "¿Nube, tu nube o tus servidores? ¿El scoring puede correr en mi infraestructura?",
     "Una sola opción de despliegue que no cumple tus políticas."),
    ("Monitoreo y recalibración", "¿Cómo detecto que el modelo se degradó y cuánto cuesta recalibrarlo?",
     "El monitoreo es un módulo aparte o un proyecto de integración."),
    ("Quién lo opera", "¿Un analista de riesgo que no programa puede construir y mantener un modelo?",
     "Cada cambio requiere a un data scientist o al proveedor."),
    ("Costo total", "Licencias, datos, integración, infraestructura y horas de tu equipo durante tres años.",
     "Solo cotizan la licencia y los datos se cobran aparte, por proveedor."),
]

POC_H = "Cómo hacer una prueba de concepto justa"
POC = [
    "<strong>Usa tu propia muestra.</strong> Con un identificador, el resultado real (por ejemplo, mora a 90 días) y tu score actual. Si incluyes email, teléfono y dirección, también puedes medir el aporte de los datos alternativos.",
    "<strong>Parte por tiempo, no al azar.</strong> Entrena con las solicitudes más antiguas y mide en las más recientes. Es lo más parecido a cómo va a funcionar el modelo en producción.",
    "<strong>Compara contra lo que tienes hoy.</strong> El desafiante tiene que ganarle a tu score actual en la misma muestra de prueba (Campeón–Desafiante), no a un modelo de referencia elegido por el proveedor.",
    "<strong>Revisa las variables.</strong> Cualquier variable que se conoce después de otorgar el crédito (pagos, cobranza, estado de la cuenta) es una fuga de información e infla el resultado.",
    "<strong>Mide en dinero.</strong> Además del Gini, pide la tasa de aprobación y la mora esperada en el punto de corte que usarías, y lo que eso significa en utilidad.",
    "<strong>Pide los entregables.</strong> El reporte técnico, el código o plan reproducible y cómo se desplegaría. Si no pasa la validación interna, el mejor Gini no sirve.",
]

DEC_H = "Del score a la decisión: capas de decisión"
DEC = (
    "<p>Un score, por bueno que sea, no decide nada por sí solo. La pregunta del negocio es otra: a quién apruebo, "
    "cuánta mora acepto y cuánto gano o pierdo con esa política. Pídele a cada proveedor que te muestre ese puente "
    "entre la estadística y la decisión, con tus números, y no solo un Gini.</p>"
    "<p>En Thorcast ese puente son las <strong>capas de decisión</strong>: toman la estadística predictiva que produce "
    "la plataforma y la convierten en decisiones de negocio concretas, con su impacto económico calculado. Hay dos formas de usarlas:</p>"
    "<ul>"
    "<li><strong>Thorcast Decision Layers.</strong> Capas preconfiguradas en la app para las decisiones más comunes, "
    "como el punto de corte de originación. Ingresas la economía de tu política (por ejemplo, lo que ganas con un crédito "
    "que se paga y lo que pierdes con uno que cae en mora) y ves aprobación, riesgo y utilidad para cada punto de corte, lado a lado.</li>"
    "<li><strong>Customized Decision Layers.</strong> Cuando tu decisión no calza con una capa estándar (un cupo fijo de "
    "contactos, reglas distintas por segmento o costos propios de tu operación), le describes la regla a MJÖ en lenguaje "
    "natural y el agente construye una capa a tu medida. Tú la revisas y la apruebas antes de usarla.</li>"
    "</ul>"
    "<p>El resultado queda en el idioma del negocio: cuántas solicitudes apruebas, cuánta mora esperas y cuánta utilidad "
    "genera cada alternativa. Así la decisión no depende de interpretar métricas estadísticas, y quien decide puede "
    "comparar escenarios y elegir por sí mismo.</p>"
)

FLAGS_H = "Señales de alerta"
FLAGS = [
    "Un Gini muy por encima de lo habitual en tu cartera: más a menudo es una fuga de información que un modelo extraordinario.",
    "Resultados sin partición temporal ni comparación contra tu modelo actual.",
    "Datos alternativos sin cobertura documentada en tu país.",
    "Una caja negra sin explicación por solicitud ni documentación para el validador.",
    "Rankings de “los 10 mejores” sin metodología: algunos sitios cobran por la posición y no marcan qué productos pagaron. Úsalos como lista inicial, nunca como evaluación.",
]

FIT_H = "Cómo ayuda Thorcast.AI"
FIT_P = "<p>Thorcast.AI es una plataforma de analítica predictiva con agentes de IA. Para scoring crediticio, conviene cuando:</p>"
NOT_FIT = [
    "Tu gobierno de modelos está construido sobre SAS y tus validadores esperan sus entregables: ahí SAS es lo más natural.",
    "Tu equipo de data science quiere una plataforma para construir y gobernar muchos tipos de IA y agentes propios: mira DataRobot o H2O.ai.",
    "Solo necesitas un score genérico y un motor de reglas para decidir mañana, sin construir un modelo propio.",
]
NOT_FIT_P = "<p>Puede no ser la mejor opción si:</p>"

FAQ_H = "Preguntas frecuentes"
FAQ = [
    ("¿Qué es un software de scoring crediticio?",
     "Es la herramienta con la que se construye, valida, despliega y monitorea el modelo que estima la probabilidad de que un cliente no pague. Puede ir desde librerías de código abierto hasta plataformas que cubren todo el ciclo, desde los datos hasta la decisión."),
    ("¿Machine learning o scorecard tradicional?",
     "Depende de lo que te exija la validación. Los modelos de machine learning suelen discriminar mejor; un scorecard es más fácil de explicar variable por variable. Lo práctico es probar ambos con tus datos y elegir con el desempeño fuera de muestra y los requisitos de explicabilidad sobre la mesa."),
    ("¿Cuánto mejoran los datos alternativos un modelo de crédito?",
     "Depende del país, del segmento y de los datos que ya tengas. En la experiencia del equipo fundador de Thorcast, en 68 modelos de 12 países, sumar datos alternativos subió el Gini en una mediana de 35 %. La única forma de saberlo para tu cartera es medirlo en una prueba de concepto."),
    ("¿Qué es una capa de decisión?",
     "Es la parte que convierte el score de un modelo en una decisión de negocio con impacto económico: para cada punto de corte muestra cuántas solicitudes se aprueban, cuánta mora se espera y cuánta utilidad deja. En Thorcast puedes usar capas preconfiguradas (Thorcast Decision Layers) o pedirle a MJÖ una capa a la medida de tu negocio (Customized Decision Layers)."),
    ("¿Cuánto toma una prueba de concepto?",
     "Con herramientas tradicionales suele ser un proyecto de semanas. Con Thorcast, una prueba de concepto con tu propia muestra toma alrededor de una hora: se enriquece la muestra, se entrena un modelo desafiante y se compara con tu score actual."),
]

MORE_H = "Sigue leyendo"
MORE = [
    ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte en crédito"),
    ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados: guía paso a paso"),
    ("scoring-crediticio-ia.html", "Modelo de scoring crediticio con IA y datos alternativos"),
    ("preguntas-frecuentes.html#gini-uplift", "Resultados de los datos alternativos por país"),
    ("blog-12-es.html", "Inferencia de rechazados en credit scoring"),
    ("thorcast-vs-datarobot-es.html", "Thorcast.AI vs DataRobot"),
    ("thorcast-vs-h2o-es.html", "Thorcast.AI vs H2O.ai"),
    ("thorcast-vs-sas-es.html", "Thorcast.AI vs SAS Viya"),
    ("como-predecir-churn-banca-seguros-telco.html", "Cómo predecir la fuga de clientes en banca, seguros y telco"),
    ("para-quien-es.html", "Para quién es Thorcast.AI"),
    ("contratar-data-scientist-senior-o-thorcast.html", "¿Contratar un data scientist senior o usar Thorcast.AI?"),
    ("tutorials-es.html", "Tutoriales en video"),
]

LABELS = ("Ventaja:", "Límite:", "Conviene si", ("Criterio", "Qué preguntar", "Señal de alerta"))
ABOUT = "Software de scoring crediticio"

MODIFIED = "2026-12-14"

COMPARE_H = "Software de scoring crediticio: comparación rápida"
COMPARE_P = ("<p>El software de scoring crediticio se agrupa en cinco familias. La tabla las resume; las secciones de abajo explican cada una "
             "y cada fila enlaza a una comparación detallada.</p>")
COMPARE_HEADS = ("Tipo", "Ejemplos", "Ideal para", "Quién lo usa", "Datos externos", "Comparar")
COMPARE = [
    ("Desarrollo propio", "Python o R (scikit-learn, LightGBM, XGBoost, OptBinning)", "Equipos que quieren control total y tienen tiempo para construir la plataforma",
     "Data scientists", "Los traes tú", '—'),
    ("Suite estadística", "SAS Viya y SAS Risk Modeling", "Scorecards clásicos con un gobierno de modelos ya establecido",
     "Modeladores formados en la suite", "Los traes tú", '<a href="thorcast-vs-sas-es.html">Thorcast vs SAS</a>'),
    ("AutoML / ML empresarial", "DataRobot, H2O.ai, Dataiku", "Equipos de data science con muchos proyectos de IA",
     "Data scientists", "Los traes tú", '<a href="thorcast-vs-datarobot-es.html">vs DataRobot</a><br><a href="thorcast-vs-h2o-es.html">vs H2O.ai</a><br><a href="thorcast-vs-dataiku-es.html">vs Dataiku</a>'),
    ("Score de bureau y motor de decisión", "FICO Platform, Provenir", "Ejecutar la política de crédito en tiempo real, o partir con poco historial",
     "Equipos de política de crédito y TI", "Conectores a bureaus y socios de datos", '<a href="thorcast-vs-fico-es.html">vs FICO</a><br><a href="thorcast-vs-provenir-es.html">vs Provenir</a>'),
    ("Analítica predictiva con agentes de IA y datos incluidos", "Thorcast.AI", "Equipos de riesgo que necesitan mejores modelos en horas, con o sin data scientists",
     "Analistas de riesgo y data scientists", "Más de 3.000 data points alternativos incluidos", '<a href="scoring-crediticio-ia.html">Scoring crediticio con IA</a>'),
]

USE_H = "Qué software de scoring crediticio conviene en tu caso"
USES = [
    ("Un banco con un equipo de riesgo grande y gobierno establecido",
     "Mantén la suite o la plataforma de AutoML que tus validadores conocen y suma una plataforma con agentes de IA como retador para acortar cada ciclo de modelo. "
     'Demuéstralo con una <a href="como-hacer-una-prueba-champion-challenger.html">prueba champion-challenger</a>.'),
    ("Una fintech o financiera sin equipo de data science",
     "Busca un software que prepare los datos, entrene y explique el modelo por ti, con datos externos incluidos. Un score genérico de bureau es un inicio rápido, pero no aprende de tu cartera."),
    ("Clientes con poco o ningún historial crediticio",
     'Necesitas datos más allá del bureau. Revisa <a href="datos-alternativos-scoring-crediticio.html">scoring crediticio con datos alternativos</a> y '
     '<a href="scoring-clientes-sin-historial-crediticio.html">scoring de clientes sin historial crediticio</a>.'),
    ("Política de crédito en tiempo real",
     "Un motor de decisión ejecuta la política; el modelo que lo alimenta puede venir de cualquiera de las otras familias. Comprueba que ambos se conecten por API o por lotes."),
    ("Cobranza",
     'El mismo software debería cubrir la propensión de pago, no solo la originación. Revisa la <a href="modelo-de-cobranza-propension-a-pagar.html">guía de modelos de cobranza</a>.'),
]
