'use strict';

const HELP = { balance: 'Finds the numbers that balance a reaction.', check: 'Tells you if your numbers are right.', molar_mass: 'Weighs one mole of a substance.', analyze: 'Shows what a substance is made of.', help: 'Lists the commands.' };
// Icons: Lucide (ISC license)
const ICONS = {
  balance: 'M12 3v18M19 8l3 8a5 5 0 0 1-6 0zV7M3 7h1a17 17 0 0 0 8-2 17 17 0 0 0 8 2h1M5 8l3 8a5 5 0 0 1-6 0zV7M7 21h10',
  check: 'M9 2h6a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zM16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2M9 14l2 2 4-4',
  molar_mass: 'M15 5a3 3 0 1 1-6 0 3 3 0 0 1 6 0M6.500 8a2 2 0 0 0-1.905 1.460L2.100 18.500A2 2 0 0 0 4 21h16a2 2 0 0 0 1.925-2.540L19.400 9.500A2 2 0 0 0 17.480 8Z',
  analyze: 'M21 12c.552 0 1.005-.449.950-.998a10 10 0 0 0-8.953-8.951c-.550-.055-.998.398-.998.950v8a1 1 0 0 0 1 1zM21.210 15.890A10 10 0 1 1 8 2.830',
  help: 'M7 11l2-2-2-2M11 13h4M5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z',
};
const PAINT = { H: '#8FD8FF', C: '#66728A', O: '#F0503C', N: '#3D6BF2', Fe: '#C3C9D6', S: '#FFE14D', Cl: '#2FA84F', K: '#9B5CF0', Na: '#B48CFF', Mn: '#F06BD6', Ca: '#1FA8A0', Mg: '#7BC96F', Al: '#AEB9C7', Cu: '#D9793A', P: '#FF8A3D', Zn: '#8C9BB5', Ag: '#DDE3EA', I: '#6B3FA0', Br: '#A33B2A', F: '#BFF05A', Si: '#D8B88A' };

const $ = (id) => document.getElementById(id);
const state = { examples: {}, data: null, how: false, big: false, width: window.innerWidth, hot: '' };

// Text goes in as text nodes, never as markup.
function h(tag, props, ...kids) {
  const svg = tag === 'svg' || tag === 'path' || tag === 'polygon';
  const el = svg ? document.createElementNS('http://www.w3.org/2000/svg', tag) : document.createElement(tag);
  for (const [k, v] of Object.entries(props || {})) {
    if (v === undefined || v === false || v === null || v === '') continue;
    if (k === 'style') Object.assign(el.style, v);
    else if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
    else el.setAttribute(k, v === true ? '' : v);
  }
  el.append(...kids.flat(Infinity).filter((c) => c !== null && c !== undefined && c !== false && c !== ''));
  return el;
}

function paint(e) {
  const bg = PAINT[e] || '#8FA3B8';
  const rgb = [1, 3, 5].map((i) => parseInt(bg.slice(i, i + 2), 16));
  const d = '#' + rgb.map((v) => Math.round(v * 0.5).toString(16).padStart(2, '0')).join('');
  return { bg, d, fg: rgb[0] * 0.3 + rgb[1] * 0.59 + rgb[2] * 0.11 > 140 ? '#1B1408' : '#FFFFFF' };
}
const depth = (color, n, step, unit) => Array.from({ length: n }, (_, i) => `-${((i + 1) * step).toFixed(3)}${unit} ${((i + 1) * step).toFixed(3)}${unit} 0 ${color}`).join(',');

const elementName = (e) => state.data.elements[e]?.name || e;
const plural = (n, word) => `${n} ${word}${n === 1 ? '' : 's'}`;

const pieces = (f) => [...f.matchAll(/([A-Z][a-z]?|[()[\]])(\d*)/g)].map((m) => ({ s: m[1], n: m[2] }));
const wide = (f, c) => pieces(f).reduce((t, p) => t + (/[()[\]]/.test(p.s) ? 0.42 : 1.06) + (p.n ? 0.22 + 0.23 * p.n.length : 0.13), c > 1 ? 0.27 + 0.46 * String(c).length : 0);

