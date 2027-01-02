// Penguin.money: entrada do jogo. Carrega o conteúdo, aplica os ajustes e troca de tela pelo endereço:
// #/ (início: cena, jornada e os 14 mundos), #/diagnostico, #/diario, #/revisao, #/certificado,
// #/licao/<missao> e #/missao/<missao> (tela focada). #/mapa e #/antes, de versões antigas, abrem o início.
import { recado } from './cuidados.js';
import { nomeDoMundo, nomeDoAto } from './nomes.js';
import { t, tx, L, setLang, getLang } from './i18n.js';
import { h, s, anunciar, limpar, retrato, rico, retorno, icone, cliqueSeparado } from './ui.js';
import { cenaPorto, pinturaMundo } from './cena.js';
import { mascoteAnimado, retratoVivo, reagirTodos } from './mascote.js';
import { vozDoBicho, ligarVoz, vozLigada } from './voz.js';
import { andarNoMapa } from './caminho.js';
import { abrirFoco, fecharFoco } from './foco.js';
import { xpTotal, nivelAtual, sequencia, liberada, proxima, feita } from './jornada.js';
import * as E from './estado.js';
import { mostrarLicao, abrirMissao } from './motor.js';
import { nivel, xp, calibracao } from './logica.js';
import { cartaoRevisao, telaRevisao } from './revisao.js';
import { secaoConquistas } from './conquistas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';
import { iniciarMetricas } from './metricas.js';
import { telaCertificado, cursoCompleto } from './certificado.js';
import { ordemNaTela } from './ordem.js';

const raiz = document.getElementById('app');
const CHAVE_IDIOMA = 'code-fauna-idioma'; // a mesma da ementa e do hub: o idioma acompanha a pessoa
let C = null, encerrarTela = null;

async function carregarConteudo() {
  const base = new URL('../../conteudo/', import.meta.url);
  const j = await (await fetch(new URL('mundos.json', base))).json();
  const ids = j.mundos.flatMap(m => m.missoes);
  const missoes = Object.fromEntries(await Promise.all(ids.map(async id => [id, await (await fetch(new URL(`missoes/${id}.json`, base))).json()])));
  return { mundos: j.mundos, missoes, ordem: ids, atos: j.atos, futuros: j.futuros };
}

