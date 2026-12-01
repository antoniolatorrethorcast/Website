"""Guias em português (2026-11-26): otimização do ponto de corte e análise de inferência de rejeitados.
Tradução de credit_topics_content_en.py, com as mesmas cifras ilustrativas."""

DATE = "2026-11-26"

CUTOFF = dict(
    FILE="otimizacao-ponto-de-corte-credito.html",
    TITLE="Otimização do ponto de corte no crédito: guia e calculadora",
    DESC=("Como otimizar o ponto de corte de um score de crédito passo a passo: fórmula da PD de equilíbrio, exemplo "
          "numérico, calculadora gratuita, taxa de aprovação vs taxa de maus e cortes por segmento."),
    H1="Otimização do ponto de corte no crédito: como definir o corte que maximiza o lucro",
    TAG="GUIA",
    META="Thorcast.AI · Atualizado em 27 de novembro de 2026 · 10 min de leitura",
    MODIFIED="2026-11-27",
    DEF=("<strong>Otimizar o ponto de corte</strong> é escolher o limite de score que separa os proponentes aprovados dos "
         "recusados para que o lucro esperado seja o maior possível dentro do apetite de risco da instituição. A regra central: "
         "aprovar quando a probabilidade de inadimplência calibrada está abaixo da <strong>PD de equilíbrio = margem ÷ "
         "(margem + perda)</strong>. <a href=\"#calculator\">Teste a calculadora</a>."),
    CRUMB="Otimização do ponto de corte",
    ABOUT="Otimização do ponto de corte de um score de crédito",
    SECTIONS=[
        (None,
         "<p>Um modelo de crédito ordena os proponentes por risco. O <strong>ponto de corte</strong> transforma essa ordem em "
         "decisão: aprova todos acima dele e recusa o resto. É o número do processo de crédito que mais movimenta dinheiro e, "
         "muitas vezes, o que é escolhido com menos análise. Este guia mostra como defini-lo com números, passo a passo, para "
         "equipes de risco, política de crédito e finanças de bancos, financeiras, fintechs e varejo financeiro.</p>"
         "<p>As cifras dos exemplos são <strong>ilustrativas</strong>: números redondos escolhidos para mostrar o método, não "
         "dados de nenhuma carteira.</p>"),
        ("O que o ponto de corte decide",
         "<p>Mover o corte troca um erro por outro. Subindo o corte, você aprova menos e perde menos com inadimplência, mas "
         "recusa clientes que pagariam. Baixando, ganha mais receita em troca de mais perdas. Os dois números mais olhados são:</p><ul>"
         "<li><strong>Taxa de aprovação (cut-off rate):</strong> a proporção de proponentes acima do corte. Uma taxa de 60 % "
         "significa que seis em cada dez são aprovados. Algumas equipes chamam de «cut-off rate» a proporção recusada; deixe "
         "claro qual definição você usa em cada relatório.</li>"
         "<li><strong>Taxa de maus dos aprovados:</strong> a proporção de créditos aprovados que deve ficar inadimplente na "
         "janela de desempenho (por exemplo, 90 dias de atraso em 12 meses).</li></ul>"
         "<p>Nenhum dos dois diz onde parar. O lucro diz.</p>"),
        ("Passo 1: a probabilidade de inadimplência de equilíbrio",
         "<p>Para um proponente, aprovar compensa quando o ganho esperado supera a perda esperada:</p>"
         "<p><strong>Lucro esperado = (1 − PD) × margem − PD × perda</strong></p>"
         "<p>onde <em>PD</em> é a probabilidade de inadimplência dada pelo modelo, <em>margem</em> é o que você ganha com um "
         "crédito pago (juros e tarifas, menos custo de funding e operação) e <em>perda</em> é o que você perde com um crédito "
         "inadimplente (exposição × severidade, líquida de recuperações). Igualando o lucro esperado a zero, chega-se à "
         "<strong>PD de equilíbrio</strong>:</p>"
         "<p><strong>PD de equilíbrio = margem ÷ (margem + perda)</strong></p>"
         "<p>Exemplo ilustrativo: um crédito de 1.000 deixa margem de 150 se for pago e perda de 650 se ficar inadimplente. A PD "
         "de equilíbrio é 150 ÷ 800 = 18,75 %. Cada proponente com PD abaixo de 18,75 % soma lucro esperado; cada um acima "
         "disso o reduz. O corte ótimo é o score em que a PD cruza essa linha, desde que o modelo esteja calibrado.</p>"),
        ("Passo 2: um exemplo numérico",
         "<p>Considere 10.000 proponentes divididos em cinco faixas de risco de 2.000 cada, com a mesma economia acima "
         "(cifras ilustrativas):</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Faixas aprovadas</th><th>Taxa de aprovação</th>"
         "<th>Taxa de maus dos aprovados</th><th>Lucro esperado</th></tr></thead><tbody>"
         "<tr><td>Só A (PD 2 %)</td><td>20 %</td><td>2,0 %</td><td>268.000</td></tr>"
         "<tr><td>A–B (PD até 5 %)</td><td>40 %</td><td>3,5 %</td><td>488.000</td></tr>"
         "<tr><td>A–C (PD até 10 %)</td><td>60 %</td><td>5,7 %</td><td>628.000</td></tr>"
         "<tr><td>A–D (PD até 18 %)</td><td>80 %</td><td>8,8 %</td><td><strong>640.000</strong></td></tr>"
         "<tr><td>Todas (PD até 32 %)</td><td>100 %</td><td>13,4 %</td><td>428.000</td></tr>"
         "</tbody></table></div>"
         "<p>O lucro é máximo aprovando as faixas A a D. A faixa D acrescenta muito pouco (12.000 em 2.000 créditos) porque sua "
         "PD de 18 % fica logo abaixo do equilíbrio de 18,75 %; a faixa E, com 32 %, perde 212.000. Daí saem duas lições:</p><ul>"
         "<li>As faixas próximas do equilíbrio quase não mudam o lucro, mas mudam muito o volume e o risco. É aí que entram o "
         "apetite de risco, o capital e a estratégia.</li>"
         "<li>O ótimo é frágil. Se a perda por inadimplência sobe de 650 para 700, a PD de equilíbrio cai para 17,6 % e a faixa "
         "D fica negativa: o melhor corte sobe para A–C. O corte precisa acompanhar a economia, e não o contrário.</li></ul>"),
        ("Passo 3: confira as restrições",
         "<p>O corte que maximiza o lucro é o ponto de partida, não a resposta final. Antes de defini-lo, confira:</p><ul>"
         "<li><strong>Apetite de risco:</strong> a taxa de maus ou a perda esperada máxima aprovada pelo conselho.</li>"
         "<li><strong>Capital e funding:</strong> quanto volume o balanço suporta.</li>"
         "<li><strong>Metas de volume:</strong> o crescimento pode justificar aprovar de propósito uma faixa marginal, com o custo explícito.</li>"
         "<li><strong>Regulação e tratamento justo:</strong> regras de capacidade de pagamento, crédito responsável e explicação de recusas.</li>"
         "<li><strong>Calibração:</strong> a lógica do equilíbrio só funciona se uma PD de 10 % significar de fato cerca de 10 "
         "inadimplências em 100. Verifique a calibração com dados recentes e fora do período de treino.</li></ul>"),
        ("Passo 4: análise de swap set ao trocar de modelo",
         "<p>Quando um modelo novo substitui o atual, compare as duas políticas proponente a proponente, com a mesma taxa de "
         "aprovação:</p><ul>"
         "<li><strong>Swap-ins:</strong> proponentes que o modelo novo aprova e o antigo recusava.</li>"
         "<li><strong>Swap-outs:</strong> proponentes que o modelo antigo aprovava e o novo recusa.</li></ul>"
         "<p>O modelo novo é melhor se os swap-ins forem menos arriscados que os swap-outs. O problema: só se observa o "
         "desempenho dos swap-outs, porque os swap-ins foram recusados. O desempenho deles precisa ser estimado, que é "
         "justamente o papel da <a href=\"analise-inferencia-de-rejeitados.html\">inferência de rejeitados</a>, ou medido com "
         "um teste controlado e limitado abaixo do corte antigo.</p>"),
        ("Passo 5: um corte ou vários",
         "<p>Um corte único supõe que todos os proponentes têm a mesma economia. Muitas vezes não é assim: margens, valores e "
         "recuperações mudam por produto, canal e segmento. Definir um corte por segmento, cada um com sua PD de equilíbrio, "
         "costuma somar lucro com o mesmo risco total. Mantenha poucos segmentos, para poder explicá-los e monitorá-los, e "
         "documente por que cada um existe.</p>"),
        ("Passo 6: revise com frequência fixa",
         "<p>Um corte ótimo há seis meses pode não ser hoje. Revise quando mudarem o custo de funding, os preços, a severidade "
         "das perdas, o perfil dos proponentes ou o cenário macroeconômico, e pelo menos a cada trimestre. Acompanhe a taxa de "
         "aprovação, a inadimplência precoce das safras recentes e a calibração do score: um desvio em qualquer um deles é o "
         "sinal para recalcular o corte.</p>"),
        ("Erros comuns",
         "<ul><li>Escolher o corte pela taxa de aprovação («aprovamos 60 %») sem relação com a economia.</li>"
         "<li>Usar um score sem calibração como se fosse uma probabilidade.</li>"
         "<li>Medir a política nova só nos proponentes que a antiga aprovava.</li>"
         "<li>Manter o mesmo corte depois que mudam os preços ou o custo de funding.</li>"
         "<li>Definir o corte numa planilha que ninguém consegue auditar depois.</li></ul>"),
        ("Como funciona na Thorcast",
         "<p>Na Thorcast, a passagem do score à decisão é feita com <strong>camadas de decisão</strong>. As "
         "<strong>Thorcast Decision Layers</strong> pré-configuradas incluem o ponto de corte de originação: você informa a "
         "economia da sua política, como o que ganha com um crédito pago e o que perde com um inadimplente, e vê aprovação, "
         "risco e lucro em cada corte, lado a lado. Quando a decisão não cabe numa camada padrão, por exemplo regras diferentes "
         "por segmento, você a descreve ao MJÖ em linguagem natural e o agente monta uma <strong>Customized Decision Layer</strong> "
         "para você revisar e aprovar.</p>"
         "<p>Assim o corte é recalculado com as mesmas premissas sempre que a economia muda, e premissas e resultados ficam "
         "documentados para o comitê de risco e o validador.</p>"),
    ],
    FAQ=[
        ("O que é a otimização do ponto de corte?",
         "É o processo de escolher o limite de score de crédito que maximiza o lucro esperado dentro do apetite de risco, do "
         "capital e das restrições regulatórias da instituição. Parte da probabilidade de inadimplência de equilíbrio, "
         "margem ÷ (margem + perda), e é conferido com uma tabela de lucro por faixa de score."),
        ("O que é o ponto de corte de um score de crédito?",
         "É o limite de score que separa os proponentes aprovados dos recusados. Quem fica acima do corte é aprovado, ou segue "
         "para a próxima etapa do processo; o resto é recusado."),
        ("O que é cut-off rate?",
         "Normalmente, a taxa de aprovação num ponto de corte: a proporção de proponentes acima dele. Algumas equipes usam o "
         "termo para a proporção recusada, então convém colocar sempre a definição ao lado do número."),
        ("Como se calcula o ponto de corte ótimo?",
         "Calcule a PD de equilíbrio, margem ÷ (margem + perda), e aprove os proponentes cuja PD calibrada esteja abaixo dela. "
         "Depois ajuste por apetite de risco, capital, metas de volume e regulação, e confira o resultado com uma tabela de "
         "lucro por faixa de score."),
        ("Com que frequência revisar o ponto de corte?",
         "Sempre que a economia mudar (preços, custo de funding, severidade) ou o perfil dos proponentes mudar, e pelo menos a "
         "cada trimestre. Taxa de aprovação, inadimplência precoce e calibração indicam quando recalculá-lo."),
        ("Qual a relação entre o ponto de corte e a inferência de rejeitados?",
         "Baixar o corte significa aprovar proponentes que a política anterior recusava e cujo desempenho nunca foi observado. "
         "A inferência de rejeitados estima como eles teriam se comportado, para que o novo corte não seja definido sobre uma amostra enviesada."),
    ],
    MORE=[
        ("software-de-decisao-de-credito.html", "Software de decisão de crédito: como escolher"),
        ("modelo-de-cobranca-propensao-a-pagar.html", "Modelo de cobrança: propensão a pagar e quem contatar primeiro"),
        ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados: guia passo a passo"),
        ("como-escolher-software-de-credit-scoring.html", "Como escolher software de credit scoring"),
        ("credit-scoring-com-ia.html", "Credit scoring com IA e dados alternativos"),
        ("blog-12.html", "Reject inference in credit scoring (em inglês)"),
        ("tutorials-pt.html", "Tutoriais em vídeo"),
    ],
)