function tiles(formula) {
  return pieces(formula).map((p, i, all) => {
    const last = i === all.length - 1;
    const after = last ? '0' : '0.5em';
    const count = p.n && h('span', { class: 'count', style: { margin: `0 ${after} -0.1em 0.2em` } }, p.n);
    if (/[()[\]]/.test(p.s)) return [h('span', { class: 'paren', style: { margin: `0 ${p.s === '(' || p.s === '[' ? '0.24em' : '0.04em'} 0 0.06em` } }, p.s), count];
    const c = paint(p.s);
    return [h('span', { class: 'el facet', 'data-el': p.s, style: { marginRight: p.n || last ? '0' : '0.19em', backgroundColor: c.bg, color: c.fg, boxShadow: depth(c.d, 13, 0.0085, 'em') } }, h('span', null, p.s)), count];
  });
}

const chip = (e) => {
  const c = paint(e);
  return h('span', { class: 'chip facet', 'aria-hidden': 'true', style: { backgroundColor: c.bg, color: c.fg, boxShadow: depth(c.d, 5, 1, 'px') } }, e);
};

function coefficients(d) {
  if (d.cmd === 'balance') return d.ok ? [...d.result.reactants, ...d.result.products].map((t) => t.coef) : d.species.map(() => 1);
  return d.species.map((s) => s.coef);
}

function tally(d) {
  const coefs = coefficients(d);
  const symbols = [...new Set(d.species.flatMap((s) => Object.keys(s.counts)))];
  const sum = (e, from, to) => d.species.slice(from, to).reduce((t, s, i) => t + (s.counts[e] || 0) * coefs[from + i], 0);
  return symbols.map((e) => ({ sym: e, left: sum(e, 0, d.reactants), right: sum(e, d.reactants, d.species.length) }));
}

function headline(d) {
  if (d.cmd === 'balance' && d.ok) return ['Balanced.', d.warnings.join(' ')];
  if (d.cmd === 'check' && d.ok) {
    if (d.result.balanced) return ['Balanced.', d.warnings.join(' ') || ''];
    return ['Not balanced yet.', tally(d).filter((a) => a.left !== a.right).map((a) => `${elementName(a.sym)} has ${a.left} before and ${a.right} after.`).join(' ')];
  }
  if (d.ok && d.cmd === 'help') return d.arg ? [d.arg, HELP[d.arg]] : ['Five commands.', 'Pick one to try it.'];
  if (d.ok) {
    const s = d.species[0];
    const atoms = Object.values(s.counts).reduce((a, b) => a + b, 0);
    return [s.name || (Object.keys(s.counts).length === 1 ? elementName(Object.keys(s.counts)[0]) : s.formula), `${plural(atoms, 'atom')}, ${plural(Object.keys(s.counts).length, 'element')}.`];
  }
  const { error } = d;
  const hint = error.hint || '';
  if (!d.raw) return ['Type a command.', hint];
  if (!d.cmd) return ['That isn’t a command.', 'Start with balance, check, molar_mass, analyze or help.'];
  if (!d.arg) return ['It needs something to work on.', `Try ${state.examples[d.cmd]}.`];
  if (error.kind === 'balance') {
    if (/^Not unique/.test(error.message)) return ['There’s more than one answer.', 'Type your own numbers and use check instead of balance.'];
    return ['This can’t balance.', `${error.message}. ${hint}`];
  }
  const where = error.column ? ` (column ${error.column})` : '';
  return [error.kind === 'syntax' ? `That line doesn’t parse${where}.` : error.message, error.kind === 'syntax' ? `${error.message.replace(/\.?$/, '.')} ${hint}` : hint];
}

