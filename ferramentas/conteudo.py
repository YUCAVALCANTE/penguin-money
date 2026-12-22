"""Conteúdo da ementa do Penguin.money, em português e inglês.

Fonte: GDD conceitual do Penguin.money, v1.0 (dezembro de 2026), no hub da Code Fauna (docs/gdd/penguin-money.md).
O GDD define os 14 mundos, a competência central de cada um e os quatro atos (descoberta, fundamentos,
investigação de falhas e entrega autônoma). As competências detalhadas e a missão de cada mundo são a leitura
do jogo sobre o GDD. A ordem 04 Credit / 05 Inflation segue a decisão do hub que trouxe o Penguin.money para
desenvolvimento (os 14 mundos estão jogáveis desde 22/12/2026; o MVP era Budget, Goals, Interest e Credit). Mudanças de currículo começam no GDD.
Cada mundo: (número, nome, tema curto, competências, missão do mundo), sempre (pt, en).
"""

ATOS = [
    {
        "no": ("Ato I", "Act I"), "nome": "Discover", "sub": ("Descobrir · o dinheiro do mês", "Discover · the month's money"),
        "meta": ("Enxergar para onde o dinheiro vai, planejar o mês e as metas, entender os juros e usar o crédito sem cair em armadilhas.",
                 "See where money goes, plan the month and goals, understand interest and use credit without falling into traps."),
        "mundos": [
            ("01", "Budget", ("Renda, despesas e orçamento", "Income, expenses and budget"),
             ("Renda líquida, despesas fixas e variáveis, necessidade e desejo, orçamento, regra 50/30/20, vazamentos e pagar-se primeiro.",
              "Take-home pay, fixed and variable expenses, needs and wants, budgeting, the 50/30/20 rule, leaks and paying yourself first."),
             ("Fechar o primeiro mês de Penguin em Porto Austral com reserva, sem cortar a vida inteira.",
              "Close Penguin's first month in Porto Austral with savings, without cutting out the whole of life.")),
            ("02", "Goals", ("Metas e reserva", "Goals and savings"),
             ("Meta com valor, prazo e aporte; ajustar metas que não cabem; imprevistos; reserva de emergência de 3 a 6 meses de gastos essenciais.",
              "Goals with an amount, deadline and contribution; adjusting goals that don't fit; surprise expenses; an emergency fund of 3 to 6 months of essential costs."),
             ("Planejar o curso de mergulho profissional e protegê-lo de um imprevisto.",
              "Plan the professional diving course and protect it from a surprise expense.")),
            ("03", "Interest", ("Juros simples e compostos", "Simple and compound interest"),
             ("Juros como preço do dinheiro no tempo, juros simples e compostos, regra do 72, aportes regulares, começar cedo, risco e retorno, sinais de golpe.",
              "Interest as the price of money over time, simple and compound interest, the rule of 72, regular deposits, starting early, risk and return, scam signs."),
             ("Prever o crescimento da reserva antes de ver a curva e vencer o “daqui a dez anos eu começo”.",
              "Predict the fund's growth before seeing the curve and beat “I'll start in ten years”.")),
            ("04", "Credit", ("Crédito, CET e endividamento", "Credit, APR and debt"),
             ("Custo total, custo efetivo total (CET), parcela × prazo, “sem juros” com juros embutidos, cartão, pagamento mínimo, rotativo e prioridade entre dívidas.",
              "Total cost, total effective cost (APR), payment × term, “interest-free” with built-in interest, credit cards, minimum payment, revolving credit and prioritising debts."),
             ("Comparar duas ofertas fictícias de crédito pelo custo total e decidir dentro do orçamento, sem indicar fornecedor real.",
              "Compare two fictional credit offers by total cost and decide within the budget, without naming a real provider.")),
        ],
        "checkpoint": ("Penguin recebe um aumento e, no mesmo mês, uma oferta de crédito “imperdível”. Você refaz o orçamento, decide quanto vai para a reserva e para a meta, e avalia a oferta pelo custo total. Não basta acertar a conta: é preciso explicar a escolha.",
                       "Penguin gets a raise and, the same month, an “unmissable” credit offer. You redo the budget, decide how much goes to savings and the goal, and assess the offer by total cost. Getting the maths right isn't enough: you have to explain the choice."),
        "mitos": [
            ("Parcela que cabe no bolso não quer dizer crédito barato.", "A payment that fits your pocket doesn't mean cheap credit."),
            ("Juros compostos não crescem em linha reta.", "Compound interest doesn't grow in a straight line."),
            ("Reserva de emergência não é para promoções.", "An emergency fund isn't for sales."),
            ("Orçamento não é proibir o lazer.", "A budget isn't banning fun."),
        ],
    },
    {
        "no": ("Ato II", "Act II"), "nome": "Foundations", "sub": ("Fundamentos · proteger o que foi construído", "Foundations · protect what you've built"),
        "meta": ("Entender a inflação, sair de dívidas com estratégia, proteger-se de riscos e golpes e escolher onde guardar a reserva.",
                 "Understand inflation, get out of debt strategically, protect yourself from risks and scams and choose where to keep savings."),
        "mundos": [
            ("05", "Inflation", ("Poder de compra e taxas reais", "Purchasing power and real rates"),
             ("Inflação, índices de preços, poder de compra, rendimento nominal e real, reajustes e cesta de consumo.",
              "Inflation, price indices, purchasing power, nominal and real returns, adjustments and the consumer basket."),
             ("Descobrir por que a caixinha rendeu, mas comprou menos peixe no mercado do porto.",
              "Find out why the savings pot grew but bought less fish at the harbour market.")),
            ("06", "Debt", ("Renegociação e prioridades", "Renegotiation and priorities"),
             ("Mapa das dívidas, métodos avalanche e bola de neve, portabilidade, renegociação, troca de dívida cara por barata e superendividamento.",
              "Debt map, avalanche and snowball methods, portability, renegotiation, swapping expensive debt for cheaper debt and over-indebtedness."),
             ("Montar o plano de saída das dívidas de Téo e negociar com os credores.",
              "Build Téo's way out of debt and negotiate with creditors.")),
            ("07", "Protection", ("Seguros, golpes e direitos", "Insurance, scams and rights"),
             ("Seguros e quando fazem sentido, golpes financeiros (pirâmide, falso atendente, Pix agendado), direitos do consumidor e canais oficiais.",
              "Insurance and when it makes sense, financial scams (pyramids, fake agents, payment fraud), consumer rights and official channels."),
             ("Investigar uma onda de golpes no cais e proteger os vizinhos.",
              "Investigate a wave of scams at the dock and protect the neighbours.")),
            ("08", "Saving", ("Poupança e liquidez", "Savings and liquidity"),
             ("Liquidez, segurança e rendimento; onde deixar a reserva; prazos de resgate; garantias e proteção de depósitos.",
              "Liquidity, safety and return; where to keep the fund; withdrawal terms; guarantees and deposit protection."),
             ("Escolher o lugar certo para cada dinheiro de Penguin: reserva, metas e longo prazo.",
              "Choose the right place for each of Penguin's money: fund, goals and long term.")),
        ],
        "checkpoint": ("Uma crise de preços atinge Porto Austral. Você ajusta o orçamento à inflação, organiza a saída das dívidas e protege a reserva, justificando cada escolha.",
                       "A price crisis hits Porto Austral. You adjust the budget to inflation, organise the way out of debt and protect the fund, justifying each choice."),
        "mitos": [
            ("Rendimento nominal não é ganho real.", "A nominal return isn't a real gain."),
            ("Dívida maior não é sempre a mais cara.", "The biggest debt isn't always the most expensive."),
        ],
    },
    {
        "no": ("Ato III", "Act III"), "nome": "Investigate", "sub": ("Investigar · regras, riscos e países", "Investigate · rules, risks and countries"),
        "meta": ("Entender risco e retorno, os instrumentos do Brasil e de outros países, e os impostos, sempre com fontes datadas e cenários separados por país.",
                 "Understand risk and return, the instruments of Brazil and other countries, and taxes, always with dated sources and scenarios separated by country."),
        "mundos": [
            ("09", "Investment", ("Risco, retorno e diversificação", "Risk, return and diversification"),
             ("Renda fixa e variável, risco e retorno, volatilidade, diversificação, prazo e perfil, custos e taxas.",
              "Fixed and variable income, risk and return, volatility, diversification, time horizon and profile, costs and fees."),
             ("Montar uma carteira fictícia diversificada para os objetivos de Penguin.",
              "Build a diversified fictional portfolio for Penguin's goals.")),
            ("10", "Brazil", ("Selic, CDI, títulos, FGTS e previdência", "Selic, CDI, bonds, FGTS and pension"),
             ("Selic, CDI, Tesouro Direto, CDB, poupança, FGTS, INSS e previdência privada, com fontes oficiais e data de vigência.",
              "Selic, CDI, Treasury bonds, CDBs, savings accounts, FGTS, INSS and private pensions, with official sources and effective dates.")
             , ("Comparar o cenário brasileiro com o de Porto Austral, com dados datados.", "Compare the Brazilian scenario with Porto Austral's, with dated data.")),
            ("11", "Global", ("Instrumentos, moedas e regras internacionais", "Instruments, currencies and international rules"),
             ("Câmbio, moedas, instrumentos comuns em outros países, APR, contas de aposentadoria e cuidados com remessas.",
              "Exchange rates, currencies, common instruments in other countries, APR, retirement accounts and care with remittances."),
             ("Planejar a temporada de trabalho de Penguin num porto estrangeiro.", "Plan Penguin's work season at a foreign port.")),
            ("12", "Tax", ("Tributação e vigência", "Taxes and validity"),
             ("Imposto sobre renda e investimentos, declaração, deduções, come-cotas e como checar se uma regra ainda vale.",
              "Tax on income and investments, filing, deductions, periodic fund taxation and how to check whether a rule still applies."),
             ("Preparar a primeira declaração de Penguin com as regras vigentes.", "Prepare Penguin's first tax return with the rules in force.")),
        ],
        "checkpoint": ("Penguin recebe três propostas de investimento, uma delas com promessa de retorno alto. Você compara risco, custo, imposto e prazo, com fontes datadas, e explica qual cabe nos objetivos.",
                       "Penguin receives three investment proposals, one promising high returns. You compare risk, cost, tax and term, with dated sources, and explain which fits the goals."),
        "mitos": [
            ("Retorno alto sem risco não existe.", "High returns without risk don't exist."),
            ("Regra de imposto muda: confira a vigência.", "Tax rules change: check they're still in force."),
        ],
    },
    {
        "no": ("Ato IV", "Act IV"), "nome": "Deliver", "sub": ("Entregar · o plano de vida", "Deliver · the life plan"),
        "meta": ("Planejar o longo prazo e montar, com autonomia, um plano financeiro completo.",
                 "Plan for the long term and build, independently, a complete financial plan."),
        "mundos": [
            ("13", "Retirement", ("Planejamento previdenciário", "Retirement planning"),
             ("Previdência pública e privada, quanto acumular, taxa de retirada, longevidade e revisão do plano.",
              "Public and private pensions, how much to build up, withdrawal rate, longevity and reviewing the plan."),
             ("Desenhar a aposentadoria de Penguin e testar o plano contra imprevistos.", "Design Penguin's retirement and test the plan against surprises.")),
            ("14", "Decisions", ("Comportamento, cenários e projeto final", "Behaviour, scenarios and final project"),
             ("Vieses de comportamento, cenários otimista e pessimista, decisões em família e o projeto final.",
              "Behavioural biases, optimistic and pessimistic scenarios, family decisions and the final project."),
             ("Projeto final: um plano financeiro fictício de 12 meses, com orçamento, imprevistos, metas, cenários e fontes datadas.",
              "Final project: a fictional 12-month financial plan, with budget, surprises, goals, scenarios and dated sources.")),
        ],
        "checkpoint": ("Projeto final avaliado pela rubrica: reconhecer, aplicar, transferir e avaliar.", "Final project assessed by the rubric: recognise, apply, transfer and evaluate."),
        "mitos": [],
    },
]

