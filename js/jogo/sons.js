// Penguin.money: sons curtos sintetizados com Web Audio (nenhum arquivo baixado).
// Ligados por padrão, desligáveis em Ajustes (salvo no aparelho). Só tocam depois de um toque ou clique,
// como os navegadores exigem, e nunca carregam informação que não esteja também na tela.
import * as E from './estado.js';

let ctx = null;
function audio() {
  if (E.estado().ajustes.sons === false) return null;
  const AC = window.AudioContext || window.webkitAudioContext;
  if (!AC) return null;
  if (!ctx) { try { ctx = new AC(); } catch { return null; } }
  if (ctx.state === 'suspended') ctx.resume().catch(() => {});
  return ctx;
}

// Timbre de gelo: cada nota é um sino curto (fundamental + parcial agudo inarmônico que some mais rápido),
// como bater de leve num bloco de gelo ou num copo gelado. notas: [frequência em Hz, início em s, duração em s]
function tocar(notas, { tipo = 'sine', volume = 0.07, brilho = 0.35 } = {}) {
  const a = audio();
  if (!a) return;
  const t0 = a.currentTime + 0.01;
  for (const [freq, ini, dur] of notas) {
    for (const [mult, vol, d, forma] of [[1, volume, dur, tipo], [2.76, volume * brilho, dur * 0.45, 'sine'], [5.4, volume * brilho * 0.4, dur * 0.25, 'sine']]) {
      if (!vol) continue;
      const o = a.createOscillator(), g = a.createGain();
      o.type = forma;
      o.frequency.setValueAtTime(freq * mult, t0 + ini);
      g.gain.setValueAtTime(0.0001, t0 + ini);
      g.gain.exponentialRampToValueAtTime(vol, t0 + ini + 0.006);
      g.gain.exponentialRampToValueAtTime(0.0001, t0 + ini + d);
      o.connect(g).connect(a.destination);
      o.start(t0 + ini);
      o.stop(t0 + ini + d + 0.02);
    }
  }
}

export const som = {
  acerto: () => tocar([[1046, 0, 0.35], [1568, 0.08, 0.5]]),
  erro: () => tocar([[392, 0, 0.22], [311, 0.09, 0.3]], { tipo: 'triangle', volume: 0.045, brilho: 0.1 }),
  moeda: () => tocar([[1760, 0, 0.18], [2349, 0.05, 0.3]], { volume: 0.04 }),
  meta: () => tocar([[784, 0, 0.3], [988, 0.08, 0.3], [1175, 0.16, 0.5]]),
  vitoria: () => tocar([[784, 0, 0.35], [988, 0.1, 0.35], [1175, 0.2, 0.35], [1568, 0.3, 0.8], [2093, 0.42, 0.7]], { volume: 0.06 }),
  conquista: () => tocar([[1175, 0, 0.3], [1480, 0.08, 0.3], [1760, 0.16, 0.3], [2349, 0.24, 0.8]], { volume: 0.05 }),
};
