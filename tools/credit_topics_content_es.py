"""Guías en español (2026-11-26): optimización del punto de corte y análisis de inferencia de rechazados.
Traducción de credit_topics_content_en.py, con las mismas cifras ilustrativas."""

DATE = "2026-11-26"

CUTOFF = dict(
    FILE="optimizacion-punto-de-corte-credito.html",
    TITLE="Optimización del punto de corte en crédito: guía y calculadora",
    DESC=("Cómo optimizar el punto de corte de un score de crédito paso a paso: fórmula de la PD de equilibrio, ejemplo con "
          "números, calculadora gratuita, tasa de aprobación vs tasa de malos y cortes por segmento."),
    H1="Optimización del punto de corte en crédito: cómo fijar el corte que maximiza la utilidad",
    TAG="GUÍA",
    META="Thorcast.AI · Actualizado el 27 de noviembre de 2026 · 10 min de lectura",
    MODIFIED="2026-11-27",
    DEF=("<strong>Optimizar el punto de corte</strong> es elegir el umbral de score que separa a los solicitantes aprobados de "
         "los rechazados para que la utilidad esperada sea la mayor posible dentro del apetito de riesgo de la entidad. La regla "
         "central: aprobar cuando la probabilidad de incumplimiento calibrada está bajo la <strong>PD de equilibrio = margen ÷ "
         "(margen + pérdida)</strong>. <a href=\"#calculator\">Prueba la calculadora</a>."),
    CRUMB="Optimización del punto de corte",
    ABOUT="Optimización del punto de corte de un score de crédito",
    SECTIONS=[
        (None,
         "<p>Un modelo de crédito ordena a los solicitantes por riesgo. El <strong>punto de corte</strong> convierte ese orden "
         "en una decisión: se aprueba a todos los que quedan sobre él y se rechaza al resto. Es el número del proceso de crédito "
         "que más dinero mueve y, muchas veces, el que se elige con menos análisis. Esta guía explica cómo fijarlo con números, "
         "paso a paso, para equipos de riesgo, política de crédito y finanzas de bancos, financieras, fintechs y retail financiero.</p>"
         "<p>Las cifras de los ejemplos son <strong>ilustrativas</strong>: números redondos elegidos para mostrar el método, no "
         "datos de ninguna cartera.</p>"),
        ("Qué decide el punto de corte",
         "<p>Mover el corte cambia un error por otro. Si lo subes, apruebas menos y pierdes menos por mora, pero rechazas a "
         "clientes que habrían pagado. Si lo bajas, ganas más ingresos a cambio de más pérdidas. Los dos números que se suelen "
         "mirar son:</p><ul>"
         "<li><strong>Tasa de aprobación (cut-off rate):</strong> la proporción de solicitantes que queda sobre el corte. Una "
         "tasa de 60 % significa que se aprueban seis de cada diez. Algunos equipos llaman «cut-off rate» a la proporción "
         "rechazada; aclara cuál usas en cada informe.</li>"
         "<li><strong>Tasa de malos de los aprobados:</strong> la proporción de créditos aprobados que se espera caiga en mora "
         "en la ventana de desempeño (por ejemplo, 90 días de mora en 12 meses).</li></ul>"
         "<p>Ninguno de los dos dice dónde parar. La utilidad sí.</p>"),
        ("Paso 1: la probabilidad de incumplimiento de equilibrio",
         "<p>Para un solicitante, aprobar conviene cuando la ganancia esperada supera la pérdida esperada:</p>"
         "<p><strong>Utilidad esperada = (1 − PD) × margen − PD × pérdida</strong></p>"
         "<p>donde <em>PD</em> es la probabilidad de incumplimiento que el modelo asigna, <em>margen</em> es lo que ganas con un "
         "crédito que se paga (intereses y comisiones, menos costo de fondeo y operación) y <em>pérdida</em> es lo que pierdes con "
         "uno que cae en mora (exposición × severidad, neto de recuperos). Si la utilidad esperada es cero, se obtiene la "
         "<strong>PD de equilibrio</strong>:</p>"
         "<p><strong>PD de equilibrio = margen ÷ (margen + pérdida)</strong></p>"
         "<p>Ejemplo ilustrativo: un crédito de 1.000 deja un margen de 150 si se paga y una pérdida de 650 si cae en mora. La PD "
         "de equilibrio es 150 ÷ 800 = 18,75 %. Cada solicitante con PD menor a 18,75 % suma utilidad esperada; cada uno sobre "
         "ese valor la resta. El corte óptimo es el score donde la PD cruza esa línea, siempre que el modelo esté calibrado.</p>"),
        ("Paso 2: un ejemplo con números",
         "<p>Supón 10.000 solicitantes repartidos en cinco tramos de riesgo de 2.000 cada uno, con la misma economía de arriba "
         "(cifras ilustrativas):</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Tramos aprobados</th><th>Tasa de aprobación</th>"
         "<th>Tasa de malos de los aprobados</th><th>Utilidad esperada</th></tr></thead><tbody>"
         "<tr><td>Solo A (PD 2 %)</td><td>20 %</td><td>2,0 %</td><td>268.000</td></tr>"
         "<tr><td>A–B (PD hasta 5 %)</td><td>40 %</td><td>3,5 %</td><td>488.000</td></tr>"
         "<tr><td>A–C (PD hasta 10 %)</td><td>60 %</td><td>5,7 %</td><td>628.000</td></tr>"
         "<tr><td>A–D (PD hasta 18 %)</td><td>80 %</td><td>8,8 %</td><td><strong>640.000</strong></td></tr>"
         "<tr><td>Todos (PD hasta 32 %)</td><td>100 %</td><td>13,4 %</td><td>428.000</td></tr>"
         "</tbody></table></div>"
         "<p>La utilidad es máxima al aprobar los tramos A a D. El tramo D aporta muy poco (12.000 en 2.000 créditos) porque su "
         "PD de 18 % está justo bajo el equilibrio de 18,75 %; el tramo E, con 32 %, pierde 212.000. De ahí salen dos lecciones:</p><ul>"
         "<li>Los tramos cercanos al equilibrio casi no cambian la utilidad, pero sí el volumen y el riesgo. Ahí entran el "
         "apetito de riesgo, el capital y la estrategia.</li>"
         "<li>El óptimo es frágil. Si la pérdida por mora sube de 650 a 700, la PD de equilibrio baja a 17,6 % y el tramo D pasa "
         "a ser negativo: el mejor corte sube a A–C. El corte tiene que seguir a la economía, no al revés.</li></ul>"),
        ("Paso 3: revisa las restricciones",
         "<p>El corte que maximiza la utilidad es el punto de partida, no la respuesta final. Antes de fijarlo, revisa:</p><ul>"
         "<li><strong>Apetito de riesgo:</strong> la tasa de malos o la pérdida esperada máxima que aprobó el directorio.</li>"
         "<li><strong>Capital y fondeo:</strong> cuánto volumen soporta el balance.</li>"
         "<li><strong>Metas de volumen:</strong> el crecimiento puede justificar aprobar a propósito un tramo marginal, con su costo explícito.</li>"
         "<li><strong>Regulación y trato justo:</strong> reglas de capacidad de pago, crédito responsable y explicación de rechazos.</li>"
         "<li><strong>Calibración:</strong> la lógica del equilibrio solo funciona si una PD de 10 % significa de verdad unas 10 "
         "moras de cada 100. Revisa la calibración con datos recientes y fuera del periodo de entrenamiento.</li></ul>"),
        ("Paso 4: análisis de swap set al cambiar de modelo",
         "<p>Cuando un modelo nuevo reemplaza al actual, compara las dos políticas solicitante por solicitante, con la misma "
         "tasa de aprobación:</p><ul>"
         "<li><strong>Swap-ins:</strong> solicitantes que el modelo nuevo aprueba y el antiguo rechazaba.</li>"
         "<li><strong>Swap-outs:</strong> solicitantes que el modelo antiguo aprobaba y el nuevo rechaza.</li></ul>"
         "<p>El modelo nuevo es mejor si los swap-ins son menos riesgosos que los swap-outs. El problema: solo observas el "
         "desempeño de los swap-outs, porque los swap-ins fueron rechazados. Su desempeño hay que estimarlo, que es justamente "
         "lo que hace la <a href=\"analisis-inferencia-de-rechazados.html\">inferencia de rechazados</a>, o medirlo con una "
         "prueba controlada y acotada bajo el corte antiguo.</p>"),
        ("Paso 5: un corte o varios",
         "<p>Un solo corte supone que todos los solicitantes tienen la misma economía. Muchas veces no es así: márgenes, montos y "
         "recuperos cambian por producto, canal y segmento. Fijar un corte por segmento, cada uno con su propia PD de equilibrio, "
         "suele sumar utilidad con el mismo riesgo total. Mantén pocos segmentos, para poder explicarlos y monitorearlos, y "
         "documenta por qué existe cada uno.</p>"),
        ("Paso 6: revísalo con una frecuencia fija",
         "<p>Un corte óptimo hace seis meses puede no serlo hoy. Revísalo cuando cambien el costo de fondeo, los precios, la "
         "severidad de las pérdidas, la mezcla de solicitantes o el escenario macroeconómico, y al menos cada trimestre. "
         "Monitorea la tasa de aprobación, la mora temprana de las cosechas recientes y la calibración del score: un desvío en "
         "cualquiera de ellas es la señal para recalcular el corte.</p>"),
        ("Errores frecuentes",
         "<ul><li>Elegir el corte por tasa de aprobación («aprobamos el 60 %») sin relación con la economía.</li>"
         "<li>Usar un score sin calibrar como si fuera una probabilidad.</li>"
         "<li>Medir la política nueva solo sobre los solicitantes que aprobaba la antigua.</li>"
         "<li>Mantener el mismo corte después de que cambian los precios o el costo de fondeo.</li>"
         "<li>Fijar el corte en una planilla que nadie puede auditar después.</li></ul>"),
        ("Cómo se hace en Thorcast",
         "<p>En Thorcast, el paso del score a la decisión se hace con <strong>capas de decisión</strong>. Las "
         "<strong>Thorcast Decision Layers</strong> preconfiguradas incluyen el punto de corte de originación: ingresas la "
         "economía de tu política, como lo que ganas con un crédito que se paga y lo que pierdes con uno que cae en mora, y ves "
         "aprobación, riesgo y utilidad en cada corte, lado a lado. Cuando la decisión no calza con una capa estándar, por "
         "ejemplo reglas distintas por segmento, se la describes a MJÖ en lenguaje natural y el agente arma una "
         "<strong>Customized Decision Layer</strong> que tú revisas y apruebas.</p>"
         "<p>Así el corte se recalcula con los mismos supuestos cada vez que cambia la economía, y los supuestos y resultados "
         "quedan documentados para el comité de riesgo y el validador.</p>"),
    ],
    FAQ=[
        ("¿Qué es la optimización del punto de corte?",
         "Es el proceso de elegir el umbral de score de crédito que maximiza la utilidad esperada dentro del apetito de riesgo, "
         "el capital y las restricciones regulatorias de la entidad. Parte de la probabilidad de incumplimiento de equilibrio, "
         "margen ÷ (margen + pérdida), y se comprueba con una tabla de utilidad por tramo de score."),
        ("¿Qué es el punto de corte de un score de crédito?",
         "Es el umbral de score que separa a los solicitantes que se aprueban de los que se rechazan. Quienes quedan sobre el "
         "corte se aprueban, o pasan a la siguiente etapa del proceso; el resto se rechaza."),
        ("¿Qué es el cut-off rate?",
         "Normalmente, la tasa de aprobación en un punto de corte: la proporción de solicitantes que queda sobre él. Algunos "
         "equipos lo usan para la proporción rechazada, así que conviene poner siempre la definición junto al número."),
        ("¿Cómo se calcula el punto de corte óptimo?",
         "Calcula la PD de equilibrio, margen ÷ (margen + pérdida), y aprueba a los solicitantes cuya PD calibrada esté bajo ese "
         "valor. Después ajusta por apetito de riesgo, capital, metas de volumen y regulación, y revisa el resultado con una "
         "tabla de utilidad por tramo de score."),
        ("¿Cada cuánto hay que revisar el punto de corte?",
         "Cada vez que cambia la economía (precios, costo de fondeo, severidad) o la mezcla de solicitantes, y al menos cada "
         "trimestre. La tasa de aprobación, la mora temprana y la calibración indican cuándo recalcularlo."),
        ("¿Qué relación hay entre el punto de corte y la inferencia de rechazados?",
         "Bajar el corte significa aprobar a solicitantes que la política anterior rechazaba y cuyo desempeño nunca se observó. "
         "La inferencia de rechazados estima cómo se habrían comportado, para que el nuevo corte no se fije sobre una muestra sesgada."),
    ],
    MORE=[
        ("software-decision-de-credito.html", "Software de decisión de crédito: cómo elegir uno"),
        ("modelo-de-cobranza-propension-a-pagar.html", "Modelo de cobranza: propensión a pagar y a quién contactar primero"),
        ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados: guía paso a paso"),
        ("blog-12-es.html", "Inferencia de rechazados (reject inference) en credit scoring"),
        ("blog-03.html", "Beyond the score: why the cutoff decision is where the money is (en inglés)"),
        ("como-elegir-software-scoring-crediticio.html", "Cómo elegir software de scoring crediticio"),
        ("scoring-crediticio-ia.html", "Scoring crediticio con IA y datos alternativos"),
        ("tutorials-es.html", "Tutoriales en video"),
    ],
)

