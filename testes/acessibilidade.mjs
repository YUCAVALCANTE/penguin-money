// Auditoria automática de acessibilidade do Penguin.money, no mesmo molde do Coral.py e do Silk.web:
// axe-core com as regras WCAG 2.0, 2.1 e 2.2 A/AA e as boas práticas, em todas as telas do jogo e nas páginas
// de texto, no computador, num celular emulado e numa tela de 320 px. Confere também rolagem horizontal (reflow),
// alvos menores que 24 px (links no meio do texto são exceção da WCAG 2.5.8), foco visível no teclado
// e o Penguin parado com "reduzir movimento". Não substitui teste com leitor de tela nem com pessoas.
//
// Uso, com o repositório servido localmente (python3 -m http.server 8000):
//   npm i --no-save playwright axe-core
//   node testes/acessibilidade.mjs [http://localhost:8000/]      (MODO=celular confere só um tamanho)
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const { chromium, devices } = require('playwright');
const AXE = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = (process.argv[2] || 'http://localhost:8000/').replace(/\/?$/, '/');
const RAIZ = new URL('..', import.meta.url);
const ler = c => JSON.parse(readFileSync(new URL(c, RAIZ), 'utf8'));
const MUNDOS = ler('conteudo/mundos.json').mundos;
const IDS = MUNDOS.flatMap(m => m.missoes);
const DEF = Object.fromEntries(IDS.map(id => [id, ler(`conteudo/missoes/${id}.json`)]));

// Progresso de teste: missões 1 a 5 concluídas há 3 dias (o mapa mostra todos os estados e a revisão tem perguntas vencidas)
const dia = Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
const S = {
  v: 1, ajustes: { idioma: 'pt', textoMaior: false, contraste: false, animacoes: null, metricas: false },
  missoes: {}, licoes: {}, dias: [dia - 2, dia - 1, dia], meta: { porSemana: 3 }, revisao: {}, revisoes: [], antesVisto: true, diagnostico: false,
};
IDS.slice(0, 5).forEach(id => {
  const n = DEF[id].etapas.length;
  S.licoes[id] = true;
  S.missoes[id] = { etapas: Object.fromEntries([...Array(n)].map((_, i) => [i, { pista: 0, demo: false, em: Date.now() }])), transf: { pista: 0, demo: false, em: Date.now() },
    concluida: true, concluidaEm: Date.now() - 3 * 864e5, passo: 0, previsoes: { 0: { op: 0, conf: 3, certa: false } }, erros: [] };
});
S.licoes[IDS[5]] = true;

let problemas = 0;
async function auditar(p, nome) {
  await p.waitForTimeout(350);
  await p.addScriptTag({ content: AXE });
  const v = await p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } }))
    .violations.map(x => `${x.impact} ${x.id}: ${x.nodes.slice(0, 3).map(n => n.target.join(' ')).join(', ')}`));
  const sobra = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const pequenos = await p.evaluate(() => [...document.querySelectorAll('button,a,summary,input,select,[role="slider"],[role="radio"]')]
    .filter(e => { const r = e.getBoundingClientRect(); const st = getComputedStyle(e); return r.width > 0 && st.visibility !== 'hidden' && !e.closest('.visualmente-oculto') && (r.width < 24 || r.height < 24) && !e.closest('p, li, td, dd'); })
    .map(e => (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 30)));
  // Foco à vista (WCAG 2.4.11): o que recebe foco não pode ficar atrás do topo nem do rodapé presos na tela
  // (um campo alto pode ter uma ponta coberta, desde que sobrem 24 px ou mais à vista)
  const cobertos = await p.evaluate(() => {
    const presas = [...document.querySelectorAll('body *')].filter(e => ['sticky', 'fixed'].includes(getComputedStyle(e).position) && getComputedStyle(e).pointerEvents !== 'none' && e.getBoundingClientRect().height > 0);
    const antes = document.activeElement, y = scrollY, out = [];
    document.documentElement.style.scrollBehavior = 'auto';
    antes?.blur?.(); // quem já está em foco não rolaria de novo
    for (const e of document.querySelectorAll('main a[href], main button, main input, main select, main textarea, main summary, main [tabindex="0"]')) {
      if (e.disabled || !e.getClientRects().length) continue;
      e.focus();
      if (document.activeElement !== e) continue;
      const q = e.getBoundingClientRect(), m = q.top + q.height / 2, x = q.left + q.width / 2;
      if (presas.some(b => { const k = b.getBoundingClientRect(); return !b.contains(e) && !e.contains(b) && m > k.top && m < k.bottom && x > k.left && x < k.right && Math.max(k.top - q.top, q.bottom - k.bottom) < 24; })) out.push((e.getAttribute('aria-label') || e.textContent || e.tagName).trim().slice(0, 30));
    }
    if (antes && antes !== document.body) antes.focus({ preventScroll: true }); else document.activeElement?.blur();
    scrollTo(0, y); document.documentElement.style.scrollBehavior = '';
    return out;
  });
  const erros = [...v, ...cobertos.map(x => `foco coberto por barra fixa: ${x}`), ...(sobra > 0 ? [`rolagem horizontal de ${sobra}px`] : []), ...pequenos.map(x => `alvo menor que 24px: ${x}`)];
  problemas += erros.length;
  console.log(`${erros.length ? '✗' : '✓'} ${nome}`);
  erros.forEach(e => console.log('    ' + e));
}