function reaction(d) {
  const coefs = coefficients(d);
  const room = Math.min(1360, state.width - 48);
  const total = d.species.reduce((t, s, i) => t + wide(s.formula, coefs[i]), 0) + 0.95 * (d.species.length - 1) + 0.3;
  const unit = Math.max(room < 700 ? 36 : 26, Math.min(room < 700 ? 62 : 112, room / total));
  const items = d.species.map((s, i) => {
    const name = s.name || (d.elements[s.formula] ? elementName(s.formula) : '');
    const said = `${coefs[i] > 1 ? coefs[i] + ' ' : ''}${s.formula}, ${Object.entries(s.counts).map(([e, n]) => `${n} ${elementName(e).toLowerCase()}`).join(', ')}`;
    const arrow = () => h('div', { class: 'operator' }, h('svg', { 'aria-hidden': 'true', viewBox: '0 0 62 46', style: { width: '0.6em', height: '0.45em' } }, h('polygon', { points: '0,16 32,16 32,0 62,23 32,46 32,30 0,30', fill: 'currentColor' })));
    return [
      i > 0 && (i === d.reactants ? arrow() : h('div', { class: 'operator' }, h('span', null, '+'))),
      h('button', { type: 'button', class: 'substance', 'aria-label': said, title: 'Analyze ' + s.formula, onclick: () => run('analyze ' + s.formula) },
        h('span', { class: 'formula' }, coefs[i] > 1 && h('span', { class: 'coef' }, String(coefs[i])), tiles(s.formula)),
        h('span', { class: 'name-slot', style: { opacity: name ? '1' : '0' } }, h('span', { class: 'name', style: { fontSize: unit < 50 ? '13px' : '15px' } }, name))),
    ];
  });
  return h('div', { class: 'reaction', role: 'group', 'aria-label': 'Substances. Choose one to analyze it.', style: { fontSize: unit.toFixed(1) + 'px' } }, h('div', null, items));
}

const card = (...kids) => h('section', { class: 'card' }, h('div', { class: 'tile' }, ...kids));

function countCard(d) {
  const rows = tally(d);
  const most = Math.max(...rows.map((a) => Math.max(a.left, a.right)));
  const phone = state.width < 700;
  const cell = phone ? 9 : most > 6 ? 21 : 32;
  const gap = phone ? 4 : 9;
  const perRow = Math.min(phone ? 6 : 10, most);
  const bars = (a, n, dir) => {
    const c = paint(a.sym);
    const top = Math.max(a.left, a.right);
    const blocks = top <= 60; // beyond this, draw one long bar
    const size = { flex: blocks ? `0 0 ${cell}px` : '1', height: cell + 'px', borderRadius: phone ? '2px' : '4px' };
    const solid = () => h('span', { class: 'facet', style: { ...size, backgroundColor: c.bg, boxShadow: depth(c.d, phone ? 2 : most > 6 ? 4 : 5, 1, 'px') } });
    const cells = blocks ? Array.from({ length: top }, (_, i) => (i < n ? solid() : h('span', { style: { ...size, border: '1.5px dashed #86868B' } }))) : [solid()];
    const width = blocks ? perRow * (cell + gap) - gap + 'px' : Math.max(6, (n / most) * 100) + '%';
    return h('span', { class: 'bars', 'aria-hidden': 'true', style: { justifyContent: dir === 'row' ? 'flex-start' : 'flex-end' } },
      h('span', { style: { width, display: 'flex', flexWrap: 'wrap', flexDirection: dir, gap: gap + 'px' } }, cells));
  };
  return card(
    h('div', { class: 'tally head' }, h('span', null, 'Before'), h('span', { class: 'tally-name' }), h('span', { style: { textAlign: 'right' } }, 'After')),
    rows.map((a) => {
      const tone = a.left === a.right ? '#F5F5F7' : '#FF6961';
      return h('div', { class: 'tally', 'data-el': a.sym },
        h('div', { class: 'side' }, h('span', { class: 'total num', style: { textAlign: 'left', color: tone } }, String(a.left)), bars(a, a.left, 'row-reverse')),
        h('span', { class: 'tally-name' }, chip(a.sym), elementName(a.sym)),
        h('div', { class: 'side' }, bars(a, a.right, 'row'), h('span', { class: 'total num', style: { textAlign: 'right', color: tone } }, String(a.right))));
    }),
  );
}

