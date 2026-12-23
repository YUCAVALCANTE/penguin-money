// Penguin.money: as pinturas de Porto Austral na tela (arte em img/cenas, feita por ferramentas/arte/gerar_cenas.cjs).
// A cidade na encosta tem 14 casas, uma por mundo: a janela acende quando o mundo é concluído e a casa da próxima
// missão ganha uma bandeira. O Penguin espera no banco de neve. Tudo é decorativo (aria-hidden): a legenda diz o mesmo em texto.
import { h, s } from './ui.js';
import { mascoteAnimado } from './mascote.js';

// canto inferior esquerdo de cada casa no panorama de 1440 × 860 (a mesma lista CASAS de ferramentas/arte/granulado.js)
const CASAS = [[96, 474], [190, 446], [286, 468], [380, 430], [474, 452], [150, 372], [250, 352], [346, 336], [440, 356], [540, 372], [220, 272], [316, 246], [410, 264], [508, 286]];
const casa = i => { const [x, y] = CASAS[i]; return { x: x / 2, y: y / 2, w: 33 + (i % 3) * 3, a: (48 + (i * 7) % 22) / 2 }; };

// pintura de um mundo ('01' a '14'); decorativa, o texto ao lado já conta a ideia
export const pinturaMundo = (numero, classe = '', adiar = true) => h('img', { class: `pintura ${classe}`, src: `img/cenas/mundo-${numero}.webp`, alt: '', width: 950, height: 675, loading: adiar ? 'lazy' : null, decoding: 'async' });

// todos: C.mundos; feitos(m) = missões concluídas no mundo; atos: C.atos. Devolve também o ato da próxima missão.
export function cenaPorto(todos, feitos, falarAoChegar = false, atos = []) {
  const svg = s('svg', { viewBox: '0 0 720 430', preserveAspectRatio: 'xMidYMid slice', class: 'cena-porto', 'aria-hidden': 'true', focusable: 'false' },
    s('image', { href: 'img/cenas/porto.webp', width: 720, height: 430 }));
  const prox = todos.find(m => feitos(m) !== m.missoes.length) || null;
  const ato = atos.find(a => a.mundos.includes((prox || todos[todos.length - 1]).numero)) || null;
  todos.forEach((m, i) => {
    if (i >= CASAS.length) return;
    const { x, y, w, a } = casa(i);
    if (feitos(m) === m.missoes.length) svg.append(
      s('circle', { class: 'casa-brilho', cx: x + w / 2, cy: y - a * 0.56, r: 17, fill: '#FFD07A', opacity: 0.34 }),
      s('path', { class: 'casa-luz', d: `M${x + w * 0.33} ${y - a * 0.33}V${y - a * 0.8}H${x + w * 0.67}V${y - a * 0.33}Z`, fill: '#FFD07A' }));
    if (m === prox) { const tx = x + w / 2, ty = y - a - w * 0.46; svg.append(s('g', { class: 'casa-aqui' },
      s('path', { d: `M${tx} ${ty + 2}V${ty - 25}`, stroke: '#0B2238', 'stroke-width': 2.4, 'stroke-linecap': 'round' }),
      s('path', { class: 'casa-bandeira', d: `M${tx} ${ty - 25}q8 -4 14 0t13 0l-4 6l4 6q-7 4 -13 0t-14 0Z`, fill: '#E2614A' }))); }
  });
  const ave = mascoteAnimado({ tamanho: 'cena', chegar: true });
  ave.el.setAttribute('x', 486); ave.el.setAttribute('y', 210);
  ave.el.setAttribute('width', 226); ave.el.setAttribute('height', 196);
  svg.append(ave.el);
  if (falarAoChegar) setTimeout(() => ave.falar(2200), 900);
  // neve caindo (some com "reduzir movimento")
  svg.append(s('g', { class: 'neve' }, ...Array.from({ length: 26 }, (_, i) =>
    s('circle', { class: `floco floco-${i % 5}`, cx: (i * 53 + 17) % 720, cy: -10 - (i * 37) % 120, r: 1.4 + (i % 3) * 0.8, fill: '#FFFFFF', opacity: 0.85 }))));
  return { svg, ave, ato };
}
