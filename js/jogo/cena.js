// Penguin.money: a cena viva de Porto Austral na tela inicial.
// Céu polar com aurora, estrelas e lua; geleiras no horizonte; mar com ondas; neve caindo.
// A cena mostra o ato da próxima missão: cada mundo é uma parada num bloco de gelo, ligada por pedrinhas (a trilha).
// Ato I: 01 casa (orçamento), 02 cofre-iglu (metas), 03 farol (juros), 04 loja (crédito).
// Ato II: 05 barraca do mercado (inflação), 06 escritório da cooperativa (dívidas), 07 torre de vigia (proteção),
// 08 casa dos potes (poupança). Ato III: 09 bolsa do porto, 10 correio (a carta do Brasil), 11 guindaste do cais
// estrangeiro, 12 prefeitura (impostos). Ato IV: 13 chalé à beira-mar (aposentadoria), 14 sala do conselho (plano final).
// Parada concluída acende as janelas e ganha bandeira; parada ainda travada aparece só em contorno tracejado
// (como os prédios por construir do Silk.web). O Penguin fica na parada da próxima missão.
// Tudo é decorativo (aria-hidden): a legenda da figura diz o mesmo em texto.
import { s } from './ui.js';
import { mascoteAnimado } from './mascote.js';

const POS = [[128, 352], [298, 292], [474, 330], [632, 262]];
const POS2 = [[210, 340], [520, 300]];
const ESTRELAS = [[40, 30], [92, 64], [150, 22], [204, 52], [262, 18], [318, 70], [372, 34], [428, 60], [486, 20], [540, 48], [590, 26], [680, 40], [700, 92], [24, 104], [118, 120], [250, 104], [356, 116], [520, 102], [458, 132], [668, 140]];

function defs() {
  const lin = (id, x2, y2, stops) => s('linearGradient', { id, x1: 0, y1: 0, x2, y2 }, ...stops.map(([o, c, op = 1]) => s('stop', { offset: o, 'stop-color': c, 'stop-opacity': op })));
  return s('defs', {},
    lin('ce-ceu', 0, 1, [[0, '#0B2238'], [0.45, '#1C4A72'], [0.8, '#5F9BC4'], [1, '#B8D8EA']]),
    lin('ce-mar', 0, 1, [[0, '#3C77A3'], [0.5, '#245883'], [1, '#163B5C']]),
    lin('ce-aurora', 1, 0, [[0, '#6FE3C1', 0], [0.3, '#6FE3C1', 0.75], [0.65, '#7CC6F2', 0.6], [1, '#B9A6FF', 0]]),
    lin('ce-aurora-2', 1, 0, [[0, '#B9A6FF', 0], [0.4, '#8FE9D0', 0.55], [1, '#7CC6F2', 0]]),
    lin('ce-gelo', 0, 1, [[0, '#FFFFFF'], [1, '#D7E9F4']]),
    lin('ce-gelo-lado', 0, 1, [[0, '#A9CDE3'], [1, '#6E9FC0']]),
    lin('ce-geleira', 0, 1, [[0, '#E9F4FA'], [1, '#9FC4DC']]),
    s('radialGradient', { id: 'ce-lua', cx: 0.5, cy: 0.5, r: 0.5 }, s('stop', { offset: 0, 'stop-color': '#FFF7E3', 'stop-opacity': 0.55 }), s('stop', { offset: 1, 'stop-color': '#FFF7E3', 'stop-opacity': 0 })));
}

function ceu() {
  return [
    s('rect', { width: 720, height: 270, fill: 'url(#ce-ceu)' }),
    ...ESTRELAS.map(([x, y], k) => s('circle', { class: `estrela estrela-${k % 4}`, cx: x, cy: y, r: k % 3 ? 1.3 : 2, fill: '#FFFFFF' })),
    s('circle', { cx: 618, cy: 66, r: 46, fill: 'url(#ce-lua)' }),
    s('circle', { cx: 618, cy: 66, r: 17, fill: '#FFF7E3' }),
    s('path', { class: 'aurora', d: 'M-20 118C80 60 160 150 260 96S440 40 540 92S680 70 740 40V96C680 122 600 128 540 140S380 120 260 150S80 130 -20 170Z', fill: 'url(#ce-aurora)', opacity: 0.7 }),
    s('path', { class: 'aurora aurora-2', d: 'M-20 70C100 30 200 110 320 66S520 20 740 70V104C560 70 460 120 320 112S100 80 -20 120Z', fill: 'url(#ce-aurora-2)', opacity: 0.5 }),
  ];
}

