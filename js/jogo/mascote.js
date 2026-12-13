// Penguin.money: o Penguin animado.
// Desenho igual ao da página (símbolo #pinguim), separado em partes para ganhar vida:
//  - parado: respira, pisca, balança o cachecol, inclina o corpo de vez em quando e acompanha o ponteiro com os olhos;
//  - reações curtas: feliz (pulinho batendo as nadadeiras), pensa (inclina a cabeça), surpresa (olhos arregalados),
//    fala (bico mexendo), chega (entra deslizando).
// Tudo é decorativo (aria-hidden). Com "reduzir movimento" do sistema ou animações desligadas no jogo,
// o CSS desliga as animações e os olhos não seguem o ponteiro: o Penguin fica parado e bonito.
import { s } from './ui.js';

export const COR_P = { costas: '#1E3A54', barriga: '#F4F8FA', bico: '#E8A33D', bicoEsc: '#C47F1C', pe: '#E8A33D', cachecol: '#E8A33D', cachecolEsc: '#C47F1C', bochecha: '#F2A7A0', traco: '#14324A' };
const TRACO = { stroke: COR_P.traco, 'stroke-width': '1.8', 'stroke-linejoin': 'round' };
const vivos = new Set();
const OLHO = [245, 150]; // centro entre os olhos, para seguir o ponteiro

function semMovimento() {
  return document.documentElement.classList.contains('sem-movimento') || matchMedia('(prefers-reduced-motion: reduce)').matches;
}

function desenho() {
  const olhoUm = (cx) => [s('circle', { cx, cy: 150, r: 7.2, fill: COR_P.traco, stroke: 'none' }), s('circle', { cx: cx + 2.4, cy: 147.4, r: 2.3, fill: '#fff', stroke: 'none' })];
  const pupila = s('g', { class: 'm-pupila' }, ...olhoUm(229), ...olhoUm(261));
  const olho = s('g', { class: 'm-olho' }, pupila);
  const bicoBaixo = s('path', { class: 'm-bico-baixo', d: 'M236 166L252 166L244 181Z', fill: COR_P.bicoEsc });
  const bico = s('g', { class: 'm-bico' }, bicoBaixo, s('path', { d: 'M232 161Q244 157 256 161L244 175Z', fill: COR_P.bico }));
  const cabeca = s('g', { class: 'm-cabeca' },
    s('path', { d: 'M244 188C214 188 194 170 196 146C198 124 218 116 232 126C238 130 242 135 244 139C246 135 250 130 256 126C270 116 290 124 292 146C294 170 274 188 244 188Z', fill: COR_P.barriga }),
    s('ellipse', { class: 'm-bochecha', cx: 214, cy: 170, rx: 8, ry: 4.6, fill: COR_P.bochecha, stroke: 'none', opacity: '.55' }),
    s('ellipse', { class: 'm-bochecha', cx: 274, cy: 170, rx: 8, ry: 4.6, fill: COR_P.bochecha, stroke: 'none', opacity: '.55' }),
    olho, bico);
  const asaD = s('path', { class: 'm-asa', d: 'M313 196C342 220 352 258 341 282C333 274 321 254 310 238Z', fill: COR_P.costas });
  const asaE = s('path', { class: 'm-asa-e', d: 'M175 196C146 220 136 258 147 282C155 274 167 254 178 238Z', fill: COR_P.costas });
  const cachecol = s('g', { class: 'm-cachecol' },
    s('path', { class: 'm-ponta', d: 'M268 204L280 242L294 236L282 202Z', fill: COR_P.cachecolEsc }),
    s('path', { d: 'M195 190C226 203 262 203 293 190L297 206C262 219 226 219 191 206Z', fill: COR_P.cachecol }),
    s('path', { d: 'M213 199l3 12M231 202l2 12M251 202l-1 12M270 199l-2 12', fill: 'none', stroke: COR_P.cachecolEsc, 'stroke-width': 1.4, 'stroke-linecap': 'round' }));
  const corpo = s('g', { class: 'm-corpo' },
    asaD, asaE,
    s('path', { d: 'M244 98C302 98 324 162 324 230C324 294 292 332 244 332C196 332 164 294 164 230C164 162 186 98 244 98Z', fill: COR_P.costas }),
    s('path', { d: 'M244 150C283 150 300 200 300 246C300 294 278 322 244 322C210 322 188 294 188 246C188 200 205 150 244 150Z', fill: COR_P.barriga }),
    s('path', { d: 'M222 260q22 10 44 0M226 282q18 8 36 0', fill: 'none', stroke: '#C9DCE6', 'stroke-width': 2, 'stroke-linecap': 'round' }),
    cabeca, cachecol);
  const pes = s('g', {}, s('path', { d: 'M196 330c6-10 26-10 32 0c-8 6-24 6-32 0Z', fill: COR_P.pe }), s('path', { d: 'M260 330c6-10 26-10 32 0c-8 6-24 6-32 0Z', fill: COR_P.pe }));
  const sombra = s('ellipse', { class: 'm-sombra', cx: 244, cy: 338, rx: 72, ry: 7, fill: COR_P.traco, opacity: '.12', stroke: 'none' });
  const ave = s('g', { class: 'm-ave' }, s('g', { class: 'm-pulo' }, s('g', TRACO, pes, corpo)));
  return { nos: [sombra, ave], pupila };
}

// Cria o Penguin. tamanho: 'grande' (abertura), 'medio' (mapa, resultado) ou 'mini' (retorno, conversa).
export function mascoteAnimado({ tamanho = 'medio', classe = '', chegar = false } = {}) {
  const { nos, pupila } = desenho();
  const svg = s('svg', { viewBox: '84 80 320 270', class: `mascote-vivo mascote-${tamanho} ${classe}`, 'aria-hidden': 'true', focusable: 'false' }, ...nos);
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
  a.el.setAttribute('viewBox', '164 86 162 162');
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
