// Testes da página no Chromium.
// Uso: python3 -m http.server 8765 &  node testes/e2e.js http://localhost:8765/
const { chromium, devices } = require('playwright');
const fs = require('fs');
const path = require('path');

const BASE = process.argv[2] || 'http://localhost:8765/';
const EMENTA = BASE + 'ementa/'; // a raiz abre o jogo; a página da ementa mora em /ementa/
const RAIZ = path.resolve(__dirname, '..');
let falhas = 0;
function ok(cond, msg) {
  if (cond) console.log('  ok  ' + msg);
  else { falhas++; console.log('  FALHOU  ' + msg); }
}

(async () => {
  const b = await chromium.launch();

  console.log('Arquivos e configuração');
  const html = fs.readFileSync(path.join(RAIZ, 'ementa', 'index.html'), 'utf8');
  const manifesto = JSON.parse(fs.readFileSync(path.join(RAIZ, 'manifest.webmanifest'), 'utf8'));
  ok(manifesto.icons.every(i => fs.existsSync(path.join(RAIZ, i.src))), 'todos os ícones do manifest existem');
  const locais = [...html.matchAll(/(?:href|src)="([^"#:?]+?)(?:#[^"]*)?"/g)].map(m => m[1]).filter(u => !u.startsWith('/'));
  ok(locais.every(u => fs.existsSync(path.join(RAIZ, 'ementa', u))), 'todos os arquivos referenciados pela página existem');
  ok(!/<script>(?!\s*$)/.test(html.replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/, '')), 'nenhum script inline (CSP)');
  ok(!/style="/.test(html), 'nenhum estilo inline (CSP)');
  const ld = JSON.parse(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/.exec(html)[1]);
  ok(ld['@type'] === 'Course' && ld.syllabusSections.length === 14 && ld.isAccessibleForFree, 'JSON-LD Course válido, com os 14 mundos e gratuito');
  ok(/<h1[^>]*>[\s\S]*Curso de educação financeira grátis/.test(html), 'o <h1> tem a busca principal (SEO)');
  ok(/<title>[^<]{20,62}<\/title>/.test(html), 'título com até ~60 caracteres');
  const desc = /<meta name="description" content="([^"]+)"/.exec(html)[1];
  ok(desc.length <= 155 && /grátis/.test(desc) && /do zero/.test(desc), 'descrição com até 155 caracteres, "grátis" e "do zero"');
  const jogo = fs.readFileSync(path.join(RAIZ, 'index.html'), 'utf8');
  ok(/<symbol id="pinguim"/.test(jogo) && /<h1>Penguin\.money: curso de educação financeira grátis/.test(jogo), 'a raiz é o jogo, com texto real para a busca e o símbolo do pinguim');
  ok(/<title>[^<]{20,62}<\/title>/.test(jogo) && /<link rel="canonical" href="https:\/\/yucavalcante\.com\/penguin-money\/">/.test(jogo), 'a raiz tem título curto e endereço canônico');

  console.log('Desktop');
  const p = await b.newPage({ viewport: { width: 1366, height: 860 }, locale: 'pt-BR' });
  const erros = [];
  p.on('console', m => { if (m.type() === 'error') erros.push(m.text()); });
  p.on('pageerror', e => erros.push(e.message));
  await p.goto(EMENTA);
  await p.waitForTimeout(800);
  await p.keyboard.press('Tab');
  ok((await p.evaluate(() => document.activeElement.className)) === 'pular', 'o primeiro Tab leva ao link "Pular para o conteúdo"');
  ok((await p.locator('.mundo').count()) === 14, 'a ementa mostra os 14 mundos');
  ok((await p.locator('.ato').count()) === 4, 'os 4 atos aparecem');
  ok((await p.locator('.mundo.mvp').count()) === 14, 'os 14 mundos jogáveis estão marcados');
  ok((await p.locator('.etapas li').count()) === 5, 'o ciclo tem os 5 passos');
  ok((await p.locator('.aulas-abertas li').count()) === 28, 'as 28 aulas abertas aparecem');
  ok((await p.getAttribute('.topo .voltar-cf', 'href')) === '/code-fauna/', 'botão "< Code Fauna" no topo');
  const semPar = await p.evaluate(() => [...document.querySelectorAll('[data-pt]')].filter(e => !e.hasAttribute('data-en')).length);
  ok(semPar === 0, 'todo texto em PT tem versão em EN');
  const filhos = await p.evaluate(() => [...document.querySelectorAll('[data-pt]')].filter(e => e.children.length).length);
  ok(filhos === 0, 'elementos traduzidos não têm filhos (a troca de idioma não apaga marcação)');
  ok(await p.evaluate(() => document.documentElement.lang) === 'pt-BR', 'abre em português num navegador em português');

  await p.click('#b-idioma');
  ok(await p.evaluate(() => document.documentElement.lang) === 'en', 'o botão troca para inglês');
  ok((await p.textContent('#ementa-tit')) === 'Fourteen worlds in four acts', 'títulos mudam de idioma');
  ok((await p.getAttribute('#b-idioma', 'aria-label')) === 'PT: Mudar para português', 'o botão de idioma tem rótulo acessível');
  ok((await p.getAttribute('.links-rodape a[data-href-en]', 'href')).endsWith('#en'), 'em inglês, privacidade e termos abrem a versão em inglês');
  await p.reload();
  ok(await p.evaluate(() => document.documentElement.lang) === 'en', 'a escolha de idioma é lembrada');
  await p.click('#b-idioma');

  ok(erros.length === 0, 'sem erros no console' + (erros.length ? ': ' + erros.join(' | ') : ''));

  console.log('Celular');
  const ctx = await b.newContext({ ...devices['Pixel 7'], locale: 'pt-BR' });
  const m = await ctx.newPage();
  await m.goto(EMENTA);
  await m.waitForTimeout(500);
  const transborda = await m.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok(transborda <= 0, 'sem rolagem horizontal no celular');
  await ctx.close();

  console.log('404');
  const e = await b.newPage();
  const resp = await e.goto(BASE + '404.html');
  ok(resp.ok() && (await e.textContent('h1')).includes('cais'), 'a página 404 abre');

  await b.close();
  console.log(falhas ? `\n${falhas} teste(s) falharam` : '\nTodos os testes passaram');
  process.exit(falhas ? 1 : 0);
})().catch(err => { console.error(err); process.exit(1); });