function horizonte() {
  return [
    s('path', { d: 'M0 252L46 214L80 230L128 192L176 236L214 222L262 250Z', fill: '#8DB6D2' }),
    s('path', { d: 'M440 252L486 206L520 224L568 180L612 214L652 198L720 240V252Z', fill: '#8DB6D2' }),
    s('path', { d: 'M110 252L168 204L206 226L240 214L300 252Z', fill: 'url(#ce-geleira)' }),
    s('path', { d: 'M168 204L180 214L172 216L190 224L206 226Z', fill: '#FFFFFF', opacity: 0.8 }),
    s('path', { d: 'M520 252L566 196L598 222L640 206L700 252Z', fill: 'url(#ce-geleira)' }),
    s('path', { d: 'M566 196L578 210L570 212L590 220L598 222Z', fill: '#FFFFFF', opacity: 0.8 }),
  ];
}

function mar() {
  return [
    s('rect', { y: 248, width: 720, height: 182, fill: 'url(#ce-mar)' }),
    s('path', { d: 'M0 250H720', stroke: '#DCEFFA', 'stroke-width': 2, opacity: 0.6 }),
    ...[[60, 274], [380, 268], [560, 300], [210, 330], [690, 330], [40, 400], [330, 404], [600, 396]].map(([x, y], k) =>
      s('path', { class: `onda onda-${k % 3}`, d: `M${x - 22} ${y}q11-6 22 0t22 0`, fill: 'none', stroke: '#CFE6F4', 'stroke-width': 1.8, 'stroke-linecap': 'round', opacity: 0.55 })),
    // iceberg à deriva com a placa dos próximos mundos
    s('g', { class: 'iceberg', transform: 'translate(384 236)' },
      s('path', { d: 'M-26 18L-14 -8L-2 -2L10 -18L26 18Z', fill: 'url(#ce-geleira)', stroke: '#0E2A40', 'stroke-width': 1.2, 'stroke-opacity': 0.35 }),
      s('path', { d: 'M-30 18H30L22 28H-22Z', fill: '#6E9FC0', opacity: 0.55 })),
  ];
}

function bloco(x, y, rx = 74) {
  return s('g', { transform: `translate(${x} ${y})` },
    s('ellipse', { cx: 0, cy: 22, rx: rx + 10, ry: 9, fill: '#0B2238', opacity: 0.22 }),
    s('path', { d: `M${-rx} 2v12a${rx} 20 0 0 0 ${rx * 2} 0v-12Z`, fill: 'url(#ce-gelo-lado)', stroke: '#0E2A40', 'stroke-width': 1.4, 'stroke-opacity': 0.5 }),
    s('ellipse', { cx: 0, cy: 2, rx, ry: 20, fill: 'url(#ce-gelo)', stroke: '#0E2A40', 'stroke-width': 1.4, 'stroke-opacity': 0.5 }),
    s('path', { d: `M${-rx + 14} 4q12 -8 26 -2M${rx - 40} 8q12 -6 24 -1`, fill: 'none', stroke: '#BBD7E8', 'stroke-width': 2, 'stroke-linecap': 'round' }));
}