function formulaCard(d) {
  const s = d.species[0];
  const full = d.cmd === 'analyze';
  const rows = full ? d.result.elements : d.result.breakdown.map((b) => ({ element: b.element, count: b.count, mass: b.subtotal }));
  const size = Math.min(88, (state.width < 700 ? state.width - 150 : 470) / wide(s.formula, 1));
  return card(
    h('div', { class: 'pickrow' },
      h('div', null, h('div', { class: 'formula', style: { fontSize: size.toFixed(1) + 'px', lineHeight: '1' } }, tiles(s.formula))),
      h('div', null,
        h('p', { class: 'muted', style: { margin: '0', fontSize: '19px', lineHeight: '1.3' } }, 'Molar mass'),
        h('p', { class: 'mass num' }, d.result.molar_mass.toFixed(2), h('span', null, 'g/mol')))),
    full && h('div', { class: 'share', 'aria-hidden': 'true' }, rows.map((m) => {
      const c = paint(m.element);
      return h('span', { class: 'facet', 'data-el': m.element, style: { flexGrow: (m.mass / d.result.molar_mass).toFixed(5), backgroundColor: c.bg, boxShadow: depth(c.d, 5, 1, 'px') } });
    })),
    h('div', { style: { marginTop: '24px' } }, rows.map((m) => h('div', { class: 'li', 'data-el': m.element },
      chip(m.element),
      h('span', { style: { fontSize: '19px', fontWeight: '600' } }, elementName(m.element)),
      h('span', { class: 'muted' }, full ? `${plural(m.count, 'atom')}, ${m.mass.toFixed(2)} g` : `${m.count} × ${d.elements[m.element].mass}`),
      h('span', { class: 'num', style: { textAlign: 'right', fontSize: '28px', lineHeight: '1.1' } }, full ? m.percent.toFixed(2) + '%' : m.mass.toFixed(2) + ' g')))),
  );
}

function helpCard(d) {
  return card(Object.keys(HELP).filter((n) => !d.arg || n === d.arg).map((n) =>
    h('button', { type: 'button', class: 'help', onclick: () => run(state.examples[n]) },
      h('strong', null, n), h('span', { class: 'muted' }, d.arg ? 'Try it:' : HELP[n]), h('span', { class: 'mono' }, state.examples[n]))));
}


function plant(root, step, tall) {
  const nodes = [];
  let lines = '';
  let deep = 0;
  const mid = (n) => n.x + n.w / 2;
  const measure = (n) => {
    n.w = Math.max(24, Math.max(n.text.length, (n.more || '').length) * (tall ? 8.8 : 8.2) + 14);
    n.span = Math.max(n.w + 10, (n.kids || []).reduce((t, k) => t + measure(k), 0));
    return n.span;
  };
  const put = (n, left, level) => {
    const kids = n.kids || [];
    let at = left + (n.span - kids.reduce((t, k) => t + k.span, 0)) / 2;
    for (const k of kids) { put(k, at, level + 1); at += k.span; }
    n.x = kids.length ? (mid(kids[0]) + mid(kids[kids.length - 1])) / 2 - n.w / 2 : left + (n.span - n.w) / 2;
    n.y = level * step;
    n.h = n.more ? 46 : 28;
    deep = Math.max(deep, n.y + n.h);
    nodes.push(n);
    for (const k of kids) {
      const a = n.y + n.h;
      const m = (a + k.y) / 2;
      lines += `M${mid(n).toFixed(1)} ${a}C${mid(n).toFixed(1)} ${m} ${mid(k).toFixed(1)} ${m} ${mid(k).toFixed(1)} ${k.y}`;
    }
  };
  measure(root);
  put(root, 0, 0);
  return { nodes, lines, w: Math.ceil(root.span), h: deep + 14 };
}

