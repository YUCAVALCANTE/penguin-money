/* Penguin.money · página da ementa
   Troca de idioma (PT/EN) com a mesma chave do hub e dos jogos: o idioma acompanha a pessoa. */
(function () {
  'use strict';
  var CHAVE = 'code-fauna-idioma';
  var doc = document.documentElement;
  var TEXTOS = {
    pt: { titulo: 'Educação financeira grátis, do zero: ementa · Penguin.money',
          descricao: 'Curso de educação financeira grátis e do zero, jogando: orçamento, metas, reserva, juros, crédito, inflação, dívidas e investimentos. 14 mundos.',
          troca: 'Switch to English', rotulo: 'EN' },
    en: { titulo: 'Free personal finance course, from zero: syllabus · Penguin.money',
          descricao: 'A free personal finance course from zero, by playing: budgeting, goals, emergency fund, interest, credit, inflation, debt, investing and taxes. 14 worlds.',
          troca: 'Mudar para português', rotulo: 'PT' }
  };
  function ler() { try { return localStorage.getItem(CHAVE); } catch (e) { return null; } }
  function guardar(v) { try { localStorage.setItem(CHAVE, v); } catch (e) { /* modo privado */ } }
  var b = document.getElementById('b-idioma');
  var atual = 'pt';

  function aplicar(lang) {
    atual = lang;
    var T = TEXTOS[lang];
    doc.lang = lang === 'en' ? 'en' : 'pt-BR';
    document.querySelectorAll('[data-' + lang + ']').forEach(function (el) { el.textContent = el.getAttribute('data-' + lang); });
    document.querySelectorAll('[data-' + lang + '-aria-label]').forEach(function (el) { el.setAttribute('aria-label', el.getAttribute('data-' + lang + '-aria-label')); });
    document.querySelectorAll('[data-href-en]').forEach(function (a) {
      if (!a.hasAttribute('data-href-pt')) a.setAttribute('data-href-pt', a.getAttribute('href'));
      a.setAttribute('href', a.getAttribute('data-href-' + lang));
    });
    document.title = T.titulo;
    var md = document.querySelector('meta[name="description"]');
    if (md) md.setAttribute('content', T.descricao);
    b.textContent = T.rotulo;
    b.setAttribute('aria-label', T.rotulo + ': ' + T.troca);
    b.setAttribute('lang', lang === 'en' ? 'pt-BR' : 'en');
  }

  b.addEventListener('click', function () { var novo = atual === 'en' ? 'pt' : 'en'; guardar(novo); aplicar(novo); });

  var pedido = new URLSearchParams(location.search).get('lang');
  var salvo = ler();
  var nav = (navigator.language || 'pt').toLowerCase();
  var inicial = pedido === 'en' || pedido === 'pt' ? pedido : (salvo === 'en' || salvo === 'pt' ? salvo : (nav.indexOf('pt') === 0 ? 'pt' : 'en'));
  if (inicial !== 'pt') aplicar(inicial); else aplicar('pt');
})();