REJECT = dict(
    FILE="analise-inferencia-de-rejeitados.html",
    TITLE="Inferência de rejeitados no credit scoring: guia — Thorcast.AI",
    DESC=("Como fazer uma análise de inferência de rejeitados (reject inference) no credit scoring: dados necessários, "
          "exemplo de parcelling com números, escolha do método, validação e o que documentar."),
    H1="Análise de inferência de rejeitados: guia passo a passo com um exemplo",
    TAG="GUIA",
    META="Thorcast.AI · Atualizado em 26 de novembro de 2026 · 9 min de leitura",
    CRUMB="Análise de inferência de rejeitados",
    ABOUT="Inferência de rejeitados no credit scoring",
    SECTIONS=[
        (None,
         "<p>Um score de originação aprende com os créditos que você concedeu, mas é aplicado a todos que pedem crédito. A "
         "<strong>inferência de rejeitados</strong> (reject inference) estima como os proponentes recusados teriam se "
         "comportado, para que o modelo novo não aprenda só com quem a política anterior deixou passar. Este guia é a parte "
         "prática: como fazer a análise, passo a passo, com um exemplo. Os métodos e armadilhas estão no nosso artigo "
         "<a href=\"blog-12.html\">Reject inference in credit scoring</a> (em inglês).</p>"
         "<p>As cifras do exemplo são <strong>ilustrativas</strong>, escolhidas para mostrar o método.</p>"),
        ("Passo 1: monte a amostra de todos os proponentes",
         "<p>Você precisa de todas as propostas do período, não só dos créditos:</p><ul>"
         "<li>Um identificador e a data da proposta.</li>"
         "<li>A <strong>decisão</strong>: aprovada ou recusada. Separe quem foi aprovado mas não contratou: não é bom nem mau.</li>"
         "<li>O <strong>desempenho</strong> dos aprovados, com definição e janela fixas (por exemplo, 90 dias de atraso em 12 meses).</li>"
         "<li>As mesmas variáveis para aprovados e recusados, capturadas no momento da proposta.</li></ul>"
         "<p>Se os recusados não têm as variáveis, ou foram filtrados do data warehouse, a inferência não é possível. Corrigir "
         "essa falta de dados é a primeira entrega.</p>"),
        ("Passo 2: construa o score preliminar",
         "<p>Treine um modelo só com os aprovados (o modelo de «bons e maus conhecidos») ou use um score existente em que você "
         "confie. A função dele é ordenar os recusados por risco. Confirme que ele ordena bem numa amostra de aprovados fora do "
         "período de treino antes de inferir qualquer coisa.</p>"),
        ("Passo 3: infira o desempenho (exemplo de parcelling)",
         "<p>Aplique o score a todos, aprovados e recusados, e agrupe-os em faixas de risco. Em cada faixa, pegue a taxa de maus "
         "observada dos aprovados e atribua aos recusados uma taxa maior, porque dentro da mesma faixa eles costumam ser mais "
         "arriscados. Aqui o fator de ajuste é 1,5:</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Faixa</th><th>Aprovados</th>"
         "<th>Taxa de maus observada</th><th>Recusados</th><th>Taxa de maus inferida (×1,5)</th><th>Maus inferidos</th></tr></thead><tbody>"
         "<tr><td>1 (menor risco)</td><td>4.000</td><td>2 %</td><td>200</td><td>3 %</td><td>6</td></tr>"
         "<tr><td>2</td><td>3.000</td><td>4 %</td><td>400</td><td>6 %</td><td>24</td></tr>"
         "<tr><td>3</td><td>2.000</td><td>7 %</td><td>800</td><td>10,5 %</td><td>84</td></tr>"
         "<tr><td>4</td><td>800</td><td>12 %</td><td>1.200</td><td>18 %</td><td>216</td></tr>"
         "<tr><td>5 (maior risco)</td><td>200</td><td>20 %</td><td>1.400</td><td>30 %</td><td>420</td></tr>"
         "<tr><td>Total</td><td>10.000</td><td>4,8 %</td><td>4.000</td><td>18,8 %</td><td>750</td></tr>"
         "</tbody></table></div>"
         "<p>No <em>parcelling</em>, 750 dos 4.000 recusados são marcados como maus, ao acaso dentro de cada faixa e nessas "
         "proporções, e o resto como bons. No <em>fuzzy augmentation</em>, cada recusado entra duas vezes, uma como bom e outra "
         "como mau, ponderado pelas probabilidades inferidas. Nos dois casos a amostra de treino passa de 10.000 para 14.000 "
         "registros e a taxa de maus sobe de 4,8 % para 8,8 %, mais perto da população que o modelo vai avaliar.</p>"),
        ("Passo 4: escolha o método",
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Situação</th><th>Opção razoável</th></tr></thead><tbody>"
         "<tr><td>Poucas recusas, ou a política anterior foi quase aleatória na região que importa</td><td>Treinar só com aprovados e documentar o porquê</td></tr>"
         "<tr><td>Um score preliminar confiável e proponentes suficientes por faixa</td><td>Parcelling</td></tr>"
         "<tr><td>Você prefere carregar a incerteza em vez de forçar rótulos</td><td>Fuzzy augmentation</td></tr>"
         "<tr><td>Há dados de bureau de recusados que conseguiram crédito em outra instituição</td><td>Usar primeiro esse desempenho real e inferir só o resto</td></tr>"
         "<tr><td>É possível um teste controlado e limitado abaixo do corte</td><td>Fazê-lo: o desempenho observado vale mais que qualquer inferência</td></tr>"
         "</tbody></table></div>"),
        ("Passo 5: defina os parâmetros com cuidado",
         "<ul><li><strong>Faixas:</strong> faixas por quantis mantêm tamanhos parecidos; faixas de largura igual seguem a escala "
         "do score. Defina um mínimo de registros por faixa.</li>"
         "<li><strong>Fator de ajuste:</strong> justifique-o com o que o negócio sabe dos recusados, ou com dados de bureau. "
         "Teste um intervalo, não um único valor.</li>"
         "<li><strong>Peso da população recusada:</strong> controla quanto a inferência move o modelo final.</li>"
         "<li><strong>Calibração e limites:</strong> calibre as probabilidades preliminares (Platt ou regressão isotônica) e "
         "limite os valores extremos para que não dominem.</li></ul>"),
        ("Passo 6: valide o resultado",
         "<p>A inferência não pode ser validada com os próprios registros inferidos. Estes são os testes que um analista ou "
         "validador deveria ver:</p><ul>"
         "<li><strong>Medir só com desempenho real.</strong> Registros inferidos vão para o treino, nunca para a amostra de teste "
         "nem para um fold de teste da validação cruzada.</li>"
         "<li><strong>Comparar com o modelo só de aprovados</strong> na mesma amostra de teste fora do período: o desempenho não "
         "deve cair e a ordenação dos aprovados deve se manter estável.</li>"
         "<li><strong>Conferir a taxa de maus inferida:</strong> maior que a dos aprovados em cada faixa, crescente com o risco e "
         "coerente com a evidência de bureau disponível.</li>"
         "<li><strong>Sensibilidade:</strong> repetir com outros fatores e pesos. Se o modelo final muda muito, a inferência "
         "está definindo o resultado e precisa de uma justificativa mais sólida.</li>"
         "<li><strong>Revisão do swap set:</strong> ver quem o modelo novo aprovaria que o antigo recusava, com a mesma taxa de "
         "aprovação. É ali que a inferência importa, e onde se toma a "
         "<a href=\"otimizacao-ponto-de-corte-credito.html\">decisão do ponto de corte</a>.</li></ul>"),
        ("Passo 7: documente a decisão",
         "<p>A validação do modelo vai perguntar por que ele aprova perfis que a política anterior recusava. Registre a "
         "população recusada usada, o score preliminar, o método e seus parâmetros, a taxa de maus inferida por faixa, a "
         "comparação com o modelo só de aprovados e as razões da escolha final, inclusive a de não usar inferência.</p>"),
        ("Como funciona na Thorcast",
         "<p>Na Thorcast, a inferência de rejeitados é uma etapa opcional entre a preparação de dados e a modelagem. Ela aparece "
         "quando o alvo é binário e uma população recusada foi declarada, com uma coluna de status de aprovação. Suporta "
         "parcelling e fuzzy augmentation, com o score preliminar gerado automaticamente ou tirado de um score existente, e "
         "ajustes de faixas, método de faixas, mínimo de registros por faixa, peso da população recusada, limites de "
         "probabilidade e calibração.</p>"
         "<p>Antes de mudar qualquer coisa, uma prévia compara o dataset só de aprovados com o aumentado: registros, maus "
         "observados, maus inferidos, taxas de maus e um resumo por faixa, com avisos. Você decide se usa. As linhas inferidas "
         "servem só para treino, então todas as métricas são calculadas com desempenho real.</p>"),
    ],
    FAQ=[
        ("O que é a análise de inferência de rejeitados?",
         "É o processo de estimar como os proponentes de crédito recusados teriam se comportado e somá-los aos dados de treino, "
         "para corrigir o viés de uma amostra formada só por créditos aprovados."),
        ("Qual método de inferência de rejeitados é melhor?",
         "Nenhum vence sempre. Parcelling e fuzzy augmentation são os mais usados porque podem ser explicados. O desempenho "
         "real, de bureau ou de um teste controlado, supera qualquer inferência quando é possível obtê-lo."),
        ("A inferência de rejeitados sempre melhora o modelo?",
         "Não. Ela substitui desempenhos que faltam por premissas, e a evidência acadêmica sobre os ganhos é mista. Use-a como "
         "uma decisão documentada e testada, comparando com o modelo só de aprovados sobre desempenho real."),
        ("O que significa «recusado pelo score»?",
         "Significa que a proposta foi recusada porque o score de crédito ficou abaixo do ponto de corte da instituição. O score "
         "estima o risco de não pagar a partir dos dados do proponente; cada instituição define seu próprio corte, por isso a "
         "mesma pessoa pode ser recusada numa e aprovada em outra."),
        ("Registros inferidos podem ser usados para medir o modelo?",
         "Não. Eles vão só para o treino. Medir um modelo com desempenhos inferidos é avaliá-lo com as próprias premissas."),
    ],
    MORE=[
        ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte no crédito"),
        ("como-escolher-software-de-credit-scoring.html", "Como escolher software de credit scoring"),
        ("credit-scoring-com-ia.html", "Credit scoring com IA e dados alternativos"),
        ("blog-12.html", "Reject inference in credit scoring (em inglês)"),
        ("tutorials-pt.html", "Tutoriais em vídeo"),
    ],
)

