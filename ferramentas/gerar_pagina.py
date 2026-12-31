#!/usr/bin/env python3
"""Gera as duas páginas estáticas do Penguin.money a partir de ferramentas/conteudo.py:

  index.html          o JOGO (endereço raiz /penguin-money/): casca do app com texto real para busca,
                      JSON-LD e os símbolos SVG (pinguim e retratos) que o jogo usa;
  ementa/index.html   a ementa completa (14 mundos em 4 atos), com troca de idioma.

Uso:
  python3 ferramentas/gerar_pagina.py             # regrava as duas páginas
  python3 ferramentas/gerar_pagina.py --conferir  # falha se alguma estiver desatualizada (CI)
"""
import html, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from conteudo import ATOS, CICLO, PERSONAGENS, NIVEIS, FRONTEIRAS, REFERENCIAS  # noqa: E402

RAIZ = os.path.dirname(AQUI)
JOGO = "https://yucavalcante.com/penguin-money/"
EMENTA = JOGO + "ementa/"
CSP_JOGO = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
            "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'")
CSP_EMENTA = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
              "connect-src 'self' https://*.goatcounter.com; manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'")

TIT_JOGO = "Curso de educação financeira grátis, jogando · Penguin.money"
DESC_JOGO = ("Educação financeira grátis e do zero, jogando: monte o orçamento, planeje metas, veja os juros "
             "compostos e compare crédito pelo custo total. Primeira missão sem conta.")
TIT_EMENTA = "Educação financeira grátis, do zero: ementa · Penguin.money"
DESC_EMENTA = ("Curso de educação financeira grátis e do zero, jogando: orçamento, metas, reserva, juros, crédito, "
               "inflação, dívidas e investimentos. 14 mundos.")
OG_ALT = "O pinguim Penguin, de cachecol coral, no cais de Porto Austral, com o nome Penguin.money."

MVP = {f"{n:02d}" for n in range(1, 15)}  # todos os 14 mundos jogáveis desde 22/12


def e(s):
    return html.escape(s, quote=True)


