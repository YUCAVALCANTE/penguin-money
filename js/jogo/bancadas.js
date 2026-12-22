// Penguin.money: os laboratórios interativos das missões. Cada um devolve { el, pronta() }:
// - pronta(): a meta do laboratório foi cumprida (os que só servem para observar já nascem prontos);
// - ctx.aoMeta() é chamado quando a meta é cumprida pela primeira vez.
// Tudo funciona com teclado e leitor de tela (controles nativos: rádio, faixa e botão); cada gráfico tem
// uma alternativa em texto. Os valores são fictícios, em austrais (₳), a moeda de Porto Austral.
import { t, tx, L, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico, tabelaDados } from './ui.js';
import * as M from './logica.js';

const COR = { glacial: '#2F6690', marinho: '#14324A', ambar: '#E8A33D', ambarTx: '#8C5A0B', gelo: '#EEF5F8', mar: '#2E7D5B', alerta: '#B3412E', linha: 'rgba(20,50,74,.22)', nevoa: '#9FC2D9' };
// Símbolo da moeda do laboratório atual: ₳ em Porto Austral; R$ nos laboratórios do mundo Brasil
let SIMB = '₳';
const $ = (x, casas) => M.moeda(x, getLang(), casas, SIMB);
const pc = (x, c = 0) => M.pct(x, getLang(), c);
const f = (x, c = 1) => M.fmt(x, c, getLang());
let serial = 0;

// Nome e formato de cada número que as metas leem
const NOME = {
  saldo: () => L('Sobra no fim do mês', 'Left at month end'), gastos: () => L('Total gasto', 'Total spent'),
  reserva: () => L('Para a reserva', 'To savings'), desejos: () => L('Desejos', 'Wants'), necessidades: () => L('Necessidades', 'Needs'),
  'pct-desejos': () => L('Desejos (% da renda)', 'Wants (% of income)'), 'pct-reserva': () => L('Reserva (% da renda)', 'Savings (% of income)'),
  'pct-necessidades': () => L('Necessidades (% da renda)', 'Needs (% of income)'),
  meses: () => L('Meses até a meta', 'Months to the goal'), maxDivida: () => L('Dívida no caminho', 'Debt along the way'),
  cobertos: () => L('Imprevistos cobertos pela reserva', 'Surprises covered by savings'),
  final: () => L('Saldo final', 'Final balance'), juros: () => L('Juros ganhos', 'Interest earned'), vezes: () => L('Vezes o valor inicial', 'Times the starting amount'),
  reveladas: () => L('Ofertas calculadas', 'Offers worked out'), totalJuros: () => L('Juros pagos', 'Interest paid'),
  soma: () => L('Carteira somando', 'Portfolio adds up to'), pior: () => L('Pior cenário', 'Worst scenario'), melhor: () => L('Melhor cenário', 'Best scenario'),
  media: () => L('Média dos cenários', 'Average of scenarios'), amplitude: () => L('Distância entre o pior e o melhor', 'Gap between worst and best'),
  imposto: () => L('Imposto do ano', "The year's tax"), efetiva: () => L('Alíquota efetiva', 'Effective rate'), marginal: () => L('Alíquota marginal', 'Marginal rate'),
  renda: () => L('Renda tributável', 'Taxable income'),
};
const FORMATO = { soma: 'pp', pior: 'pct', melhor: 'pct', media: 'pct', amplitude: 'pct', efetiva: 'pct', marginal: 'pct', 'pct-desejos': 'pct', 'pct-reserva': 'pct', 'pct-necessidades': 'pct', meses: 'n', cobertos: 'n', vezes: 'x', reveladas: 'n' };
const nomeStat = k => (NOME[k] || (() => k))();
function valorStat(k, v) {
  const fm = FORMATO[k];
  if (fm === 'pct') return pc(v, Math.abs(v * 100 - Math.round(v * 100)) > 1e-9 ? 1 : 0);
  if (fm === 'pp') return `${f(v, 0)}%`;
  if (fm === 'n') return Number.isFinite(v) ? f(v, 0) : '∞';
  if (fm === 'x') return `${f(v, 1)}×`;
  return $(v);
}
function condTexto(c) {
  const op = c.op === '>=' ? '≥' : c.op === '<=' ? '≤' : c.op === '=' ? '=' : '≈';
  return tx(c.texto) || `${nomeStat(c.stat)} ${op} ${valorStat(c.stat, c.valor)}`;
}
function blocoMeta(conds, stats) {
  return h('ul', { class: 'metas' }, conds.map(c => {
    const ok = M.cumpre(stats, c);
    return h('li', { class: ok ? 'ok' : '' }, h('span', { 'aria-hidden': 'true' }, ok ? '✓ ' : '○ '), condTexto(c),
      h('span', { class: 'visualmente-oculto' }, ok ? L(' (cumprida)', ' (met)') : L(' (ainda não)', ' (not yet)')));
  }));
}
function painelStats(lista) {
  return h('dl', { class: 'stats' }, lista.map(([k, v, cls]) => h('div', { class: cls || null }, h('dt', {}, k), h('dd', {}, v))));
}
// Selo exigido pelo GDD: simulação educativa, sem aconselhamento nem empresa real
const seloSim = () => h('p', { class: 'selo-sim' }, h('span', { 'aria-hidden': 'true' }, '◇ '),
  SIMB === '₳' ? L('Simulação educativa: valores fictícios em austrais (₳), sem empresa real e sem recomendação pessoal.', 'Educational simulation: made-up amounts in australs (₳), no real company and no personal advice.')
    : L('Simulação educativa com regras do Brasil conferidas em dezembro de 2026 e taxas hipotéticas, em reais (R$). Não é recomendação pessoal.', 'Educational simulation with Brazilian rules checked in December 2026 and hypothetical rates, in reais (R$). Not personal advice.'));

// Controle deslizante nativo, com rótulo e valor ao lado (teclado: setas, Page Up/Down, Home/End)
function faixa({ rotulo, min, max, passo, valor, formato = $, aoMudar, classe = '', chave = '' }) {
  const id = `fx${++serial}`;
  const saida = h('output', { for: id, class: 'faixa-valor' }, formato(valor));
  const inp = h('input', { type: 'range', id, min: String(min), max: String(max), step: String(passo), value: String(valor), 'data-chave': chave || null });
  const atualizar = () => { const v = Number(inp.value); saida.textContent = formato(v); inp.setAttribute('aria-valuetext', formato(v)); aoMudar(v); };
  inp.setAttribute('aria-valuetext', formato(valor));
  inp.addEventListener('input', atualizar);
  return { el: h('div', { class: `faixa ${classe}` }, h('label', { for: id }, rico(rotulo, 'span')), h('div', { class: 'faixa-linha' }, inp, saida)), inp };
}