COLLECT = dict(
    FILE="modelo-de-cobranca-propensao-a-pagar.html",
    TITLE="Modelo de cobrança: propensão a pagar e quem contatar primeiro",
    DESC=("Como construir um modelo de cobrança: propensão a pagar, sucesso de contato e acordos de pagamento, um exemplo com "
          "capacidade e custos, roll rates por faixa de atraso e como medir o resultado."),
    H1="Modelo de cobrança: propensão a pagar e quem contatar primeiro",
    TAG="GUIA",
    META="Thorcast.AI · Atualizado em 30 de novembro de 2026 · 9 min de leitura",
    MODIFIED="2026-11-30",
    CRUMB="Modelo de cobrança",
    ABOUT="Modelos de cobrança e recuperação",
    VIDEO=dict(src="assets/use-cases/banking/02-cobranza-recuperacion.pt.mp4", poster="assets/use-cases/banking/02-cobranza-recuperacion-cover.pt.jpg",
               name="Modelo de cobrança com IA: recuperar mais com a mesma equipe",
               cap="Vídeo do caso de uso: quem contatar com a mesma equipe de cobrança. Exemplo ilustrativo."),
    DEF=("Um <strong>modelo de cobrança</strong> prevê quais contas em atraso vão pagar, e se um contato ou uma oferta muda o "
         "resultado, para que a equipe use suas ligações, mensagens e acordos de pagamento onde recuperam mais valor líquido. "
         "A regra central: acionar uma conta quando <strong>recuperação adicional × valor &gt; custo da ação</strong>."),
    SECTIONS=[
        (None,
         "<p>Toda equipe de cobrança trabalha com uma capacidade fixa: um número de operadores, de ligações por dia e de acordos "
         "de pagamento que pode oferecer. Um modelo de cobrança decide como usar essa capacidade. Bem feito, recupera mais com a "
         "mesma equipe; mal feito, gasta ligações com clientes que pagariam de qualquer forma e deixa sem contato os que precisavam "
         "de um empurrão.</p>"
         "<p>Este guia é para equipes de cobrança, risco e operações de bancos, financeiras, fintechs, telcos e empresas de "
         "serviços. Os números dos exemplos são <strong>ilustrativos</strong>: valores redondos para mostrar o método.</p>"),
        ("Três perguntas, três modelos",
         "<ul><li><strong>Propensão a pagar:</strong> esta conta vai pagar, ou se regularizar, dentro da janela definida?</li>"
         "<li><strong>Sucesso de contato:</strong> vamos falar com a pessoa certa por este canal e neste horário?</li>"
         "<li><strong>Aceitação de acordos:</strong> se oferecermos um acordo de pagamento, o cliente aceita e cumpre?</li></ul>"
         "<p>Cada um responde a uma decisão operacional diferente: quem priorizar, como chegar e o que oferecer. A maioria das "
         "equipes começa com propensão a pagar e soma os outros dois à medida que a estratégia amadurece.</p>"),
        ("Passo 1: segmente por faixa de atraso",
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Faixa</th><th>Objetivo habitual</th><th>Alavanca principal</th></tr></thead><tbody>"
         "<tr><td>Inicial (1 a 30 dias de atraso)</td><td>Regularizar antes de a conta passar para a faixa seguinte</td><td>Lembretes, canais digitais, uma ligação no momento certo</td></tr>"
         "<tr><td>Intermediária (31 a 90 dias)</td><td>Recuperar e manter o cliente</td><td>Acordos de pagamento e ligações de operadores</td></tr>"
         "<tr><td>Tardia (mais de 90 dias, baixa)</td><td>Maximizar a recuperação líquida de custos</td><td>Acordos, empresas externas, ação judicial</td></tr>"
         "</tbody></table></div>"
         "<p>O <strong>roll rate</strong> (a proporção de contas que passam para uma faixa pior a cada mês) é a medida básica de "
         "saúde de cada faixa. Um modelo por faixa costuma funcionar melhor que um só para toda a carteira, porque o "
         "comportamento e as alavancas são diferentes.</p>"),
        ("Passo 2: defina o alvo e reúna os dados",
         "<p>Fixe um resultado por modelo e uma janela, por exemplo «paga pelo menos o mínimo em 30 dias» ou «volta a estar em dia "
         "em 60 dias». Depois monte os dados como estavam no momento da decisão:</p><ul>"
         "<li>Histórico de pagamentos, dias de atraso, saldo, histórico de faixas e promessas de pagamento anteriores.</li>"
         "<li>Histórico de contatos: tentativas, canais, horários e resultados.</li>"
         "<li>Dados do cliente e do produto: tempo de relacionamento, produtos, indicadores de renda ou de uso.</li>"
         "<li>Dados externos onde for permitido, como atualizações do bureau ou a validade dos dados de contato.</li></ul>"
         "<p>Deixe de fora tudo o que foi registrado depois da data da decisão: infla o modelo no teste e falha em produção.</p>"),
        ("Passo 3: ordene pelo valor adicional, não por quem paga",
         "<p>Ordenar só pela propensão a pagar manda os operadores para os clientes com mais probabilidade de pagar, e muitos "
         "pagariam sem ligação. O que importa é a recuperação <strong>adicional</strong> que a ação causa. Exemplo ilustrativo com "
         "5.000 contatos por mês, um valor recuperado de 600 por caso de sucesso e um custo de 15 por contato (75.000 no total):</p>"
         "<div class=\"cmp-wrap\"><table class=\"cmp-table\"><thead><tr><th>Para quem vão os 5.000 contatos</th><th>Contas adicionais recuperadas</th>"
         "<th>Valor adicional</th><th>Líquido do custo de contato</th></tr></thead><tbody>"
         "<tr><td>Seleção aleatória</td><td>125</td><td>75.000</td><td>0</td></tr>"
         "<tr><td>Primeiro a maior propensão a pagar</td><td>180</td><td>108.000</td><td>33.000</td></tr>"
         "<tr><td>Primeiro o maior valor adicional esperado</td><td>320</td><td><strong>192.000</strong></td><td><strong>117.000</strong></td></tr>"
         "</tbody></table></div>"
         "<p>Mesma equipe, mesmo custo, mais que o triplo de resultado líquido. A regra de equilíbrio é simples: uma conta vale um "
         "contato quando a probabilidade adicional de pagamento vezes o valor supera o custo; aqui, 15 ÷ 600 = 2,5 pontos "
         "percentuais de probabilidade adicional.</p>"),
        ("Passo 4: acordos de pagamento",
         "<p>Um acordo troca parte do saldo ou mais prazo por uma maior probabilidade de recuperação e um cliente que se mantém. "
         "O modelo deve prever tanto a aceitação quanto o cumprimento: um acordo aceito que quebra no segundo mês vale pouco. "
         "Ofereça onde a recuperação esperada mais o valor de manter o cliente supera o que você cede, e meça os acordos "
         "cumpridos, não só os aceitos.</p>"),
        ("Passo 5: meça com um grupo de controle",
         "<p>Mantenha um grupo de controle pequeno e aleatório com a estratégia atual, ou use o modelo novo como desafiante em "
         "parte da carteira. Compare recuperação, taxa de regularização, roll rates e custo por conta recuperada entre os dois "
         "grupos. Sem controle, um bom mês parece um bom modelo.</p>"),
        ("Erros comuns",
         "<ul><li>Ligar para os clientes com mais probabilidade de pagar, que pagariam de qualquer forma.</li>"
         "<li>Um só modelo para todas as faixas de atraso.</li>"
         "<li>Ignorar a capacidade: um modelo que ordena bem mas recomenda mais contatos do que a equipe consegue fazer.</li>"
         "<li>Contar acordos aceitos em vez de acordos cumpridos.</li>"
         "<li>Usar dados registrados depois da data da decisão.</li>"
         "<li>Não ter grupo de controle, de modo que o impacto não pode ser demonstrado para finanças nem para o regulador.</li></ul>"),
        ("Como funciona na Thorcast",
         "<p>Na Thorcast, os modelos de cobrança ficam na família <strong>Cobrança e Recuperação</strong>. A NORA prepara os dados "
         "a partir de instruções em linguagem natural e o MJÖ treina e compara os modelos. Três camadas de decisão transformam o "
         "score em uma estratégia: <strong>Propensão a pagar</strong>, <strong>Sucesso de contato</strong> e <strong>Aceitação de "
         "acordos</strong>. Você informa o valor esperado de um caso de sucesso, o custo variável por conta acionada e o número de "
         "contas por ano, e vê o resultado líquido em cada ponto de corte.</p>"
         "<p>Com Champion–Challenger, o modelo novo é comparado com o atual no mesmo ponto de corte, com a economia de cada um, "
         "antes de chegar à produção. Os dados sensíveis podem ficar na sua própria infraestrutura.</p>"),
    ],
    FAQ=[
        ("O que é um modelo de cobrança?",
         "Um modelo que prevê quais contas em atraso vão pagar, e se contatá-las ou oferecer um acordo muda o resultado, para que "
         "a equipe de cobrança decida quem contatar, como e com qual oferta dentro da sua capacidade."),
        ("O que é propensão a pagar?",
         "A probabilidade de uma conta em atraso pagar, ou voltar a estar em dia, dentro de uma janela definida. Serve para ordenar "
         "as contas, mas as melhores estratégias também estimam quanto um contato muda essa probabilidade."),
        ("Como priorizar as ligações de cobrança?",
         "Ordenando as contas pelo valor adicional esperado de contatá-las, líquido do custo da ligação, e avançando na lista até "
         "esgotar a capacidade. Uma conta vale uma ligação quando probabilidade adicional de pagamento × valor > custo."),
        ("O que é roll rate na cobrança?",
         "A proporção de contas que passam de uma faixa de atraso para uma pior em um mês, por exemplo de 1–30 para 31–60 dias. "
         "É a medida básica de como funciona cada etapa do processo de cobrança."),
        ("Como medir um modelo de cobrança?",
         "Com um grupo de controle aleatório ou um teste champion–challenger em parte da carteira, comparando recuperação, taxa de "
         "regularização, roll rates e custo por conta recuperada entre a estratégia nova e a atual."),
    ],
    MORE=[
        ("o-que-e-inadimplencia.html", "O que é inadimplência: taxa de inadimplência e calculadora"),
        ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte no crédito"),
        ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados: guia passo a passo"),
        ("como-prever-churn-bancos-seguros-telecom.html", "Como prever o churn de clientes"),
        ("credit-scoring-com-ia.html", "Credit scoring com IA"),
        ("tutorials-pt.html", "Tutoriais em vídeo"),
    ],
)

CHURNWHAT = dict(
    FILE="o-que-e-churn.html",
    TITLE="O que é churn: fórmula da taxa de churn, calculadora e como prever",
    DESC=("O que significa churn, como calcular a taxa de churn (com calculadora gratuita), churn mensal vs anual, churn de "
          "clientes vs de receita, e como bancos, seguradoras e telcos preveem e reduzem o churn."),
    H1="O que é churn: taxa de churn, fórmula e como prever",
    TAG="GUIA",
    META="Thorcast.AI · Atualizado em 30 de novembro de 2026 · 7 min de leitura",
    MODIFIED="2026-11-30",
    CRUMB="O que é churn",
    ABOUT="Churn de clientes e taxa de churn",
    CALC="churn",
    DEF=("<strong>Churn</strong> é a proporção de clientes que deixa de fazer negócios com você em um período: cancela uma apólice, "
         "encerra uma conta, troca de operadora ou simplesmente para de comprar. A fórmula básica é <strong>taxa de churn = "
         "clientes perdidos no período ÷ clientes no início do período</strong>. <a href=\"#calculator\">Teste a calculadora</a>."),
    SECTIONS=[
        (None,
         "<p>Toda empresa perde clientes. O churn mede em que velocidade. É um dos números que mais diretamente move a receita e o "
         "lucro, porque manter um cliente costuma custar menos do que conquistar um novo, e cada cliente que sai leva junto a sua "
         "receita futura.</p>"),
        ("Como calcular a taxa de churn",
         "<p><strong>Taxa de churn = clientes perdidos durante o período ÷ clientes no início do período.</strong></p>"
         "<p>Exemplo: você começa o mês com 1.000 clientes e 50 saem. A taxa de churn mensal é 50 ÷ 1.000 = 5%. Não some ao "
         "denominador os clientes que entraram durante o mês: eles não estavam lá para serem perdidos.</p>"
         "<ul><li><strong>Taxa de retenção</strong> = 1 − taxa de churn. Aqui, 95%.</li>"
         "<li><strong>Churn anual a partir do mensal</strong> = 1 − (1 − churn mensal)<sup>12</sup>. Um churn de 5% ao mês dá "
         "cerca de 46% ao ano, não 60%: não basta multiplicar por doze.</li>"
         "<li><strong>Tempo médio de vida do cliente</strong> ≈ 1 ÷ taxa de churn. Com 5% ao mês, cerca de 20 meses.</li></ul>"),
        ("Tipos de churn",
         "<ul><li><strong>Churn voluntário:</strong> o cliente decide sair, por preço, atendimento ou uma oferta melhor.</li>"
         "<li><strong>Churn involuntário:</strong> a relação termina sem uma decisão, por exemplo um pagamento recusado ou uma "
         "apólice que caduca.</li>"
         "<li><strong>Churn de clientes vs churn de receita:</strong> perder dez clientes pequenos não é o mesmo que perder um "
         "grande. O churn de receita mede a proporção de receita recorrente perdida.</li>"
         "<li><strong>Churn silencioso:</strong> em bancos e varejo o cliente muitas vezes não encerra nada; só para de usar o "
         "cartão ou a conta. Defina o churn como inatividade em uma janela fixa, por exemplo sem transações em 90 dias.</li></ul>"),
        ("Por que o churn importa",
         "<p>O churn define quanto tempo um cliente fica e, portanto, o seu <strong>valor de vida (CLTV)</strong>. Reduzir o churn "
         "mensal de 5% para 4% aumenta o tempo médio de vida de cerca de 20 para 25 meses: um quarto a mais de receita dos mesmos "
         "clientes, sem custo adicional de aquisição. Por isso as seguradoras acompanham a caducidade de apólices, os bancos a "
         "evasão de contas e cartões, e as telcos a portabilidade com tanta atenção.</p>"),
        ("Como prever o churn",
         "<p>A taxa de churn diz quantos saem; um modelo de churn diz <strong>quem</strong> está prestes a sair, com tempo para agir. "
         "Ele aprende com clientes que saíram e que ficaram, usando sinais como queda de uso, reclamações, atrasos de pagamento, "
         "fim de contrato e mudanças de preço, e atribui a cada cliente uma probabilidade de sair.</p>"
         "<p>O método passo a passo, com dados, métricas e como direcionar as ofertas de retenção, está no nosso guia "
         "<a href=\"como-prever-churn-bancos-seguros-telecom.html\">como prever o churn de clientes em bancos, seguros e telecom</a>.</p>"),
        ("Como reduzir o churn sem desperdiçar ofertas",
         "<p>Ligar para todos os clientes em risco é caro, e alguns ficariam de qualquer forma. Direcione a retenção aos clientes "
         "onde uma oferta tem mais chance de mudar o resultado e onde o valor deles supera o custo da oferta. Meça o resultado "
         "contra um grupo de controle que não recebe oferta.</p>"),
        ("Como funciona na Thorcast",
         "<p>Na Thorcast, a NORA prepara os dados de clientes a partir de instruções em linguagem natural e o MJÖ treina e compara "
         "modelos de churn. A camada de decisão <strong>Churn e evasão</strong> transforma o score em um plano de retenção: você "
         "informa o custo da oferta, o custo de contato, a taxa de sucesso esperada e um retorno mínimo, e vê quantos clientes "
         "contatar e o resultado líquido em cada ponto de corte. Os dados sensíveis podem ficar na sua própria infraestrutura.</p>"),
    ],
    FAQ=[
        ("O que significa churn?",
         "Churn é quando um cliente deixa de fazer negócios com uma empresa: cancela uma assinatura ou apólice, encerra uma conta, "
         "troca de fornecedor ou para de comprar. A taxa de churn é a proporção de clientes perdidos em um período."),
        ("Qual é a fórmula da taxa de churn?",
         "Taxa de churn = clientes perdidos durante o período ÷ clientes no início do período. Com 1.000 clientes no início do mês "
         "e 50 perdidos, a taxa de churn mensal é 5%."),
        ("Como converter o churn mensal em anual?",
         "Churn anual = 1 − (1 − churn mensal)^12. Um churn mensal de 5% equivale a cerca de 46% ao ano, não 60%, porque cada mês "
         "se aplica sobre os clientes que restam."),
        ("Qual a diferença entre taxa de churn e taxa de retenção?",
         "Elas somam 100%. Se a taxa de churn é 5% em um período, a taxa de retenção é 95%."),
        ("Como prever quais clientes vão sair?",
         "Com um modelo de previsão de churn treinado com clientes que saíram e que ficaram. Ele atribui a cada cliente atual uma "
         "probabilidade de sair, para que a retenção chegue aos que estão em risco enquanto ainda há tempo."),
    ],
    MORE=[
        ("software-de-previsao-de-churn.html", "Software de previsão de churn: como escolher"),
        ("como-prever-churn-bancos-seguros-telecom.html", "Como prever o churn de clientes em bancos, seguros e telecom"),
        ("modelo-de-churn-clientes.html", "Modelo de churn de clientes"),
        ("modelo-de-cobranca-propensao-a-pagar.html", "Modelo de cobrança: propensão a pagar"),
        ("tutorials-pt.html", "Tutoriais em vídeo"),
    ],
)

