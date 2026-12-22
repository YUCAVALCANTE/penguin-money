// Penguin.money: regras puras (sem tela), testadas no Node em testes/logica.test.mjs.
// Dinheiro de Porto Austral (₳, moeda fictícia), orçamento, metas com imprevistos, juros simples e compostos,
// custo total do crédito, dívida que cresce, metas das bancadas, níveis e XP.

// ---------- números e moeda ----------
// Arredonda para exibir (vírgula em PT)
export function fmt(x, casas = 1, lang = 'pt') {
  if (x == null || Number.isNaN(x)) return '—';
  const s = (Math.round(x * 10 ** casas) / 10 ** casas).toFixed(casas).replace(/\.0+$|(\.\d*?)0+$/, '$1');
  return lang === 'en' ? s : s.replace('.', ',');
}
// ₳ 1.234,50 (PT) e ₳1,234.50 (EN); sem centavos quando o valor é inteiro
export function moeda(x, lang = 'pt', casas = null, simb = '₳') {
  if (x == null || Number.isNaN(x)) return '—';
  if (!Number.isFinite(x)) return '∞';
  const c = casas ?? (Math.abs(x - Math.round(x)) < 0.005 ? 0 : 2);
  const n = Math.abs(x).toLocaleString(lang === 'en' ? 'en-US' : 'pt-BR', { minimumFractionDigits: c, maximumFractionDigits: c });
  return `${x < 0 ? '−' : ''}${simb}${lang === 'en' ? '' : ' '}${n}`;
}
export const pct = (x, lang = 'pt', casas = 1) => `${fmt(x * 100, casas, lang)}%`;
// Lê um número digitado em PT ou EN ("12,5", "12.5", "1.200", "1,200.50", "₳ 300")
export function lerNumero(txt) {
  let s = String(txt ?? '').trim().replace(/[\s₳%]/g, '');
  if (!s) return null;
  const temV = s.includes(','), temP = s.includes('.');
  if (temV && temP) s = s.lastIndexOf(',') > s.lastIndexOf('.') ? s.replace(/\./g, '').replace(',', '.') : s.replace(/,/g, '');
  else if (temV) s = /^\d{1,3}(,\d{3})+$/.test(s) ? s.replace(/,/g, '') : s.replace(',', '.');
  else if (temP && /^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
  if (!/^[-+]?(\d+\.?\d*|\.\d+)$/.test(s)) return null;
  return Number(s);
}
export const soma = v => v.reduce((s, x) => s + x, 0);
const r2 = x => Math.round(x * 100) / 100;

// ---------- orçamento ----------
// categorias: [{ id, tipo: 'necessidade' | 'desejo' | 'reserva', valor }]. Devolve o que as metas leem.
export function orcamento(renda, categorias) {
  const por = t => soma(categorias.filter(c => c.tipo === t).map(c => c.valor));
  const gastos = soma(categorias.map(c => c.valor));
  const st = {
    renda, gastos, saldo: renda - gastos,
    necessidades: por('necessidade'), desejos: por('desejo'), reserva: por('reserva'),
  };
  st['pct-necessidades'] = renda ? st.necessidades / renda : 0;
  st['pct-desejos'] = renda ? st.desejos / renda : 0;
  st['pct-reserva'] = renda ? st.reserva / renda : 0;
  for (const c of categorias) st[`cat:${c.id}`] = c.valor;
  return st;
}

// ---------- metas no tempo ----------
// Quantos meses guardando "porMes" para sair de "inicial" e chegar a "alvo"
export function mesesParaMeta(alvo, porMes, inicial = 0) {
  if (inicial >= alvo) return 0;
  if (porMes <= 0) return Infinity;
  return Math.ceil((alvo - inicial) / porMes - 1e-9);
}
// Mês a mês, com reserva de emergência e imprevistos. A cada mês a capacidade de poupar vai para a reserva
// (até "reservaAlvo", na parcela "paraReserva") e o resto para a meta. Um imprevisto sai primeiro da reserva,
// depois do que foi guardado para a meta e, se faltar, vira dívida (com juros mensais "jurosDivida").
export function simularMeta({ alvo, capacidade, paraReserva = 0, reservaAlvo = Infinity, imprevistos = [], inicial = 0, jurosDivida = 0.08, limite = 48 }) {
  let reserva = 0, meta = inicial, divida = 0, maxDivida = 0, cobertos = 0, mes = 0, chegou = null;
  const linha = [];
  while (mes < limite) {
    mes++;
    if (divida > 0) divida = r2(divida * (1 + jurosDivida));
    let sobra = capacidade;
    // primeiro paga a dívida, se houver
    if (divida > 0) { const p = Math.min(divida, sobra); divida = r2(divida - p); sobra -= p; }
    const vaiReserva = reserva < reservaAlvo ? Math.min(paraReserva, sobra, reservaAlvo - reserva) : 0;
    reserva += vaiReserva; sobra -= vaiReserva;
    meta += sobra;
    const imp = imprevistos.filter(x => x.mes === mes);
    for (const x of imp) {
      let falta = x.valor;
      const daReserva = Math.min(reserva, falta); reserva -= daReserva; falta -= daReserva;
      if (falta <= 0) { cobertos++; continue; }
      const daMeta = Math.min(meta, falta); meta -= daMeta; falta -= daMeta;
      divida = r2(divida + falta);
    }
    maxDivida = Math.max(maxDivida, divida);
    linha.push({ mes, reserva: r2(reserva), meta: r2(meta), divida: r2(divida), imprevisto: imp.length ? soma(imp.map(x => x.valor)) : 0 });
    if (chegou == null && meta >= alvo - 1e-9 && divida <= 0) { chegou = mes; if (!imprevistos.some(x => x.mes > mes)) break; }
  }
  return { linha, meses: chegou ?? Infinity, maxDivida: r2(maxDivida), cobertos, imprevistos: imprevistos.length, reservaFinal: linha.at(-1)?.reserva ?? 0 };
}

// ---------- juros ----------
export const jurosSimples = (p, i, n) => p * (1 + i * n);
export const jurosCompostos = (p, i, n) => p * (1 + i) ** n;
// Saldo período a período: depósito inicial, aporte no fim de cada período entre "inicio" e "fim" (períodos 1..fim)
export function serie({ principal = 0, taxa, periodos, aporte = 0, inicio = 0, fim = Infinity, tipo = 'composto' }) {
  const out = [principal];
  let saldo = principal, depositado = principal;
  for (let k = 1; k <= periodos; k++) {
    const jur = tipo === 'simples' ? depositado * taxa : saldo * taxa;
    saldo += jur;
    if (k > inicio && k <= fim) { saldo += aporte; depositado += aporte; }
    out.push(r2(saldo));
  }
  return { valores: out, final: r2(saldo), depositado: r2(depositado), juros: r2(saldo - depositado) };
}
// Primeiro período em que o saldo (só juros compostos, sem aporte) chega ao dobro
export const periodosParaDobrar = i => (i > 0 ? Math.ceil(Math.log(2) / Math.log(1 + i) - 1e-9) : Infinity);
export const regra72 = taxaPct => 72 / taxaPct;

// ---------- crédito ----------
// Parcela fixa (tabela Price): valor financiado pv, juros i ao mês, n parcelas
export function parcela(pv, i, n) {
  if (i === 0) return pv / n;
  return pv * i / (1 - (1 + i) ** -n);
}
// Custo de uma oferta: { preco, entrada, parcelas, valorParcela, tarifas }
export function custoOferta(o) {
  const total = r2((o.entrada || 0) + o.parcelas * o.valorParcela + (o.tarifas || 0));
  return { total, extra: r2(total - o.preco), financiado: r2(o.preco - (o.entrada || 0)) };
}
// Custo efetivo mensal (a taxa que inclui tarifas): i tal que (financiado − tarifas) = soma das parcelas descontadas
export function custoEfetivoMensal(o) {
  const recebe = o.preco - (o.entrada || 0) - (o.tarifas || 0);
  if (o.parcelas <= 1 || recebe <= 0) return 0;
  const vp = i => (i === 0 ? o.parcelas * o.valorParcela : o.valorParcela * (1 - (1 + i) ** -o.parcelas) / i);
  if (vp(0) <= recebe) return 0;
  let a = 0, b = 1;
  for (let k = 0; k < 80; k++) { const m = (a + b) / 2; if (vp(m) > recebe) a = m; else b = m; }
  return (a + b) / 2;
}
export const anual = i => (1 + i) ** 12 - 1;

// ---------- dívida ----------
// Mês a mês: juros sobre o saldo e depois o pagamento. pagamento: número fixo ou { pct, piso } (mínimo do cartão).
export function quitar(saldo0, i, pagamento, limite = 600) {
  let saldo = saldo0, pago = 0, meses = 0;
  const linha = [r2(saldo)];
  while (saldo > 0.005 && meses < limite) {
    meses++;
    saldo = saldo * (1 + i);
    const p = typeof pagamento === 'number' ? pagamento : Math.max(pagamento.pct * saldo, pagamento.piso || 0);
    const pg = Math.min(p, saldo);
    if (typeof pagamento === 'number' && pg <= saldo * i / (1 + i) + 1e-9 && pg < saldo) {
      return { meses: Infinity, pago: Infinity, juros: Infinity, linha, nunca: true };
    }
    saldo = r2(saldo - pg); pago += pg;
    linha.push(saldo);
  }
  if (saldo > 0.005) return { meses: Infinity, pago: Infinity, juros: Infinity, linha, nunca: true };
  return { meses, pago: r2(pago), juros: r2(pago - saldo0), linha, nunca: false };
}

// ---------- carteira (risco e diversificação) ----------
// ativos: [{ id, retornos: [retorno em cada cenário] }]; aloc: { id: % (0 a 100) }. Retorno da carteira por cenário.
export function carteira(ativos, aloc, ncen) {
  const somaP = soma(ativos.map(a => aloc[a.id] || 0));
  const ret = Array.from({ length: ncen }, (_, k) => soma(ativos.map(a => (aloc[a.id] || 0) / 100 * a.retornos[k])));
  const st = { soma: Math.round(somaP), pior: Math.min(...ret), melhor: Math.max(...ret), media: soma(ret) / ncen };
  st.amplitude = st.melhor - st.pior;
  ret.forEach((r, k) => { st[`cen:${k}`] = r; });
  for (const a of ativos) st[`pct:${a.id}`] = aloc[a.id] || 0;
  return st;
}

// ---------- imposto por faixas ----------
// faixas: [{ ate (limite de cima; null na última), aliquota }] em ordem. Cada fatia da base paga a alíquota da sua faixa.
export function impostoFaixas(base, faixas) {
  let de = 0, total = 0, marginal = 0;
  const fatias = faixas.map(fx => {
    const ate = fx.ate ?? Infinity;
    const fatia = Math.max(0, Math.min(base, ate) - de);
    const imp = fatia * fx.aliquota;
    if (fatia > 0) marginal = fx.aliquota;
    total += imp; de = ate;
    return { fatia: r2(fatia), imposto: r2(imp), aliquota: fx.aliquota };
  });
  return { fatias, imposto: r2(total), efetiva: base ? total / base : 0, marginal, base };
}

// ---------- metas das bancadas ----------
// Uma condição: { stat, op: '>=' | '<=' | '≈' | '=', valor, tol }
export function cumpre(stats, cond) {
  const x = stats[cond.stat];
  if (x == null || Number.isNaN(x)) return false;
  if (cond.op === '>=') return x >= cond.valor - 1e-9;
  if (cond.op === '<=') return x <= cond.valor + 1e-9;
  if (cond.op === '=') return x === cond.valor;
  if (cond.op === '≈') return Math.abs(x - cond.valor) <= (cond.tol ?? 0.5) + 1e-9;
  return false;
}
export const cumpreTodas = (stats, conds = []) => conds.every(c => cumpre(stats, c));

// Valor esperado de uma resposta numérica
export const valorEsperado = resp => resp.valor;
// Confere um número digitado: tolerância absoluta (tol) em torno do esperado
export function conferirNumero(txt, resp) {
  const x = lerNumero(txt);
  if (x == null) return { ok: false, motivo: 'invalido' };
  const alvo = valorEsperado(resp);
  const tol = resp.tol ?? 0.05;
  if (Math.abs(x - alvo) <= tol + 1e-9) return { ok: true, x, alvo };
  const erro = (resp.erros || []).find(e => Math.abs(x - e.valor) <= (e.tol ?? tol) + 1e-9);
  return { ok: false, motivo: erro ? 'conhecido' : 'longe', erro, x, alvo };
}

// ---------- calibração das previsões ----------
// previsoes: lista de { conf: 1 | 2 | 3, certa: bool }. Devolve, por nível de certeza, quantas e quantas certas.
export function calibracao(previsoes) {
  const niveis = [1, 2, 3].map(conf => {
    const l = previsoes.filter(p => p.conf === conf);
    return { conf, total: l.length, certas: l.filter(p => p.certa).length };
  });
  const surpresas = previsoes.filter(p => p.conf === 3 && !p.certa).length;
  return { niveis, surpresas, total: previsoes.length };
}

// ---------- nível e XP (como no Sepia.lab, no Mole.sql e no Penguin.money) ----------
// 1 Reconhecer: concluiu, mas abriu algum exemplo resolvido; 2 Aplicar: sem exemplo; 3 Transferir: e resolveu a transferência sem exemplo.
export function nivel(reg, totalEtapas) {
  if (!reg || !reg.concluida) return 0;
  const etapas = Object.values(reg.etapas || {});
  if (etapas.length < totalEtapas) return 0;
  if (etapas.some(e => e.demo)) return 1;
  return reg.transf && !reg.transf.demo ? 3 : 2;
}
export function xp(reg) {
  if (!reg) return 0;
  return Object.keys(reg.etapas || {}).length * 10 + (reg.transf ? 20 : 0);
}