REJECT = dict(
    FILE="analisis-inferencia-de-rechazados.html",
    TITLE="Inferencia de rechazados en scoring: guía paso a paso — Thorcast.AI",
    DESC=("Cómo hacer un análisis de inferencia de rechazados (reject inference) en scoring de crédito: datos necesarios, "
          "ejemplo de parcelling con números, elección del método, validación y qué documentar."),
    H1="Análisis de inferencia de rechazados: guía paso a paso con un ejemplo",
    TAG="GUÍA",
    META="Thorcast.AI · Actualizado el 26 de noviembre de 2026 · 9 min de lectura",
    CRUMB="Análisis de inferencia de rechazados",
    ABOUT="Inferencia de rechazados en scoring de crédito",
    SECTIONS=[
        (None,
         "<p>Un score de originación aprende de los créditos que otorgaste, pero se aplica a todos los que postulan. La "
         "<strong>inferencia de rechazados</strong> (reject inference) estima cómo se habrían comportado los solicitantes "
         "rechazados, para que el modelo nuevo no aprenda solo de quienes dejó pasar la política anterior. Nuestro artículo sobre "
         "<a href=\"blog-12-es.html\">métodos y errores de la inferencia de rechazados</a> explica por qué existe el problema y "
         "las técnicas principales. Esta guía es la parte práctica: cómo hacer el análisis, paso a paso, con un ejemplo.</p>"
         "<p>Las cifras del ejemplo son <strong>ilustrativas</strong>, elegidas para mostrar el método.</p>"),
        ("Paso 1: arma la muestra de todos los solicitantes",
         "<p>Necesitas todas las solicitudes del periodo, no solo los créditos:</p><ul>"
         "<li>Un identificador y la fecha de la solicitud.</li>"
         "<li>La <strong>decisión</strong>: aprobada o rechazada. Separa a quienes fueron aprobados pero no tomaron el crédito: "
         "no son ni buenos ni malos.</li>"
         "<li>El <strong>desempeño</strong> de los aprobados, con una definición y ventana fijas (por ejemplo, 90 días de mora "
         "en 12 meses).</li>"
         "<li>Las mismas variables para aprobados y rechazados, tomadas al momento de la solicitud.</li></ul>"
         "<p>Si los rechazados no tienen las variables, o se filtraron del data warehouse, la inferencia no es posible. "
         "Corregir esa falta de datos es el primer entregable.</p>"),
        ("Paso 2: construye el score preliminar",
         "<p>Entrena un modelo solo con los aprobados (el modelo de «buenos y malos conocidos») o usa un score existente en el "
         "que confíes. Su trabajo es ordenar a los rechazados por riesgo. Comprueba que ordena bien en una muestra de aprobados "
         "fuera del periodo de entrenamiento antes de inferir nada con él.</p>"),
        ("Paso 3: infiere el desempeño (ejemplo de parcelling)",
         "<p>Asigna un score a todos, aprobados y rechazados, y agrúpalos en tramos de riesgo. En cada tramo, toma la tasa de "
         "malos observada de los aprobados y asígnales a los rechazados una tasa mayor, porque dentro del mismo tramo suelen "
         "ser más riesgosos. Aquí el factor de ajuste es 1,5:</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Tramo</th><th>Aprobados</th>"
         "<th>Tasa de malos observada</th><th>Rechazados</th><th>Tasa de malos inferida (×1,5)</th><th>Malos inferidos</th></tr></thead><tbody>"
         "<tr><td>1 (menor riesgo)</td><td>4.000</td><td>2 %</td><td>200</td><td>3 %</td><td>6</td></tr>"
         "<tr><td>2</td><td>3.000</td><td>4 %</td><td>400</td><td>6 %</td><td>24</td></tr>"
         "<tr><td>3</td><td>2.000</td><td>7 %</td><td>800</td><td>10,5 %</td><td>84</td></tr>"
         "<tr><td>4</td><td>800</td><td>12 %</td><td>1.200</td><td>18 %</td><td>216</td></tr>"
         "<tr><td>5 (mayor riesgo)</td><td>200</td><td>20 %</td><td>1.400</td><td>30 %</td><td>420</td></tr>"
         "<tr><td>Total</td><td>10.000</td><td>4,8 %</td><td>4.000</td><td>18,8 %</td><td>750</td></tr>"
         "</tbody></table></div>"
         "<p>Con <em>parcelling</em>, 750 de los 4.000 rechazados se marcan como malos, al azar dentro de cada tramo y en esas "
         "proporciones, y el resto como buenos. Con <em>fuzzy augmentation</em>, cada rechazado entra dos veces, una como bueno "
         "y otra como malo, ponderado por las probabilidades inferidas. En ambos casos la muestra de entrenamiento pasa de "
         "10.000 a 14.000 registros y su tasa de malos sube de 4,8 % a 8,8 %, más cerca de la población que el modelo va a evaluar.</p>"),
        ("Paso 4: elige el método",
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Situación</th><th>Opción razonable</th></tr></thead><tbody>"
         "<tr><td>Pocos rechazos, o la política anterior fue casi aleatoria en la zona que te importa</td><td>Entrenar solo con aprobados y documentar por qué</td></tr>"
         "<tr><td>Un score preliminar confiable y suficientes solicitantes por tramo</td><td>Parcelling</td></tr>"
         "<tr><td>Prefieres llevar la incertidumbre en vez de forzar etiquetas</td><td>Fuzzy augmentation</td></tr>"
         "<tr><td>Hay datos de buró de rechazados que obtuvieron crédito en otra entidad</td><td>Usar primero ese desempeño real e inferir solo el resto</td></tr>"
         "<tr><td>Es posible una prueba controlada y acotada bajo el corte</td><td>Hacerla: el desempeño observado vale más que cualquier inferencia</td></tr>"
         "</tbody></table></div>"),
        ("Paso 5: fija los parámetros con cuidado",
         "<ul><li><strong>Tramos:</strong> los tramos por cuantiles mantienen tamaños parejos; los de igual ancho siguen la "
         "escala del score. Fija un mínimo de registros por tramo.</li>"
         "<li><strong>Factor de ajuste:</strong> justifícalo con lo que el negocio sabe de los rechazados, o con datos de buró. "
         "Prueba un rango, no un solo valor.</li>"
         "<li><strong>Peso de la población rechazada:</strong> controla cuánto mueve la inferencia al modelo final.</li>"
         "<li><strong>Calibración y topes:</strong> calibra las probabilidades preliminares (Platt o regresión isotónica) y pon "
         "topes a los valores extremos para que no dominen.</li></ul>"),
        ("Paso 6: valida el resultado",
         "<p>La inferencia no se puede validar con los propios registros inferidos. Estas son las pruebas que un analista o "
         "validador debería ver:</p><ul>"
         "<li><strong>Medir solo con desempeño real.</strong> Los registros inferidos van al entrenamiento, nunca a la muestra "
         "de prueba ni a un fold de prueba de la validación cruzada.</li>"
         "<li><strong>Comparar con el modelo de solo aprobados</strong> en la misma muestra de prueba fuera de periodo: el "
         "desempeño no debería caer y el orden de los aprobados debería mantenerse estable.</li>"
         "<li><strong>Revisar la tasa de malos inferida:</strong> mayor que la de los aprobados en cada tramo, creciente con el "
         "riesgo y coherente con la evidencia de buró que haya.</li>"
         "<li><strong>Sensibilidad:</strong> repetir con otros factores y pesos. Si el modelo final cambia mucho, la inferencia "
         "está definiendo el resultado y necesita una justificación más sólida.</li>"
         "<li><strong>Revisión del swap set:</strong> mirar a quiénes aprobaría el modelo nuevo que el antiguo rechazaba, con la "
         "misma tasa de aprobación. Ahí es donde importa la inferencia, y donde se toma la "
         "<a href=\"optimizacion-punto-de-corte-credito.html\">decisión del punto de corte</a>.</li></ul>"),
        ("Paso 7: documenta la decisión",
         "<p>La validación del modelo va a preguntar por qué el modelo aprueba perfiles que la política anterior rechazaba. "
         "Deja por escrito la población rechazada usada, el score preliminar, el método y sus parámetros, la tasa de malos "
         "inferida por tramo, la comparación con el modelo de solo aprobados y las razones de la elección final, incluida la "
         "decisión de no usar inferencia.</p>"),
        ("Cómo se hace en Thorcast",
         "<p>En Thorcast, la inferencia de rechazados es un paso opcional entre la preparación de datos y el modelamiento. "
         "Aparece cuando el objetivo es binario y se declaró una población rechazada, con una columna de estado de aprobación. "
         "Permite parcelling y fuzzy augmentation, con el score preliminar generado automáticamente o tomado de un score "
         "existente, y ajustes de tramos, método de tramos, mínimo de registros por tramo, peso de la población rechazada, "
         "topes de probabilidad y calibración.</p>"
         "<p>Antes de cambiar nada, una vista previa compara el dataset de solo aprobados con el aumentado: registros, malos "
         "observados, malos inferidos, tasas de malos y un resumen por tramo, con advertencias. Tú decides si lo usas. Las filas "
         "inferidas se usan solo para entrenar, así que todas las métricas se calculan con desempeño real.</p>"),
    ],
    FAQ=[
        ("¿Qué significa «rechazado por scoring»?",
         "Significa que la solicitud se rechazó porque el score de crédito quedó bajo el punto de corte de la entidad. El score "
         "estima el riesgo de no pagar a partir de los datos del solicitante; cada entidad fija su propio corte, por eso la "
         "misma persona puede ser rechazada en una y aprobada en otra."),
        ("¿Qué es el análisis de inferencia de rechazados?",
         "Es el proceso de estimar cómo se habrían comportado los solicitantes de crédito rechazados y sumarlos a los datos de "
         "entrenamiento, para corregir el sesgo de una muestra formada solo por créditos aprobados."),
        ("¿Qué método de inferencia de rechazados es mejor?",
         "No hay uno que gane siempre. Parcelling y fuzzy augmentation son los más usados porque se pueden explicar. El "
         "desempeño real, de buró o de una prueba controlada, supera a cualquier inferencia cuando se puede obtener."),
        ("¿La inferencia de rechazados siempre mejora el modelo?",
         "No. Reemplaza desempeños que faltan por supuestos, y la evidencia académica sobre sus beneficios es mixta. Úsala como "
         "una decisión documentada y probada, y compárala con el modelo de solo aprobados sobre desempeño real."),
        ("¿Se pueden usar los registros inferidos para medir el modelo?",
         "No. Van solo al entrenamiento. Medir un modelo con desempeños inferidos es evaluarlo con sus propios supuestos."),
    ],
    MORE=[
        ("blog-12-es.html", "Inferencia de rechazados (reject inference) en credit scoring"),
        ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte en crédito"),
        ("como-elegir-software-scoring-crediticio.html", "Cómo elegir software de scoring crediticio"),
        ("scoring-crediticio-ia.html", "Scoring crediticio con IA y datos alternativos"),
        ("tutorials-es.html", "Tutoriales en video"),
    ],
)