DELINQ = dict(
    FILE="o-que-e-inadimplencia.html",
    TITLE="O que é inadimplência: fórmula da taxa de inadimplência, calculadora e como prever",
    DESC=("O que é inadimplência para quem concede crédito, como calcular a taxa de inadimplência e a carteira vencida (com "
          "calculadora gratuita), faixas de dias de atraso, roll rates e como prever e reduzir com IA."),
    H1="O que é inadimplência: taxa de inadimplência, fórmula e como prever",
    TAG="GUIA",
    META="Thorcast.AI · Atualizado em 30 de novembro de 2026 · 7 min de leitura",
    MODIFIED="2026-11-30",
    CRUMB="O que é inadimplência",
    ABOUT="Inadimplência de carteira e taxa de inadimplência",
    CALC="delinq",
    DEF=("<strong>Inadimplência</strong> é o atraso no pagamento de um crédito depois da data de vencimento. Para quem concede "
         "crédito, a <strong>taxa de inadimplência</strong> é a proporção da carteira que está em atraso: <strong>taxa de "
         "inadimplência = saldo em atraso ÷ saldo total da carteira</strong>, medida normalmente a 30 e a 90 dias de atraso. "
         "<a href=\"#calculator\">Teste a calculadora</a>."),
    SECTIONS=[
        (None,
         "<p>Toda instituição que concede crédito convive com pagamentos atrasados. A inadimplência mede quanto da carteira está "
         "atrasado e há quanto tempo. É o primeiro sinal visível das perdas de crédito: um empréstimo com 90 dias de atraso hoje "
         "é, muito provavelmente, a baixa para prejuízo de amanhã. Este guia olha a inadimplência do lado de quem empresta: como "
         "medir, interpretar e prever.</p>"),
        ("Como calcular a taxa de inadimplência",
         "<p><strong>Taxa de inadimplência = saldo dos créditos em atraso ÷ saldo total da carteira.</strong></p>"
         "<p>Exemplo: uma carteira de 10.000.000 tem 600.000 em créditos com 30 dias ou mais de atraso. A inadimplência acima de "
         "30 dias é 600.000 ÷ 10.000.000 = 6%. Se 350.000 disso tem 90 dias ou mais de atraso, a inadimplência acima de 90 dias "
         "é 3,5%.</p>"
         "<ul><li><strong>Por saldo ou por número de contratos:</strong> o saldo mostra o dinheiro em risco; o número mostra "
         "quantos clientes estão com problemas. Reporte os dois.</li>"
         "<li><strong>Atraso acima de 30 dias:</strong> um sinal precoce. Muitos desses créditos voltam a ficar em dia.</li>"
         "<li><strong>Atraso acima de 90 dias (carteira vencida, NPL):</strong> o indicador mais usado no mercado. Poucos desses "
         "créditos voltam ao normal, por isso eles movem as provisões e as perdas.</li>"
         "<li><strong>Perda esperada do atraso acima de 90 dias</strong> ≈ saldo com 90 dias ou mais × (1 − taxa de recuperação "
         "esperada).</li></ul>"),
        ("Faixas de dias de atraso e roll rates",
         "<p>Os créditos em atraso são agrupados por <strong>dias de atraso</strong>: em dia, 1–29, 30–59, 60–89 e 90 ou mais. O "
         "<strong>roll rate</strong> é a proporção de créditos que passa de uma faixa para a seguinte em um mês, por exemplo de "
         "30–59 para 60–89. A <strong>taxa de cura</strong> é a proporção que paga e volta a ficar em dia.</p>"
         "<p>Os roll rates mostram onde agir: se a maioria dos créditos que chegam a 60 dias termina acima de 90, a cobrança "
         "precisa começar antes.</p>"),
        ("Inadimplência vs default",
         "<ul><li><strong>Inadimplência</strong> começa no dia seguinte a um pagamento não feito. Pode ser passageira.</li>"
         "<li><strong>Default</strong> é a definição que a instituição usa para considerar um crédito ruim, muitas vezes 90 dias "
         "de atraso. É o que os modelos de credit scoring preveem.</li>"
         "<li><strong>Baixa para prejuízo</strong> é o passo contábil de reconhecer o crédito como perda.</li></ul>"),
        ("Leia a inadimplência por safra, não só no total",
         "<p>Uma taxa total mistura créditos antigos e novos. Quando a carteira cresce rápido, os créditos novos, que ainda não "
         "tiveram tempo de atrasar, fazem a taxa parecer melhor do que é. A <strong>análise de safras (vintage)</strong> agrupa os "
         "créditos por mês de concessão e compara o atraso na mesma idade, assim você vê se as aprovações recentes são melhores "
         "ou piores.</p>"),
        ("Como prever a inadimplência",
         "<p>Há dois momentos para prever:</p>"
         "<ul><li><strong>Na concessão:</strong> um modelo de credit scoring estima a probabilidade de default de cada proponente, "
         "e o <a href=\"otimizacao-ponto-de-corte-credito.html\">ponto de corte</a> decide quanto risco aceitar. A "
         "<a href=\"analise-inferencia-de-rejeitados.html\">inferência de rejeitados</a> corrige o viés de treinar só com "
         "créditos aprovados.</li>"
         "<li><strong>Durante a vida do crédito:</strong> um modelo de comportamento usa o histórico de pagamentos, o uso do "
         "limite e outros sinais para apontar os clientes com mais chance de atrasar nos próximos meses, antes do primeiro "
         "pagamento perdido.</li></ul>"),
        ("Como reduzir a inadimplência",
         "<p>Aprove com um modelo calibrado e um ponto de corte explícito, contate cedo os clientes com mais chance de passar para "
         "a faixa seguinte e ordene a cobrança por <a href=\"modelo-de-cobranca-propensao-a-pagar.html\">propensão a pagar</a>, "
         "para que cada contato vá onde muda o resultado. Meça sempre contra um grupo de controle.</p>"),
        ("Como funciona na Thorcast",
         "<p>Na Thorcast, a NORA prepara os dados da carteira a partir de instruções em linguagem natural e o MJÖ treina e compara "
         "modelos de credit scoring, de comportamento e de cobrança. As camadas de decisão transformam os scores em um ponto de "
         "corte ou em um plano de contato, e os dados alternativos podem melhorar a previsão para clientes com pouco histórico de "
         "crédito. Os dados sensíveis podem ficar na sua própria infraestrutura.</p>"),
    ],
    FAQ=[
        ("O que é inadimplência?",
         "É o atraso no pagamento de um crédito depois da data de vencimento. Dura até que o valor em atraso seja pago. A taxa de "
         "inadimplência é a proporção da carteira que está em atraso."),
        ("Qual é a fórmula da taxa de inadimplência?",
         "Taxa de inadimplência = saldo dos créditos em atraso ÷ saldo total da carteira. Com uma carteira de 10.000.000 e 600.000 "
         "com 30 dias ou mais de atraso, a inadimplência acima de 30 dias é 6%."),
        ("Qual a diferença entre inadimplência acima de 30 e acima de 90 dias?",
         "Acima de 30 dias conta os créditos com pelo menos 30 dias de atraso e é um sinal precoce; muitos voltam a ficar em dia. "
         "Acima de 90 dias conta os créditos com pelo menos 90 dias de atraso, normalmente tratados como carteira vencida, e fica "
         "mais perto da perda final."),
        ("Qual a diferença entre inadimplência e default?",
         "A inadimplência começa com qualquer pagamento não feito. O default é o ponto em que a instituição considera o crédito "
         "ruim, muitas vezes aos 90 dias de atraso."),
        ("Como prever a inadimplência?",
         "Com um modelo de credit scoring na concessão e um modelo de comportamento durante a vida do crédito. Os dois estimam a "
         "probabilidade de atraso de cada cliente, para ajustar as aprovações e contatar a tempo."),
    ],
    MORE=[
        ("modelo-de-cobranca-propensao-a-pagar.html", "Modelo de cobrança: propensão a pagar"),
        ("otimizacao-ponto-de-corte-credito.html", "Otimização do ponto de corte de crédito"),
        ("analise-inferencia-de-rejeitados.html", "Análise de inferência de rejeitados"),
        ("credit-scoring-com-ia.html", "Credit scoring com IA"),
    ],
)


