// Penguin.money: tela focada das lições, missões e do diagnóstico (o mesmo jeito do Coral.py e do Silk.web):
// topo com "fechar", trilha e contador; barra de progresso; conteúdo no centro; botão principal fixo embaixo.
import { gestoDeEspera } from './espera.js';
import { L } from './i18n.js';
import { h, limpar } from './ui.js';
import { mascoteAnimado } from './mascote.js';

export function abrirFoco(raiz, { trilha, contador, fechar = '#/' }) {
  document.body.classList.add('em-foco');
  const barra = h('div', { class: 'foco-barra-int' });
  const corpo = h('div', { class: 'foco-corpo' });
  const rodape = h('div', { class: 'foco-rodape-int' });
  const cont = h('p', { class: 'foco-contador' }, contador || '');
  const ave = mascoteAnimado({ tamanho: 'mini', classe: 'ave-companheiro', chegar: true });
  const companheiro = h('div', { class: 'foco-companheiro', 'aria-hidden': 'true' }, ave.el, h('span', { class: 'companheiro-gelo' }));
  limpar(raiz).append(h('div', { class: 'foco' },
    h('header', { class: 'foco-topo' },
      h('a', { class: 'foco-fechar', href: fechar, 'aria-label': L('Fechar e voltar ao início', 'Close and go back home') }, h('span', { 'aria-hidden': 'true' }, '×')),
      h('a', { class: 'voltar-cf foco-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '<'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
      h('p', { class: 'foco-trilha' }, h('b', {}, 'Penguin.money'), h('span', { 'aria-hidden': 'true' }, ' / '), h('span', { class: 'visualmente-oculto' }, ' · '), trilha || ''),
      cont),
    h('div', { class: 'foco-barra', role: 'progressbar', 'aria-label': L('Progresso', 'Progress'), 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': '0' }, barra),
    h('div', { class: 'foco-conteudo' }, corpo),
    // embaixo da lição, onde sobrava espaço vazio: o porto ao longe
    h('div', { class: 'foco-paisagem', 'aria-hidden': 'true' }, h('img', { src: 'img/cenas/porto.webp', alt: '', draggable: 'false' })),
    h('footer', { class: 'foco-rodape' },
      // o Penguin acompanha a lição em cima do seu bloco de gelo e reage aos acertos e erros (decorativo)
      companheiro,
      rodape)));
  gestoDeEspera(companheiro, () => true, () => { ave.reagir('feliz'); ave.falar(); }); // dá um oi para quem fica parado
  const caixaBarra = barra.parentElement;
  return {
    corpo, rodape,
    progresso(frac) {
      const p = Math.max(0, Math.min(1, frac));
      barra.style.width = `${(p * 100).toFixed(1)}%`;
      caixaBarra.setAttribute('aria-valuenow', String(Math.round(p * 100)));
    },
    contador(txt) { cont.textContent = txt; },
  };
}

export function fecharFoco() { document.body.classList.remove('em-foco'); }
