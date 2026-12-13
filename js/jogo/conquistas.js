// Penguin.money: insígnias. Celebram competências que o próprio jogo consegue observar (concluir um mundo,
// prever bem com certeza, resolver casos novos sem ajuda, revisar). Não liberam nada (GDD: XP não substitui domínio).
import { L } from './i18n.js';
import { h } from './ui.js';

const doMundo = (no, cor, icone, nome, desc) => ({
  id: `mundo-${no}`, cor, icone, nome, desc,
  medir: (C, st) => {
    const m = C.mundos.find(x => x.numero === no);
    const ids = m?.missoes || [];
    return { feitos: ids.filter(id => st.missoes[id]?.concluida).length, total: ids.length };
  },
});
const previsoes = st => Object.values(st.missoes).flatMap(r => Object.values(r.previsoes || {})).filter(p => p && typeof p === 'object');

export const CONQUISTAS = [
  doMundo('01', '#2F6690', 'M5 4h11l3 3v13H5zM9 9h6M9 13h6M9 17h3',
    { pt: 'Mês no azul', en: 'Month in the black' },
    { pt: 'Concluiu o Mundo 01: renda, despesas e orçamento.', en: 'Completed World 01: income, expenses and budget.' }),
  doMundo('02', '#2E7D5B', 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 11.5v1',
    { pt: 'Meta à vista', en: 'Goal in sight' },
    { pt: 'Concluiu o Mundo 02: metas e reserva de emergência.', en: 'Completed World 02: goals and emergency fund.' }),
  doMundo('03', '#8C5A0B', 'M3 20h18M4 18c6 0 10-4 16-14',
    { pt: 'Juros a favor', en: 'Interest on your side' },
    { pt: 'Concluiu o Mundo 03: juros simples e compostos.', en: 'Completed World 03: simple and compound interest.' }),
  doMundo('04', '#14324A', 'M3 6h18v12H3zM3 10h18M7 15h4',
    { pt: 'Crédito consciente', en: 'Credit-savvy' },
    { pt: 'Concluiu o Mundo 04: crédito, CET e endividamento.', en: 'Completed World 04: credit, APR and debt.' }),
  {
    id: 'calibrado', cor: '#3A6F8F', icone: 'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',
    nome: { pt: 'Olho calibrado', en: 'Calibrated eye' },
    desc: { pt: 'Acertou 8 previsões antes de ver o resultado.', en: 'Got 8 predictions right before seeing the result.' },
    medir: (C, st) => ({ feitos: Math.min(previsoes(st).filter(p => p.certa).length, 8), total: 8 }),
  },
  {
    id: 'surpresa', cor: '#6E5A8C', icone: 'M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M18 6l-2.5 2.5M8.5 15.5L6 18',
    nome: { pt: 'Mudou de ideia', en: 'Changed your mind' },
    desc: { pt: 'Teve certeza, viu que não era bem assim e seguiu até o fim da missão. Duas vezes.', en: 'Was sure, saw it was not quite so, and carried on to the end of the mission. Twice.' },
    medir: (C, st) => ({ feitos: Math.min(Object.values(st.missoes).filter(r => r.concluida && Object.values(r.previsoes || {}).some(p => p?.conf === 3 && !p.certa)).length, 2), total: 2 }),
  },
  {
    id: 'autonomia', cor: '#8C5A0B', icone: 'M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6-4.5-4.2 6.1-.7z',
    nome: { pt: 'Por conta própria', en: 'On your own' },
    desc: { pt: 'Resolveu 3 casos novos sem abrir nenhuma pista.', en: 'Solved 3 new cases without opening any hint.' },
    medir: (C, st) => ({ feitos: Math.min(Object.values(st.missoes).filter(r => r.transf && !r.transf.pista).length, 3), total: 3 }),
  },
  {
    id: 'memoria', cor: '#2E7D5B', icone: 'M4 12a8 8 0 1 0 2.3-5.7M4 4v4h4M12 8v4l3 2',
    nome: { pt: 'Memória de mergulhador', en: 'Diver\'s memory' },
    desc: { pt: 'Fez a revisão em 3 dias diferentes.', en: 'Did the review on 3 different days.' },
    medir: (C, st) => ({ feitos: Math.min((st.revisoes || []).length, 3), total: 3 }),
  },
];

