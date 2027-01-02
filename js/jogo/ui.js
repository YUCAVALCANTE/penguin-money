// Penguin.money: peças de tela.
import { t, tx, L } from './i18n.js';
import { mascoteAnimado, retratoVivo, reagirTodos } from './mascote.js';
import { ordemNaTela } from './ordem.js';

export function h(tag, attrs = {}, ...filhos) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else if (k === 'class') el.className = v;
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

// Elementos SVG (h() cria HTML)
const NS = 'http://www.w3.org/2000/svg';
export function s(tag, attrs = {}, ...filhos) {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

let vivo;
export function anunciar(msg) {
  vivo = vivo || document.getElementById('anuncio');
  if (!vivo) return;
  vivo.textContent = '';
  setTimeout(() => { vivo.textContent = msg; }, 50);
}

// Ação sem volta: o primeiro clique só pergunta e quem confirma é outro clique, separado.
// Duplo clique, toque duplo e tecla segurada contam como um clique só.
export function cliqueSeparado() {
  let ultimo = -1e9;
  return e => { const colado = e.detail > 1 || e.timeStamp - ultimo < 600; ultimo = e.timeStamp; return !colado; };
}

// Esvazia o elemento e devolve um append que ignora null/false (o append nativo escreveria "null")
export const limpar = el => {
  el.replaceChildren();
  return { append: (...k) => { el.append(...k.flat(Infinity).filter(x => x != null && x !== false)); return el; } };
};

export function svgUso(simbolo, viewBox, classe) {
  return s('svg', { viewBox, 'aria-hidden': 'true', class: classe }, s('use', { href: `#${simbolo}` }));
}

// Ícones de traço da própria página (nada de emoji)
const ICONES = { visto: 'M5 13l4.500 4.500L19 7', seguir: 'M8 5.500l10 6.500l-10 6.500Z', cadeado: 'M7 11V8a5 5 0 0 1 10 0v3M5.500 11h13v9h-13ZM12 14.500v2', aberto: 'M12 5a7 7 0 1 0 .01 0', fechar: 'M6 6l12 12M18 6L6 18' };
export const icone = (nome, classe = '') => s('svg', { viewBox: '0 0 24 24', class: `icone icone-${nome} ${classe}`, 'aria-hidden': 'true', focusable: 'false' }, s('path', { d: ICONES[nome] }));

// Retratos: o Penguin (pinguim-rei), Nara (albatroz-de-sobrancelha) e Téo (foca), desenhados na página.
export function retrato(quem, classe = '') {
  return s('svg', { viewBox: '0 0 120 120', 'aria-hidden': 'true', class: `retrato retrato-${quem} ${classe}` }, s('use', { href: `#retrato-${quem}` }));
}
const QUEM = { penguin: 'quemPenguin', nara: 'quemNara', teo: 'quemTeo' };
export const nomeQuem = q => t(QUEM[q] || 'quemPenguin');

export function fala(quem, ...conteudo) {
  return h('div', { class: `fala fala-${quem}` }, quem === 'penguin' ? retratoVivo() : retrato(quem), h('div', { class: 'fala-balao' }, h('p', { class: 'fala-quem' }, nomeQuem(quem)), ...conteudo));
}

// Texto do conteúdo com **destaque** (só negrito; nada de HTML vindo do JSON)
export function rico(o, tag = 'p', attrs = {}) {
  const el = h(tag, attrs);
  String(tx(o)).split(/(\*\*[^*]+\*\*)/).forEach(p => {
    if (/^\*\*[^*]+\*\*$/.test(p)) el.append(h('strong', {}, p.slice(2, -2)));
    else if (p) el.append(p);
  });
  return el;
}

export function retorno(tipo, titulo, ...texto) {
  const corpo = [h('p', { class: 'retorno-titulo' }, titulo), ...texto.filter(Boolean).map(x => typeof x === 'string' || (x && !(x instanceof Node)) ? rico(x) : x)];
  if (tipo !== 'ok' && tipo !== 'nao') return h('div', { class: `retorno retorno-${tipo}`, role: 'status' }, ...corpo);
  // O Penguin reage junto: comemora no acerto e inclina a cabeça, pensando, no erro.
  const ave = mascoteAnimado({ tamanho: 'mini' });
  requestAnimationFrame(() => requestAnimationFrame(() => reagirTodos(tipo === 'ok' ? 'feliz' : 'pensa')));
  return h('div', { class: `retorno retorno-${tipo} retorno-com-ave`, role: tipo === 'nao' ? 'alert' : 'status' }, ave.el, h('div', { class: 'retorno-corpo' }, ...corpo));
}

// Escolha acessível: um grupo de botões; cada um mostra o retorno da alternativa.
export function escolha(opcoes, aoEscolher, rotulo) {
  const grupo = h('div', { class: 'opcoes', role: 'group', 'aria-label': rotulo || null });
  ordemNaTela(opcoes).forEach((i, pos) => {
    const o = opcoes[i];
    const b = h('button', { class: 'opcao', type: 'button', 'data-op': i, onclick: () => aoEscolher(o, i, b) }, h('span', { class: 'opcao-letra', 'aria-hidden': 'true' }, 'ABCDE'[pos]), rico(o.texto, 'span'));
    grupo.append(b);
  });
  return grupo;
}

// Tabela simples de dados (fichas de campo). Valor null aparece como "sem registro".
export function tabelaDados({ colunas, linhas, legenda }) {
  return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(legenda) || L('Tabela de dados', 'Data table') },
    h('table', { class: 'tab-dados' },
      legenda ? h('caption', {}, tx(legenda)) : null,
      h('thead', {}, h('tr', {}, colunas.map(c => h('th', { scope: 'col' }, tx(c))))),
      h('tbody', {}, linhas.map(l => h('tr', {}, l.map(v => v == null
        ? h('td', { class: 'nulo' }, h('span', { 'aria-hidden': 'true' }, '—'), h('span', { class: 'visualmente-oculto' }, L('sem registro', 'no record')))
        : h('td', { class: typeof v === 'number' ? 'num' : null }, typeof v === 'number' ? String(v).replace('.', L(',', '.')) : tx(v))))))));
}
export { L };
