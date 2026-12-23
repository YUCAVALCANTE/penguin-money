"""Penguin.money · Ato IV, Deliver: mundos 13 Retirement e 14 Decisions, com o projeto final.

O projeto final (última missão) é o plano financeiro fictício de 12 meses que o GDD pede: orçamento, imprevistos,
metas, cenários e fontes datadas, avaliado pela rubrica de quatro níveis (Reconhecer, Aplicar, Transferir, Avaliar).
Valores em austrais (₳), nada aqui é recomendação pessoal.
"""
from base_missoes import P, op, termo, item, seo

# ===================================================================================================
# MUNDO 13 · RETIREMENT (valores "reais", já descontada a inflação)
# Penguin quer ₳ 3.000 por mês aposentado; a previdência pública do porto paga ₳ 1.800 → falta ₳ 1.200/mês = ₳ 14.400/ano.
# Taxa de retirada de 4% ao ano → montante de ₳ 360.000. A 5% real ao ano por 35 anos: ₳ 4.000 por ano → ₳ 361.281.
# Começando 10 anos depois (25 anos): ≈ ₳ 7.543 por ano. Cenários com ₳ 4.000 por ano: 3% → ₳ 241.848; 7% → ₳ 552.948.
# ===================================================================================================
juntar = {
    "id": "quanto-juntar", "mundo": "13", "quem": "nara",
    "titulo": P("Quanto juntar", "How much to build up"),
    "seo": seo("quanto-juntar-para-a-aposentadoria-taxa-de-retirada",
               "Quanto juntar para a aposentadoria: taxa de retirada e aportes (aula grátis)", "How much to save for retirement: withdrawal rate and contributions (free lesson)",
               "Calcule quanto juntar para complementar a previdência pública, use a taxa de retirada e descubra o aporte anual que chega lá, num simulador. Aula grátis, sem recomendação.",
               "Work out how much to build up to top up the public pension, use the withdrawal rate and find the yearly contribution that gets there, in a simulator. Free lesson, no advice."),
    "abertura": P("Num domingo de mar calmo, Penguin pergunta a Nara uma coisa que nunca tinha pensado: \"e quando eu não puder mais mergulhar?\". Os dois sentam no cais com uma folha em branco: **quanto Penguin precisa juntar, e quanto por ano?**",
                  "On a calm-sea Sunday, Penguin asks Nara something he'd never thought about: \"and when I can't dive any more?\". The two sit on the dock with a blank sheet: **how much does Penguin need to build up, and how much a year?**"),
    "licao": {
        "ideia": [
            P("A aposentadoria costuma ter duas partes: a **previdência pública** (o porto paga uma renda a quem contribuiu) e o que você **juntou** por conta própria. O plano começa pela diferença: quanto falta por mês além da pública.",
              "Retirement usually has two parts: the **public pension** (the harbour pays an income to those who contributed) and what you **built up** yourself. The plan starts with the gap: how much is missing each month beyond the public one."),
            P("Uma regra de bolso é a **taxa de retirada**: tirar uns **4% ao ano** do montante, para ele durar décadas. Então o montante ≈ o que falta por ano ÷ 0,04. Faça as contas em valores de hoje (descontada a inflação) e use rendimento **real**.",
              "A rule of thumb is the **withdrawal rate**: taking about **4% a year** from the pot, so it lasts decades. So the pot ≈ the yearly gap ÷ 0.04. Do the sums in today's money (net of inflation) and use the **real** return."),
        ],
        "termos": [
            termo("Previdência pública", "Public pension", "Renda paga pelo sistema oficial a quem contribuiu, segundo regras de idade e tempo.", "Income paid by the official system to those who contributed, under age and time rules.",
                  "A previdência do porto pagaria ₳ 1.800 por mês a Penguin.", "The harbour pension would pay Penguin ₳ 1,800 a month."),
            termo("Taxa de retirada", "Withdrawal rate", "Quanto do montante você tira por ano na aposentadoria. Quanto menor, mais tempo o dinheiro dura.", "How much of the pot you take each year in retirement. The lower it is, the longer the money lasts.",
                  "4% de ₳ 360.000 = ₳ 14.400 por ano.", "4% of ₳ 360,000 = ₳ 14,400 a year."),
            termo("Valor real", "Real value", "Valor em dinheiro de hoje, já descontada a inflação. Permite planejar décadas sem se enganar com números inflados.", "An amount in today's money, net of inflation. It lets you plan decades without being fooled by inflated numbers.",
                  "₳ 3.000 por mês \"de hoje\", daqui a 35 anos.", "₳ 3,000 a month \"in today's money\", 35 years from now."),
        ],
        "exemplo": {
            "contexto": P("Téo quer ₳ 2.500 por mês aposentado e terá ₳ 1.500 da previdência pública.", "Téo wants ₳ 2,500 a month in retirement and will get ₳ 1,500 from the public pension."),
            "passos": [P("Falta por mês: 2.500 − 1.500 = ₳ 1.000. Por ano: **₳ 12.000**.", "Monthly gap: 2,500 − 1,500 = ₳ 1,000. Per year: **₳ 12,000**."),
                       P("Montante com retirada de 4%: 12.000 ÷ 0,04 = **₳ 300.000**.", "Pot at a 4% withdrawal: 12,000 ÷ 0.04 = **₳ 300,000**.")],
            "conclusao": P("A conta é aproximada e precisa ser revista ao longo da vida, mas dá um alvo para começar.", "The sum is approximate and must be revisited through life, but it gives a target to start with."),
        },
        "confira": {
            "pergunta": P("Com taxa de retirada de 4%, quem precisa tirar ₳ 8.000 por ano precisa de um montante de…", "At a 4% withdrawal rate, someone who needs to take ₳ 8,000 a year needs a pot of…"),
            "opcoes": [op("₳ 32.000", "₳ 32,000", False, "Isso seria multiplicar por 4. Divida por 0,04.", "That would be multiplying by 4. Divide by 0.04."),
                       op("₳ 200.000", "₳ 200,000", True, "8.000 ÷ 0,04 = 200.000.", "8,000 ÷ 0.04 = 200,000."),
                       op("₳ 80.000", "₳ 80,000", False, "Daria 10% ao ano de retirada: alto demais.", "That would be a 10% yearly withdrawal: too high.")],
        },
    },
    "etapas": [
        {
            "quem": "penguin",
            "pergunta": [P("Quero **₳ 3.000 por mês** (em dinheiro de hoje) quando me aposentar. A previdência do porto deve pagar **₳ 1.800**.", "I want **₳ 3,000 a month** (in today's money) when I retire. The harbour pension should pay **₳ 1,800**.")],
            "resposta": {"tipo": "numero", "pergunta": P("Com taxa de retirada de 4% ao ano, que montante Penguin precisa juntar?", "At a 4% yearly withdrawal rate, what pot does Penguin need to build?"), "valor": 360000, "tol": 1, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 14400, "fb": P("Esse é quanto falta por ano. O montante é isso ÷ 0,04.", "That's the yearly gap. The pot is that ÷ 0.04.")},
                                   {"valor": 30000, "fb": P("Você usou só a diferença de um mês. Passe para o ano (× 12) e divida por 0,04.", "You used just one month's gap. Make it yearly (× 12) and divide by 0.04.")},
                                   {"valor": 900000, "fb": P("Você usou os ₳ 3.000 inteiros. A previdência pública já cobre ₳ 1.800.", "You used the full ₳ 3,000. The public pension already covers ₳ 1,800.")}]},
            "pistas": [P("Falta por mês = 3.000 − 1.800. Depois × 12.", "Monthly gap = 3,000 − 1,800. Then × 12."),
                       P("Montante = falta por ano ÷ 0,04.", "Pot = yearly gap ÷ 0.04."),
                       P("Exemplo resolvido: 1.200 × 12 = 14.400; 14.400 ÷ 0,04 = ₳ 360.000.", "Worked example: 1,200 × 12 = 14,400; 14,400 ÷ 0.04 = ₳ 360,000.")],
            "regra": P("Montante ≈ (renda desejada − previdência pública) por ano ÷ taxa de retirada.", "Pot ≈ (desired income − public pension) per year ÷ withdrawal rate."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Penguin tem **35 anos** até a aposentadoria. Suponha um rendimento **real** de **5% ao ano**. Quanto ele precisa guardar por ano?", "Penguin has **35 years** until retirement. Assume a **real** return of **5% a year**. How much does he need to save a year?")],
            "bancada": {"tipo": "juros", "titulo": P("Rumo aos ₳ 360 mil", "Towards ₳ 360k"), "taxa": 0.05, "periodos": 35, "principal": 0, "aporte": 2000, "controles": ["aporte"], "limites": {"aporte": [0, 8000, 100]}, "mostrarDepositado": True,
                        "series": [{"nome": P("Saldo com rendimento real de 5%", "Balance at a 5% real return"), "tipo": "composto"}],
                        "instrucao": P("Ajuste o depósito por ano até o saldo final passar de **₳ 360.000**.", "Adjust the yearly deposit until the final balance passes **₳ 360,000**."),
                        "meta": {"condicoes": [{"stat": "final", "op": ">=", "valor": 360000}]}, "solucao": {"aporte": 4000}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Dos ₳ 360 mil, quanto Penguin depositou do próprio bolso?", "Of the ₳ 360k, how much did Penguin deposit out of pocket?"), "opcoes": [
                op("₳ 140.000", "₳ 140,000", True, "₳ 4.000 × 35 = ₳ 140.000. Os outros ₳ 220 mil vieram do rendimento ao longo de 35 anos.", "₳ 4,000 × 35 = ₳ 140,000. The other ₳ 220k came from returns over 35 years."),
                op("₳ 360.000", "₳ 360,000", False, "Olhe a linha \"Depositado\": os juros fizeram a maior parte.", "Look at the \"Deposited\" line: interest did most of it."),
                op("₳ 4.000", "₳ 4,000", False, "Isso é um ano só.", "That's just one year."),
            ]},
            "pistas": [P("Arraste o depósito por ano e olhe o saldo final.", "Drag the yearly deposit and watch the final balance."),
                       P("Sem rendimento, seriam 360.000 ÷ 35 ≈ ₳ 10.300 por ano. Com 35 anos de juros, bem menos.", "With no return, it'd be 360,000 ÷ 35 ≈ ₳ 10,300 a year. With 35 years of interest, much less."),
                       P("Exemplo resolvido: ₳ 4.000 por ano (uns ₳ 333 por mês) chegam a ₳ 361.281 em 35 anos.", "Worked example: ₳ 4,000 a year (about ₳ 333 a month) reaches ₳ 361,281 in 35 years.")],
            "regra": P("No longo prazo, o rendimento faz a maior parte do montante; o aporte regular é o que põe o motor para andar.", "Over the long run, returns build most of the pot; the regular deposit is what gets the engine going."),
        },
        {
            "quem": "teo",
            "pergunta": [P("E se Penguin deixar para começar **daqui a 10 anos**, com 25 anos pela frente, mesmo rendimento?", "And if Penguin waits **10 years** to start, with 25 years ahead, same return?")],
            "previsao": {"pergunta": P("O aporte por ano necessário fica…", "The yearly deposit needed becomes…"),
                         "opcoes": [P("uns 30% maior (10 anos a menos de 35)", "about 30% higher (10 years fewer out of 35)"), P("quase o dobro", "almost double"), P("igual", "the same")], "certa": 1,
                         "explica": P("Cerca de ₳ 7.543 por ano contra ₳ 4.000: quase o dobro. Os anos que se perdem são os que mais renderiam.", "About ₳ 7,543 a year against ₳ 4,000: almost double. The years lost are the ones that would have earned most.")},
            "resposta": {"tipo": "escolha", "pergunta": P("Por que adiar 10 anos quase dobra o esforço?", "Why does a 10-year delay almost double the effort?"), "opcoes": [
                op("Porque a taxa de juros cai com a idade", "Because the interest rate falls with age", False, "A taxa é a mesma nos dois casos.", "The rate is the same in both cases."),
                op("Porque o dinheiro dos primeiros anos é o que fica mais tempo rendendo juros sobre juros", "Because the early years' money is what earns compound interest for longest", True, "Isso: é a lição do mundo 03 aplicada à vida inteira.", "Right: it's world 03's lesson applied to a whole life."),
                op("Porque a previdência pública diminui a cada ano que a pessoa demora para começar a juntar", "Because the public pension shrinks for every year a person waits before starting to save", False, "A pública não muda neste caso.", "The public pension doesn't change here."),
            ]},
            "pistas": [P("Lembre a aposta de Penguin e Téo no mundo 03.", "Remember Penguin and Téo's bet in world 03."),
                       P("Quantos anos o primeiro depósito rende em cada caso?", "How many years does the first deposit grow in each case?"),
                       P("Exemplo resolvido: 360.000 × 0,05 ÷ (1,05²⁵ − 1) ≈ ₳ 7.543 por ano, contra ₳ 4.000 começando agora.", "Worked example: 360,000 × 0.05 ÷ (1.05²⁵ − 1) ≈ ₳ 7,543 a year, against ₳ 4,000 starting now.")],
            "regra": P("Para a aposentadoria, tempo vale mais que esforço: começar cedo deixa o aporte leve.", "For retirement, time beats effort: starting early keeps the deposit light."),
        },
    ],
    "transferencia": {
        "quem": "nara",
        "pergunta": [P("Um aposentado do cais tem ₳ 360.000 rendendo **4% real ao ano**, mas tira **₳ 28.800 por ano** (8%), o dobro da regra.", "A retired dock worker has ₳ 360,000 earning **4% real a year**, but takes **₳ 28,800 a year** (8%), double the rule.")],
        "resposta": {"tipo": "escolha", "pergunta": P("O que tende a acontecer com o montante dele?", "What tends to happen to his pot?"), "opcoes": [
            op("Dura para sempre, porque rende 4%", "It lasts forever, because it earns 4%", False, "Ele tira mais do que rende: o saldo cai todo ano.", "He takes more than it earns: the balance falls every year."),
            op("Acaba em uns 18 anos", "It runs out in about 18 years", True, "Isso: tirando 8% com rendimento de 4%, o saldo encolhe cada vez mais rápido.", "Right: taking 8% with a 4% return, the balance shrinks faster and faster."),
            op("Dobra em 18 anos", "It doubles in 18 years", False, "A regra do 72 vale para quem não tira nada.", "The rule of 72 is for someone who takes nothing out."),
        ]},
        "pistas": [P("Compare o que rende por ano (4% de 360 mil) com o que ele tira.", "Compare what it earns a year (4% of 360k) with what he takes."),
                   P("₳ 14.400 de rendimento contra ₳ 28.800 de retirada no primeiro ano.", "₳ 14,400 of return against ₳ 28,800 withdrawn in year one."),
                   P("Exemplo resolvido: o saldo cai ₳ 14.400 já no 1º ano, e a queda acelera porque cada vez rende menos. Acaba em uns 18 anos.", "Worked example: the balance drops ₳ 14,400 in year 1, and the fall speeds up as it earns less each time. It runs out in about 18 years.")],
        "regra": P("Retirada acima do rendimento consome o montante; a taxa de retirada precisa caber na longevidade.", "Withdrawing above the return eats the pot; the withdrawal rate must fit your lifespan."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("Por que planejar a aposentadoria em valores \"de hoje\" e com rendimento real?", "Why plan retirement in \"today's money\" and with a real return?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Para os números parecerem maiores", "To make the numbers look bigger", False, "É o contrário: tira a ilusão dos números inflados.", "The opposite: it removes the illusion of inflated numbers."),
                     op("Para não se enganar com a inflação de décadas", "So as not to be fooled by decades of inflation", True, "Isso: ₳ 3.000 \"de hoje\" é poder de compra, não um número.", "Right: ₳ 3,000 \"in today's money\" is purchasing power, not a number."),
                     op("Porque a inflação acaba na aposentadoria", "Because inflation stops at retirement", False, "Ela continua.", "It goes on.")]}}],
    "diario": P("Aposentadoria = previdência pública + o que você juntou. Montante ≈ (renda desejada − pública) por ano ÷ taxa de retirada (uns 4%). Use valores de hoje e rendimento real. Começar cedo deixa o aporte leve; adiar 10 anos quase dobra o esforço. Retirada acima do rendimento consome o montante.",
                "Retirement = public pension + what you built up. Pot ≈ (desired income − public) per year ÷ withdrawal rate (about 4%). Use today's money and real returns. Starting early keeps the deposit light; a 10-year delay almost doubles the effort. Withdrawing above the return eats the pot."),
}

