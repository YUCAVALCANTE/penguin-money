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

// notas: [frequência em Hz, início em s, duração em s]
function tocar(notas, { tipo = 'sine', volume = 0.07 } = {}) {
  const a = audio();
  if (!a) return;
  const t0 = a.currentTime + 0.01;
  for (const [freq, ini, dur] of notas) {
    const o = a.createOscillator(), g = a.createGain();
    o.type = tipo;
    o.frequency.setValueAtTime(freq, t0 + ini);
    g.gain.setValueAtTime(0.0001, t0 + ini);
    g.gain.exponentialRampToValueAtTime(volume, t0 + ini + 0.015);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + ini + dur);
    o.connect(g).connect(a.destination);
    o.start(t0 + ini);
    o.stop(t0 + ini + dur + 0.02);
  }
}

export const som = {
  acerto: () => tocar([[660, 0, 0.12], [880, 0.09, 0.18]]),
  erro: () => tocar([[330, 0, 0.14], [262, 0.1, 0.2]], { tipo: 'triangle', volume: 0.05 }),
  moeda: () => tocar([[1320, 0, 0.06], [1760, 0.05, 0.12]], { tipo: 'square', volume: 0.025 }),
  meta: () => tocar([[523, 0, 0.1], [659, 0.08, 0.1], [784, 0.16, 0.2]]),
  vitoria: () => tocar([[523, 0, 0.12], [659, 0.1, 0.12], [784, 0.2, 0.12], [1047, 0.3, 0.35]]),
  conquista: () => tocar([[784, 0, 0.1], [988, 0.08, 0.1], [1175, 0.16, 0.1], [1568, 0.24, 0.3]], { volume: 0.06 }),
};
