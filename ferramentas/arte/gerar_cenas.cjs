// Pinta as 14 cenas dos mundos, a pesca da revisão e o panorama de Porto Austral em img/cenas/*.webp.
// Uso: node ferramentas/arte/gerar_cenas.cjs [nome]   (precisa do Playwright na máquina; o jogo não usa)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const SAIDA = path.join(__dirname, '..', '..', 'img', 'cenas');
const LISTA = [['porto', 'Cenas.porto(1)', 0.5], ['pesca', "Cenas.cena('pesca', 1)", 0.66], ...Array.from({ length: 14 }, (_, i) => [`mundo-${String(i + 1).padStart(2, '0')}`, `Cenas.cena(${i + 1}, 1.25)`, 0.66])];
(async () => {
  const b = await chromium.launch(); fs.mkdirSync(SAIDA, { recursive: true });
  const alvo = LISTA.filter(([n]) => !process.argv[2] || n.startsWith(process.argv[2]));
  await Promise.all([0, 1, 2].map(async w => {
    const p = await b.newPage(); await p.addScriptTag({ path: path.join(__dirname, 'granulado.js') });
    for (const [n, f, q] of alvo.filter((_, i) => i % 3 === w)) {
      const url = await p.evaluate(`${f}.toDataURL('image/webp', ${q})`);
      fs.writeFileSync(path.join(SAIDA, `${n}.webp`), Buffer.from(url.split(',')[1], 'base64'));
    }
  }));
  await b.close(); console.log(`${alvo.length} pinturas em img/cenas/`);
})();