def T(pt, en, tag="span", cls="", attrs=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{e(pt)}" data-en="{e(en)}">{e(pt)}</{tag}>'


def P(par, tag="span", cls="", attrs=""):
    return T(par[0], par[1], tag, cls, attrs)


# ---------- símbolos SVG: o desenho do Penguin vem de js/jogo/pinguim.js (a mesma fonte do Penguin animado) ----------
with open(os.path.join(RAIZ, "js", "jogo", "pinguim.js"), encoding="utf-8") as _f:
    _FONTE_P = _f.read()
GRADIENTES = re.search(r"export const GRADIENTES = `(.*?)`;", _FONTE_P, re.S).group(1)
CORPO_P = re.search(r"export const PINGUIM = `(.*?)`;", _FONTE_P, re.S).group(1)
PINGUIM = f'''<clipPath id="pg-recorte-2"><circle cx="60" cy="60" r="58"/></clipPath>
    <clipPath id="pg-recorte"><circle cx="60" cy="60" r="55"/></clipPath>
    <g id="pinguim-corpo">{CORPO_P}</g>
    <symbol id="pinguim" viewBox="124 80 240 262"><use href="#pinguim-corpo"/></symbol>'''

RETRATOS = '''<symbol id="retrato-penguin" viewBox="0 0 120 120"><circle cx="60" cy="60" r="58" fill="#7DB6D3"/><path d="M3 74Q30 58 60 68T117 66A58 58 0 0 1 3 74Z" fill="#F1F7FA"/><g clip-path="url(#pg-recorte)"><svg x="4" y="6" width="112" height="112" viewBox="176 88 140 140"><use href="#pinguim-corpo"/></svg></g></symbol>
    <symbol id="retrato-nara" viewBox="0 0 120 120"><circle cx="60" cy="60" r="58" fill="#FFD07A"/><g clip-path="url(#pg-recorte-2)"><path d="M2 78Q30 62 60 72T118 70A58 58 0 0 1 2 78Z" fill="#F2A33A"/><path d="M24 104C18 84 28 62 46 52L74 70C82 84 85 98 83 113A58 58 0 0 1 24 105Z" fill="#F7FBFD"/><path d="M16 98C16 84 24 74 36 70C44 84 45 100 42 115A58 58 0 0 1 16 98Z" fill="#174A70"/><path d="M34 46C34 26 50 16 64 20C78 24 82 38 78 50C74 66 60 76 48 70C38 66 34 58 34 46Z" fill="#F7FBFD"/><path d="M50 40Q62 31 76 38Q70 45 60 44Q54 44 50 40Z" fill="#0B2238"/><circle cx="66" cy="42" r="3.400" fill="#F7FBFD"/><circle cx="66.600" cy="42" r="1.900" fill="#0B2238"/><path d="M76 42C92 42 106 48 112 56C114 62 110 66 106 63C98 58 86 58 74 56Z" fill="#F2A33A"/><path d="M104 52C112 54 115 60 112 65C108 67 105 63 104 60Z" fill="#E2614A"/><path d="M75 50Q90 50 103 57" fill="none" stroke="#C4661C" stroke-width="1.800"/><path d="M36 64Q52 82 76 66L79 74Q56 92 34 74Z" fill="#174A70"/></g></symbol>
    <symbol id="retrato-teo" viewBox="0 0 120 120"><circle cx="60" cy="60" r="58" fill="#2C6E9B"/><g clip-path="url(#pg-recorte-2)"><path d="M3 72Q30 60 60 70T117 68A58 58 0 0 1 3 72Z" fill="#174A70"/><path d="M21 102C18 78 34 60 58 58C84 58 100 78 98 104A58 58 0 0 1 21 102Z" fill="#7DB6D3"/><path d="M38 114C36 96 46 84 62 84C78 84 87 97 85 112A58 58 0 0 1 38 114Z" fill="#BFDDEA"/><path d="M28 48C28 28 44 16 62 16C82 16 96 30 96 50C96 70 80 82 62 82C42 82 28 68 28 48Z" fill="#7DB6D3"/><path d="M44 60C44 50 52 46 62 46C74 46 82 52 82 61C82 71 73 77 63 77C52 77 44 70 44 60Z" fill="#F1F7FA"/><path d="M55 48Q63 44 71 48Q70 56 63 57Q56 56 55 48Z" fill="#0B2238"/><path d="M63 57V63M63 63Q56 69 51 64M63 63Q70 69 75 64" fill="none" stroke="#0B2238" stroke-width="2.200" stroke-linecap="round"/><circle cx="45" cy="42" r="5.600" fill="#0B2238"/><circle cx="80" cy="42" r="5.600" fill="#0B2238"/><circle cx="46.800" cy="40" r="1.900" fill="#fff"/><circle cx="81.800" cy="40" r="1.900" fill="#fff"/><path d="M46 63l-20 -4M46 67l-19 3M80 63l20 -4M80 67l19 3" stroke="#F1F7FA" stroke-width="1.600" stroke-linecap="round"/><path d="M40 26l3 0M50 22l3 0M76 24l3 0M36 34l2 0M68 21l3 0" stroke="#2C6E9B" stroke-width="3" stroke-linecap="round"/><path d="M34 74Q60 94 92 74L95 83Q62 104 31 83Z" fill="#F2A33A"/></g></symbol>'''


def simbolos():
    return f'''<svg class="simbolos" width="0" height="0" aria-hidden="true" focusable="false">
  <defs>
    {GRADIENTES}
    {PINGUIM}
    {RETRATOS}
  </defs>
</svg>'''


def json_ld(url, carga):
    secoes = []
    for ato in ATOS:
        for no, nome, tema, _comp, _m in ato["mundos"]:
            secoes.append({"@type": "Syllabus", "name": f"Mundo {no}: {nome} ({tema[0]})", "description": _comp[0]})
    dado = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": "Curso de educação financeira grátis · Penguin.money",
        "description": ("Educação financeira do zero, jogando: orçamento, metas e reserva de emergência, juros simples e compostos, "
                        "crédito e custo efetivo total, inflação, dívidas, investimentos e impostos. Gratuito, em português e inglês."),
        "url": url,
        "inLanguage": ["pt-BR", "en"],
        "isAccessibleForFree": True,
        "educationalLevel": "Iniciante",
        "teaches": ["Orçamento pessoal", "Metas financeiras", "Reserva de emergência", "Juros compostos",
                    "Custo efetivo total (CET)", "Cartão de crédito e rotativo", "Inflação", "Investimentos"],
        "image": JOGO + "img/og.png",
        "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
        "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
        "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": carga},
        "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
    }
    if secoes and url == EMENTA:
        dado["syllabusSections"] = secoes
    return json.dumps(dado, ensure_ascii=False, indent=1)


