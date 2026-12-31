// Penguin.money · ponta a ponta do jogo: um navegador joga as 28 missões dos 14 mundos até o fim, com as respostas
// tiradas do próprio conteúdo (e das contas da logica.js), e confere diário, certificado, revisão,
// métricas sem envio em localhost, ausência de erros no console e acessibilidade (axe, se instalado).
// Uso: node testes/jogo.mjs http://localhost:8765/   (servidor na raiz do repositório)
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import * as M from '../js/jogo/logica.js';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
let AXE = null;
try { AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8'); } catch { /* axe opcional localmente */ }

const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const ler = f => JSON.parse(fs.readFileSync(path.join(RAIZ, f), 'utf8'));
const MUNDOS = ler('conteudo/mundos.json').mundos;
const IDS = MUNDOS.flatMap(m => m.missoes);
const DEF = Object.fromEntries(IDS.map(id => [id, ler(`conteudo/missoes/${id}.json`)]));

let falhas = 0, oks = 0;
const ok = (cond, msg) => { if (cond) { oks++; } else { falhas++; console.log('  FALHOU:', msg); } };

// Cumpre a meta de cada laboratório: classificar marca as categorias certas; os laboratórios com controles
// deslizantes recebem os valores de "solucao" do próprio conteúdo; crédito calcula o custo de todas as ofertas.
async function cumprirBancada(p, b) {
  const corpo = p.locator('.bancada-bloco .bancada-corpo').last();
  if (b.tipo === 'classificar') {
    const itens = corpo.locator('.cl-item');
    for (let i = 0; i < b.itens.length; i++) await itens.nth(i).locator(`input[value="${b.itens[i].certa}"]`).check();
    await corpo.locator('.acoes button').click();
  } else if (b.tipo === 'credito') {
    const botoes = corpo.locator('.oferta .btn');
    const n = await botoes.count();
    for (let i = 0; i < n; i++) await botoes.nth(i).click();
  }
  for (const [chave, valor] of Object.entries(b.solucao || {})) {
    const inp = corpo.locator(`input[type=range][data-chave="${chave}"]`);
    ok(await inp.count() === 1, `controle ${chave} existe`);
    await inp.evaluate((el, v) => { el.value = String(v); el.dispatchEvent(new Event('input', { bubbles: true })); }, valor);
  }
}

async function responder(p, r) {
  if (!r || r.tipo === 'meta') return;
  const bloco = p.locator('.resposta');
  if (r.tipo === 'escolha') {
    const certa = r.opcoes.findIndex(o => o.ok);
    // primeiro uma errada (se houver), para exercitar o retorno de erro
    const errada = r.opcoes.findIndex(o => !o.ok);
    if (errada >= 0) await bloco.locator(`.opcao[data-op="${errada}"]`).click();
    await bloco.locator(`.opcao[data-op="${certa}"]`).click();
  } else if (r.tipo === 'numero') {
    const alvo = M.valorEsperado(r);
    await bloco.locator('input').fill('abc');
    await bloco.locator('button').click();
    ok(await p.locator('.retorno-aviso').count() > 0, 'número inválido avisa');
    await bloco.locator('input').fill(M.fmt(alvo, 2));
    await bloco.locator('input').press('Enter');
  } else if (r.tipo === 'explicar') {
    // desafio do ato / projeto final: texto curto demais não é aceito; depois texto longo e a rubrica marcada
    const campo = bloco.locator('.explicar-campo');
    const botao = bloco.locator('.explicar-entregar');
    await campo.fill('Curto.');
    await botao.click();
    ok(await p.locator('.retorno-aviso').count() > 0 && !(await campo.evaluate(el => el.readOnly)), 'explicação curta não é aceita');
    const texto = 'Primeiro listei os números do caso, depois apliquei a regra do mundo e conferi o resultado com uma conta. '.repeat(Math.ceil((r.minimo || 120) / 100) + 1);
    await campo.fill(texto);
    const caixas = bloco.locator('.criterios input[type=checkbox]');
    ok(await caixas.count() === r.criterios.length, 'rubrica com todos os critérios');
    for (let i = 0; i < await caixas.count(); i++) await caixas.nth(i).check();
    await botao.click();
    ok(await p.locator('.modelo-resposta').count() === 1, 'depois de entregar aparece a resposta-modelo');
  }
}

// Lição em tela focada: ideia, uma palavra por tela, exemplo e a pergunta de conferência (só segue com acerto)
async function passarLicao(p, def, id) {
  const n = def.licao.termos.length;
  ok(await p.locator('.foco-barra').count() === 1 && await p.locator('.foco-rodape .btn.primario').isVisible(), `${id}: lição em tela focada com botão fixo`);
  await p.locator('.foco-rodape .btn.primario').click();
  // a primeira pergunta chega logo depois da ideia: dois cliques desde o início
  await p.waitForSelector('.licao-confira');
  const certa = def.licao.confira.opcoes.findIndex(o => o.ok);
  if (!(await p.evaluate(() => JSON.parse(localStorage.getItem('penguin-money:v1') || '{}').licoes))?.[id])
    ok(await p.locator('.foco-rodape .btn.primario').isDisabled(), `${id}: só segue depois de acertar a primeira pergunta`);
  await p.locator(`.licao-confira .opcao[data-op="${certa}"]`).click();
  await p.locator('.foco-rodape .btn.primario').click();
  for (let k = 0; k < n; k++) {
    await p.waitForSelector('.licao-termo');
    ok((await p.locator('.licao-termo .termo').count()) === 1, `${id}: uma palavra por tela (${k + 1}/${n})`);
    await p.locator('.foco-rodape .btn.primario').click();
  }
  await p.waitForSelector('.licao-exemplo');
  await p.locator('.foco-rodape .btn.primario').click();
}

async function jogarMissao(p, id) {
  const def = DEF[id];
  await p.goto(`${BASE}#/licao/${id}`);
  await p.waitForSelector('.licao h1');
  await passarLicao(p, def, id);
  await p.waitForSelector('.missao h1');
  const etapas = [...def.etapas, def.transferencia];
  for (let i = 0; i < etapas.length; i++) {
    const et = etapas[i];
    await p.waitForSelector('.etapa-rotulo');
    ok(!(await p.locator('.foco-rodape .btn.primario').isVisible()), `${id}.${i}: “Seguir” só aparece depois de resolver`);
    if (et.previsao) {
      ok(await p.locator('.bancada-bloco').isHidden(), `${id}.${i}: bancada escondida antes da previsão`);
      await p.locator(`.previsao .opcao[data-op="${et.previsao.certa === 0 ? 1 : 0}"]`).click(); // previsão errada de propósito
      await p.locator('.previsao .certeza-3').click();
      await p.locator('.previsao .btn.primario').click();
    }
    if (et.bancada) await cumprirBancada(p, et.bancada);
    await responder(p, et.resposta);
    const seguir = p.locator('.foco-rodape .btn.primario');
    await seguir.waitFor({ state: 'visible', timeout: 5000 }).catch(() => {});
    ok(await seguir.isVisible(), `${id}: etapa ${i + 1} resolvida`);
    if (!(await seguir.isVisible())) { console.log(await p.locator('.bancada-area').innerText()); return false; }
    if (et.previsao) ok(await p.locator('.prev-retorno').count() === 1, `${id}.${i}: retorno da previsão aparece`);
    if (et.regra) ok(await p.locator('.regra').count() >= 1, `${id}.${i}: regra para o diário`);
    if (et.resposta) ok(await p.locator('.bancada-area .retorno-ok.retorno-com-ave .mascote-vivo').count() >= 1, `${id}.${i}: Penguin reage ao acerto`);
    await seguir.click();
  }
  await p.waitForSelector('.resultado h2');
  ok(/Nível|Level/.test(await p.locator('.resultado h2').innerText()), `${id}: tela de resultado`);
  ok(await p.locator('.resultado .mascote-vivo').count() === 1, `${id}: Penguin comemora no resultado`);
  return true;
}

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ locale: 'pt-BR', viewport: { width: 1280, height: 900 } });
  const p = await ctx.newPage();
  const erros = [], envios = [];
  p.on('pageerror', e => erros.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/404|Failed to load resource/.test(m.text())) erros.push(m.text()); });
  p.on('request', r => { if (/supabase\.co/.test(r.url())) envios.push(r.url()); });

  await p.goto(BASE);
  await p.waitForSelector('.painel-jornada');
  // início no estilo dos primeiros jogos: cena viva, jornada, placar e os 14 mundos
  ok(await p.locator('.cena-reserva .mascote-vivo').count() === 1, 'início com o Penguin vivo na cena');
  ok(/Começar a jornada/.test(await p.locator('.btn-jornada').innerText()), 'botão "Começar a jornada"');
  ok((await p.locator('.btn-jornada').getAttribute('href')) === '#/licao/o-primeiro-salario', 'a jornada começa pela primeira lição');
  ok(/Nível 1/.test(await p.locator('.nivel-linha').innerText()) && /XP/.test(await p.locator('.placar').innerText()) && /dias? seguidos?/.test(await p.locator('.placar').innerText()), 'placar com nível, XP e sequência');
  ok(await p.locator('.jornada-mapa .mundo').count() === 14, 'mapa com os 14 mundos');
  ok(await p.locator('.jornada-mapa .mundo-futuro').count() === 0, 'nenhum mundo "em breve": os 14 são jogáveis');
  ok(await p.locator('.missao-link.travada').count() === IDS.length - 1, 'missões em ordem: só a primeira liberada');
  await p.goto(`${BASE}#/missao/o-mes-que-fecha`);
  await p.waitForSelector('.painel-jornada');
  ok(true, 'missão travada volta ao início');
  ok(await p.locator('html').getAttribute('lang') === 'pt-BR', 'idioma inicial PT');
  for (const id of IDS) { console.log('·', id); if (!(await jogarMissao(p, id))) break; }

  // estado depois de jogar tudo
  const st = await p.evaluate(() => JSON.parse(localStorage.getItem('penguin-money:v1')));
  ok(IDS.every(id => st.missoes[id]?.concluida), 'todas as missões concluídas no progresso');
  ok(Object.values(st.missoes).some(r => Object.values(r.previsoes).some(x => x.conf === 3 && !x.certa)), 'previsões com certeza guardadas');

  await p.goto(BASE);
  await p.waitForSelector('.painel-jornada');
  ok((await p.locator('.btn-jornada').getAttribute('href')) === '#/certificado', 'jornada concluída leva ao certificado');
  ok(await p.locator('.missao-link.concluida').count() === IDS.length, 'mapa mostra as missões concluídas');
  ok(!/Nível 1\b/.test(await p.locator('.nivel-linha').innerText()), 'nível sobe com o XP');
  ok(await p.locator('.conq.ganha').count() >= 5, 'insígnias de mundo e de surpresa ganhas');

  await p.goto(`${BASE}#/diario`);
  await p.waitForSelector('.diario-regra');
  ok(await p.locator('.diario-regra').count() === IDS.length, 'caderno com uma regra por missão');
  ok(await p.locator('.calibracao table tbody tr').count() === 3, 'calibração por grau de certeza');

  await p.goto(`${BASE}#/certificado`);
  await p.waitForSelector('.certificado');
  ok(/28 missões/.test(await p.locator('.certificado').innerText()) && /14 mundos/.test(await p.locator('.certificado').innerText()), 'certificado cita as 28 missões dos 14 mundos');
  await p.goto(`${BASE}#/diario`);
  await p.waitForSelector('.plano-textos');
  ok(await p.locator('.plano-textos li, .plano-textos article').count() >= 4, 'caderno guarda as explicações dos 3 atos e o plano final');

  // revisão: um dia depois, as perguntas vencem
  await p.evaluate(() => { const s = JSON.parse(localStorage.getItem('penguin-money:v1')); for (const r of Object.values(s.missoes)) r.concluidaEm -= 2 * 86400000; localStorage.setItem('penguin-money:v1', JSON.stringify(s)); });
  await p.goto(`${BASE}#/revisao`);
  await p.reload();
  await p.waitForSelector('.rev-item');
  ok(/Revisão do dia|Daily review/.test(await p.locator('h1').innerText()), 'revisão espaçada abre com perguntas vencidas');

  // inglês
  await p.goto(`${BASE}?lang=en#/`);
  await p.waitForSelector('.mundos');
  ok(/14 worlds/.test(await p.locator('.jornada-mapa h2').first().innerText()), 'tela em inglês');

  // celular sem rolagem lateral, numa missão com mapa
  const cel = await b.newContext({ viewport: { width: 375, height: 800 }, locale: 'pt-BR', reducedMotion: 'reduce' });
  const pc = await cel.newPage();
  // diagnóstico "Já sei um pouco": acertando tudo, as missões ficam liberadas
  await pc.goto(`${BASE}#/diagnostico`);
  for (const id of IDS) {
    await pc.waitForSelector('.pergunta-diag');
    const rv = (DEF[id].revisao || []).find(r => r.resposta?.tipo === 'escolha');
    const ops = rv ? rv.resposta.opcoes : DEF[id].licao.confira.opcoes;
    await pc.locator(`.foco .opcao[data-op="${ops.findIndex(o => o.ok)}"]`).click();
    await pc.locator('.foco-rodape .btn').click();
    await pc.locator('.foco-rodape .btn').click();
  }
  await pc.waitForSelector('.resultado-diag');
  ok(new RegExp(`${IDS.length} de ${IDS.length}`).test(await pc.locator('.resultado-diag h1').innerText()), 'diagnóstico reconhece o que a pessoa já sabe');
  await pc.goto(`${BASE}#/licao/o-mes-que-fecha`);
  await pc.waitForSelector('.licao');
  await passarLicao(pc, DEF['o-mes-que-fecha'], 'o-mes-que-fecha');
  await pc.waitForSelector('.etapa-rotulo');
  ok(await pc.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'celular sem rolagem lateral');
  await pc.goto(BASE);
  await pc.waitForSelector('.cena-reserva .m-corpo');
  ok(await pc.evaluate(() => getComputedStyle(document.querySelector('.m-corpo')).animationName) === 'none', 'com reduzir movimento o Penguin fica parado');
  ok(await pc.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'início no celular sem rolagem lateral');

  // acessibilidade (axe), se disponível
  if (AXE) {
    const actx = await b.newContext({ locale: 'pt-BR', bypassCSP: true, reducedMotion: 'reduce' });
    const salvo = await p.evaluate(() => localStorage.getItem('penguin-money:v1'));
    await actx.addInitScript(v => { if (!localStorage.getItem('penguin-money:v1')) localStorage.setItem('penguin-money:v1', v); }, salvo);
    const pa = await actx.newPage();
    for (const url of ['', '#/diario', '#/licao/juros-sobre-juros', '#/missao/o-mes-que-fecha', '#/missao/duas-ofertas', '#/missao/o-minimo-do-cartao', '#/missao/meta-com-data', '#/diagnostico', '#/certificado']) {
      await pa.goto(BASE + url); await pa.waitForTimeout(500);
      await pa.addScriptTag({ content: AXE });
      const r = await pa.evaluate(() => window.axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] } }));
      const graves = r.violations.filter(v => ['serious', 'critical'].includes(v.impact));
      graves.forEach(v => console.log('  axe', url, v.id, v.nodes.slice(0, 3).map(n => n.target.join(' ')).join(' | ')));
      ok(!graves.length, `acessibilidade sem violações graves em ${url}`);
    }
  } else console.log('  (axe-core não instalado: pulando acessibilidade)');

  ok(!envios.length, `nada enviado ao Supabase em localhost (${envios.length})`);
  ok(!erros.length, `sem erros no console: ${erros.slice(0, 3).join(' | ')}`);
  await b.close();
  console.log(`${oks} verificações ok, ${falhas} falharam`);
  process.exit(falhas ? 1 : 0);
})();
