# Penguin.money

**Understand money. Build your future.**
Curso de educação financeira grátis, do zero e jogando, da [Code Fauna](https://yucavalcante.com/code-fauna/). Em português e inglês.

- Jogar: https://yucavalcante.com/penguin-money/
- Ementa: https://yucavalcante.com/penguin-money/ementa/

> **Situação:** curso completo: os 14 mundos em 4 atos, 28 missões jogáveis, um desafio de explicação no fim de cada ato e o projeto final (um plano financeiro de 12 meses avaliado por rubrica de 4 níveis). O mundo 10 usa regras reais do Brasil em R$, com data de conferência (dezembro de 2026) e fontes oficiais.

## O jogo

Em Porto Austral, o pinguim Penguin acabou de chegar para trabalhar no estaleiro do cais. Com ele, você vive cada etapa da vida financeira: o primeiro salário, o orçamento que precisa fechar, a meta com prazo, o imprevisto, os juros e o crédito que parece barato. Cada missão segue o mesmo ciclo: observar, prever (com grau de certeza), experimentar no laboratório, interpretar e transferir para uma situação nova.

| Mundo | Missões | Laboratório |
| --- | --- | --- |
| 01 Budget | O primeiro salário · O mês que fecha | classificar despesas, orçamento com faixas |
| 02 Goals | Meta com data · O imprevisto | meta com prazo, reserva contra imprevistos |
| 03 Interest | Juros sobre juros · O tempo trabalha | curvas de juros simples e compostos, aportes |
| 04 Credit | Duas ofertas · O mínimo do cartão | custo total e custo efetivo, dívida do cartão |

Moeda (austral, ₳) e empresas fictícias. O jogo ensina a decidir; não recomenda produtos nem dá aconselhamento financeiro pessoal. A referência oficial é o GDD conceitual, no hub: [docs/gdd/penguin-money.md](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/penguin-money.md). A ordem 04 Credit / 05 Inflation segue a decisão do hub que trouxe o jogo para desenvolvimento.

## Como funciona por dentro

- HTML, CSS e JavaScript puros (módulos ES), sem build. A raiz (`index.html`) é o jogo; a ementa fica em `ementa/`.
- Conteúdo gerado por Python: `ferramentas/gerar_missoes.py` (missões em `conteudo/`), `ferramentas/gerar_pagina.py` (raiz e ementa, a partir de `ferramentas/conteudo.py`) e `ferramentas/gerar_aulas.py` (páginas `aulas/<slug>/`, que imprimem as URLs do sitemap). O CI confere se tudo está em dia (`--conferir`).
- Progresso no `localStorage` (`penguin-money:v1`); conta opcional (Google ou GitHub) pelo Supabase da Code Fauna, tabela `progresso_money` (`supabase/esquema.sql`). Certificado com código de validação emitido só para quem concluiu as 28 missões.
- Sons sintetizados com Web Audio, desligáveis em Ajustes. Animações respeitam "reduzir movimento".

## Rodar e testar localmente

```sh
python3 -m http.server 8765
npm i --no-save playwright axe-core@4
node testes/e2e.js http://localhost:8765/          # ementa, SEO, idioma, 404
node testes/jogo.mjs http://localhost:8765/        # joga as 28 missões de ponta a ponta, com os desafios de explicação
node testes/acessibilidade.mjs http://localhost:8765/  # WCAG 2.2 AA, computador, celular e 320 px
```

## Licenças

- Código: [GNU AGPL-3.0](LICENSE).
- Conteúdo, textos e arte: [CC BY-NC-SA 4.0](LICENSE-CONTEUDO).
- Fontes (Fraunces, Atkinson Hyperlegible, IBM Plex Mono): SIL OFL, em `fontes/`.
- supabase-js 2.119.2 (só para a conta opcional): MIT, em `js/vendor/`.
- Nomes e logos da Code Fauna seguem a [política de marca](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md).

Decisões da coleção: [0009 (licenças)](https://github.com/YUCAVALCANTE/code-fauna/blob/main/decisoes/0009-licencas-da-colecao.md) e [0012 (33 jogos)](https://github.com/YUCAVALCANTE/code-fauna/blob/main/decisoes/0012-colecao-planejada-com-31-jogos.md).