// prédios das paradas, com a base em (0, 0); estado: 'feito' | 'livre' | 'travado'
const LUZ = { feito: '#FFD27A', livre: '#9DBBD0', travado: 'none' };
function predio(n, estado) {
  const T = { stroke: '#0E2A40', 'stroke-width': 1.6, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' };
  const neve = d => s('path', { d, fill: '#FFFFFF', stroke: '#0E2A40', 'stroke-width': 1.2, 'stroke-linejoin': 'round' });
  const jan = (x, y, w = 12, h = 12) => s('rect', { x, y, width: w, height: h, rx: 2, fill: LUZ[estado] === 'none' ? '#FFFFFF' : LUZ[estado], class: estado === 'feito' ? 'janela-acesa' : '' });
  let g;
  if (n === '01') g = s('g', T, // casa do orçamento
    s('rect', { x: 18, y: -66, width: 10, height: 18, fill: '#7A8FA0' }),
    s('path', { d: 'M-28 -2V-38H28V-2Z', fill: '#F3E3CB' }),
    s('path', { d: 'M-36 -36L0 -64L36 -36Z', fill: '#2F6690' }),
    neve('M-36 -36L0 -64L36 -36L30 -36Q24 -42 18 -38Q8 -46 0 -40Q-10 -46 -18 -38Q-26 -42 -30 -36Z'),
    s('path', { d: 'M-7 -2V-22H7V-2Z', fill: '#B36F12' }), jan(-23, -30), jan(11, -30));
  else if (n === '02') g = s('g', T, // cofre-iglu das metas
    s('path', { d: 'M-36 -2A36 34 0 0 1 36 -2Z', fill: '#F7FBFD' }),
    s('path', { d: 'M-34 -14H34M-28 -27H28M-16 -36H16M-18 -2V-14M6 -2V-14M-6 -14V-27M18 -14V-27M-2 -27V-36', fill: 'none', stroke: '#9FC2D9', 'stroke-width': 1.3 }),
    s('path', { d: 'M-12 -2V-14A12 12 0 0 1 12 -14V-2Z', fill: estado === 'feito' ? '#FFD27A' : '#3E6687' }),
    s('circle', { cx: 0, cy: -46, r: 10, fill: 'url(#pg-ambar)' }), s('path', { d: 'M-4 -46H4', stroke: '#8C5A0B', 'stroke-width': 2 }));
  else if (n === '03') g = s('g', T, // farol dos juros
    estado === 'feito' ? s('path', { class: 'farol-luz', d: 'M0 -70L90 -94V-46Z', fill: '#FFE7A8', stroke: 'none', opacity: 0.55 }) : null,
    s('path', { d: 'M-14 -2L-9 -62H9L14 -2Z', fill: '#FFFFFF' }),
    s('path', { d: 'M-12.6 -18L-11.4 -32H11.4L12.6 -18ZM-10.6 -44L-9.8 -56H9.8L10.6 -44Z', fill: '#E8A33D' }),
    s('rect', { x: -10, y: -76, width: 20, height: 14, rx: 2, fill: LUZ[estado] === 'none' ? '#FFFFFF' : (estado === 'feito' ? '#FFE7A8' : '#9DBBD0') }),
    s('path', { d: 'M-13 -76L0 -88L13 -76Z', fill: '#2F6690' }), s('path', { d: 'M-18 -62H18', 'stroke-width': 2.4 }),
    s('path', { d: 'M-4 -2V-12H4V-2Z', fill: '#2F6690' }));
  else if (n === '05') g = s('g', T, // barraca do mercado: toldo listrado, balcão e o peixe na balança
    s('path', { d: 'M-30 -2V-34H30V-2Z', fill: '#F3E3CB' }),
    s('path', { d: 'M-36 -34L-30 -50H30L36 -34Z', fill: '#FFFFFF' }),
    s('path', { d: 'M-24 -50L-28 -34M-12 -50L-13 -34M0 -50V-34M12 -50L13 -34M24 -50L28 -34', fill: 'none', stroke: '#B3412E', 'stroke-width': 5 }),
    s('path', { d: 'M-30 -14H30', 'stroke-width': 2.4 }),
    s('path', { d: 'M-20 -22q8 -7 16 0q-8 7 -16 0ZM-4 -22l6 -5v10Z', fill: '#9FC2D9' }),
    s('path', { d: 'M12 -30V-16M6 -24H18M6 -24l-3 6h6ZM18 -24l-3 6h6Z', fill: LUZ[estado] === 'none' ? '#FFFFFF' : '#FFD27A', 'stroke-width': 1.2 }));
  else if (n === '06') g = s('g', T, // escritório da cooperativa: frontão, colunas e o papel do acordo
    s('path', { d: 'M-32 -2V-40H32V-2Z', fill: '#F7FBFD' }),
    s('path', { d: 'M-38 -40L0 -60L38 -40Z', fill: '#2F6690' }),
    s('path', { d: 'M-22 -6V-36M-10 -6V-36M10 -6V-36M22 -6V-36', fill: 'none', stroke: '#9FC2D9', 'stroke-width': 3 }),
    s('path', { d: 'M-36 -2H36', 'stroke-width': 2.4 }),
    s('path', { d: 'M-6 -32H6V-16H-6Z', fill: LUZ[estado] === 'none' ? '#FFFFFF' : LUZ[estado] }), s('path', { d: 'M-3 -28H3M-3 -24H3M-3 -20H1', 'stroke-width': 1 }));
  else if (n === '07') g = s('g', T, // torre de vigia com o escudo
    s('path', { d: 'M-16 -2L-12 -64H12L16 -2Z', fill: '#F7FBFD' }),
    s('path', { d: 'M-18 -64H18V-72H-18Z', fill: '#2F6690' }), s('path', { d: 'M-18 -72v-6h6v6m6 0v-6h6v6m6 0v-6h6v6', fill: '#2F6690' }),
    s('path', { d: 'M0 -54l11 4v10c0 8 -5 13 -11 16c-6 -3 -11 -8 -11 -16v-10Z', fill: estado === 'feito' ? '#FFD27A' : '#E8A33D' }),
    s('path', { d: 'M-5 -40l4 4l7 -8', fill: 'none', stroke: '#0E2A40', 'stroke-width': 2 }),
    s('path', { d: 'M-4 -2V-14H4V-2Z', fill: '#2F6690' }));
  else if (n === '08') g = s('g', T, // casa dos três potes (reserva, metas, longo prazo)
    s('path', { d: 'M-32 -2V-36H32V-2Z', fill: '#F3E3CB' }),
    s('path', { d: 'M-36 -36A36 22 0 0 1 36 -36Z', fill: '#2F6690' }),
    neve('M-36 -36A36 22 0 0 1 36 -36Q28 -40 20 -37Q10 -42 0 -38Q-10 -42 -20 -37Q-28 -40 -36 -36Z'),
    ...[-20, 0, 20].map((x, k) => s('path', { d: `M${x - 7} -28h14v4q2 2 2 6v10h-18v-10q0 -4 2 -6Z`, fill: LUZ[estado] === 'none' ? '#FFFFFF' : ['#FFD27A', '#9FC2D9', '#8FE9D0'][k], 'stroke-width': 1.3 })));
  else if (n === '09') g = s('g', T, // bolsa do porto: o gráfico que sobe e desce na fachada
    s('path', { d: 'M-34 -2V-46H34V-2Z', fill: '#F7FBFD' }),
    s('path', { d: 'M-38 -46H38V-54H-38Z', fill: '#2F6690' }),
    s('path', { d: 'M-26 -10H26V-38H-26Z', fill: LUZ[estado] === 'none' ? '#FFFFFF' : '#14324A' }),
    s('path', { d: 'M-22 -16l9 -8l7 5l8 -12l6 4l8 -9', fill: 'none', stroke: estado === 'feito' ? '#8FE9D0' : '#9FC2D9', 'stroke-width': 2.4 }));
  else if (n === '10') g = s('g', T, // correio: a carta que chegou do Brasil
    s('path', { d: 'M-30 -2V-40H30V-2Z', fill: '#F3E3CB' }),
    s('path', { d: 'M-36 -40L0 -60L36 -40Z', fill: '#2E7D5B' }),
    neve('M-36 -40L0 -60L36 -40L30 -40Q22 -45 14 -42Q6 -48 0 -44Q-8 -48 -14 -42Q-22 -45 -30 -40Z'),
    s('path', { d: 'M-18 -32H8V-16H-18Z', fill: LUZ[estado] === 'none' ? '#FFFFFF' : '#FFD27A' }), s('path', { d: 'M-18 -32l13 9l13 -9', fill: 'none', 'stroke-width': 1.4 }),
    s('path', { d: 'M14 -2V-24H24V-2Z', fill: '#B36F12' }));
  else if (n === '11') g = s('g', T, // cais estrangeiro: guindaste e contêiner
    s('path', { d: 'M-30 -2V-20H10V-2Z', fill: '#E8A33D' }), s('path', { d: 'M-22 -4V-18M-14 -4V-18M-6 -4V-18M2 -4V-18', fill: 'none', 'stroke-width': 1.2 }),
    s('path', { d: 'M20 -2V-72M20 -72H-24M20 -62L4 -72M20 -52L-6 -72', fill: 'none', stroke: '#2F6690', 'stroke-width': 3 }),
    s('path', { d: 'M-18 -72V-46', fill: 'none', 'stroke-width': 1.4 }),
    s('path', { d: 'M-24 -46H-12V-38H-24Z', fill: LUZ[estado] === 'none' ? '#FFFFFF' : '#FFD27A' }));
  else if (n === '12') g = s('g', T, // prefeitura com o relógio (impostos e vigência)
    s('path', { d: 'M-34 -2V-36H34V-2Z', fill: '#F7FBFD' }),
    s('path', { d: 'M-12 -36V-62H12V-36Z', fill: '#F3E3CB' }), s('path', { d: 'M-16 -62L0 -74L16 -62Z', fill: '#2F6690' }),
    s('circle', { cx: 0, cy: -50, r: 7, fill: LUZ[estado] === 'none' ? '#FFFFFF' : '#FFD27A' }), s('path', { d: 'M0 -50V-55M0 -50h4', 'stroke-width': 1.4 }),
    jan(-28, -28), jan(16, -28), s('path', { d: 'M-6 -2V-20H6V-2Z', fill: '#B36F12' }));
  else if (n === '13') g = s('g', T, // chalé à beira-mar, com o banco da varanda
    s('path', { d: 'M-26 -2V-34H26V-2Z', fill: '#F3E3CB' }),
    s('path', { d: 'M-34 -32L0 -58L34 -32Z', fill: '#B36F12' }),
    neve('M-34 -32L0 -58L34 -32L28 -32Q20 -37 12 -34Q4 -40 -4 -35Q-12 -40 -20 -34Q-26 -37 -28 -32Z'),
    s('circle', { cx: 0, cy: -22, r: 7, fill: LUZ[estado] === 'none' ? '#FFFFFF' : LUZ[estado] }),
    s('path', { d: 'M30 -2V-12H48V-2M30 -12V-20', fill: 'none', stroke: '#7A5230', 'stroke-width': 2.4 }));
  else if (n === '14') g = s('g', T, // sala do conselho: sino, bandeira e o plano pregado na porta
    s('path', { d: 'M-34 -2V-38H34V-2Z', fill: '#F7FBFD' }),
    s('path', { d: 'M-38 -38L0 -56L38 -38Z', fill: '#2F6690' }),
    s('path', { d: 'M-8 -56V-72H8V-56Z', fill: '#F3E3CB' }), s('path', { d: 'M-4 -60a4 5 0 0 1 8 0Z', fill: '#E8A33D' }),
    jan(-26, -30), jan(14, -30),
    s('path', { d: 'M-8 -2V-24H8V-2Z', fill: '#B36F12' }), s('path', { d: 'M-5 -20H5V-12H-5Z', fill: LUZ[estado] === 'none' ? '#FFFFFF' : '#FFE7A8', 'stroke-width': 1 }));
  else g = s('g', T, // loja do crédito
    s('path', { d: 'M-30 -2V-40H30V-2Z', fill: '#F3E3CB' }),
    s('path', { d: 'M-34 -40H34V-52H-34Z', fill: '#2F6690' }),
    neve('M-36 -52H36Q32 -58 24 -55Q16 -60 6 -55Q-4 -60 -14 -55Q-24 -60 -36 -52Z'),
    s('path', { d: 'M-34 -40L-30 -30H30L34 -40Z', fill: '#FFFFFF' }),
    s('path', { d: 'M-30 -30q5 6 10 0q5 6 10 0q5 6 10 0q5 6 10 0q5 6 10 0q5 6 10 0M-24 -40l-2 10M-12 -40l-1 10M0 -40v10M12 -40l1 10M24 -40l2 10', fill: 'none', stroke: '#E8A33D', 'stroke-width': 3 }),
    jan(-24, -24, 20, 14), s('path', { d: 'M8 -2V-24H22V-2Z', fill: '#B36F12' }));
  g.classList.add('predio', `predio-${estado}`);
  const extras = [];
  if (estado === 'feito') extras.push(s('g', { class: 'bandeira', transform: 'translate(30 -60)' },
    s('path', { d: 'M0 0V-26', stroke: '#0E2A40', 'stroke-width': 1.6 }),
    s('path', { d: 'M0 -26L16 -21L0 -16Z', fill: '#E8A33D', stroke: '#0E2A40', 'stroke-width': 1.2, 'stroke-linejoin': 'round' })));
  if (n === '01' && estado !== 'travado') extras.push(...[0, 1, 2].map(k => s('circle', { class: `fumaca fumaca-${k}`, cx: 23, cy: -70, r: 5 - k, fill: '#FFFFFF', opacity: 0.7 })));
  return s('g', {}, g, ...extras);
}

function placa(x, y, rotulo, sub, feito) {
  return s('g', { transform: `translate(${x} ${y + 44})`, class: 'placa' },
    s('rect', { x: -56, y: -14, width: 112, height: 34, rx: 10, fill: '#FFFFFF', opacity: 0.94, stroke: '#0E2A40', 'stroke-opacity': 0.25 }),
    s('text', { y: 1, 'text-anchor': 'middle', class: 'mapa-rot' }, rotulo),
    s('text', { y: 15, 'text-anchor': 'middle', class: 'mapa-sub' }, sub),
    feito ? s('g', { transform: 'translate(52 -12)' }, s('circle', { r: 10, fill: '#2E7D5B', stroke: '#FFFFFF', 'stroke-width': 2 }), s('path', { d: 'M-4 0l3 3l5-6', fill: 'none', stroke: '#FFFFFF', 'stroke-width': 2.2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' })) : null);
}

function pedrinhas([x1, y1], [x2, y2], acesa) {
  const n = 5, out = [];
  for (let i = 1; i <= n; i++) {
    const t = i / (n + 1);
    const x = x1 + (x2 - x1) * t, y = y1 + (y2 - y1) * t + 26 - Math.sin(t * Math.PI) * 18;
    out.push(s('ellipse', { cx: x.toFixed(1), cy: y.toFixed(1), rx: 9, ry: 3.6, fill: acesa ? '#FFE3A6' : '#EAF4FA', stroke: '#0E2A40', 'stroke-width': 1, 'stroke-opacity': 0.4, class: acesa ? 'pedra-acesa' : '' }));
  }
  return out;
}

// mundos: lista do conteúdo (C.mundos); feitos(m) = missões concluídas no mundo; atos: C.atos (mundos de cada ato).
// Mostra o ato onde está a próxima missão (o último, com tudo concluído). Devolve também o ato mostrado.
export function cenaPorto(todos, feitos, falarAoChegar = false, atos = []) {
  const svg = s('svg', { viewBox: '0 0 720 430', preserveAspectRatio: 'xMidYMax meet', class: 'cena-porto', 'aria-hidden': 'true', focusable: 'false' }, defs(), ...ceu(), ...horizonte(), ...mar());
  const proxGlobal = todos.find(m => feitos(m) !== m.missoes.length) || todos[todos.length - 1];
  const ato = atos.find(a => a.mundos.includes(proxGlobal.numero)) || null;
  const mundos = (ato ? todos.filter(m => ato.mundos.includes(m.numero)) : todos).slice(0, 4);
  const posicoes = mundos.length <= 2 ? POS2 : POS;
  const estados = mundos.map(m => feitos(m) === m.missoes.length ? 'feito' : null);
  const prox = estados.findIndex(e => !e);
  mundos.forEach((m, k) => { if (!estados[k]) estados[k] = k === prox ? 'livre' : 'travado'; });

  // trilha de pedrinhas de gelo entre as paradas (acesa até onde você já chegou)
  for (let k = 0; k < mundos.length - 1; k++) svg.append(...pedrinhas(posicoes[k], posicoes[k + 1], estados[k] === 'feito'));

  mundos.forEach((m, k) => {
    const [x, y] = posicoes[k];
    svg.append(bloco(x, y));
    if (k === prox) svg.append(s('ellipse', { class: 'aqui', cx: x, cy: y + 4, rx: 82, ry: 25, fill: 'none', stroke: '#F2B54E', 'stroke-width': 3 }));
    const p = predio(m.numero, estados[k]);
    p.setAttribute('transform', `translate(${x + 18} ${y + 4})`);
    svg.append(p, placa(x, y, `${m.numero} · ${m.nome}`, `${feitos(m)}/${m.missoes.length}`, estados[k] === 'feito'));
  });

  // o Penguin na parada da próxima missão (ou na última, com tudo concluído)
  const k = prox >= 0 ? prox : mundos.length - 1;
  const [px, py] = posicoes[k];
  const ave = mascoteAnimado({ tamanho: 'cena', chegar: true });
  ave.el.setAttribute('x', px - 132); ave.el.setAttribute('y', py - 116);
  ave.el.setAttribute('width', 140); ave.el.setAttribute('height', 122);
  svg.append(ave.el);
  if (falarAoChegar) setTimeout(() => ave.falar(2200), 900);

  // neve caindo (desliga com "reduzir movimento")
  svg.append(s('g', { class: 'neve' }, ...Array.from({ length: 26 }, (_, i) =>
    s('circle', { class: `floco floco-${i % 5}`, cx: (i * 53 + 17) % 720, cy: -10 - (i * 37) % 120, r: 1.4 + (i % 3) * 0.8, fill: '#FFFFFF', opacity: 0.85 }))));
  return { svg, ave, ato };
}