document.addEventListener('click', e => { if (e.target.closest?.('.mascote-vivo')) { reagirTodos('feliz'); vozDoBicho(); } });
function aplicarAjustes() {
  const a = E.estado().ajustes;
  const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;
  ligarVoz(a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('alto-contraste', !!a.contraste);
  document.documentElement.classList.toggle('sem-movimento', a.animacoes === false || (a.animacoes == null && reduz));
}

function idiomaInicial() {
  const url = new URLSearchParams(location.search).get('lang');
  if (url === 'pt' || url === 'en') return url;
  const a = E.estado().ajustes.idioma;
  if (a) return a;
  try { const v = localStorage.getItem(CHAVE_IDIOMA); if (v === 'pt' || v === 'en') return v; } catch { /* sem armazenamento */ }
  return /^pt/i.test(navigator.language || '') ? 'pt' : 'en';
}

function trocarIdioma(l) {
  setLang(l);
  E.ajustar('idioma', l);
  try { localStorage.setItem(CHAVE_IDIOMA, l); } catch { /* sem armazenamento */ }
  montarTopo();
  rota();
}

// ---------- topo ----------
function montarTopo() {
  const topo = document.getElementById('topo');
  limpar(topo).append(h('div', { class: 'envelope topo-linha' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '<'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/' }, retrato('penguin', 'marca-icone'), h('span', {}, 'Penguin', h('b', {}, '.money'))),
    h('nav', { class: 'menu', 'aria-label': L('Jogo', 'Game') },
      [['#/', 'inicio', L('Início', 'Home')], ['#/diario', 'caderno', t('diario')], ['#/revisao', 'revisao', L('Revisão', 'Review')]]
        .map(([href, ico, rot]) => h('a', { href }, h('span', { class: `ico-menu ico-${ico}`, 'aria-hidden': 'true' }), h('span', {}, rot)))),
    h('div', { class: 'controles' },
      botaoConta(),
      h('button', { class: 'botao-icone btn-ajustes', type: 'button', 'aria-label': t('ajustes'), title: t('ajustes'), onclick: abrirAjustes },
        h('span', { class: 'ico-topo ico-ajustes', 'aria-hidden': 'true' }), h('span', { class: 'rot-topo' }, t('ajustes'))),
      h('div', { class: 'idioma', role: 'group', 'aria-label': 'Idioma / Language' },
        ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => trocarIdioma(l) }, l.toUpperCase()))))));
  marcarMenu();
}
function marcarMenu() {
  const tela = (location.hash.match(/^#\/([\w-]+)/) || [])[1] || '';
  const alvo = ['', 'inicio', 'mapa', 'antes'].includes(tela) ? '#/' : `#/${tela}`;
  document.querySelectorAll('.menu a').forEach(a => a.toggleAttribute('aria-current', a.getAttribute('href') === alvo));
}

function abrirAjustes() {
  const a = E.estado().ajustes;
  const voltar = document.activeElement;
  const caixa = (rotulo, valor, aoMudar) => h('label', { class: 'ajuste' },
    h('input', { type: 'checkbox', checked: valor, onchange: e => { aoMudar(e.target.checked); aplicarAjustes(); } }), h('span', {}, rotulo));
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { class: 'btn perigo mini', type: 'button', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagarProgresso'));
  const fechar = () => { dlg.close(); dlg.remove(); voltar?.focus?.(); };
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('fechar'), onclick: () => fechar() }, icone('fechar'))),
    caixa(L('Sons do jogo', 'Game sounds'), a.sons !== false, v => { E.ajustar('somBicho', vozLigada()); E.ajustar('sons', v); }),
    caixa(L('Som do bicho', 'Animal sounds'), vozLigada(), v => { E.ajustar('somBicho', v); if (v) { ligarVoz(true); vozDoBicho(); } }),
    caixa(t('textoMaior'), !!a.textoMaior, v => E.ajustar('textoMaior', v)),
    caixa(t('contraste'), !!a.contraste, v => E.ajustar('contraste', v)),
    caixa(t('animacoes'), !document.documentElement.classList.contains('sem-movimento'), v => E.ajustar('animacoes', v)),
    caixa(L('Métricas anônimas', 'Anonymous metrics'), a.metricas !== false, v => E.ajustar('metricas', v)),
    h('p', { class: 'small aj-nota' }, L('Contam, sem nome nem conta, em que etapa as pessoas param e que erro mais confunde, para melhorar as missões. Nada do que você digita é enviado, nem valores do orçamento. Com “Não rastrear” ligado no navegador, nada sai.', 'They count, with no name or account, where people stop and which mistake confuses most, to improve the missions. Nothing you type is sent, not even budget amounts. With “Do Not Track” on in your browser, nothing is sent.')),
    h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

// ---------- telas ----------
const EMENTA = new URL('../../ementa/', import.meta.url).href;

function destinoMissao(id) {
  const st = E.estado();
  return st.licoes[id] || st.missoes[id] ? `#/missao/${id}` : `#/licao/${id}`;
}

function statusMissao(id) {
  const st = E.estado();
  const r = st.missoes[id];
  const total = C.missoes[id].etapas.length;
  if (r?.concluida) return { classe: 'concluida', texto: `${t('concluida')} · ${t(`nivel${nivel(r, total) || 1}`)}`, icone: 'visto' };
  if (!liberada(C, st, id)) return { classe: 'travada', texto: L('Conclua a missão anterior', 'Finish the previous mission'), icone: 'cadeado' };
  if (r?.pulada && !(r.passo > 0)) return { classe: 'pulada', texto: L('Você já sabe · pode jogar quando quiser', 'You already know it · play any time'), icone: 'visto' };
  if (r && (r.passo > 0 || Object.keys(r.etapas || {}).length)) return { classe: 'andamento', texto: t('emAndamento'), icone: 'seguir' };
  return { classe: 'nova', texto: t('nova'), icone: 'seguir' };
}

// Instrumento polar do painel: mostrador redondo (decorativo) + número e rótulo em texto
function instrumento(tipo, frac, valor, rotulo, nota) {
  const f = Math.max(0, Math.min(1, frac || 0));
  const R = 22, C2 = 2 * Math.PI * R;
  const arco = s('circle', { cx: 28, cy: 28, r: R, fill: 'none', class: 'inst-arco', 'stroke-width': 5, 'stroke-linecap': 'round', 'stroke-dasharray': `${(C2 * 0.75 * f).toFixed(1)} ${C2.toFixed(1)}`, transform: 'rotate(135 28 28)' });
  const fundo = s('circle', { cx: 28, cy: 28, r: R, fill: 'none', class: 'inst-trilho', 'stroke-width': 5, 'stroke-linecap': 'round', 'stroke-dasharray': `${(C2 * 0.75).toFixed(1)} ${C2.toFixed(1)}`, transform: 'rotate(135 28 28)' });
  let miolo;
  if (tipo === 'xp') { const ang = -135 + 270 * f; miolo = s('g', {}, s('path', { class: 'inst-agulha', d: 'M28 28L28 12', transform: `rotate(${ang.toFixed(1)} 28 28)` }), s('circle', { cx: 28, cy: 28, r: 3.5, class: 'inst-eixo' })); }
  else if (tipo === 'bussola') miolo = s('g', { class: 'inst-rosa' }, s('path', { d: 'M28 13L32 28L28 43L24 28Z', class: 'inst-norte' }), s('path', { d: 'M13 28L28 24L43 28L28 32Z', class: 'inst-leste' }), s('circle', { cx: 28, cy: 28, r: 2.5, class: 'inst-eixo' }));
  else miolo = s('g', {}, s('path', { d: 'M23 16a5 5 0 0 1 10 0', class: 'inst-metal' }), s('path', { d: 'M22 20q6-4 12 0v16q-6 4-12 0Z', class: 'inst-vidro' }), s('path', { class: `inst-chama ${f > 0 ? 'acesa' : ''}`, d: 'M28 22c3 4 4 6 4 8a4 4 0 0 1-8 0c0-2 1-4 4-8Z' }), s('path', { d: 'M21 19h14M21 37h14M24 40h8', class: 'inst-metal' }));
  return h('div', { class: `instrumento inst-${tipo}` },
    s('svg', { viewBox: '0 0 56 56', class: 'inst-mostrador', 'aria-hidden': 'true', focusable: 'false' }, s('circle', { cx: 28, cy: 28, r: 27, class: 'inst-caixa' }), fundo, arco, miolo),
    h('p', { class: 'inst-texto' }, h('b', { class: 'inst-valor' }, valor), ' ', h('span', { class: 'inst-rot' }, rotulo), h('span', { class: 'inst-nota' }, nota)));
}

const minutos = def => 6 + def.etapas.length * 4 + 4; // lição curta + etapas + caso novo

function telaInicio() {
  const st = E.estado();
  const id = proxima(C, st);
  const total = xpTotal(st);
  const nv = nivelAtual(total);
  const concluidas = C.ordem.filter(x => st.missoes[x]?.concluida).length;
  const seq = sequencia(st.dias, E.hoje());
  const primeiraVez = !Object.keys(st.missoes).length && !Object.keys(st.licoes).length;
  const def = id ? C.missoes[id] : null;
  const mundo = def ? C.mundos.find(m => m.missoes.includes(id)) : null;
  const faltam = mundo ? mundo.missoes.filter(x => !feita(st, x)).length : 0;

  let fala;
  if (!def) fala = L('Você concluiu os 14 mundos e entregou o plano de 12 meses! O certificado está pronto. Volte à revisão de vez em quando e reveja o plano quando a vida mudar.', 'You completed all 14 worlds and delivered the 12-month plan! Your certificate is ready. Come back to the review now and then, and revisit the plan when life changes.');
  else if (primeiraVez) fala = L('Oi! Eu sou o Penguin. Acabei de chegar a Porto Austral e meu primeiro salário caiu hoje. Me ajuda a fazer esse dinheiro render? Aqui a gente aprende fazendo: você prevê, testa e vê se acertou.', 'Hi! I\'m Penguin. I\'ve just arrived in Porto Austral and my first paycheck landed today. Will you help me make this money work? Here we learn by doing: you predict, test and see if you were right.');
  else fala = faltam > 1 ? L(`Faltam ${faltam} missões para fechar o mundo ${mundo.numero}.`, `${faltam} missions left to close world ${mundo.numero}.`) : L(`Última missão do mundo ${mundo.numero}. Vamos?`, `Last mission of world ${mundo.numero}. Shall we?`);

  const ave = retratoVivo('inicio-ave');
  const botao = def
    ? h('a', { class: 'btn primario btn-jornada', href: destinoMissao(id), onclick: () => E.marcarAntes() }, icone('seguir'), primeiraVez ? L('Começar a jornada', 'Start the journey') : L('Continuar a jornada', 'Continue the journey'))
    : h('a', { class: 'btn primario btn-jornada', href: '#/certificado' }, L('Ver o certificado', 'See the certificate'));
  const fracNivel = nv.prox ? (total - nv.base) / (nv.prox - nv.base) : 1;

  const painel = h('section', { class: 'painel-jornada', 'aria-labelledby': 'jornada-t' },
    h('div', { class: 'jornada-fala' }, ave,
      h('div', { class: 'jornada-balao' },
        def ? h('p', { class: 'sobre' }, `${t('mundo', { n: mundo.numero })} · `, nomeDoMundo(mundo.nome)) : null,
        def ? h('p', { class: 'jornada-tempo' }, primeiraVez ? L(`1ª pergunta em 1 min · missão de uns ${minutos(def)} min`, `1st question in 1 min · about ${minutos(def)} min in all`) : L(`Uns ${minutos(def)} minutos`, `About ${minutos(def)} minutes`)) : h('p', { class: 'sobre' }, L('Jornada concluída', 'Journey complete')),
        h('h2', { id: 'jornada-t' }, def ? tx(def.titulo) : L('Os 14 mundos concluídos', 'All 14 worlds completed')),
        h('p', {}, fala))),
    botao,
    h('div', { class: 'nivel-linha' }, h('span', { class: 'nivel-pilula' }, L(`Nível ${nv.numero}`, `Level ${nv.numero}`)), h('b', {}, nv.nome)),
    h('div', { class: 'barra-nivel', role: 'progressbar', 'aria-label': L('Progresso até o próximo nível', 'Progress to the next level'), 'aria-valuemin': '0', 'aria-valuemax': '100', 'aria-valuenow': String(Math.round(fracNivel * 100)) }, h('span', { class: 'barra-nivel-int', 'data-frac': fracNivel.toFixed(3) })),
    // instrumentos polares: XP (manômetro), missões (bússola) e sequência (lampião)
    h('div', { class: 'placar instrumentos' },
      instrumento('xp', fracNivel, nv.prox ? `${total}/${nv.prox}` : String(total), 'XP', nv.prox ? L(`próximo: ${nv.proxNome}`, `next: ${nv.proxNome}`) : L('nível máximo', 'top level')),
      instrumento('bussola', concluidas / C.ordem.length, `${concluidas}/${C.ordem.length}`, L('missões', 'missions'), L('no mapa', 'on the map')),
      instrumento('lampiao', Math.min(seq, 7) / 7, String(seq), seq === 1 ? L('dia seguido', 'day in a row') : L('dias seguidos', 'days in a row'), L('chama acesa', 'flame lit'))),
    h('div', { class: 'jornada-botoes' },
      def ? h('a', { class: 'btn alt', href: '#/diagnostico' }, L('Já sei um pouco: diagnóstico', 'I know a bit: diagnostic')) : null,
      h('a', { class: 'btn alt', href: '#/diario' }, t('diario')),
      h('a', { class: 'btn alt', href: '#/revisao' }, L('Revisão', 'Review')),
      cursoCompleto(C) && def ? h('a', { class: 'btn alt', href: '#/certificado' }, L('Certificado', 'Certificate')) : null));

  const feitosMundo = m => m.missoes.filter(x => st.missoes[x]?.concluida).length;
  const { svg: cenaSvg, ato: atoCena } = cenaPorto(C.mundos, feitosMundo, primeiraVez, C.atos || []);
  const nFeitos = C.mundos.filter(m => feitosMundo(m) === m.missoes.length).length;
  const cena = h('figure', { class: 'cena-reserva' },
    h('div', { class: 'cena-moldura' }, cenaSvg),
    h('figcaption', {}, h('b', {}, 'Porto Austral'), atoCena ? ` · ${tx(atoCena.no)} (${atoCena.mundos[0]}–${atoCena.mundos.at(-1)})` : '', ' · ', L(`${nFeitos} de 14 mundos concluídos`, `${nFeitos} of 14 worlds completed`)));

  const jogaveis = Object.fromEntries(C.mundos.map(m => [m.numero, m]));
  const futuros = Object.fromEntries((C.futuros || []).map(m => [m.numero, m]));
  const blocoMundo = numero => {
    const m = jogaveis[numero];
    if (!m) {
      const f = futuros[numero];
      return h('li', { class: 'mundo mundo-futuro' },
        h('div', { class: 'mundo-cab' }, h('span', { class: 'mundo-num' }, numero),
          h('div', {}, h('h3', {}, nomeDoMundo(f.nome), icone('cadeado', 'cadeado')),
            h('p', { class: 'mundo-tema' }, tx(f.tema)), h('p', { class: 'em-breve' }, t('emBreve')))));
    }
    const feitos = m.missoes.filter(x => st.missoes[x]?.concluida).length;
    const aqui = id && m.missoes.includes(id);
    const completo = feitos === m.missoes.length;
    return h('li', { 'data-mundo': numero, class: `mundo${aqui ? ' mundo-atual' : ''}${completo ? ' mundo-feito' : ''}` },
      h('div', { class: 'mundo-arte' }, pinturaMundo(numero)),
      h('div', { class: 'mundo-texto' }, h('div', { class: 'mundo-cab' },
        h('span', { class: `mundo-num ${completo ? 'completo' : ''}` }, numero),
        h('div', {}, h('h3', {}, nomeDoMundo(m.nome)), h('p', { class: 'mundo-tema' }, `${tx(m.tema)} · ${feitos}/${m.missoes.length}`)),
        aqui ? h('span', { class: 'marco-anda', 'aria-hidden': 'true' }, mascoteAnimado({ tamanho: 'mapa' }).el) : null),
      h('ol', { class: 'trilha-missoes' }, m.missoes.map(x => {
        const sm = statusMissao(x);
        const atual = x === id;
        const conteudo = [h('span', { class: 'no-icone', 'aria-hidden': 'true' }, icone(sm.icone)), h('span', { class: 'no-texto' }, h('b', {}, tx(C.missoes[x].titulo)), h('span', { class: 'ml-status' }, atual ? L('Próxima da jornada', 'Next on the journey') : sm.texto))];
        return h('li', {}, sm.classe === 'travada'
          ? h('span', { class: `missao-link ${sm.classe}`, 'aria-disabled': 'true' }, ...conteudo)
          : h('a', { class: `missao-link ${sm.classe}${atual ? ' atual' : ''}`, href: destinoMissao(x), 'aria-current': atual ? 'step' : null }, ...conteudo));
      }))));
  };

  limpar(raiz).append(h('article', { class: 'inicio envelope' },
    h('h1', { class: 'visualmente-oculto', tabindex: '-1' }, L('Penguin.money: sua jornada em Porto Austral', 'Penguin.money: your journey in Porto Austral')),
    h('div', { class: 'inicio-topo' }, cena, painel),
    cartaoRevisao(C),
    h('section', { class: 'jornada-mapa mar-mundos', 'aria-labelledby': 'mapa-t' },
      h('h2', { id: 'mapa-t' }, L('Os 14 mundos de Porto Austral', 'Porto Austral\'s 14 worlds')),
      (C.atos || []).map(a => h('section', { class: 'ato' },
        h('h3', { class: 'ato-tit' }, h('span', { class: 'sobre' }, tx(a.no)), ' ', nomeDoAto(a.nome, tx(a.sub)).nome, h('span', { class: 'ato-sub' }, ` · ${nomeDoAto(a.nome, tx(a.sub)).sub}`)),
        h('ol', { class: 'mundos' }, a.mundos.map(blocoMundo))))),
    secaoConquistas(C, st),
    h('details', { class: 'cartao como-funciona' }, h('summary', {}, t('antesComo')),
      h('ol', { class: 'ciclo-lista' }, ['antes1', 'antes2', 'antes3', 'antes4', 'antes5'].map(n => h('li', {}, t(n)))),
      h('ul', { class: 'dicas-lista' }, ['antesD1', 'antesD2', 'antesD3', 'antesD4'].map(n => h('li', {}, t(n))))),
    h('p', { class: 'rodape-jogo' }, t('rodape'), ' ', h('a', { href: EMENTA }, L('Ementa completa', 'Full syllabus')), ' · ',
      h('a', { href: '/code-fauna/privacidade/' + L('', '#en') }, L('Privacidade', 'Privacy')), ' · ',
      h('a', { href: '/code-fauna/termos/' + L('', '#en') }, L('Termos de uso', 'Terms of use')))));
  const int = raiz.querySelector('.barra-nivel-int');
  int.style.width = `${(fracNivel * 100).toFixed(1)}%`;
  andarNoMapa(raiz.querySelector('.marco-anda'), [...raiz.querySelectorAll('.mundo[data-mundo]')].map(el => ({ id: el.dataset.mundo, el: el.querySelector('.mundo-cab') })), mundo?.numero);
}

// Diagnóstico "Já sei um pouco": uma pergunta por missão, em tela focada. Quem acerta libera a missão.
function telaDiagnostico() {
  const perguntas = C.ordem.map(id => {
    const def = C.missoes[id];
    const rv = (def.revisao || []).find(r => r.resposta?.tipo === 'escolha');
    return rv ? { id, pergunta: rv.pergunta, opcoes: rv.resposta.opcoes } : { id, pergunta: def.licao.confira.pergunta, opcoes: def.licao.confira.opcoes };
  });
  const acertos = {};
  const f = abrirFoco(raiz, { trilha: L('Diagnóstico', 'Diagnostic'), fechar: '#/' });
  function mostrar(i) {
    const q = perguntas[i], def = C.missoes[q.id];
    const mundo = C.mundos.find(m => m.missoes.includes(q.id));
    f.contador(L(`Pergunta ${i + 1}/${perguntas.length}`, `Question ${i + 1}/${perguntas.length}`));
    f.progresso(i / perguntas.length);
    let escolhida = null;
    const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
    const grupo = h('div', { class: 'opcoes', role: 'radiogroup', 'aria-label': tx(q.pergunta) });
    const ordem = ordemNaTela(q.opcoes);
    const botoes = q.opcoes.map((o, k) => {
      const b = h('button', { class: 'opcao', type: 'button', role: 'radio', 'data-op': k, 'aria-checked': 'false', onclick: () => {
        if (verificado) return;
        escolhida = k; botoes.forEach((x, j) => x.setAttribute('aria-checked', String(j === k))); verificar.disabled = false;
      } }, h('span', { class: 'opcao-letra', 'aria-hidden': 'true' }, 'ABCDE'[ordem.indexOf(k)]), rico(o.texto, 'span'));
      return b;
    });
    grupo.append(...ordem.map(k => botoes[k]));
    let verificado = false;
    const verificar = h('button', { class: 'btn primario btn-largo', type: 'button', disabled: true, onclick: () => {
      if (!verificado) {
        if (escolhida == null) return;
        verificado = true;
        const o = q.opcoes[escolhida];
        acertos[q.id] = !!o.ok;
        botoes[escolhida].classList.add(o.ok ? 'certa' : 'errada');
        botoes.forEach(b => b.setAttribute('aria-disabled', 'true'));
        limpar(ret).append(retorno(o.ok ? 'ok' : 'nao', o.ok ? t('ok') : L('Essa fica para a missão', 'This one is for the mission'), o.fb));
        verificar.textContent = i + 1 < perguntas.length ? L('Continuar', 'Continue') : L('Ver o resultado', 'See the result');
        verificar.focus();
      } else if (i + 1 < perguntas.length) mostrar(i + 1);
      else resultado();
    } }, L('Verificar', 'Check'));
    limpar(f.corpo).append(
      pinturaMundo(mundo.numero, 'pintura-foco', false),
      h('p', { class: 'kicker-foco' }, `${t('mundo', { n: mundo.numero })} · ${tx(def.titulo)}`),
      h('h1', { tabindex: '-1' }, L('Já sei um pouco', 'I know a bit')),
      rico(q.pergunta, 'p', { class: 'pergunta-diag' }), grupo, ret);
    limpar(f.rodape).append(verificar);
    f.corpo.querySelector('h1').focus({ preventScroll: true });
    scrollTo(0, 0);
  }
  function resultado() {
    f.progresso(1);
    f.contador('');
    // libera, em ordem, as missões acertadas
    const sabe = C.ordem.filter(id => acertos[id]);
    sabe.forEach(id => { if (!E.estado().missoes[id]?.concluida) E.marcarPulada(id); });
    const comeco = proxima(C, E.estado());
    const ave = mascoteAnimado({ tamanho: 'medio', chegar: true });
    setTimeout(() => ave.reagir(sabe.length ? 'feliz' : 'pensa', 1400), 950);
    limpar(f.corpo).append(h('div', { class: 'resultado-diag' }, ave.el,
      h('div', {},
        h('p', { class: 'kicker-foco' }, L('Diagnóstico concluído', 'Diagnostic complete')),
        h('h1', { tabindex: '-1' }, L(`Você já sabe ${sabe.length} de ${perguntas.length}`, `You already know ${sabe.length} of ${perguntas.length}`)),
        h('p', {}, sabe.length
          ? L('As missões que você acertou ficaram liberadas: dá para pular ou jogar mesmo assim. O certificado conta as missões concluídas.', 'The missions you got right are unlocked: skip them or play anyway. The certificate counts completed missions.')
          : L('Sem problema: a jornada começa do começo, com uma lição curta antes de cada missão.', 'No problem: the journey starts from the beginning, with a short lesson before each mission.')),
        comeco ? h('p', {}, L('Vamos começar por: ', 'We\'ll start with: '), h('b', {}, tx(C.missoes[comeco].titulo)), '.') : null)));
    limpar(f.rodape).append(h('a', { class: 'btn primario btn-largo', href: comeco ? destinoMissao(comeco) : '#/' }, comeco ? L('Continuar a jornada', 'Continue the journey') : L('Voltar ao início', 'Back home')));
    f.corpo.querySelector('h1').focus({ preventScroll: true });
    E.registrarAtividade(); E.salvar();
  }
  mostrar(0);
}

// Caderno: as regras de cada missão concluída e a calibração das previsões
function telaDiario() {
  const st = E.estado();
  const prevs = Object.values(st.missoes).flatMap(r => Object.values(r.previsoes || {})).filter(p => p && typeof p === 'object');
  const cal = calibracao(prevs);
  const nomes = [t('certeza1'), t('certeza2'), t('certeza3')];
  let leitura = L('Faça previsões nas missões: aqui aparece o quanto a sua certeza combina com os acertos.', 'Make predictions in the missions: this is where you see how well your confidence matches your hits.');
  const [n1, , n3] = cal.niveis;
  if (cal.total >= 4) {
    const taxa = n => n.total ? n.certas / n.total : null;
    if (n3.total >= 2 && taxa(n3) < 0.6) leitura = L('Quando você diz “tenho certeza”, ainda erra bastante. Normal: dinheiro é cheio de intuições que enganam, como juros que crescem em curva. Antes de cravar, faça a conta.', 'When you say “I\'m sure”, you still miss quite often. That\'s normal: money is full of misleading intuitions, like interest that grows in a curve. Before committing, do the maths.');
    else if (n3.total >= 2 && n1.total >= 1 && taxa(n3) > taxa(n1)) leitura = L('Sua certeza está bem calibrada: você acerta mais quando diz que tem certeza. É isso que se espera de quem decide com cuidado.', 'Your confidence is well calibrated: you get more right when you say you\'re sure. That\'s what we expect from a careful decision-maker.');
    else leitura = L('Ainda poucas previsões para dizer muito. Continue registrando a sua certeza com honestidade.', 'Still too few predictions to say much. Keep recording your confidence honestly.');
  }
  const blocosRegras = C.mundos.map(m => h('section', { class: 'diario-mundo' },
    h('h2', {}, `${t('mundo', { n: m.numero })} · `, nomeDoMundo(m.nome)),
    m.missoes.map(id => {
      const def = C.missoes[id], r = st.missoes[id];
      const regras = [...def.etapas, def.transferencia].map((et, i) => (r?.etapas?.[i] || (et === def.transferencia && r?.transf)) && et.regra ? et.regra : null).filter(Boolean);
      return h('div', { class: `pagina-diario ${r?.concluida ? '' : 'vazia'}` },
        h('h3', {}, tx(def.titulo)),
        r?.concluida && def.diario ? rico(def.diario, 'p', { class: 'diario-regra' }) : h('p', { class: 'small' }, L('Página em branco: conclua a missão para escrever aqui.', 'Blank page: complete the mission to write here.')),
        regras.length ? h('ul', { class: 'diario-notas' }, regras.map(rg => rico(rg, 'li'))) : null);
    })));
  limpar(raiz).append(h('article', { class: 'diario envelope' },
    h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
    h('p', { class: 'sobre' }, 'Penguin.money'),
    h('h1', { tabindex: '-1' }, t('diario')),
    h('p', { class: 'lead' }, L('O que você descobriu em cada missão, com as palavras certas. Volte aqui antes de uma missão nova.', 'What you found in each mission, in the right words. Come back here before a new mission.')),
    h('section', { class: 'cartao calibracao', 'aria-labelledby': 'cal-t' },
      h('h2', { id: 'cal-t' }, L('Suas previsões', 'Your predictions')),
      h('div', { class: 'tabela-rola', tabindex: '0', role: 'region', 'aria-labelledby': 'cal-cap' }, h('table', { class: 'tab-dados tab-mini' },
        h('caption', { id: 'cal-cap' }, L('Acertos por grau de certeza', 'Hits by level of confidence')),
        h('thead', {}, h('tr', {}, [L('Certeza', 'Confidence'), L('Previsões', 'Predictions'), L('Certas', 'Right'), L('Proporção', 'Share')].map(c => h('th', { scope: 'col' }, c)))),
        h('tbody', {}, cal.niveis.map((n, k) => h('tr', {}, h('th', { scope: 'row' }, nomes[k]), h('td', { class: 'num' }, n.total), h('td', { class: 'num' }, n.certas),
          h('td', {}, n.total ? h('progress', { max: n.total, value: n.certas, 'aria-label': L(`${n.certas} de ${n.total}`, `${n.certas} of ${n.total}`) }) : '—')))))),
      h('p', {}, leitura),
      cal.surpresas ? h('p', { class: 'small' }, L(`Surpresas que ensinaram (tinha certeza e não era): ${cal.surpresas}.`, `Surprises that taught you (sure, but it wasn't so): ${cal.surpresas}.`)) : null),
    blocoExplicacoes(),
    ...blocosRegras));
}

// As explicações escritas nos desafios dos atos e no projeto final (guardadas só neste aparelho)
function blocoExplicacoes() {
  const salvos = E.textos();
  const itens = [];
  for (const m of C.mundos) for (const id of m.missoes) {
    const def = C.missoes[id];
    [...def.etapas, def.transferencia].forEach((et, i) => {
      const reg = salvos[`${id}:${i}`];
      if (et.resposta?.tipo === 'explicar' && reg) itens.push(h('article', {}, h('h3', {}, `${t('mundo', { n: m.numero })} · ${tx(et.resposta.titulo || def.titulo)}`), h('p', {}, reg.texto)));
    });
  }
  if (!itens.length) return null;
  return h('section', { class: 'cartao plano-caixa', 'aria-labelledby': 'plano-t' },
    h('h2', { id: 'plano-t' }, L('Suas explicações e o seu plano', 'Your explanations and your plan')),
    h('p', { class: 'small' }, L('Ficam só neste aparelho. Para guardar, imprima esta página ou copie o texto.', 'They stay on this device only. To keep them, print this page or copy the text.')),
    h('div', { class: 'plano-textos' }, itens),
    h('div', { class: 'acoes esq' }, h('button', { class: 'btn alt', type: 'button', onclick: () => print() }, L('Imprimir o caderno', 'Print the notebook'))));
}

// ---------- rotas ----------
function rota() {
  encerrarTela?.(); encerrarTela = null;
  fecharFoco();
  const [, tela, id] = (location.hash || '').match(/^#\/([\w-]+)(?:\/([\w-]+))?/) || [];
  const st = E.estado();
  document.title = t('titulo');
  if ((tela === 'licao' || tela === 'missao') && C.missoes[id] && !liberada(C, st, id)) {
    location.replace('#/');
    recado(L('Essa missão abre quando você concluir a anterior ou acertá-la no diagnóstico.', 'This mission opens when you finish the previous one or get it right in the diagnostic.'));
    return;
  }
  if (tela === 'licao' && C.missoes[id]) {
    document.title = `${tx(C.missoes[id].titulo)} · Penguin.money`;
    encerrarTela = mostrarLicao(C, id, raiz, { aoComecar: () => { location.hash = `#/missao/${id}`; } });
  } else if (tela === 'missao' && C.missoes[id]) {
    if (!st.licoes[id] && !st.missoes[id]) { location.replace(`#/licao/${id}`); return; }
    document.title = `${tx(C.missoes[id].titulo)} · Penguin.money`;
    const prox = C.ordem[C.ordem.indexOf(id) + 1];
    encerrarTela = abrirMissao(C, id, raiz, {
      aoTerminar: () => { location.hash = '#/'; },
      aoProxima: prox ? () => { location.hash = destinoMissao(prox); } : null,
    });
  } else if (tela === 'diagnostico') {
    document.title = `${L('Diagnóstico', 'Diagnostic')} · Penguin.money`;
    telaDiagnostico();
  } else if (tela === 'certificado') {
    document.title = `${L('Certificado', 'Certificate')} · Penguin.money`;
    telaCertificado(C, raiz);
  } else if (tela === 'revisao') {
    document.title = `${L('Revisão', 'Review')} · Penguin.money`;
    encerrarTela = telaRevisao(C, raiz);
  } else if (tela === 'diario') {
    document.title = `${t('diario')} · Penguin.money`;
    telaDiario();
  } else telaInicio();
  marcarMenu();
  const h1 = raiz.querySelector('h1');
  if (h1) h1.focus({ preventScroll: true });
  scrollTo(0, 0);
}

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial());
  aplicarAjustes();
  montarTopo();
  try { C = await carregarConteudo(); }
  catch { limpar(raiz).append(h('p', { class: 'envelope' }, t('erroCarregar'))); return; }
  addEventListener('hashchange', rota);
  rota();
  iniciarMetricas();
  const aoMudarConta = () => {
    montarTopo();
    const tela = (location.hash.match(/^#\/([\w-]+)/) || [])[1];
    if (tela !== 'missao' && tela !== 'revisao') rota();
  };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