CICLO = [
    (("Observar", "Observe"), ("Ler a situação de Penguin: renda, contas, oferta, prazo.", "Read Penguin's situation: income, bills, offer, deadline.")),
    (("Prever", "Predict"), ("Escolher um palpite e dizer o quanto tem certeza, antes de ver.", "Pick a guess and say how sure you are, before seeing.")),
    (("Experimentar", "Experiment"), ("Mexer no laboratório: orçamento, meta, juros, crédito, dívida.", "Use the lab: budget, goal, interest, credit, debt.")),
    (("Interpretar", "Interpret"), ("Explicar o que aconteceu e por quê.", "Explain what happened and why.")),
    (("Transferir", "Transfer"), ("Resolver uma situação nova, de outra pessoa.", "Solve a new situation, for someone else.")),
]

PERSONAGENS = [
    ("penguin", "Penguin", ("Pinguim recém-chegado a Porto Austral", "A penguin newly arrived in Porto Austral"),
     ("Mergulhador assistente no estaleiro do cais. Vive cada etapa da vida financeira com você: primeiro salário, metas, imprevistos e crédito. Orienta sem resolver por você.",
      "Assistant diver at the dockyard. Lives each stage of financial life with you: first paycheck, goals, surprises and credit. Guides without solving it for you.")),
    ("nara", "Nara", ("Atendente da Cooperativa do Porto", "Harbour Cooperative adviser"),
     ("Explica orçamento, juros e crédito com contas na mesa. Nunca indica empresa real nem dá recomendação pessoal.",
      "Explains budgets, interest and credit with the numbers on the table. Never names a real company or gives personal advice.")),
    ("teo", "Téo", ("Vizinho de andar, consertador de redes", "Next-door neighbour, net mender"),
     ("Autônomo, com renda que varia de mês para mês. Traz as situações novas: outra renda, outra dívida, outra tentação.",
      "Self-employed, with income that varies month to month. Brings the new situations: another income, another debt, another temptation.")),
]