function drawTree(root, said, step, tall) {
  const t = plant(root, step, tall);
  const room = Math.min(1080, state.width - 48) - (state.width < 760 ? 44 : 84);
  const fit = Math.max(0.4, Math.min(1, room / t.w));
  const nodes = t.nodes.map((n) => {
    const element = n.type === 'ELEMENT';
    const rule = !!n.kids || tall;
    const c = element ? paint(n.text) : { bg: n.field || !rule ? '#161618' : '#2C2C2F', fg: n.field || n.type === 'EOF' ? '#A1A1A6' : '#F5F5F7' };
    return h('span', { class: 'node mono', 'data-el': element && n.text, style: { left: n.x.toFixed(1) + 'px', top: n.y + 'px', width: n.w.toFixed(1) + 'px', height: n.h + 'px', background: c.bg, color: c.fg, borderColor: element || (rule && !n.field) ? 'transparent' : n.field ? '#161618' : '#48484D', fontSize: tall ? '14px' : '13px' } },
      h('span', null, n.text), h('span', { style: { fontWeight: '400' } }, n.more));
  });
  const zoom = fit < 1 && h('button', { type: 'button', class: 'outline zoom', onclick: () => { state.big = !state.big; render(); } }, state.big ? 'Fit to page' : 'Zoom in');
  return [zoom, h('div', { class: 'tree', role: 'img', 'aria-label': said },
    h('div', { style: { width: t.w + 'px', height: t.h + 'px', zoom: state.big ? '1' : fit.toFixed(3) } },
      h('svg', { 'aria-hidden': 'true' }, h('path', { d: t.lines, fill: 'none', stroke: '#5A5A5F', 'stroke-width': '1.5' })), nodes))];
}

function astTree(node, coefs = true) {
  if (node.node === 'Molecule') return { text: 'Molecule', more: `${node.formula}  {${Object.entries(node.counts).map(([e, n]) => `${e}: ${n}`).join(', ')}}` };
  if (node.node === 'Term') return { text: 'Term', more: 'coef ' + node.coef, kids: [astTree(node.molecule)] };
  if (node.node === 'Equation') return { text: 'Equation', kids: ['reactants', 'products'].map((k) => ({ text: k, field: true, kids: node[k].map((t) => astTree(t)) })) };
  if (node.node === 'HelpStmt') return { text: 'HelpStmt', kids: [{ text: 'topic', field: true, kids: [{ text: node.topic || 'None' }] }] };
  return { text: node.node, kids: [astTree(node.equation || node.molecule)] };
}

function solving(d) {
  const t = d.trace;
  const steps = [];
  const add = (title, ...body) => steps.push(h('div', { class: 'step' },
    h('div', { class: 'step-head' }, h('span', null, String(steps.length + 1)), h('h4', null, title)),
    h('div', { class: 'step-body' }, ...body)));
  const stop = t.error && h('p', { class: 'stop' }, t.error);
  if (t.guard) { add('Check the reaction', stop); return steps; }

  const labels = d.species.map((s) => s.formula);
  const abc = labels.map((_, i) => String.fromCharCode(97 + (i % 26)) + (i >= 26 ? Math.floor(i / 26) : ''));
  const rule = (k, v, e, minWidth = '3.2em') => h('p', { class: 'rule mono', 'data-el': e }, h('b', { style: { minWidth, color: e ? paint(e).bg : '#F5F5F7' } }, k), h('span', null, v));
  const terms = (e, from, to) => d.species.slice(from, to).map((s, i) => ({ k: s.counts[e] || 0, v: abc[from + i] })).filter((x) => x.k).map((x) => (x.k === 1 ? '' : x.k) + x.v).join(' + ');
  const named = (from, to) => labels.slice(from, to).map((f, i) => `${abc[from + i]} ${f}`).join(' + ');
  add('One rule per element',
    rule('', `${named(0, d.reactants)} -> ${named(d.reactants)}`, '', '0'),
    t.elements.map((e) => rule(e, `${terms(e, 0, d.reactants)} = ${terms(e, d.reactants)}`, e)));

  const matrix = (head, rows) => h('div', { class: 'scroll' }, h('div', { class: 'matrix mono', style: { gridTemplateColumns: `repeat(${head.length + 1}, auto)` } },
    h('span'), head.map((x) => h('span', { class: 'muted' }, x)), rows));
  add('Put the rules in a table', matrix(labels, t.matrix.map((row, i) => [
    h('span', { style: { color: paint(t.elements[i]).bg, fontWeight: '600' } }, t.elements[i]),
    row.map((v) => h('span', null, v))])));
  add('Simplify the table', matrix(abc, t.reduced.map((row, i) => [h('span'), row.map((v, j) => h('span', {
    style: t.pivots[i] === j ? { background: '#0071E3', color: '#FFFFFF', fontWeight: '600' } : v === '0' ? { color: '#6E6E73' } : {},
  }, v))])), stop);
  if (t.error) return steps;
  const lines = [t.vector.join(' : ')];
  if (t.vector.join() !== t.coefs.join()) lines.push(t.coefs.join(' : '));
  add('Read the numbers', lines.map((v) => rule('', v, '', '0')));
  return steps;
}