def cabeca_comum(titulo, desc, url, csp, css, prefixo=""):
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#2F6690">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pt-BR" href="{url}">
<link rel="icon" href="{prefixo}img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="{prefixo}img/icone.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefixo}img/apple-touch-icon.png">
<link rel="manifest" href="{prefixo}manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="Penguin.money · educação financeira grátis, jogando">
<meta property="og:description" content="Orçamento, metas, juros e crédito do zero, jogando, em Porto Austral. Gratuito, open source e bilíngue.">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{JOGO}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{prefixo}fontes/fraunces-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefixo}fontes/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefixo}css/{css}">'''


# ---------- index.html: o jogo ----------
def pagina_jogo():
    mundos = "".join(f"<li>{no} · {nome}: {e(tema[0])}</li>" for no, nome, tema, _c, _m in ATOS[0]["mundos"])
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
{cabeca_comum(TIT_JOGO, DESC_JOGO, JOGO, CSP_JOGO, "jogo.css?v=2")}
<script type="application/ld+json">
{json_ld(JOGO, "PT4H")}
</script>
<link rel="modulepreload" href="js/jogo/app.js">
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
{simbolos()}
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="envelope carregando">
    <h1>Penguin.money: curso de educação financeira grátis, jogando</h1>
    <p>Aprenda educação financeira do zero ao lado do pinguim Penguin, recém-chegado a Porto Austral: receba o primeiro salário, monte um orçamento que fecha, planeje uma meta com reserva para imprevistos, preveja o efeito dos juros compostos e compare ofertas de crédito pelo custo total. Moeda e empresas fictícias, sem recomendação de investimento. Abrindo o caderno do Penguin…</p>
    <ul>{mundos}</ul>
    <noscript><p>O jogo precisa de JavaScript ligado. / The game needs JavaScript enabled. <a href="ementa/">Ver a ementa / See the syllabus</a></p></noscript>
  </div>
</main>
<div id="anuncio" class="visualmente-oculto" aria-live="polite"></div>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''


# ---------- ementa/index.html ----------
def aulas_html():
    caminho = os.path.join(RAIZ, "conteudo", "mundos.json")
    mundos = json.load(open(caminho, encoding="utf-8"))["mundos"]
    itens = []
    for m in mundos:
        for mid in m["missoes"]:
            seo = json.load(open(os.path.join(RAIZ, "conteudo", "missoes", mid + ".json"), encoding="utf-8"))["seo"]
            pt = seo["titulo"]["pt"].split(":")[0]
            en = seo["titulo"]["en"].split(":")[0]
            itens.append(f'          <li><span class="aula-no">{m["numero"]}</span> <a href="../aulas/{seo["slug"]}/">{T(pt, en)}</a></li>')
    return ('      <div class="aulas-abertas">\n'
            f'        <h3>{T("Aulas abertas dos 14 mundos", "Open lessons from all 14 worlds")}</h3>\n'
            f'        <p>{T("Cada aula explica a ideia com um exemplo de Porto Austral e leva direto para a missão jogável.", "Each lesson explains the idea with a Porto Austral example and takes you straight to the playable mission.")}</p>\n'
            '        <ul>\n' + "\n".join(itens) + '\n        </ul>\n      </div>')


def mundo_html(no, nome, tema, comp, missao):
    mvp = no in MVP
    selo = T("Jogável", "Playable", "span", "selo-mvp") if mvp else T("Em breve", "Coming soon", "span", "selo-breve")
    return f'''          <li class="mundo{' mvp' if mvp else ''}">
            <p class="mundo-topo"><span class="mundo-no">{no}</span>{selo}</p>
            <h4><span lang="en">{e(nome)}</span> · {P(tema)}</h4>
            {P(comp, "p", "comp")}
            <p class="dominio">{T("Missão do mundo", "World mission", "span", "dom-rot")} {P(missao)}</p>
          </li>'''