export function calcularConquistas(C, st) {
  return CONQUISTAS.map(c => {
    const { feitos, total } = c.medir(C, st);
    return { ...c, feitos, total, ganha: total > 0 && feitos >= total };
  });
}
export const idsGanhas = (C, st) => new Set(calcularConquistas(C, st).filter(c => c.ganha).map(c => c.id));
export const novasDesde = (C, st, antes) => calcularConquistas(C, st).filter(c => c.ganha && !antes.has(c.id));

export function seloSVG(c, ganha = true) {
  const NS = 'http://www.w3.org/2000/svg';
  const s = document.createElementNS(NS, 'svg');
  s.setAttribute('viewBox', '0 0 48 48'); s.setAttribute('aria-hidden', 'true'); s.setAttribute('class', 'selo-svg');
  const el = (pai, tag, attrs) => { const e = document.createElementNS(NS, tag); Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v)); pai.append(e); return e; };
  const claro = '#FBFDFE';
  el(s, 'path', { d: 'M24 2l19 11v22L24 46 5 35V13z', fill: ganha ? c.cor : 'none', stroke: ganha ? c.cor : 'currentColor', 'stroke-width': 2, 'stroke-dasharray': ganha ? '' : '4 4', opacity: ganha ? 1 : 0.5 });
  el(s, 'path', { d: 'M24 7l15 8.7v16.6L24 41 9 32.3V15.7z', fill: 'none', stroke: ganha ? claro : 'currentColor', 'stroke-width': 1, opacity: ganha ? 0.55 : 0.3 });
  const g = el(s, 'g', { transform: 'translate(12 12)', fill: 'none', stroke: ganha ? claro : 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: ganha ? 1 : 0.5 });
  el(g, 'path', { d: c.icone });
  return s;
}

const rotuloProgresso = c => c.ganha ? L('Conquistada', 'Earned') : L(`${c.feitos} de ${c.total}`, `${c.feitos} of ${c.total}`);

// Seção do mapa com todas as conquistas e quanto falta para cada uma
export function secaoConquistas(C, st) {
  const lista = calcularConquistas(C, st);
  const n = lista.filter(c => c.ganha).length;
  return h('section', { class: 'conquistas', 'aria-labelledby': 'conq-t' },
    h('div', { class: 'conq-cab' }, h('h2', { id: 'conq-t' }, L('Conquistas', 'Achievements')),
      h('p', { class: 'small' }, L(`${n} de ${lista.length}. Marcam o caminho; não liberam nada.`, `${n} of ${lista.length}. They mark the path; they don't unlock anything.`))),
    h('ul', { class: 'conq-lista' }, lista.map(c => h('li', { class: `conq ${c.ganha ? 'ganha' : ''}` },
      seloSVG(c, c.ganha),
      h('div', {}, h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en)),
        h('p', { class: 'conq-prog' }, rotuloProgresso(c),
          c.ganha ? null : h('progress', { class: 'barra', max: c.total, value: c.feitos, 'aria-hidden': 'true' })))))));
}

// Cartão que aparece quando uma conquista nova chega (fim de missão ou de revisão)
export function avisoNovas(novas) {
  if (!novas.length) return null;
  return h('div', { class: 'conq-nova', role: 'status' },
    ...novas.map(c => h('div', { class: 'conq-nova-item' }, seloSVG(c, true),
      h('div', {}, h('p', { class: 'kicker' }, L('Nova conquista', 'New achievement')), h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en))))));
}