COLLECT = dict(
    FILE="modelo-de-cobranza-propension-a-pagar.html",
    TITLE="Modelo de cobranza: propensión a pagar y a quién contactar primero",
    DESC=("Cómo construir un modelo de cobranza: propensión a pagar, éxito de contacto y acuerdos de pago, un ejemplo con "
          "capacidad y costos, roll rates por tramo de mora y cómo medir el resultado."),
    H1="Modelo de cobranza: propensión a pagar y a quién contactar primero",
    TAG="GUÍA",
    META="Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 9 min de lectura",
    MODIFIED="2026-11-30",
    CRUMB="Modelo de cobranza",
    ABOUT="Modelos de cobranza y recuperación",
    VIDEO=dict(src="assets/use-cases/banking/02-cobranza-recuperacion.mp4", poster="assets/use-cases/banking/02-cobranza-recuperacion-cover.jpg",
               name="Modelo de cobranza con IA: recuperar más con el mismo equipo",
               cap="Video del caso de uso: a quién contactar con el mismo equipo de cobranza. Ejemplo ilustrativo."),
    DEF=("Un <strong>modelo de cobranza</strong> predice qué cuentas en mora van a pagar, y si un contacto o una oferta cambia "
         "el resultado, para que el equipo use sus llamadas, mensajes y acuerdos de pago donde recuperan más valor neto. "
         "La regla central: gestionar una cuenta cuando <strong>recupero adicional × valor &gt; costo de la acción</strong>."),
    SECTIONS=[
        (None,
         "<p>Todo equipo de cobranza trabaja con una capacidad fija: un número de ejecutivos, de llamadas por día y de acuerdos "
         "de pago que puede ofrecer. Un modelo de cobranza decide cómo usar esa capacidad. Bien hecho, recupera más con el mismo "
         "equipo; mal hecho, gasta llamadas en clientes que habrían pagado igual y deja sin gestión a los que necesitaban un "
         "empujón.</p>"
         "<p>Esta guía es para equipos de cobranza, riesgo y operaciones de bancos, financieras, fintechs, telcos y empresas de "
         "servicios. Las cifras de los ejemplos son <strong>ilustrativas</strong>: números redondos para mostrar el método.</p>"),
        ("Tres preguntas, tres modelos",
         "<ul><li><strong>Propensión a pagar:</strong> ¿esta cuenta va a pagar, o a regularizarse, dentro de la ventana definida?</li>"
         "<li><strong>Éxito de contacto:</strong> ¿vamos a llegar a la persona correcta por este canal y a esta hora?</li>"
         "<li><strong>Aceptación de acuerdos:</strong> si ofrecemos un acuerdo de pago, ¿el cliente lo acepta y lo cumple?</li></ul>"
         "<p>Cada uno responde una decisión operativa distinta: a quién priorizar, cómo llegar y qué ofrecer. La mayoría de los "
         "equipos parte con propensión a pagar y suma los otros dos a medida que madura la estrategia.</p>"),
        ("Paso 1: segmenta por tramo de mora",
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Tramo</th><th>Objetivo habitual</th><th>Palanca principal</th></tr></thead><tbody>"
         "<tr><td>Temprana (1 a 30 días de mora)</td><td>Regularizar antes de que la cuenta pase al tramo siguiente</td><td>Recordatorios, canales digitales, una llamada a tiempo</td></tr>"
         "<tr><td>Media (31 a 90 días)</td><td>Recuperar y conservar al cliente</td><td>Acuerdos de pago y llamadas de ejecutivos</td></tr>"
         "<tr><td>Tardía (más de 90 días, castigo)</td><td>Maximizar el recupero neto de costos</td><td>Convenios, empresas externas, acción judicial</td></tr>"
         "</tbody></table></div>"
         "<p>El <strong>roll rate</strong> (la proporción de cuentas que pasan a un tramo peor cada mes) es la medida básica de "
         "salud de cada tramo. Un modelo por tramo suele funcionar mejor que uno solo para toda la cartera, porque el "
         "comportamiento y las palancas son distintos.</p>"),
        ("Paso 2: define el objetivo y reúne los datos",
         "<p>Fija un resultado por modelo y una ventana, por ejemplo «paga al menos el mínimo dentro de 30 días» o «vuelve al día "
         "dentro de 60 días». Después arma los datos tal como estaban al momento de la decisión:</p><ul>"
         "<li>Historial de pagos, días de mora, saldo, historial de tramos y promesas de pago anteriores.</li>"
         "<li>Historial de contactos: intentos, canales, horarios y resultados.</li>"
         "<li>Datos del cliente y del producto: antigüedad, productos, indicadores de ingreso o de uso.</li>"
         "<li>Datos externos donde esté permitido, como actualizaciones del buró o la validez de los datos de contacto.</li></ul>"
         "<p>Deja fuera todo lo registrado después de la fecha de decisión: infla el modelo en la prueba y falla en producción.</p>"),
        ("Paso 3: ordena por valor adicional, no por quién paga",
         "<p>Ordenar solo por propensión a pagar manda a los ejecutivos a los clientes con más probabilidad de pagar, y muchos "
         "habrían pagado sin llamada. Lo que importa es el recupero <strong>adicional</strong> que causa la acción. Ejemplo "
         "ilustrativo con 5.000 contactos al mes, un valor recuperado de 600 por caso exitoso y un costo de 15 por contacto "
         "(75.000 en total):</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>A quién van los 5.000 contactos</th><th>Cuentas adicionales recuperadas</th>"
         "<th>Valor adicional</th><th>Neto del costo de contacto</th></tr></thead><tbody>"
         "<tr><td>Selección al azar</td><td>125</td><td>75.000</td><td>0</td></tr>"
         "<tr><td>Primero la mayor propensión a pagar</td><td>180</td><td>108.000</td><td>33.000</td></tr>"
         "<tr><td>Primero el mayor valor adicional esperado</td><td>320</td><td><strong>192.000</strong></td><td><strong>117.000</strong></td></tr>"
         "</tbody></table></div>"
         "<p>Mismo equipo, mismo costo, más del triple de resultado neto. La regla de equilibrio es simple: una cuenta vale un "
         "contacto cuando la probabilidad adicional de pago por el valor supera el costo; aquí, 15 ÷ 600 = 2,5 puntos "
         "porcentuales de probabilidad adicional.</p>"),
        ("Paso 4: acuerdos de pago",
         "<p>Un acuerdo cambia parte del saldo o más plazo por una mayor probabilidad de recupero y un cliente que se conserva. "
         "El modelo debe predecir tanto la aceptación como el cumplimiento: un acuerdo aceptado que se rompe al segundo mes vale "
         "poco. Ofrécelo donde el recupero esperado más el valor de conservar al cliente supera lo que cedes, y mide los acuerdos "
         "cumplidos, no solo los aceptados.</p>"),
        ("Paso 5: mide con un grupo de control",
         "<p>Mantén un grupo de control pequeño y al azar con la estrategia actual, o usa el modelo nuevo como desafiante en una "
         "parte de la cartera. Compara recupero, tasa de regularización, roll rates y costo por cuenta recuperada entre ambos "
         "grupos. Sin control, un buen mes parece un buen modelo.</p>"),
        ("Errores frecuentes",
         "<ul><li>Llamar a los clientes con más probabilidad de pagar, que habrían pagado igual.</li>"
         "<li>Un solo modelo para todos los tramos de mora.</li>"
         "<li>Ignorar la capacidad: un modelo que ordena bien pero recomienda más contactos de los que el equipo puede hacer.</li>"
         "<li>Contar acuerdos aceptados en lugar de acuerdos cumplidos.</li>"
         "<li>Usar datos registrados después de la fecha de decisión.</li>"
         "<li>No tener grupo de control, de modo que el impacto no se puede demostrar a finanzas ni al regulador.</li></ul>"),
        ("Cómo se hace en Thorcast",
         "<p>En Thorcast, los modelos de cobranza viven en la familia <strong>Cobranza y Recuperación</strong>. NORA prepara los "
         "datos a partir de instrucciones en lenguaje natural y MJÖ entrena y compara los modelos. Tres capas de decisión "
         "convierten el score en una estrategia: <strong>Propensión a pagar</strong>, <strong>Éxito de contacto</strong> y "
         "<strong>Aceptación de acuerdos</strong>. Ingresas el valor esperado de un caso exitoso, el costo variable por cuenta "
         "gestionada y el número de cuentas al año, y ves el resultado neto en cada punto de corte.</p>"
         "<p>Con Champion–Challenger, el modelo nuevo se compara con el actual en el mismo punto de corte, con la economía de "
         "cada uno, antes de llegar a producción. Los datos sensibles pueden quedarse en tu propia infraestructura.</p>"),
    ],
    FAQ=[
        ("¿Qué es un modelo de cobranza?",
         "Un modelo que predice qué cuentas en mora van a pagar, y si contactarlas u ofrecerles un acuerdo cambia el resultado, "
         "para que el equipo de cobranza decida a quién contactar, cómo y con qué oferta dentro de su capacidad."),
        ("¿Qué es la propensión a pagar?",
         "La probabilidad de que una cuenta en mora pague, o vuelva al día, dentro de una ventana definida. Sirve para ordenar "
         "las cuentas, pero las mejores estrategias también estiman cuánto cambia esa probabilidad un contacto."),
        ("¿Cómo se priorizan las llamadas de cobranza?",
         "Ordenando las cuentas por el valor adicional esperado de contactarlas, neto del costo de la llamada, y avanzando en la "
         "lista hasta agotar la capacidad. Una cuenta vale una llamada cuando probabilidad adicional de pago × valor > costo."),
        ("¿Qué es el roll rate en cobranza?",
         "La proporción de cuentas que pasan de un tramo de mora a uno peor en un mes, por ejemplo de 1–30 a 31–60 días. Es la "
         "medida básica de cómo funciona cada etapa del proceso de cobranza."),
        ("¿Cómo se mide un modelo de cobranza?",
         "Con un grupo de control al azar o una prueba champion–challenger en parte de la cartera, comparando recupero, tasa de "
         "regularización, roll rates y costo por cuenta recuperada entre la estrategia nueva y la actual."),
    ],
    MORE=[
        ("que-es-la-morosidad.html", "Qué es la morosidad: índice de morosidad y calculadora"),
        ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte en crédito"),
        ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados: guía paso a paso"),
        ("como-predecir-churn-banca-seguros-telco.html", "Cómo predecir la fuga de clientes"),
        ("scoring-crediticio-ia.html", "Scoring crediticio con IA"),
        ("tutorials-es.html", "Tutoriales en video"),
    ],
)

CHURNWHAT = dict(
    FILE="que-es-churn.html",
    TITLE="Qué es el churn: fórmula de la tasa de churn, calculadora y cómo predecirlo",
    DESC=("Qué significa churn, cómo calcular la tasa de churn (con calculadora gratuita), churn mensual vs anual, churn de "
          "clientes vs de ingresos, y cómo lo predicen y reducen bancos, aseguradoras y telcos."),
    H1="Qué es el churn: tasa de churn, fórmula y cómo predecirlo",
    TAG="GUÍA",
    META="Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 7 min de lectura",
    MODIFIED="2026-11-30",
    CRUMB="Qué es el churn",
    ABOUT="Fuga de clientes y tasa de churn",
    CALC="churn",
    DEF=("El <strong>churn</strong> (fuga de clientes) es la proporción de clientes que deja de hacer negocios contigo en un "
         "período: cancela una póliza, cierra una cuenta, se cambia de compañía o simplemente deja de comprar. La fórmula básica "
         "es <strong>tasa de churn = clientes perdidos en el período ÷ clientes al inicio del período</strong>. "
         "<a href=\"#calculator\">Prueba la calculadora</a>."),
    SECTIONS=[
        (None,
         "<p>Toda empresa pierde clientes. El churn mide a qué velocidad. Es uno de los números que más directamente mueve los "
         "ingresos y la utilidad, porque conservar un cliente suele costar menos que conseguir uno nuevo, y cada cliente que se va "
         "se lleva sus ingresos futuros.</p>"),
        ("Cómo calcular la tasa de churn",
         "<p><strong>Tasa de churn = clientes perdidos durante el período ÷ clientes al inicio del período.</strong></p>"
         "<p>Ejemplo: empiezas el mes con 1.000 clientes y se van 50. La tasa de churn mensual es 50 ÷ 1.000 = 5 %. No sumes al "
         "denominador los clientes que llegaron durante el mes: no estaban para perderse.</p>"
         "<ul><li><strong>Tasa de retención</strong> = 1 − tasa de churn. Aquí, 95 %.</li>"
         "<li><strong>Churn anual a partir del mensual</strong> = 1 − (1 − churn mensual)<sup>12</sup>. Un 5 % mensual es cerca "
         "de 46 % al año, no 60 %: no basta con multiplicar por doce.</li>"
         "<li><strong>Vida media del cliente</strong> ≈ 1 ÷ tasa de churn. Con 5 % mensual, unos 20 meses.</li></ul>"),
        ("Tipos de churn",
         "<ul><li><strong>Churn voluntario:</strong> el cliente decide irse, por precio, servicio o una mejor oferta.</li>"
         "<li><strong>Churn involuntario:</strong> la relación termina sin una decisión, por ejemplo un pago fallido o una póliza "
         "que caduca.</li>"
         "<li><strong>Churn de clientes vs churn de ingresos:</strong> perder diez clientes pequeños no es lo mismo que perder uno "
         "grande. El churn de ingresos mide la proporción de ingresos recurrentes perdidos.</li>"
         "<li><strong>Churn silencioso:</strong> en banca y retail el cliente muchas veces no cierra nada; solo deja de usar la "
         "tarjeta o la cuenta. Define el churn como inactividad en una ventana fija, por ejemplo sin transacciones en 90 días.</li></ul>"),
        ("Por qué importa el churn",
         "<p>El churn define cuánto tiempo se queda un cliente y, por lo tanto, su <strong>valor de vida (CLTV)</strong>. Bajar el "
         "churn mensual de 5 % a 4 % alarga la vida media de unos 20 a 25 meses: una cuarta parte más de ingresos de los mismos "
         "clientes, sin costo adicional de captación. Por eso las aseguradoras miran la caducidad de pólizas, los bancos la fuga de "
         "cuentas y tarjetas, y las telcos la portabilidad con tanta atención.</p>"),
        ("Cómo predecir el churn",
         "<p>La tasa de churn dice cuántos se van; un modelo de churn dice <strong>quién</strong> está por irse, con tiempo para "
         "actuar. Aprende de clientes que se fueron y que se quedaron, con señales como la caída del uso, los reclamos, los atrasos "
         "de pago, el fin de contrato y los cambios de precio, y le asigna a cada cliente una probabilidad de irse.</p>"
         "<p>El método paso a paso, con datos, métricas y cómo dirigir las ofertas de retención, está en nuestra guía "
         "<a href=\"como-predecir-churn-banca-seguros-telco.html\">cómo predecir la fuga de clientes en banca, seguros y telco</a>.</p>"),
        ("Cómo reducir el churn sin desperdiciar ofertas",
         "<p>Llamar a todos los clientes en riesgo es caro, y algunos se habrían quedado igual. Dirige la retención a los clientes "
         "donde una oferta tiene más probabilidad de cambiar el resultado y donde su valor supera el costo de la oferta. Mide el "
         "resultado contra un grupo de control que no recibe oferta.</p>"),
        ("Cómo se hace en Thorcast",
         "<p>En Thorcast, NORA prepara los datos de clientes a partir de instrucciones en lenguaje natural y MJÖ entrena y compara "
         "modelos de churn. La capa de decisión <strong>Churn y fuga</strong> convierte el score en un plan de retención: ingresas "
         "el costo de la oferta, el costo de contacto, la tasa de éxito esperada y un retorno mínimo, y ves a cuántos clientes "
         "contactar y el resultado neto en cada punto de corte. Los datos sensibles pueden quedarse en tu propia infraestructura.</p>"),
    ],
    FAQ=[
        ("¿Qué significa churn?",
         "Churn es cuando un cliente deja de hacer negocios con una empresa: cancela una suscripción o una póliza, cierra una "
         "cuenta, se cambia de proveedor o deja de comprar. La tasa de churn es la proporción de clientes perdidos en un período."),
        ("¿Cuál es la fórmula de la tasa de churn?",
         "Tasa de churn = clientes perdidos durante el período ÷ clientes al inicio del período. Con 1.000 clientes al inicio del "
         "mes y 50 perdidos, la tasa de churn mensual es 5 %."),
        ("¿Cómo se convierte el churn mensual en anual?",
         "Churn anual = 1 − (1 − churn mensual)^12. Un churn mensual de 5 % equivale a cerca de 46 % al año, no 60 %, porque cada "
         "mes se aplica sobre los clientes que quedan."),
        ("¿Qué diferencia hay entre tasa de churn y tasa de retención?",
         "Suman 100 %. Si la tasa de churn es 5 % en un período, la tasa de retención es 95 %."),
        ("¿Cómo se predice qué clientes se van a ir?",
         "Con un modelo de predicción de churn entrenado con clientes que se fueron y que se quedaron. Asigna a cada cliente actual "
         "una probabilidad de irse, para que la retención llegue a los que están en riesgo mientras aún hay tiempo."),
    ],
    MORE=[
        ("software-prediccion-churn.html", "Software de predicción de churn: cómo elegir uno"),
        ("como-predecir-churn-banca-seguros-telco.html", "Cómo predecir la fuga de clientes en banca, seguros y telco"),
        ("modelo-churn-fuga-clientes.html", "Modelo de churn y fuga de clientes"),
        ("modelo-de-cobranza-propension-a-pagar.html", "Modelo de cobranza: propensión a pagar"),
        ("tutorials-es.html", "Tutoriales en video"),
    ],
)