def ato_html(k, ato):
    mundos = "\n".join(mundo_html(*m) for m in ato["mundos"])
    mitos = ""
    if ato.get("mitos"):
        itens = "".join(f"<li>{P(m)}</li>" for m in ato["mitos"])
        mitos = f'<div class="mitos">{T("Equívocos que o ato desmonta", "Misconceptions this act takes apart", "p", "mini-tit")}<ul>{itens}</ul></div>'
    return f'''      <article class="ato" id="ato-{k + 1}" aria-labelledby="ato-{k + 1}-tit">
        <header class="ato-cab">
          {P(ato["no"], "p", "rotulo")}
          <h3 id="ato-{k + 1}-tit"><span lang="en">{ato["nome"]}</span></h3>
          {P(ato["sub"], "p", "ato-sub")}
          {P(ato["meta"], "p")}
        </header>
        <ol class="mundos">
{mundos}
        </ol>
        <div class="ato-pe">
          <div class="checkpoint">{T("Desafio de fechamento", "Closing challenge", "p", "mini-tit")}{P(ato["checkpoint"], "p")}</div>
          {mitos}
        </div>
      </article>'''


def pagina_ementa():
    atos = "\n".join(ato_html(k, a) for k, a in enumerate(ATOS))
    ciclo = "\n".join(f'        <li><span class="etapa-no">{k + 1}</span>{P(n, "h3")}{P(d, "p")}</li>' for k, (n, d) in enumerate(CICLO))
    pers = "\n".join(f'''        <li class="pers">
          <svg class="retrato" viewBox="0 0 120 120" aria-hidden="true"><use href="#retrato-{s}"/></svg>
          <div><h3>{n}</h3>{P(papel, "p", "papel")}{P(d, "p")}</div>
        </li>''' for s, n, papel, d in PERSONAGENS)
    niveis = "\n".join(f'          <li>{P(n, "strong")} {P(d)}</li>' for n, d in NIVEIS)
    front = "\n".join(f'          <li><a href="/{s}/">{n}</a> {P(d)}</li>' for s, n, d in FRONTEIRAS)
    refs = "\n".join(f'          <li><a href="{u}" rel="noopener">{e(n)}</a></li>' for u, n in REFERENCIAS)
    aulas = aulas_html()
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
{cabeca_comum(TIT_EMENTA, DESC_EMENTA, EMENTA, CSP_EMENTA, "penguin.css?v=1", "../")}
<script type="application/ld+json">
{json_ld(EMENTA, "PT30H")}
</script>
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#principal" data-pt="Pular para o conteúdo" data-en="Skip to content">Pular para o conteúdo</a>
{simbolos()}
<header class="topo">
  <div class="topo-in">
    <a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna" data-pt-aria-label="Voltar para a Code Fauna" data-en-aria-label="Back to Code Fauna"><span aria-hidden="true">&lt;</span><span class="voltar-txt"> Code Fauna</span></a>
    <a class="marca-topo" href="../" aria-label="Penguin.money: abrir o jogo" data-pt-aria-label="Penguin.money: abrir o jogo" data-en-aria-label="Penguin.money: open the game"><img src="../img/icone.svg" alt="" width="32" height="32"><span>Penguin<em>.money</em></span></a>
    <button type="button" class="b-idioma" id="b-idioma" lang="en" aria-label="EN: Switch to English">EN</button>
  </div>
</header>