// ---------- gráficos ----------
const escala = (d0, d1, r0, r1) => x => r0 + (x - d0) * (r1 - r0) / ((d1 - d0) || 1);
function marcas(min, max, alvo = 5) {
  const passo0 = (max - min) / alvo, p10 = 10 ** Math.floor(Math.log10(passo0 || 1));
  const passo = [1, 2, 2.5, 5, 10].map(k => k * p10).find(k => k >= passo0) || p10 * 10;
  const out = [];
  for (let v = Math.ceil(min / passo) * passo; v <= max + 1e-9; v += passo) out.push(Math.round(v * 1e6) / 1e6);
  return out;
}
function curto(v) {
  const a = Math.abs(v);
  if (a >= 1e6) return `${f(v / 1e6, 1)}${L(' mi', 'M')}`;
  if (a >= 1e4) return `${f(v / 1e3, 0)}${L(' mil', 'k')}`;
  return f(v, 0);
}
// Moldura de gráfico de linhas/colunas: eixo x de 0..xmax (períodos), eixo y de 0..ymax (₳)
function moldura({ xmax, ymin = 0, ymax, rotX, rotY, W = 600, H = 300, cat = false }) {
  const E = 62, D = 16, T = 14, B = 46;
  const X = escala(0, xmax, E + (cat ? 10 : 0), W - D - (cat ? 10 : 0)), Y = escala(ymin, ymax, H - B, T);
  const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'grafico', role: 'img' });
  const fundo = s('g', { 'aria-hidden': 'true' });
  for (const v of marcas(ymin, ymax)) {
    fundo.append(s('line', { x1: E, x2: W - D, y1: Y(v), y2: Y(v), stroke: COR.linha, 'stroke-width': v === 0 ? 1.4 : 1 }),
      s('text', { x: E - 8, y: Y(v) + 4, 'text-anchor': 'end', class: 'g-num' }, curto(v)));
  }
  for (const v of marcas(0, xmax, 6).filter(v => Number.isInteger(v))) {
    fundo.append(s('text', { x: X(v), y: H - B + 18, 'text-anchor': 'middle', class: 'g-num' }, String(v)));
  }
  if (rotX) fundo.append(s('text', { x: (E + W - D) / 2, y: H - 8, 'text-anchor': 'middle', class: 'g-rot' }, tx(rotX)));
  if (rotY) fundo.append(s('text', { x: 14, y: (T + H - B) / 2, 'text-anchor': 'middle', class: 'g-rot', transform: `rotate(-90 14 ${(T + H - B) / 2})` }, tx(rotY)));
  svg.append(fundo);
  return { svg, X, Y, W, H, E, D, T, B };
}
const caminho = (vals, X, Y) => vals.map((v, k) => `${k ? 'L' : 'M'}${X(k).toFixed(1)} ${Y(v).toFixed(1)}`).join('');
// Tabela que acompanha o gráfico (alternativa textual)
function tabelaAlternativa(legenda, colunas, linhas) {
  return h('details', { class: 'alt-tabela' }, h('summary', {}, L('Ver os números em tabela', 'See the numbers as a table')),
    tabelaDados({ legenda, colunas, linhas }));
}

// =====================================================================
// 1. Tabela (só leitura)
// =====================================================================
function tabela(def) {
  return { el: h('div', { class: 'bancada-tabela' }, tabelaDados(def)), pronta: () => true };
}

