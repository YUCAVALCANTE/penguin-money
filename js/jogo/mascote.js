// Penguin.money: o Penguin animado.
// Desenho igual ao da página (símbolo #pinguim), separado em partes para ganhar vida:
//  - parado: respira, pisca, balança o cachecol, inclina o corpo de vez em quando e acompanha o ponteiro com os olhos;
//  - reações curtas: feliz (pulinho batendo as nadadeiras), pensa (inclina a cabeça), surpresa (olhos arregalados),
//    fala (bico mexendo), chega (entra deslizando).
// Tudo é decorativo (aria-hidden). Com "reduzir movimento" do sistema ou animações desligadas no jogo,
// o CSS desliga as animações e os olhos não seguem o ponteiro: o Penguin fica parado e bonito.
import { s } from './ui.js';

import { PINGUIM, VIEWBOX_CORPO, VIEWBOX_ROSTO } from './pinguim.js';

export const COR_P = { costas: '#1D4466', barriga: '#F4F8FA', bico: '#E8A33D', bicoEsc: '#C47F1C', pe: '#E8A33D', cachecol: '#E8A33D', cachecolEsc: '#C47F1C', bochecha: '#F4A3A0', traco: '#0E2A40' };
const vivos = new Set();
const OLHO = [244, 172]; // centro entre os olhos, para seguir o ponteiro
const NS = 'http://www.w3.org/2000/svg';

function semMovimento() {
  return document.documentElement.classList.contains('sem-movimento') || matchMedia('(prefers-reduced-motion: reduce)').matches;
}

// o desenho vem de pinguim.js (mesma fonte do símbolo das páginas); os degradês pg-* estão no <svg class="simbolos">
let molde = null;
function desenho() {
  if (!molde) molde = new DOMParser().parseFromString(`<svg xmlns="${NS}">${PINGUIM}</svg>`, 'image/svg+xml').documentElement;
  const nos = [...molde.childNodes].filter(n => n.nodeType === 1).map(n => document.importNode(n, true));
  const pupila = nos.map(n => n.querySelector?.('.m-pupila')).find(Boolean);
  return { nos, pupila };
}

// Cria o Penguin. tamanho: 'grande' (abertura), 'medio' (mapa, resultado) ou 'mini' (retorno, conversa).
export function mascoteAnimado({ tamanho = 'medio', classe = '', chegar = false } = {}) {
  const { nos, pupila } = desenho();
  const svg = s('svg', { viewBox: VIEWBOX_CORPO, class: `mascote-vivo mascote-${tamanho} ${classe}`, 'aria-hidden': 'true', focusable: 'false' }, ...nos);
  if (chegar) svg.classList.add('m-chega');
  const api = {
    el: svg,
    pupila,
    reagir(estado, ms = 1300) {
      if (!svg.isConnected) return;
      svg.classList.remove('m-feliz', 'm-pensa', 'm-surpresa', 'm-chega');
      void svg.getBoundingClientRect(); // reinicia a animação se a mesma reação vier duas vezes
      svg.classList.add(`m-${estado}`);
      clearTimeout(api._t);
      api._t = setTimeout(() => svg.classList.remove(`m-${estado}`), ms);
    },
    falar(ms = 1600) {
      svg.classList.add('m-fala');
      clearTimeout(api._f);
      api._f = setTimeout(() => svg.classList.remove('m-fala'), ms);
    },
  };
  vivos.add(api);
  return api;
}

// Retrato redondo do Penguin que respira e pisca (nas conversas das missões)
export function retratoVivo(classe = '') {
  const a = mascoteAnimado({ tamanho: 'retrato' });
  a.el.setAttribute('viewBox', VIEWBOX_ROSTO);
  const el = document.createElement('span');
  el.className = `retrato retrato-vivo ${classe}`;
  el.setAttribute('aria-hidden', 'true');
  el.append(a.el);
  requestAnimationFrame(() => a.falar(1400));
  return el;
}

// Reação de todos os Penguin visíveis (por exemplo, ao acertar ou errar uma etapa)
export function reagirTodos(estado) {
  for (const a of [...vivos]) {
    if (!a.el.isConnected) { vivos.delete(a); continue; }
    a.reagir(estado);
  }
}

// O olho acompanha o ponteiro (só com movimento permitido); um único ouvinte para todos os Penguin
let quadro = 0, px = 0, py = 0;
function olhar() {
  quadro = 0;
  if (semMovimento()) return;
  for (const a of [...vivos]) {
    if (!a.el.isConnected) { vivos.delete(a); continue; }
    const r = a.el.getBoundingClientRect();
    if (!r.width) continue;
    // centro dos olhos no desenho, dentro do viewBox do Penguin
    const vb = a.el.viewBox.baseVal;
    const esc = Math.min(r.width / vb.width, r.height / vb.height);
    const ox = r.left + (r.width - vb.width * esc) / 2 + (OLHO[0] - vb.x) * esc, oy = r.top + (r.height - vb.height * esc) / 2 + (OLHO[1] - vb.y) * esc;
    const dx = px - ox, dy = py - oy, d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 260) * 2.6;
    a.pupila.setAttribute('transform', `translate(${(dx / d * k).toFixed(2)} ${(dy / d * k).toFixed(2)})`);
  }
}
addEventListener('pointermove', e => { px = e.clientX; py = e.clientY; if (!quadro) quadro = requestAnimationFrame(olhar); }, { passive: true });