<main id="principal">
  <section class="heroi" aria-labelledby="titulo">
    <div class="wrap heroi-in">
      <div>
        <p class="sobretitulo"><span>Code Fauna · Nº 33</span> {T("Educação financeira", "Personal finance")}</p>
        <h1 id="titulo"><span class="marca">Penguin<em>.money</em></span> {T("Curso de educação financeira grátis, do zero", "A free personal finance course, from zero", "span", "h1-busca")}</h1>
        {T("Em Porto Austral, o pinguim Penguin acabou de chegar para trabalhar no estaleiro do cais. Com ele, você vive cada etapa da vida financeira: o primeiro salário, o orçamento que precisa fechar, a meta com prazo, o imprevisto, os juros que trabalham a favor ou contra, e o crédito que parece barato. Você prevê antes de ver, mexe nos números e explica a escolha.", "In Porto Austral, Penguin the penguin has just arrived to work at the dockyard. With him, you live each stage of financial life: the first paycheck, the budget that has to balance, the goal with a deadline, the surprise expense, interest working for or against you, and credit that looks cheap. You predict before you see, play with the numbers and explain your choice.", "p", "lead")}
        <p class="acoes"><a class="cta" href="../">{T("Começar a jornada", "Start the journey")} <span aria-hidden="true">→</span></a> <a class="cta fantasma" href="#mundos">{T("Ver os 14 mundos", "See the 14 worlds")}</a></p>
        {T("Moeda (austral, ₳) e empresas fictícias. O jogo ensina a decidir; não recomenda produtos nem dá aconselhamento financeiro pessoal.", "Fictional currency (austral, ₳) and companies. The game teaches you to decide; it doesn't recommend products or give personal financial advice.", "p", "aviso")}
      </div>
      <figure class="heroi-arte">
        <svg viewBox="0 0 360 330" role="img" aria-labelledby="arte-tit">
          <title id="arte-tit" data-pt="O pinguim Penguin, de cachecol coral, num bloco de gelo no cais, com moedas empilhadas ao lado" data-en="Penguin the penguin, in a coral scarf, on an ice block at the dock, with stacked coins beside him">O pinguim Penguin, de cachecol coral, num bloco de gelo no cais, com moedas empilhadas ao lado</title>
          <path class="mar" d="M0 262q30-10 60 0t60 0t60 0t60 0t60 0t60 0V330H0Z"/>
          <path class="gelo" d="M70 238h170l14 34H56Z"/>
          <g class="moedas"><ellipse cx="292" cy="250" rx="26" ry="8"/><ellipse cx="292" cy="238" rx="26" ry="8"/><ellipse cx="292" cy="226" rx="26" ry="8"/><ellipse cx="292" cy="214" rx="26" ry="8"/></g>
          <text class="moeda-sim" x="292" y="218" text-anchor="middle">₳</text>
          <use href="#pinguim" x="62" y="24" width="190" height="245"/>
        </svg>
      </figure>
    </div>
  </section>

  <section class="numeros" aria-label="O curso em números" data-pt-aria-label="O curso em números" data-en-aria-label="The course in numbers">
    <ul class="wrap">
      <li><strong>14</strong>{T("mundos", "worlds")}</li>
      <li><strong>4</strong>{T("atos", "acts")}</li>
      <li><strong>28</strong>{T("missões jogáveis", "playable missions")}</li>
      <li><strong>₳ 0</strong>{T("de custo, para sempre", "cost, forever")}</li>
    </ul>
  </section>

  <section class="ementa" id="mundos" aria-labelledby="ementa-tit">
    <div class="wrap">
      <p class="rotulo">{T("Ementa", "Syllabus")}</p>
      <h2 id="ementa-tit">{T("Catorze mundos em quatro atos", "Fourteen worlds in four acts")}</h2>
      {T("Do primeiro salário ao plano de vida. Cada mundo termina com uma situação nova, de outra pessoa, e a revisão espaçada traz os conceitos de volta. Os 14 mundos estão no jogo, e o último termina com o projeto final: um plano de 12 meses avaliado por rubrica.", "From the first paycheck to a life plan. Each world ends with a new situation, for someone else, and spaced review brings concepts back. All 14 worlds are in the game, and the last one ends with the final project: a 12-month plan assessed by a rubric.", "p", "lead")}
{atos}
{aulas}
    </div>
  </section>

  <section class="ciclo" aria-labelledby="ciclo-tit">
    <div class="wrap">
      <p class="rotulo">{T("Como funciona", "How it works")}</p>
      <h2 id="ciclo-tit">{T("Cada missão em cinco passos", "Each mission in five steps")}</h2>
      <ol class="etapas">
{ciclo}
      </ol>
      <h3 class="h3-niveis">{T("O que conta como domínio", "What counts as mastery")}</h3>
      <ul class="niveis">
{niveis}
      </ul>
    </div>
  </section>

  <section class="personagens" aria-labelledby="pers-tit">
    <div class="wrap">
      <p class="rotulo">{T("Personagens", "Characters")}</p>
      <h2 id="pers-tit">{T("Quem você encontra no cais", "Who you meet at the dock")}</h2>
      <ul class="lista-pers">
{pers}
      </ul>
    </div>
  </section>

  <section class="publico" aria-labelledby="publico-tit">
    <div class="wrap publico-in">
      <div>
        <p class="rotulo">{T("Para quem é", "Who it is for")}</p>
        <h2 id="publico-tit">{T("Só precisa da conta de padaria", "All you need is everyday arithmetic")}</h2>
        {T("Para quem vai receber o primeiro salário, quem quer sair do vermelho ou quem nunca entendeu juros compostos. O laboratório faz as contas; você decide e explica. Funciona no celular, sem instalar nada e com a primeira missão sem conta.", "For anyone about to get their first paycheck, wanting to get out of debt, or who never understood compound interest. The lab does the maths; you decide and explain. Works on your phone, nothing to install, and the first mission needs no account.", "p")}
        {T("Acessível por princípio: teclado, leitor de tela, tabela para todo gráfico, cor nunca como único sinal, animações e sons que podem ser desligados.", "Accessible by principle: keyboard, screen readers, a table for every chart, colour never the only signal, animations and sounds you can turn off.", "p")}
      </div>
      <div>
        <h3>{T("Como ele conversa com os outros jogos", "How it fits with the other games")}</h3>
        <ul class="fronteiras">
{front}
        </ul>
      </div>
    </div>
  </section>
