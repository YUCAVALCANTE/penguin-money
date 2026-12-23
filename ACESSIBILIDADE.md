# Acessibilidade do Penguin.money

Auditoria feita em 13/12/2026, no mesmo formato da do Silk.web. Meta: WCAG 2.2 nível AA em todas as telas do jogo, da ementa e das aulas.

## Como foi feita

O script `testes/acessibilidade.mjs` abre o site no Chromium (Playwright) e passa o [axe-core](https://github.com/dequelabs/axe-core) com as regras WCAG 2.0, 2.1 e 2.2 (A e AA) e as boas práticas. Além do axe, ele confere em cada tela:

- se a página rola para o lado (não pode);
- se algum alvo de toque fica menor que 24 × 24 px (WCAG 2.5.8), fora links dentro de texto corrido;
- se o foco do teclado aparece (contorno ou sombra de pelo menos 2 px) ao andar com Tab;
- se, com "reduzir movimento" ligado, o Penguin e o mapa do porto ficam parados.

Ele roda em três tamanhos: computador (1280 × 900), celular (iPhone 13) e uma tela de 320 px de largura (WCAG 1.4.10, refluxo).

## Telas auditadas

- Início na primeira visita e com progresso (os 14 mundos, com os futuros travados).
- Lição em tela focada: ideia, palavra nova, exemplo resolvido, conferência com erro e certa.
- Missão: previsão com grau de certeza, laboratório depois da previsão, os laboratórios de orçamento, meta, juros (também em R$), crédito, dívida, carteira e imposto por faixas, o projeto final com a explicação e a rubrica (aviso de texto curto e resposta-modelo), retorno de erro com o Penguin e acerto com o botão fixo.
- Diagnóstico "Já sei um pouco": pergunta, retorno e resultado.
- Caderno, revisão espaçada, certificado e a janela de ajustes.
- Início em inglês.
- Ementa (`/ementa/`), duas aulas (`/aulas/...`) e a página 404.

## Resultado

**0 problemas** nas três larguras (13/12/2026). Decisões que garantem isso desde o início:

- Controles dos laboratórios são faixas nativas (`input type="range"`) com rótulo, valor visível em `output` e `aria-valuetext` em austrais; funcionam com setas do teclado.
- Todo gráfico (juros, meta, dívida) tem tabela alternativa num `details`; as faixas do orçamento têm cor e também o nome do grupo (necessidade, desejo, reserva).
- "< Code Fauna" com no mínimo 32 px no topo de todas as telas; no celular fica só "<", com `aria-label`.
- Botão EN/PT com nome acessível que começa pelo texto visível.
- Valores em austrais (₳) também em texto; alertas (mês no vermelho, juros acima do preço) não dependem de cor.

## Conferido à mão

- Tudo funciona só com teclado: Tab para andar, Enter ou Espaço para escolher, setas para mover as faixas dos laboratórios.
- Mensagens de acerto, erro e mudança de tela são anunciadas numa região `aria-live`.
- O idioma da página muda junto com o texto (`lang`), e nomes em inglês dentro do texto em português têm `lang="en"`.
- As opções "Animações" e "Sons" nos ajustes funcionam mesmo sem a preferência do sistema e ficam salvas no aparelho.

## O que ainda falta

- Teste com leitor de tela de verdade (NVDA, VoiceOver no iPhone e TalkBack).
- Teste com pessoas, incluindo quem usa ampliação de tela ou só teclado.

## Como rodar

```sh
npm i --no-save playwright axe-core@4
python3 -m http.server 8000
node testes/acessibilidade.mjs http://localhost:8000/
```

O CI roda essa auditoria em todo PR, e o PR só entra com zero problemas.

## Identidade de gelo (13/12/2026)

O jogo ganhou identidade visual própria: topo e cena em noite polar com aurora, cartões como blocos de gelo e um Penguin redesenhado (gorro com pompom, degradês, olhos felizes e sobrancelhas para as reações). O que foi conferido:

- A cena de Porto Austral é decorativa (`aria-hidden`); a legenda da figura diz em texto quantos mundos foram concluídos.
- Texto claro sobre o azul polar do topo e da cena (branco e #F2B54E) passa no contraste AA; o axe roda nas três larguras com 0 problemas.
- Neve, aurora, estrelas, fumaça e o brilho dos botões param com "reduzir movimento" (do sistema ou dos Ajustes); a neve e a fumaça somem.
- Os sons novos (timbre de sino de gelo) continuam desligáveis em Ajustes e nunca carregam informação que não esteja na tela.
- 320 px sem rolagem lateral; alvos continuam com 24 px ou mais.

## Gelo na página inteira (14/12/2026)

Os mundos viraram icebergs numa trilha pelo mar, as conquistas viraram bandeiras e peixes no campo de neve, o painel ganhou instrumentos polares e as lições e missões ficam sobre uma placa de gelo, com o Penguin num bloco ao lado.

- A estrutura continua a mesma para leitores de tela: listas ordenadas de atos, mundos e missões; os desenhos (Penguin, bandeiras, peixes, mostradores) são `aria-hidden`.
- Os instrumentos mostram o valor e o rótulo em texto (XP, missões, dias seguidos); a barra de nível segue como `progressbar`.
- Texto branco e #FFD58A sobre o mar azul-escuro passam no contraste AA; o axe roda nas três larguras com 0 problemas.
- Ondas, bandeiras, peixes, chama e bússola param com "reduzir movimento". O Penguin companheiro é decorativo e não cobre o conteúdo nem o botão principal.
- Desafios de explicação: o campo de texto tem rótulo e um contador ligado por `aria-describedby`; a rubrica é um `fieldset` com `legend` e caixas de marcar nativas (alvo de 24 px). Se faltar texto ou item da rubrica, o aviso aparece numa região anunciada e o foco vai para o que falta.

## 23/12/2026: ilustração editorial

As telas passaram a ter pinturas granuladas em `img/cenas/` (uma por mundo, a cidade de Porto Austral e a pesca da revisão), pinguim-rei no lugar do pinguim de gorro e Nara e Téo como albatroz e foca. O que foi cuidado:

- as pinturas são decorativas (`alt=""` ou `aria-hidden`): o texto ao lado diz o mesmo; ícones de emoji viraram SVG escondido do leitor de tela, com o estado sempre em texto;
- texto fica no papel claro, nunca em cima da pintura; os contrastes seguem AA;
- foco à vista (WCAG 2.4.11): `scroll-padding` reserva o topo e o rodapé fixos, e `testes/acessibilidade.mjs` agora confere se algum controle em foco fica atrás deles, no computador, no celular e em 320 px;
- com "reduzir movimento", janelas, bandeira, neve e Penguin ficam parados.