DELINQ = dict(
    FILE="que-es-la-morosidad.html",
    TITLE="Qué es la morosidad: fórmula del índice de morosidad, calculadora y cómo predecirla",
    DESC=("Qué es la morosidad para una entidad que presta, cómo calcular el índice de morosidad y la cartera vencida (con "
          "calculadora gratuita), tramos de días de atraso, roll rates y cómo predecirla y reducirla con IA."),
    H1="Qué es la morosidad: índice de morosidad, fórmula y cómo predecirla",
    TAG="GUÍA",
    META="Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 7 min de lectura",
    MODIFIED="2026-11-30",
    CRUMB="Qué es la morosidad",
    ABOUT="Morosidad de cartera e índice de morosidad",
    CALC="delinq",
    DEF=("La <strong>morosidad</strong> es el atraso en el pago de un crédito después de su fecha de vencimiento. Para quien "
         "presta, el <strong>índice de morosidad</strong> es la proporción de la cartera que está atrasada: <strong>índice de "
         "morosidad = saldo en mora ÷ saldo total de la cartera</strong>, medido normalmente a 30 y a 90 días de atraso. "
         "<a href=\"#calculator\">Prueba la calculadora</a>."),
    SECTIONS=[
        (None,
         "<p>Toda entidad que presta convive con pagos atrasados. La morosidad mide cuánto de la cartera está atrasado y cuánto. "
         "Es la primera señal visible de las pérdidas de crédito: un préstamo con 90 días de atraso hoy es muy probablemente el "
         "castigo de mañana. Esta guía mira la morosidad desde el lado de quien presta: cómo medirla, leerla y predecirla.</p>"),
        ("Cómo calcular el índice de morosidad",
         "<p><strong>Índice de morosidad = saldo de créditos atrasados ÷ saldo total de la cartera.</strong></p>"
         "<p>Ejemplo: una cartera de 10.000.000 tiene 600.000 en créditos con 30 días o más de atraso. La morosidad a 30 días es "
         "600.000 ÷ 10.000.000 = 6 %. Si 350.000 de eso tiene 90 días o más de atraso, la morosidad a 90 días es 3,5 %.</p>"
         "<ul><li><strong>Por saldo o por número de créditos:</strong> el saldo muestra el dinero en riesgo; el número muestra "
         "cuántos clientes tienen problemas. Reporta ambos.</li>"
         "<li><strong>Mora de 30 días o más:</strong> una señal temprana. Muchos de estos créditos se normalizan.</li>"
         "<li><strong>Mora de 90 días o más (cartera vencida o deteriorada):</strong> el indicador más usado en el mercado. Pocos "
         "de estos créditos vuelven a estar al día, así que mueven las provisiones y las pérdidas.</li>"
         "<li><strong>Pérdida esperada de la mora a 90 días</strong> ≈ saldo con 90 días o más × (1 − tasa de recupero esperada).</li></ul>"),
        ("Tramos de días de atraso y roll rates",
         "<p>Los créditos atrasados se agrupan por <strong>días de atraso</strong>: al día, 1–29, 30–59, 60–89 y 90 o más. El "
         "<strong>roll rate</strong> es la proporción de créditos que pasa de un tramo al siguiente en un mes, por ejemplo de 30–59 "
         "a 60–89. La <strong>tasa de cura</strong> es la proporción que paga y vuelve a estar al día.</p>"
         "<p>Los roll rates dicen dónde actuar: si la mayoría de los créditos que llegan a 60 días termina en 90 o más, la "
         "cobranza tiene que empezar antes.</p>"),
        ("Morosidad vs incumplimiento (default)",
         "<ul><li><strong>Morosidad</strong> empieza el día siguiente a un pago no hecho. Puede ser pasajera.</li>"
         "<li><strong>Incumplimiento (default)</strong> es la definición que usa la entidad para considerar malo un crédito, muy "
         "a menudo 90 días de atraso. Es lo que predicen los modelos de scoring.</li>"
         "<li><strong>Castigo</strong> es el paso contable de reconocer el crédito como pérdida.</li></ul>"),
        ("Lee la morosidad por cosecha, no solo en total",
         "<p>Un índice total mezcla créditos antiguos y nuevos. Cuando la cartera crece rápido, los créditos nuevos, que aún no "
         "tuvieron tiempo de atrasarse, hacen que el índice se vea mejor de lo que es. El <strong>análisis de cosechas "
         "(vintage)</strong> agrupa los créditos por mes de otorgamiento y compara su mora a la misma edad, así ves si las "
         "aprobaciones recientes son mejores o peores.</p>"),
        ("Cómo predecir la morosidad",
         "<p>Hay dos momentos para predecirla:</p>"
         "<ul><li><strong>En el otorgamiento:</strong> un modelo de scoring estima la probabilidad de incumplimiento de cada "
         "solicitante, y el <a href=\"optimizacion-punto-de-corte-credito.html\">punto de corte</a> decide cuánto riesgo aceptar. "
         "La <a href=\"analisis-inferencia-de-rechazados.html\">inferencia de rechazados</a> corrige el sesgo de entrenar solo con "
         "créditos aprobados.</li>"
         "<li><strong>Durante la vida del crédito:</strong> un modelo de comportamiento usa el historial de pagos, el uso del cupo "
         "y otras señales para marcar a los clientes con más probabilidad de atrasarse en los próximos meses, antes del primer "
         "pago no hecho.</li></ul>"),
        ("Cómo reducir la morosidad",
         "<p>Aprueba con un modelo calibrado y un punto de corte explícito, contacta temprano a los clientes con más probabilidad "
         "de pasar al siguiente tramo y ordena la cobranza por <a href=\"modelo-de-cobranza-propension-a-pagar.html\">propensión a "
         "pagar</a>, para que cada contacto vaya donde cambia el resultado. Mide siempre contra un grupo de control.</p>"),
        ("Cómo se hace en Thorcast",
         "<p>En Thorcast, NORA prepara los datos de la cartera a partir de instrucciones en lenguaje natural y MJÖ entrena y "
         "compara modelos de scoring, de comportamiento y de cobranza. Las capas de decisión convierten los scores en un punto de "
         "corte o un plan de contacto, y los datos alternativos pueden mejorar la predicción en clientes con poco historial de "
         "crédito. Los datos sensibles pueden quedarse en tu propia infraestructura.</p>"),
    ],
    FAQ=[
        ("¿Qué es la morosidad?",
         "Es el atraso en el pago de un crédito después de su fecha de vencimiento. Dura hasta que se paga lo atrasado. El índice "
         "de morosidad es la proporción de la cartera que está atrasada."),
        ("¿Cuál es la fórmula del índice de morosidad?",
         "Índice de morosidad = saldo de créditos atrasados ÷ saldo total de la cartera. Con una cartera de 10.000.000 y 600.000 "
         "con 30 días o más de atraso, la morosidad a 30 días es 6 %."),
        ("¿Qué diferencia hay entre la mora a 30 y a 90 días?",
         "La mora a 30 días cuenta los créditos con al menos 30 días de atraso y es una señal temprana; muchos se normalizan. La "
         "mora a 90 días cuenta los créditos con al menos 90 días de atraso, que suelen considerarse cartera vencida, y está más "
         "cerca de la pérdida final."),
        ("¿Qué diferencia hay entre morosidad e incumplimiento?",
         "La morosidad empieza con cualquier pago no hecho. El incumplimiento es el punto en que la entidad considera malo el "
         "crédito, muy a menudo a los 90 días de atraso."),
        ("¿Cómo se puede predecir la morosidad?",
         "Con un modelo de scoring en el otorgamiento y un modelo de comportamiento durante la vida del crédito. Ambos estiman la "
         "probabilidad de atraso de cada cliente, para ajustar las aprobaciones y contactar a tiempo."),
    ],
    MORE=[
        ("modelo-de-cobranza-propension-a-pagar.html", "Modelo de cobranza: propensión a pagar"),
        ("optimizacion-punto-de-corte-credito.html", "Optimización del punto de corte de crédito"),
        ("analisis-inferencia-de-rechazados.html", "Análisis de inferencia de rechazados"),
        ("scoring-crediticio-ia.html", "Scoring crediticio con IA"),
    ],
)