NIVEIS = [
    (("Reconhecer", "Recognise"), ("Identifica o conceito correto e distingue exemplos de contraexemplos.", "Identifies the right concept and tells examples from counterexamples.")),
    (("Aplicar", "Apply"), ("Resolve um problema guiado e verifica o resultado.", "Solves a guided problem and checks the result.")),
    (("Transferir", "Transfer"), ("Resolve situação inédita com critérios explícitos.", "Solves a new situation with explicit criteria.")),
    (("Avaliar", "Evaluate"), ("Justifica escolhas, limitações, evidências e alternativas.", "Justifies choices, limitations, evidence and alternatives.")),
]

FRONTEIRAS = [
    ("nautilus-math", "Nautilus.math", ("Porcentagem, razão e funções exponenciais. O Penguin.money usa essa matemática em decisões de dinheiro.",
                                        "Percentages, ratios and exponential functions. Penguin.money uses that maths in money decisions.")),
    ("finch-stat", "Finch.stat", ("Variação, incerteza e evidência. O Penguin.money aplica a ideia de risco às escolhas financeiras.",
                                  "Variation, uncertainty and evidence. Penguin.money applies the idea of risk to financial choices.")),
    ("coral-py", "Coral.py", ("Programar em Python. No Penguin.money não é preciso programar: as contas acontecem no laboratório.",
                              "Programming in Python. Penguin.money needs no coding: the maths happens in the lab.")),
]

REFERENCIAS = [
    ("https://www.bcb.gov.br/cidadaniafinanceira", "Banco Central do Brasil · Cidadania Financeira"),
    ("https://www.gov.br/cvm/", "Comissão de Valores Mobiliários (CVM)"),
    ("https://www.gov.br/receitafederal/", "Receita Federal do Brasil"),
    ("https://www.oecd.org/", "OECD · International Network on Financial Education"),
    ("https://www.consumerfinance.gov/", "Consumer Financial Protection Bureau (EUA)"),
]