// Foco visível: cada elemento que o Tab alcança tem contorno ou sombra de foco
async function focoVisivel(p, nome, passos = 14) {
  const sem = [];
  for (let i = 0; i < passos; i++) {
    await p.keyboard.press('Tab');
    const r = await p.evaluate(() => {
      const e = document.activeElement;
      if (!e || e === document.body) return null;
      const st = getComputedStyle(e);
      const visivel = (st.outlineStyle !== 'none' && parseFloat(st.outlineWidth) >= 2) || (st.boxShadow && st.boxShadow !== 'none');
      return visivel ? null : (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 30);
    });
    if (r) sem.push(r);
  }
  problemas += sem.length;
  console.log(`${sem.length ? '✗' : '✓'} teclado: foco visível em ${nome}`);
  sem.forEach(x => console.log(`    sem foco visível: ${x}`));
}

const certa = ops => ops.findIndex(o => o.ok);
const b = await chromium.launch();
for (const [modo, opts] of [
  ['computador', { viewport: { width: 1280, height: 900 }, locale: 'pt-BR', bypassCSP: true }],
  ['celular', { ...devices['iPhone 13'], locale: 'pt-BR', bypassCSP: true }],
  ['320 px', { viewport: { width: 320, height: 640 }, locale: 'pt-BR', bypassCSP: true }],
].filter(([m]) => !process.env.MODO || m === process.env.MODO)) { // MODO=celular confere só um tamanho
  console.log(`\n== ${modo}`);
  const ctx = await b.newContext(opts);
  const p = await ctx.newPage();
  const vazio = modo !== '320 px';
  await p.goto(BASE); await p.waitForSelector('.painel-jornada'); await auditar(p, 'início, primeira visita');
  if (modo === 'computador') await focoVisivel(p, 'início');
  await p.evaluate(s => localStorage.setItem('penguin-money:v1', JSON.stringify(s)), S);
  await p.reload(); await p.waitForSelector('.missao-link.concluida'); await auditar(p, 'início com progresso (14 mundos)');

  // lição em tela focada, passo a passo
  const id0 = IDS[6], d0 = DEF[id0];
  await p.evaluate(([s, id]) => { const t = JSON.parse(JSON.stringify(s)); delete t.licoes[id]; t.missoes[id] = undefined; localStorage.setItem('penguin-money:v1', JSON.stringify(t)); }, [S, IDS[5]]);
  await p.goto(`${BASE}?t=${Date.now()}#/licao/${IDS[5]}`); await p.waitForSelector('.licao-ideia'); await auditar(p, 'lição: ideia');
  if (modo === 'computador') await focoVisivel(p, 'lição', 4);
  await p.click('.foco-rodape .btn.primario'); await p.waitForSelector('.licao-termo'); await auditar(p, 'lição: palavra nova');
  for (let k = 0; k < DEF[IDS[5]].licao.termos.length; k++) await p.click('.foco-rodape .btn.primario');
  await p.waitForSelector('.licao-exemplo'); await auditar(p, 'lição: exemplo resolvido');
  await p.click('.foco-rodape .btn.primario'); await p.waitForSelector('.licao-confira');
  await p.locator(`.licao-confira .opcao[data-op="${certa(DEF[IDS[5]].licao.confira.opcoes) === 0 ? 1 : 0}"]`).click(); await auditar(p, 'lição: conferência com erro');
  await p.locator(`.licao-confira .opcao[data-op="${certa(DEF[IDS[5]].licao.confira.opcoes)}"]`).click(); await auditar(p, 'lição: conferência certa');

  // missão: previsão, bancada e retorno
  await p.evaluate(s => localStorage.setItem('penguin-money:v1', JSON.stringify(s)), S);
  await p.goto(`${BASE}?t=${Date.now()}#/missao/${IDS[5]}`); await p.waitForSelector('.etapa-rotulo'); await auditar(p, 'missão: etapa com previsão');
  if (await p.locator('.previsao').count()) {
    await p.locator('.previsao .opcao').first().click(); await p.locator('.previsao .certeza-2').click(); await p.locator('.previsao .btn.primario').click();
    await auditar(p, 'missão: bancada depois da previsão');
  }
  for (const [id, nome] of [['o-mes-que-fecha', 'laboratório de orçamento'], ['meta-com-data', 'laboratório de meta'], ['juros-sobre-juros', 'laboratório de juros'], ['duas-ofertas', 'laboratório de crédito'], ['o-minimo-do-cartao', 'laboratório de dívida'], ['risco-e-retorno', 'laboratório de carteira'], ['a-primeira-declaracao', 'laboratório de imposto por faixas'], ['selic-cdi-e-titulos', 'laboratório de juros em R$']]) {
    await p.evaluate(([s, id, ids]) => { const t = JSON.parse(JSON.stringify(s)); ids.slice(0, ids.indexOf(id)).forEach(x => { t.missoes[x] = t.missoes[x] || { etapas: {}, transf: null, concluida: false, passo: 0, previsoes: {}, erros: [], pulada: true }; }); t.licoes[id] = true; t.missoes[id] = { etapas: {}, transf: null, concluida: false, passo: 0, previsoes: { 0: { op: 0, conf: 2, certa: false } }, erros: [] }; localStorage.setItem('penguin-money:v1', JSON.stringify(t)); }, [S, id, IDS]);
    await p.goto(`${BASE}?t=${Date.now()}#/missao/${id}`); await p.reload(); await p.waitForSelector('.etapa-rotulo'); await auditar(p, `missão: ${nome}`);
  }
  // projeto final: explicação com rubrica (texto curto, depois entregue com a resposta-modelo)
  {
    const id = 'o-plano-de-12-meses', i = DEF[id].etapas.findIndex(e => e.resposta?.tipo === 'explicar');
    await p.evaluate(([s, id, ids, i]) => { const t = JSON.parse(JSON.stringify(s)); ids.slice(0, ids.indexOf(id)).forEach(x => { t.missoes[x] = t.missoes[x] || { etapas: {}, transf: null, concluida: false, passo: 0, previsoes: {}, erros: [], pulada: true }; }); t.licoes[id] = true; t.missoes[id] = { etapas: {}, transf: null, concluida: false, passo: i, previsoes: {}, erros: [] }; localStorage.setItem('penguin-money:v1', JSON.stringify(t)); }, [S, id, IDS, i]);
    await p.goto(`${BASE}?t=${Date.now()}#/missao/${id}`); await p.reload(); await p.waitForSelector('.explicar-campo'); await auditar(p, 'projeto final: explicação com rubrica');
    await p.fill('.explicar-campo', 'Curto.'); await p.click('.explicar-entregar'); await auditar(p, 'projeto final: aviso de texto curto');
    await p.fill('.explicar-campo', 'Meu plano separa ₳ 250 por mês para a reserva, corta lanches e lazer, e testa três cenários. '.repeat(5));
    for (const c of await p.locator('.criterios input').all()) await c.check();
    await p.click('.explicar-entregar'); await p.waitForSelector('.modelo-resposta'); await auditar(p, 'projeto final: resposta-modelo');
  }
  // retorno de erro e acerto numa etapa de escolha
  const comEscolha = IDS.slice(0, 5).find(id => DEF[id].etapas.some(e => e.resposta?.tipo === 'escolha' && !e.bancada && !e.previsao));
  if (comEscolha) {
    const i = DEF[comEscolha].etapas.findIndex(e => e.resposta?.tipo === 'escolha' && !e.bancada && !e.previsao);
    await p.evaluate(([s, id, i]) => { const t = JSON.parse(JSON.stringify(s)); t.missoes[id].passo = i; t.missoes[id].concluida = false; localStorage.setItem('penguin-money:v1', JSON.stringify(t)); }, [S, comEscolha, i]);
    await p.goto(`${BASE}?t=${Date.now()}#/missao/${comEscolha}`); await p.reload(); await p.waitForSelector('.resposta .opcao');
    const ops = DEF[comEscolha].etapas[i].resposta.opcoes;
    await p.locator(`.resposta .opcao[data-op="${certa(ops) === 0 ? 1 : 0}"]`).click(); await auditar(p, 'missão: retorno de erro com o Penguin');
    await p.locator(`.resposta .opcao[data-op="${certa(ops)}"]`).click(); await auditar(p, 'missão: acerto, regra do caderno e botão fixo');
  }

  // diagnóstico
  await p.evaluate(() => localStorage.removeItem('penguin-money:v1'));
  await p.goto(`${BASE}?t=${Date.now()}#/diagnostico`); await p.waitForSelector('.pergunta-diag'); await auditar(p, 'diagnóstico: pergunta');
  for (let k = 0; k < IDS.length; k++) {
    await p.locator('.foco .opcao').first().click(); await p.locator('.foco-rodape .btn').click();
    if (k === 0) await auditar(p, 'diagnóstico: retorno');
    await p.locator('.foco-rodape .btn').click();
  }
  await p.waitForSelector('.resultado-diag'); await auditar(p, 'diagnóstico: resultado');

  // diário, revisão, certificado, ajustes
  await p.evaluate(s => localStorage.setItem('penguin-money:v1', JSON.stringify(s)), S);
  await p.goto(`${BASE}?t=${Date.now()}#/diario`); await p.reload(); await p.waitForSelector('.calibracao'); await auditar(p, 'caderno');
  await p.goto(`${BASE}?t=${Date.now()}#/revisao`); await p.reload(); await p.waitForSelector('.rev-item, .revisao'); await auditar(p, 'revisão espaçada');
  await p.goto(`${BASE}?t=${Date.now()}#/certificado`); await p.reload(); await p.waitForSelector('.certificado, h1'); await auditar(p, 'certificado');
  if (!(await p.locator('body.em-foco').count())) {
    await p.goto(BASE); await p.waitForSelector('.painel-jornada');
    await p.locator('.topo .botao-icone').first().click(); await p.waitForSelector('dialog[open]'); await auditar(p, 'ajustes');
    await p.keyboard.press('Escape');
  }
  if (vazio) {
    await p.goto(`${BASE}?lang=en`); await p.waitForSelector('.painel-jornada'); await auditar(p, 'início em inglês');
  }

  // páginas de texto
  // A 404 usa caminhos absolutos (/penguin-money/...). Se o servidor local serve a raiz do repositório, redireciona para BASE.
  if (!new URL(BASE).pathname.startsWith('/penguin-money/')) {
    await p.route(u => u.pathname.startsWith('/penguin-money/'), rt => rt.continue({ url: BASE + new URL(rt.request().url()).pathname.slice('/penguin-money/'.length) }));
  }
  for (const pg of ['ementa/', 'aulas/como-fazer-um-orcamento-pessoal/', 'aulas/custo-efetivo-total-cet-como-comparar-credito/', '404.html']) { await p.goto(BASE + pg); await p.waitForTimeout(500); await auditar(p, pg); }
  await ctx.close();
}

// Movimento reduzido: o Penguin e o mapa ficam parados
const rm = await (await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR', reducedMotion: 'reduce' })).newPage();
await rm.goto(BASE); await rm.waitForSelector('.cena-reserva .m-corpo');
const anima = await rm.evaluate(() => [...document.querySelectorAll('.m-corpo, .m-olho, .onda, .gaivota, .aqui, .missao-link.atual .no-icone')].filter(e => getComputedStyle(e).animationName !== 'none').length);
problemas += anima ? 1 : 0;
console.log(`\n${anima ? '✗' : '✓'} reduzir movimento: animações paradas (${anima} animando)`);

await b.close();
console.log(`\n${problemas} problema(s).`);
process.exit(problemas ? 1 : 0);