CHURNSW = {'FILE': 'software-prediccion-churn.html', 'TITLE': 'Software de predicción de churn: cómo elegir uno (guía 2026)', 'DESC': 'Cómo elegir un software de predicción de churn para banca, seguros y telco: los cuatro tipos de herramientas, ocho criterios con qué preguntar a cada proveedor, cómo hacer una prueba de concepto justa y señales de alerta.', 'H1': 'Software de predicción de churn: cómo elegir el adecuado', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 8 min de lectura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Software de predicción de churn', 'ABOUT': 'Software de predicción de fuga de clientes', 'DEF': 'Un <strong>software de predicción de churn</strong> aprende de los clientes que se fueron y de los que se quedaron, asigna a cada cliente actual una probabilidad de irse y ayuda a decidir a quién contactar con una oferta de retención. La herramienta correcta es la que lleva de tus datos a un plan de retención con retorno medible, en un tiempo y de una forma que tu equipo pueda sostener.', 'SECTIONS': [(None, '<p>Esta guía es para equipos de marketing, retención, analítica y riesgo de bancos, aseguradoras, telcos y otros negocios de suscripción que están comparando opciones. <strong>Transparencia:</strong> la escribe Thorcast.AI, que es uno de los proveedores.</p>'), ('Qué debe hacer un software de predicción de churn', '<ul><li><strong>Preparar los datos:</strong> unir datos de clientes, productos, uso, facturación y servicio, y definir bien el churn (por ejemplo, sin actividad en 90 días), sin filtrar información del futuro al entrenamiento.</li><li><strong>Entrenar y comparar modelos</strong> y mostrar su calidad en datos que el modelo no vio: AUC, Gini, lift en los primeros deciles.</li><li><strong>Explicar cada score:</strong> qué señales empujan a un cliente a irse, para que el equipo de retención pueda actuar.</li><li><strong>Convertir el score en una decisión:</strong> a cuántos clientes contactar, con qué oferta y el retorno esperado en cada punto de corte.</li><li><strong>Puntuar la base con regularidad y monitorear</strong> que el modelo no pierda precisión con el tiempo.</li></ul>'), ('Los cuatro tipos de herramientas', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Tipo</th><th>Fortaleza</th><th>Límite</th></tr></thead><tbody><tr><td>Reglas y tableros de BI</td><td>Rápidas de empezar; todos las entienden</td><td>Describen quién se fue; rara vez predicen quién se irá</td></tr><tr><td>Scores de churn incluidos en un CRM o una plataforma de datos de clientes</td><td>Ya están donde trabaja marketing</td><td>Modelos genéricos; poco control sobre la definición de churn, los datos o la validación</td></tr><tr><td>Plataformas generales de machine learning (AutoML, notebooks)</td><td>Flexibles, para cualquier caso de uso</td><td>Necesitan científicos de datos, y el paso del score al plan de retención queda de tu lado</td></tr><tr><td>Plataformas predictivas para una industria</td><td>Preparación de datos, modelos y decisiones en un mismo flujo</td><td>Más acotadas: hechas para ciertas industrias y decisiones</td></tr></tbody></table></div><p>El error más común es comparar herramientas de familias distintas como si resolvieran el mismo problema.</p>'), ('Ocho criterios y qué preguntar a cada proveedor', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Criterio</th><th>Qué preguntar</th><th>Señal de alerta</th></tr></thead><tbody><tr><td>Tiempo al primer modelo útil</td><td>¿Cuánto tarda desde que reciben nuestros datos hasta un modelo validado?</td><td>Meses de implementación antes de ver un resultado</td></tr><tr><td>Preparación de datos</td><td>¿Quién arma la definición de churn y las variables, y cómo se evita la fuga de información?</td><td>«Solo sube una tabla limpia»</td></tr><tr><td>Calidad del modelo</td><td>¿Qué métricas fuera de muestra reportan y contra qué línea base?</td><td>Solo exactitud, sobre los datos de entrenamiento</td></tr><tr><td>Explicabilidad</td><td>¿Pueden mostrar por qué un cliente específico tiene un score alto?</td><td>Una caja negra sin motivos</td></tr><tr><td>Del score a la acción</td><td>¿Calcula a cuántos contactar y el retorno de la campaña?</td><td>Se queda en una lista de probabilidades</td></tr><tr><td>Scoring e integración</td><td>¿Cómo se puntúa la base cada mes y se envía al CRM o al call center?</td><td>Una exportación manual cada vez</td></tr><tr><td>Monitoreo</td><td>¿Cómo sabemos cuándo el modelo se degrada y hay que reentrenarlo?</td><td>Sin seguimiento de estabilidad ni desempeño</td></tr><tr><td>Ubicación de los datos y seguridad</td><td>¿Los datos sensibles pueden quedarse en nuestra infraestructura?</td><td>Los datos siempre deben ir a la nube del proveedor</td></tr></tbody></table></div>'), ('Cómo hacer una prueba de concepto justa', '<ol><li>Usa la misma muestra y la misma definición de churn con todos los proveedores.</li><li>Separa por tiempo: entrena con los meses más antiguos y prueba con los más recientes.</li><li>Compara contra lo que usas hoy: una regla, un modelo actual o una selección al azar.</li><li>Pide el lift en el 10 % y el 20 % superior del ranking, no solo el AUC: ahí se gasta el presupuesto de retención.</li><li>Lleva el resultado a dinero con tu costo de oferta, costo de contacto y tasa de éxito esperada.</li><li>Después de la prueba, planifica un piloto en vivo con un grupo de control que no recibe oferta.</li></ol>'), ('Señales de alerta', '<ul><li>Resultados mostrados solo con los datos de demostración del proveedor.</li><li>Una precisión muy alta sin explicación: suele significar que se filtró información del futuro al modelo.</li><li>No se puede cambiar la definición de churn ni la ventana de predicción.</li><li>La propuesta no incluye un grupo de control para medir el efecto real de la retención.</li></ul>'), ('Cómo ayuda Thorcast.AI', '<p>Thorcast.AI es una plataforma de analítica predictiva con agentes de IA para banca, seguros y telco. Para churn, NORA prepara los datos de clientes a partir de instrucciones en lenguaje natural, MJÖ entrena y compara modelos y explica los scores, y la capa de decisión <strong>Churn y fuga</strong> los convierte en un plan de retención con el retorno en cada punto de corte. Los datos alternativos que se construyen a partir de una dirección, un email o un teléfono pueden subir el poder predictivo, y los datos sensibles pueden quedarse en tu propia infraestructura.</p>')], 'FAQ': [('¿Qué es un software de predicción de churn?', 'Una herramienta que aprende de clientes que se fueron y que se quedaron, asigna a cada cliente actual una probabilidad de irse y ayuda a decidir a quién dirigir las ofertas de retención.'), ('¿Qué industrias usan más el software de predicción de churn?', 'Banca (fuga de cuentas y tarjetas), seguros (caducidad de pólizas), telco (portabilidad y bajas) y cualquier negocio de suscripción.'), ('¿Basta el AUC para elegir un modelo de churn?', 'No. Mira también el lift en los primeros deciles, donde se gasta el presupuesto de retención, y el retorno esperado de la campaña en cada punto de corte.'), ('¿Necesito un equipo de ciencia de datos?', 'Depende de la herramienta. Las plataformas generales de machine learning normalmente sí. Las plataformas con agentes de IA, como Thorcast, permiten que los analistas construyan y validen modelos preguntando en lenguaje natural.'), ('¿Cómo mido si la predicción de churn funciona?', 'Con un piloto en vivo: contacta a los clientes que el modelo selecciona y deja un grupo de control similar sin oferta. La diferencia de churn entre ambos grupos es el efecto real.')], 'MORE': [('que-es-churn.html', 'Qué es el churn: fórmula de la tasa de churn y calculadora'), ('como-predecir-churn-banca-seguros-telco.html', 'Cómo predecir la fuga de clientes en banca, seguros y telco'), ('modelo-churn-fuga-clientes.html', 'Modelo de churn y fuga de clientes'), ('como-elegir-software-scoring-crediticio.html', 'Cómo elegir un software de scoring crediticio')]}


CREDITDEC = {'FILE': 'software-decision-de-credito.html', 'TITLE': 'Software de decisión de crédito: cómo elegir uno (guía 2026)', 'DESC': 'Cómo elegir un software de decisión de crédito: qué debe hacer, los cuatro tipos de herramientas, ocho criterios con qué preguntar a cada proveedor, cómo probarlo con tus datos y señales de alerta.', 'H1': 'Software de decisión de crédito: cómo elegir el adecuado', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 8 min de lectura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Software de decisión de crédito', 'ABOUT': 'Software de decisión de crédito', 'DEF': 'Un <strong>software de decisión de crédito</strong> convierte la información de un solicitante en una decisión: aprobar, rechazar o derivar a revisión, y con qué cupo, precio o plazo. Combina un modelo de riesgo, la política de crédito y un punto de corte, y debería mostrar el impacto económico de esa política antes de ponerla en producción.', 'SECTIONS': [(None, '<p>Esta guía es para equipos de riesgo, crédito y analítica de bancos, financieras, fintechs, retail financiero, aseguradoras y telcos. <strong>Transparencia:</strong> la escribe Thorcast.AI, que es uno de los proveedores.</p>'), ('Qué debe hacer un software de decisión de crédito', '<ul><li><strong>Reunir los datos</strong> de cada solicitud: historial interno, datos de buró y, cuando aportan, datos alternativos.</li><li><strong>Estimar el riesgo</strong> con un modelo calibrado, para que una probabilidad de incumplimiento de 5 % signifique de verdad cerca de 5 malos de cada 100.</li><li><strong>Aplicar la política:</strong> reglas de elegibilidad, exclusiones y límites por segmento.</li><li><strong>Fijar el punto de corte</strong> donde se equilibran la utilidad esperada, la tasa de aprobación y el apetito de riesgo.</li><li><strong>Explicar cada decisión</strong>, sobre todo los rechazos, y dejar registro para auditoría y el regulador.</li><li><strong>Monitorear</strong> aprobaciones, tasa de malos y estabilidad del modelo, y permitir una prueba champion–challenger antes de reemplazar un modelo.</li></ul>'), ('Los cuatro tipos de herramientas', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Tipo</th><th>Fortaleza</th><th>Límite</th></tr></thead><tbody><tr><td>Motores de reglas de negocio</td><td>Reglas rápidas y flexibles que el negocio puede cambiar</td><td>La calidad de la decisión depende de un modelo que otro tiene que construir</td></tr><tr><td>Soluciones de decisión de los burós de crédito</td><td>Datos y un score genérico ya incluidos</td><td>Modelos genéricos; poco espacio para usar tus propios datos e historial</td></tr><tr><td>Sistemas de originación con módulo de decisión</td><td>Flujo, documentos y decisión en un solo sistema</td><td>La parte analítica suele ser básica, y cambiar un modelo puede tomar un proyecto largo</td></tr><tr><td>Plataformas predictivas con capas de decisión</td><td>Modelos hechos con tus datos y su impacto económico en cada punto de corte</td><td>Deben conectarse al sistema que ejecuta tu flujo de originación</td></tr></tbody></table></div><p>Muchas entidades combinan dos de ellas: una plataforma que construye el modelo y fija la política, y un sistema de originación o un motor de reglas que la ejecuta en el punto de venta.</p>'), ('Ocho criterios y qué preguntar a cada proveedor', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Criterio</th><th>Qué preguntar</th><th>Señal de alerta</th></tr></thead><tbody><tr><td>Calidad del modelo</td><td>¿Qué métricas fuera de muestra reportan frente a nuestro score actual?</td><td>Solo resultados con los datos de demostración del proveedor</td></tr><tr><td>Uso de nuestros datos</td><td>¿El modelo puede aprender de nuestro historial, incluidos los rechazados?</td><td>Un mismo score genérico para todas las entidades</td></tr><tr><td>Calibración</td><td>¿Las probabilidades estimadas coinciden con la tasa de malos observada por tramo?</td><td>Solo un ranking, sin probabilidades calibradas</td></tr><tr><td>Del score a la política</td><td>¿Muestra aprobación, tasa de malos y utilidad en cada punto de corte?</td><td>El corte se fija por intuición o con una regla fija</td></tr><tr><td>Explicabilidad</td><td>¿Pueden mostrar los motivos principales de cada rechazo?</td><td>Una caja negra sin motivos</td></tr><tr><td>Velocidad de cambio</td><td>¿Cuánto tarda actualizar un modelo o una regla?</td><td>Un proyecto nuevo por cada cambio</td></tr><tr><td>Pruebas y monitoreo</td><td>¿Podemos hacer una prueba champion–challenger y seguir la estabilidad?</td><td>No hay forma de comparar un modelo nuevo en producción</td></tr><tr><td>Ubicación de los datos y seguridad</td><td>¿Los datos sensibles pueden quedarse en nuestra infraestructura?</td><td>Los datos siempre deben ir a la nube del proveedor</td></tr></tbody></table></div>'), ('Cómo probarlo con tus datos', '<ol><li>Elige una muestra reciente de solicitudes con resultado conocido, incluidos los rechazados cuando sea posible.</li><li>Pide a todos los proveedores trabajar con la misma muestra y la misma definición de incumplimiento.</li><li>Compara contra tu score actual en un período reservado por tiempo, no solo con los datos de entrenamiento.</li><li>Ingresa la economía de tu producto (margen de un crédito que se paga, pérdida de uno que cae) y compara la utilidad al mismo riesgo.</li><li>Revisa las explicaciones de algunos rechazos reales con el equipo que habla con los clientes.</li><li>Antes de reemplazar el modelo, corre el nuevo en paralelo como challenger y compara decisiones.</li></ol>'), ('Señales de alerta', '<ul><li>El proveedor habla de tasa de aprobación, pero nunca de la tasa de malos con esa misma aprobación.</li><li>El modelo se entrena solo con créditos aprobados y nadie menciona la <a href="analisis-inferencia-de-rechazados.html">inferencia de rechazados</a>.</li><li>No se revisa la calibración: probabilidades que no calzan con la realidad llevan a puntos de corte equivocados.</li><li>Cada cambio de un modelo o una regla exige un contrato nuevo o un proyecto largo.</li></ul>'), ('Cómo ayuda Thorcast.AI', '<p>Thorcast.AI es una plataforma de analítica predictiva con agentes de IA. NORA prepara los datos, MJÖ entrena y compara modelos de scoring contra el tuyo actual, y las <strong>capas de decisión</strong> muestran aprobación, tasa de malos y utilidad en cada punto de corte. Puedes usar las <strong>Thorcast Decision Layers</strong> preconfiguradas, o describir tu propia regla a MJÖ y obtener una <strong>Customized Decision Layer</strong> que revisas y apruebas. Los datos alternativos pueden subir el poder predictivo en solicitantes con poco historial, y los datos sensibles pueden quedarse en tu propia infraestructura. Mira cómo fijar el corte en nuestra <a href="optimizacion-punto-de-corte-credito.html">guía del punto de corte</a>.</p>')], 'FAQ': [('¿Qué es un software de decisión de crédito?', 'Un software que convierte los datos de cada solicitud de crédito en una decisión (aprobar, rechazar o derivar) y sus condiciones, combinando un modelo de riesgo, la política de crédito y un punto de corte.'), ('¿Qué diferencia hay entre scoring y decisión de crédito?', 'El scoring estima el riesgo de cada solicitante. La decisión usa ese score, junto con la política y la economía del producto, para decidir a quién aprobar y en qué condiciones.'), ('¿Basta con un motor de reglas?', 'Un motor de reglas ejecuta bien las decisiones, pero la calidad de la decisión depende del modelo y del punto de corte que hay detrás. La mayoría de las entidades necesita ambos: un buen modelo y una forma de aplicarlo.'), ('¿Cómo elijo el punto de corte?', 'Con la economía del producto: el margen de un crédito que se paga y la pérdida de uno que cae en incumplimiento. El corte rentable es donde la utilidad esperada es mayor dentro de tu apetito de riesgo.'), ('¿Cuánto tarda cambiar un modelo de crédito?', 'Con herramientas tradicionales suele ser un proyecto de semanas o meses. Con Thorcast, un modelo challenger se entrena y se compara con tu score actual en horas.')], 'MORE': [('optimizacion-punto-de-corte-credito.html', 'Optimización del punto de corte y calculadora'), ('como-elegir-software-scoring-crediticio.html', 'Cómo elegir un software de scoring crediticio'), ('analisis-inferencia-de-rechazados.html', 'Análisis de inferencia de rechazados'), ('que-es-la-morosidad.html', 'Qué es la morosidad')]}


AUTOML = {'FILE': 'plataforma-automl.html', 'TITLE': 'Plataforma de AutoML para banca, seguros y telco: qué buscar (2026)', 'DESC': 'Qué hace una plataforma de AutoML, qué necesitan bancos, aseguradoras y telcos además de precisión, ocho criterios de evaluación, los principales casos de uso y cómo el AutoML con agentes de IA lleva de los datos a la decisión.', 'H1': 'Plataforma de AutoML para banca, seguros y telco: qué buscar', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 8 min de lectura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Plataforma de AutoML', 'ABOUT': 'Plataformas de machine learning automatizado (AutoML)', 'DEF': 'Una <strong>plataforma de AutoML</strong> (machine learning automatizado) automatiza los pasos repetitivos de construir un modelo predictivo: preparar variables, probar muchos algoritmos, ajustarlos y comparar resultados. En banca, seguros y telco, las mejores plataformas además explican cada predicción, revisan la calibración y convierten el modelo en una decisión de negocio.', 'SECTIONS': [(None, '<p>Construir un modelo predictivo a mano toma semanas: limpiar datos, crear variables, probar algoritmos y validar resultados. El AutoML hace gran parte de ese trabajo de forma automática, para que analistas y científicos de datos dediquen su tiempo a la pregunta de negocio. Esta guía explica qué buscar cuando los modelos van a decidir crédito, retención o fraude.</p>'), ('Qué hace una plataforma de AutoML', '<ul><li><strong>Preparación de datos:</strong> une tablas, trata valores faltantes y crea variables candidatas.</li><li><strong>Búsqueda de modelos:</strong> entrena muchos algoritmos (gradient boosting, regresión logística, redes neuronales y otros) y los ajusta.</li><li><strong>Validación:</strong> compara los modelos con datos que no vieron y los ordena por la métrica que importa.</li><li><strong>Explicación:</strong> muestra qué variables mueven cada predicción.</li><li><strong>Despliegue y monitoreo:</strong> puntúa datos nuevos y sigue si el modelo mantiene su precisión.</li></ul>'), ('Qué necesitan banca, seguros y telco además de precisión', '<p>En estas industrias un modelo no está listo cuando ordena bien. También debe:</p><ul><li><strong>Evitar la fuga de información:</strong> ninguna variable puede usar datos que no estarían disponibles al momento de decidir.</li><li><strong>Estar calibrado:</strong> una probabilidad estimada de 10 % debe significar cerca de 10 casos de cada 100.</li><li><strong>Ser explicable:</strong> los rechazos de crédito y las decisiones de precio necesitan motivos claros para clientes y reguladores.</li><li><strong>Traducirse en dinero:</strong> la pregunta útil es a cuántos clientes aprobar, contactar o bloquear, y cuánto vale eso.</li><li><strong>Respetar dónde viven los datos:</strong> los datos sensibles pueden quedarse en la infraestructura propia de la empresa.</li></ul>'), ('Principales casos de uso', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Caso de uso</th><th>Qué predice el modelo</th><th>Decisión que apoya</th></tr></thead><tbody><tr><td><a href="scoring-crediticio-ia.html">Scoring crediticio</a></td><td>Probabilidad de incumplimiento</td><td>Aprobar, rechazar y fijar el <a href="optimizacion-punto-de-corte-credito.html">punto de corte</a></td></tr><tr><td><a href="que-es-churn.html">Churn</a></td><td>Probabilidad de irse</td><td>Quién recibe una oferta de retención</td></tr><tr><td><a href="modelo-de-cobranza-propension-a-pagar.html">Cobranza</a></td><td>Propensión a pagar</td><td>A quién contactar primero y con qué oferta</td></tr><tr><td><a href="deteccion-fraude-machine-learning.html">Fraude</a></td><td>Probabilidad de que una transacción o solicitud sea fraudulenta</td><td>Aprobar, revisar o bloquear</td></tr><tr><td>Venta cruzada y valor del cliente</td><td>Propensión a comprar, valor esperado</td><td>Qué producto ofrecer a quién</td></tr></tbody></table></div>'), ('Ocho criterios para evaluar una plataforma de AutoML', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Criterio</th><th>Qué preguntar</th></tr></thead><tbody><tr><td>Tiempo al primer modelo útil</td><td>¿Cuánto tarda desde nuestros datos hasta un modelo validado?</td></tr><tr><td>Preparación de datos</td><td>¿Construye variables y detecta fugas de información, o espera una tabla limpia?</td></tr><tr><td>Calidad del modelo</td><td>¿Qué métricas fuera de muestra reporta y contra qué línea base?</td></tr><tr><td>Calibración</td><td>¿Revisa que las probabilidades coincidan con las tasas observadas?</td></tr><tr><td>Explicabilidad</td><td>¿Puede explicar una predicción individual en lenguaje simple?</td></tr><tr><td>Del modelo a la decisión</td><td>¿Muestra el impacto de negocio en cada punto de corte?</td></tr><tr><td>Quién puede usarla</td><td>¿Pueden trabajar con ella los analistas de negocio, o solo científicos de datos?</td></tr><tr><td>Ubicación de los datos y seguridad</td><td>¿Los datos sensibles pueden quedarse en nuestra infraestructura?</td></tr></tbody></table></div>'), ('AutoML con agentes de IA', '<p>El AutoML clásico automatiza el entrenamiento de modelos. El AutoML con agentes de IA va más allá: el usuario describe el objetivo en lenguaje natural, y los agentes preparan los datos, entrenan y comparan modelos, los explican y proponen la decisión. El equipo revisa y aprueba cada paso, así la velocidad no se paga con control.</p>'), ('Cómo ayuda Thorcast.AI', '<p>Thorcast.AI es una plataforma de analítica predictiva con agentes de IA para banca, seguros y telco. <strong>NORA</strong> prepara y enriquece los datos a partir de instrucciones en lenguaje natural, <strong>MJÖ</strong> entrena, compara y explica los modelos, y las <strong>capas de decisión</strong> convierten cada score en una decisión de negocio con su impacto económico. Los datos alternativos propios, construidos a partir de una dirección, un email o un teléfono, pueden subir el poder predictivo sin integrar un proveedor nuevo. Un modelo nuevo toma horas en vez de meses, y los datos sensibles pueden quedarse en tu propia infraestructura.</p>')], 'FAQ': [('¿Qué es una plataforma de AutoML?', 'Un software que automatiza los pasos repetitivos de construir un modelo de machine learning: preparar variables, entrenar y ajustar muchos algoritmos, y compararlos con datos que no vieron.'), ('¿El AutoML reemplaza a los científicos de datos?', 'No. Quita trabajo repetitivo para que científicos de datos y analistas se concentren en la pregunta de negocio, los datos y la validación. Las personas siguen revisando y aprobando cada modelo.'), ('¿El AutoML sirve en industrias reguladas como banca y seguros?', 'Sí, cuando la plataforma explica cada predicción, revisa la calibración, evita la fuga de información y deja registro de cómo se construyó y validó cada modelo.'), ('¿Qué diferencia hay entre AutoML y AutoML con agentes de IA?', 'El AutoML clásico automatiza el entrenamiento. Con agentes de IA, el usuario describe el objetivo en lenguaje natural y los agentes además preparan los datos, explican los modelos y proponen la decisión de negocio.'), ('¿Cuánto tarda construir un modelo con AutoML?', 'Depende de los datos y de la plataforma. Con Thorcast, un modelo validado y su capa de decisión toman horas.')], 'MORE': [('software-decision-de-credito.html', 'Software de decisión de crédito: cómo elegir uno'), ('software-prediccion-churn.html', 'Software de predicción de churn: cómo elegir uno'), ('como-elegir-software-scoring-crediticio.html', 'Cómo elegir un software de scoring crediticio'), ('thorcast-vs-datarobot-es.html', 'Thorcast.AI vs DataRobot')]}

CHAMPGUIDE = {'FILE': 'como-hacer-una-prueba-champion-challenger.html', 'TITLE': 'Cómo hacer una prueba champion–challenger en modelos de crédito (paso a paso)', 'DESC': 'Guía paso a paso para una prueba champion–challenger (campeón y retador) en modelos de crédito y riesgo: el archivo de comparación, Gini y KS, el mismo punto de operación, el swap set y el impacto económico, con un ejemplo resuelto.', 'H1': 'Cómo hacer una prueba champion–challenger en modelos de crédito', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 9 min de lectura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Prueba champion–challenger', 'ABOUT': 'Pruebas champion–challenger de modelos de riesgo de crédito', 'VIDEO': {'src': 'assets/tutorials/5-campeon-desafiante.mp4', 'poster': 'assets/tutorials/5-campeon-desafiante-cover.jpg', 'name': 'Champion–Challenger: desafía a tu mejor modelo', 'cap': 'Tutorial: compara un modelo retador con tu modelo actual y mide el impacto económico en Thorcast.AI.'}, 'DEF': 'Una <strong>prueba champion–challenger</strong> (campeón y retador) compara el modelo que usas hoy (el campeón) con uno nuevo (el retador) sobre los mismos clientes, el mismo período y la misma definición de malo, y reemplaza al campeón solo cuando el retador da un mejor resultado de negocio en el punto de corte que de verdad vas a usar.', 'SECTIONS': [('Cuándo hacerla', '<ul><li>Entrenaste un modelo nuevo o un proveedor te ofrece uno.</li><li>Quieres saber cuánto suma a tu score actual una fuente de datos nueva, como datos alternativos.</li><li>El monitoreo muestra deriva (un PSI que sube) o una caída del Gini o del KS.</li><li>Cambiaron el producto, el canal o la política de crédito.</li></ul>'), ('Paso 1. Escribe la pregunta y la regla de decisión', '<p>Antes de mirar cualquier resultado, acuerda qué te haría cambiar: por ejemplo, <em>«reemplazar al campeón si, con 70 % de aprobación, el retador baja la tasa de malos en al menos medio punto y sube la utilidad neta»</em>. Fijar la regla primero mantiene honesta la prueba y acorta la discusión en el comité.</p>'), ('Paso 2. Arma el archivo de comparación', '<p>Una fila por solicitud, con:</p><ul><li>un ID del registro;</li><li>el resultado observado (bueno o malo) una vez maduro;</li><li>el score del campeón y el del retador para ese mismo registro;</li><li>la dirección de cada score: si un valor más alto significa más o menos riesgo.</li></ul><p>Ambos scores deben cubrir la misma población y el mismo período. Si el retador usa datos nuevos, enriquece los registros como estaban al momento de la decisión, no como están hoy.</p>'), ('Paso 3. Compara el poder de ordenamiento', '<p>Parte por las métricas de siempre sobre los mismos registros: <strong>AUC, Gini y KS</strong>, más la tasa de eventos. Luego divide cada score en tramos (quintiles, deciles o veintiles) y compara la tasa de malos tramo a tramo. Un buen retador muestra una pendiente más marcada: menos malos en los mejores tramos y más en los peores.</p>'), ('Paso 4. Compara en el mismo punto de operación', '<p>Dos scores en escalas distintas no pueden compartir un corte numérico. Compáralos con la misma proporción de la población, por ejemplo aprobando el mejor 70 % según cada modelo. Luego mira el <strong>swap set</strong>: a quién aprueba un modelo y rechaza el otro.</p><p><strong>Ejemplo resuelto (cifras ilustrativas):</strong> 10.000 solicitantes, 1.000 de ellos malos; ambos modelos aprueban 7.000.</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Grupo</th><th>Solicitantes</th><th>Malos</th><th>Tasa de malos</th></tr></thead><tbody><tr><td>Aprobados por ambos</td><td>6.100</td><td>342</td><td>5,6 %</td></tr><tr><td>Aprobados solo por el campeón</td><td>900</td><td>118</td><td>13,1 %</td></tr><tr><td>Aprobados solo por el retador</td><td>900</td><td>38</td><td>4,2 %</td></tr><tr><td><strong>Campeón: total aprobado</strong></td><td>7.000</td><td>460</td><td>6,6 %</td></tr><tr><td><strong>Retador: total aprobado</strong></td><td>7.000</td><td>380</td><td>5,4 %</td></tr></tbody></table></div><p>Los dos modelos coinciden en la mayoría de los solicitantes. Toda la diferencia está en los 900 que intercambian: el retador rechaza un grupo con 13,1 % de malos y aprueba en su lugar uno con 4,2 %.</p>'), ('Paso 5. Traduce la diferencia a dinero', '<p>Las métricas convencen a los analistas; el dinero convence al comité. Supón, como ilustración, un margen de 300 por crédito bueno y una pérdida de 2.000 por crédito malo:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Campeón</th><th>Retador</th></tr></thead><tbody><tr><td>Créditos buenos aprobados</td><td>6.540</td><td>6.620</td></tr><tr><td>Créditos malos aprobados</td><td>460</td><td>380</td></tr><tr><td>Margen de los buenos</td><td>1.962.000</td><td>1.986.000</td></tr><tr><td>Pérdidas de los malos</td><td>−920.000</td><td>−760.000</td></tr><tr><td><strong>Resultado neto</strong></td><td><strong>1.042.000</strong></td><td><strong>1.226.000</strong></td></tr></tbody></table></div><p>Con la misma tasa de aprobación, el retador suma 184.000 por cada 10.000 solicitantes. Repite el cálculo en varios puntos de corte: un retador también sirve para aprobar más clientes con la misma tasa de malos.</p>'), ('Paso 6. Decide, implementa y guarda la evidencia', '<ol><li>Aplica la regla que escribiste en el paso 1.</li><li>Si necesitas evidencia en condiciones reales, haz una prueba en vivo: envía del 10 % al 20 % de los nuevos solicitantes al retador y el resto al campeón.</li><li>Despliega al ganador y monitorea el PSI y el desempeño desde el primer mes.</li><li>Guarda el reporte de la comparación: es la evidencia que pedirán validadores, auditores y el regulador.</li></ol>'), ('Buenas prácticas', '<ul><li>Usa la misma población, el mismo período y la misma definición de malo para ambos modelos.</li><li>Deja madurar el resultado antes de comparar: 30 o más días de mora da una señal más temprana que 90.</li><li>Compara en el punto de corte que de verdad usarás, no solo con el Gini total.</li><li>Incluye el impacto económico y, cuando importe, cuántas revisiones manuales necesita cada modelo.</li></ul>'), ('Cómo ayuda Thorcast.AI', '<ul><li><strong>Champion–Challenger</strong> recibe un archivo con el ID del registro, el objetivo observado y una columna de score por modelo, así cualquiera de los dos puede venir de fuera de Thorcast, como tu scorecard actual o un score de buró.</li><li>Una verificación de compatibilidad confirma que ambos scores describen la misma población y avisa de duplicados, valores faltantes o un objetivo que no es binario.</li><li>Compara AUC, Gini y KS, el scorecard de cada modelo por quintiles, deciles o veintiles, y un scorecard diferencial tramo a tramo.</li><li>En un punto de operación (el X % de mayor riesgo) muestra las dos matrices de confusión y el cambio marginal, con un veredicto sobre qué modelo clasifica mejor.</li><li>La hoja de capas de decisión calcula el resultado económico de ambos modelos con los mismos supuestos, para créditos de pago único y en cuotas, fraude, cobranza, fuga, calificación de leads, propensión y venta cruzada, con el ganador económico en el corte y un barrido de puntos de corte.</li></ul>')], 'FAQ': [('¿Qué diferencia hay entre una prueba champion–challenger y una prueba A/B?', 'Es la misma idea aplicada a modelos de decisión. Una prueba champion–challenger también puede hacerse sobre datos históricos, comparando ambos scores sobre los mismos solicitantes pasados, antes de afectar a ningún cliente.'), ('¿Qué parte del flujo debe recibir el retador en una prueba en vivo?', 'Normalmente del 10 % al 20 %: suficiente para medir el resultado con confianza y lo bastante poco para limitar el riesgo si el retador rinde menos.'), ('¿Puedo comparar modelos entrenados con datos distintos?', 'Sí. Lo que debe coincidir es la población, el período y el resultado. Cada modelo puede usar sus propias variables; justamente así se mide cuánto suman los datos nuevos.'), ('¿Por qué comparar con la misma tasa de aprobación y no con el mismo score?', 'Porque dos modelos rara vez comparten escala. Fijar la proporción de aprobados pone a ambos en igualdad de condiciones y muestra la disyuntiva real que enfrentará el negocio.'), ('¿Cuánto toma una prueba champion–challenger?', 'Una comparación sobre datos históricos toma horas. Una prueba en vivo necesita que madure el resultado, lo que en crédito suele significar varios meses de colocaciones.')], 'MORE': [('modelo-campeon-retador.html', 'Champion–challenger: definición (glosario)'), ('optimizacion-punto-de-corte-credito.html', 'Optimización del punto de corte'), ('indice-de-estabilidad-poblacional.html', 'Índice de estabilidad poblacional (PSI)'), ('analisis-inferencia-de-rechazados.html', 'Análisis de inferencia de rechazados'), ('datos-alternativos-scoring-crediticio.html', 'Datos alternativos para scoring crediticio'), ('tutorials-es.html', 'Tutoriales en video')]}

THINFILE = {'FILE': 'scoring-clientes-sin-historial-crediticio.html', 'TITLE': 'Scoring para clientes sin historial crediticio (thin file): cómo evaluarlos', 'DESC': 'Cómo evaluar a solicitantes sin historial o nuevos al crédito con datos alternativos: segmentos, método paso a paso, resultados publicados de Gini por profundidad de buró, un ejemplo resuelto y buenas prácticas.', 'H1': 'Scoring para clientes sin historial crediticio: cómo evaluar a los thin file', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 9 min de lectura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Clientes sin historial crediticio', 'ABOUT': 'Scoring crediticio para clientes sin historial o nuevos al crédito', 'VIDEO': {'src': 'assets/use-cases/banking/01-originacion-credito.mp4', 'poster': 'assets/use-cases/banking/01-originacion-credito-cover.jpg', 'name': 'Scoring crediticio con IA: aprobar más créditos con el mismo riesgo', 'cap': 'Video del caso de uso: originación de crédito con datos alternativos. Ejemplo ilustrativo.'}, 'DEF': 'Un solicitante <strong>thin file</strong> (sin historial suficiente) tiene tan poca historia en el buró que un score tradicional no logra ordenarlo bien: adultos jóvenes, inmigrantes recientes, trabajadores informales o personas que siempre han pagado en efectivo. El <strong>scoring para clientes sin historial</strong> suma otra evidencia, como datos alternativos, para que el prestamista apruebe a los buenos clientes de este grupo con un riesgo controlado.', 'SECTIONS': [('Tres segmentos, tres estrategias', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Segmento</th><th>Qué muestra el buró</th><th>De dónde viene la evidencia</th></tr></thead><tbody><tr><td>Con historial</td><td>Varios productos y una historia larga</td><td>El buró, enriquecido con datos internos y alternativos</td></tr><tr><td>Thin file</td><td>Uno o dos productos, o una historia corta</td><td>Una mezcla: lo que tiene el buró más datos alternativos</td></tr><tr><td>Sin historial (no hit)</td><td>Nada</td><td>Datos alternativos, la solicitud y la relación que ya tenga con el prestamista</td></tr></tbody></table></div><p>Tratar a los tres grupos de la misma forma es la razón más común por la que los thin file terminan rechazados por defecto. Identifica primero el segmento y luego decide qué datos y qué modelo ordenarán a cada uno.</p>'), ('Qué datos ayudan', '<ul><li><strong>Calidad del contacto:</strong> si el email y el teléfono son válidos, su antigüedad y el operador.</li><li><strong>Huella digital:</strong> a qué tipos de plataformas está vinculado un email o un teléfono.</li><li><strong>Ubicación:</strong> el perfil del área alrededor de la dirección del solicitante.</li><li><strong>Relación y pagos:</strong> cuentas, depósitos o pagos de servicios que el cliente comparte o ya tiene contigo.</li></ul><p>Más sobre cada familia en <a href="datos-alternativos-scoring-crediticio.html">datos alternativos para scoring crediticio</a>.</p>'), ('Método paso a paso', '<ol><li><strong>Segmenta</strong> a los solicitantes por profundidad de buró: con historial, thin file y sin historial.</li><li><strong>Arma la muestra</strong> con el resultado de los créditos aprobados y, cuando se pueda, una <a href="analisis-inferencia-de-rechazados.html">inferencia de rechazados</a>, porque los thin file están sobrerrepresentados entre ellos.</li><li><strong>Enriquece al momento de la decisión:</strong> agrega los datos alternativos como estaban cuando llegó cada solicitud, no como están hoy.</li><li><strong>Entrena</strong> un modelo con indicadores de segmento, o uno dedicado para thin file y sin historial cuando hay volumen suficiente.</li><li><strong>Valida por segmento:</strong> Gini y KS en total y, sobre todo, dentro de los grupos thin file y sin historial.</li><li><strong>Fija el punto de corte por segmento</strong> con la economía del producto, y parte con cupos más bajos que crecen a medida que el cliente paga.</li><li><strong>Monitorea y desafía:</strong> sigue el PSI y la tasa de malos por segmento, y compara modelos nuevos con una <a href="como-hacer-una-prueba-champion-challenger.html">prueba champion–challenger</a>.</li></ol>'), ('Qué resultados esperar', '<p>En 68 modelos de 12 países, sumar datos alternativos subió el Gini propio de cada institución en una mediana de 35 %. Mientras menos historial tienen los clientes, mayor es la mejora:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Segmento</th><th>Mejora mediana del Gini</th></tr></thead><tbody><tr><td>Con historial en el buró</td><td>+11 %</td></tr><tr><td>Thin file</td><td>+32 %</td></tr><tr><td>Sin historial en el buró</td><td>+36 %</td></tr></tbody></table></div><p>Por sí solas, sin datos de buró, Core Signals y Deep Signals llegan a un Gini de 0,31 en clientes con poco o ningún historial. Estas cifras vienen de la experiencia del equipo fundador en banca, financieras y telco (<a href="preguntas-frecuentes.html#gini-uplift">resultados por país</a>); una prueba de concepto mide la mejora en tu propia cartera.</p>'), ('Ejemplo resuelto (cifras ilustrativas)', '<p>Un prestamista recibe 20.000 solicitudes al mes; 6.000 son thin file o sin historial. Con la política actual basada en el buró aprueba el 20 % de ellas, 1.200 solicitantes, con una tasa de malos de 9 %.</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Política actual</th><th>Modelo con datos alternativos</th></tr></thead><tbody><tr><td>Solicitantes thin file</td><td>6.000</td><td>6.000</td></tr><tr><td>Aprobados</td><td>1.200 (20 %)</td><td>2.700 (45 %)</td></tr><tr><td>Tasa de malos de los aprobados</td><td>9 %</td><td>9 %</td></tr><tr><td>Créditos adicionales al mes</td><td>—</td><td>+1.500</td></tr></tbody></table></div><p>Como el modelo nuevo ordena mejor a este grupo, el prestamista puede aprobar a más del doble de solicitantes thin file con la misma tasa de malos. Partir con cupos más bajos y subirlos a medida que los clientes pagan mantiene controlado el riesgo de los primeros meses.</p>'), ('Buenas prácticas', '<ul><li>Usa datos obtenidos de forma lícita y con el consentimiento que exige tu mercado.</li><li>Revisa la equidad: el modelo no debe actuar como sustituto de características protegidas.</li><li>Mantén cada variable explicable, para poder justificar un rechazo ante el cliente y el regulador.</li><li>Informa los resultados por segmento: un Gini total puede esconder cómo se comporta el modelo con los thin file.</li><li>Planifica la graduación: cuando un cliente thin file construye historial, su comportamiento se vuelve tu mejor dato.</li></ul>'), ('Cómo ayuda Thorcast.AI', '<ul><li>Cada registro ya tiene una llave (un email, un teléfono, una dirección) y la red de enriquecimiento la convierte en señales listas para el modelo: más de 3.000 data points condensados en 261 señales, con las familias Core Signals, Deep Signals, Geo Intelligence y Credit Bureau.</li><li>NORA prepara los datos y MJÖ entrena y compara los modelos, explica cada variable en lenguaje claro y genera reportes listos para auditoría.</li><li>Las capas de decisión muestran aprobación, riesgo e impacto económico para cada punto de corte, y Champion–Challenger compara el modelo nuevo con tu score actual.</li><li>En una prueba de concepto enriqueces una muestra, entrenas un retador y mides en alrededor de una hora cuánto mejora tu score; la preparación de datos, el entrenamiento y el scoring pueden correr en tu propia infraestructura, para que los datos sensibles se queden ahí.</li></ul>')], 'FAQ': [('¿Qué es un cliente thin file?', 'Un solicitante con poco historial crediticio en el buró, normalmente uno o dos productos o una historia corta, por lo que los scores tradicionales no logran ordenarlo de forma confiable.'), ('¿Qué diferencia hay entre thin file y sin historial (no hit)?', 'Un solicitante thin file tiene algo de historial en el buró, pero muy poco. Uno sin historial no tiene nada. Ambos se benefician de los datos alternativos, y los sin historial son los que más dependen de ellos.'), ('¿Se puede construir un score sin ningún dato de buró?', 'Sí. Los datos alternativos por sí solos pueden ordenar el riesgo: en nuestra experiencia, Core Signals y Deep Signals llegan a un Gini de 0,31 en clientes con poco o ningún historial, antes de sumar datos internos.'), ('¿Es más riesgoso evaluar a clientes thin file?', 'No, cuando el modelo los ordena bien y la política se fija con cuidado. Fijar el punto de corte por segmento y partir con cupos más bajos permite aprobar más sin subir la tasa de malos.'), ('¿Cómo sé si los datos alternativos funcionan en mi cartera?', 'Con una prueba de concepto: enriquece una muestra de solicitudes pasadas, entrena un retador y compáralo con tu score actual, sobre todo dentro del segmento thin file.')], 'MORE': [('datos-alternativos-scoring-crediticio.html', 'Datos alternativos para scoring crediticio (glosario)'), ('analisis-inferencia-de-rechazados.html', 'Análisis de inferencia de rechazados'), ('como-hacer-una-prueba-champion-challenger.html', 'Cómo hacer una prueba champion–challenger'), ('optimizacion-punto-de-corte-credito.html', 'Optimización del punto de corte'), ('scoring-crediticio-ia.html', 'Scoring crediticio con IA y datos alternativos'), ('preguntas-frecuentes.html#gini-uplift', 'Mejora del Gini por país')]}

OPSTELCO = {'FILE': 'telco-mantenimiento-predictivo-visitas-fallidas.html', 'TITLE': 'Mantenimiento predictivo en telco: prevenir fallas y visitas técnicas fallidas', 'DESC': 'Cómo las telcos usan IA para arreglar fallas antes de que el cliente reclame y para evitar visitas técnicas fallidas: qué predice cada modelo, ejemplos con Gini y ahorro neto, y cómo decidir cuántas intervenciones hacer.', 'H1': 'Mantenimiento predictivo en telco: prevenir fallas y visitas técnicas fallidas', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 7 min de lectura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Mantenimiento predictivo en telco', 'ABOUT': 'Mantenimiento predictivo y optimización de visitas técnicas en telecomunicaciones', 'VIDEO': {'src': 'assets/use-cases/telco/03-fallas-servicio.mp4', 'poster': 'assets/use-cases/telco/03-fallas-servicio-cover.webp', 'name': 'Telco: anticipar fallas de servicio antes del reclamo', 'cap': 'Video del caso de uso: prevenir fallas y reclamos en internet fijo. Ejemplo del video.'}, 'DEF': 'El <strong>mantenimiento predictivo en telco</strong> usa datos de la red, de los equipos y de los reclamos anteriores para predecir qué clientes tendrán una falla pronto, así el operador puede arreglarla antes de que el cliente llame. El mismo enfoque predice qué visitas técnicas fallarán porque no habrá nadie en casa, para confirmarlas o reagendarlas primero.', 'SECTIONS': [(None, '<p>Cada reclamo y cada visita perdida tienen un costo: tiempo del call center, técnicos, compensaciones al cliente y, con el tiempo, fuga. Ambos problemas se pueden anticipar con datos que el operador ya tiene.</p>'), ('Dos modelos, dos decisiones', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Modelo</th><th>Qué predice</th><th>Acción</th></tr></thead><tbody><tr><td>Prevención de fallas</td><td>Qué líneas o clientes tendrán una falla de servicio y reclamarán</td><td>Intervención preventiva antes de la llamada</td></tr><tr><td>Visita fallida</td><td>Qué visitas agendadas encontrarán al cliente ausente</td><td>Confirmar, reagendar o reasignar la visita primero</td></tr></tbody></table></div>'), ('Ejemplo 1: anticipar fallas antes del reclamo', '<p>En el ejemplo del video, un modelo de Thorcast sube el Gini de 0,46 a 0,63. Con las mismas intervenciones preventivas, son <strong>6.300 reclamos menos</strong> y <strong>US$ 319.000 de ahorro neto al año</strong>.</p>'), ('Ejemplo 2: evitar visitas técnicas fallidas', '<p>Aquí el modelo predice que el cliente no estará en casa. El Gini sube de 0,38 a 0,50 y, con las mismas 60.000 confirmaciones, son <strong>2.100 visitas fallidas menos</strong> y <strong>US$ 143.000 de ahorro neto al año</strong>.</p><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/telco/02-visita-fallida-cover.webp" src="assets/use-cases/telco/02-visita-fallida.mp4" aria-label="Telco: predecir visitas técnicas fallidas" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Video del caso de uso: predecir visitas técnicas fallidas. Ejemplo del video.</figcaption></figure>'), ('Cuántas intervenciones hacer', '<p>Ordena a los clientes por riesgo y actúa desde arriba mientras el ahorro esperado por acción, riesgo × costo evitado, sea mayor que el costo de actuar. La capacidad de terreno y del call center fija el límite práctico; el modelo te dice a quién poner dentro de él.</p>'), ('Cómo ayuda Thorcast.AI', '<ul><li>NORA prepara y une datos de red, equipos, reclamos y clientes a partir de instrucciones en lenguaje natural.</li><li>MJÖ entrena y compara varios algoritmos y explica qué señales determinan cada predicción.</li><li>Describe tu regla de costos a MJÖ y obtén una capa de decisión personalizada que muestra el ahorro y la capacidad en cada punto de corte.</li><li>Champion–Challenger compara el modelo con la regla actual, y el scoring puede correr en tu propia infraestructura.</li></ul>')], 'FAQ': [('¿Qué datos usa un modelo de predicción de fallas?', 'Señales de la red y de los equipos, fallas y reclamos anteriores, la antigüedad y el tipo de equipo, y la historia del cliente. El clima o la ubicación pueden sumar contexto.'), ('¿Cómo se usa la predicción de visitas fallidas?', 'Las visitas más riesgosas se confirman primero, se reagendan o se les ofrece un horario que el cliente acepte, así los técnicos dejan de ir a casas vacías.'), ('¿Cómo se mide el resultado?', 'Comparando reclamos y visitas fallidas entre el grupo gestionado con el modelo y un grupo de control parecido, con la misma cantidad de intervenciones.'), ('¿Solo sirve para internet fijo?', 'No. El mismo enfoque aplica a redes móviles, televisión de pago, servicios básicos y cualquier negocio con servicio en terreno.')], 'MORE': [('modelo-de-propension.html', 'Modelo de propensión'), ('matriz-de-confusion.html', 'Matriz de confusión'), ('curva-lift-modelo-predictivo.html', 'Lift y ganancias acumuladas'), ('modelo-churn-fuga-clientes.html', 'Modelo de churn y fuga de clientes'), ('tutorials-es.html', 'Tutoriales en video')]}