</main>

<footer class="rodape">
  <div class="wrap rodape-in">
    <div>
      <p class="marca-rodape"><img src="../img/icone.svg" alt="" width="36" height="36"><span>Penguin<em>.money</em></span></p>
      {T("Um jogo da Code Fauna, coleção gratuita e open source de jogos para aprender tecnologia e as habilidades em volta dela. Projeto de Yury Cavalcante.", "A Code Fauna game, a free and open source collection of games to learn tech and the skills around it. A project by Yury Cavalcante.", "p")}
      <p class="links-rodape"><a href="/code-fauna/">{T("Todos os jogos", "All games")}</a> <a href="https://github.com/YUCAVALCANTE/penguin-money">GitHub</a> <a href="/code-fauna/privacidade/" data-pt="Privacidade" data-en="Privacy" data-href-en="/code-fauna/privacidade/#en">Privacidade</a> <a href="/code-fauna/termos/" data-pt="Termos de uso" data-en="Terms of use" data-href-en="/code-fauna/termos/#en">Termos de uso</a></p>
    </div>
    <div>
      <p class="mini-tit">{T("Fontes oficiais para consultar", "Official sources to check")}</p>
      <ul class="refs">
{refs}
      </ul>
    </div>
    <div>
      <p class="mini-tit">{T("Licenças", "Licenses")}</p>
      {T("Código sob AGPL-3.0. Textos e arte sob CC BY-NC-SA 4.0: use em aulas e projetos sem fins lucrativos, citando a fonte, mas não venda. Fontes sob SIL OFL.", "Code under AGPL-3.0. Text and art under CC BY-NC-SA 4.0: use it in classes and non-profit projects with credit, but don't sell it. Fonts under SIL OFL.", "p")}
      <p class="lema-rodape" lang="en">Different worlds. Different languages. One journey.</p>
    </div>
  </div>
</footer>
<script src="../js/penguin.js"></script>
</body>
</html>
'''


def main():
    alvos = {os.path.join(RAIZ, "index.html"): pagina_jogo(),
             os.path.join(RAIZ, "ementa", "index.html"): pagina_ementa()}
    conferir = "--conferir" in sys.argv
    erro = False
    for alvo, saida in alvos.items():
        nome = os.path.relpath(alvo, RAIZ)
        if conferir:
            atual = open(alvo, encoding="utf-8").read() if os.path.exists(alvo) else ""
            if atual != saida:
                print(f"{nome} está desatualizado: rode python3 ferramentas/gerar_pagina.py")
                erro = True
            continue
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        with open(alvo, "w", encoding="utf-8") as f:
            f.write(saida)
        print(f"{nome} gerado")
    if conferir:
        if erro:
            sys.exit(1)
        print("index.html e ementa/index.html em dia")


if __name__ == "__main__":
    main()