resiste = {
    "id": "o-plano-resiste", "mundo": "13", "quem": "nara",
    "titulo": P("O plano resiste?", "Does the plan hold up?"),
    "seo": seo("testar-o-plano-de-aposentadoria-cenarios-e-longevidade",
               "Testar o plano de aposentadoria: cenários, longevidade e revisão (aula grátis)", "Stress-test a retirement plan: scenarios, longevity and review (free lesson)",
               "Teste um plano de aposentadoria contra rendimentos menores e uma vida mais longa, e saiba quando revisar o plano. Aula grátis de educação financeira, com simulador.",
               "Test a retirement plan against lower returns and a longer life, and learn when to review the plan. Free personal finance lesson, with a simulator."),
    "abertura": P("O plano de Penguin parece perfeito no papel: ₳ 4.000 por ano, 5% real, ₳ 360 mil em 35 anos. Nara puxa uma régua: **\"e se o mar não ajudar?\"**. Um bom plano precisa aguentar cenários piores.",
                  "Penguin's plan looks perfect on paper: ₳ 4,000 a year, 5% real, ₳ 360k in 35 years. Nara pulls out a ruler: **\"and if the sea doesn't help?\"**. A good plan has to survive worse scenarios."),
    "licao": {
        "ideia": [
            P("Planos de longo prazo dependem de suposições: rendimento, inflação, quanto tempo a pessoa vai viver. Testar o plano em **cenários** (pessimista, base, otimista) mostra o quanto ele é frágil.",
              "Long-term plans depend on assumptions: return, inflation, how long the person will live. Testing the plan under **scenarios** (pessimistic, base, optimistic) shows how fragile it is."),
            P("Um plano não é feito uma vez só: ele é **revisado** quando a vida muda (renda, família, regras). Mas não a cada notícia: reagir a cada queda do mercado costuma piorar o resultado.",
              "A plan isn't made once: it's **reviewed** when life changes (income, family, rules). But not at every headline: reacting to every market drop usually makes the result worse."),
        ],
        "termos": [
            termo("Cenário", "Scenario", "Uma versão do futuro com suposições diferentes: pessimista, base ou otimista.", "A version of the future with different assumptions: pessimistic, base or optimistic.",
                  "Rendimento real de 3%, 5% ou 7% ao ano.", "A real return of 3%, 5% or 7% a year."),
            termo("Longevidade", "Longevity", "Quanto tempo a pessoa vive depois de se aposentar. Viver mais é bom, e pede dinheiro por mais tempo.", "How long a person lives after retiring. Living longer is good, and it needs money for longer.",
                  "Aposentar aos 65 e viver até os 95: 30 anos de retirada.", "Retire at 65 and live to 95: 30 years of withdrawals."),
            termo("Revisão do plano", "Plan review", "Refazer as contas quando algo importante muda: renda, família, regras, metas.", "Redoing the sums when something important changes: income, family, rules, goals.",
                  "Uma vez por ano, e em toda mudança grande de vida.", "Once a year, and at every big life change."),
        ],
        "exemplo": {
            "contexto": P("Um plano conta com 6% ao ano e chega a ₳ 200.000. Num cenário de 4%, chega a ₳ 140.000.", "A plan counts on 6% a year and reaches ₳ 200,000. In a 4% scenario, it reaches ₳ 140,000."),
            "passos": [P("Diferença: ₳ 60.000, **30% a menos**.", "Difference: ₳ 60,000, **30% less**."),
                       P("Para se proteger: aportar um pouco mais, trabalhar um pouco mais ou aceitar uma renda menor, decidido com antecedência.", "To protect yourself: deposit a little more, work a little longer or accept a lower income, decided in advance.")],
            "conclusao": P("Plano robusto é o que ainda funciona, de algum jeito, no cenário pessimista.", "A robust plan is one that still works, somehow, in the pessimistic scenario."),
        },
        "confira": {
            "pergunta": P("O mercado caiu 10% numa semana. Para um plano de aposentadoria de 30 anos, o mais sensato é…", "The market fell 10% in a week. For a 30-year retirement plan, the most sensible thing is…"),
            "opcoes": [op("Vender tudo antes que caia mais e voltar quando acalmar", "Sell everything before it falls further, and return when it calms", False, "Vender na baixa transforma queda temporária em perda real.", "Selling at the bottom turns a temporary drop into a real loss."),
                       op("Manter o plano; revisar só se algo da vida mudou", "Keep the plan; review only if something in life changed", True, "Isso: quedas fazem parte do cenário de longo prazo.", "Right: drops are part of the long-term scenario."),
                       op("Parar de aportar até subir", "Stop depositing until it rises", False, "Parar os aportes atrasa o plano justo quando os preços estão baixos.", "Stopping deposits delays the plan just when prices are low.")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("O mesmo aporte de **₳ 4.000 por ano** por **35 anos**, em três cenários de rendimento real: **3%**, **5%** e **7%** ao ano.", "The same **₳ 4,000 a year** deposit for **35 years**, under three real-return scenarios: **3%**, **5%** and **7%** a year.")],
            "previsao": {"pergunta": P("No cenário pessimista (3%), o montante fica…", "In the pessimistic scenario (3%), the pot ends up…"),
                         "opcoes": [P("perto dos ₳ 360 mil", "close to ₳ 360k"), P("uns 2/3 da meta", "about 2/3 of the target"), P("quase zero", "almost zero")], "certa": 1,
                         "explica": P("₳ 241.848: dois terços da meta. Não é desastre, mas pede um plano B decidido antes.", "₳ 241,848: two thirds of the target. Not a disaster, but it calls for a plan B decided in advance.")},
            "bancada": {"tipo": "juros", "titulo": P("O plano em três cenários", "The plan under three scenarios"), "taxa": 0.03, "periodos": 35, "principal": 0, "aporte": 4000, "controles": [],
                        "series": [{"nome": P("Pessimista (3% real)", "Pessimistic (3% real)"), "tipo": "composto"}, {"nome": P("Base (5% real)", "Base (5% real)"), "tipo": "composto", "taxa": 0.05}, {"nome": P("Otimista (7% real)", "Optimistic (7% real)"), "tipo": "composto", "taxa": 0.07}],
                        "instrucao": P("Compare as três linhas com a meta de ₳ 360.000.", "Compare the three lines with the ₳ 360,000 target.")},
            "resposta": {"tipo": "escolha", "pergunta": P("Quanto falta para a meta no cenário pessimista?", "How far short of the target is the pessimistic scenario?"), "opcoes": [
                op("Uns ₳ 118 mil", "About ₳ 118k", True, "360.000 − 241.848 ≈ 118.152.", "360,000 − 241,848 ≈ 118,152."),
                op("Nada: o plano é o mesmo", "Nothing: the plan is the same", False, "O plano é o mesmo, o mar não.", "The plan is the same, the sea isn't."),
                op("Uns ₳ 193 mil", "About ₳ 193k", False, "Essa é a sobra do otimista (552.948 − 360.000).", "That's the optimistic scenario's surplus (552,948 − 360,000)."),
            ]},
            "pistas": [P("O painel mostra o saldo final de cada cenário.", "The panel shows each scenario's final balance."),
                       P("Meta − saldo do pessimista.", "Target − pessimistic balance."),
                       P("Exemplo resolvido: 360.000 − 241.848 = ₳ 118.152 a menos.", "Worked example: 360,000 − 241,848 = ₳ 118,152 short.")],
            "concluir": P("Uma saída para o pessimista: subir o aporte quando a renda subir, ou trabalhar alguns anos a mais.", "One way out of the pessimistic case: raise the deposit when income rises, or work a few more years."),
            "regra": P("Teste o plano no cenário pessimista e decida o plano B antes de precisar.", "Test the plan in the pessimistic scenario and decide plan B before you need it."),
        },
        {
            "quem": "penguin",
            "pergunta": [P("E se o dinheiro **não render nada** depois que eu me aposentar? Tenho ₳ 360.000 e tiro **₳ 14.400 por ano**.", "And if the money **earns nothing** after I retire? I have ₳ 360,000 and take **₳ 14,400 a year**.")],
            "resposta": {"tipo": "numero", "pergunta": P("Por quantos anos o dinheiro dura, sem rendimento nenhum?", "For how many years does the money last, with no return at all?"), "valor": 25, "tol": 0, "unidade": P("anos", "years"), "casas": 0,
                         "erros": [{"valor": 250, "fb": P("Confira a divisão: 360.000 ÷ 14.400.", "Check the division: 360,000 ÷ 14,400.")}]},
            "pistas": [P("Sem rendimento, é só dividir o montante pela retirada por ano.", "With no return, just divide the pot by the yearly withdrawal."),
                       P("360.000 ÷ 14.400 = ?", "360,000 ÷ 14,400 = ?"),
                       P("Exemplo resolvido: 25 anos. Aposentando aos 65, dura até os 90 mesmo sem render; com rendimento real de 4%, dura bem mais.", "Worked example: 25 years. Retiring at 65, it lasts until 90 even with no return; with a 4% real return, it lasts much longer.")],
            "regra": P("Teste a longevidade: quantos anos o montante dura se render pouco ou nada?", "Test longevity: how many years does the pot last if it earns little or nothing?"),
        },
        {
            "quem": "nara",
            "pergunta": [P("Quando Penguin deve refazer as contas do plano? Separe.", "When should Penguin redo the plan's sums? Sort them.")],
            "bancada": {"tipo": "classificar", "titulo": P("Revisar ou manter o curso?", "Review or stay the course?"),
                        "categorias": [{"id": "revisar", "texto": P("Revisar o plano", "Review the plan")}, {"id": "manter", "texto": P("Manter o curso", "Stay the course")}], "itens": [
                item("Penguin trocou de emprego e a renda subiu 30%", "Penguin changed jobs and income rose 30%", "revisar"),
                item("O mercado caiu 6% numa semana", "The market fell 6% in a week", "manter", None, "Quedas de curto prazo fazem parte do cenário de 35 anos.", "Short-term drops are part of the 35-year scenario."),
                item("Nasceu um filhote na família", "A chick was born into the family", "revisar"),
                item("Mudou a regra da previdência pública do porto", "The harbour's public pension rule changed", "revisar", None, "A parte pública mudou: a diferença a juntar também.", "The public part changed: so did the gap to build up."),
                item("Um vídeo diz que \"agora é hora de vender tudo\"", "A video says \"now's the time to sell everything\"", "manter"),
                item("A revisão anual de janeiro", "The yearly January review", "revisar"),
            ], "instrucao": P("Separe e confira.", "Sort them, then check.")},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Revisar quando muda algo da vida ou das regras; manter quando é barulho de curto prazo.", "Review when something in life or the rules changes; stay the course when it's short-term noise."),
                       P("Uma revisão por ano, marcada no calendário, também conta.", "A yearly review, set in the calendar, counts too."),
                       P("Exemplo resolvido: revisar = emprego novo, filhote, regra da previdência, revisão anual. Manter = queda de uma semana e vídeo alarmista.", "Worked example: review = new job, chick, pension rule, yearly review. Stay = a one-week drop and an alarmist video.")],
            "regra": P("Revise o plano quando a vida ou as regras mudarem, e uma vez por ano; não a cada notícia.", "Review the plan when life or the rules change, and once a year; not at every headline."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Eu sou autônomo e nunca contribuí para a previdência pública do porto. Achava que \"isso é só para quem tem patrão\".", "I'm self-employed and have never paid into the harbour's public pension. I thought \"that's only for people with a boss\".")],
        "resposta": {"tipo": "escolha", "pergunta": P("O que muda no plano de aposentadoria de Téo?", "What changes in Téo's retirement plan?"), "opcoes": [
            op("Nada: ele recebe a pública igual a todos", "Nothing: he gets the public pension like everyone", False, "A pública depende de contribuição.", "The public pension depends on contributions."),
            op("Sem contribuir, a parte pública some: ele precisa contribuir por conta própria ou juntar muito mais", "Without contributing, the public part disappears: he must contribute himself or build up much more", True, "Isso: sem os ₳ 1.500 da pública, a diferença a juntar cresce muito.", "Right: without the ₳ 1,500 from the public pension, the gap to build grows a lot."),
            op("Ele não precisa de plano: autônomo trabalha enquanto quiser, então a renda dele nunca para na velhice", "He needs no plan: self-employed people work as long as they like, so his income never stops in old age", False, "A idade e a saúde chegam para todos.", "Age and health come for everyone."),
        ]},
        "pistas": [P("Lembre o exemplo da lição: Téo contava com ₳ 1.500 da pública.", "Remember the lesson example: Téo counted on ₳ 1,500 from the public pension."),
                   P("Sem essa parte, quanto falta por ano?", "Without that part, how much is missing a year?"),
                   P("Exemplo resolvido: falta ₳ 2.500 por mês em vez de ₳ 1.000; o montante vai de ₳ 300 mil para ₳ 750 mil. Contribuir como autônomo protege o plano.", "Worked example: ₳ 2,500 a month missing instead of ₳ 1,000; the pot goes from ₳ 300k to ₳ 750k. Contributing as self-employed protects the plan.")],
        "regra": P("Autônomo também precisa da previdência pública: contribuir por conta própria diminui muito o que falta juntar.", "Self-employed people need the public pension too: contributing themselves greatly reduces the gap to build."),
    },
    "revisao": [{"quem": "penguin", "pergunta": P("Um plano robusto é aquele que…", "A robust plan is one that…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("funciona só no cenário otimista", "works only in the optimistic scenario", False, "Esse é frágil.", "That's fragile."),
                     op("ainda funciona, de algum jeito, no cenário pessimista", "still works, somehow, in the pessimistic scenario", True, "Isso.", "Right."),
                     op("nunca é revisado", "is never reviewed", False, "Plano bom é revisado quando a vida muda.", "A good plan is reviewed when life changes.")]}}],
    "diario": P("Teste o plano em cenários (pessimista, base, otimista) e decida o plano B antes. Teste a longevidade: quantos anos o montante dura rendendo pouco. Revise quando a vida ou as regras mudarem, e uma vez por ano, não a cada notícia. Sem contribuição, a previdência pública não vem.",
                "Test the plan under scenarios (pessimistic, base, optimistic) and decide plan B in advance. Test longevity: how many years the pot lasts earning little. Review when life or the rules change, and once a year, not at every headline. Without contributions, the public pension doesn't come."),
}

