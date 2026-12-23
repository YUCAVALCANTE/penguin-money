#!/usr/bin/env python3
"""Penguin.money · conteúdo das missões: os 14 mundos em quatro atos (01 a 04 aqui; 05 a 14 em missoes_ato2/3/4.py).

Fonte única do conteúdo do jogo: este arquivo gera conteudo/mundos.json e conteudo/missoes/<id>.json.
    python3 ferramentas/gerar_missoes.py            # grava os arquivos
    python3 ferramentas/gerar_missoes.py --conferir # só confere se os arquivos estão em dia (usado no CI)

Formato de uma etapa (lido por js/jogo/motor.js):
    pergunta   fala da personagem (pode ter **destaque**)
    dados      tabela mostrada junto (opcional)
    previsao   { pergunta, opcoes, certa, explica }: escolher e dizer a certeza ANTES de ver o laboratório
    bancada    { tipo, ... } um dos laboratórios de js/jogo/bancadas.js (orcamento, meta, juros, credito, divida,
               classificar, tabela). "solucao" é usado só pelo teste de ponta a ponta.
    resposta   { tipo: 'meta' } (vale a meta do laboratório) | { tipo: 'escolha', opcoes } | { tipo: 'numero', valor, tol, erros }
               | { tipo: 'explicar', pergunta, minimo, criterios, modelo }: texto livre conferido pela rubrica (desafios dos atos)
    esperarMeta  com laboratório de meta e resposta de escolha: a pergunta só aparece depois da meta
    pistas     degraus; o último é sempre um exemplo resolvido
    concluir   texto depois do acerto;  regra: frase para o caderno
Valores em austrais (₳), a moeda fictícia de Porto Austral. Empresas e ofertas são inventadas (o GDD proíbe
indicar fornecedor real) e nada aqui é recomendação pessoal.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "conteudo"


sys.path.insert(0, str(Path(__file__).resolve().parent))
from base_missoes import P, op, termo, item, seo  # noqa: E402


# ===================================================================================================
# MUNDO 01 · BUDGET
# O mês de Penguin (os mesmos números nas duas missões): renda líquida de ₳ 2.100.
# Fixas: quarto 650 + passe do barco 120 + celular 50 = 820. Variáveis: mercado 420 + luz e gás 85 + lanches 140 = 645.
# ===================================================================================================
CAT_FV = [{"id": "fixa", "texto": P("Fixa", "Fixed")}, {"id": "variavel", "texto": P("Variável", "Variable")}]
CAT_ND = [{"id": "necessidade", "texto": P("Necessidade", "Need")}, {"id": "desejo", "texto": P("Desejo", "Want")}]

salario = {
    "id": "o-primeiro-salario", "mundo": "01", "quem": "penguin",
    "titulo": P("O primeiro salário", "The first paycheck"),
    "seo": seo("renda-e-despesas-fixas-e-variaveis",
               "Renda, despesas fixas e variáveis: aula grátis de educação financeira", "Income, fixed and variable expenses: free money lesson",
               "Entenda renda líquida, despesa fixa e variável, necessidade e desejo, e calcule quanto sobra no fim do mês. Aula grátis de educação financeira, do zero, com exercícios.",
               "Understand take-home pay, fixed and variable expenses, needs and wants, and work out what's left at month end. Free personal finance lesson, from zero, with exercises."),
    "abertura": P("Penguin acaba de chegar a Porto Austral e conseguiu o primeiro emprego: mergulhador assistente no estaleiro do cais. O primeiro salário caiu na conta hoje. Antes de gastar, Penguin quer entender **para onde o dinheiro vai** num mês normal.",
                  "Penguin has just arrived in Porto Austral and landed a first job: assistant diver at the dockyard. The first paycheck landed in the account today. Before spending, Penguin wants to understand **where the money goes** in a normal month."),
    "licao": {
        "ideia": [
            P("Todo mês tem dois lados: o que **entra** (a renda) e o que **sai** (as despesas). Organizar o dinheiro começa por enxergar os dois, com números de verdade, não de cabeça.",
              "Every month has two sides: what comes **in** (income) and what goes **out** (expenses). Organising money starts with seeing both, with real numbers, not guesses."),
            P("Algumas despesas têm o mesmo valor todo mês (**fixas**, como o aluguel). Outras mudam conforme o uso (**variáveis**, como o mercado e a conta de luz). As variáveis são as mais fáceis de ajustar quando o mês aperta.",
              "Some expenses cost the same every month (**fixed**, like rent). Others change with use (**variable**, like groceries and the electricity bill). Variable ones are the easiest to adjust when money is tight."),
        ],
        "termos": [
            termo("Renda líquida", "Take-home pay", "O que cai de fato na conta, depois dos descontos do salário.", "What actually lands in your account, after deductions from your pay.",
                  "Salário de ₳ 2.300 com ₳ 200 de descontos: a renda líquida é ₳ 2.100.", "A ₳ 2,300 salary with ₳ 200 in deductions: take-home pay is ₳ 2,100.",
                  "É com a renda líquida de Penguin que o mês precisa fechar.", "Penguin's month has to close on take-home pay."),
            termo("Despesa fixa", "Fixed expense", "Gasto que se repete todo mês com o mesmo valor.", "A cost that repeats every month at the same amount.",
                  "Aluguel, mensalidade, plano do celular.", "Rent, a monthly fee, a phone plan.",
                  "O quarto que Penguin aluga no cais: ₳ 650 todo mês.", "The room Penguin rents by the dock: ₳ 650 every month."),
            termo("Despesa variável", "Variable expense", "Gasto que muda de valor de um mês para outro, conforme o uso.", "A cost that changes from month to month, depending on use.",
                  "Mercado, conta de luz, lanches na rua.", "Groceries, the electricity bill, snacks out.",
                  "O mercado de Penguin: uns ₳ 420, mas varia.", "Penguin's groceries: about ₳ 420, but it varies."),
        ],
        "exemplo": {
            "contexto": P("Téo, que divide o andar com Penguin, recebe ₳ 2.000 líquidos. Paga ₳ 700 de aluguel e ₳ 30 de streaming (fixas), e gasta uns ₳ 450 no mercado e ₳ 90 de luz (variáveis).",
                          "Téo, who shares the floor with Penguin, takes home ₳ 2,000. He pays ₳ 700 rent and ₳ 30 for streaming (fixed), and spends about ₳ 450 on groceries and ₳ 90 on electricity (variable)."),
            "passos": [P("Fixas: 700 + 30 = **₳ 730**. Variáveis: 450 + 90 = **₳ 540**.", "Fixed: 700 + 30 = **₳ 730**. Variable: 450 + 90 = **₳ 540**."),
                       P("Total que sai: 730 + 540 = ₳ 1.270. Sobra: 2.000 − 1.270 = **₳ 730**.", "Total going out: 730 + 540 = ₳ 1,270. Left over: 2,000 − 1,270 = **₳ 730**.")],
            "conclusao": P("Sobra = renda líquida − todas as despesas. Só dá para planejar o que sobra depois de somar tudo.", "Left over = take-home pay − all expenses. You can only plan what's left after adding everything up."),
        },
        "confira": {
            "pergunta": P("A conta de luz de Penguin é uma despesa…", "Penguin's electricity bill is a…"),
            "opcoes": [op("Fixa, porque chega todo mês e não dá para ficar sem", "Fixed expense, because it comes every month and you can't go without it", False, "Ela chega todo mês, mas o valor muda com o uso. Fixa é a que tem o **mesmo valor**.", "It comes every month, but the amount changes with use. Fixed means the **same amount**."),
                       op("Variável, porque o valor muda conforme o uso", "Variable expense, because the amount changes with use", True, "Isso: mais banho quente, conta maior.", "Right: more hot showers, bigger bill.")],
        },
    },
    "etapas": [
        {
            "quem": "penguin",
            "pergunta": [P("Anotei tudo o que paguei no mês passado. Me ajuda a separar o que é **fixo** e o que é **variável**?", "I wrote down everything I paid last month. Can you help me sort what's **fixed** and what's **variable**?")],
            "bancada": {"tipo": "classificar", "titulo": P("As contas de Penguin", "Penguin's bills"), "categorias": CAT_FV, "somar": True, "itens": [
                item("Aluguel do quarto no cais", "Rent for the room by the dock", "fixa", 650),
                item("Mercado", "Groceries", "variavel", 420, "O mercado muda conforme o que você compra no mês.", "Groceries change with what you buy that month."),
                item("Passe mensal do barco", "Monthly ferry pass", "fixa", 120, "O passe mensal custa o mesmo todo mês, use muito ou pouco.", "The monthly pass costs the same every month, however much you use it."),
                item("Luz e gás", "Electricity and gas", "variavel", 85, "Chega todo mês, mas o valor depende do uso.", "It comes every month, but the amount depends on use."),
                item("Plano do celular", "Phone plan", "fixa", 50),
                item("Lanches na rua", "Snacks out", "variavel", 140, "Cada semana é diferente: depende de quantas vezes você compra.", "Every week is different: it depends on how often you buy."),
            ], "instrucao": P("Marque cada conta como fixa ou variável e confira.", "Mark each bill as fixed or variable, then check.")},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Se um mês apertar, que grupo Penguin consegue ajustar mais rápido?", "If a month gets tight, which group can Penguin adjust fastest?"), "opcoes": [
                op("As fixas: são as maiores, então o corte rende mais", "The fixed ones: they're the biggest, so cuts go further", False, "Mudar aluguel ou plano leva tempo (contrato, mudança). Elas pesam, mas mudam devagar.", "Changing rent or a plan takes time (contracts, moving). They weigh a lot, but change slowly."),
                op("As variáveis: dependem das escolhas do mês", "The variable ones: they depend on the month's choices", True, "Isso. Comprar menos lanche ou economizar luz já muda a conta deste mês.", "Right. Buying fewer snacks or saving electricity changes this month's bill."),
            ]},
            "pistas": [P("Fixa: mesmo valor todo mês. Variável: muda com o uso.", "Fixed: same amount every month. Variable: changes with use."),
                       P("Pergunte para cada conta: se eu usar menos este mês, ela fica mais barata?", "Ask of each bill: if I use less this month, does it get cheaper?"),
                       P("Exemplo resolvido: fixas = aluguel, passe e celular (₳ 820). Variáveis = mercado, luz e gás, lanches (₳ 645).", "Worked example: fixed = rent, ferry pass and phone (₳ 820). Variable = groceries, electricity and gas, snacks (₳ 645).")],
            "regra": P("Fixas mudam devagar; variáveis respondem às escolhas do mês.", "Fixed costs change slowly; variable costs respond to the month's choices."),
        },
        {
            "quem": "teo",
            "pergunta": [P("Outro jeito de olhar as mesmas compras: o que é **necessidade** (mantém a vida e o trabalho de pé) e o que é **desejo** (é escolha, dá para adiar)? Os dois cabem na vida, mas necessidade vem primeiro.",
                           "Another way to look at the same spending: what's a **need** (keeps life and work going) and what's a **want** (a choice, can wait)? Both fit in life, but needs come first.")],
            "bancada": {"tipo": "classificar", "titulo": P("Necessidade ou desejo?", "Need or want?"), "categorias": CAT_ND, "itens": [
                item("Mercado básico da semana", "The week's basic groceries", "necessidade"),
                item("Passe do barco para ir ao trabalho", "Ferry pass to get to work", "necessidade", None, "Sem o passe, Penguin não chega ao trabalho: é necessidade.", "Without the pass, Penguin can't get to work: it's a need."),
                item("Jantar fora toda sexta", "Dinner out every Friday", "desejo", None, "É gostoso e pode caber, mas dá para escolher fazer menos vezes.", "It's nice and may fit, but you can choose to do it less often."),
                item("Fone de ouvido novo (o antigo funciona)", "New headphones (the old ones work)", "desejo", None, "Se o antigo funciona, o novo é escolha.", "If the old ones work, the new ones are a choice."),
                item("Remédio de uso contínuo", "Ongoing prescription medicine", "necessidade", None, "Saúde vem antes de qualquer desejo.", "Health comes before any want."),
                item("Três serviços de streaming", "Three streaming services", "desejo", None, "Lazer é importante, mas três ao mesmo tempo é escolha.", "Leisure matters, but three at once is a choice."),
            ], "instrucao": P("Separe necessidades e desejos e confira.", "Sort needs and wants, then check.")},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Pergunte: se eu ficar sem isso um mês, a vida ou o trabalho param?", "Ask: if I go without this for a month, do life or work stop?"),
                       P("Desejo não é proibido. É o que dá para adiar ou reduzir quando falta dinheiro.", "A want isn't forbidden. It's what you can postpone or cut when money is short."),
                       P("Exemplo resolvido: necessidades = mercado, passe e remédio. Desejos = jantar toda sexta, fone novo e os três streamings.", "Worked example: needs = groceries, ferry pass and medicine. Wants = dinner every Friday, new headphones and the three streaming services.")],
            "concluir": P("Repare: uma conta pode ser variável e necessidade ao mesmo tempo, como o mercado. São dois jeitos diferentes de olhar.", "Notice: a bill can be variable and a need at the same time, like groceries. They're two different ways of looking."),
            "regra": P("Necessidade mantém a vida e o trabalho de pé; desejo é escolha. Os dois cabem, mas a necessidade vem primeiro.", "A need keeps life and work going; a want is a choice. Both fit, but needs come first."),
        },
        {
            "quem": "penguin",
            "pergunta": [P("Agora a conta que importa. Minha renda líquida é **₳ 2.100**. As fixas somam ₳ 820 e as variáveis ₳ 645.", "Now the sum that matters. My take-home pay is **₳ 2,100**. Fixed costs add up to ₳ 820 and variable ones to ₳ 645.")],
            "previsao": {"pergunta": P("No fim do mês, sobra para Penguin…", "At month end, Penguin has left…"),
                         "opcoes": [P("uns ₳ 1.000", "about ₳ 1,000"), P("uns ₳ 600", "about ₳ 600"), P("nada, falta dinheiro", "nothing, money runs short")], "certa": 1,
                         "explica": P("2.100 − 820 − 645 = 635. Dá para guardar algo, mas menos do que parece quando se olha só o salário.", "2,100 − 820 − 645 = 635. There's room to save something, but less than it seems when you look only at the paycheck.")},
            "resposta": {"tipo": "numero", "pergunta": P("Quantos austrais sobram no fim do mês?", "How many australs are left at month end?"), "valor": 635, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 1280, "fb": P("Você tirou só as despesas fixas. Faltou tirar as variáveis.", "You only took off the fixed expenses. The variable ones are missing.")},
                                   {"valor": 1455, "fb": P("Você tirou só as variáveis. Faltou tirar as fixas.", "You only took off the variable expenses. The fixed ones are missing.")},
                                   {"valor": 1465, "fb": P("Esse é o total das despesas. A pergunta é quanto sobra da renda.", "That's total expenses. The question is how much of the income is left.")}]},
            "pistas": [P("Sobra = renda líquida − todas as despesas.", "Left over = take-home pay − all expenses."),
                       P("Some primeiro as despesas: 820 + 645.", "Add the expenses first: 820 + 645."),
                       P("Exemplo resolvido: 820 + 645 = 1.465; 2.100 − 1.465 = 635.", "Worked example: 820 + 645 = 1,465; 2,100 − 1,465 = 635.")],
            "regra": P("Sobra = renda líquida − todas as despesas, fixas e variáveis.", "Left over = take-home pay − all expenses, fixed and variable."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Eu trabalho por conta própria consertando redes de pesca. Nos últimos três meses recebi **₳ 1.800**, **₳ 2.600** e **₳ 1.500**. Quero assumir um aluguel fixo novo.", "I'm self-employed, mending fishing nets. Over the last three months I earned **₳ 1,800**, **₳ 2,600** and **₳ 1,500**. I want to take on a new fixed rent.")],
        "resposta": {"tipo": "escolha", "pergunta": P("Que renda Téo deve usar para decidir quanto de despesa **fixa** consegue assumir?", "Which income should Téo use to decide how much **fixed** expense he can take on?"), "opcoes": [
            op("A do melhor mês, ₳ 2.600", "The best month's, ₳ 2,600", False, "Se vier um mês fraco, a despesa fixa continua lá, e falta dinheiro.", "If a weak month comes, the fixed cost is still there, and money runs short."),
            op("A média, uns ₳ 1.970", "The average, about ₳ 1,970", False, "A média esconde os meses fracos. Num mês de ₳ 1.500, o plano estoura.", "The average hides the weak months. In a ₳ 1,500 month, the plan breaks."),
            op("A de um mês fraco, perto de ₳ 1.500", "A weak month's, around ₳ 1,500", True, "Isso. Despesa fixa se planeja pela renda que quase sempre vem; o que passar disso é bônus para metas e reserva.", "Right. Fixed costs are planned on the income that almost always comes; anything above that is a bonus for goals and savings."),
        ]},
        "pistas": [P("Despesa fixa vem todo mês, até nos meses ruins.", "A fixed cost comes every month, even in bad months."),
                   P("Qual renda Téo tem quase certeza de receber?", "Which income is Téo almost sure to get?"),
                   P("Exemplo resolvido: planejar fixas pelos ₳ 1.500. Nos meses de ₳ 2.600, os ₳ 1.100 a mais vão para reserva e metas.", "Worked example: plan fixed costs on ₳ 1,500. In ₳ 2,600 months, the extra ₳ 1,100 goes to savings and goals.")],
        "regra": P("Com renda que varia, despesas fixas cabem na renda de um mês fraco.", "When income varies, fixed costs must fit a weak month's income."),
    },
    "revisao": [{"quem": "penguin", "pergunta": P("Qual destas é uma despesa fixa?", "Which of these is a fixed expense?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("A conta de água", "The water bill", False, "Ela muda com o consumo: é variável.", "It changes with use: it's variable."),
                     op("A mensalidade do curso de inglês", "The monthly fee for an English course", True, "Mesmo valor todo mês: fixa.", "Same amount every month: fixed."),
                     op("O mercado do mês", "The month's groceries", False, "Muda conforme as compras: variável.", "It changes with what you buy: variable.")]}}],
    "diario": P("Renda líquida é o que cai na conta. Despesas fixas têm o mesmo valor todo mês; variáveis mudam com o uso e são as mais fáceis de ajustar. Necessidade mantém a vida de pé; desejo é escolha. Sobra = renda líquida − todas as despesas. Com renda que varia, as fixas cabem num mês fraco.",
                "Take-home pay is what lands in the account. Fixed expenses cost the same every month; variable ones change with use and are the easiest to adjust. A need keeps life going; a want is a choice. Left over = take-home pay − all expenses. When income varies, fixed costs fit a weak month."),
}

CATS_ORC = [
    {"id": "aluguel", "texto": P("Aluguel do quarto", "Room rent"), "tipo": "necessidade", "valor": 650, "fixa": True},
    {"id": "passe", "texto": P("Passe do barco", "Ferry pass"), "tipo": "necessidade", "valor": 120, "fixa": True},
    {"id": "celular", "texto": P("Plano do celular", "Phone plan"), "tipo": "necessidade", "valor": 50, "fixa": True},
    {"id": "luz", "texto": P("Luz e gás", "Electricity and gas"), "tipo": "necessidade", "valor": 85, "fixa": True},
    {"id": "mercado", "texto": P("Mercado", "Groceries"), "tipo": "necessidade", "valor": 420, "min": 340, "max": 600, "passo": 10},
    {"id": "lanches", "texto": P("Lanches na rua", "Snacks out"), "tipo": "desejo", "valor": 340, "min": 0, "max": 450, "passo": 10},
    {"id": "lazer", "texto": P("Lazer e passeios", "Fun and outings"), "tipo": "desejo", "valor": 350, "min": 0, "max": 500, "passo": 10},
    {"id": "streaming", "texto": P("Streaming", "Streaming"), "tipo": "desejo", "valor": 60, "min": 0, "max": 90, "passo": 30},
    {"id": "reserva", "texto": P("Reserva (guardar)", "Savings (put aside)"), "tipo": "reserva", "valor": 0, "min": 0, "max": 600, "passo": 10},
]

mes_fecha = {
    "id": "o-mes-que-fecha", "mundo": "01", "quem": "nara",
    "titulo": P("O mês que fecha", "A month that adds up"),
    "seo": seo("como-fazer-um-orcamento-pessoal",
               "Como fazer um orçamento pessoal (regra 50/30/20): aula grátis", "How to make a personal budget (50/30/20 rule): free lesson",
               "Monte um orçamento mensal num simulador, use a regra 50/30/20 como ponto de partida, ache os vazamentos e aprenda a pagar-se primeiro. Educação financeira grátis, do zero.",
               "Build a monthly budget in a simulator, use the 50/30/20 rule as a starting point, find the leaks and learn to pay yourself first. Free personal finance, from zero."),
    "abertura": P("Fim do segundo mês, e o dinheiro de Penguin acabou antes do dia do pagamento. Nara, que atende na Cooperativa do Porto, explica: **sem plano, o dinheiro some em coisas pequenas**. O plano tem nome: orçamento.",
                  "End of the second month, and Penguin's money ran out before payday. Nara, who works at the Harbour Cooperative, explains: **without a plan, money vanishes into small things**. The plan has a name: a budget."),
    "licao": {
        "ideia": [
            P("**Orçamento** é decidir, antes do mês começar, para onde vai cada austral. Não é cortar tudo: é dar um destino ao dinheiro, inclusive ao lazer e à reserva.",
              "A **budget** is deciding, before the month starts, where each austral goes. It isn't cutting everything: it's giving money a job, including fun and savings."),
            P("Um ponto de partida famoso é a **regra 50/30/20**: até 50% da renda em necessidades, até 30% em desejos e pelo menos 20% guardados. Com renda menor, as necessidades costumam pesar mais, e tudo bem: o importante é o mês fechar e a reserva começar, nem que seja com pouco. E guarde **assim que o dinheiro entra** (pague-se primeiro), não com o que sobrar no fim.",
              "A well-known starting point is the **50/30/20 rule**: up to 50% of income on needs, up to 30% on wants and at least 20% saved. On a lower income, needs usually weigh more, and that's fine: what matters is that the month closes and savings start, even small. And save **as soon as money comes in** (pay yourself first), not with what's left at the end."),
        ],
        "termos": [
            termo("Orçamento", "Budget", "Plano que dá um destino a cada parte da renda do mês.", "A plan that gives every part of the month's income a job.",
                  "Antes do mês: tanto para casa, tanto para lazer, tanto para guardar.", "Before the month: this much for home, this much for fun, this much to save.",
                  "A planilha que Nara mostra a Penguin na Cooperativa.", "The sheet Nara shows Penguin at the Cooperative."),
            termo("Regra 50/30/20", "50/30/20 rule", "Referência: 50% necessidades, 30% desejos, 20% reserva. Ponto de partida, não lei.", "A guide: 50% needs, 30% wants, 20% savings. A starting point, not a law.",
                  "Renda de ₳ 2.000: ₳ 1.000, ₳ 600 e ₳ 400.", "₳ 2,000 income: ₳ 1,000, ₳ 600 and ₳ 400."),
            termo("Vazamento", "Money leak", "Gasto pequeno e repetido que, somado, pesa muito no mês.", "A small, repeated cost that adds up to a lot over the month.",
                  "Um café todo dia, taxas de entrega, assinaturas esquecidas.", "A coffee every day, delivery fees, forgotten subscriptions.",
                  "Os lanches de Penguin no caminho do estaleiro.", "Penguin's snacks on the way to the dockyard."),
            termo("Pagar-se primeiro", "Pay yourself first", "Separar o dinheiro da reserva no dia em que a renda entra, antes de gastar.", "Moving savings aside the day income arrives, before spending.",
                  "Salário caiu: ₳ 200 vão logo para a poupança.", "Paycheck in: ₳ 200 goes straight to savings."),
        ],
        "exemplo": {
            "contexto": P("Téo recebeu ₳ 2.000 neste mês e quer ver como ficaria a regra 50/30/20.", "Téo earned ₳ 2,000 this month and wants to see what the 50/30/20 rule would look like."),
            "passos": [P("50% de 2.000 = **₳ 1.000** para necessidades (casa, mercado, transporte).", "50% of 2,000 = **₳ 1,000** for needs (home, groceries, transport)."),
                       P("30% = **₳ 600** para desejos. 20% = **₳ 400** guardados no dia em que o dinheiro entra.", "30% = **₳ 600** for wants. 20% = **₳ 400** saved the day the money arrives.")],
            "conclusao": P("Se as necessidades de Téo passarem de ₳ 1.000, ele ajusta os desejos ou começa guardando menos que 20%. A regra orienta; o orçamento é dele.", "If Téo's needs go over ₳ 1,000, he trims wants or starts saving less than 20%. The rule guides; the budget is his."),
        },
        "confira": {
            "pergunta": P("Para que serve um orçamento?", "What is a budget for?"),
            "opcoes": [op("Para proibir todo gasto com lazer", "To ban all spending on fun", False, "Lazer pode e deve caber no orçamento. A ideia é escolher quanto.", "Fun can and should fit in a budget. The idea is to choose how much."),
                       op("Para dar um destino ao dinheiro antes de gastar", "To give money a job before spending it", True, "Isso: decidir antes, em vez de descobrir no fim do mês.", "Right: decide first, instead of finding out at month end."),
                       op("Para anotar os gastos depois que o mês acabou", "To note down spending after the month is over", False, "Anotar ajuda, mas orçamento é plano: vem antes.", "Tracking helps, but a budget is a plan: it comes first.")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("Este é o seu mês, Penguin, do jeito que você gastou. As contas fixas não mudam este mês. Quero que você **separe ₳ 210 para a reserva** (10% da renda) e o mês ainda feche.", "This is your month, Penguin, the way you spent it. The fixed bills can't change this month. I want you to **set aside ₳ 210 for savings** (10% of income) and still have the month close.")],
            "previsao": {"pergunta": P("De onde é mais fácil tirar esses ₳ 210?", "Where is it easiest to find that ₳ 210?"),
                         "opcoes": [P("Do aluguel", "From rent"), P("Dos desejos: lanches, lazer, streaming", "From wants: snacks, fun, streaming"), P("Do mercado, cortando pela metade", "From groceries, cutting them in half")], "certa": 1,
                         "explica": P("O aluguel é fixo e o mercado é necessidade. Os desejos são variáveis e escolhidos: é ali que o ajuste é mais rápido e menos doloroso.", "Rent is fixed and groceries are a need. Wants are variable and chosen: that's where adjusting is fastest and least painful.")},
            "bancada": {"tipo": "orcamento", "titulo": P("Orçamento de Penguin · renda líquida ₳ 2.100", "Penguin's budget · take-home pay ₳ 2,100"), "renda": 2100, "categorias": CATS_ORC,
                        "instrucao": P("Mova as faixas (ou use as setas do teclado) até a reserva chegar a ₳ 210 sem o mês ficar no vermelho.", "Move the sliders (or use the arrow keys) until savings reach ₳ 210 without the month going into the red."),
                        "meta": {"condicoes": [{"stat": "reserva", "op": ">=", "valor": 210}, {"stat": "saldo", "op": ">=", "valor": 0}]},
                        "solucao": {"reserva": 210, "lanches": 200, "lazer": 250}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Comece subindo a reserva para ₳ 210 e veja quanto falta na linha da sobra.", "Start by raising savings to ₳ 210 and see how much is missing on the left-over line."),
                       P("Agora baixe os desejos (lanches e lazer) até a sobra voltar a ficar positiva.", "Now lower the wants (snacks and fun) until the left-over line is positive again."),
                       P("Exemplo resolvido: reserva ₳ 210, lanches ₳ 200 e lazer ₳ 250. Sobram ₳ 55 e o mês fecha.", "Worked example: savings ₳ 210, snacks ₳ 200 and fun ₳ 250. ₳ 55 is left and the month closes.")],
            "concluir": P("O mês fechou com reserva. Repare que o lazer continuou lá, só menor.", "The month closed with savings. Notice that fun is still there, just smaller."),
            "regra": P("Primeiro a reserva, depois os desejos se ajustam ao que sobra.", "Savings first; then wants adjust to what's left."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Os vazamentos são traiçoeiros porque cada um parece pequeno. Penguin compra um café de **₳ 9** em cada um dos **22 dias** de trabalho do mês.", "Leaks are sneaky because each one looks small. Penguin buys a **₳ 9** coffee on each of the **22 working days** of the month.")],
            "previsao": {"pergunta": P("Em um ano, esse café custa uns…", "Over a year, that coffee costs about…"),
                         "opcoes": [P("₳ 200", "₳ 200"), P("₳ 1.000", "₳ 1,000"), P("₳ 2.400", "₳ 2,400")], "certa": 2,
                         "explica": P("9 × 22 = 198 por mês; × 12 = 2.376 por ano. Pequeno por dia, grande no ano.", "9 × 22 = 198 a month; × 12 = 2,376 a year. Small per day, big per year.")},
            "resposta": {"tipo": "numero", "pergunta": P("Quanto Penguin gasta com o café em 12 meses?", "How much does Penguin spend on coffee over 12 months?"), "valor": 2376, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 198, "fb": P("Esse é o gasto de um mês. Falta multiplicar por 12.", "That's one month's spending. Multiply by 12.")},
                                   {"valor": 108, "fb": P("Você fez 9 × 12. Faltou contar os 22 dias de cada mês.", "You did 9 × 12. You left out the 22 days of each month.")}]},
            "pistas": [P("Primeiro o mês: preço × dias.", "First the month: price × days."),
                       P("Depois o ano: valor do mês × 12.", "Then the year: the month's amount × 12."),
                       P("Exemplo resolvido: 9 × 22 = 198; 198 × 12 = 2.376.", "Worked example: 9 × 22 = 198; 198 × 12 = 2,376.")],
            "concluir": P("Não quer dizer que o café é proibido. Quer dizer que vale **escolher** esse gasto sabendo o tamanho dele.", "It doesn't mean coffee is forbidden. It means it's worth **choosing** that cost knowing its size."),
            "regra": P("Gasto pequeno repetido vira gasto grande: multiplique pelo mês e pelo ano antes de decidir.", "A small cost repeated becomes a big one: multiply by the month and the year before deciding."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Olhe o orçamento novo pela régua 50/30/20.", "Look at the new budget against the 50/30/20 guide.")],
            "dados": {"legenda": P("Orçamento ajustado de Penguin (renda ₳ 2.100)", "Penguin's adjusted budget (income ₳ 2,100)"),
                      "colunas": [P("grupo", "group"), P("valor", "amount"), P("% da renda", "% of income"), P("referência", "guide")],
                      "linhas": [[P("Necessidades", "Needs"), "₳ 1.325", "63%", "50%"], [P("Desejos", "Wants"), "₳ 510", "24%", "30%"], [P("Reserva", "Savings"), "₳ 210", "10%", "20%"], [P("Sobra", "Left over"), "₳ 55", "3%", "—"]]},
            "resposta": {"tipo": "escolha", "pergunta": P("As necessidades passam de 50%. O que isso quer dizer?", "Needs are over 50%. What does that mean?"), "opcoes": [
                op("Que Penguin errou e precisa trocar de quarto já", "That Penguin got it wrong and must move rooms right away", False, "Pode ser um objetivo no futuro, mas não é obrigatório agora: o mês fecha e a reserva começou.", "It could be a future goal, but it isn't required now: the month closes and savings have started."),
                op("Que a regra é ponto de partida: com renda menor as necessidades pesam mais; o importante é fechar o mês e aumentar a reserva aos poucos", "That the rule is a starting point: on a lower income needs weigh more; what matters is closing the month and growing savings bit by bit", True, "Isso. Com o tempo, cada aumento de renda pode ir em parte para a reserva, até chegar perto dos 20%.", "Right. Over time, part of each pay rise can go to savings, until it gets close to 20%."),
                op("Que é melhor parar de guardar até as necessidades caírem para 50%, porque a regra só funciona com os números exatos", "That it's better to stop saving until needs drop to 50%, because the rule only works with the exact numbers", False, "Parar de guardar deixa Penguin sem proteção para imprevistos. Guardar pouco é melhor que nada.", "Stopping saving leaves Penguin unprotected against surprises. Saving a little beats nothing."),
            ]},
            "pistas": [P("A regra 50/30/20 é uma referência, não uma prova.", "The 50/30/20 rule is a guide, not a test."),
                       P("O mês fecha? A reserva existe? Então o orçamento funciona.", "Does the month close? Do savings exist? Then the budget works."),
                       P("Exemplo resolvido: 63% de necessidades é comum em renda inicial. O plano é manter o mês fechado e subir a reserva a cada aumento.", "Worked example: 63% on needs is common on a starting income. The plan is to keep the month closed and raise savings with each rise.")],
            "regra": P("A 50/30/20 orienta; o orçamento bom é o que fecha o mês e faz a reserva crescer.", "50/30/20 guides; a good budget is one that closes the month and grows savings."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Num mês bom recebi **₳ 3.000**. Gastei ₳ 1.500 em necessidades fixas, ₳ 400 em mercado e transporte e **₳ 900 em desejos**. Sobraram só ₳ 200, e eu queria guardar **20%** da renda.", "In a good month I earned **₳ 3,000**. I spent ₳ 1,500 on fixed needs, ₳ 400 on groceries and transport and **₳ 900 on wants**. Only ₳ 200 was left, and I wanted to save **20%** of income.")],
        "resposta": {"tipo": "numero", "pergunta": P("Quantos austrais Téo precisa cortar dos desejos para guardar 20%?", "How many australs does Téo need to cut from wants to save 20%?"), "valor": 400, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                     "erros": [{"valor": 600, "fb": P("₳ 600 é o valor dos 20%. Mas Téo já tem ₳ 200 sobrando: falta cortar a diferença.", "₳ 600 is the 20%. But Téo already has ₳ 200 left: he only needs to cut the difference.")},
                               {"valor": 500, "fb": P("₳ 500 seria o novo valor dos desejos. A pergunta é quanto cortar.", "₳ 500 would be the new amount for wants. The question is how much to cut.")}]},
        "pistas": [P("20% de 3.000 é quanto?", "What's 20% of 3,000?"),
                   P("Téo já tem ₳ 200 de sobra. Quanto falta para chegar aos 20%?", "Téo already has ₳ 200 left. How much more is needed to reach 20%?"),
                   P("Exemplo resolvido: 20% de 3.000 = 600. Já sobram 200, então faltam 400: os desejos caem de ₳ 900 para ₳ 500.", "Worked example: 20% of 3,000 = 600. 200 is already left, so 400 is missing: wants drop from ₳ 900 to ₳ 500.")],
        "regra": P("Para guardar mais: defina o valor da reserva e ajuste os desejos para caber.", "To save more: set the savings amount and adjust wants to fit."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("O que é “pagar-se primeiro”?", "What does “pay yourself first” mean?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Separar a reserva no dia em que o dinheiro entra", "Moving savings aside the day the money comes in", True, "Isso: guardar antes de gastar, não com o que sobrar.", "Right: save before spending, not with what's left."),
                     op("Gastar primeiro com o que você gosta", "Spending first on what you like", False, "É o contrário: a reserva vem antes dos desejos.", "It's the opposite: savings come before wants."),
                     op("Guardar o que sobrar no fim do mês", "Saving whatever is left at month end", False, "No fim do mês quase nunca sobra. Por isso a reserva vem primeiro.", "At month end there's almost never anything left. That's why savings come first.")]}}],
    "diario": P("Orçamento é dar um destino a cada austral antes do mês começar. A regra 50/30/20 (necessidades, desejos, reserva) é ponto de partida. Pague-se primeiro: a reserva sai no dia em que a renda entra, e os desejos se ajustam ao resto. Vazamentos: multiplique o gasto pequeno pelo mês e pelo ano.",
                "A budget gives every austral a job before the month starts. The 50/30/20 rule (needs, wants, savings) is a starting point. Pay yourself first: savings go aside the day income arrives, and wants adjust to the rest. Leaks: multiply the small cost by the month and the year."),
}

# ===================================================================================================
# MUNDO 02 · GOALS
# Meta de Penguin: o curso de mergulho profissional, ₳ 1.800. Capacidade de poupar: ₳ 210 por mês.
# ===================================================================================================
meta_data = {
    "id": "meta-com-data", "mundo": "02", "quem": "penguin",
    "titulo": P("Meta com data", "A goal with a date"),
    "seo": seo("como-definir-metas-financeiras",
               "Como definir metas financeiras com prazo: aula grátis", "How to set financial goals with a deadline: free lesson",
               "Transforme um sonho em meta financeira com valor, prazo e quanto guardar por mês. Simule no gráfico quantos meses faltam. Educação financeira grátis, do zero.",
               "Turn a dream into a financial goal with an amount, a deadline and how much to save each month. Simulate on the chart how many months are left. Free personal finance, from zero."),
    "abertura": P("No estaleiro, os mergulhadores com **certificado profissional** ganham mais e escolhem os turnos. O curso custa **₳ 1.800**. Penguin quer muito, mas “um dia eu faço” nunca chega. Hora de transformar o sonho em meta.",
                  "At the dockyard, divers with a **professional certificate** earn more and pick their shifts. The course costs **₳ 1,800**. Penguin really wants it, but “someday” never comes. Time to turn the dream into a goal."),
    "licao": {
        "ideia": [
            P("Um desejo vira **meta** quando tem três peças: **quanto** custa, **até quando** (o prazo) e **quanto guardar por mês**. Com duas delas, a conta dá a terceira.",
              "A wish becomes a **goal** when it has three pieces: **how much** it costs, **by when** (the deadline) and **how much to save each month**. With two of them, the maths gives the third."),
            P("A conta básica é uma divisão: valor que falta ÷ meses = quanto guardar por mês. Se o resultado não cabe no orçamento, mexa numa das peças: estique o prazo, baixe o valor ou ajuste outro gasto.",
              "The basic calculation is a division: amount still needed ÷ months = how much to save each month. If the result doesn't fit the budget, change one piece: extend the deadline, lower the amount or adjust another cost."),
        ],
        "termos": [
            termo("Meta financeira", "Financial goal", "Objetivo com valor, prazo e plano de quanto guardar.", "An objective with an amount, a deadline and a plan for how much to save.",
                  "“₳ 1.200 para a bicicleta até dezembro, guardando ₳ 150 por mês.”", "“₳ 1,200 for the bike by December, saving ₳ 150 a month.”",
                  "O curso de mergulho de Penguin: ₳ 1.800.", "Penguin's diving course: ₳ 1,800."),
            termo("Prazo", "Deadline", "Quantos meses até a data em que você quer a meta pronta.", "How many months until the date you want the goal reached.",
                  "Daqui a 8 meses.", "8 months from now."),
            termo("Aporte mensal", "Monthly contribution", "Quanto você guarda para a meta todo mês.", "How much you put aside for the goal every month.",
                  "₳ 150 todo dia 5, assim que o salário cai.", "₳ 150 every 5th, as soon as pay arrives."),
        ],
        "exemplo": {
            "contexto": P("Téo quer uma bicicleta de ₳ 1.200 em 8 meses.", "Téo wants a ₳ 1,200 bike in 8 months."),
            "passos": [P("Quanto por mês: 1.200 ÷ 8 = **₳ 150**.", "How much a month: 1,200 ÷ 8 = **₳ 150**."),
                       P("No gráfico, cada coluna é um mês guardado. A linha tracejada é a meta.", "On the chart, each column is a month saved. The dashed line is the goal.")],
            "bancada": {"tipo": "meta", "modo": "prazo", "titulo": P("Meta da bicicleta", "Bike goal"), "alvo": 1200, "porMes": {"min": 50, "max": 300, "passo": 10, "valor": 150}, "limite": 24},
            "conclusao": P("Mexa na faixa: guardando mais, o prazo encolhe; guardando menos, estica.", "Move the slider: save more and the deadline shrinks; save less and it stretches."),
        },
        "confira": {
            "pergunta": P("Uma meta de ₳ 900 em 6 meses pede guardar quanto por mês?", "A ₳ 900 goal in 6 months means saving how much a month?"),
            "opcoes": [op("₳ 90", "₳ 90", False, "Isso daria 10 meses. Divida 900 por 6.", "That would take 10 months. Divide 900 by 6."),
                       op("₳ 150", "₳ 150", True, "900 ÷ 6 = 150.", "900 ÷ 6 = 150."),
                       op("₳ 600", "₳ 600", False, "Isso é muito mais do que precisa. Divida 900 por 6.", "That's far more than needed. Divide 900 by 6.")],
        },
    },
    "etapas": [
        {
            "quem": "penguin",
            "pergunta": [P("Comecei guardando **₳ 100 por mês** para o curso de ₳ 1.800.", "I started saving **₳ 100 a month** for the ₳ 1,800 course.")],
            "previsao": {"pergunta": P("Guardando ₳ 100 por mês, Penguin chega aos ₳ 1.800 em…", "Saving ₳ 100 a month, Penguin reaches ₳ 1,800 in…"),
                         "opcoes": [P("9 meses", "9 months"), P("18 meses", "18 months"), P("12 meses", "12 months")], "certa": 1,
                         "explica": P("1.800 ÷ 100 = 18 meses: um ano e meio. Muita gente chuta bem menos.", "1,800 ÷ 100 = 18 months: a year and a half. Many people guess far less.")},
            "bancada": {"tipo": "meta", "modo": "prazo", "titulo": P("Meta do curso de mergulho", "Diving course goal"), "alvo": 1800, "porMes": {"min": 50, "max": 400, "passo": 10, "valor": 100}, "limite": 24,
                        "instrucao": P("Veja quantos meses leva com ₳ 100 e depois ajuste o aporte para chegar em **até 9 meses**.", "See how many months it takes at ₳ 100, then adjust the contribution to get there in **9 months or less**."),
                        "meta": {"condicoes": [{"stat": "meses", "op": "<=", "valor": 9}]}, "solucao": {"porMes": 200}},
            "resposta": {"tipo": "meta"},
            "pistas": [P("Arraste a faixa “Guardar por mês” para a direita e observe o número de meses.", "Drag the “Save each month” slider to the right and watch the number of months."),
                       P("Para 9 meses: 1.800 ÷ 9 = ?", "For 9 months: 1,800 ÷ 9 = ?"),
                       P("Exemplo resolvido: ₳ 200 por mês × 9 meses = ₳ 1.800.", "Worked example: ₳ 200 a month × 9 months = ₳ 1,800.")],
            "concluir": P("Dobrar o aporte cortou o prazo pela metade: de 18 para 9 meses.", "Doubling the contribution halved the deadline: from 18 to 9 months."),
            "regra": P("Por mês = valor da meta ÷ meses. Quem mexe no aporte mexe no prazo.", "Per month = goal amount ÷ months. Change the contribution and you change the deadline."),
        },
        {
            "quem": "penguin",
            "pergunta": [P("Esqueci de contar: eu já tinha **₳ 450** guardados de gorjetas. Então faltam menos. Se eu guardar **₳ 150 por mês**…", "I forgot: I already had **₳ 450** saved from tips. So less is missing. If I save **₳ 150 a month**…")],
            "resposta": {"tipo": "numero", "pergunta": P("Em quantos meses Penguin completa os ₳ 1.800?", "In how many months does Penguin reach ₳ 1,800?"), "valor": 9, "tol": 0, "unidade": P("meses", "months"), "casas": 0,
                         "erros": [{"valor": 12, "fb": P("Você dividiu 1.800 por 150, mas Penguin já tem ₳ 450. Divida só o que falta.", "You divided 1,800 by 150, but Penguin already has ₳ 450. Divide only what's missing.")},
                                   {"valor": 3, "fb": P("Você dividiu 450 por 150. A conta é com o que **falta**: 1.800 − 450.", "You divided 450 by 150. Use what's **missing**: 1,800 − 450.")}]},
            "pistas": [P("Quanto falta? 1.800 − 450.", "How much is missing? 1,800 − 450."),
                       P("Agora divida o que falta pelo aporte mensal.", "Now divide what's missing by the monthly contribution."),
                       P("Exemplo resolvido: faltam 1.350; 1.350 ÷ 150 = 9 meses.", "Worked example: 1,350 is missing; 1,350 ÷ 150 = 9 months.")],
            "regra": P("Conte o que você já tem: meses = (meta − já guardado) ÷ aporte.", "Count what you already have: months = (goal − already saved) ÷ contribution."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Más notícias: o curso só tem turma daqui a **6 meses**, e depois só no ano que vem. Faltam ₳ 1.350. Para chegar em 6 meses, Penguin teria que guardar ₳ 225 por mês, mas a sobra do orçamento é **₳ 210**.", "Bad news: the course only has a class in **6 months**, and then not until next year. ₳ 1,350 is missing. To get there in 6 months, Penguin would need to save ₳ 225 a month, but the budget's room is **₳ 210**.")],
            "resposta": {"tipo": "escolha", "pergunta": P("O que faz mais sentido?", "What makes most sense?"), "opcoes": [
                op("Pagar o curso no cartão agora, em quantas parcelas der, e ver depois como encaixar isso no orçamento do mês", "Put the course on the card now, in as many payments as possible, and figure out the budget later", False, "Isso troca uma meta por uma dívida com juros. Primeiro vale tentar mexer nas peças da meta.", "That swaps a goal for a debt with interest. First it's worth trying to move the goal's pieces."),
                op("Mexer numa das peças: achar ₳ 15 por mês nos desejos (ou um trabalho extra), ou esperar a turma seguinte", "Move one of the pieces: find ₳ 15 a month in wants (or extra work), or wait for the next class", True, "Isso. ₳ 15 por mês é um lanche a menos por semana. Se não der, esticar o prazo também é um plano.", "Right. ₳ 15 a month is one fewer snack a week. If that doesn't work, extending the deadline is also a plan."),
                op("Desistir do curso, porque a conta não fecha", "Give up on the course, because the numbers don't work", False, "A diferença é pequena (₳ 15 por mês). Meta se ajusta, não precisa ser abandonada.", "The gap is small (₳ 15 a month). Goals can be adjusted, not abandoned."),
            ]},
            "pistas": [P("Quanto falta por mês? 225 − 210.", "How much is missing per month? 225 − 210."),
                       P("As três peças da meta: valor, prazo, aporte. Qual dá para mexer?", "The goal's three pieces: amount, deadline, contribution. Which can move?"),
                       P("Exemplo resolvido: faltam ₳ 15 por mês. Um lanche a menos por semana resolve; ou a turma do ano que vem, guardando com folga.", "Worked example: ₳ 15 a month is missing. One fewer snack a week fixes it; or next year's class, saving comfortably.")],
            "regra": P("Se a meta não cabe, ajuste uma peça (valor, prazo ou aporte) antes de pensar em dívida.", "If a goal doesn't fit, adjust a piece (amount, deadline or contribution) before thinking about debt."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Quero um notebook de **₳ 3.000** daqui a **10 meses**, para organizar os pedidos de conserto. Já tenho **₳ 600** guardados.", "I want a **₳ 3,000** laptop in **10 months**, to organise repair orders. I already have **₳ 600** saved.")],
        "resposta": {"tipo": "numero", "pergunta": P("Quanto Téo precisa guardar por mês?", "How much does Téo need to save each month?"), "valor": 240, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                     "erros": [{"valor": 300, "fb": P("Você dividiu 3.000 por 10. Desconte os ₳ 600 que Téo já tem.", "You divided 3,000 by 10. Take off the ₳ 600 Téo already has.")},
                               {"valor": 2400, "fb": P("Esse é o total que falta. Agora divida pelos 10 meses.", "That's the total missing. Now divide by the 10 months.")}]},
        "pistas": [P("Quanto falta? 3.000 − 600.", "How much is missing? 3,000 − 600."),
                   P("Divida o que falta pelo número de meses.", "Divide what's missing by the number of months."),
                   P("Exemplo resolvido: faltam 2.400; 2.400 ÷ 10 = ₳ 240 por mês.", "Worked example: 2,400 is missing; 2,400 ÷ 10 = ₳ 240 a month.")],
        "regra": P("Aporte = (meta − já guardado) ÷ meses.", "Contribution = (goal − already saved) ÷ months."),
    },
    "revisao": [{"quem": "penguin", "pergunta": P("Qual destas é uma meta financeira completa?", "Which of these is a complete financial goal?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("“Quero ter mais dinheiro”", "“I want more money”", False, "Falta valor, prazo e aporte.", "It's missing an amount, a deadline and a contribution."),
                     op("“₳ 1.200 para a bicicleta em 8 meses, guardando ₳ 150 por mês”", "“₳ 1,200 for the bike in 8 months, saving ₳ 150 a month”", True, "Tem as três peças.", "It has all three pieces."),
                     op("“Vou economizar quando sobrar”", "“I'll save when there's something left”", False, "Sem valor nem prazo, e esperando sobrar: quase nunca acontece.", "No amount, no deadline, and waiting for leftovers: it almost never happens.")]}}],
    "diario": P("Meta tem três peças: valor, prazo e aporte mensal. Aporte = (meta − já guardado) ÷ meses. Se a meta não cabe no orçamento, mexa numa peça (valor, prazo ou aporte) antes de pensar em dívida.",
                "A goal has three pieces: amount, deadline and monthly contribution. Contribution = (goal − already saved) ÷ months. If the goal doesn't fit the budget, move a piece (amount, deadline or contribution) before thinking about debt."),
}

imprevisto = {
    "id": "o-imprevisto", "mundo": "02", "quem": "nara",
    "titulo": P("O imprevisto", "The unexpected"),
    "seo": seo("reserva-de-emergencia",
               "Reserva de emergência: quanto guardar e onde deixar (aula grátis)", "Emergency fund: how much to save and where to keep it (free lesson)",
               "Entenda o que é reserva de emergência, por que ela protege suas metas, quanto guardar (3 a 6 meses de gastos essenciais) e simule um imprevisto. Educação financeira grátis.",
               "Understand what an emergency fund is, why it protects your goals, how much to save (3 to 6 months of essential costs) and simulate a surprise expense. Free personal finance."),
    "abertura": P("Penguin está animado com o plano do curso, até que a roupa de mergulho rasga no meio de um serviço. Conserto: **₳ 600**. Nara já tinha avisado: **a vida não segue o orçamento**.",
                  "Penguin is excited about the course plan, until the diving suit tears in the middle of a job. Repair: **₳ 600**. Nara had warned: **life doesn't follow the budget**."),
    "licao": {
        "ideia": [
            P("**Imprevistos** acontecem com todo mundo: algo quebra, uma consulta, um mês sem renda. Sem dinheiro separado para eles, o imprevisto come a meta ou vira **dívida**, que costuma ser cara.",
              "**Surprise expenses** happen to everyone: something breaks, a doctor's visit, a month without income. Without money set aside for them, the surprise eats your goal or becomes **debt**, which is usually expensive."),
            P("A **reserva de emergência** é esse dinheiro separado: guardado num lugar seguro e fácil de sacar, usado só para imprevistos. Uma referência comum é juntar de **3 a 6 meses de gastos essenciais**. Parece muito, e é: começa-se com uma primeira meta pequena, como um mês.",
              "An **emergency fund** is that money set aside: kept somewhere safe and easy to withdraw, used only for surprises. A common guide is to build up **3 to 6 months of essential costs**. It sounds like a lot, and it is: you start with a small first target, like one month."),
        ],
        "termos": [
            termo("Imprevisto", "Surprise expense", "Gasto que não estava no plano e não dá para adiar.", "A cost that wasn't in the plan and can't be put off.",
                  "Geladeira quebrada, remédio, conserto do carro.", "A broken fridge, medicine, a car repair.",
                  "A roupa de mergulho de Penguin rasgou.", "Penguin's diving suit tore."),
            termo("Reserva de emergência", "Emergency fund", "Dinheiro separado, seguro e fácil de sacar, só para imprevistos.", "Money set aside, safe and easy to withdraw, only for surprises.",
                  "Uma conta à parte que não se mistura com o dia a dia.", "A separate account that doesn't mix with daily spending.",
                  "A caixinha de Penguin na Cooperativa do Porto.", "Penguin's pot at the Harbour Cooperative."),
            termo("Gastos essenciais", "Essential costs", "O que você precisa pagar todo mês para viver: casa, comida, transporte, contas básicas.", "What you must pay every month to live: home, food, transport, basic bills.",
                  "Sem lazer nem compras por impulso.", "Without fun or impulse buys.",
                  "Os ₳ 1.325 de necessidades do orçamento de Penguin.", "The ₳ 1,325 of needs in Penguin's budget."),
        ],
        "exemplo": {
            "contexto": P("Os gastos essenciais de Téo são ₳ 1.200 por mês.", "Téo's essential costs are ₳ 1,200 a month."),
            "passos": [P("Primeira meta: **1 mês** = ₳ 1.200.", "First target: **1 month** = ₳ 1,200."),
                       P("Referência: de 3 a 6 meses = de **₳ 3.600** a **₳ 7.200**.", "Guide: 3 to 6 months = **₳ 3,600** to **₳ 7,200**.")],
            "conclusao": P("A reserva cresce aos poucos. O importante é ela existir antes do próximo imprevisto.", "The fund grows bit by bit. What matters is that it exists before the next surprise."),
        },
        "confira": {
            "pergunta": P("Onde faz mais sentido deixar a reserva de emergência?", "Where does it make most sense to keep the emergency fund?"),
            "opcoes": [op("Misturada ao dinheiro do dia a dia, para usar quando quiser", "Mixed with everyday money, to use whenever", False, "Misturada, ela some nos gastos do mês.", "Mixed in, it disappears into monthly spending."),
                       op("Num lugar seguro, separado e fácil de sacar", "Somewhere safe, separate and easy to withdraw", True, "Isso: segura, à parte e disponível no dia do imprevisto.", "Right: safe, separate and available on the day of the surprise."),
                       op("Num investimento que promete muito, mas só libera daqui a anos", "In an investment that promises a lot but only pays out in years", False, "Imprevisto não espera: a reserva precisa estar disponível rápido.", "Surprises don't wait: the fund needs to be available quickly.")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("Penguin consegue poupar **₳ 210 por mês**. Hoje vai tudo para o curso (₳ 1.800). No mês 5 vem o conserto de **₳ 600**. Que tal dividir: uma parte para uma reserva de até ₳ 600, o resto para o curso?", "Penguin can save **₳ 210 a month**. Right now it all goes to the course (₳ 1,800). In month 5 the **₳ 600** repair arrives. How about splitting: part to a fund of up to ₳ 600, the rest to the course?")],
            "previsao": {"pergunta": P("Sem reserva nenhuma, o conserto de ₳ 600 vai…", "With no fund at all, the ₳ 600 repair will…"),
                         "opcoes": [P("não mudar nada no plano do curso", "change nothing in the course plan"), P("sair do dinheiro do curso e atrasar a meta", "come out of the course money and delay the goal"), P("ser pago pela Cooperativa", "be paid by the Cooperative")], "certa": 1,
                         "explica": P("Sem reserva, o único dinheiro guardado é o do curso: o conserto sai dali e a meta volta para trás.", "With no fund, the only money saved is the course money: the repair comes out of it and the goal slips back.")},
            "bancada": {"tipo": "meta", "modo": "reserva", "titulo": P("Curso e reserva de Penguin", "Penguin's course and fund"), "alvo": 1800, "capacidade": 210, "reservaAlvo": 600,
                        "paraReserva": {"valor": 0, "passo": 10}, "limite": 24,
                        "imprevistos": [{"mes": 5, "valor": 600, "texto": P("a roupa de mergulho rasga", "the diving suit tears")}],
                        "instrucao": P("Primeiro observe o mês 5 sem reserva. Depois mande uma parte dos ₳ 210 para a reserva até o conserto ser **pago inteiro pela reserva**.", "First look at month 5 with no fund. Then send part of the ₳ 210 to the fund until the repair is **paid entirely from the fund**."),
                        "meta": {"condicoes": [{"stat": "cobertos", "op": ">=", "valor": 1}]}, "solucao": {"paraReserva": 120}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Com a reserva, o curso demorou um pouco mais. Valeu a pena?", "With the fund, the course took a bit longer. Was it worth it?"), "opcoes": [
                op("Não: o curso atrasou, então a reserva só atrapalhou; era melhor ter posto tudo no curso e pedido emprestado", "No: the course got delayed, so the fund only got in the way; better to put it all in the course and borrow", False, "O dinheiro do curso ficou intacto e Penguin continua protegido. Sem reserva, um imprevisto maior viraria dívida.", "The course money stayed untouched and Penguin is still protected. Without a fund, a bigger surprise would become debt."),
                op("Sim: o conserto não tocou no dinheiro do curso, e a reserva volta a crescer para o próximo imprevisto", "Yes: the repair didn't touch the course money, and the fund builds back up for the next surprise", True, "Isso. A reserva não acelera metas: ela protege as metas e evita dívida.", "Right. A fund doesn't speed up goals: it protects goals and avoids debt."),
            ]},
            "pistas": [P("Arraste a faixa da reserva para a direita e olhe a linha “Imprevistos cobertos pela reserva”.", "Drag the fund slider to the right and look at the “Surprises covered by savings” line."),
                       P("A reserva precisa ter ₳ 600 no mês 5. Quanto por mês dá ₳ 600 em 5 meses?", "The fund needs ₳ 600 by month 5. How much a month makes ₳ 600 in 5 months?"),
                       P("Exemplo resolvido: ₳ 120 por mês para a reserva (₳ 90 para o curso). No mês 5 a reserva tem ₳ 600 e paga o conserto inteiro.", "Worked example: ₳ 120 a month to the fund (₳ 90 to the course). By month 5 the fund has ₳ 600 and pays the whole repair.")],
            "regra": P("A reserva não acelera a meta: ela impede que o imprevisto coma a meta ou vire dívida.", "A fund doesn't speed up a goal: it stops a surprise from eating the goal or becoming debt."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Agora o tamanho de uma reserva completa. Os gastos essenciais de Penguin são **₳ 1.325** por mês.", "Now the size of a full fund. Penguin's essential costs are **₳ 1,325** a month.")],
            "resposta": {"tipo": "numero", "pergunta": P("Quanto é uma reserva de 3 meses de gastos essenciais?", "How much is a fund of 3 months of essential costs?"), "valor": 3975, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 1325, "fb": P("Esse é um mês só. A pergunta pede 3 meses.", "That's just one month. The question asks for 3 months.")},
                                   {"valor": 7950, "fb": P("Esse seria o valor de 6 meses. A pergunta pede 3.", "That would be 6 months. The question asks for 3.")},
                                   {"valor": 6300, "fb": P("Você usou a renda inteira (₳ 2.100). A reserva se mede pelos gastos **essenciais**.", "You used the whole income (₳ 2,100). The fund is measured by **essential** costs.")}]},
            "pistas": [P("Reserva = gastos essenciais do mês × número de meses.", "Fund = monthly essential costs × number of months."),
                       P("1.325 × 3 = ?", "1,325 × 3 = ?"),
                       P("Exemplo resolvido: 1.325 × 3 = 3.975.", "Worked example: 1,325 × 3 = 3,975.")],
            "concluir": P("Com ₳ 210 por mês, isso leva quase dois anos. Por isso se começa com uma meta pequena e se sobe aos poucos.", "At ₳ 210 a month, that takes almost two years. That's why you start with a small target and build up."),
            "regra": P("Reserva completa: de 3 a 6 meses de gastos essenciais. Comece com uma meta pequena.", "Full fund: 3 to 6 months of essential costs. Start with a small target."),
        },
        {
            "quem": "teo",
            "pergunta": [P("Penguin, vi um fone em promoção por **₳ 400**, só hoje! Você tem ₳ 600 na reserva…", "Penguin, I saw headphones on sale for **₳ 400**, today only! You have ₳ 600 in the fund…")],
            "resposta": {"tipo": "escolha", "pergunta": P("O que Penguin deve fazer?", "What should Penguin do?"), "opcoes": [
                op("Usar a reserva: promoção também é imprevisto, e dá para repor o dinheiro depois", "Use the fund: a sale is a surprise too, and the money can always be put back later on", False, "Promoção não é imprevisto. Se a roupa rasgar de novo amanhã, não haverá reserva.", "A sale isn't a surprise expense. If the suit tears again tomorrow, there'll be no fund."),
                op("Não usar a reserva; se quiser o fone, criar uma meta própria para ele", "Not touch the fund; if Penguin wants the headphones, make a separate goal for them", True, "Isso. Reserva é só para imprevistos; desejos ganham metas próprias.", "Right. The fund is only for surprises; wants get their own goals."),
                op("Usar metade da reserva", "Use half the fund", False, "Metade da proteção some por um desejo. A regra é: reserva só para imprevisto.", "Half the protection disappears for a want. The rule is: the fund is only for surprises."),
            ]},
            "pistas": [P("O fone é um imprevisto ou um desejo?", "Are the headphones a surprise or a want?"),
                       P("Para que existe a reserva?", "What is the fund for?"),
                       P("Exemplo resolvido: “só hoje” é técnica de venda. O fone pode virar uma meta de ₳ 400, sem tocar na reserva.", "Worked example: “today only” is a sales technique. The headphones can become a ₳ 400 goal, without touching the fund.")],
            "regra": P("Reserva de emergência é só para imprevistos; desejos ganham metas próprias.", "An emergency fund is only for surprises; wants get their own goals."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Eu sou autônomo: tem mês que recebo bem, tem mês que quase não entra nada. Penguin tem salário fixo todo mês.", "I'm self-employed: some months I earn well, some months almost nothing comes in. Penguin has a fixed salary every month.")],
        "resposta": {"tipo": "escolha", "pergunta": P("Comparada à de Penguin, a reserva de Téo deve ser…", "Compared to Penguin's, Téo's fund should be…"), "opcoes": [
            op("Menor, porque nos meses bons ele ganha mais e consegue repor tudo bem rápido", "Smaller, because he earns more in good months and can build it back up very quickly", False, "Os meses bons não garantem os ruins. É justamente a renda instável que pede mais proteção.", "Good months don't guarantee the bad ones. It's precisely unstable income that needs more protection."),
            op("Maior, perto dos 6 meses de gastos ou mais, porque a renda dele é instável", "Bigger, around 6 months of costs or more, because his income is unstable", True, "Isso. A reserva também cobre os meses sem renda, não só as coisas que quebram.", "Right. The fund also covers months without income, not just things that break."),
            op("Igual: a regra vale para todo mundo do mesmo jeito", "The same: the rule applies the same way to everyone", False, "A referência de 3 a 6 meses se ajusta ao risco de cada um.", "The 3-to-6-month guide adjusts to each person's risk."),
        ]},
        "pistas": [P("Além de algo quebrar, que outro imprevisto Téo corre o risco de ter?", "Besides something breaking, what other surprise is Téo at risk of?"),
                   P("Quem tem mais chance de ficar meses sem renda precisa de mais ou de menos proteção?", "Does someone more likely to go months without income need more or less protection?"),
                   P("Exemplo resolvido: renda instável → reserva maior (6 meses ou mais), que também paga as contas nos meses fracos.", "Worked example: unstable income → bigger fund (6 months or more), which also pays the bills in weak months.")],
        "regra": P("Quanto mais instável a renda, maior a reserva.", "The less stable the income, the bigger the fund."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("Para que serve a reserva de emergência?", "What is an emergency fund for?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Para aproveitar promoções", "To catch sales", False, "Promoção é desejo. A reserva é para imprevistos.", "A sale is a want. The fund is for surprises."),
                     op("Para pagar imprevistos sem mexer nas metas nem fazer dívida", "To pay for surprises without touching goals or taking on debt", True, "Isso.", "Right."),
                     op("Para render o máximo possível, mesmo que o dinheiro fique preso", "To earn as much as possible, even if the money gets locked away", False, "Para a reserva, segurança e acesso rápido valem mais que rendimento alto.", "For the fund, safety and quick access matter more than high returns.")]}}],
    "diario": P("Imprevistos acontecem. A reserva de emergência é dinheiro separado, seguro e fácil de sacar, só para eles; não acelera metas, mas impede que o imprevisto coma a meta ou vire dívida. Referência: 3 a 6 meses de gastos essenciais, maior para quem tem renda instável. Comece pequeno.",
                "Surprises happen. An emergency fund is money set aside, safe and easy to withdraw, only for them; it doesn't speed up goals, but it stops surprises eating goals or becoming debt. Guide: 3 to 6 months of essential costs, more for unstable income. Start small."),
}

# ===================================================================================================
# MUNDO 03 · INTEREST
# ===================================================================================================
juros_sobre_juros = {
    "id": "juros-sobre-juros", "mundo": "03", "quem": "nara",
    "titulo": P("Juros sobre juros", "Interest on interest"),
    "seo": seo("juros-simples-e-compostos",
               "Juros simples e compostos: aula grátis com simulador", "Simple and compound interest: free lesson with a simulator",
               "Veja num gráfico a diferença entre juros simples e compostos, entenda por que a curva acelera e calcule juros compostos sem fórmula decorada. Educação financeira grátis, do zero.",
               "See on a chart the difference between simple and compound interest, understand why the curve speeds up and work out compound interest without memorised formulas. Free personal finance, from zero."),
    "abertura": P("A reserva de Penguin está na Cooperativa do Porto e **rende juros**. Nara mostra o extrato: o rendimento deste mês foi um pouco maior que o do mês passado, sem Penguin ter depositado nada a mais. **Como pode?**",
                  "Penguin's fund is at the Harbour Cooperative and **earns interest**. Nara shows the statement: this month's earnings were a little higher than last month's, without Penguin depositing anything more. **How come?**"),
    "licao": {
        "ideia": [
            P("**Juros** são o preço do dinheiro no tempo: quem empresta (ou deixa guardado no banco) recebe juros; quem pega emprestado paga juros. A **taxa** diz quanto, por período: 1% ao mês, 10% ao ano.",
              "**Interest** is the price of money over time: whoever lends (or leaves it at a bank) receives interest; whoever borrows pays it. The **rate** says how much, per period: 1% a month, 10% a year."),
            P("Nos **juros simples**, a taxa vale sempre sobre o valor inicial. Nos **juros compostos**, vale sobre o saldo, que já inclui os juros anteriores: são juros sobre juros. No começo a diferença é pequena; com o tempo, os compostos **aceleram**. E o mesmo mecanismo funciona contra você numa dívida.",
              "With **simple interest**, the rate always applies to the starting amount. With **compound interest**, it applies to the balance, which already includes earlier interest: interest on interest. At first the difference is small; over time, compound interest **speeds up**. And the same mechanism works against you in a debt."),
        ],
        "termos": [
            termo("Juros", "Interest", "O valor pago pelo uso do dinheiro durante um tempo.", "The amount paid for using money over a period of time.",
                  "Você empresta ₳ 100 e recebe ₳ 105 depois: ₳ 5 de juros.", "You lend ₳ 100 and get ₳ 105 back: ₳ 5 of interest.",
                  "O rendimento da caixinha de Penguin na Cooperativa.", "The earnings on Penguin's pot at the Cooperative."),
            termo("Taxa de juros", "Interest rate", "A porcentagem de juros por período (mês ou ano).", "The percentage of interest per period (month or year).",
                  "1% ao mês; 10% ao ano.", "1% a month; 10% a year."),
            termo("Juros compostos", "Compound interest", "Juros calculados sobre o saldo, que já inclui os juros anteriores.", "Interest calculated on the balance, which already includes earlier interest.",
                  "Ano 1: 1.000 → 1.100. Ano 2: 10% de 1.100 = 110 → 1.210.", "Year 1: 1,000 → 1,100. Year 2: 10% of 1,100 = 110 → 1,210."),
        ],
        "exemplo": {
            "contexto": P("₳ 1.000 a 10% ao ano, por 3 anos.", "₳ 1,000 at 10% a year, for 3 years."),
            "passos": [P("Simples: 10% de 1.000 = 100 todo ano → 1.100, 1.200, **1.300**.", "Simple: 10% of 1,000 = 100 every year → 1,100, 1,200, **1,300**."),
                       P("Compostos: 1.000 → 1.100 → 1.210 → **1.331**. O 2º ano rende 110, o 3º rende 121.", "Compound: 1,000 → 1,100 → 1,210 → **1,331**. Year 2 earns 110, year 3 earns 121.")],
            "bancada": {"tipo": "juros", "taxa": 0.10, "periodos": 3, "principal": 1000, "controles": []},
            "conclusao": P("Em 3 anos a diferença é só ₳ 31. Mas ela cresce a cada ano, porque os juros também rendem.", "In 3 years the difference is only ₳ 31. But it grows every year, because the interest earns interest too."),
        },
        "confira": {
            "pergunta": P("Nos juros compostos (₳ 1.000 a 10% ao ano), os juros do 2º ano são calculados sobre…", "With compound interest (₳ 1,000 at 10% a year), year 2's interest is calculated on…"),
            "opcoes": [op("₳ 1.000, o valor inicial, em todos os anos", "₳ 1,000, the starting amount, in every single year", False, "Isso é juros simples. Nos compostos, a base é o saldo.", "That's simple interest. With compound, the base is the balance."),
                       op("₳ 1.100, o saldo do fim do 1º ano", "₳ 1,100, the balance at the end of year 1", True, "Isso: 10% de 1.100 = 110.", "Right: 10% of 1,100 = 110.")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("Vamos esticar o tempo. ₳ 1.000 a **10% ao ano**, deixados quietos por **30 anos**.", "Let's stretch time. ₳ 1,000 at **10% a year**, left alone for **30 years**.")],
            "previsao": {"pergunta": P("Com juros compostos, em 30 anos os ₳ 1.000 viram uns…", "With compound interest, in 30 years the ₳ 1,000 becomes about…"),
                         "opcoes": [P("₳ 4.000", "₳ 4,000"), P("₳ 8.000", "₳ 8,000"), P("₳ 17.000", "₳ 17,000")], "certa": 2,
                         "explica": P("Dá ₳ 17.449. Quase todo mundo imagina juros compostos crescendo em linha reta (₳ 4.000 é o resultado dos simples). Pesquisadores chamam isso de viés do crescimento exponencial.", "It comes to ₳ 17,449. Almost everyone imagines compound interest growing in a straight line (₳ 4,000 is the simple-interest result). Researchers call this exponential growth bias.")},
            "bancada": {"tipo": "juros", "titulo": P("Simples × compostos", "Simple × compound"), "taxa": 0.10, "periodos": 5, "principal": 1000, "controles": ["periodos"], "limites": {"periodos": [1, 30]},
                        "instrucao": P("Arraste o tempo até **30 anos** e veja as duas linhas se separarem.", "Drag the time to **30 years** and watch the two lines pull apart."),
                        "meta": {"condicoes": [{"stat": "periodos", "op": ">=", "valor": 30, "texto": P("Chegar a 30 anos", "Reach 30 years")}]}, "solucao": {"periodos": 30}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Em 30 anos, quanto os compostos renderam a mais que os simples?", "In 30 years, how much more did compound interest earn than simple?"), "opcoes": [
                op("Uns ₳ 1.000", "About ₳ 1,000", False, "Olhe o painel: ₳ 17.449 contra ₳ 4.000.", "Look at the panel: ₳ 17,449 against ₳ 4,000."),
                op("Mais de ₳ 13.000", "Over ₳ 13,000", True, "17.449 − 4.000 = 13.449. A curva acelera no fim.", "17,449 − 4,000 = 13,449. The curve speeds up at the end."),
                op("Nada: a taxa é a mesma", "Nothing: the rate is the same", False, "Mesma taxa, bases diferentes: nos compostos a base cresce.", "Same rate, different bases: with compound the base grows."),
            ]},
            "pistas": [P("Use a faixa “Anos” (ou as setas) até 30.", "Use the “Years” slider (or the arrow keys) up to 30."),
                       P("Compare os dois valores no painel.", "Compare the two amounts in the panel."),
                       P("Exemplo resolvido: compostos ₳ 17.449; simples ₳ 4.000; diferença ₳ 13.449.", "Worked example: compound ₳ 17,449; simple ₳ 4,000; difference ₳ 13,449.")],
            "regra": P("Juros compostos crescem em curva, não em reta: no longo prazo, quase todo o saldo vem dos juros.", "Compound interest grows in a curve, not a line: over the long run, most of the balance comes from interest."),
        },
        {
            "quem": "penguin",
            "pergunta": [P("Deixa eu fazer uma conta na mão. **₳ 2.000** a **5% ao ano**, juros compostos, por **2 anos**.", "Let me do one by hand. **₳ 2,000** at **5% a year**, compound interest, for **2 years**.")],
            "resposta": {"tipo": "numero", "pergunta": P("Quanto fica o saldo depois de 2 anos?", "What's the balance after 2 years?"), "valor": 2205, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 2200, "fb": P("Esse é o resultado com juros simples (100 + 100). No 2º ano, os 5% valem sobre 2.100.", "That's the simple-interest result (100 + 100). In year 2, the 5% applies to 2,100.")},
                                   {"valor": 2100, "fb": P("Esse é só o 1º ano. Falta o 2º, sobre o saldo de 2.100.", "That's just year 1. Year 2 is missing, on the 2,100 balance.")}]},
            "pistas": [P("Ano 1: 5% de 2.000 = 100 → 2.100.", "Year 1: 5% of 2,000 = 100 → 2,100."),
                       P("Ano 2: 5% de 2.100 = ?", "Year 2: 5% of 2,100 = ?"),
                       P("Exemplo resolvido: 5% de 2.100 = 105 → 2.205.", "Worked example: 5% of 2,100 = 105 → 2,205.")],
            "regra": P("Composto: a cada período, a taxa vale sobre o saldo novo (saldo × (1 + taxa)).", "Compound: each period, the rate applies to the new balance (balance × (1 + rate))."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Um atalho que os marinheiros do porto usam: a **regra do 72**. Divida 72 pela taxa anual (em %) e você tem, aproximadamente, em quantos anos o dinheiro **dobra** com juros compostos.", "A shortcut the harbour sailors use: the **rule of 72**. Divide 72 by the annual rate (in %) and you get, roughly, how many years it takes money to **double** with compound interest.")],
            "bancada": {"tipo": "juros", "titulo": P("Quanto tempo para dobrar?", "How long to double?"), "taxa": 0.08, "periodos": 9, "principal": 1000, "controles": ["taxa"], "limites": {"taxa": [0.02, 0.12]},
                        "series": [{"nome": P("Juros compostos", "Compound interest"), "tipo": "composto"}],
                        "instrucao": P("Se quiser, mexa na taxa e veja onde a linha chega em 9 anos.", "If you like, change the rate and see where the line ends up in 9 years.")},
            "resposta": {"tipo": "numero", "pergunta": P("Pela regra do 72, a **8% ao ano**, em quantos anos o dinheiro dobra?", "By the rule of 72, at **8% a year**, in how many years does money double?"), "valor": 9, "tol": 0, "unidade": P("anos", "years"), "casas": 0,
                         "erros": [{"valor": 12.5, "fb": P("Você dividiu 100 por 8. A regra usa 72.", "You divided 100 by 8. The rule uses 72.")},
                                   {"valor": 576, "fb": P("É divisão, não multiplicação: 72 ÷ 8.", "It's division, not multiplication: 72 ÷ 8.")}]},
            "pistas": [P("72 ÷ taxa anual (o número da porcentagem).", "72 ÷ annual rate (the percentage number)."),
                       P("72 ÷ 8 = ?", "72 ÷ 8 = ?"),
                       P("Exemplo resolvido: 72 ÷ 8 = 9 anos. No laboratório, ₳ 1.000 viram ₳ 1.999 em 9 anos: quase o dobro.", "Worked example: 72 ÷ 8 = 9 years. In the lab, ₳ 1,000 becomes ₳ 1,999 in 9 years: almost double.")],
            "concluir": P("A regra é uma aproximação, boa para taxas entre 2% e 15%.", "The rule is an approximation, good for rates between 2% and 15%."),
            "regra": P("Regra do 72: 72 ÷ taxa anual ≈ anos para dobrar.", "Rule of 72: 72 ÷ annual rate ≈ years to double."),
        },
    ],
    "transferencia": {
        "quem": "nara",
        "pergunta": [P("O mesmo mecanismo vale para dívidas. Uma conta no cartão de **₳ 1.000** a **12% ao mês**, sem pagar nada, por **12 meses**.", "The same mechanism applies to debts. A **₳ 1,000** card balance at **12% a month**, with nothing paid, for **12 months**.")],
        "resposta": {"tipo": "escolha", "pergunta": P("Quanto Penguin deveria no fim do ano?", "How much would Penguin owe at the end of the year?"), "opcoes": [
            op("Uns ₳ 1.120", "About ₳ 1,120", False, "Isso seria só um mês de juros.", "That would be just one month of interest."),
            op("Uns ₳ 2.440", "About ₳ 2,440", False, "Isso é juros simples (12 × 120). Nos compostos, cada mês cobra juros sobre os juros.", "That's simple interest (12 × 120). With compound, each month charges interest on the interest."),
            op("Quase ₳ 3.900", "Almost ₳ 3,900", True, "1.000 × 1,12¹² ≈ 3.896. A dívida quase quadruplica.", "1,000 × 1.12¹² ≈ 3,896. The debt almost quadruples."),
        ]},
        "pistas": [P("Juros compostos, como no laboratório, só que contra você.", "Compound interest, as in the lab, just working against you."),
                   P("Pela regra do 72: a 12% ao mês, a dívida dobra em uns 6 meses.", "By the rule of 72: at 12% a month, the debt doubles in about 6 months."),
                   P("Exemplo resolvido: dobra em ~6 meses (₳ 2.000) e dobra de novo em mais ~6 (₳ 4.000). A conta exata dá ₳ 3.896.", "Worked example: it doubles in ~6 months (₳ 2,000) and doubles again in ~6 more (₳ 4,000). The exact figure is ₳ 3,896.")],
        "regra": P("Juros compostos trabalham para quem guarda e contra quem deve.", "Compound interest works for savers and against borrowers."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("Por que os juros compostos ganham dos simples no longo prazo?", "Why does compound interest beat simple interest over the long run?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Porque a taxa dos compostos é sempre maior que a taxa dos simples", "Because the compound rate is always higher than the simple interest rate", False, "A taxa pode ser a mesma; o que muda é a base.", "The rate can be the same; what changes is the base."),
                     op("Porque os juros entram no saldo e passam a render juros também", "Because interest joins the balance and starts earning interest too", True, "Isso: juros sobre juros.", "Right: interest on interest."),
                     op("Porque o banco dá um bônus no fim", "Because the bank gives a bonus at the end", False, "Não há bônus: é só a base crescendo a cada período.", "There's no bonus: it's just the base growing each period.")]}}],
    "diario": P("Juros são o preço do dinheiro no tempo. Simples: a taxa vale sempre sobre o valor inicial (reta). Compostos: a taxa vale sobre o saldo, que inclui os juros anteriores (curva que acelera). Regra do 72: 72 ÷ taxa anual ≈ anos para dobrar. O mesmo vale contra quem deve.",
                "Interest is the price of money over time. Simple: the rate always applies to the starting amount (a line). Compound: the rate applies to the balance, which includes earlier interest (a curve that speeds up). Rule of 72: 72 ÷ annual rate ≈ years to double. The same works against borrowers."),
}

tempo_trabalha = {
    "id": "o-tempo-trabalha", "mundo": "03", "quem": "nara",
    "titulo": P("O tempo trabalha", "Time does the work"),
    "seo": seo("comecar-a-guardar-cedo-aportes-mensais",
               "Por que começar a guardar cedo: aportes mensais e juros compostos", "Why start saving early: monthly deposits and compound interest",
               "Compare quem começa a guardar cedo com quem começa tarde, simule aportes mensais e aprenda a desconfiar de rendimento garantido alto demais. Aula grátis de educação financeira.",
               "Compare starting to save early with starting late, simulate monthly deposits and learn to distrust guaranteed returns that are too high. Free personal finance lesson."),
    "abertura": P("Téo acha que guardar dinheiro é coisa para quando ganhar mais: “daqui a uns dez anos eu começo”. Penguin, que acabou de descobrir os juros compostos, propõe uma aposta: **quem chega com mais aos 60?**",
                  "Téo thinks saving is for when he earns more: “I'll start in ten years or so”. Penguin, who has just discovered compound interest, proposes a bet: **who reaches 60 with more?**"),
    "licao": {
        "ideia": [
            P("Na vida real, quase ninguém guarda uma vez só: guarda um pouco **todo mês** (um aporte). Cada aporte começa a render juros compostos a partir do dia em que entra. Por isso, **o tempo pesa tanto quanto o valor**.",
              "In real life, almost no one saves just once: they save a little **every month** (a deposit). Each deposit starts earning compound interest from the day it goes in. That's why **time weighs as much as the amount**."),
            P("Taxa também importa, mas desconfie: rendimento muito acima do normal, ainda mais com **“garantia” e sem risco**, é o sinal clássico de golpe. Retorno maior sempre vem com risco maior.",
              "The rate matters too, but be suspicious: returns far above normal, especially **“guaranteed” and risk-free**, are the classic sign of a scam. Higher returns always come with higher risk."),
        ],
        "termos": [
            termo("Aporte", "Deposit", "Cada valor que você coloca para render, de tempos em tempos.", "Each amount you put in to grow, from time to time.",
                  "₳ 100 todo dia 5.", "₳ 100 every 5th.",
                  "O que Penguin manda para a Cooperativa todo mês.", "What Penguin sends to the Cooperative each month."),
            termo("Rentabilidade", "Return", "Quanto um dinheiro rendeu num período, em porcentagem.", "How much money grew over a period, as a percentage.",
                  "Rendeu 6% no ano.", "It returned 6% this year."),
            termo("Risco", "Risk", "A chance de o resultado ser diferente do esperado, inclusive de perder dinheiro.", "The chance the result differs from what's expected, including losing money.",
                  "Quanto maior a promessa de retorno, maior o risco escondido.", "The bigger the promised return, the bigger the hidden risk."),
        ],
        "exemplo": {
            "contexto": P("Penguin guarda ₳ 100 por mês durante 12 meses, rendendo 1% ao mês.", "Penguin saves ₳ 100 a month for 12 months, earning 1% a month."),
            "passos": [P("Depositado: 12 × 100 = **₳ 1.200**.", "Deposited: 12 × 100 = **₳ 1,200**."),
                       P("Saldo no fim: **₳ 1.268**. Os ₳ 68 a mais são juros, e cada aporte rendeu por um tempo diferente.", "Balance at the end: **₳ 1,268**. The extra ₳ 68 is interest, and each deposit grew for a different length of time.")],
            "bancada": {"tipo": "juros", "unidade": "mes", "taxa": 0.01, "periodos": 12, "principal": 0, "aporte": 100, "controles": [], "mostrarDepositado": True,
                        "series": [{"nome": P("Saldo com juros", "Balance with interest"), "tipo": "composto"}]},
            "conclusao": P("Em 1 ano os juros são pequenos. Em 10, 20, 30 anos, viram a maior parte do saldo.", "In 1 year the interest is small. In 10, 20, 30 years, it becomes most of the balance."),
        },
        "confira": {
            "pergunta": P("O que é um aporte?", "What is a deposit?"),
            "opcoes": [op("Cada valor que você coloca para render", "Each amount you put in to grow", True, "Isso.", "Right."),
                       op("O juro que o banco paga", "The interest the bank pays", False, "Juro é o que o dinheiro rende; aporte é o que você coloca.", "Interest is what money earns; a deposit is what you put in."),
                       op("Uma taxa para sacar o dinheiro", "A fee to withdraw money", False, "Não: aporte é dinheiro que entra, não que sai.", "No: a deposit is money going in, not out.")],
        },
    },
    "etapas": [
        {
            "quem": "penguin",
            "pergunta": [P("A aposta: eu começo aos 20 e guardo **₳ 1.200 por ano** até os 60. O Téo começa aos 30 e guarda os mesmos ₳ 1.200 por ano até os 60. Eu deposito ₳ 12.000 a mais que ele.", "The bet: I start at 20 and save **₳ 1,200 a year** until 60. Téo starts at 30 and saves the same ₳ 1,200 a year until 60. I deposit ₳ 12,000 more than him.")],
            "previsao": {"pergunta": P("A 6% ao ano, aos 60 Penguin terá a mais que Téo uns…", "At 6% a year, by 60 Penguin will have more than Téo by about…"),
                         "opcoes": [P("₳ 12 mil (o que depositou a mais)", "₳ 12k (what was deposited extra)"), P("₳ 30 mil", "₳ 30k"), P("₳ 90 mil", "₳ 90k")], "certa": 2,
                         "explica": P("₳ 185.714 contra ₳ 94.870: uns ₳ 90 mil a mais, por ₳ 12 mil depositados a mais. Os primeiros aportes ficaram 40 anos rendendo.", "₳ 185,714 against ₳ 94,870: about ₳ 90k more, for ₳ 12k extra deposited. The first deposits grew for 40 years.")},
            "bancada": {"tipo": "juros", "titulo": P("A aposta de Penguin e Téo", "Penguin and Téo's bet"), "taxa": 0.06, "periodos": 40, "principal": 0, "aporte": 1200, "controles": ["taxa"], "limites": {"taxa": [0.02, 0.1]},
                        "series": [{"nome": P("Penguin (começa aos 20)", "Penguin (starts at 20)"), "tipo": "composto"}, {"nome": P("Téo (começa aos 30)", "Téo (starts at 30)"), "tipo": "composto", "inicio": 10}],
                        "instrucao": P("O eixo de baixo são os anos a partir dos 20. Se quiser, mude a taxa e veja a distância entre as linhas.", "The bottom axis is years from age 20. If you like, change the rate and watch the gap between the lines.")},
            "resposta": {"tipo": "escolha", "pergunta": P("Por que os 10 anos a mais valem tanto?", "Why are the extra 10 years worth so much?"), "opcoes": [
                op("Porque Penguin depositou mais por ano", "Because Penguin deposited more each year", False, "Os dois depositam ₳ 1.200 por ano. A diferença é o tempo.", "Both deposit ₳ 1,200 a year. The difference is time."),
                op("Porque o dinheiro dos primeiros anos fica mais tempo rendendo juros sobre juros", "Because the early years' money spends longer earning interest on interest", True, "Isso. O primeiro aporte de Penguin rendeu 40 anos; o primeiro de Téo, 30.", "Right. Penguin's first deposit grew for 40 years; Téo's first, for 30."),
                op("Porque a taxa de Penguin é maior: quem começa cedo recebe juros melhores do banco", "Because Penguin's rate is higher: whoever starts early gets better interest from the bank", False, "A taxa é a mesma para os dois no laboratório.", "The rate is the same for both in the lab."),
            ]},
            "pistas": [P("Compare quanto cada um depositou com quanto cada um tem no fim.", "Compare how much each deposited with how much each has at the end."),
                       P("Quanto tempo o primeiro aporte de cada um ficou rendendo?", "How long did each one's first deposit grow?"),
                       P("Exemplo resolvido: Penguin depositou ₳ 48 mil e terminou com ₳ 185.714; Téo depositou ₳ 36 mil e terminou com ₳ 94.870.", "Worked example: Penguin deposited ₳ 48k and ended with ₳ 185,714; Téo deposited ₳ 36k and ended with ₳ 94,870.")],
            "regra": P("Começar cedo vale mais que guardar muito depois: os primeiros aportes rendem por mais tempo.", "Starting early beats saving a lot later: the first deposits grow for longer."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Meta de Penguin para daqui a **10 anos**: ter **₳ 20.000**, rendendo **0,8% ao mês**.", "Penguin's goal for **10 years** from now: **₳ 20,000**, earning **0.8% a month**.")],
            "bancada": {"tipo": "juros", "titulo": P("Aporte mensal para ₳ 20 mil", "Monthly deposit for ₳ 20k"), "unidade": "mes", "taxa": 0.008, "periodos": 120, "principal": 0, "aporte": 50, "controles": ["aporte"], "limites": {"aporte": [0, 400, 10]}, "mostrarDepositado": True,
                        "series": [{"nome": P("Saldo com juros", "Balance with interest"), "tipo": "composto"}],
                        "instrucao": P("Ajuste o depósito mensal até o saldo final passar de **₳ 20.000**.", "Adjust the monthly deposit until the final balance passes **₳ 20,000**."),
                        "meta": {"condicoes": [{"stat": "final", "op": ">=", "valor": 20000}]}, "solucao": {"aporte": 100}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Dos ₳ 20 mil, quanto Penguin depositou do próprio bolso?", "Of the ₳ 20k, how much did Penguin deposit out of pocket?"), "opcoes": [
                op("₳ 20.000", "₳ 20,000", False, "Olhe a linha “Depositado” no painel: os juros fizeram uma parte.", "Look at the “Deposited” line in the panel: interest did part of it."),
                op("₳ 12.000", "₳ 12,000", True, "₳ 100 × 120 meses = ₳ 12.000. Os outros ₳ 8 mil são juros.", "₳ 100 × 120 months = ₳ 12,000. The other ₳ 8k is interest."),
                op("₳ 1.200", "₳ 1,200", False, "Isso é um ano só. São 120 meses.", "That's just one year. It's 120 months."),
            ]},
            "pistas": [P("Arraste a faixa do depósito e observe o saldo final.", "Drag the deposit slider and watch the final balance."),
                       P("Sem juros, ₳ 20.000 ÷ 120 meses daria ₳ 167 por mês. Com juros, precisa de menos.", "Without interest, ₳ 20,000 ÷ 120 months would be ₳ 167 a month. With interest, you need less."),
                       P("Exemplo resolvido: ₳ 100 por mês chegam a ₳ 20.022 em 10 anos; ₳ 12.000 depositados e ₳ 8.022 de juros.", "Worked example: ₳ 100 a month reaches ₳ 20,022 in 10 years; ₳ 12,000 deposited and ₳ 8,022 of interest.")],
            "regra": P("Com tempo e aportes regulares, os juros fazem uma parte grande do caminho.", "With time and regular deposits, interest covers a big part of the way."),
        },
        {
            "quem": "teo",
            "pergunta": [P("Olha esse anúncio no mural do cais: **“Rendimento garantido de 10% ao mês! Sem risco nenhum! Traga um amigo e ganhe bônus.”** Com isso eu recupero os dez anos perdidos!", "Look at this ad on the dock noticeboard: **“Guaranteed 10% a month! Zero risk! Bring a friend and get a bonus.”** With this I can make up for the ten lost years!")],
            "resposta": {"tipo": "escolha", "pergunta": P("O que Penguin responde?", "What does Penguin say?"), "opcoes": [
                op("Ótimo negócio: pela regra do 72, dobra em uns 7 meses, e com o bônus por indicar os amigos dobra antes ainda", "Great deal: by the rule of 72, it doubles in about 7 months, and with the referral bonus it doubles even sooner", False, "A conta está certa, e é justamente por isso que é suspeito: nenhuma aplicação séria promete isso com garantia.", "The maths is right, and that's exactly why it's suspicious: no serious investment promises that with a guarantee."),
                op("Desconfiar: retorno altíssimo, “garantido”, “sem risco” e bônus por indicar são sinais clássicos de golpe (pirâmide)", "Be suspicious: sky-high, “guaranteed”, “risk-free” returns and referral bonuses are classic scam signs (a pyramid)", True, "Isso. Retorno alto sempre vem com risco alto; promessa de garantia junto é sinal de golpe. Antes de qualquer aplicação, confira se a instituição é autorizada.", "Right. High returns always come with high risk; a guarantee on top is a scam sign. Before any investment, check the institution is authorised."),
                op("Colocar só a metade da reserva, para testar", "Put in just half the fund, to test it", False, "Golpes costumam pagar no começo para atrair mais dinheiro. Testar com a reserva é arriscar a proteção.", "Scams often pay out at first to attract more money. Testing with the fund risks your protection."),
            ]},
            "pistas": [P("10% ao mês é quanto ao ano, com juros compostos?", "What's 10% a month per year, with compound interest?"),
                       P("Retorno alto e “sem risco” combinam?", "Do high returns and “zero risk” go together?"),
                       P("Exemplo resolvido: 10% ao mês dá mais de 200% ao ano. Garantia + sem risco + bônus por indicação = sinal de pirâmide.", "Worked example: 10% a month is over 200% a year. Guarantee + no risk + referral bonus = pyramid sign.")],
            "regra": P("Retorno alto vem com risco alto. Promessa de ganho alto “garantido” é sinal de golpe.", "High returns come with high risk. A promise of high “guaranteed” returns is a scam sign."),
        },
    ],
    "transferencia": {
        "quem": "nara",
        "pergunta": [P("Dois planos com o **mesmo total depositado** (₳ 36.000), rendendo o mesmo: **A**, ₳ 300 por mês durante os próximos 10 anos; **B**, nada nos primeiros 5 anos e ₳ 600 por mês nos 5 anos seguintes.", "Two plans with the **same total deposited** (₳ 36,000), earning the same: **A**, ₳ 300 a month for the next 10 years; **B**, nothing for the first 5 years and ₳ 600 a month for the following 5.")],
        "resposta": {"tipo": "escolha", "pergunta": P("Daqui a 10 anos, qual plano termina com mais?", "In 10 years, which plan ends with more?"), "opcoes": [
            op("A", "A", True, "Isso. No plano A, metade do dinheiro já estava rendendo enquanto o B nem tinha começado.", "Right. In plan A, half the money was already growing while B hadn't even started."),
            op("B", "B", False, "Depósitos maiores, mas por menos tempo: rendem menos juros.", "Bigger deposits, but for less time: they earn less interest."),
            op("Empatam, porque o total depositado é igual", "They tie, because the total deposited is the same", False, "Com juros, quando o dinheiro entra importa tanto quanto quanto entra.", "With interest, when money goes in matters as much as how much."),
        ]},
        "pistas": [P("Os dois depositam ₳ 36 mil. O que muda?", "Both deposit ₳ 36k. What changes?"),
                   P("Em qual plano o dinheiro fica mais tempo rendendo?", "In which plan does the money grow for longer?"),
                   P("Exemplo resolvido: no A, os primeiros aportes rendem quase 10 anos; no B, o primeiro aporte rende só 5. A termina com mais.", "Worked example: in A, the first deposits grow for almost 10 years; in B, the first deposit grows for only 5. A ends with more.")],
        "regra": P("Mesmo total, mais cedo rende mais.", "Same total, earlier earns more."),
    },
    "revisao": [{"quem": "teo", "pergunta": P("Qual destes é sinal de golpe?", "Which of these is a scam sign?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Rendimento alto com garantia e sem risco", "High returns with a guarantee and no risk", True, "Isso: retorno alto sempre traz risco.", "Right: high returns always carry risk."),
                     op("Uma instituição autorizada mostrando as taxas e os riscos", "An authorised institution showing its rates and risks", False, "Mostrar taxas e riscos é o que se espera de uma instituição séria.", "Showing rates and risks is what you'd expect from a serious institution."),
                     op("Rendimento baixo para a reserva de emergência", "Low returns on the emergency fund", False, "Para a reserva, rendimento modesto e segurança é o normal.", "For the fund, modest returns and safety are normal.")]}}],
    "diario": P("Aportes regulares + tempo: cada aporte rende juros compostos desde o dia em que entra, por isso começar cedo pesa tanto quanto o valor. Mesmo total, mais cedo rende mais. Retorno alto vem com risco alto; rendimento alto “garantido” e sem risco é sinal de golpe.",
                "Regular deposits + time: each deposit earns compound interest from the day it goes in, so starting early weighs as much as the amount. Same total, earlier earns more. High returns come with high risk; high “guaranteed”, risk-free returns are a scam sign."),
}

# ===================================================================================================
# MUNDO 04 · CREDIT
# A geladeira de Penguin: ₳ 2.400 de etiqueta. Sobra no orçamento: ₳ 210 por mês.
# ===================================================================================================
duas_ofertas = {
    "id": "duas-ofertas", "mundo": "04", "quem": "nara",
    "titulo": P("Duas ofertas", "Two offers"),
    "seo": seo("custo-efetivo-total-cet-como-comparar-credito",
               "Custo efetivo total (CET): como comparar ofertas de crédito", "Total cost of credit (APR): how to compare loan offers",
               "Compare parcelamentos e empréstimos pelo custo total e pelo custo efetivo (CET), não pela parcela. Simule ofertas fictícias e decida dentro do orçamento. Aula grátis.",
               "Compare instalments and loans by total cost and effective cost (APR), not by the monthly payment. Simulate made-up offers and decide within a budget. Free lesson."),
    "abertura": P("A geladeira do quarto de Penguin parou de vez. Uma nova custa **₳ 2.400**, e Penguin não tem esse dinheiro agora. Na vitrine das lojas do porto, as ofertas gritam: **“parcelas que cabem no seu bolso!”**",
                  "The fridge in Penguin's room has died for good. A new one costs **₳ 2,400**, and Penguin doesn't have that money right now. In the harbour shop windows, the offers shout: **“payments that fit your pocket!”**"),
    "licao": {
        "ideia": [
            P("**Crédito** é usar hoje um dinheiro que você só vai ter amanhã, e esse adiantamento tem preço: juros, tarifas, seguros. Parcela pequena não quer dizer barato: muitas vezes quer dizer **mais meses pagando**.",
              "**Credit** is using today money you'll only have tomorrow, and that advance has a price: interest, fees, insurance. A small payment doesn't mean cheap: often it means **more months paying**."),
            P("Para comparar, some **tudo** o que vai sair do bolso (o **custo total**) e compare com o preço à vista. E olhe o **custo efetivo**, a taxa que já inclui tarifas e seguros (no Brasil se chama **CET** e precisa aparecer em toda oferta de crédito). Por fim, a parcela tem que caber no orçamento sem desmontar a reserva.",
              "To compare, add up **everything** that will leave your pocket (the **total cost**) and compare it with the cash price. And look at the **effective cost**, the rate that already includes fees and insurance (in Brazil it's called **CET**; in many countries, the APR). Finally, the payment has to fit the budget without dismantling your fund."),
        ],
        "termos": [
            termo("Crédito", "Credit", "Dinheiro emprestado que você devolve depois, com juros e às vezes tarifas.", "Borrowed money you pay back later, with interest and sometimes fees.",
                  "Parcelar uma compra, um empréstimo, o cartão.", "Buying in instalments, a loan, a credit card.",
                  "As ofertas da vitrine para a geladeira de Penguin.", "The shop-window offers for Penguin's fridge."),
            termo("Custo total", "Total cost", "Tudo o que vai sair do bolso: entrada + todas as parcelas + tarifas.", "Everything that will leave your pocket: down payment + every instalment + fees.",
                  "12 × ₳ 120 = ₳ 1.440 por algo de ₳ 1.200 à vista.", "12 × ₳ 120 = ₳ 1,440 for something that's ₳ 1,200 in cash."),
            termo("Custo efetivo total (CET)", "Total effective cost (APR)", "A taxa de juros que inclui tarifas e seguros: mostra o custo real do crédito.", "The interest rate that includes fees and insurance: it shows the real cost of credit.",
                  "Juros anunciados de 1,6% ao mês, mas CET de 3,4% por causa do seguro embutido.", "Advertised interest of 1.6% a month, but an effective cost of 3.4% because of bundled insurance."),
        ],
        "exemplo": {
            "contexto": P("Um celular custa ₳ 1.200 à vista ou 12 × ₳ 120.", "A phone costs ₳ 1,200 in cash or 12 × ₳ 120."),
            "passos": [P("Custo total parcelado: 12 × 120 = **₳ 1.440**.", "Total cost in instalments: 12 × 120 = **₳ 1,440**."),
                       P("A mais que à vista: 1.440 − 1.200 = **₳ 240** de juros.", "Above the cash price: 1,440 − 1,200 = **₳ 240** of interest.")],
            "conclusao": P("A pergunta certa não é “a parcela cabe?”, e sim “quanto custa no total, e a parcela cabe?”.", "The right question isn't “does the payment fit?”, but “how much does it cost in total, and does the payment fit?”."),
        },
        "confira": {
            "pergunta": P("O que mostra melhor quanto um crédito custa?", "What best shows how much credit costs?"),
            "opcoes": [op("O valor da parcela", "The size of the payment", False, "Parcela pequena pode esconder muitos meses de juros.", "A small payment can hide many months of interest."),
                       op("O custo total e o custo efetivo (CET)", "The total cost and the effective cost (APR)", True, "Isso: somam juros, tarifas e seguros.", "Right: they add up interest, fees and insurance."),
                       op("O nome da loja", "The shop's name", False, "Marca não diz custo. Faça a conta.", "A brand doesn't tell you the cost. Do the maths.")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("Duas ofertas para a mesma geladeira de ₳ 2.400. A Financeira Maré tem a parcela menor.", "Two offers for the same ₳ 2,400 fridge. Maré Finance has the smaller payment.")],
            "previsao": {"pergunta": P("No total, a oferta da Maré custa…", "In total, the Maré offer costs…"),
                         "opcoes": [P("menos que a da Loja Farol", "less than the Lighthouse Store's"), P("igual", "the same"), P("mais que a da Loja Farol", "more than the Lighthouse Store's")], "certa": 2,
                         "explica": P("Parcela menor, mas 18 meses e tarifas: ₳ 3.522 contra ₳ 2.800.", "A smaller payment, but 18 months and fees: ₳ 3,522 against ₳ 2,800.")},
            "bancada": {"tipo": "credito", "titulo": P("Vitrine do porto", "Harbour shop window"), "preco": 2400, "item": P("geladeira", "fridge"), "ofertas": [
                {"nome": P("Loja Farol", "Lighthouse Store"), "slogan": P("“Leve hoje, pague em 10 vezes!”", "“Take it today, pay in 10!”"), "preco": 2400, "entrada": 0, "parcelas": 10, "valorParcela": 280, "tarifas": 0},
                {"nome": P("Financeira Maré", "Maré Finance"), "slogan": P("“A menor parcela do porto!”", "“The smallest payment in the harbour!”"), "preco": 2400, "entrada": 0, "parcelas": 18, "valorParcela": 189, "tarifas": 120},
            ], "instrucao": P("Calcule o custo total das duas ofertas.", "Work out the total cost of both offers.")},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Quanto a Maré custa a mais que a Loja Farol?", "How much more does Maré cost than the Lighthouse Store?"), "opcoes": [
                op("₳ 91, a diferença das parcelas", "₳ 91, the difference between payments", False, "Isso é por mês. Compare os custos totais.", "That's per month. Compare the total costs."),
                op("₳ 722", "₳ 722", True, "3.522 − 2.800 = 722. A parcela menor saiu bem mais cara.", "3,522 − 2,800 = 722. The smaller payment turned out far more expensive."),
                op("Nada: as duas cobram a geladeira de ₳ 2.400", "Nothing: both charge for the ₳ 2,400 fridge", False, "O preço de etiqueta é o mesmo, mas o custo total não.", "The sticker price is the same, but the total cost isn't."),
            ]},
            "pistas": [P("Clique em “Calcular o custo total” nas duas ofertas.", "Click “Work out the total cost” on both offers."),
                       P("Custo total = parcelas × valor + tarifas.", "Total cost = instalments × amount + fees."),
                       P("Exemplo resolvido: Farol 10 × 280 = 2.800. Maré 18 × 189 + 120 = 3.522. Diferença: 722.", "Worked example: Lighthouse 10 × 280 = 2,800. Maré 18 × 189 + 120 = 3,522. Difference: 722.")],
            "regra": P("Parcela menor muitas vezes é mais meses pagando: compare o custo total.", "A smaller payment often means more months paying: compare the total cost."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Agora dois empréstimos pessoais de ₳ 2.400 em 12 vezes. O Crédito Gaivota anuncia **juros menores**, mas tem um seguro embutido.", "Now two ₳ 2,400 personal loans over 12 months. Gaivota Credit advertises **lower interest**, but it has bundled insurance.")],
            "previsao": {"pergunta": P("O Crédito Gaivota, com juros anunciados menores, é o mais barato?", "Is Gaivota Credit, with lower advertised interest, the cheaper one?"),
                         "opcoes": [P("Sim: juros menores querem dizer custo total menor, seja qual for o prazo", "Yes: lower interest means a lower total cost, whatever the term may be"), P("Não necessariamente: tarifas e seguros também entram no custo", "Not necessarily: fees and insurance count in the cost too")], "certa": 1,
                         "explica": P("Com o seguro de ₳ 240, o custo efetivo da Gaivota sobe para 3,4% ao mês, acima dos 2,2% do Banco Cais.", "With the ₳ 240 insurance, Gaivota's effective cost rises to 3.4% a month, above Cais Bank's 2.2%.")},
            "bancada": {"tipo": "credito", "titulo": P("Empréstimos de ₳ 2.400", "₳ 2,400 loans"), "preco": 2400, "item": P("valor emprestado", "amount borrowed"), "ofertas": [
                {"nome": P("Banco Cais", "Cais Bank"), "preco": 2400, "entrada": 0, "parcelas": 12, "valorParcela": 230, "tarifas": 0, "taxaAnuncio": 0.022},
                {"nome": P("Crédito Gaivota", "Gaivota Credit"), "slogan": P("“Juros de apenas 1,6% ao mês!”", "“Interest of just 1.6% a month!”"), "preco": 2400, "entrada": 0, "parcelas": 12, "valorParcela": 222, "tarifas": 240, "taxaAnuncio": 0.016},
            ], "instrucao": P("Calcule o custo total e o custo efetivo das duas.", "Work out the total cost and the effective cost of both.")},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Por que comparar o custo efetivo (CET), e não só os juros anunciados?", "Why compare the effective cost (APR), not just the advertised interest?"), "opcoes": [
                op("Porque o CET inclui tarifas e seguros, e mostra o custo real", "Because the effective cost includes fees and insurance, and shows the real cost", True, "Isso. A Gaivota anuncia 1,6%, mas custa 3,4% ao mês com o seguro.", "Right. Gaivota advertises 1.6%, but costs 3.4% a month with the insurance."),
                op("Porque o CET é sempre menor que os juros, e por isso mostra a oferta mais vantajosa", "Because the effective cost is always lower than the interest, so it shows the best offer", False, "É o contrário: o CET é igual ou maior, porque soma os custos extras.", "It's the opposite: the effective cost is equal or higher, because it adds extra costs."),
                op("Porque os juros anunciados são proibidos", "Because advertised interest is forbidden", False, "Anunciar juros é permitido; o problema é olhar só para eles.", "Advertising interest is allowed; the problem is looking only at it."),
            ]},
            "pistas": [P("Calcule as duas ofertas e olhe a linha “Custo efetivo”.", "Work out both offers and look at the “Effective cost” line."),
                       P("O seguro de ₳ 240 da Gaivota entra no custo total?", "Does Gaivota's ₳ 240 insurance count in the total cost?"),
                       P("Exemplo resolvido: Cais 12 × 230 = 2.760 (2,2% ao mês). Gaivota 12 × 222 + 240 = 2.904 (3,4% ao mês). Juros menores, crédito mais caro.", "Worked example: Cais 12 × 230 = 2,760 (2.2% a month). Gaivota 12 × 222 + 240 = 2,904 (3.4% a month). Lower interest, more expensive credit.")],
            "regra": P("Compare crédito pelo custo efetivo total (CET), que inclui tarifas e seguros, não pelos juros anunciados.", "Compare credit by the total effective cost (APR), which includes fees and insurance, not by advertised interest."),
        },
        {
            "quem": "penguin",
            "pergunta": [P("A Loja Farol é a mais barata, mas a parcela de ₳ 280 não cabe: minha sobra é **₳ 210**. Tenho **₳ 600** na reserva. E geladeira quebrada é um imprevisto…", "The Lighthouse Store is cheapest, but the ₳ 280 payment doesn't fit: my room is **₳ 210**. I have **₳ 600** in the fund. And a broken fridge is a surprise expense…")],
            "resposta": {"tipo": "escolha", "pergunta": P("Qual decisão fecha o orçamento com o menor custo?", "Which decision fits the budget at the lowest cost?"), "opcoes": [
                op("Loja Farol, 10 × ₳ 280: é a mais barata", "Lighthouse Store, 10 × ₳ 280: it's the cheapest", False, "Mais barata no total, mas ₳ 280 passa da sobra de ₳ 210: todo mês faltariam ₳ 70.", "Cheapest in total, but ₳ 280 is over the ₳ 210 room: ₳ 70 would be short every month."),
                op("Financeira Maré, 18 × ₳ 189: a parcela cabe", "Maré Finance, 18 × ₳ 189: the payment fits", False, "Cabe, mas custa ₳ 1.122 acima da etiqueta e prende 18 meses. Dá para fazer melhor.", "It fits, but costs ₳ 1,122 above the sticker price and ties up 18 months. You can do better."),
                op("Usar ₳ 600 da reserva como entrada (é um imprevisto) e parcelar o resto na Farol: 10 × ₳ 210, que cabe; depois recompor a reserva", "Use ₳ 600 from the fund as a down payment (it's a surprise expense) and pay the rest at the Lighthouse Store: 10 × ₳ 210, which fits; then rebuild the fund", True, "Isso. A reserva fez o papel dela, a dívida ficou menor e mais barata, e a parcela cabe. Depois, a reserva volta a ser prioridade.", "Right. The fund did its job, the debt is smaller and cheaper, and the payment fits. Afterwards, rebuilding the fund is the priority again."),
            ]},
            "pistas": [P("Uma boa escolha precisa de duas coisas: custo baixo e parcela que cabe.", "A good choice needs two things: low cost and a payment that fits."),
                       P("Geladeira quebrada é imprevisto. Para que serve a reserva?", "A broken fridge is a surprise expense. What is the fund for?"),
                       P("Exemplo resolvido: entrada de ₳ 600 deixa ₳ 1.800 para financiar. Na taxa da Farol, 10 × ₳ 210: cabe na sobra e custa ₳ 2.700 no total.", "Worked example: a ₳ 600 down payment leaves ₳ 1,800 to finance. At the Lighthouse Store's rate, 10 × ₳ 210: it fits the room and costs ₳ 2,700 in total.")],
            "regra": P("Boa decisão de crédito: o menor custo total entre as opções cuja parcela cabe no orçamento.", "A good credit decision: the lowest total cost among the options whose payment fits the budget."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Vou comprar um celular: **₳ 1.500 à vista** ou **12 × ₳ 150 “sem juros”**. Parcelado sem juros é sempre bom, né?", "I'm buying a phone: **₳ 1,500 cash** or **12 × ₳ 150 “interest-free”**. Interest-free instalments are always good, right?")],
        "resposta": {"tipo": "escolha", "pergunta": P("O que Penguin responde?", "What does Penguin say?"), "opcoes": [
            op("Sim, é sem juros, então tanto faz", "Yes, it's interest-free, so it makes no difference", False, "12 × 150 = 1.800. Se fosse sem juros mesmo, daria 1.500.", "12 × 150 = 1,800. If it were really interest-free, it would be 1,500."),
            op("Não: 12 × ₳ 150 = ₳ 1.800, ₳ 300 a mais que à vista. Os juros estão embutidos; vale pedir o preço à vista ou um desconto", "No: 12 × ₳ 150 = ₳ 1,800, ₳ 300 more than cash. The interest is built in; it's worth asking for the cash price or a discount", True, "Isso. “Sem juros” com preço parcelado maior que o à vista tem juros escondidos.", "Right. “Interest-free” with an instalment price above the cash price has hidden interest."),
            op("Não: parcelar é sempre proibido", "No: instalments are always forbidden", False, "Parcelar pode fazer sentido. O ponto é comparar o custo total com o preço à vista.", "Instalments can make sense. The point is comparing the total cost with the cash price."),
        ]},
        "pistas": [P("Some as parcelas.", "Add up the instalments."),
                   P("Compare a soma com o preço à vista.", "Compare the sum with the cash price."),
                   P("Exemplo resolvido: 12 × 150 = 1.800; 1.800 − 1.500 = 300 de juros escondidos.", "Worked example: 12 × 150 = 1,800; 1,800 − 1,500 = 300 of hidden interest.")],
        "regra": P("Se o total parcelado passa do preço à vista, há juros, mesmo que o anúncio diga “sem juros”.", "If the instalment total is above the cash price, there's interest, even if the ad says “interest-free”."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("Duas ofertas para o mesmo produto: qual comparação é a certa?", "Two offers for the same product: which comparison is right?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("A de parcela menor", "The one with the smaller payment", False, "Parcela menor pode ser mais meses e mais tarifas.", "A smaller payment can mean more months and more fees."),
                     op("O custo total e o custo efetivo, e se a parcela cabe no orçamento", "The total cost and the effective cost, and whether the payment fits the budget", True, "Isso.", "Right."),
                     op("A que tem o slogan mais convincente e aprova o pedido na hora, sem perguntas", "The one with the most convincing slogan, which approves you on the spot, no questions", False, "Slogan é propaganda; a conta é que decide.", "A slogan is advertising; the maths decides.")]}}],
    "diario": P("Crédito é usar hoje o dinheiro de amanhã, pagando juros e tarifas. Compare pelo custo total (entrada + parcelas + tarifas) e pelo custo efetivo (CET), não pela parcela. A melhor oferta é a de menor custo entre as que cabem no orçamento. “Sem juros” com total maior que à vista tem juros escondidos.",
                "Credit is using tomorrow's money today, paying interest and fees. Compare by total cost (down payment + instalments + fees) and effective cost (APR), not by the payment. The best offer is the cheapest among those that fit the budget. “Interest-free” with a total above the cash price hides interest."),
}

minimo_cartao = {
    "id": "o-minimo-do-cartao", "mundo": "04", "quem": "nara",
    "titulo": P("O mínimo do cartão", "The card minimum"),
    "seo": seo("pagamento-minimo-do-cartao-e-credito-rotativo",
               "Pagamento mínimo do cartão e crédito rotativo: aula grátis", "Credit card minimum payment and revolving credit: free lesson",
               "Veja num simulador por que pagar só o mínimo do cartão faz a dívida durar anos, quanto se paga de juros no rotativo e como sair da bola de neve. Educação financeira grátis.",
               "See in a simulator why paying only the card minimum makes debt last for years, how much interest revolving credit costs and how to get out of the snowball. Free personal finance."),
    "abertura": P("Téo chega preocupado. Usou o cartão nos meses fracos e a fatura chegou a **₳ 2.000**. O aplicativo oferece: **“Pague só o mínimo e fique tranquilo”**. Parece um alívio. Nara pede para fazer as contas antes.",
                  "Téo arrives worried. He used the card in the weak months and the bill reached **₳ 2,000**. The app offers: **“Pay just the minimum and relax”**. It looks like relief. Nara asks to do the maths first."),
    "licao": {
        "ideia": [
            P("Pagar a **fatura** inteira no vencimento sai sem juros. Pagando menos, o que falta vai para o **crédito rotativo**, um dos créditos mais caros que existem: os juros entram no saldo e, no mês seguinte, também rendem juros. É a bola de neve dos juros compostos, agora contra você.",
              "Paying the full **bill** by the due date costs no interest. Paying less, the rest goes into **revolving credit**, one of the most expensive kinds of credit there is: interest joins the balance and, the following month, earns interest too. It's the compound-interest snowball, now working against you."),
            P("O **pagamento mínimo** é uma porcentagem da fatura: quanto menor a dívida, menor o mínimo, e a dívida demora muito a acabar. Para sair: pagar o máximo possível todo mês, atacar primeiro a dívida mais cara e trocar por um crédito mais barato se der. No Brasil, a dívida não fica no rotativo por meses seguidos, como nesta simulação: o saldo só pode ficar nele até o vencimento da fatura seguinte; depois, o banco só pode parcelar em condições melhores para o cliente (Resolução 4.549/2017 do Conselho Monetário Nacional). E, desde 2024 (Lei 14.690/2023), juros e encargos do rotativo e do parcelamento da fatura não podem passar de 100% do valor original da dívida, mas, mesmo assim, ela pode dobrar.",
              "The **minimum payment** is a percentage of the bill: the smaller the debt, the smaller the minimum, and the debt takes a very long time to end. To get out: pay as much as possible every month, tackle the most expensive debt first and swap to cheaper credit if you can. In Brazil, debt doesn't stay in revolving credit month after month, as in this simulation: the balance can only stay there until the next bill's due date; after that, the bank may only offer instalments on better terms for the customer (National Monetary Council Resolution 4,549/2017). And since 2024 (Law 14,690/2023), interest and charges on revolving credit and bill instalments can't exceed 100% of the original debt, but even so, it can double."),
        ],
        "termos": [
            termo("Fatura", "Card bill", "O resumo mensal do que você gastou no cartão, com data para pagar.", "The monthly summary of what you spent on the card, with a due date.",
                  "Fatura de ₳ 2.000, vencimento dia 10.", "A ₳ 2,000 bill, due on the 10th.",
                  "A fatura de Téo depois dos meses fracos.", "Téo's bill after the weak months."),
            termo("Pagamento mínimo", "Minimum payment", "O menor valor aceito na fatura; o resto vira dívida com juros.", "The smallest amount accepted on the bill; the rest becomes debt with interest.",
                  "15% da fatura, pelo menos ₳ 50.", "15% of the bill, at least ₳ 50."),
            termo("Crédito rotativo", "Revolving credit", "A dívida que fica quando você paga menos que a fatura inteira; tem juros muito altos.", "The debt left when you pay less than the full bill; it has very high interest.",
                  "Pagou ₳ 300 de ₳ 2.000: ₳ 1.700 entram no rotativo.", "Paid ₳ 300 of ₳ 2,000: ₳ 1,700 goes into revolving credit."),
        ],
        "exemplo": {
            "contexto": P("Uma fatura de ₳ 1.000, juros do rotativo de 8% ao mês, e a pessoa paga o mínimo de 15% (₳ 150).", "A ₳ 1,000 bill, 8% a month revolving interest, and the person pays the 15% minimum (₳ 150)."),
            "passos": [P("Ficam ₳ 850 devendo. Juros do mês: 8% de 850 = **₳ 68**.", "₳ 850 is still owed. That month's interest: 8% of 850 = **₳ 68**."),
                       P("Próxima fatura: 850 + 68 = **₳ 918**, sem ter comprado nada novo.", "Next bill: 850 + 68 = **₳ 918**, without buying anything new.")],
            "conclusao": P("Pagou ₳ 150 e a dívida só caiu ₳ 82. A maior parte do pagamento foi engolida pelos juros.", "₳ 150 was paid and the debt only fell ₳ 82. Most of the payment was swallowed by interest."),
        },
        "confira": {
            "pergunta": P("Quando a fatura do cartão não tem juros?", "When does a card bill have no interest?"),
            "opcoes": [op("Quando você paga o mínimo", "When you pay the minimum", False, "Pagando o mínimo, o resto vai para o rotativo, com juros.", "Paying the minimum, the rest goes into revolving credit, with interest."),
                       op("Quando você paga a fatura inteira até o vencimento", "When you pay the full bill by the due date", True, "Isso: pagou tudo em dia, não há juros.", "Right: paid in full on time, no interest."),
                       op("Nunca: o cartão sempre cobra juros", "Never: the card always charges interest", False, "Pagando a fatura inteira em dia, não há juros.", "Paying the full bill on time, there's no interest.")],
        },
    },
    "etapas": [
        {
            "quem": "nara",
            "pergunta": [P("Fatura de **₳ 2.000**, juros do rotativo de **8% ao mês**, mínimo de **15%** da fatura (pelo menos ₳ 50). E se Téo pagar só o mínimo, todo mês, sem comprar mais nada?", "A **₳ 2,000** bill, **8% a month** revolving interest, a minimum of **15%** of the bill (at least ₳ 50). What if Téo pays only the minimum, every month, without buying anything else?")],
            "previsao": {"pergunta": P("Pagando só o mínimo, Téo zera a dívida em…", "Paying only the minimum, Téo clears the debt in…"),
                         "opcoes": [P("uns 3 meses", "about 3 months"), P("uns 7 meses", "about 7 months"), P("mais de 2 anos", "over 2 years")], "certa": 2,
                         "explica": P("31 meses, pagando ₳ 1.784 de juros: quase o valor da dívida. O mínimo encolhe junto com a dívida, e por isso ela demora tanto.", "31 months, paying ₳ 1,784 of interest: almost the size of the debt. The minimum shrinks with the debt, and that's why it takes so long.")},
            "bancada": {"tipo": "divida", "titulo": P("A fatura de Téo pagando só o mínimo", "Téo's bill paying only the minimum"), "saldo": 2000, "taxa": 0.08, "minimo": {"pct": 0.15, "piso": 50}, "limite": 36,
                        "instrucao": P("Observe a curva e o painel: quanto tempo e quanto de juros.", "Look at the curve and the panel: how long and how much interest.")},
            "resposta": {"tipo": "escolha", "pergunta": P("O que mais pesa nesse caminho?", "What weighs most on this path?"), "opcoes": [
                op("Quase ₳ 1.800 de juros e mais de dois anos e meio pagando", "Almost ₳ 1,800 of interest and over two and a half years paying", True, "Isso. O “alívio” do mínimo custa quase outra dívida inteira.", "Right. The minimum's “relief” costs almost another whole debt."),
                op("Nada: o mínimo é pensado para ajudar e sai barato para quem não atrasa", "Nothing: the minimum is designed to help and is cheap for anyone who pays on time", False, "Olhe o painel: os juros quase igualam a dívida original.", "Look at the panel: the interest almost matches the original debt."),
            ]},
            "pistas": [P("Leia a linha “Só o mínimo” no painel.", "Read the “Minimum only” line in the panel."),
                       P("Compare os juros pagos com a dívida original de ₳ 2.000.", "Compare the interest paid with the original ₳ 2,000 debt."),
                       P("Exemplo resolvido: 31 meses e ₳ 1.784 de juros, 89% da dívida original.", "Worked example: 31 months and ₳ 1,784 of interest, 89% of the original debt.")],
            "regra": P("Pagar só o mínimo faz a dívida durar anos e custar quase o dobro.", "Paying only the minimum makes debt last years and cost almost double."),
        },
        {
            "quem": "teo",
            "pergunta": [P("Tá, entendi. Se eu apertar o orçamento e pagar um **valor fixo maior** todo mês, quanto precisa para sair disso em **até 6 meses**?", "OK, got it. If I tighten the budget and pay a **bigger fixed amount** every month, how much would it take to get out in **6 months or less**?")],
            "bancada": {"tipo": "divida", "titulo": P("Pagamento fixo × só o mínimo", "Fixed payment × minimum only"), "saldo": 2000, "taxa": 0.08, "minimo": {"pct": 0.15, "piso": 50}, "limite": 36,
                        "pagamento": {"min": 100, "max": 800, "passo": 10, "valor": 250},
                        "instrucao": P("Ajuste o pagamento mensal até a dívida acabar em **até 6 meses**. A linha tracejada vermelha é o caminho do mínimo.", "Adjust the monthly payment until the debt ends in **6 months or less**. The dashed red line is the minimum's path."),
                        "meta": {"condicoes": [{"stat": "meses", "op": "<=", "valor": 6}]}, "solucao": {"pagamento": 440}},
            "esperarMeta": True,
            "resposta": {"tipo": "escolha", "pergunta": P("Pagando mais por mês, o que aconteceu com os juros?", "Paying more each month, what happened to the interest?"), "opcoes": [
                op("Caíram muito: de uns ₳ 1.800 para uns ₳ 600", "They fell a lot: from about ₳ 1,800 to about ₳ 600", True, "Isso. Menos meses devendo, menos meses de juros sobre juros.", "Right. Fewer months owing, fewer months of interest on interest."),
                op("Ficaram iguais: a taxa é a mesma", "They stayed the same: the rate is the same", False, "A taxa é a mesma, mas por muito menos tempo.", "The rate is the same, but for much less time."),
                op("Subiram, porque a parcela é maior", "They went up, because the payment is bigger", False, "A parcela é maior, mas o total de juros cai: compare no painel.", "The payment is bigger, but total interest falls: compare in the panel."),
            ]},
            "pistas": [P("Arraste o pagamento para a direita e olhe o número de meses.", "Drag the payment to the right and watch the number of months."),
                       P("₳ 2.000 ÷ 6 = 333 seria sem juros. Com 8% ao mês, precisa de mais.", "₳ 2,000 ÷ 6 = 333 would be without interest. At 8% a month, it takes more."),
                       P("Exemplo resolvido: ₳ 440 por mês zeram a dívida em 6 meses, com uns ₳ 590 de juros, contra ₳ 1.784 pagando só o mínimo.", "Worked example: ₳ 440 a month clears the debt in 6 months, with about ₳ 590 of interest, against ₳ 1,784 paying only the minimum.")],
            "regra": P("Quanto mais você paga por mês, menos meses de juros sobre juros.", "The more you pay each month, the fewer months of interest on interest."),
        },
        {
            "quem": "nara",
            "pergunta": [P("Um detalhe perigoso: existe um pagamento que **nunca** acaba com a dívida. Comece pelos juros do primeiro mês sobre os ₳ 2.000, a 8%.", "A dangerous detail: there's a payment that **never** ends the debt. Start with the first month's interest on the ₳ 2,000, at 8%.")],
            "resposta": {"tipo": "numero", "pergunta": P("Quantos austrais de juros o primeiro mês cobra?", "How many australs of interest does the first month charge?"), "valor": 160, "tol": 0.5, "unidade": P("₳", "₳"), "casas": 0,
                         "erros": [{"valor": 16, "fb": P("8% de 2.000 é 0,08 × 2.000. Confira a vírgula.", "8% of 2,000 is 0.08 × 2,000. Check the decimal point.")},
                                   {"valor": 2160, "fb": P("Esse é o saldo com juros. A pergunta é só o valor dos juros.", "That's the balance with interest. The question is just the interest amount.")}]},
            "pistas": [P("Juros do mês = saldo × taxa.", "Month's interest = balance × rate."),
                       P("8% = 0,08.", "8% = 0.08."),
                       P("Exemplo resolvido: 2.000 × 0,08 = 160. Quem paga ₳ 160 ou menos por mês só paga juros, e a dívida nunca diminui.", "Worked example: 2,000 × 0.08 = 160. Paying ₳ 160 or less a month covers only interest, and the debt never shrinks.")],
            "concluir": P("Teste no laboratório anterior: com ₳ 160 ou menos por mês, a dívida não diminui nunca.", "Try it in the previous lab: at ₳ 160 or less a month, the debt never goes down."),
            "regra": P("Se o pagamento não passa dos juros do mês, a dívida nunca acaba.", "If the payment doesn't exceed the month's interest, the debt never ends."),
        },
        {
            "quem": "nara",
            "pergunta": [P("**Desafio do Ato I.** Penguin recebeu um **aumento**: a renda líquida foi de ₳ 2.100 para **₳ 2.400**. No mesmo mês, a Loja Farol oferece uma TV \"imperdível\": **₳ 1.800 em 18 × ₳ 140, sem entrada**. Penguin ainda está juntando para o curso de mergulho e a reserva está pela metade.",
                           "**Act I challenge.** Penguin got a **raise**: take-home pay went from ₳ 2,100 to **₳ 2,400**. The same month, the Lighthouse Store offers an \"unmissable\" TV: **₳ 1,800 in 18 × ₳ 140, no down payment**. Penguin is still saving for the diving course and the fund is half full.")],
            "resposta": {"tipo": "explicar", "titulo": P("Desafio do Ato I: o aumento e a oferta", "Act I challenge: the raise and the offer"), "minimo": 140,
                         "pergunta": P("O que Penguin faz com os ₳ 300 a mais e com a oferta da TV? Refaça o orçamento, diga quanto vai para a reserva e para a meta e avalie a oferta pelo **custo total**. **Explique o porquê** de cada escolha.",
                                       "What does Penguin do with the extra ₳ 300 and with the TV offer? Redo the budget, say how much goes to the fund and the goal and assess the offer by its **total cost**. **Explain why** for each choice."),
                         "criterios": [P("diz para onde vão os ₳ 300 a mais (reserva, meta, desejos) e por quê", "says where the extra ₳ 300 goes (fund, goal, wants) and why"),
                                       P("calcula o custo total da TV parcelada e compara com o preço à vista", "works out the TV's total cost in instalments and compares it with the cash price"),
                                       P("verifica se a parcela cabe no orçamento sem tirar a reserva", "checks whether the payment fits the budget without taking from the fund"),
                                       P("chega a uma decisão e justifica", "reaches a decision and justifies it")],
                         "modelo": P("Os ₳ 300 a mais não viram gasto automático: ₳ 150 completam a reserva mais rápido, ₳ 100 aceleram o curso e ₳ 50 vão para lazer, porque o orçamento não é proibir. A TV parcelada custa 18 × 140 = ₳ 2.520, ₳ 720 a mais que à vista (40%), e prende ₳ 140 por mês por um ano e meio, atrasando curso e reserva. Penguin recusa agora; se ainda quiser a TV, junta e compra à vista depois que a reserva estiver completa.",
                                    "The extra ₳ 300 doesn't become automatic spending: ₳ 150 fills the fund faster, ₳ 100 speeds up the course and ₳ 50 goes to fun, because a budget isn't banning. The TV in instalments costs 18 × 140 = ₳ 2,520, ₳ 720 more than cash (40%), and locks ₳ 140 a month for a year and a half, delaying course and fund. Penguin says no for now; if he still wants the TV, he saves and pays cash once the fund is full.")},
            "pistas": [P("Use o que viu nos mundos 01 a 04: orçamento, reserva, meta e custo total.", "Use what you saw in worlds 01 to 04: budget, fund, goal and total cost."),
                       P("Custo total da TV: parcelas × valor. Compare com ₳ 1.800.", "The TV's total cost: payments × amount. Compare with ₳ 1,800."),
                       P("Exemplo resolvido: \"₳ 150 para a reserva, ₳ 100 para o curso, ₳ 50 para lazer. TV: 18 × 140 = ₳ 2.520, ₳ 720 a mais; recuso por agora porque atrasaria a reserva.\"", "Worked example: \"₳ 150 to the fund, ₳ 100 to the course, ₳ 50 to fun. TV: 18 × 140 = ₳ 2,520, ₳ 720 more; I say no for now because it would delay the fund.\"")],
            "regra": P("Aumento de renda: decida antes para onde vai. Oferta: custo total e se cabe sem tirar a reserva.", "A pay rise: decide in advance where it goes. An offer: total cost and whether it fits without taking from the fund."),
        },
    ],
    "transferencia": {
        "quem": "teo",
        "pergunta": [P("Tenho duas dívidas: **₳ 800 no rotativo do cartão** (8% ao mês) e **₳ 1.500 num empréstimo da Cooperativa** (2% ao mês). Pago as parcelas de sempre nas duas, e este mês sobraram **₳ 300 extras**.", "I have two debts: **₳ 800 on card revolving credit** (8% a month) and **₳ 1,500 on a Cooperative loan** (2% a month). I pay the usual instalments on both, and this month I have **₳ 300 extra**.")],
        "resposta": {"tipo": "escolha", "pergunta": P("Onde os ₳ 300 extras rendem mais?", "Where does the extra ₳ 300 go furthest?"), "opcoes": [
            op("No empréstimo da Cooperativa, que é a dívida maior e tem mais parcelas", "On the Cooperative loan, which is the bigger debt and has more payments left", False, "Maior não é mais cara. Cada austral no cartão economiza 8% ao mês; no empréstimo, 2%.", "Bigger isn't more expensive. Each austral on the card saves 8% a month; on the loan, 2%."),
            op("No rotativo do cartão, que tem os juros mais altos", "On the card's revolving credit, which has the highest interest", True, "Isso. Atacar primeiro a dívida mais cara (o método “avalanche”) economiza mais juros.", "Right. Tackling the most expensive debt first (the “avalanche” method) saves the most interest."),
            op("Metade em cada uma", "Half on each", False, "Dividir é melhor que nada, mas cada austral rende mais na dívida de 8%.", "Splitting beats nothing, but each austral goes further on the 8% debt."),
        ]},
        "pistas": [P("Qual dívida cobra mais juros por mês?", "Which debt charges more interest a month?"),
                   P("Cada ₳ 1 pago a mais no cartão evita quanto de juros no mês? E no empréstimo?", "Each extra ₳ 1 paid on the card avoids how much interest a month? And on the loan?"),
                   P("Exemplo resolvido: ₳ 300 no cartão evitam ₳ 24 de juros no mês seguinte; no empréstimo, só ₳ 6.", "Worked example: ₳ 300 on the card avoids ₳ 24 of interest the next month; on the loan, only ₳ 6.")],
        "regra": P("Dinheiro extra vai primeiro para a dívida de juros mais altos.", "Extra money goes first to the highest-interest debt."),
    },
    "revisao": [{"quem": "nara", "pergunta": P("Uma dívida de ₳ 1.000 a 10% ao mês. Pagando ₳ 100 por mês, o que acontece?", "A ₳ 1,000 debt at 10% a month. Paying ₳ 100 a month, what happens?"),
                 "resposta": {"tipo": "escolha", "opcoes": [
                     op("Acaba em 10 meses", "It ends in 10 months", False, "Os juros do mês são ₳ 100: o pagamento só cobre os juros.", "The month's interest is ₳ 100: the payment only covers interest."),
                     op("Nunca acaba: o pagamento só cobre os juros", "It never ends: the payment only covers interest", True, "Isso: 10% de 1.000 = 100.", "Right: 10% of 1,000 = 100."),
                     op("Acaba em 5 meses", "It ends in 5 months", False, "Nem com ₳ 200 seria tão rápido, e com ₳ 100 ela não diminui.", "Not even ₳ 200 would be that fast, and at ₳ 100 it doesn't shrink.")]}}],
    "diario": P("Fatura paga inteira em dia não tem juros; o resto vai para o rotativo, um dos créditos mais caros. Pagar só o mínimo faz a dívida durar anos e custar quase o dobro. Pague o máximo possível, comece pela dívida de juros mais altos, e lembre: pagamento que não passa dos juros do mês nunca acaba com a dívida.",
                "A bill paid in full on time has no interest; the rest goes into revolving credit, one of the most expensive kinds. Paying only the minimum makes debt last years and cost almost double. Pay as much as possible, start with the highest-interest debt, and remember: a payment that doesn't exceed the month's interest never ends the debt."),
}

MUNDOS = [
    {"numero": "01", "nome": "Budget", "tema": P("Renda, despesas e orçamento", "Income, expenses and budget"),
     "resumo": P("Entender para onde o dinheiro vai e montar um orçamento que fecha o mês com reserva.", "Understand where the money goes and build a budget that closes the month with savings."),
     "missoes": ["o-primeiro-salario", "o-mes-que-fecha"]},
    {"numero": "02", "nome": "Goals", "tema": P("Metas e reserva", "Goals and savings"),
     "resumo": P("Transformar desejos em metas com prazo e proteger as metas com uma reserva de emergência.", "Turn wishes into goals with deadlines and protect them with an emergency fund."),
     "missoes": ["meta-com-data", "o-imprevisto"]},
    {"numero": "03", "nome": "Interest", "tema": P("Juros simples e compostos", "Simple and compound interest"),
     "resumo": P("Ver os juros compostos acelerarem e usar o tempo a seu favor, sem cair em promessas de golpe.", "Watch compound interest speed up and use time in your favour, without falling for scam promises."),
     "missoes": ["juros-sobre-juros", "o-tempo-trabalha"]},
    {"numero": "04", "nome": "Credit", "tema": P("Crédito, CET e endividamento", "Credit, APR and debt"),
     "resumo": P("Comparar ofertas pelo custo total e pelo CET, dentro do orçamento, e escapar da bola de neve do rotativo.", "Compare offers by total cost and APR, within the budget, and escape the revolving-credit snowball."),
     "missoes": ["duas-ofertas", "o-minimo-do-cartao"]},
]
MISSOES = [salario, mes_fecha, meta_data, imprevisto, juros_sobre_juros, tempo_trabalha, duas_ofertas, minimo_cartao]

# Atos II, III e IV (mundos 05 a 14), cada um no seu módulo
import missoes_ato2  # noqa: E402
import missoes_ato3  # noqa: E402
import missoes_ato4  # noqa: E402
for _ato in (missoes_ato2, missoes_ato3, missoes_ato4):
    MUNDOS += _ato.MUNDOS
    MISSOES += _ato.MISSOES


# Os 14 mundos (com a troca da decisão do hub: Credit 04, Inflation 05), para o mapa mostrar a jornada inteira.
# Vêm da mesma fonte da ementa (ferramentas/conteudo.py).
sys.path.insert(0, str(RAIZ / "ferramentas"))
from conteudo import ATOS as _ATOS  # noqa: E402

ATOS = [{"no": P(*a["no"]), "nome": a["nome"], "sub": P(*a["sub"]),
         "mundos": [m[0] for m in a["mundos"]]} for a in _ATOS]
FUTUROS = [{"numero": m[0], "nome": m[1], "tema": P(*m[2])}
           for a in _ATOS for m in a["mundos"] if m[0] not in {x["numero"] for x in MUNDOS}]


def conferir_coerencia():
    """Confere o que dá para conferir sem navegador: mundos e missões batem, toda etapa tem pistas com exemplo
    resolvido no fim, toda escolha tem uma certa, e os números das metas batem com as contas."""
    problemas = []
    ids = [m["id"] for m in MISSOES]
    if ids != [x for m in MUNDOS for x in m["missoes"]]:
        problemas.append("a ordem das missões em MUNDOS não bate com MISSOES")
    for m in MISSOES:
        for i, et in enumerate([*m["etapas"], m["transferencia"]]):
            onde = f"{m['id']} etapa {i + 1}"
            if len(et.get("pistas", [])) < 3:
                problemas.append(f"{onde}: precisa de 3 pistas (a última é o exemplo resolvido)")
            r = et.get("resposta", {})
            if r.get("tipo") == "escolha" and sum(1 for o in r["opcoes"] if o["ok"]) != 1:
                problemas.append(f"{onde}: a escolha precisa de exatamente uma certa")
            if et.get("bancada", {}).get("tipo") == "classificar" and any("valor" not in it and et["bancada"].get("somar") for it in et["bancada"]["itens"]):
                problemas.append(f"{onde}: classificar com somar precisa de valor em todos os itens")
            if r.get("tipo") == "explicar" and not (r.get("criterios") and r.get("modelo")):
                problemas.append(f"{onde}: desafio de explicação precisa de critérios (rubrica) e resposta-modelo")
            for chave in (et.get("bancada") or {}).get("solucao", {}):
                if chave not in {"porMes", "paraReserva", "taxa", "periodos", "principal", "aporte", "pagamento", "renda"} | {c["id"] for c in (et["bancada"].get("categorias") or []) + (et["bancada"].get("ativos") or [])}:
                    problemas.append(f"{onde}: solucao com controle desconhecido {chave}")
        if sum(1 for o in m["licao"]["confira"]["opcoes"] if o["ok"]) != 1:
            problemas.append(f"{m['id']}: a conferência da lição precisa de exatamente uma certa")
    return problemas


def arquivos():
    out = {DEST / "mundos.json": {"versao": 1, "mundos": MUNDOS, "atos": ATOS, "futuros": FUTUROS}}
    for m in MISSOES:
        out[DEST / "missoes" / f"{m['id']}.json"] = m
    return {p: json.dumps(d, ensure_ascii=False, indent=1) + "\n" for p, d in out.items()}


def main():
    conferir = "--conferir" in sys.argv
    ruins = conferir_coerencia()
    for p, txt in arquivos().items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    esquema = (RAIZ / "supabase" / "esquema.sql").read_text(encoding="utf-8")
    if f"'missoes', 'concluida', {len(MISSOES)})" not in esquema:
        ruins.append(f"supabase/esquema.sql (o mínimo do certificado deve ser {len(MISSOES)}, o número de missões)")
    if ruins:
        print("Conteúdo com problema (rode python3 ferramentas/gerar_missoes.py):", *ruins, sep="\n  ")
        sys.exit(1)
    print("conteúdo do jogo em dia" if conferir else f"{len(MISSOES)} missões gravadas em conteudo/")


if __name__ == "__main__":
    main()