function table(head, rows) {
  const cell = (text, e, k, color) => h('span', { 'data-el': e, style: { textAlign: k ? 'right' : 'left', color } }, text);
  return h('div', { class: 'scroll' }, h('div', { class: 'table mono', style: { gridTemplateColumns: `repeat(${head.length}, auto)` } },
    head.map((x, k) => cell(x, '', k, '#A1A1A6')),
    rows.map((row) => row.map((v, k) => cell(v, row[0], k, k ? '' : paint(row[0]).bg)))));
}

function stages(d) {
  const out = [];
  const add = (title, file, ...body) => {
    if (out.length) out.push(h('div', { class: 'link', 'aria-hidden': 'true' }, h('svg', { width: '24', height: '52', viewBox: '0 0 24 52' }, h('path', { d: 'M12 4V46M5 39l7 7 7-7', fill: 'none', stroke: '#86868B', 'stroke-width': '2', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }))));
    out.push(h('div', { class: 'stage' }, h('div', { class: 'stage-head' }, h('h3', null, title), h('span', { class: 'mono' }, file)), ...body));
    return out[out.length - 1];
  };
  const fail = (stage) => { stage.classList.add('failed'); };
  const stop = () => {
    const last = out[out.length - 1];
    fail(last);
    last.append(h('p', { class: 'stop' }, headline(d).join(' ')));
    return out;
  };
  const code = (text, extra = '') => h('p', { class: `code mono ${extra}` }, text);

  if (d.cmd && d.raw !== d.line) { add('Typed', 'web page', code(d.raw)); add('Input, cleaned up', 'webapp/view.py', code(d.line)); }
  else add('Input', 'run(text)', code(d.line));
  add('Tokens', 'ChemLexer', h('div', { class: 'tokens' }, d.tokens.map((t) => {
    const e = t.type === 'ELEMENT' && d.elements[t.text] ? t.text : '';
    return h('span', { class: 'token', 'data-el': e, style: e ? { background: paint(e).bg, color: paint(e).fg } : {} }, h('b', { class: 'mono' }, t.text), h('small', null, t.type));
  })));
  if (!d.cmd || d.tokens.at(-1)?.type !== 'EOF') return stop();
  if (!d.tree) { add('Parse tree', 'ChemParser'); return stop(); }
  add('Parse tree', 'ChemParser', drawTree(structuredClone(d.tree), 'Parse tree of ' + d.line, 54, false));
  if (!d.ast) { add('AST', 'AstBuilder'); return stop(); }
  add('AST', 'AstBuilder', drawTree(astTree(d.ast), 'Syntax tree of ' + d.line, 74, true));

  if (d.cmd === 'check' && d.ok) {
    add('Count', 'CheckOp', table(['', 'Before', 'After', ''], tally(d).sort((a, b) => (a.sym < b.sym ? -1 : 1)).map((a) => [a.sym, String(a.left), String(a.right), a.left === a.right ? 'same' : 'different'])));
  }
  if (d.trace) {
    const stage = add(d.cmd === 'check' ? 'Solve, to suggest the right numbers' : 'Solve', 'balancer.py', solving(d));
    if (d.trace.error && d.cmd === 'balance') { fail(stage); return out; }
  }
  if (!d.ok) { add('Calculate', 'ops.py'); return stop(); }
  if (d.cmd === 'molar_mass' || d.cmd === 'analyze') {
    const full = d.cmd === 'analyze';
    const rows = full ? d.result.elements.map((e) => ({ ...e, subtotal: e.mass })) : d.result.breakdown;
    add('Calculate', full ? 'AnalyzeOp' : 'MolarMassOp',
      table(['', 'Atoms', 'Mass', 'Total', ...(full ? ['Share'] : [])], rows.map((r) => [r.element, String(r.count), String(d.elements[r.element].mass), r.subtotal.toFixed(2), ...(full ? [r.percent.toFixed(2) + '%'] : [])])),
      h('p', { class: 'note' }, h('span', null, 'Sum'), h('span', { class: 'mono' }, d.result.molar_mass.toFixed(2) + ' g/mol')));
  }
  if (d.cmd === 'help') add('Look up', 'HelpOp', code(d.arg ? `HELP_TOPICS["${d.arg}"]` : 'HELP_TOPICS'));
  add('Output', 'format_result', code(d.printed, d.cmd === 'help' ? 'output wrap' : 'output'));
  return out;
}