CHURNSW = {'FILE': 'software-de-previsao-de-churn.html', 'TITLE': 'Software de previsão de churn: como escolher (guia 2026)', 'DESC': 'Como escolher um software de previsão de churn para bancos, seguros e telecom: os quatro tipos de ferramentas, oito critérios com o que perguntar a cada fornecedor, como fazer uma prova de conceito justa e sinais de alerta.', 'H1': 'Software de previsão de churn: como escolher o certo', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 30 de novembro de 2026 · 8 min de leitura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Software de previsão de churn', 'ABOUT': 'Software de previsão de churn de clientes', 'DEF': 'Um <strong>software de previsão de churn</strong> aprende com os clientes que saíram e com os que ficaram, atribui a cada cliente atual uma probabilidade de sair e ajuda a decidir quem contatar com uma oferta de retenção. A ferramenta certa é a que leva dos seus dados a um plano de retenção com retorno mensurável, em um prazo e de um jeito que a sua equipe consiga sustentar.', 'SECTIONS': [(None, '<p>Este guia é para equipes de marketing, retenção, analytics e risco de bancos, seguradoras, telcos e outros negócios de assinatura que estão comparando opções. <strong>Transparência:</strong> ele é escrito pela Thorcast.AI, que é um dos fornecedores.</p>'), ('O que um software de previsão de churn deve fazer', '<ul><li><strong>Preparar os dados:</strong> juntar dados de clientes, produtos, uso, faturamento e atendimento, e definir bem o churn (por exemplo, sem atividade em 90 dias), sem vazar informação do futuro para o treinamento.</li><li><strong>Treinar e comparar modelos</strong> e mostrar a qualidade deles em dados que o modelo não viu: AUC, Gini, lift nos primeiros decis.</li><li><strong>Explicar cada score:</strong> quais sinais empurram um cliente a sair, para que a equipe de retenção possa agir.</li><li><strong>Transformar o score em decisão:</strong> quantos clientes contatar, com qual oferta e o retorno esperado em cada ponto de corte.</li><li><strong>Pontuar a base com regularidade e monitorar</strong> que o modelo não perca precisão com o tempo.</li></ul>'), ('Os quatro tipos de ferramentas', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Tipo</th><th>Ponto forte</th><th>Limite</th></tr></thead><tbody><tr><td>Regras e painéis de BI</td><td>Rápidos de começar; todos entendem</td><td>Descrevem quem saiu; raramente preveem quem vai sair</td></tr><tr><td>Scores de churn dentro de um CRM ou de uma plataforma de dados de clientes</td><td>Já estão onde o marketing trabalha</td><td>Modelos genéricos; pouco controle sobre a definição de churn, os dados ou a validação</td></tr><tr><td>Plataformas gerais de machine learning (AutoML, notebooks)</td><td>Flexíveis, para qualquer caso de uso</td><td>Exigem cientistas de dados, e o passo do score ao plano de retenção fica com você</td></tr><tr><td>Plataformas preditivas para um setor</td><td>Preparação de dados, modelos e decisões em um só fluxo</td><td>Mais restritas: feitas para certos setores e decisões</td></tr></tbody></table></div><p>O erro mais comum é comparar ferramentas de famílias diferentes como se resolvessem o mesmo problema.</p>'), ('Oito critérios e o que perguntar a cada fornecedor', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Critério</th><th>O que perguntar</th><th>Sinal de alerta</th></tr></thead><tbody><tr><td>Tempo até o primeiro modelo útil</td><td>Quanto tempo desde receber nossos dados até um modelo validado?</td><td>Meses de implantação antes de ver um resultado</td></tr><tr><td>Preparação de dados</td><td>Quem monta a definição de churn e as variáveis, e como se evita vazamento de informação?</td><td>«É só subir uma tabela limpa»</td></tr><tr><td>Qualidade do modelo</td><td>Quais métricas fora da amostra vocês reportam, e contra qual linha de base?</td><td>Só acurácia, nos dados de treinamento</td></tr><tr><td>Explicabilidade</td><td>Vocês conseguem mostrar por que um cliente específico tem score alto?</td><td>Uma caixa-preta sem motivos</td></tr><tr><td>Do score à ação</td><td>Calcula quantos contatar e o retorno da campanha?</td><td>Para em uma lista de probabilidades</td></tr><tr><td>Scoring e integração</td><td>Como a base é pontuada todo mês e enviada ao CRM ou ao call center?</td><td>Uma exportação manual a cada vez</td></tr><tr><td>Monitoramento</td><td>Como sabemos quando o modelo se degrada e precisa ser retreinado?</td><td>Sem acompanhamento de estabilidade nem de desempenho</td></tr><tr><td>Localização dos dados e segurança</td><td>Os dados sensíveis podem ficar na nossa infraestrutura?</td><td>Os dados sempre precisam ir para a nuvem do fornecedor</td></tr></tbody></table></div>'), ('Como fazer uma prova de conceito justa', '<ol><li>Use a mesma amostra e a mesma definição de churn com todos os fornecedores.</li><li>Separe por tempo: treine com os meses mais antigos e teste com os mais recentes.</li><li>Compare com o que você usa hoje: uma regra, um modelo atual ou uma seleção aleatória.</li><li>Peça o lift nos 10% e 20% do topo do ranking, não só o AUC: é ali que o orçamento de retenção é gasto.</li><li>Leve o resultado para dinheiro com o seu custo de oferta, custo de contato e taxa de sucesso esperada.</li><li>Depois da prova, planeje um piloto ao vivo com um grupo de controle que não recebe oferta.</li></ol>'), ('Sinais de alerta', '<ul><li>Resultados mostrados só com os dados de demonstração do fornecedor.</li><li>Uma precisão muito alta sem explicação: costuma significar que informação do futuro vazou para o modelo.</li><li>Não dá para mudar a definição de churn nem a janela de previsão.</li><li>A proposta não inclui um grupo de controle para medir o efeito real da retenção.</li></ul>'), ('Como a Thorcast.AI ajuda', '<p>A Thorcast.AI é uma plataforma de analytics preditivo com agentes de IA para bancos, seguros e telecom. Para churn, a NORA prepara os dados de clientes a partir de instruções em linguagem natural, o MJÖ treina e compara modelos e explica os scores, e a camada de decisão <strong>Churn e evasão</strong> os transforma em um plano de retenção com o retorno em cada ponto de corte. Os dados alternativos construídos a partir de um endereço, um email ou um telefone podem aumentar o poder preditivo, e os dados sensíveis podem ficar na sua própria infraestrutura.</p>')], 'FAQ': [('O que é um software de previsão de churn?', 'Uma ferramenta que aprende com clientes que saíram e que ficaram, atribui a cada cliente atual uma probabilidade de sair e ajuda a decidir para quem direcionar as ofertas de retenção.'), ('Quais setores mais usam software de previsão de churn?', 'Bancos (evasão de contas e cartões), seguros (caducidade de apólices), telecom (portabilidade e cancelamentos) e qualquer negócio de assinatura.'), ('O AUC basta para escolher um modelo de churn?', 'Não. Olhe também o lift nos primeiros decis, onde o orçamento de retenção é gasto, e o retorno esperado da campanha em cada ponto de corte.'), ('Preciso de uma equipe de ciência de dados?', 'Depende da ferramenta. As plataformas gerais de machine learning normalmente exigem. As plataformas com agentes de IA, como a Thorcast, permitem que analistas construam e validem modelos perguntando em linguagem natural.'), ('Como medir se a previsão de churn funciona?', 'Com um piloto ao vivo: contate os clientes que o modelo seleciona e mantenha um grupo de controle parecido sem oferta. A diferença de churn entre os dois grupos é o efeito real.')], 'MORE': [('o-que-e-churn.html', 'O que é churn: fórmula da taxa de churn e calculadora'), ('como-prever-churn-bancos-seguros-telecom.html', 'Como prever o churn de clientes em bancos, seguros e telecom'), ('modelo-de-churn-clientes.html', 'Modelo de churn de clientes'), ('como-escolher-software-de-credit-scoring.html', 'Como escolher um software de credit scoring')]}


CREDITDEC = {'FILE': 'software-de-decisao-de-credito.html', 'TITLE': 'Software de decisão de crédito: como escolher (guia 2026)', 'DESC': 'Como escolher um software de decisão de crédito: o que ele deve fazer, os quatro tipos de ferramentas, oito critérios com o que perguntar a cada fornecedor, como testar com os seus dados e sinais de alerta.', 'H1': 'Software de decisão de crédito: como escolher o certo', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 30 de novembro de 2026 · 8 min de leitura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Software de decisão de crédito', 'ABOUT': 'Software de decisão de crédito', 'DEF': 'Um <strong>software de decisão de crédito</strong> transforma as informações de um proponente em uma decisão: aprovar, recusar ou encaminhar para análise, e com qual limite, preço ou prazo. Ele combina um modelo de risco, a política de crédito e um ponto de corte, e deveria mostrar o impacto econômico dessa política antes de colocá-la em produção.', 'SECTIONS': [(None, '<p>Este guia é para equipes de risco, crédito e analytics de bancos, financeiras, fintechs, varejo financeiro, seguradoras e telcos. <strong>Transparência:</strong> ele é escrito pela Thorcast.AI, que é um dos fornecedores.</p>'), ('O que um software de decisão de crédito deve fazer', '<ul><li><strong>Reunir os dados</strong> de cada proposta: histórico interno, dados de bureau e, quando ajudam, dados alternativos.</li><li><strong>Estimar o risco</strong> com um modelo calibrado, para que uma probabilidade de default de 5% signifique de fato cerca de 5 maus em cada 100.</li><li><strong>Aplicar a política:</strong> regras de elegibilidade, exclusões e limites por segmento.</li><li><strong>Definir o ponto de corte</strong> onde o lucro esperado, a taxa de aprovação e o apetite de risco ficam equilibrados.</li><li><strong>Explicar cada decisão</strong>, sobretudo as recusas, e manter registro para auditoria e para o regulador.</li><li><strong>Monitorar</strong> aprovações, taxa de maus e estabilidade do modelo, e permitir um teste champion–challenger antes de trocar um modelo.</li></ul>'), ('Os quatro tipos de ferramentas', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Tipo</th><th>Ponto forte</th><th>Limite</th></tr></thead><tbody><tr><td>Motores de regras de negócio</td><td>Regras rápidas e flexíveis que o negócio pode mudar</td><td>A qualidade da decisão depende de um modelo que outra pessoa precisa construir</td></tr><tr><td>Soluções de decisão dos bureaus de crédito</td><td>Dados e um score genérico já incluídos</td><td>Modelos genéricos; pouco espaço para usar os seus dados e histórico</td></tr><tr><td>Sistemas de originação com módulo de decisão</td><td>Fluxo, documentos e decisão em um só sistema</td><td>A parte analítica costuma ser básica, e trocar um modelo pode virar um projeto longo</td></tr><tr><td>Plataformas preditivas com camadas de decisão</td><td>Modelos feitos com os seus dados e o impacto econômico em cada ponto de corte</td><td>Precisam se conectar ao sistema que executa o seu fluxo de originação</td></tr></tbody></table></div><p>Muitas instituições combinam duas delas: uma plataforma que constrói o modelo e define a política, e um sistema de originação ou um motor de regras que a executa no ponto de venda.</p>'), ('Oito critérios e o que perguntar a cada fornecedor', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Critério</th><th>O que perguntar</th><th>Sinal de alerta</th></tr></thead><tbody><tr><td>Qualidade do modelo</td><td>Quais métricas fora da amostra vocês reportam frente ao nosso score atual?</td><td>Só resultados com os dados de demonstração do fornecedor</td></tr><tr><td>Uso dos nossos dados</td><td>O modelo pode aprender com o nosso histórico, incluindo os recusados?</td><td>Um mesmo score genérico para todas as instituições</td></tr><tr><td>Calibração</td><td>As probabilidades estimadas batem com a taxa de maus observada por faixa?</td><td>Só um ranking, sem probabilidades calibradas</td></tr><tr><td>Do score à política</td><td>Mostra aprovação, taxa de maus e lucro em cada ponto de corte?</td><td>O corte é definido por intuição ou com uma regra fixa</td></tr><tr><td>Explicabilidade</td><td>Vocês conseguem mostrar os principais motivos de cada recusa?</td><td>Uma caixa-preta sem motivos</td></tr><tr><td>Velocidade de mudança</td><td>Quanto tempo leva atualizar um modelo ou uma regra?</td><td>Um projeto novo para cada mudança</td></tr><tr><td>Testes e monitoramento</td><td>Podemos fazer um teste champion–challenger e acompanhar a estabilidade?</td><td>Não há como comparar um modelo novo em produção</td></tr><tr><td>Localização dos dados e segurança</td><td>Os dados sensíveis podem ficar na nossa infraestrutura?</td><td>Os dados sempre precisam ir para a nuvem do fornecedor</td></tr></tbody></table></div>'), ('Como testar com os seus dados', '<ol><li>Escolha uma amostra recente de propostas com resultado conhecido, incluindo os recusados quando possível.</li><li>Peça a todos os fornecedores que trabalhem com a mesma amostra e a mesma definição de default.</li><li>Compare com o seu score atual em um período reservado por tempo, não só nos dados de treinamento.</li><li>Informe a economia do seu produto (margem de um empréstimo pago, perda de um inadimplente) e compare o lucro no mesmo risco.</li><li>Revise as explicações de algumas recusas reais com a equipe que fala com os clientes.</li><li>Antes de trocar o modelo, rode o novo em paralelo como challenger e compare as decisões.</li></ol>'), ('Sinais de alerta', '<ul><li>O fornecedor fala de taxa de aprovação, mas nunca da taxa de maus com essa mesma aprovação.</li><li>O modelo é treinado só com créditos aprovados e ninguém menciona a <a href="analise-inferencia-de-rejeitados.html">inferência de rejeitados</a>.</li><li>A calibração não é verificada: probabilidades que não batem com a realidade levam a pontos de corte errados.</li><li>Cada mudança de modelo ou de regra exige um contrato novo ou um projeto longo.</li></ul>'), ('Como a Thorcast.AI ajuda', '<p>A Thorcast.AI é uma plataforma de analytics preditivo com agentes de IA. A NORA prepara os dados, o MJÖ treina e compara modelos de credit scoring com o seu atual, e as <strong>camadas de decisão</strong> mostram aprovação, taxa de maus e lucro em cada ponto de corte. Você pode usar as <strong>Thorcast Decision Layers</strong> pré-configuradas, ou descrever a sua própria regra ao MJÖ e obter uma <strong>Customized Decision Layer</strong> que você revisa e aprova. Os dados alternativos podem aumentar o poder preditivo para proponentes com pouco histórico, e os dados sensíveis podem ficar na sua própria infraestrutura. Veja como definir o corte no nosso <a href="otimizacao-ponto-de-corte-credito.html">guia do ponto de corte</a>.</p>')], 'FAQ': [('O que é um software de decisão de crédito?', 'Um software que transforma os dados de cada proposta de crédito em uma decisão (aprovar, recusar ou encaminhar) e suas condições, combinando um modelo de risco, a política de crédito e um ponto de corte.'), ('Qual a diferença entre credit scoring e decisão de crédito?', 'O credit scoring estima o risco de cada proponente. A decisão usa esse score, junto com a política e a economia do produto, para decidir quem aprovar e em quais condições.'), ('Um motor de regras basta?', 'Um motor de regras executa bem as decisões, mas a qualidade da decisão depende do modelo e do ponto de corte por trás. A maioria das instituições precisa dos dois: um bom modelo e uma forma de aplicá-lo.'), ('Como escolho o ponto de corte?', 'Com a economia do produto: a margem de um empréstimo pago e a perda de um que entra em default. O corte rentável é onde o lucro esperado é maior dentro do seu apetite de risco.'), ('Quanto tempo leva trocar um modelo de crédito?', 'Com ferramentas tradicionais costuma ser um projeto de semanas ou meses. Com a Thorcast, um modelo challenger é treinado e comparado com o seu score atual em horas.')], 'MORE': [('otimizacao-ponto-de-corte-credito.html', 'Otimização do ponto de corte e calculadora'), ('como-escolher-software-de-credit-scoring.html', 'Como escolher um software de credit scoring'), ('analise-inferencia-de-rejeitados.html', 'Análise de inferência de rejeitados'), ('o-que-e-inadimplencia.html', 'O que é inadimplência')]}


AUTOML = {'FILE': 'plataforma-de-automl.html', 'TITLE': 'Plataforma de AutoML para bancos, seguros e telecom: o que buscar (2026)', 'DESC': 'O que faz uma plataforma de AutoML, o que bancos, seguradoras e telcos precisam além de precisão, oito critérios de avaliação, os principais casos de uso e como o AutoML com agentes de IA leva dos dados à decisão.', 'H1': 'Plataforma de AutoML para bancos, seguros e telecom: o que buscar', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 30 de novembro de 2026 · 8 min de leitura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Plataforma de AutoML', 'ABOUT': 'Plataformas de machine learning automatizado (AutoML)', 'DEF': 'Uma <strong>plataforma de AutoML</strong> (machine learning automatizado) automatiza as etapas repetitivas de construir um modelo preditivo: preparar variáveis, testar muitos algoritmos, ajustá-los e comparar resultados. Em bancos, seguros e telecom, as melhores plataformas também explicam cada previsão, verificam a calibração e transformam o modelo em uma decisão de negócio.', 'SECTIONS': [(None, '<p>Construir um modelo preditivo à mão leva semanas: limpar dados, criar variáveis, testar algoritmos e validar resultados. O AutoML faz boa parte desse trabalho de forma automática, para que analistas e cientistas de dados dediquem o tempo à pergunta de negócio. Este guia explica o que buscar quando os modelos vão decidir crédito, retenção ou fraude.</p>'), ('O que uma plataforma de AutoML faz', '<ul><li><strong>Preparação de dados:</strong> junta tabelas, trata valores ausentes e cria variáveis candidatas.</li><li><strong>Busca de modelos:</strong> treina muitos algoritmos (gradient boosting, regressão logística, redes neurais e outros) e os ajusta.</li><li><strong>Validação:</strong> compara os modelos em dados que eles não viram e os ordena pela métrica que importa.</li><li><strong>Explicação:</strong> mostra quais variáveis movem cada previsão.</li><li><strong>Implantação e monitoramento:</strong> pontua dados novos e acompanha se o modelo mantém a precisão.</li></ul>'), ('O que bancos, seguros e telecom precisam além de precisão', '<p>Nesses setores um modelo não está pronto quando ordena bem. Ele também precisa:</p><ul><li><strong>Evitar vazamento de informação:</strong> nenhuma variável pode usar dados que não estariam disponíveis no momento da decisão.</li><li><strong>Estar calibrado:</strong> uma probabilidade estimada de 10% deve significar cerca de 10 casos em cada 100.</li><li><strong>Ser explicável:</strong> recusas de crédito e decisões de preço precisam de motivos claros para clientes e reguladores.</li><li><strong>Virar dinheiro:</strong> a pergunta útil é quantos clientes aprovar, contatar ou bloquear, e quanto isso vale.</li><li><strong>Respeitar onde os dados ficam:</strong> os dados sensíveis podem ficar na infraestrutura própria da empresa.</li></ul>'), ('Principais casos de uso', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Caso de uso</th><th>O que o modelo prevê</th><th>Decisão que apoia</th></tr></thead><tbody><tr><td><a href="credit-scoring-com-ia.html">Credit scoring</a></td><td>Probabilidade de default</td><td>Aprovar, recusar e definir o <a href="otimizacao-ponto-de-corte-credito.html">ponto de corte</a></td></tr><tr><td><a href="o-que-e-churn.html">Churn</a></td><td>Probabilidade de sair</td><td>Quem recebe uma oferta de retenção</td></tr><tr><td><a href="modelo-de-cobranca-propensao-a-pagar.html">Cobrança</a></td><td>Propensão a pagar</td><td>Quem contatar primeiro e com qual oferta</td></tr><tr><td><a href="deteccao-de-fraude-machine-learning.html">Fraude</a></td><td>Probabilidade de uma transação ou proposta ser fraudulenta</td><td>Aprovar, revisar ou bloquear</td></tr><tr><td>Venda cruzada e valor do cliente</td><td>Propensão a comprar, valor esperado</td><td>Qual produto oferecer a quem</td></tr></tbody></table></div>'), ('Oito critérios para avaliar uma plataforma de AutoML', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Critério</th><th>O que perguntar</th></tr></thead><tbody><tr><td>Tempo até o primeiro modelo útil</td><td>Quanto tempo dos nossos dados até um modelo validado?</td></tr><tr><td>Preparação de dados</td><td>Ela constrói variáveis e detecta vazamento de informação, ou espera uma tabela limpa?</td></tr><tr><td>Qualidade do modelo</td><td>Quais métricas fora da amostra ela reporta, e contra qual linha de base?</td></tr><tr><td>Calibração</td><td>Ela verifica se as probabilidades batem com as taxas observadas?</td></tr><tr><td>Explicabilidade</td><td>Consegue explicar uma previsão individual em linguagem simples?</td></tr><tr><td>Do modelo à decisão</td><td>Mostra o impacto no negócio em cada ponto de corte?</td></tr><tr><td>Quem pode usar</td><td>Analistas de negócio conseguem trabalhar com ela, ou só cientistas de dados?</td></tr><tr><td>Localização dos dados e segurança</td><td>Os dados sensíveis podem ficar na nossa infraestrutura?</td></tr></tbody></table></div>'), ('AutoML com agentes de IA', '<p>O AutoML clássico automatiza o treinamento de modelos. O AutoML com agentes de IA vai além: o usuário descreve o objetivo em linguagem natural, e os agentes preparam os dados, treinam e comparam modelos, explicam os resultados e propõem a decisão. A equipe revisa e aprova cada etapa, assim a velocidade não custa o controle.</p>'), ('Como a Thorcast.AI ajuda', '<p>A Thorcast.AI é uma plataforma de analytics preditivo com agentes de IA para bancos, seguros e telecom. A <strong>NORA</strong> prepara e enriquece os dados a partir de instruções em linguagem natural, o <strong>MJÖ</strong> treina, compara e explica os modelos, e as <strong>camadas de decisão</strong> transformam cada score em uma decisão de negócio com o seu impacto econômico. Os dados alternativos próprios, construídos a partir de um endereço, um email ou um telefone, podem aumentar o poder preditivo sem integrar um novo fornecedor. Um modelo novo leva horas em vez de meses, e os dados sensíveis podem ficar na sua própria infraestrutura.</p>')], 'FAQ': [('O que é uma plataforma de AutoML?', 'Um software que automatiza as etapas repetitivas de construir um modelo de machine learning: preparar variáveis, treinar e ajustar muitos algoritmos, e compará-los em dados que eles não viram.'), ('O AutoML substitui os cientistas de dados?', 'Não. Ele tira o trabalho repetitivo para que cientistas de dados e analistas se concentrem na pergunta de negócio, nos dados e na validação. As pessoas continuam revisando e aprovando cada modelo.'), ('O AutoML serve para setores regulados como bancos e seguros?', 'Sim, quando a plataforma explica cada previsão, verifica a calibração, evita vazamento de informação e registra como cada modelo foi construído e validado.'), ('Qual a diferença entre AutoML e AutoML com agentes de IA?', 'O AutoML clássico automatiza o treinamento. Com agentes de IA, o usuário descreve o objetivo em linguagem natural e os agentes também preparam os dados, explicam os modelos e propõem a decisão de negócio.'), ('Quanto tempo leva construir um modelo com AutoML?', 'Depende dos dados e da plataforma. Com a Thorcast, um modelo validado e a sua camada de decisão levam horas.')], 'MORE': [('software-de-decisao-de-credito.html', 'Software de decisão de crédito: como escolher'), ('software-de-previsao-de-churn.html', 'Software de previsão de churn: como escolher'), ('como-escolher-software-de-credit-scoring.html', 'Como escolher um software de credit scoring'), ('thorcast-vs-datarobot-pt.html', 'Thorcast.AI vs DataRobot')]}

CHAMPGUIDE = {'FILE': 'como-fazer-um-teste-champion-challenger.html', 'TITLE': 'Como fazer um teste champion–challenger em modelos de crédito (passo a passo)', 'DESC': 'Guia passo a passo para um teste champion–challenger (campeão e desafiante) em modelos de crédito e risco: o arquivo de comparação, Gini e KS, o mesmo ponto de operação, o swap set e o impacto econômico, com um exemplo resolvido.', 'H1': 'Como fazer um teste champion–challenger em modelos de crédito', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 30 de novembro de 2026 · 9 min de leitura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Teste champion–challenger', 'ABOUT': 'Testes champion–challenger de modelos de risco de crédito', 'VIDEO': {'src': 'assets/tutorials/5-campeon-desafiante.pt.mp4', 'poster': 'assets/tutorials/5-campeon-desafiante-cover.jpg', 'name': 'Champion–Challenger: desafie o seu melhor modelo', 'cap': 'Tutorial: compare um modelo desafiante com o seu modelo atual e meça o impacto econômico na Thorcast.AI.'}, 'DEF': 'Um <strong>teste champion–challenger</strong> (campeão e desafiante) compara o modelo usado hoje (o campeão) com um novo (o desafiante) nos mesmos clientes, no mesmo período e com a mesma definição de mau, e substitui o campeão só quando o desafiante dá um resultado de negócio melhor no ponto de corte que você vai realmente usar.', 'SECTIONS': [('Quando fazer', '<ul><li>Você treinou um modelo novo ou um fornecedor oferece um.</li><li>Você quer saber quanto uma fonte de dados nova, como dados alternativos, soma ao seu score atual.</li><li>O monitoramento mostra deriva (um PSI subindo) ou queda do Gini ou do KS.</li><li>Mudaram o produto, o canal ou a política de crédito.</li></ul>'), ('Passo 1. Escreva a pergunta e a regra de decisão', '<p>Antes de olhar qualquer resultado, combine o que faria você trocar: por exemplo, <em>«substituir o campeão se, com 70% de aprovação, o desafiante reduzir a taxa de maus em pelo menos meio ponto e aumentar o lucro líquido»</em>. Fixar a regra antes mantém o teste honesto e encurta a discussão no comitê.</p>'), ('Passo 2. Monte o arquivo de comparação', '<p>Uma linha por proposta, com:</p><ul><li>um ID do registro;</li><li>o resultado observado (bom ou mau) depois de maduro;</li><li>o score do campeão e o do desafiante para esse mesmo registro;</li><li>a direção de cada score: se um valor maior significa mais ou menos risco.</li></ul><p>Os dois scores devem cobrir a mesma população e o mesmo período. Se o desafiante usa dados novos, enriqueça os registros como estavam no momento da decisão, não como estão hoje.</p>'), ('Passo 3. Compare o poder de ordenação', '<p>Comece pelas métricas de sempre nos mesmos registros: <strong>AUC, Gini e KS</strong>, mais a taxa de eventos. Depois divida cada score em faixas (quintis, decis ou vintis) e compare a taxa de maus faixa a faixa. Um bom desafiante mostra uma inclinação mais forte: menos maus nas melhores faixas e mais nas piores.</p>'), ('Passo 4. Compare no mesmo ponto de operação', '<p>Dois scores em escalas diferentes não podem compartilhar um corte numérico. Compare-os com a mesma proporção da população, por exemplo aprovando os melhores 70% segundo cada modelo. Depois olhe o <strong>swap set</strong>: quem um modelo aprova e o outro recusa.</p><p><strong>Exemplo resolvido (números ilustrativos):</strong> 10.000 proponentes, 1.000 deles maus; os dois modelos aprovam 7.000.</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Grupo</th><th>Proponentes</th><th>Maus</th><th>Taxa de maus</th></tr></thead><tbody><tr><td>Aprovados pelos dois</td><td>6.100</td><td>342</td><td>5,6%</td></tr><tr><td>Aprovados só pelo campeão</td><td>900</td><td>118</td><td>13,1%</td></tr><tr><td>Aprovados só pelo desafiante</td><td>900</td><td>38</td><td>4,2%</td></tr><tr><td><strong>Campeão: total aprovado</strong></td><td>7.000</td><td>460</td><td>6,6%</td></tr><tr><td><strong>Desafiante: total aprovado</strong></td><td>7.000</td><td>380</td><td>5,4%</td></tr></tbody></table></div><p>Os dois modelos concordam na maioria dos proponentes. Toda a diferença está nos 900 que trocam: o desafiante recusa um grupo com 13,1% de maus e aprova no lugar um com 4,2%.</p>'), ('Passo 5. Traduza a diferença em dinheiro', '<p>As métricas convencem os analistas; o dinheiro convence o comitê. Suponha, como ilustração, uma margem de 300 por empréstimo bom e uma perda de 2.000 por empréstimo mau:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Campeão</th><th>Desafiante</th></tr></thead><tbody><tr><td>Empréstimos bons aprovados</td><td>6.540</td><td>6.620</td></tr><tr><td>Empréstimos maus aprovados</td><td>460</td><td>380</td></tr><tr><td>Margem dos bons</td><td>1.962.000</td><td>1.986.000</td></tr><tr><td>Perdas dos maus</td><td>−920.000</td><td>−760.000</td></tr><tr><td><strong>Resultado líquido</strong></td><td><strong>1.042.000</strong></td><td><strong>1.226.000</strong></td></tr></tbody></table></div><p>Com a mesma taxa de aprovação, o desafiante soma 184.000 a cada 10.000 proponentes. Repita o cálculo em vários pontos de corte: um desafiante também serve para aprovar mais clientes com a mesma taxa de maus.</p>'), ('Passo 6. Decida, implante e guarde a evidência', '<ol><li>Aplique a regra que você escreveu no passo 1.</li><li>Se precisar de evidência em condições reais, faça um teste ao vivo: envie de 10% a 20% dos novos proponentes ao desafiante e o resto ao campeão.</li><li>Implante o vencedor e monitore o PSI e o desempenho desde o primeiro mês.</li><li>Guarde o relatório da comparação: é a evidência que validadores, auditores e o regulador vão pedir.</li></ol>'), ('Boas práticas', '<ul><li>Use a mesma população, o mesmo período e a mesma definição de mau para os dois modelos.</li><li>Deixe o resultado amadurecer antes de comparar: 30 ou mais dias de atraso dá um sinal mais cedo que 90.</li><li>Compare no ponto de corte que você vai realmente usar, não só pelo Gini total.</li><li>Inclua o impacto econômico e, quando importar, quantas revisões manuais cada modelo exige.</li></ul>'), ('Como a Thorcast.AI ajuda', '<ul><li>O <strong>Champion–Challenger</strong> recebe um arquivo com o ID do registro, o alvo observado e uma coluna de score por modelo, então qualquer um dos dois pode vir de fora da Thorcast, como o seu scorecard atual ou um score de bureau.</li><li>Uma verificação de compatibilidade confirma que os dois scores descrevem a mesma população e avisa sobre duplicados, valores ausentes ou um alvo que não é binário.</li><li>Compara AUC, Gini e KS, o scorecard de cada modelo por quintis, decis ou vintis, e um scorecard diferencial faixa a faixa.</li><li>Em um ponto de operação (os X% de maior risco) mostra as duas matrizes de confusão e a mudança marginal, com um veredito sobre qual modelo classifica melhor.</li><li>A aba de camadas de decisão calcula o resultado econômico dos dois modelos com as mesmas premissas, para empréstimos de pagamento único e parcelados, fraude, cobrança, churn, qualificação de leads, propensão e venda cruzada, com o vencedor econômico no corte e uma varredura de pontos de corte.</li></ul>')], 'FAQ': [('Qual a diferença entre um teste champion–challenger e um teste A/B?', 'É a mesma ideia aplicada a modelos de decisão. Um teste champion–challenger também pode ser feito com dados históricos, comparando os dois scores nos mesmos proponentes passados, antes de afetar qualquer cliente.'), ('Que parte do fluxo o desafiante deve receber em um teste ao vivo?', 'Normalmente de 10% a 20%: suficiente para medir o resultado com confiança e pouco o bastante para limitar o risco se o desafiante render menos.'), ('Posso comparar modelos treinados com dados diferentes?', 'Sim. O que deve coincidir é a população, o período e o resultado. Cada modelo pode usar as próprias variáveis; é justamente assim que se mede quanto os dados novos somam.'), ('Por que comparar com a mesma taxa de aprovação e não com o mesmo score?', 'Porque dois modelos raramente compartilham a escala. Fixar a proporção de aprovados coloca os dois em igualdade de condições e mostra a escolha real que o negócio vai enfrentar.'), ('Quanto tempo leva um teste champion–challenger?', 'Uma comparação com dados históricos leva horas. Um teste ao vivo precisa que o resultado amadureça, o que em crédito costuma significar vários meses de concessões.')], 'MORE': [('modelo-campeao-desafiante.html', 'Champion–challenger: definição (glossário)'), ('otimizacao-ponto-de-corte-credito.html', 'Otimização do ponto de corte'), ('indice-de-estabilidade-populacional.html', 'Índice de estabilidade populacional (PSI)'), ('analise-inferencia-de-rejeitados.html', 'Análise de inferência de rejeitados'), ('dados-alternativos-credit-scoring.html', 'Dados alternativos para credit scoring'), ('tutorials-pt.html', 'Tutoriais em vídeo')]}

THINFILE = {'FILE': 'score-de-credito-clientes-sem-historico.html', 'TITLE': 'Score de crédito para clientes sem histórico (thin file): como avaliá-los', 'DESC': 'Como avaliar proponentes sem histórico ou novos no crédito com dados alternativos: segmentos, método passo a passo, resultados publicados de Gini por profundidade de bureau, um exemplo resolvido e boas práticas.', 'H1': 'Score de crédito para clientes sem histórico: como avaliar os thin file', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 30 de novembro de 2026 · 9 min de leitura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Clientes sem histórico de crédito', 'ABOUT': 'Credit scoring para clientes sem histórico ou novos no crédito', 'VIDEO': {'src': 'assets/use-cases/banking/01-originacion-credito.pt.mp4', 'poster': 'assets/use-cases/banking/01-originacion-credito-cover.pt.jpg', 'name': 'Credit scoring com IA: aprovar mais créditos com o mesmo risco', 'cap': 'Vídeo do caso de uso: concessão de crédito com dados alternativos. Exemplo ilustrativo.'}, 'DEF': 'Um proponente <strong>thin file</strong> (com histórico insuficiente) tem tão pouca história no bureau que um score tradicional não consegue ordená-lo bem: jovens adultos, imigrantes recentes, trabalhadores informais ou pessoas que sempre pagaram em dinheiro. O <strong>score para clientes sem histórico</strong> soma outra evidência, como dados alternativos, para que o credor aprove os bons clientes desse grupo com risco controlado.', 'SECTIONS': [('Três segmentos, três estratégias', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Segmento</th><th>O que o bureau mostra</th><th>De onde vem a evidência</th></tr></thead><tbody><tr><td>Com histórico</td><td>Vários produtos e uma história longa</td><td>O bureau, enriquecido com dados internos e alternativos</td></tr><tr><td>Thin file</td><td>Um ou dois produtos, ou uma história curta</td><td>Uma mistura: o que o bureau tem mais dados alternativos</td></tr><tr><td>Sem histórico (no hit)</td><td>Nada</td><td>Dados alternativos, a proposta e o relacionamento que já tenha com o credor</td></tr></tbody></table></div><p>Tratar os três grupos da mesma forma é a razão mais comum para os thin file acabarem recusados por padrão. Identifique primeiro o segmento e depois decida quais dados e qual modelo vão ordenar cada um.</p>'), ('Que dados ajudam', '<ul><li><strong>Qualidade do contato:</strong> se o e-mail e o telefone são válidos, a idade e a operadora.</li><li><strong>Pegada digital:</strong> a que tipos de plataformas um e-mail ou telefone está vinculado.</li><li><strong>Localização:</strong> o perfil da região ao redor do endereço do proponente.</li><li><strong>Relacionamento e pagamentos:</strong> contas, depósitos ou pagamentos de contas que o cliente compartilha ou já tem com você.</li></ul><p>Mais sobre cada família em <a href="dados-alternativos-credit-scoring.html">dados alternativos para credit scoring</a>.</p>'), ('Método passo a passo', '<ol><li><strong>Segmente</strong> os proponentes por profundidade de bureau: com histórico, thin file e sem histórico.</li><li><strong>Monte a amostra</strong> com o resultado dos empréstimos aprovados e, quando possível, uma <a href="analise-inferencia-de-rejeitados.html">inferência de rejeitados</a>, porque os thin file estão super-representados entre eles.</li><li><strong>Enriqueça no momento da decisão:</strong> some os dados alternativos como estavam quando cada proposta chegou, não como estão hoje.</li><li><strong>Treine</strong> um modelo com indicadores de segmento, ou um dedicado para thin file e sem histórico quando houver volume suficiente.</li><li><strong>Valide por segmento:</strong> Gini e KS no total e, principalmente, dentro dos grupos thin file e sem histórico.</li><li><strong>Defina o ponto de corte por segmento</strong> com a economia do produto, e comece com limites menores que crescem à medida que o cliente paga.</li><li><strong>Monitore e desafie:</strong> acompanhe o PSI e a taxa de maus por segmento, e compare modelos novos com um <a href="como-fazer-um-teste-champion-challenger.html">teste champion–challenger</a>.</li></ol>'), ('Que resultados esperar', '<p>Em 68 modelos de 12 países, somar dados alternativos elevou o Gini próprio de cada instituição em uma mediana de 35%. Quanto menos histórico os clientes têm, maior o ganho:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Segmento</th><th>Ganho mediano de Gini</th></tr></thead><tbody><tr><td>Com histórico no bureau</td><td>+11%</td></tr><tr><td>Thin file</td><td>+32%</td></tr><tr><td>Sem histórico no bureau</td><td>+36%</td></tr></tbody></table></div><p>Sozinhos, sem dados de bureau, Core Signals e Deep Signals chegam a um Gini de 0,31 em clientes com pouco ou nenhum histórico. Esses números vêm da experiência da equipe fundadora em bancos, financeiras e telecom (<a href="perguntas-frequentes.html#gini-uplift">resultados por país</a>); uma prova de conceito mede o ganho na sua própria carteira.</p>'), ('Exemplo resolvido (números ilustrativos)', '<p>Um credor recebe 20.000 propostas por mês; 6.000 são thin file ou sem histórico. Com a política atual baseada no bureau ele aprova 20% delas, 1.200 proponentes, com taxa de maus de 9%.</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th></th><th>Política atual</th><th>Modelo com dados alternativos</th></tr></thead><tbody><tr><td>Proponentes thin file</td><td>6.000</td><td>6.000</td></tr><tr><td>Aprovados</td><td>1.200 (20%)</td><td>2.700 (45%)</td></tr><tr><td>Taxa de maus dos aprovados</td><td>9%</td><td>9%</td></tr><tr><td>Empréstimos adicionais por mês</td><td>—</td><td>+1.500</td></tr></tbody></table></div><p>Como o modelo novo ordena melhor esse grupo, o credor pode aprovar mais que o dobro de proponentes thin file com a mesma taxa de maus. Começar com limites menores e aumentá-los à medida que os clientes pagam mantém o risco dos primeiros meses sob controle.</p>'), ('Boas práticas', '<ul><li>Use dados obtidos de forma lícita e com o consentimento que o seu mercado exige.</li><li>Verifique a equidade: o modelo não deve funcionar como substituto de características protegidas.</li><li>Mantenha cada variável explicável, para justificar uma recusa ao cliente e ao regulador.</li><li>Informe os resultados por segmento: um Gini total pode esconder como o modelo se comporta com os thin file.</li><li>Planeje a graduação: quando um cliente thin file constrói histórico, o comportamento dele vira o seu melhor dado.</li></ul>'), ('Como a Thorcast.AI ajuda', '<ul><li>Cada registro já tem uma chave (um e-mail, um telefone, um endereço) e a rede de enriquecimento a transforma em sinais prontos para o modelo: mais de 3.000 data points condensados em 261 sinais, com as famílias Core Signals, Deep Signals, Geo Intelligence e Credit Bureau.</li><li>A NORA prepara os dados e o MJÖ treina e compara os modelos, explica cada variável em linguagem clara e gera relatórios prontos para auditoria.</li><li>As camadas de decisão mostram aprovação, risco e impacto econômico para cada ponto de corte, e o Champion–Challenger compara o modelo novo com o seu score atual.</li><li>Em uma prova de conceito você enriquece uma amostra, treina um desafiante e mede em cerca de uma hora quanto o seu score melhora; a preparação de dados, o treinamento e o scoring podem rodar na sua própria infraestrutura, para que os dados sensíveis fiquem lá.</li></ul>')], 'FAQ': [('O que é um cliente thin file?', 'Um proponente com pouco histórico de crédito no bureau, normalmente um ou dois produtos ou uma história curta, de modo que os scores tradicionais não conseguem ordená-lo com confiança.'), ('Qual a diferença entre thin file e sem histórico (no hit)?', 'Um proponente thin file tem algum histórico no bureau, mas pouco. Um sem histórico não tem nada. Os dois se beneficiam dos dados alternativos, e os sem histórico são os que mais dependem deles.'), ('Dá para construir um score sem nenhum dado de bureau?', 'Sim. Os dados alternativos sozinhos podem ordenar o risco: na nossa experiência, Core Signals e Deep Signals chegam a um Gini de 0,31 em clientes com pouco ou nenhum histórico, antes de somar dados internos.'), ('Avaliar clientes thin file é mais arriscado?', 'Não, quando o modelo os ordena bem e a política é definida com cuidado. Definir o ponto de corte por segmento e começar com limites menores permite aprovar mais sem subir a taxa de maus.'), ('Como sei se os dados alternativos funcionam na minha carteira?', 'Com uma prova de conceito: enriqueça uma amostra de propostas passadas, treine um desafiante e compare-o com o seu score atual, principalmente dentro do segmento thin file.')], 'MORE': [('dados-alternativos-credit-scoring.html', 'Dados alternativos para credit scoring (glossário)'), ('analise-inferencia-de-rejeitados.html', 'Análise de inferência de rejeitados'), ('como-fazer-um-teste-champion-challenger.html', 'Como fazer um teste champion–challenger'), ('otimizacao-ponto-de-corte-credito.html', 'Otimização do ponto de corte'), ('credit-scoring-com-ia.html', 'Credit scoring com IA e dados alternativos'), ('perguntas-frequentes.html#gini-uplift', 'Ganho de Gini por país')]}

OPSTELCO = {'FILE': 'telco-manutencao-preditiva-visitas-tecnicas.html', 'TITLE': 'Manutenção preditiva em telecom: prevenir falhas e visitas técnicas improdutivas', 'DESC': 'Como as telcos usam IA para corrigir falhas antes da reclamação do cliente e evitar visitas técnicas improdutivas: o que cada modelo prevê, exemplos com Gini e economia líquida, e como decidir quantas intervenções fazer.', 'H1': 'Manutenção preditiva em telecom: prevenir falhas e visitas técnicas improdutivas', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 30 de novembro de 2026 · 7 min de leitura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Manutenção preditiva em telecom', 'ABOUT': 'Manutenção preditiva e otimização de visitas técnicas em telecomunicações', 'VIDEO': {'src': 'assets/use-cases/telco/03-fallas-servicio.pt.mp4', 'poster': 'assets/use-cases/telco/03-fallas-servicio-cover.pt.webp', 'name': 'Telecom: antecipar falhas de serviço antes da reclamação', 'cap': 'Vídeo do caso de uso: prevenir falhas e reclamações em banda larga fixa. Exemplo do vídeo.'}, 'DEF': 'A <strong>manutenção preditiva em telecom</strong> usa dados da rede, dos equipamentos e das reclamações anteriores para prever quais clientes terão uma falha em breve, para que a operadora possa corrigi-la antes que o cliente ligue. A mesma abordagem prevê quais visitas técnicas vão falhar porque não haverá ninguém em casa, para confirmá-las ou reagendá-las primeiro.', 'SECTIONS': [(None, '<p>Cada reclamação e cada visita perdida têm um custo: tempo do call center, técnicos, compensações ao cliente e, com o tempo, churn. Os dois problemas podem ser antecipados com dados que a operadora já tem.</p>'), ('Dois modelos, duas decisões', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Modelo</th><th>O que prevê</th><th>Ação</th></tr></thead><tbody><tr><td>Prevenção de falhas</td><td>Quais linhas ou clientes terão uma falha de serviço e vão reclamar</td><td>Intervenção preventiva antes da ligação</td></tr><tr><td>Visita improdutiva</td><td>Quais visitas agendadas vão encontrar o cliente ausente</td><td>Confirmar, reagendar ou realocar a visita primeiro</td></tr></tbody></table></div>'), ('Exemplo 1: antecipar falhas antes da reclamação', '<p>No exemplo do vídeo, um modelo da Thorcast eleva o Gini de 0,46 para 0,63. Com as mesmas intervenções preventivas, são <strong>6.300 reclamações a menos</strong> e <strong>US$ 319.000 de economia líquida por ano</strong>.</p>'), ('Exemplo 2: evitar visitas técnicas improdutivas', '<p>Aqui o modelo prevê que o cliente não estará em casa. O Gini sobe de 0,38 para 0,50 e, com as mesmas 60.000 confirmações, são <strong>2.100 visitas improdutivas a menos</strong> e <strong>US$ 143.000 de economia líquida por ano</strong>.</p><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/telco/02-visita-fallida-cover.pt.webp" src="assets/use-cases/telco/02-visita-fallida.pt.mp4" aria-label="Telecom: prever visitas técnicas improdutivas" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Vídeo do caso de uso: prever visitas técnicas improdutivas. Exemplo do vídeo.</figcaption></figure>'), ('Quantas intervenções fazer', '<p>Ordene os clientes por risco e atue de cima para baixo enquanto a economia esperada por ação, risco × custo evitado, for maior que o custo de atuar. A capacidade de campo e do call center define o limite prático; o modelo diz quem colocar dentro dele.</p>'), ('Como a Thorcast.AI ajuda', '<ul><li>A NORA prepara e une dados de rede, equipamentos, reclamações e clientes a partir de instruções em linguagem natural.</li><li>O MJÖ treina e compara vários algoritmos e explica quais sinais determinam cada previsão.</li><li>Descreva a sua regra de custos ao MJÖ e obtenha uma camada de decisão personalizada que mostra a economia e a capacidade em cada ponto de corte.</li><li>O Champion–Challenger compara o modelo com a regra atual, e o scoring pode rodar na sua própria infraestrutura.</li></ul>')], 'FAQ': [('Que dados usa um modelo de previsão de falhas?', 'Sinais da rede e dos equipamentos, falhas e reclamações anteriores, a idade e o tipo do equipamento, e o histórico do cliente. Clima ou localização podem somar contexto.'), ('Como se usa a previsão de visitas improdutivas?', 'As visitas mais arriscadas são confirmadas primeiro, reagendadas ou recebem um horário que o cliente aceite, e os técnicos deixam de ir a casas vazias.'), ('Como se mede o resultado?', 'Comparando reclamações e visitas improdutivas entre o grupo gerido com o modelo e um grupo de controle parecido, com o mesmo número de intervenções.'), ('Só serve para banda larga fixa?', 'Não. A mesma abordagem se aplica a redes móveis, TV por assinatura, utilities e qualquer negócio com serviço de campo.')], 'MORE': [('modelo-de-propensao.html', 'Modelo de propensão'), ('matriz-de-confusao.html', 'Matriz de confusão'), ('curva-lift-modelo-preditivo.html', 'Lift e ganhos acumulados'), ('modelo-de-churn-clientes.html', 'Modelo de churn de clientes'), ('tutorials-pt.html', 'Tutoriais em vídeo')]}