// =====================================================================
// 2. Classificar: cada item recebe uma categoria (botões de opção nativos)
// =====================================================================
function classificar(def, ctx) {
  const id = `cl${++serial}`;
  let feita = false;
  const linhas = def.itens.map((it, i) => {
    const nome = `${id}-${i}`;
    const fb = h('p', { class: 'cl-fb', 'aria-live': 'polite' });
    const fs = h('fieldset', { class: 'cl-item' },
      h('legend', {}, rico(it.texto, 'span'), it.valor != null ? h('span', { class: 'cl-valor' }, $(it.valor)) : null),
      h('div', { class: 'cl-opcoes' }, def.categorias.map(c => h('label', { class: 'cl-op' },
        h('input', { type: 'radio', name: nome, value: c.id }), h('span', {}, tx(c.texto))))),
      fb);
    return { it, fs, fb, nome };
  });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: () => {
    let certas = 0, vazias = 0;
    linhas.forEach(({ it, fs, fb, nome }) => {
      const v = fs.querySelector(`input[name="${nome}"]:checked`)?.value;
      fs.classList.remove('certo', 'errado');
      fb.textContent = '';
      if (!v) { vazias++; return; }
      if (v === it.certa) { certas++; fs.classList.add('certo'); }
      else { fs.classList.add('errado'); fb.textContent = tx(it.fb) || L('Releia o que cada categoria quer dizer no caderno.', 'Reread what each category means in the notebook.'); }
    });
    const total = linhas.length;
    if (certas === total) {
      const somaCat = def.somar ? def.categorias.map(c => `${tx(c.texto)}: ${$(M.soma(def.itens.filter(it => it.certa === c.id).map(it => it.valor || 0)))}`).join(' · ') : '';
      limpar(ret).append(h('p', { class: 'ok' }, L(`Todas as ${total} certas.`, `All ${total} correct.`), somaCat ? h('br') : null, somaCat || null));
      if (!feita) { feita = true; ctx.aoMeta(); }
    } else {
      const msg = vazias ? L(`${certas} de ${total} certas; faltam ${vazias} sem resposta.`, `${certas} of ${total} correct; ${vazias} still unanswered.`)
        : L(`${certas} de ${total} certas. As marcadas em vermelho têm uma explicação embaixo.`, `${certas} of ${total} correct. The ones marked in red have an explanation underneath.`);
      limpar(ret).append(h('p', { class: 'cl-aviso' }, msg));
      ctx.aoErro?.(`classificar:${certas}/${total}`);
    }
  } }, t('conferir'));
  return { el: h('div', { class: 'bancada-classificar' }, def.legenda ? rico(def.legenda, 'p', { class: 'small' }) : null, ...linhas.map(l => l.fs), h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 3. Orçamento do mês: uma faixa por categoria, barra da renda dividida e a sobra
// =====================================================================
function orcamento(def, ctx) {
  const cats = def.categorias.map(c => ({ ...c }));
  const conds = def.meta?.condicoes || [];
  let feita = !conds.length;
  const barra = h('div', { class: 'orc-barra', 'aria-hidden': 'true' });
  const painel = h('div', { class: 'orc-painel', 'aria-live': 'polite' });
  const metas = h('div', { class: 'dist-metas' });
  const controles = cats.map(c => {
    if (c.fixa) return h('div', { class: `faixa fixa tipo-${c.tipo}` }, h('span', { class: 'faixa-fixa-rot' }, rico(c.texto, 'span'), h('span', { class: 'small' }, L(' (fixa)', ' (fixed)'))), h('span', { class: 'faixa-valor' }, $(c.valor)));
    return faixa({ rotulo: c.texto, min: c.min ?? 0, max: c.max ?? def.renda, passo: c.passo || 10, valor: c.valor, classe: `tipo-${c.tipo}`, chave: c.id,
      aoMudar: v => { c.valor = v; desenhar(true); } }).el;
  });
  const NOMES_TIPO = { necessidade: () => L('Necessidades', 'Needs'), desejo: () => L('Desejos', 'Wants'), reserva: () => L('Reserva', 'Savings') };
  let ultimoAviso = 0;
  function desenhar(falar) {
    const st = M.orcamento(def.renda, cats);
    limpar(barra);
    for (const tipo of ['necessidade', 'desejo', 'reserva']) {
      const v = st[{ necessidade: 'necessidades', desejo: 'desejos', reserva: 'reserva' }[tipo]];
      if (v > 0) { const seg = h('span', { class: `orc-seg seg-${tipo}` }, h('b', {}, NOMES_TIPO[tipo]())); seg.style.flexGrow = String(v); barra.append(seg); }
    }
    if (st.saldo > 0) { const seg = h('span', { class: 'orc-seg seg-sobra' }, h('b', {}, L('Sobra', 'Left'))); seg.style.flexGrow = String(st.saldo); barra.append(seg); }
    barra.classList.toggle('estourou', st.saldo < 0);
    limpar(painel).append(painelStats([
      [L('Renda do mês', 'Monthly income'), $(def.renda)],
      [L('Necessidades', 'Needs'), `${$(st.necessidades)} · ${pc(st['pct-necessidades'])}`],
      [L('Desejos', 'Wants'), `${$(st.desejos)} · ${pc(st['pct-desejos'])}`],
      [L('Reserva', 'Savings'), `${$(st.reserva)} · ${pc(st['pct-reserva'])}`],
      [st.saldo < 0 ? L('Faltou no mês', 'Short this month') : L('Sobra no fim do mês', 'Left at month end'), $(st.saldo), st.saldo < 0 ? 'destaque alerta' : 'destaque'],
    ]), st.saldo < 0 ? h('p', { class: 'orc-alerta' }, L('O mês não fecha: os gastos passaram da renda. A diferença viraria dívida.', 'The month doesn\'t close: spending went over income. The difference would become debt.')) : null);
    if (conds.length) limpar(metas).append(h('p', { class: 'metas-tit' }, L('Meta do laboratório', 'Lab goal')), blocoMeta(conds, st));
    if (falar && Date.now() - ultimoAviso > 700) { ultimoAviso = Date.now(); anunciar(`${st.saldo < 0 ? L('Faltam', 'Short by') : L('Sobra', 'Left')} ${$(Math.abs(st.saldo))}.`); }
    if (!feita && conds.length && M.cumpreTodas(st, conds)) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
  }
  desenhar(false);
  return {
    el: h('div', { class: 'bancada-orcamento' }, seloSim(), h('div', { class: 'orc-controles' }, controles), barra, painel, metas),
    pronta: () => feita,
  };
}

// =====================================================================
// 4. Meta no tempo: guardar por mês, reserva de emergência e imprevistos
// =====================================================================
function meta(def, ctx) {
  const conds = def.meta?.condicoes || [];
  let feita = !conds.length;
  const modo = def.modo || 'prazo'; // prazo: uma faixa "guardar por mês"; reserva: uma faixa "quanto vai para a reserva"
  let porMes = def.porMes?.valor ?? 100, paraReserva = def.paraReserva?.valor ?? 0;
  const grafico = h('div', { class: 'grafico-moldura' });
  const painel = h('div', { class: 'dist-painel', 'aria-live': 'polite' });
  const metas = h('div', { class: 'dist-metas' });
  const alt = h('div');
  const controles = [];
  if (modo === 'prazo') controles.push(faixa({ rotulo: def.porMes.rotulo || P_('Guardar por mês', 'Save each month'), min: def.porMes.min, max: def.porMes.max, passo: def.porMes.passo || 10, valor: porMes, chave: 'porMes', aoMudar: v => { porMes = v; desenhar(true); } }).el);
  else controles.push(faixa({ rotulo: def.paraReserva.rotulo || P_('Por mês para a reserva de emergência', 'Each month to the emergency fund'), min: 0, max: def.capacidade, passo: def.paraReserva.passo || 10, valor: paraReserva, chave: 'paraReserva', aoMudar: v => { paraReserva = v; desenhar(true); } }).el);
  let ultimo = 0;
  function simular() {
    if (modo === 'prazo') return M.simularMeta({ alvo: def.alvo, capacidade: porMes, inicial: def.inicial || 0, imprevistos: def.imprevistos || [], limite: def.limite || 36 });
    return M.simularMeta({ alvo: def.alvo, capacidade: def.capacidade, paraReserva, reservaAlvo: def.reservaAlvo ?? Infinity, inicial: def.inicial || 0, imprevistos: def.imprevistos || [], limite: def.limite || 36 });
  }
  function desenhar(falar) {
    const r = simular();
    const st = { meses: r.meses, maxDivida: r.maxDivida, cobertos: r.cobertos, reserva: r.reservaFinal, porMes, paraReserva };
    const n = Math.max(r.linha.length, 1);
    const ymax = Math.max(def.alvo * 1.15, ...r.linha.map(x => x.meta + x.reserva));
    const ymin = -Math.max(0, ...r.linha.map(x => x.divida));
    const g = moldura({ xmax: n + 1, ymin: ymin < 0 ? ymin * 1.2 : 0, ymax, rotX: P_('mês', 'month'), rotY: P_('guardado (₳)', 'saved (₳)'), cat: true });
    const larg = Math.max(3, Math.min(22, (g.W - g.E - g.D) / (n + 2) - 3));
    const camada = s('g', { 'aria-hidden': 'true' });
    r.linha.forEach(x => {
      const cx = g.X(x.mes);
      if (x.reserva > 0) camada.append(s('rect', { x: cx - larg / 2, width: larg, y: g.Y(x.reserva), height: g.Y(0) - g.Y(x.reserva), fill: COR.nevoa }));
      if (x.meta > 0) camada.append(s('rect', { x: cx - larg / 2, width: larg, y: g.Y(x.reserva + x.meta), height: g.Y(x.reserva) - g.Y(x.reserva + x.meta), fill: COR.glacial }));
      if (x.divida > 0) camada.append(s('rect', { x: cx - larg / 2, width: larg, y: g.Y(0), height: g.Y(-x.divida) - g.Y(0), fill: COR.alerta }));
      if (x.imprevisto) camada.append(s('path', { d: `M${cx} ${g.T + 2}l-7 -0l7 12l7 -12z`, fill: COR.ambar, stroke: COR.marinho, 'stroke-width': 1 }), s('text', { x: cx, y: g.T + 26, 'text-anchor': 'middle', class: 'g-rot' }, '!'));
    });
    camada.append(s('line', { x1: g.E, x2: g.W - g.D, y1: g.Y(def.alvo), y2: g.Y(def.alvo), stroke: COR.ambarTx, 'stroke-width': 2, 'stroke-dasharray': '7 5' }),
      s('text', { x: g.W - g.D - 4, y: g.Y(def.alvo) - 6, 'text-anchor': 'end', class: 'g-rot g-meta' }, `${P_('meta', 'goal')} ${$(def.alvo)}`));
    g.svg.append(camada);
    const descr = Number.isFinite(r.meses)
      ? L(`Meta de ${$(def.alvo)} alcançada no mês ${r.meses}.`, `Goal of ${$(def.alvo)} reached in month ${r.meses}.`)
      : L(`Meta de ${$(def.alvo)} não alcançada em ${n} meses.`, `Goal of ${$(def.alvo)} not reached in ${n} months.`);
    const extra = (def.imprevistos || []).length ? L(` Imprevistos: ${r.imprevistos}; cobertos pela reserva: ${r.cobertos}.${r.maxDivida > 0 ? ` Dívida no caminho: ${$(r.maxDivida)}.` : ''}`, ` Surprises: ${r.imprevistos}; covered by savings: ${r.cobertos}.${r.maxDivida > 0 ? ` Debt along the way: ${$(r.maxDivida)}.` : ''}`) : '';
    g.svg.setAttribute('aria-label', descr + extra);
    limpar(grafico).append(g.svg);
    const lista = [];
    if (modo === 'prazo') lista.push([P_('Guardando por mês', 'Saving each month'), $(porMes)]);
    else lista.push([P_('Reserva / meta por mês', 'Savings / goal each month'), `${$(paraReserva)} / ${$(def.capacidade - paraReserva)}`]);
    lista.push([nomeStat('meses'), Number.isFinite(r.meses) ? String(r.meses) : L('não chega', 'never'), 'destaque']);
    if ((def.imprevistos || []).length) lista.push([nomeStat('cobertos'), `${r.cobertos}/${r.imprevistos}`], [nomeStat('maxDivida'), $(r.maxDivida), r.maxDivida > 0 ? 'alerta' : '']);
    limpar(painel).append(painelStats(lista),
      h('ul', { class: 'legenda-grupos', 'aria-hidden': 'true' }, h('li', { class: 'lg lg-meta' }, P_('guardado para a meta', 'saved for the goal')),
        modo === 'reserva' ? h('li', { class: 'lg lg-reserva' }, P_('reserva de emergência', 'emergency fund')) : null,
        (def.imprevistos || []).length ? h('li', { class: 'lg lg-divida' }, P_('dívida', 'debt')) : null));
    limpar(alt).append(tabelaAlternativa(P_('Mês a mês', 'Month by month'),
      [P_('mês', 'month'), P_('meta (₳)', 'goal (₳)'), P_('reserva (₳)', 'savings (₳)'), P_('dívida (₳)', 'debt (₳)'), P_('imprevisto (₳)', 'surprise (₳)')],
      r.linha.map(x => [x.mes, $(x.meta), $(x.reserva), $(x.divida), x.imprevisto ? $(x.imprevisto) : '—'])));
    if (conds.length) limpar(metas).append(h('p', { class: 'metas-tit' }, L('Meta do laboratório', 'Lab goal')), blocoMeta(conds, st));
    if (falar && Date.now() - ultimo > 700) { ultimo = Date.now(); anunciar(descr + extra); }
    if (!feita && conds.length && M.cumpreTodas(st, conds)) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
  }
  desenhar(false);
  return {
    el: h('div', { class: 'bancada-meta' }, seloSim(),
      (def.imprevistos || []).length ? h('ul', { class: 'imprevistos' }, def.imprevistos.map(x => h('li', {}, h('span', { 'aria-hidden': 'true' }, '! '), L(`Mês ${x.mes}: `, `Month ${x.mes}: `), tx(x.texto), ` (${$(x.valor)})`))) : null,
      h('div', { class: 'orc-controles' }, controles), grafico, painel, alt, metas),
    pronta: () => feita,
  };
}
const P_ = (pt, en) => ({ pt, en });

// =====================================================================
// 5. Juros: simples × compostos, com faixas de taxa, tempo, depósito e aporte; várias séries
// =====================================================================
function juros(def, ctx) {
  const conds = def.meta?.condicoes || [];
  let feita = !conds.length;
  const v = { taxa: def.taxa, periodos: def.periodos, principal: def.principal ?? 0, aporte: def.aporte ?? 0 };
  const series = def.series || [{ nome: P_('Juros compostos', 'Compound interest'), tipo: 'composto' }, { nome: P_('Juros simples', 'Simple interest'), tipo: 'simples' }];
  const unidade = def.unidade === 'mes' ? P_('mês', 'month') : P_('ano', 'year');
  const ctrl = def.controles || ['taxa', 'periodos'];
  const lim = def.limites || {};
  const controles = [];
  const rotTaxa = def.unidade === 'mes' ? P_('Juros ao mês', 'Interest per month') : P_('Juros ao ano', 'Interest per year');
  if (ctrl.includes('taxa')) controles.push(faixa({ rotulo: rotTaxa, min: lim.taxa?.[0] ?? 0.01, max: lim.taxa?.[1] ?? 0.15, passo: 0.005, valor: v.taxa, chave: 'taxa', formato: x => pc(x, 1), aoMudar: x => { v.taxa = x; desenhar(true); } }).el);
  if (ctrl.includes('periodos')) controles.push(faixa({ rotulo: def.unidade === 'mes' ? P_('Meses', 'Months') : P_('Anos', 'Years'), min: lim.periodos?.[0] ?? 1, max: lim.periodos?.[1] ?? 40, passo: 1, valor: v.periodos, chave: 'periodos', formato: x => f(x, 0), aoMudar: x => { v.periodos = x; desenhar(true); } }).el);
  if (ctrl.includes('principal')) controles.push(faixa({ rotulo: P_('Valor inicial', 'Starting amount'), min: lim.principal?.[0] ?? 100, max: lim.principal?.[1] ?? 10000, passo: lim.principal?.[2] ?? 100, valor: v.principal, chave: 'principal', aoMudar: x => { v.principal = x; desenhar(true); } }).el);
  if (ctrl.includes('aporte')) controles.push(faixa({ rotulo: def.unidade === 'mes' ? P_('Depósito por mês', 'Deposit per month') : P_('Depósito por ano', 'Deposit per year'), min: lim.aporte?.[0] ?? 0, max: lim.aporte?.[1] ?? 2000, passo: lim.aporte?.[2] ?? 50, valor: v.aporte, chave: 'aporte', aoMudar: x => { v.aporte = x; desenhar(true); } }).el);
  const grafico = h('div', { class: 'grafico-moldura' });
  const painel = h('div', { class: 'dist-painel', 'aria-live': 'polite' });
  const metas = h('div', { class: 'dist-metas' });
  const alt = h('div');
  const cores = [COR.glacial, COR.ambarTx, COR.mar];
  const tracos = [null, '8 6', '2 5'];
  let ultimo = 0;
  function calcular() {
    return series.map(sr => M.serie({ principal: sr.principal ?? v.principal, taxa: sr.taxa ?? v.taxa, periodos: v.periodos, aporte: sr.aporte ?? v.aporte, inicio: sr.inicio ?? 0, fim: sr.fim ?? Infinity, tipo: sr.tipo || 'composto' }));
  }
  function desenhar(falar) {
    const rs = calcular();
    const r0 = rs[0];
    const st = { final: r0.final, juros: r0.juros, vezes: r0.depositado ? r0.final / r0.depositado : 0, depositado: r0.depositado, taxa: v.taxa, periodos: v.periodos };
    rs.forEach((r, k) => { st[`final:${k}`] = r.final; st[`juros:${k}`] = r.juros; });
    if (rs[1]) st.diferenca = rs[0].final - rs[1].final;
    const ymax = Math.max(...rs.flatMap(r => r.valores)) * 1.08 || 1;
    const g = moldura({ xmax: v.periodos, ymax, rotX: unidade, rotY: P_('saldo (₳)', 'balance (₳)') });
    const camada = s('g', { 'aria-hidden': 'true' });
    rs.forEach((r, k) => {
      camada.append(s('path', { d: caminho(r.valores, g.X, g.Y), fill: 'none', stroke: cores[k % 3], 'stroke-width': k ? 2.6 : 3.4, 'stroke-dasharray': tracos[k % 3], 'stroke-linejoin': 'round' }));
      const ult = r.valores.length - 1;
      camada.append(s('circle', { cx: g.X(ult), cy: g.Y(r.valores[ult]), r: 4.5, fill: cores[k % 3] }));
    });
    if (def.mostrarDepositado) {
      const dep = rs[0].valores.map((_, k) => (series[0].principal ?? v.principal) + (series[0].aporte ?? v.aporte) * Math.max(0, Math.min(k, series[0].fim ?? Infinity) - (series[0].inicio ?? 0)));
      camada.append(s('path', { d: caminho(dep, g.X, g.Y), fill: 'none', stroke: COR.marinho, 'stroke-width': 1.6, 'stroke-dasharray': '3 4', opacity: 0.7 }));
    }
    g.svg.append(camada);
    const tempo = def.unidade === 'mes' ? L(v.periodos === 1 ? '1 mês' : `${v.periodos} meses`, v.periodos === 1 ? '1 month' : `${v.periodos} months`) : L(v.periodos === 1 ? '1 ano' : `${v.periodos} anos`, v.periodos === 1 ? '1 year' : `${v.periodos} years`);
    const descr = rs.map((r, k) => L(`${tx(series[k].nome)}: ${$(r.final)} em ${tempo}`, `${tx(series[k].nome)}: ${$(r.final)} after ${tempo}`)).join('. ') + '.';
    g.svg.setAttribute('aria-label', descr);
    limpar(grafico).append(g.svg);
    const lista = rs.map((r, k) => [tx(series[k].nome), $(r.final), k === 0 ? 'destaque' : '']);
    lista.push([L(`Depositado (${tx(series[0].nome)})`, `Deposited (${tx(series[0].nome)})`), $(r0.depositado)], [L(`Juros (${tx(series[0].nome)})`, `Interest (${tx(series[0].nome)})`), $(r0.juros)]);
    limpar(painel).append(painelStats(lista),
      h('ul', { class: 'legenda-grupos', 'aria-hidden': 'true' }, series.map((sr, k) => h('li', { class: `lg lg-s${k % 3}` }, tx(sr.nome))),
        def.mostrarDepositado ? h('li', { class: 'lg lg-dep' }, P_('só o que foi depositado', 'only what was deposited')) : null));
    const passoT = Math.max(1, Math.ceil(v.periodos / 12));
    const idx = [...Array(v.periodos + 1).keys()].filter(k => k % passoT === 0 || k === v.periodos);
    limpar(alt).append(tabelaAlternativa(P_('Saldo por período', 'Balance by period'), [unidade, ...series.map(sr => sr.nome)], idx.map(k => [k, ...rs.map(r => $(r.valores[k]))])));
    if (conds.length) limpar(metas).append(h('p', { class: 'metas-tit' }, L('Meta do laboratório', 'Lab goal')), blocoMeta(conds, st));
    if (falar && Date.now() - ultimo > 700) { ultimo = Date.now(); anunciar(descr); }
    if (!feita && conds.length && M.cumpreTodas(st, conds)) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
  }
  desenhar(false);
  return {
    el: h('div', { class: 'bancada-juros' }, seloSim(), controles.length ? h('div', { class: 'orc-controles' }, controles) : null, grafico, painel, alt, metas),
    pronta: () => feita,
  };
}

// =====================================================================
// 6. Crédito: ofertas lado a lado; "Calcular o custo" revela entrada + parcelas + tarifas e o custo efetivo
// =====================================================================
function credito(def, ctx) {
  const reveladas = new Set();
  const precisa = def.meta?.reveladas ?? def.ofertas.length;
  let feita = precisa === 0;
  const cartoes = def.ofertas.map((o, k) => {
    const corpo = h('div', { class: 'oferta-conta', 'aria-live': 'polite' });
    const botao = h('button', { class: 'btn alt mini', type: 'button', onclick: () => {
      const c = M.custoOferta(o), ce = M.custoEfetivoMensal(o);
      const linhas = [];
      if (o.entrada) linhas.push([L('Entrada', 'Down payment'), $(o.entrada)]);
      linhas.push([L(`${o.parcelas} × ${$(o.valorParcela)}`, `${o.parcelas} × ${$(o.valorParcela)}`), $(o.parcelas * o.valorParcela)]);
      if (o.tarifas) linhas.push([L('Tarifas e seguro', 'Fees and insurance'), $(o.tarifas)]);
      linhas.push([L('Custo total', 'Total cost'), $(c.total), 'destaque']);
      linhas.push([L('A mais que o preço à vista', 'Above the cash price'), $(c.extra), c.extra > 0 ? 'alerta' : '']);
      if (o.parcelas > 1) linhas.push([L('Custo efetivo (com tarifas)', 'Effective cost (with fees)'), L(`${pc(ce, 1)} ao mês`, `${pc(ce, 1)} a month`)]);
      limpar(corpo).append(painelStats(linhas));
      botao.hidden = true;
      reveladas.add(k);
      anunciar(L(`${tx(o.nome)}: custo total ${$(c.total)}, ${$(c.extra)} a mais que à vista.`, `${tx(o.nome)}: total cost ${$(c.total)}, ${$(c.extra)} above cash price.`));
      atualizarMeta();
    } }, L('Calcular o custo total', 'Work out the total cost'));
    const anuncio = [];
    if (o.parcelas === 1) anuncio.push(h('li', {}, L(`À vista: ${$(o.valorParcela)}`, `Cash: ${$(o.valorParcela)}`)));
    else {
      if (o.entrada) anuncio.push(h('li', {}, L(`Entrada de ${$(o.entrada)}`, `${$(o.entrada)} down payment`)));
      anuncio.push(h('li', { class: 'oferta-parcela' }, L(`${o.parcelas} parcelas de ${$(o.valorParcela)}`, `${o.parcelas} instalments of ${$(o.valorParcela)}`)));
      if (o.taxaAnuncio != null) anuncio.push(h('li', {}, L(`Juros anunciados: ${pc(o.taxaAnuncio, 1)} ao mês`, `Advertised interest: ${pc(o.taxaAnuncio, 1)} a month`)));
      anuncio.push(h('li', {}, o.tarifas ? L(`Tarifas e seguro: ${$(o.tarifas)}`, `Fees and insurance: ${$(o.tarifas)}`) : L('Sem tarifas', 'No fees')));
    }
    return h('li', { class: 'oferta' }, h('h3', { class: 'oferta-nome' }, tx(o.nome)), o.slogan ? rico(o.slogan, 'p', { class: 'oferta-slogan' }) : null,
      h('ul', { class: 'oferta-anuncio' }, anuncio), botao, corpo);
  });
  const metas = h('div', { class: 'dist-metas' });
  function atualizarMeta() {
    if (precisa) limpar(metas).append(h('p', { class: 'metas-tit' }, L('Meta do laboratório', 'Lab goal')), blocoMeta([{ stat: 'reveladas', op: '>=', valor: precisa, texto: P_(`Calcular o custo total de ${precisa === def.ofertas.length ? 'todas as' : precisa} ofertas`, `Work out the total cost of ${precisa === def.ofertas.length ? 'every' : precisa} offer${precisa > 1 ? 's' : ''}`) }], { reveladas: reveladas.size }));
    if (!feita && reveladas.size >= precisa) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
  }
  atualizarMeta();
  return {
    el: h('div', { class: 'bancada-credito' }, seloSim(),
      h('p', { class: 'small' }, L(`Preço à vista: `, `Cash price: `), h('b', {}, $(def.preco)), def.item ? ` · ${tx(def.item)}` : ''),
      h('ul', { class: 'ofertas' }, cartoes), metas),
    pronta: () => feita,
  };
}

// =====================================================================
// 7. Dívida: o saldo mês a mês com o pagamento escolhido, contra o pagamento mínimo
// =====================================================================
function divida(def, ctx) {
  const conds = def.meta?.condicoes || [];
  let feita = !conds.length;
  let pagamento = def.pagamento?.valor ?? 200;
  const ctrl = def.pagamento ? faixa({ rotulo: def.pagamento.rotulo || P_('Pagamento por mês', 'Payment each month'), min: def.pagamento.min, max: def.pagamento.max, passo: def.pagamento.passo || 10, valor: pagamento, chave: 'pagamento', aoMudar: x => { pagamento = x; desenhar(true); } }).el : null;
  const grafico = h('div', { class: 'grafico-moldura' });
  const painel = h('div', { class: 'dist-painel', 'aria-live': 'polite' });
  const metas = h('div', { class: 'dist-metas' });
  const alt = h('div');
  const limite = def.limite || 60;
  let ultimo = 0;
  function desenhar(falar) {
    const r = M.quitar(def.saldo, def.taxa, pagamento, 600);
    const rm = def.minimo ? M.quitar(def.saldo, def.taxa, def.minimo, 600) : null;
    const st = { meses: r.meses, totalJuros: r.juros, pago: r.pago, pagamento };
    const ver = vals => vals.slice(0, limite + 1);
    const lin = ver(r.linha), linM = rm ? ver(rm.linha) : null;
    const n = Math.max(lin.length, linM ? linM.length : 0) - 1;
    const ymax = Math.max(...lin, ...(linM || []), def.saldo) * 1.08;
    const g = moldura({ xmax: Math.max(n, 6), ymax, rotX: P_('mês', 'month'), rotY: P_('quanto ainda deve (₳)', 'still owed (₳)') });
    const camada = s('g', { 'aria-hidden': 'true' });
    if (linM) camada.append(s('path', { d: caminho(linM, g.X, g.Y), fill: 'none', stroke: COR.alerta, 'stroke-width': 2.6, 'stroke-dasharray': '8 6' }));
    if (ctrl) camada.append(s('path', { d: caminho(lin, g.X, g.Y), fill: 'none', stroke: COR.glacial, 'stroke-width': 3.4 }));
    g.svg.append(camada);
    const txtMeses = x => (x.nunca ? L('nunca acaba', 'never ends') : x.meses > limite ? L(`${x.meses} meses (mais de ${Math.floor(x.meses / 12)} anos)`, `${x.meses} months (over ${Math.floor(x.meses / 12)} years)`) : L(`${x.meses} meses`, `${x.meses} months`));
    const descr = [ctrl ? L(`Pagando ${$(pagamento)} por mês: ${txtMeses(r)}${r.nunca ? '' : `, juros de ${$(r.juros)}`}.`, `Paying ${$(pagamento)} a month: ${txtMeses(r)}${r.nunca ? '' : `, interest of ${$(r.juros)}`}.`) : '',
      rm ? L(` Pagando só o mínimo: ${txtMeses(rm)}${rm.nunca ? '' : `, juros de ${$(rm.juros)}`}.`, ` Paying only the minimum: ${txtMeses(rm)}${rm.nunca ? '' : `, interest of ${$(rm.juros)}`}.`) : ''].join('');
    g.svg.setAttribute('aria-label', descr.trim());
    limpar(grafico).append(g.svg);
    const lista = [];
    if (ctrl) lista.push([L('Seu pagamento', 'Your payment'), `${$(pagamento)} · ${txtMeses(r)}`, 'destaque'], [nomeStat('totalJuros'), r.nunca ? '∞' : $(r.juros), r.nunca ? 'alerta' : '']);
    if (rm) lista.push([L('Só o mínimo', 'Minimum only'), txtMeses(rm), 'alerta'], [L('Juros pagando o mínimo', 'Interest paying the minimum'), rm.nunca ? '∞' : $(rm.juros)]);
    limpar(painel).append(painelStats(lista), r.nunca && ctrl ? h('p', { class: 'orc-alerta' }, L(`Os juros do mês (${$(def.saldo * def.taxa)}) já comem esse pagamento inteiro: a dívida não diminui.`, `The month's interest (${$(def.saldo * def.taxa)}) eats this whole payment: the debt doesn't shrink.`)) : null,
      h('ul', { class: 'legenda-grupos', 'aria-hidden': 'true' }, ctrl ? h('li', { class: 'lg lg-s0' }, P_('seu pagamento', 'your payment')) : null, rm ? h('li', { class: 'lg lg-divida' }, P_('pagamento mínimo', 'minimum payment')) : null));
    const passoT = Math.max(1, Math.ceil(n / 12));
    const idx = [...Array(n + 1).keys()].filter(k => k % passoT === 0 || k === n);
    limpar(alt).append(tabelaAlternativa(P_('Saldo devedor por mês', 'Balance owed by month'), [P_('mês', 'month'), ...(ctrl ? [P_('seu pagamento', 'your payment')] : []), ...(rm ? [P_('só o mínimo', 'minimum only')] : [])],
      idx.map(k => [k, ...(ctrl ? [lin[k] != null ? $(lin[k]) : $(0)] : []), ...(linM ? [linM[k] != null ? $(linM[k]) : $(0)] : [])])));
    if (conds.length) limpar(metas).append(h('p', { class: 'metas-tit' }, L('Meta do laboratório', 'Lab goal')), blocoMeta(conds, st));
    if (falar && Date.now() - ultimo > 700) { ultimo = Date.now(); anunciar(descr.trim()); }
    if (!feita && conds.length && M.cumpreTodas(st, conds)) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
  }
  desenhar(false);
  return {
    el: h('div', { class: 'bancada-divida' }, seloSim(),
      h('p', { class: 'small' }, L(`Dívida: `, `Debt: `), h('b', {}, $(def.saldo)), L(` · juros de ${pc(def.taxa, 1)} ao mês`, ` · interest of ${pc(def.taxa, 1)} a month`),
        def.minimo ? L(` · mínimo: ${pc(def.minimo.pct, 0)} da fatura (pelo menos ${$(def.minimo.piso)})`, ` · minimum: ${pc(def.minimo.pct, 0)} of the bill (at least ${$(def.minimo.piso)})`) : ''),
      ctrl ? h('div', { class: 'orc-controles' }, ctrl) : null, grafico, painel, alt, metas),
    pronta: () => feita,
  };
}

// =====================================================================
// 8. Carteira: dividir o dinheiro entre ativos e ver o resultado em cada cenário (pior, médio, melhor)
// =====================================================================
function carteira(def, ctx) {
  const conds = def.meta?.condicoes || [];
  let feita = !conds.length;
  const aloc = Object.fromEntries(def.ativos.map(a => [a.id, def.alocacao?.[a.id] ?? 0]));
  const ncen = def.cenarios.length;
  const controles = def.ativos.map(a => faixa({ rotulo: a.texto, min: 0, max: 100, passo: def.passo || 10, valor: aloc[a.id], chave: a.id, formato: x => `${f(x, 0)}%`,
    aoMudar: x => { aloc[a.id] = x; desenhar(true); } }).el);
  const grafico = h('div', { class: 'grafico-moldura' });
  const painel = h('div', { class: 'dist-painel', 'aria-live': 'polite' });
  const metas = h('div', { class: 'dist-metas' });
  let ultimo = 0;
  function desenhar(falar) {
    const st = M.carteira(def.ativos, aloc, ncen);
    const rets = def.cenarios.map((_, k) => st[`cen:${k}`]);
    const lo = Math.min(-0.2, ...rets) * 1.15, hi = Math.max(0.2, ...rets) * 1.15;
    const W = 600, linha = 54, H = ncen * linha + 40, E = 150, D = 20;
    const X = escala(lo, hi, E, W - D);
    const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'grafico', role: 'img' });
    const g = s('g', { 'aria-hidden': 'true' });
    g.append(s('line', { x1: X(0), x2: X(0), y1: 8, y2: H - 26, stroke: COR.marinho, 'stroke-width': 1.4 }),
      s('text', { x: X(0), y: H - 8, 'text-anchor': 'middle', class: 'g-num' }, '0%'));
    rets.forEach((r, k) => {
      const y = 16 + k * linha;
      const x0 = Math.min(X(0), X(r)), larg = Math.max(2, Math.abs(X(r) - X(0)));
      g.append(s('text', { x: E - 10, y: y + 22, 'text-anchor': 'end', class: 'g-rot' }, tx(def.cenarios[k])),
        s('rect', { x: x0, y, width: larg, height: 32, rx: 5, fill: r < 0 ? COR.alerta : COR.mar }),
        // negativo: o número vai à direita do zero, para não encostar no nome do cenário
        s('text', { x: r < 0 ? X(0) + 6 : x0 + larg + 6, y: y + 21, 'text-anchor': 'start', class: 'g-num' }, pc(r, 1)));
    });
    svg.append(g);
    const descr = def.cenarios.map((c, k) => `${tx(c)}: ${pc(rets[k], 1)} (${$(def.capital * (1 + rets[k]))})`).join('. ') + '.';
    svg.setAttribute('aria-label', descr);
    limpar(grafico).append(svg);
    const lista = def.cenarios.map((c, k) => [tx(c), `${$(def.capital * (1 + rets[k]))} · ${pc(rets[k], 1)}`, rets[k] < 0 ? 'alerta' : '']);
    lista.push([nomeStat('soma'), `${f(st.soma, 0)}%`, st.soma === 100 ? 'destaque' : 'destaque alerta']);
    limpar(painel).append(painelStats(lista),
      st.soma !== 100 ? h('p', { class: 'orc-alerta' }, L(`A carteira soma ${f(st.soma, 0)}%: ajuste até dar 100% de ${$(def.capital)}.`, `The portfolio adds up to ${f(st.soma, 0)}%: adjust until it's 100% of ${$(def.capital)}.`)) : null);
    if (conds.length) limpar(metas).append(h('p', { class: 'metas-tit' }, L('Meta do laboratório', 'Lab goal')), blocoMeta(conds, st));
    if (falar && Date.now() - ultimo > 700) { ultimo = Date.now(); anunciar(descr); }
    if (!feita && conds.length && M.cumpreTodas(st, conds)) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
  }
  desenhar(false);
  const alt = tabelaAlternativa(P_('Retorno de cada ativo em cada cenário', 'Return of each asset in each scenario'), [P_('ativo', 'asset'), ...def.cenarios],
    def.ativos.map(a => [tx(a.texto), ...a.retornos.map(r => pc(r, 1))]));
  return {
    el: h('div', { class: 'bancada-carteira' }, seloSim(),
      h('p', { class: 'small' }, L('Dinheiro para dividir: ', 'Money to split: '), h('b', {}, $(def.capital))),
      h('div', { class: 'orc-controles' }, controles), grafico, painel, alt, metas),
    pronta: () => feita,
  };
}