# ===================================================================================================
# MUNDO 14 · DECISIONS
# Cenários do mês: pessimista ₳ 150 (25%), base ₳ 300 (50%), otimista ₳ 450 (25%) → média ₳ 300.
# Penguin (₳ 2.400) e Téo (₳ 1.600) dividem um aluguel de ₳ 1.000 pela renda: Penguin 60% = ₳ 600.
# Projeto final: renda ₳ 2.600; fixas 689 + 130 + 50 + 90 = 959; mercado 450; desejos; reserva + meta = 20%.
# ===================================================================================================
VIESES = [{"id": "presente", "texto": P("Viés do presente", "Present bias")}, {"id": "ancora", "texto": P("Ancoragem", "Anchoring")},
          {"id": "perda", "texto": P("Aversão à perda", "Loss aversion")}, {"id": "manada", "texto": P("Efeito manada", "Herd effect")}]

vieses = {
    "id": "os-vieses", "mundo": "14", "quem": "nara",
    "titulo": P("Os vieses", "The biases"),
    "seo": seo("vieses-de-comportamento-financeiro-e-cenarios",
               "Vieses de comportamento financeiro: ancoragem, manada e viés do presente", "Behavioural money biases: anchoring, herd effect and present bias",
               "Reconheça os vieses que atrapalham decisões com dinheiro, planeje com cenários e divida custos em família de forma justa. Aula grátis de educação financeira.",
               "Recognise the biases that get in the way of money decisions, plan with scenarios and split family costs fairly. Free personal finance lesson."),
    "abertura": P("Penguin já sabe fazer as contas. Mas Nara repara: às vezes ele faz a conta certa e escolhe errado mesmo assim. **O problema não é a matemática, é o cérebro.** Hoje os dois vão caçar os vieses.",
                  "Penguin can do the sums now. But Nara notices: sometimes he does the right sum and still chooses wrong. **The problem isn't maths, it's the brain.** Today the two go hunting for biases."),
    "licao": {
        "ideia": [
            P("**Vieses** são atalhos do pensamento que funcionam bem no dia a dia e atrapalham decisões com dinheiro: preferir o agora ao depois, se prender ao primeiro número, fugir de perdas a qualquer custo, seguir a multidão.",
              "**Biases** are mental shortcuts that work well day to day and get in the way of money decisions: preferring now to later, sticking to the first number, avoiding losses at any cost, following the crowd."),
            P("Não dá para desligar um viés, mas dá para **montar o ambiente**: decidir antes (aporte automático), esperar um dia antes de comprar, planejar com **cenários** em vez de um número só.",
              "You can't switch a bias off, but you can **shape the setting**: decide in advance (automatic deposits), wait a day before buying, plan with **scenarios** instead of a single number."),
        ],
        "termos": [
            termo("Viés do presente", "Present bias", "Dar peso demais ao agora e de menos ao futuro.", "Giving too much weight to now and too little to the future.",
                  "\"Começo a guardar mês que vem\", todo mês.", "\"I'll start saving next month\", every month."),
            termo("Ancoragem", "Anchoring", "Julgar um valor pelo primeiro número visto, mesmo que ele seja inventado.", "Judging a value by the first number you saw, even if it's made up.",
                  "\"De ₳ 900 por ₳ 450\": parece barato por causa dos ₳ 900.", "\"Was ₳ 900, now ₳ 450\": it looks cheap because of the ₳ 900."),
            termo("Aversão à perda", "Loss aversion", "Perder dói mais do que ganhar a mesma quantia alegra; leva a decisões para fugir da dor.", "Losing hurts more than gaining the same amount pleases; it drives decisions to dodge the pain.",
                  "Segurar um investimento ruim para \"não realizar o prejuízo\".", "Holding a bad investment to \"avoid locking in the loss\"."),
        ],
        "exemplo": {
            "contexto": P("Penguin vê o anúncio: \"Roupa de mergulho de ₳ 1.200 por ₳ 700, só hoje!\". Ele não estava procurando uma.", "Penguin sees the ad: \"Diving suit was ₳ 1,200, now ₳ 700, today only!\". He wasn't looking for one."),
            "passos": [P("Vieses em ação: **ancoragem** (os ₳ 1.200) e **pressa** (só hoje).", "Biases at work: **anchoring** (the ₳ 1,200) and **rush** (today only)."),
                       P("A pergunta certa: \"eu pagaria ₳ 700 por isso se nunca tivesse visto o ₳ 1.200, e cabe no orçamento deste mês?\"", "The right question: \"would I pay ₳ 700 for this if I'd never seen the ₳ 1,200, and does it fit this month's budget?\"")],
            "conclusao": P("Desconto grande sobre algo que você não ia comprar não é economia: é gasto.", "A big discount on something you weren't going to buy isn't a saving: it's spending."),
        },
        "confira": {
            "pergunta": P("Qual atitude ajuda contra o viés do presente?", "Which habit helps against present bias?"),
            "opcoes": [op("Decidir todo mês, na hora, quanto guardar", "Deciding each month, on the spot, how much to save", False, "Na hora, o presente costuma ganhar.", "On the spot, the present usually wins."),
                       op("Deixar o aporte automático no dia do salário", "Making the deposit automatic on payday", True, "Isso: a decisão é tomada uma vez, com calma.", "Right: the decision is made once, calmly."),
                       op("Esperar sobrar dinheiro no fim do mês", "Waiting for money to be left at month end", False, "Raramente sobra: o mês se ajusta ao que tem.", "It rarely is: the month adjusts to what there is.")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("Junte cada cena do cais ao viés que está agindo nela.", "Match each dock scene to the bias at work in it.")],
            "bancada": {"tipo": "classificar", "titulo": P("Que viés é esse?", "Which bias is this?"), "categorias": VIESES, "itens": [
                item("Téo adia a reserva \"só mais este mês\" pela sexta vez", "Téo puts off the fund \"just this month\" for the sixth time", "presente"),
                item("A loja mostra o preço \"de\" ₳ 900 antes do \"por\" ₳ 450", "The shop shows the \"was\" ₳ 900 price before the \"now\" ₳ 450", "ancora"),
                item("Um vizinho não vende ações que só caem, para \"não perder\"", "A neighbour won't sell shares that keep falling, to \"not lose\"", "perda"),
                item("Todo o cais entra no Clube Tridente porque \"todo mundo está entrando\"", "The whole dock joins the Trident Club because \"everyone is joining\"", "manada"),
                item("Penguin acha caro um barco de ₳ 8.000 só porque o primeiro que viu custava ₳ 5.000", "Penguin thinks an ₳ 8,000 boat is expensive just because the first one he saw cost ₳ 5,000", "ancora", None, "O primeiro número virou a régua, sem comparar o que cada barco oferece.", "The first number became the yardstick, without comparing what each boat offers."),
                item("Comprar hoje o celular novo em 12 vezes e deixar a meta para depois", "Buying the new phone today in 12 payments and leaving the goal for later", "presente"),
            ], "instrucao": P("Marque um viés para cada cena e confira.", "Mark one bias per scene, then check.")},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Presente: agora contra depois. Ancoragem: um primeiro número. Perda: fugir de perder. Manada: seguir os outros.", "Present: now against later. Anchoring: a first number. Loss: dodging a loss. Herd: following others."),
                       P("Procure a palavra-chave de cada cena: \"adia\", \"de… por\", \"não perder\", \"todo mundo\".", "Look for each scene's keyword: \"puts off\", \"was… now\", \"not lose\", \"everyone\"."),
                       P("Exemplo resolvido: presente = Téo adiando e o celular parcelado. Ancoragem = preço \"de\" e o barco de ₳ 5.000. Perda = não vender. Manada = o Clube Tridente.", "Worked example: present = Téo putting off and the phone in instalments. Anchoring = the \"was\" price and the ₳ 5,000 boat. Loss = not selling. Herd = the Trident Club.")],
            "regra": P("Dê nome ao viés: reconhecer o atalho é o primeiro passo para não ser levado por ele.", "Name the bias: recognising the shortcut is the first step to not being carried off by it."),
        },
        {
            "quem": "penguin",
            "pergunta": [P("Vou planejar o próximo mês com cenários. Pescaria fraca: sobram **₳ 150** (chance de 25%). Normal: **₳ 300** (50%). Pescaria boa: **₳ 450** (25%).", "I'll plan next month with scenarios. Poor fishing: **₳ 150** left (25% chance). Normal: **₳ 300** (50%). Good fishing: **₳ 450** (25%).")],
            "resposta": {"tipo": "numero", "pergunta": P("Qual é a sobra média esperada, pesando cada cenário pela chance?", "What's the expected average surplus, weighting each scenario by its chance?"), "valor": 300, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 900, "fb": P("Essa é a soma dos três. Cada um entra multiplicado pela chance.", "That's the sum of the three. Each one counts multiplied by its chance.")}]},
            "pistas": [P("Média esperada = soma de (valor × chance).", "Expected average = sum of (value × chance)."),
                       P("0,25 × 150 + 0,5 × 300 + 0,25 × 450.", "0.25 × 150 + 0.5 × 300 + 0.25 × 450."),
                       P("Exemplo resolvido: 37,5 + 150 + 112,5 = ₳ 300. Mas compromisso fixo se planeja pelo pessimista: ₳ 150.", "Worked example: 37.5 + 150 + 112.5 = ₳ 300. But fixed commitments are planned on the pessimistic case: ₳ 150.")],
            "concluir": P("A média orienta; o compromisso fixo (como uma parcela) tem de caber no cenário pessimista, igual à renda variável de Téo no mundo 01.", "The average guides; a fixed commitment (like an instalment) must fit the pessimistic case, just like Téo's variable income in world 01."),
            "regra": P("Planeje com cenários: a média orienta, o pessimista protege os compromissos fixos.", "Plan with scenarios: the average guides, the pessimistic case protects fixed commitments."),
        },
        {
            "quem": "teo",
            "pergunta": [P("Penguin e eu vamos dividir uma casa maior: aluguel de **₳ 1.000**. Ele ganha **₳ 2.400** e eu **₳ 1.600**. Combinamos dividir **pela renda**, não meio a meio.", "Penguin and I are sharing a bigger house: **₳ 1,000** rent. He earns **₳ 2,400** and I earn **₳ 1,600**. We agreed to split **by income**, not half and half.")],
            "resposta": {"tipo": "numero", "pergunta": P("Quanto Penguin paga do aluguel?", "How much of the rent does Penguin pay?"), "valor": 600, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 500, "fb": P("Isso é meio a meio. Pela renda, Penguin, que ganha mais, paga uma fatia maior.", "That's half and half. By income, Penguin, who earns more, pays a bigger share.")},
                                   {"valor": 400, "fb": P("Essa é a parte de Téo.", "That's Téo's part.")}]},
            "pistas": [P("Fatia de Penguin = renda dele ÷ renda dos dois.", "Penguin's share = his income ÷ both incomes."),
                       P("2.400 ÷ 4.000 = 60%.", "2,400 ÷ 4,000 = 60%."),
                       P("Exemplo resolvido: 60% de 1.000 = ₳ 600 para Penguin; ₳ 400 para Téo. Os dois comprometem 25% da renda.", "Worked example: 60% of 1,000 = ₳ 600 for Penguin; ₳ 400 for Téo. Both commit 25% of income.")],
            "regra": P("Em casa, dividir pela renda faz cada um comprometer a mesma fatia do que ganha. O combinado vale mais que a fórmula.", "At home, splitting by income makes each commit the same share of what they earn. The agreement matters more than the formula."),
        },
    ],
    "transferencia": {
        "quem": "nara",
        "pergunta": [P("No cais, um vendedor anuncia: \"Motor de popa: **de ₳ 9.000 por ₳ 6.500**! Só até amanhã\". Em outras três lojas, motores parecidos custam entre **₳ 5.800 e ₳ 6.200**.", "At the dock, a seller advertises: \"Outboard motor: **was ₳ 9,000, now ₳ 6,500**! Until tomorrow only\". At three other shops, similar motors cost between **₳ 5,800 and ₳ 6,200**.")],
        "resposta": {"tipo": "escolha", "pergunta": P("O que a comparação mostra?", "What does the comparison show?"), "opcoes": [
            op("Que é uma pechincha: são ₳ 2.500 de desconto só hoje", "That it's a bargain: you get ₳ 2,500 off, only today", False, "Os ₳ 9.000 são a âncora. Comparado ao mercado, está caro.", "The ₳ 9,000 is the anchor. Compared with the market, it's expensive."),
            op("Que a âncora de ₳ 9.000 esconde um preço acima do mercado", "That the ₳ 9,000 anchor hides a price above the market", True, "Isso: ₳ 300 a ₳ 700 mais caro que as outras lojas, com pressa de brinde.", "Right: ₳ 300 to ₳ 700 dearer than the other shops, with rush thrown in."),
            op("Que precisa comprar hoje", "That you must buy today", False, "A pressa é outro gancho.", "Rush is another hook."),
        ]},
        "pistas": [P("Ignore o \"de ₳ 9.000\": compare ₳ 6.500 com as outras lojas.", "Ignore the \"was ₳ 9,000\": compare ₳ 6,500 with the other shops."),
                   P("₳ 6.500 está acima ou abaixo de ₳ 5.800–6.200?", "Is ₳ 6,500 above or below ₳ 5,800–6,200?"),
                   P("Exemplo resolvido: acima. O desconto é sobre um preço inventado; a referência certa é o mercado.", "Worked example: above. The discount is off a made-up price; the right reference is the market.")],
        "regra": P("Contra a ancoragem: compare com o mercado, não com o preço \"de\".", "Against anchoring: compare with the market, not with the \"was\" price."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("\"Todo mundo está comprando, então deve ser bom.\" Esse é o…", "\"Everyone is buying, so it must be good.\" That's the…"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("efeito manada", "herd effect", True, "Isso.", "Right."),
                     op("viés do presente", "present bias", False, "Esse é preferir o agora.", "That's preferring now."),
                     op("aversão à perda", "loss aversion", False, "Essa é fugir de perder.", "That's dodging a loss.")]}}],
    "diario": P("Vieses (presente, ancoragem, aversão à perda, manada) atrapalham mesmo quem sabe a conta: dê nome a eles e monte o ambiente (aporte automático, esperar um dia, comparar com o mercado). Planeje com cenários: a média orienta, o pessimista protege os compromissos fixos. Em casa, dividir pela renda iguala o esforço.",
                "Biases (present, anchoring, loss aversion, herd) trip up even people who know the sums: name them and shape the setting (automatic deposits, wait a day, compare with the market). Plan with scenarios: the average guides, the pessimistic case protects fixed commitments. At home, splitting by income evens out the effort."),
}