function renderCommands() {
  $('commands').replaceChildren(...Object.keys(ICONS).map((n) => h('button', { type: 'button', class: 'command', 'aria-pressed': String(state.data?.cmd === n), onclick: () => run(state.examples[n]) },
    h('span', { class: 'disc' }, h('svg', { 'aria-hidden': 'true', width: '32', height: '32', viewBox: '0 0 24 24' }, h('path', { d: ICONS[n], fill: 'none', stroke: 'currentColor', 'stroke-width': '1.7', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }))),
    h('span', { class: 'label' }, n))));
}

function render() {
  const d = state.data;
  if (!d) return;
  renderCommands();
  const [title, sub] = headline(d);
  const fix = d.cmd === 'check' && d.ok && !d.result.balanced && d.result.suggestion;
  const equation = d.species.length && (d.cmd === 'balance' || d.cmd === 'check');
  $('answer').replaceChildren(...[
    h('h2', null, title),
    sub && h('p', { class: 'subline' }, sub),
    fix && h('button', { type: 'button', class: 'primary fix', onclick: () => run('check ' + fix) }, 'Use ' + fix),
    equation && reaction(d),
  ].filter(Boolean));

  let cards = null;
  if (d.cmd === 'check' && d.species.length) cards = countCard(d);
  else if (d.ok && (d.cmd === 'molar_mass' || d.cmd === 'analyze')) cards = formulaCard(d);
  else if (d.ok && d.cmd === 'help') cards = helpCard(d);
  $('cards').replaceChildren(...(cards ? [cards] : []));

  $('how').textContent = state.how ? 'Hide how it works' : 'Show how it works';
  $('how').setAttribute('aria-expanded', String(state.how));
  $('stages').hidden = !state.how;
  $('stages').replaceChildren(h('div', null, state.how ? stages(d) : []));
  state.hot = '';
}

function fit(input) { input.classList.toggle('long', input.value.length > 58); }

let latest = 0;
async function run(text) {
  const input = $('reaction');
  input.value = text;
  fit(input);
  const ticket = ++latest;
  try {
    const res = await fetch('/api/run', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text }) });
    const data = await res.json();
    if (ticket !== latest) return;
    if (!res.ok) throw new Error(data.error);
    state.data = data;
    if (data.cmd) input.value = data.line;
    render();
  } catch (err) {
    if (ticket !== latest) return;
    state.data = null;
    $('answer').replaceChildren(h('h2', null, 'Something went wrong.'), h('p', { class: 'subline' }, err.message));
    $('cards').replaceChildren();
    $('stages').replaceChildren();
  }
}

function highlight(e) {
  if (e === state.hot) return;
  state.hot = e;
  for (const el of document.querySelectorAll('[data-el]')) el.classList.toggle('dim', !!e && el.dataset.el !== e);
}

$('form').addEventListener('submit', (e) => { e.preventDefault(); run($('reaction').value); });
$('reaction').addEventListener('input', (e) => fit(e.target));
$('how').addEventListener('click', () => { state.how = !state.how; render(); });
document.addEventListener('mouseover', (e) => highlight(e.target.closest('[data-el]')?.dataset.el || ''));
window.addEventListener('resize', () => { if (window.innerWidth !== state.width) { state.width = window.innerWidth; render(); } });

fetch('/api/examples').then((r) => r.json()).then((examples) => {
  state.examples = examples;
  run(examples.balance);
});