// =====================================================================
// 9. Imposto por faixas: cada fatia da renda paga a alíquota da sua faixa (marginal × efetiva)
// =====================================================================
function imposto(def, ctx) {
  const conds = def.meta?.condicoes || [];
  let feita = !conds.length;
  let renda = def.renda.valor;
  const ctrl = faixa({ rotulo: def.renda.rotulo || P_('Renda tributável do ano', 'Taxable income for the year'), min: def.renda.min, max: def.renda.max, passo: def.renda.passo || 1000, valor: renda, chave: 'renda',
    aoMudar: x => { renda = x; desenhar(true); } }).el;
  const barra = h('div', { class: 'orc-barra imp-barra', 'aria-hidden': 'true' });
  const painel = h('div', { class: 'dist-painel', 'aria-live': 'polite' });
  const tabela = h('div');
  const metas = h('div', { class: 'dist-metas' });
  let ultimo = 0;
  function desenhar(falar) {
    const r = M.impostoFaixas(renda, def.faixas);
    const st = { imposto: r.imposto, efetiva: r.efetiva, marginal: r.marginal, renda };
    limpar(barra);
    r.fatias.forEach((fx, k) => {
      if (fx.fatia <= 0) return;
      const seg = h('span', { class: `orc-seg imp-f${k % 5}` }, h('b', {}, pc(fx.aliquota, 0)));
      seg.style.flexGrow = String(fx.fatia);
      barra.append(seg);
    });
    let de = 0;
    const linhas = def.faixas.map((fx, k) => {
      const ate = fx.ate ?? null;
      const nome = ate == null ? L(`acima de ${$(de)}`, `above ${$(de)}`) : L(`${$(de)} a ${$(ate)}`, `${$(de)} to ${$(ate)}`);
      de = ate ?? de;
      return [nome, pc(fx.aliquota, 1), $(r.fatias[k].fatia), $(r.fatias[k].imposto)];
    });
    limpar(tabela).append(tabelaDados({ legenda: P_('Faixa por faixa', 'Bracket by bracket'), colunas: [P_('faixa', 'bracket'), P_('alíquota', 'rate'), P_('parte da renda', 'part of income'), P_('imposto', 'tax')], linhas }));
    limpar(painel).append(painelStats([
      [nomeStat('renda'), $(renda)], [nomeStat('imposto'), $(r.imposto), 'destaque'],
      [nomeStat('efetiva'), pc(r.efetiva, 1)], [nomeStat('marginal'), pc(r.marginal, 0)],
    ]));
    if (conds.length) limpar(metas).append(h('p', { class: 'metas-tit' }, L('Meta do laboratório', 'Lab goal')), blocoMeta(conds, st));
    if (falar && Date.now() - ultimo > 700) { ultimo = Date.now(); anunciar(L(`Renda ${$(renda)}: imposto ${$(r.imposto)}, alíquota efetiva ${pc(r.efetiva, 1)}.`, `Income ${$(renda)}: tax ${$(r.imposto)}, effective rate ${pc(r.efetiva, 1)}.`)); }
    if (!feita && conds.length && M.cumpreTodas(st, conds)) { feita = true; anunciar(t('metaFeita')); ctx.aoMeta(); }
  }
  desenhar(false);
  return {
    el: h('div', { class: 'bancada-imposto' }, seloSim(), h('div', { class: 'orc-controles' }, ctrl), barra, painel, tabela, metas),
    pronta: () => feita,
  };
}

const TIPOS = { tabela, classificar, orcamento, meta, juros, credito, divida, carteira, imposto };
export const tiposBancada = Object.keys(TIPOS);

export function criarBancada(def, ctx = {}) {
  const fn = TIPOS[def.tipo];
  if (def.tipo !== 'tabela') SIMB = def.moeda || '₳';
  if (!fn) throw new Error(`laboratório desconhecido: ${def.tipo}`);
  const b = fn(def, { aoMeta: () => {}, ...ctx });
  b.el.classList.add('bancada-corpo');
  return b;
}