CATS_PLANO = [
    {"id": "aluguel", "texto": P("Aluguel (reajustado)", "Rent (adjusted)"), "tipo": "necessidade", "valor": 689, "fixa": True},
    {"id": "passe", "texto": P("Passe do barco", "Ferry pass"), "tipo": "necessidade", "valor": 130, "fixa": True},
    {"id": "celular", "texto": P("Plano do celular", "Phone plan"), "tipo": "necessidade", "valor": 50, "fixa": True},
    {"id": "luz", "texto": P("Luz e gás", "Electricity and gas"), "tipo": "necessidade", "valor": 90, "fixa": True},
    {"id": "mercado", "texto": P("Mercado", "Groceries"), "tipo": "necessidade", "valor": 450, "min": 380, "max": 600, "passo": 10},
    {"id": "lanches", "texto": P("Lanches na rua", "Snacks out"), "tipo": "desejo", "valor": 340, "min": 0, "max": 450, "passo": 10},
    {"id": "lazer", "texto": P("Lazer e passeios", "Fun and outings"), "tipo": "desejo", "valor": 350, "min": 0, "max": 500, "passo": 10},
    {"id": "streaming", "texto": P("Streaming", "Streaming"), "tipo": "desejo", "valor": 60, "min": 0, "max": 90, "passo": 30},
    {"id": "reserva", "texto": P("Reserva de emergência", "Emergency fund"), "tipo": "reserva", "valor": 0, "min": 0, "max": 600, "passo": 10},
    {"id": "curso", "texto": P("Meta: curso avançado de mergulho", "Goal: advanced diving course"), "tipo": "reserva", "valor": 0, "min": 0, "max": 400, "passo": 10},
]