CROSSSELL = {'FILE': 'modelo-de-venta-cruzada.html', 'TITLE': 'Modelo de venta cruzada: a quién ofrecer el siguiente producto (banca, seguros, telco)', 'DESC': 'Cómo construir un modelo de venta cruzada que encuentre a quién compra gracias a la oferta y no a quién compraría igual: ventas incrementales, ejemplos de banca, telco, seguros y corredores, y a cuántos clientes contactar.', 'H1': 'Modelo de venta cruzada: a quién ofrecer el siguiente producto', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 30 de noviembre de 2026 · 8 min de lectura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Modelo de venta cruzada', 'ABOUT': 'Modelos de venta cruzada y siguiente mejor oferta', 'VIDEO': {'src': 'assets/use-cases/banking/04-venta-cruzada-activacion.mp4', 'poster': 'assets/use-cases/banking/04-venta-cruzada-activacion-cover.jpg', 'name': 'Venta cruzada con IA: a quién ofrecer el siguiente producto', 'cap': 'Video del caso de uso: venta cruzada y activación en banca. Ejemplo ilustrativo.'}, 'DEF': 'Un <strong>modelo de venta cruzada</strong> ordena a los clientes actuales según qué tan probable es que compren un producto adicional al recibir una oferta, así la misma capacidad comercial genera más ventas y más valor por cliente. Los mejores modelos apuntan a las ventas que la oferta <em>causa</em>, no a clientes que habrían comprado igual.', 'SECTIONS': [('Responder no es comprar, y comprar no siempre es efecto de la oferta', '<p>Un modelo clásico de respuesta encuentra a los clientes con más probabilidad de comprar. Algunos habrían comprado sin ninguna oferta, así que contactarlos suma costo pero no ventas. Una mirada incremental distingue cuatro grupos:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Grupo</th><th>Sin oferta</th><th>Con oferta</th><th>¿Conviene contactar?</th></tr></thead><tbody><tr><td>Persuadible</td><td>No compra</td><td>Compra</td><td>Sí: esta es la ganancia real</td></tr><tr><td>Seguro</td><td>Compra</td><td>Compra</td><td>No: la venta ocurre igual</td></tr><tr><td>Perdido</td><td>No compra</td><td>No compra</td><td>No</td></tr><tr><td>No molestar</td><td>Compra o se queda</td><td>Reacciona mal</td><td>No</td></tr></tbody></table></div><p>Medirlo requiere un grupo de control que no reciba la oferta.</p>'), ('Banca: más ventas causadas con los mismos contactos', '<p>En el ejemplo ilustrativo del video, con los mismos contactos la campaña causa <strong>210 ventas por trimestre con Thorcast frente a 120 con el modelo actual</strong>, unos <strong>US$ 101.700 al año</strong>.</p>'), ('Otras industrias', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Industria</th><th>Ejemplo del video</th></tr></thead><tbody><tr><td>Telco: siguiente mejor oferta</td><td>Gini de 0,42 a 0,56; con las mismas 187.500 ofertas, 1.350 mejoras de plan más</td></tr><tr><td>Seguros de vida y salud</td><td>Ejemplo simulado con 400 ofertas: 27 compras con la lista actual, 36 con Thorcast con datos internos y 39 con datos enriquecidos</td></tr><tr><td>Corredores de seguros</td><td>Con el mismo cupo de 240.000 contactos, el modelo actual encuentra 21.000 de los 48.000 clientes que compran un segundo seguro; Thorcast encuentra 25.000</td></tr></tbody></table></div><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/telco/04-siguiente-oferta-cover.webp" src="assets/use-cases/telco/04-siguiente-oferta.mp4" aria-label="Siguiente mejor oferta en telco" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Video del caso de uso: siguiente mejor oferta en telco. Ejemplo del video.</figcaption></figure><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance/05-venta-cruzada-cover.webp" src="assets/use-cases/insurance/05-venta-cruzada.mp4" aria-label="Venta cruzada en seguros" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Video del caso de uso: venta cruzada en seguros de vida y salud. Ejemplo simulado.</figcaption></figure><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance-brokers/02-venta-cruzada-vida-salud-cover.webp" src="assets/use-cases/insurance-brokers/02-venta-cruzada-vida-salud.mp4" aria-label="Corredores de seguros: venta cruzada de vida y salud" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Video del caso de uso: venta cruzada de vida y salud para corredores. Ejemplo del video.</figcaption></figure>'), ('A cuántos clientes contactar', '<p>Contacta a los clientes en orden de score mientras el valor esperado de un contacto más, probabilidad × margen por venta − costo de contacto, sea positivo, y dentro de la capacidad del equipo o del canal. Ver el término <a href="modelo-de-propension.html">modelo de propensión</a> para un ejemplo resuelto.</p>'), ('Cómo ayuda Thorcast.AI', '<ul><li>MJÖ construye y compara modelos de venta cruzada y de propensión, y explica las señales detrás de cada score.</li><li>Las capas de decisión de venta cruzada (Cross sell) y de propensión de compra usan tu margen por conversión, el costo por cliente contactado y la audiencia anual para mostrar el retorno en cada punto de corte y el óptimo, en 5, 10 o 20 tramos de score.</li><li>Los datos alternativos a partir de un email, un teléfono o una dirección suman señales, como en el ejemplo de seguros, donde los datos enriquecidos subieron las compras de 36 a 39.</li><li>Champion–Challenger compara el modelo nuevo con tu lista actual antes de la campaña.</li></ul>')], 'FAQ': [('¿Qué diferencia hay entre venta cruzada y upsell?', 'La venta cruzada ofrece un producto distinto; el upsell ofrece una versión mejor del que el cliente ya tiene, como un plan superior. Los mismos modelos sirven para ambos.'), ('¿Qué es un modelo de siguiente mejor oferta?', 'Un modelo, o un conjunto de modelos, que elige qué producto ofrecer a cada cliente, normalmente el de mayor valor esperado.'), ('¿Cómo mido una campaña de venta cruzada?', 'Contra un grupo de control que no recibe la oferta: la diferencia de compras es el efecto incremental.'), ('¿Necesito muchos datos?', 'Necesitas ofertas o compras pasadas y la historia del cliente. El enriquecimiento ayuda cuando la historia interna es escasa.')], 'MORE': [('modelo-de-propension.html', 'Modelo de propensión'), ('valor-de-vida-del-cliente-cltv.html', 'Valor de vida del cliente (CLTV)'), ('curva-lift-modelo-predictivo.html', 'Lift y ganancias acumuladas'), ('software-prediccion-churn.html', 'Software de predicción de churn'), ('tutorials-es.html', 'Tutoriales en video')]}