CROSSSELL = {'FILE': 'modelo-de-venda-cruzada.html', 'TITLE': 'Modelo de venda cruzada: a quem oferecer o próximo produto (bancos, seguros, telecom)', 'DESC': 'Como construir um modelo de venda cruzada que encontre quem compra por causa da oferta e não quem compraria de qualquer jeito: vendas incrementais, exemplos de bancos, telecom, seguros e corretoras, e quantos clientes contatar.', 'H1': 'Modelo de venda cruzada: a quem oferecer o próximo produto', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 30 de novembro de 2026 · 8 min de leitura', 'MODIFIED': '2026-11-30', 'CRUMB': 'Modelo de venda cruzada', 'ABOUT': 'Modelos de venda cruzada e próxima melhor oferta', 'VIDEO': {'src': 'assets/use-cases/banking/04-venta-cruzada-activacion.pt.mp4', 'poster': 'assets/use-cases/banking/04-venta-cruzada-activacion-cover.pt.jpg', 'name': 'Venda cruzada com IA: a quem oferecer o próximo produto', 'cap': 'Vídeo do caso de uso: venda cruzada e ativação em bancos. Exemplo ilustrativo.'}, 'DEF': 'Um <strong>modelo de venda cruzada</strong> ordena os clientes atuais pela probabilidade de comprarem um produto adicional ao receber uma oferta, para que a mesma capacidade comercial gere mais vendas e mais valor por cliente. Os melhores modelos miram as vendas que a oferta <em>causa</em>, não clientes que comprariam de qualquer jeito.', 'SECTIONS': [('Responder não é comprar, e comprar nem sempre é efeito da oferta', '<p>Um modelo clássico de resposta encontra os clientes com maior probabilidade de comprar. Alguns comprariam sem nenhuma oferta, então contatá-los soma custo mas não vendas. Uma visão incremental distingue quatro grupos:</p><div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Grupo</th><th>Sem oferta</th><th>Com oferta</th><th>Vale contatar?</th></tr></thead><tbody><tr><td>Persuadível</td><td>Não compra</td><td>Compra</td><td>Sim: este é o ganho real</td></tr><tr><td>Certo</td><td>Compra</td><td>Compra</td><td>Não: a venda acontece de qualquer jeito</td></tr><tr><td>Perdido</td><td>Não compra</td><td>Não compra</td><td>Não</td></tr><tr><td>Não incomodar</td><td>Compra ou fica</td><td>Reage mal</td><td>Não</td></tr></tbody></table></div><p>Medir isso exige um grupo de controle que não receba a oferta.</p>'), ('Bancos: mais vendas causadas com os mesmos contatos', '<p>No exemplo ilustrativo do vídeo, com os mesmos contatos a campanha causa <strong>210 vendas por trimestre com a Thorcast contra 120 com o modelo atual</strong>, cerca de <strong>US$ 101.700 por ano</strong>.</p>'), ('Outros setores', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Setor</th><th>Exemplo do vídeo</th></tr></thead><tbody><tr><td>Telecom: próxima melhor oferta</td><td>Gini de 0,42 para 0,56; com as mesmas 187.500 ofertas, 1.350 upgrades de plano a mais</td></tr><tr><td>Seguros de vida e saúde</td><td>Exemplo simulado com 400 ofertas: 27 compras com a lista atual, 36 com a Thorcast com dados internos e 39 com dados enriquecidos</td></tr><tr><td>Corretoras de seguros</td><td>Com a mesma cota de 240.000 contatos, o modelo atual encontra 21.000 dos 48.000 clientes que compram um segundo seguro; a Thorcast encontra 25.000</td></tr></tbody></table></div><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/telco/04-siguiente-oferta-cover.pt.webp" src="assets/use-cases/telco/04-siguiente-oferta.pt.mp4" aria-label="Próxima melhor oferta em telecom" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Vídeo do caso de uso: próxima melhor oferta em telecom. Exemplo do vídeo.</figcaption></figure><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance/05-venta-cruzada-cover.pt.webp" src="assets/use-cases/insurance/05-venta-cruzada.pt.mp4" aria-label="Venda cruzada em seguros" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Vídeo do caso de uso: venda cruzada em seguros de vida e saúde. Exemplo simulado.</figcaption></figure><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance-brokers/02-venta-cruzada-vida-salud-cover.pt.webp" src="assets/use-cases/insurance-brokers/02-venta-cruzada-vida-salud.pt.mp4" aria-label="Corretoras de seguros: venda cruzada de vida e saúde" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Vídeo do caso de uso: venda cruzada de vida e saúde para corretoras. Exemplo do vídeo.</figcaption></figure>'), ('Quantos clientes contatar', '<p>Contate os clientes na ordem do score enquanto o valor esperado de mais um contato, probabilidade × margem por venda − custo de contato, for positivo, e dentro da capacidade da equipe ou do canal. Veja o termo <a href="modelo-de-propensao.html">modelo de propensão</a> para um exemplo resolvido.</p>'), ('Como a Thorcast.AI ajuda', '<ul><li>O MJÖ constrói e compara modelos de venda cruzada e de propensão, e explica os sinais por trás de cada score.</li><li>As camadas de decisão de venda cruzada (Cross sell) e de propensão de compra usam a sua margem por conversão, o custo por cliente contatado e a audiência anual para mostrar o retorno em cada ponto de corte e o ótimo, em 5, 10 ou 20 faixas de score.</li><li>Os dados alternativos a partir de um e-mail, telefone ou endereço somam sinais, como no exemplo de seguros, em que os dados enriquecidos elevaram as compras de 36 para 39.</li><li>O Champion–Challenger compara o modelo novo com a sua lista atual antes da campanha.</li></ul>')], 'FAQ': [('Qual a diferença entre venda cruzada e upsell?', 'A venda cruzada oferece um produto diferente; o upsell oferece uma versão melhor do que o cliente já tem, como um plano superior. Os mesmos modelos servem para os dois.'), ('O que é um modelo de próxima melhor oferta?', 'Um modelo, ou um conjunto de modelos, que escolhe qual produto oferecer a cada cliente, normalmente o de maior valor esperado.'), ('Como meço uma campanha de venda cruzada?', 'Contra um grupo de controle que não recebe a oferta: a diferença de compras é o efeito incremental.'), ('Preciso de muitos dados?', 'Você precisa de ofertas ou compras passadas e do histórico do cliente. O enriquecimento ajuda quando o histórico interno é escasso.')], 'MORE': [('modelo-de-propensao.html', 'Modelo de propensão'), ('valor-do-tempo-de-vida-do-cliente-cltv.html', 'Valor do tempo de vida do cliente (CLTV)'), ('curva-lift-modelo-preditivo.html', 'Lift e ganhos acumulados'), ('software-de-previsao-de-churn.html', 'Software de previsão de churn'), ('tutorials-pt.html', 'Tutoriais em vídeo')]}