RUBRICA = [
    P("**Reconhecer**: nomeia os conceitos que usou (orçamento, reserva, meta, juros, inflação, risco, imposto)", "**Recognise**: names the concepts used (budget, fund, goal, interest, inflation, risk, tax)"),
    P("**Aplicar**: mostra os números do plano (quanto vai para cada grupo, para a reserva e para a meta, mês a mês)", "**Apply**: shows the plan's numbers (how much goes to each group, the fund and the goal, month by month)"),
    P("**Transferir**: diz o que muda se um imprevisto acontecer ou se a renda cair", "**Transfer**: says what changes if a surprise happens or income falls"),
    P("**Avaliar**: compara cenários (pessimista, base, otimista) e justifica as escolhas, com fontes e datas das regras usadas", "**Evaluate**: compares scenarios (pessimistic, base, optimistic) and justifies the choices, with sources and dates for the rules used"),
]

plano = {
    "id": "o-plano-de-12-meses", "mundo": "14", "quem": "nara",
    "titulo": P("O plano de 12 meses", "The 12-month plan"),
    "seo": seo("como-fazer-um-plano-financeiro-de-12-meses",
               "Como fazer um plano financeiro de 12 meses: orçamento, reserva, metas e cenários", "How to make a 12-month financial plan: budget, fund, goals and scenarios",
               "Monte um plano financeiro fictício de 12 meses com orçamento, imprevistos, meta, cenários e fontes datadas, e avalie pela rubrica. Projeto final grátis de educação financeira.",
               "Build a fictional 12-month financial plan with budget, surprises, goal, scenarios and dated sources, and assess it with the rubric. Free personal finance final project."),
    "abertura": P("**Projeto final.** Um ano e meio depois de chegar a Porto Austral, Penguin ganha **₳ 2.600** líquidos, paga o aluguel reajustado e quer fazer o **curso avançado de mergulho** (₳ 2.400) em até um ano, sem largar a reserva. Desta vez, quem monta o plano inteiro é você.",
                  "**Final project.** A year and a half after arriving in Porto Austral, Penguin takes home **₳ 2,600**, pays the adjusted rent and wants to do the **advanced diving course** (₳ 2,400) within a year, without dropping the fund. This time, you build the whole plan."),
    "licao": {
        "ideia": [
            P("Um plano financeiro junta tudo o que você aprendeu: **orçamento** que fecha o mês, **reserva** para os imprevistos, **meta** com valor e prazo, **cenários** para o que pode dar errado e **fontes datadas** para as regras.",
              "A financial plan brings together everything you've learned: a **budget** that closes the month, a **fund** for surprises, a **goal** with an amount and deadline, **scenarios** for what can go wrong and **dated sources** for the rules."),
            P("O plano é avaliado por uma rubrica de quatro níveis: **Reconhecer** (os conceitos), **Aplicar** (os números), **Transferir** (o imprevisto e a mudança) e **Avaliar** (os cenários e as justificativas). Não existe um único plano certo: existe plano bem justificado.",
              "The plan is assessed by a four-level rubric: **Recognise** (the concepts), **Apply** (the numbers), **Transfer** (the surprise and the change) and **Evaluate** (the scenarios and justifications). There's no single right plan: there's a well-justified plan."),
        ],
        "termos": [
            termo("Plano financeiro", "Financial plan", "Um mapa de 12 meses (ou mais) do que entra, do que sai, do que se guarda e por quê.", "A 12-month (or longer) map of what comes in, what goes out, what is saved and why.",
                  "Orçamento mensal + reserva + meta + cenários.", "Monthly budget + fund + goal + scenarios."),
            termo("Rubrica", "Rubric", "Os critérios usados para avaliar um trabalho, do básico ao avançado.", "The criteria used to assess a piece of work, from basic to advanced.",
                  "Reconhecer → Aplicar → Transferir → Avaliar.", "Recognise → Apply → Transfer → Evaluate."),
            termo("Fonte datada", "Dated source", "Uma referência que diz quem publicou e quando, para conferir se a regra ainda vale.", "A reference that says who published it and when, so you can check the rule still applies.",
                  "\"Tabela do imposto do porto, publicada em janeiro.\"", "\"Harbour tax table, published in January.\""),
        ],
        "exemplo": {
            "contexto": P("Um plano curto de Téo: renda de ₳ 1.600 (mês fraco), meta de ₳ 600 em 6 meses, reserva de ₳ 400.", "A short plan of Téo's: ₳ 1,600 income (weak month), a ₳ 600 goal in 6 months, a ₳ 400 fund."),
            "passos": [P("Aplicar: ₳ 100 por mês para a meta (600 ÷ 6) e ₳ 70 para a reserva, até ₳ 400. Fixas planejadas pelo mês fraco.", "Apply: ₳ 100 a month for the goal (600 ÷ 6) and ₳ 70 for the fund, up to ₳ 400. Fixed costs planned on the weak month."),
                       P("Transferir e avaliar: se a pesca for fraca dois meses seguidos, a meta pausa e a reserva segura as contas. Regras de imposto conferidas na tabela do porto deste ano.", "Transfer and evaluate: if fishing is weak two months running, the goal pauses and the fund covers the bills. Tax rules checked in this year's harbour table.")],
            "conclusao": P("Números, plano B e fontes: é isso que a rubrica procura.", "Numbers, plan B and sources: that's what the rubric looks for."),
        },
        "confira": {
            "pergunta": P("No nível \"Avaliar\" da rubrica, o plano precisa…", "At the rubric's \"Evaluate\" level, the plan must…"),
            "opcoes": [op("só ter as contas certas, com todos os valores somados até o último austral", "just have the right sums, with every amount added up to the last austral", False, "Isso é \"Aplicar\".", "That's \"Apply\"."),
                       op("comparar cenários e justificar as escolhas, com fontes datadas", "compare scenarios and justify the choices, with dated sources", True, "Isso.", "Right."),
                       op("nomear os conceitos", "name the concepts", False, "Isso é \"Reconhecer\".", "That's \"Recognise\".")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("**Parte 1: o orçamento.** Renda de **₳ 2.600**. Monte o mês de Penguin com **20% da renda (₳ 520) indo para reserva e meta juntas**, desejos em até **25%** da renda e o mês fechando sem vermelho.", "**Part 1: the budget.** Income of **₳ 2,600**. Build Penguin's month with **20% of income (₳ 520) going to fund and goal together**, wants at most **25%** of income and the month closing out of the red.")],
            "bancada": {"tipo": "orcamento", "titulo": P("Orçamento do plano · renda ₳ 2.600", "Plan budget · income ₳ 2,600"), "renda": 2600, "categorias": CATS_PLANO,
                        "instrucao": P("Mova as faixas até cumprir as três metas.", "Move the sliders until all three goals are met."),
                        "meta": {"condicoes": [{"stat": "reserva", "op": ">=", "valor": 520, "texto": P("Reserva + meta: pelo menos ₳ 520 (20%)", "Fund + goal: at least ₳ 520 (20%)")},
                                               {"stat": "pct-desejos", "op": "<=", "valor": 0.25}, {"stat": "saldo", "op": ">=", "valor": 0}]},
                        "solucao": {"lanches": 250, "lazer": 300, "reserva": 310, "curso": 210}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("As fixas somam ₳ 959. Comece pelos desejos: 25% de 2.600 = ₳ 650.", "Fixed costs add up to ₳ 959. Start with wants: 25% of 2,600 = ₳ 650."),
                       P("Depois divida os ₳ 520 entre reserva e curso.", "Then split the ₳ 520 between fund and course."),
                       P("Exemplo resolvido: lanches ₳ 250, lazer ₳ 300, streaming ₳ 60 (desejos 23%); reserva ₳ 310 e curso ₳ 210; sobram ₳ 61.", "Worked example: snacks ₳ 250, fun ₳ 300, streaming ₳ 60 (wants 23%); fund ₳ 310 and course ₳ 210; ₳ 61 left.")],
            "regra": P("O plano começa por um orçamento que fecha, com uma fatia fixa para o futuro.", "The plan starts with a budget that closes, with a fixed slice for the future."),
        },
        {
            "quem": "penguin",
            "pergunta": [P("**Parte 2: os imprevistos.** Dos ₳ 520 por mês, quanto vai para a reserva (até ₳ 1.500) e quanto para o curso de ₳ 2.400? Dois imprevistos estão marcados no calendário do porto.", "**Part 2: the surprises.** Of the ₳ 520 a month, how much goes to the fund (up to ₳ 1,500) and how much to the ₳ 2,400 course? Two surprises are marked on the harbour calendar.")],
            "bancada": {"tipo": "meta", "modo": "reserva", "titulo": P("Curso e reserva em 12 meses", "Course and fund in 12 months"), "alvo": 2400, "capacidade": 520, "reservaAlvo": 1500,
                        "paraReserva": {"valor": 0, "passo": 10}, "limite": 18,
                        "imprevistos": [{"mes": 4, "valor": 900, "texto": P("o motor de popa falha", "the outboard motor fails")}, {"mes": 9, "valor": 400, "texto": P("consulta e remédio", "doctor's visit and medicine")}],
                        "instrucao": P("Ajuste a parte da reserva até os **dois imprevistos serem pagos pela reserva** e o curso sair **em até 12 meses**.", "Adjust the fund's share until **both surprises are paid by the fund** and the course happens **within 12 months**."),
                        "meta": {"condicoes": [{"stat": "cobertos", "op": ">=", "valor": 2}, {"stat": "meses", "op": "<=", "valor": 12}]}, "solucao": {"paraReserva": 250}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Com tudo no curso, os imprevistos comem a meta.", "With everything on the course, the surprises eat the goal."),
                       P("A reserva precisa ter ₳ 900 no mês 4.", "The fund needs ₳ 900 by month 4."),
                       P("Exemplo resolvido: ₳ 250 por mês para a reserva e ₳ 270 para o curso: os dois imprevistos saem da reserva e o curso fica pronto no mês 9.", "Worked example: ₳ 250 a month to the fund and ₳ 270 to the course: both surprises come out of the fund and the course is ready in month 9.")],
            "regra": P("Imprevisto planejado é imprevisto pago: a reserva protege a meta.", "A planned-for surprise is a paid surprise: the fund protects the goal."),
        },
        {
            "quem": "nara",
            "pergunta": [P("**Parte 3: os cenários.** Penguin guarda o que sobra do curso, uns **₳ 250 por mês**, num lugar que pode render **0,3%**, **0,6%** ou **0,9% ao mês** neste ano.", "**Part 3: the scenarios.** Penguin saves what's left after the course, about **₳ 250 a month**, somewhere that may earn **0.3%**, **0.6%** or **0.9% a month** this year.")],
            "bancada": {"tipo": "juros", "titulo": P("Três cenários para os próximos 12 meses", "Three scenarios for the next 12 months"), "unidade": "mes", "taxa": 0.003, "periodos": 12, "principal": 0, "aporte": 250, "controles": [], "mostrarDepositado": True,
                        "series": [{"nome": P("Pessimista (0,3% ao mês)", "Pessimistic (0.3% a month)"), "tipo": "composto"}, {"nome": P("Base (0,6% ao mês)", "Base (0.6% a month)"), "tipo": "composto", "taxa": 0.006}, {"nome": P("Otimista (0,9% ao mês)", "Optimistic (0.9% a month)"), "tipo": "composto", "taxa": 0.009}],
                        "instrucao": P("Compare os três saldos finais com o que foi depositado.", "Compare the three final balances with what was deposited.")},
            "resposta": {"tipo": "escolha", "pergunta": P("O que esses cenários ensinam sobre um plano de 12 meses?", "What do these scenarios teach about a 12-month plan?"), "opcoes": [
                op("Que o rendimento é o que mais pesa", "That the return is what matters most", False, "Em 12 meses, a diferença entre os cenários é de uns ₳ 100; os ₳ 3.000 vêm dos depósitos.", "In 12 months, the gap between scenarios is about ₳ 100; the ₳ 3,000 comes from deposits."),
                op("Que no prazo curto quem manda é o quanto se guarda; o plano deve contar com o pessimista", "That in the short run what you save is what counts; the plan should count on the pessimistic case", True, "Isso: ₳ 3.050 a ₳ 3.153. Planeje com ₳ 3.050 e trate o resto como bônus.", "Right: ₳ 3,050 to ₳ 3,153. Plan on ₳ 3,050 and treat the rest as a bonus."),
                op("Que é melhor esperar o cenário otimista chegar para só então começar a guardar dinheiro", "That it's better to wait for the optimistic case to arrive and only then start saving money", False, "Esperar é viés do presente: o depósito é o que faz o saldo.", "Waiting is present bias: the deposit is what builds the balance."),
            ]},
            "pistas": [P("Olhe a linha do depositado e os três saldos finais.", "Look at the deposited line and the three final balances."),
                       P("Quanto da diferença vem dos depósitos e quanto dos juros?", "How much of the difference comes from deposits and how much from interest?"),
                       P("Exemplo resolvido: depositado ₳ 3.000; saldos ₳ 3.050, ₳ 3.101 e ₳ 3.153. No curto prazo, o aporte manda.", "Worked example: deposited ₳ 3,000; balances ₳ 3,050, ₳ 3,101 and ₳ 3,153. In the short run, the deposit rules.")],
            "regra": P("No plano de 12 meses, conte com o cenário pessimista; o rendimento extra é bônus.", "In a 12-month plan, count on the pessimistic case; extra return is a bonus."),
        },
        {
            "quem": "nara",
            "pergunta": [P("**Parte 4: o seu plano.** Escreva o plano de 12 meses de Penguin, com as suas palavras e os seus números. Use a rubrica para conferir o que você escreveu.", "**Part 4: your plan.** Write Penguin's 12-month plan, in your own words and with your own numbers. Use the rubric to check what you wrote.")],
            "resposta": {"tipo": "explicar", "titulo": P("Projeto final: o plano de 12 meses", "Final project: the 12-month plan"), "minimo": 300,
                         "rotulo": P("O plano de 12 meses de Penguin", "Penguin's 12-month plan"),
                         "pergunta": P("Inclua: o **orçamento** do mês (renda, necessidades, desejos, reserva e meta), o caminho até o **curso** e a **reserva**, o que acontece nos **imprevistos** dos meses 4 e 9, os **cenários** (e qual você usa para planejar), um **plano B** se a renda cair, e as **fontes e datas** das regras que você usou (inflação, juros, imposto).",
                                       "Include: the month's **budget** (income, needs, wants, fund and goal), the path to the **course** and the **fund**, what happens with the **surprises** in months 4 and 9, the **scenarios** (and which one you plan on), a **plan B** if income falls, and the **sources and dates** of the rules you used (inflation, interest, tax)."),
                         "criterios": RUBRICA,
                         "modelo": P("Renda de ₳ 2.600. Necessidades ₳ 1.409 (aluguel reajustado ₳ 689, passe, celular, luz e mercado), desejos ₳ 610 (23%), ₳ 310 para a reserva e ₳ 210 para o curso, sobra ₳ 61. Nos imprevistos, a reserva cobre o motor (₳ 900, mês 4) e a consulta (₳ 400, mês 9) sem dívida; com ₳ 250 por mês na reserva e ₳ 270 no curso, o curso sai no mês 9. Cenários: o que sobra rende entre 0,3% e 0,9% ao mês; planejo com o pessimista (₳ 3.050 em 12 meses) e trato o resto como bônus. Plano B: se a renda cair 20%, corto primeiro lazer e lanches, pauso o curso e mantenho a reserva. Fontes: índice de preços do porto (reajuste do aluguel, janeiro), taxas da Cooperativa do Porto (consultadas neste mês) e tabela do imposto do porto (publicada em janeiro); confiro de novo na revisão anual.",
                                    "Income ₳ 2,600. Needs ₳ 1,409 (adjusted rent ₳ 689, ferry pass, phone, power and groceries), wants ₳ 610 (23%), ₳ 310 to the fund and ₳ 210 to the course, ₳ 61 left. For the surprises, the fund covers the motor (₳ 900, month 4) and the doctor (₳ 400, month 9) with no debt; with ₳ 250 a month to the fund and ₳ 270 to the course, the course happens in month 9. Scenarios: what's left earns between 0.3% and 0.9% a month; I plan on the pessimistic case (₳ 3,050 in 12 months) and treat the rest as a bonus. Plan B: if income falls 20%, I cut fun and snacks first, pause the course and keep the fund. Sources: the harbour price index (rent adjustment, January), Porto Cooperative rates (checked this month) and the harbour tax table (published in January); I recheck at the yearly review.")},
            "pistas": [P("Use os números das partes 1, 2 e 3: eles já são o esqueleto do plano.", "Use the numbers from parts 1, 2 and 3: they're already the plan's skeleton."),
                       P("Para cada item da rubrica, escreva pelo menos uma frase.", "For each rubric item, write at least one sentence."),
                       P("Exemplo resolvido: comece por \"Renda de ₳ 2.600. Necessidades…, desejos…, reserva…, curso…\"; depois os imprevistos, os cenários, o plano B e as fontes com data.", "Worked example: start with \"Income ₳ 2,600. Needs…, wants…, fund…, course…\"; then the surprises, the scenarios, plan B and the dated sources.")],
            "regra": P("Um bom plano tem números, plano B e fontes datadas, e é revisado quando a vida muda.", "A good plan has numbers, a plan B and dated sources, and is reviewed when life changes."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Seis meses depois, a pescaria piora e a renda de Penguin cai **20%**, para ₳ 2.080. O plano precisa mudar.", "Six months later, fishing gets worse and Penguin's income falls **20%**, to ₳ 2,080. The plan has to change.")],
        "resposta": {"tipo": "escolha", "pergunta": P("O que muda primeiro no plano?", "What changes first in the plan?"), "opcoes": [
            op("Usar a reserva para manter tudo como estava", "Use the fund to keep everything as it was", False, "A reserva é para imprevistos, não para bancar um padrão que a renda nova não sustenta.", "The fund is for surprises, not for funding a lifestyle the new income can't sustain."),
            op("Refazer o orçamento: cortar desejos, pausar a meta e manter a reserva e as necessidades", "Redo the budget: cut wants, pause the goal and keep the fund and needs", True, "Isso: o plano se adapta; a proteção fica.", "Right: the plan adapts; the protection stays."),
            op("Pegar crédito para não mexer em nada, e deixar para pagar quando a renda voltar ao normal", "Take credit to avoid changing anything, and pay it back when income returns", False, "Crédito para cobrir uma renda menor vira bola de neve.", "Credit to cover lower income becomes a snowball."),
        ]},
        "pistas": [P("Volte ao mundo 01: o que se ajusta mais rápido quando o mês aperta?", "Go back to world 01: what adjusts fastest when the month gets tight?"),
                   P("E ao mundo 02: para que serve a reserva?", "And to world 02: what is the fund for?"),
                   P("Exemplo resolvido: desejos caem para uns ₳ 300, o curso pausa, a reserva continua; quando a renda voltar, a meta volta.", "Worked example: wants drop to about ₳ 300, the course pauses, the fund stays; when income recovers, the goal resumes.")],
        "regra": P("Quando a renda muda, o plano muda: ajuste o orçamento, proteja a reserva, adie a meta.", "When income changes, the plan changes: adjust the budget, protect the fund, postpone the goal."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("Qual destes NÃO faz parte de um plano financeiro de 12 meses completo?", "Which of these is NOT part of a complete 12-month financial plan?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Cenários e plano B", "Scenarios and a plan B", False, "Fazem parte.", "They're part of it."),
                     op("A promessa de um retorno garantido", "The promise of a guaranteed return", True, "Isso: plano sério não conta com promessa.", "Right: a serious plan doesn't count on promises."),
                     op("Fontes datadas das regras", "Dated sources for the rules", False, "Fazem parte.", "They're part of it.")]}}],
    "diario": P("Projeto final: um plano de 12 meses com orçamento que fecha, reserva para os imprevistos, meta com valor e prazo, cenários (planeje pelo pessimista), plano B se a renda cair e fontes datadas. Avalie pela rubrica: reconhecer, aplicar, transferir, avaliar. E revise quando a vida mudar.",
                "Final project: a 12-month plan with a budget that closes, a fund for surprises, a goal with an amount and deadline, scenarios (plan on the pessimistic one), a plan B if income falls and dated sources. Assess it with the rubric: recognise, apply, transfer, evaluate. And review it when life changes."),
}

MUNDOS = [
    {"numero": "13", "nome": "Retirement", "tema": P("Planejamento previdenciário", "Retirement planning"),
     "resumo": P("Calcular quanto juntar além da previdência pública e testar o plano contra cenários piores e uma vida longa.", "Work out how much to build beyond the public pension and test the plan against worse scenarios and a long life."),
     "missoes": ["quanto-juntar", "o-plano-resiste"]},
    {"numero": "14", "nome": "Decisions", "tema": P("Comportamento, cenários e projeto final", "Behaviour, scenarios and final project"),
     "resumo": P("Reconhecer os vieses, planejar com cenários e entregar o projeto final: o plano de 12 meses de Penguin.", "Spot the biases, plan with scenarios and deliver the final project: Penguin's 12-month plan."),
     "missoes": ["os-vieses", "o-plano-de-12-meses"]},
]
MISSOES = [juntar, resiste, vieses, plano]