PRICING = {'FILE': 'pricing-de-seguros-costo-de-siniestros.html', 'TITLE': 'Pricing de seguros con IA: predecir el costo de siniestros por póliza (prima pura)', 'DESC': 'Cómo las aseguradoras usan machine learning para predecir el costo esperado de siniestros de cada póliza o cotización: frecuencia, severidad y prima pura, ejemplos en seguros de auto y de salud, y cómo pasar de la prima pura a la prima técnica.', 'H1': 'Pricing de seguros con IA: predecir el costo de siniestros de cada póliza', 'TAG': 'GUÍA', 'META': 'Thorcast.AI · Actualizado el 1 de diciembre de 2026 · 7 min de lectura', 'MODIFIED': '2026-12-01', 'CRUMB': 'Pricing y siniestralidad', 'ABOUT': 'Pricing de seguros, prima pura y pronóstico de siniestralidad', 'VIDEO': {'src': 'assets/use-cases/general-insurance/01-pricing-automotriz.mp4', 'poster': 'assets/use-cases/general-insurance/01-pricing-automotriz-cover.webp', 'name': 'Pricing de seguros de auto con IA: costo de siniestros por cotización', 'cap': 'Video del caso de uso: pricing de seguros de auto. Ejemplo del video, sobre una cartera de prueba.'}, 'DEF': 'Un <strong>modelo de pricing de seguros</strong> predice el costo anual esperado de siniestros de cada póliza o cotización, la <strong>prima pura</strong> o <strong>loss cost</strong>. La aseguradora luego suma gastos, comisiones y margen para llegar a la prima técnica. Mientras mejor separe la prima pura los buenos riesgos de los malos, menos subsidia un grupo al otro.', 'SECTIONS': [(None, '<p>Dos conductores con la misma tarifa no siempre tienen el mismo riesgo. Cuando la tarifa no los distingue, la aseguradora cobra de más a los buenos riesgos, que se van a la competencia, y de menos a los malos, que se quedan. El machine learning encuentra la diferencia en datos que la aseguradora ya tiene.</p>'), ('Frecuencia, severidad y prima pura', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Concepto</th><th>Qué mide</th><th>Fórmula</th></tr></thead><tbody><tr><td>Frecuencia</td><td>Cada cuánto ocurren siniestros</td><td>Número de siniestros ÷ exposición</td></tr><tr><td>Severidad</td><td>Cuánto cuesta cada siniestro</td><td>Costo de siniestros ÷ número de siniestros</td></tr><tr><td>Prima pura (loss cost)</td><td>Costo esperado de siniestros por unidad de exposición</td><td>Frecuencia × severidad = costo de siniestros ÷ exposición</td></tr></tbody></table></div><p>La <strong>exposición</strong> es el tiempo que cada póliza estuvo vigente, normalmente en años o meses. Una póliza cubierta tres meses debe pesar menos que una cubierta doce. La mayoría de las pólizas no tiene siniestros en un año, así que el objetivo es casi todo ceros con algunos valores grandes; un objetivo <strong>Tweedie</strong> modela esa forma directamente.</p>'), ('Ejemplo 1: pricing de seguros de auto', '<p>En el ejemplo del video, sobre una cartera de prueba, el error del costo esperado de siniestros por cotización baja <strong>de 4,5 % a 2 %</strong> con un modelo de Thorcast, y <strong>a 1 %</strong> con datos enriquecidos. El precio final lo decide siempre la aseguradora.</p>'), ('Ejemplo 2: pronóstico de siniestralidad en salud', '<p>El mismo enfoque pronostica los siniestros de una cartera de salud antes de la renovación. En un ejemplo simulado, el pronóstico vigente se equivoca en <strong>2,6 %</strong>; Thorcast baja el error a <strong>1,4 % con datos internos</strong> y a <strong>0,8 % con datos enriquecidos</strong>.</p><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance/02-siniestralidad-salud-cover.webp" src="assets/use-cases/insurance/02-siniestralidad-salud.mp4" aria-label="Pronóstico de siniestralidad en seguros de salud con IA" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Video del caso de uso: pronóstico de siniestralidad en seguros de salud. Ejemplo simulado.</figcaption></figure>'), ('De la prima pura a la prima técnica', '<p>La prima técnica recarga la prima pura con los gastos, las comisiones y el margen:</p><p><strong>Prima técnica = prima pura ÷ (1 − recargos totales)</strong></p><p>Ejemplo ilustrativo: con una prima pura de US$ 400 y recargos del 30 %, la prima técnica es 400 ÷ 0,70 ≈ <strong>US$ 571</strong>. Luego las decisiones comerciales, la regulación y la competencia fijan el precio final.</p>'), ('Cómo revisar un modelo de pricing', '<ul><li><strong>Real versus predicho por decil:</strong> ordena las pólizas por costo predicho y compara el costo real promedio con la predicción promedio en cada decil, ponderando por exposición. Un buen modelo deja ambas líneas una sobre otra.</li><li><strong>Separación:</strong> los deciles más baratos y los más caros deben diferir claramente en costo real; eso permite que la tarifa premie a los buenos riesgos.</li><li><strong>Sin fuga de información:</strong> deja fuera todo lo que se conoce solo después del siniestro, como reservas o datos de liquidación.</li><li><strong>Estabilidad:</strong> revisa el modelo en un período posterior, no solo en una muestra aleatoria.</li></ul>'), ('Cómo ayuda Thorcast.AI', '<ul><li>El subtipo de modelo de prima pura (loss cost) entrena un regresor LightGBM con objetivo Tweedie, con una columna de exposición para que cada póliza pese según el tiempo que estuvo vigente.</li><li>La evaluación muestra el valor real versus el predicho por decil, ponderado por exposición, que es la revisión de suficiencia de tarifa que usan los actuarios.</li><li>La capa de decisión de prima técnica convierte la prima pura predicha y tus recargos en la prima técnica, el ratio combinado, la siniestralidad de equilibrio y una tabla de tramos de tarifa.</li><li>MJÖ explica qué variables determinan cada predicción y avisa de variables sospechosas, y los datos alternativos a partir de un email, un teléfono o una dirección suman señales, como en ambos ejemplos.</li><li>El scoring puede correr en tu propia infraestructura, así los datos pueden quedarse ahí.</li></ul>')], 'FAQ': [('¿Qué diferencia hay entre prima pura y siniestralidad?', 'La prima pura es el costo esperado de siniestros por unidad de exposición, antes de recargos. La siniestralidad (loss ratio) divide los siniestros por la prima cobrada, así que mide qué tan suficiente fue el precio después de los hechos.'), ('¿Por qué modelar frecuencia y severidad por separado?', 'Los modelos separados muestran si un segmento es caro porque tiene muchos siniestros o porque cada siniestro es grande. Un solo modelo Tweedie de la prima pura es más simple y para pricing suele ser igual de preciso.'), ('¿Qué datos usa un modelo de pricing de seguros?', 'Datos de la póliza y del asegurado, del objeto asegurado (vehículo, plan de salud, propiedad), la historia de siniestros y la exposición. La ubicación y los datos alternativos suman contexto.'), ('¿El modelo fija el precio?', 'No. Predice el costo esperado. La aseguradora decide el precio, con sus recargos, su estrategia comercial y la regulación de cada mercado.')], 'MORE': [('deteccion-fraude-machine-learning.html', 'Detección de fraude con machine learning'), ('como-hacer-una-prueba-champion-challenger.html', 'Cómo hacer una prueba champion–challenger'), ('plataforma-automl.html', 'Plataforma de AutoML'), ('tutorials-es.html', 'Tutoriales en video')]}