PRICING = {'FILE': 'precificacao-de-seguros-custo-de-sinistros.html', 'TITLE': 'Precificação de seguros com IA: prever o custo de sinistros por apólice (prêmio puro)', 'DESC': 'Como as seguradoras usam machine learning para prever o custo esperado de sinistros de cada apólice ou cotação: frequência, severidade e prêmio puro, exemplos em seguro auto e saúde, e como passar do prêmio puro ao prêmio técnico.', 'H1': 'Precificação de seguros com IA: prever o custo de sinistros de cada apólice', 'TAG': 'GUIA', 'META': 'Thorcast.AI · Atualizado em 1 de dezembro de 2026 · 7 min de leitura', 'MODIFIED': '2026-12-01', 'CRUMB': 'Precificação e sinistralidade', 'ABOUT': 'Precificação de seguros, prêmio puro e previsão de sinistralidade', 'VIDEO': {'src': 'assets/use-cases/general-insurance/01-pricing-automotriz.pt.mp4', 'poster': 'assets/use-cases/general-insurance/01-pricing-automotriz-cover.pt.webp', 'name': 'Precificação de seguro auto com IA: custo de sinistros por cotação', 'cap': 'Vídeo do caso de uso: precificação de seguro auto. Exemplo do vídeo, sobre uma carteira de teste.'}, 'DEF': 'Um <strong>modelo de precificação de seguros</strong> prevê o custo anual esperado de sinistros de cada apólice ou cotação, o <strong>prêmio puro</strong> ou <strong>loss cost</strong>. A seguradora então soma despesas, comissões e margem para chegar ao prêmio técnico. Quanto melhor o prêmio puro separar os bons riscos dos ruins, menos um grupo subsidia o outro.', 'SECTIONS': [(None, '<p>Dois motoristas com a mesma tarifa nem sempre têm o mesmo risco. Quando a tarifa não os distingue, a seguradora cobra demais dos bons riscos, que vão para a concorrência, e de menos dos ruins, que ficam. O machine learning encontra a diferença em dados que a seguradora já tem.</p>'), ('Frequência, severidade e prêmio puro', '<div class="cmp-wrap"><table class="cmp-table"><thead><tr><th>Conceito</th><th>O que mede</th><th>Fórmula</th></tr></thead><tbody><tr><td>Frequência</td><td>Com que frequência ocorrem sinistros</td><td>Número de sinistros ÷ exposição</td></tr><tr><td>Severidade</td><td>Quanto custa cada sinistro</td><td>Custo de sinistros ÷ número de sinistros</td></tr><tr><td>Prêmio puro (loss cost)</td><td>Custo esperado de sinistros por unidade de exposição</td><td>Frequência × severidade = custo de sinistros ÷ exposição</td></tr></tbody></table></div><p>A <strong>exposição</strong> é o tempo em que cada apólice esteve vigente, normalmente em anos ou meses. Uma apólice coberta por três meses deve pesar menos que uma coberta por doze. A maioria das apólices não tem sinistros em um ano, então o alvo é quase todo zeros com alguns valores grandes; um objetivo <strong>Tweedie</strong> modela essa forma diretamente.</p>'), ('Exemplo 1: precificação de seguro auto', '<p>No exemplo do vídeo, sobre uma carteira de teste, o erro do custo esperado de sinistros por cotação cai <strong>de 4,5% para 2%</strong> com um modelo da Thorcast, e <strong>para 1%</strong> com dados enriquecidos. O preço final é sempre decidido pela seguradora.</p>'), ('Exemplo 2: previsão de sinistralidade em saúde', '<p>A mesma abordagem prevê os sinistros de uma carteira de saúde antes da renovação. Em um exemplo simulado, a previsão vigente erra em <strong>2,6%</strong>; a Thorcast reduz o erro para <strong>1,4% com dados internos</strong> e para <strong>0,8% com dados enriquecidos</strong>.</p><figure style="margin:8px 0 32px"><video controls preload="none" playsinline poster="assets/use-cases/insurance/02-siniestralidad-salud-cover.pt.webp" src="assets/use-cases/insurance/02-siniestralidad-salud.pt.mp4" aria-label="Previsão de sinistralidade em seguro saúde com IA" style="width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000"></video><figcaption class="src" style="margin-top:8px;font-size:13px;line-height:1.5;color:var(--text-gray)">Vídeo do caso de uso: previsão de sinistralidade em seguro saúde. Exemplo simulado.</figcaption></figure>'), ('Do prêmio puro ao prêmio técnico', '<p>O prêmio técnico carrega o prêmio puro com as despesas, as comissões e a margem:</p><p><strong>Prêmio técnico = prêmio puro ÷ (1 − carregamentos totais)</strong></p><p>Exemplo ilustrativo: com um prêmio puro de US$ 400 e carregamentos de 30%, o prêmio técnico é 400 ÷ 0,70 ≈ <strong>US$ 571</strong>. Depois, as decisões comerciais, a regulação e a concorrência definem o preço final.</p>'), ('Como revisar um modelo de precificação', '<ul><li><strong>Real versus previsto por decil:</strong> ordene as apólices pelo custo previsto e compare o custo real médio com a previsão média em cada decil, ponderando pela exposição. Um bom modelo deixa as duas linhas uma sobre a outra.</li><li><strong>Separação:</strong> os decis mais baratos e os mais caros devem diferir claramente em custo real; é isso que permite à tarifa premiar os bons riscos.</li><li><strong>Sem vazamento de dados:</strong> deixe de fora tudo o que só se conhece depois do sinistro, como reservas ou dados de liquidação.</li><li><strong>Estabilidade:</strong> revise o modelo em um período posterior, não só em uma amostra aleatória.</li></ul>'), ('Como a Thorcast.AI ajuda', '<ul><li>O subtipo de modelo de prêmio puro (loss cost) treina um regressor LightGBM com objetivo Tweedie, com uma coluna de exposição para que cada apólice pese pelo tempo em que esteve vigente.</li><li>A avaliação mostra o valor real versus o previsto por decil, ponderado pela exposição, que é a verificação de suficiência tarifária que os atuários usam.</li><li>A camada de decisão de prêmio técnico converte o prêmio puro previsto e os seus carregamentos no prêmio técnico, no índice combinado, na sinistralidade de equilíbrio e em uma tabela de faixas de tarifa.</li><li>O MJÖ explica quais variáveis determinam cada previsão e avisa sobre variáveis suspeitas, e os dados alternativos a partir de um e-mail, telefone ou endereço somam sinais, como nos dois exemplos.</li><li>O scoring pode rodar na sua própria infraestrutura, assim os dados podem ficar lá.</li></ul>')], 'FAQ': [('Qual a diferença entre prêmio puro e sinistralidade?', 'O prêmio puro é o custo esperado de sinistros por unidade de exposição, antes dos carregamentos. A sinistralidade (loss ratio) divide os sinistros pelo prêmio cobrado, então mede se o preço foi suficiente depois dos fatos.'), ('Por que modelar frequência e severidade separadamente?', 'Modelos separados mostram se um segmento é caro porque tem muitos sinistros ou porque cada sinistro é grande. Um único modelo Tweedie do prêmio puro é mais simples e, para precificação, costuma ser igualmente preciso.'), ('Que dados usa um modelo de precificação de seguros?', 'Dados da apólice e do segurado, do objeto segurado (veículo, plano de saúde, imóvel), o histórico de sinistros e a exposição. A localização e os dados alternativos somam contexto.'), ('O modelo define o preço?', 'Não. Ele prevê o custo esperado. A seguradora decide o preço, com os seus carregamentos, a sua estratégia comercial e a regulação de cada mercado.')], 'MORE': [('deteccao-de-fraude-machine-learning.html', 'Detecção de fraude com machine learning'), ('como-fazer-um-teste-champion-challenger.html', 'Como fazer um teste champion–challenger'), ('plataforma-de-automl.html', 'Plataforma de AutoML'), ('tutorials-pt.html', 'Tutoriais em vídeo')]}
