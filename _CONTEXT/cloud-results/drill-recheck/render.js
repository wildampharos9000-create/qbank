// Drill recheck: render every generated problem with the app's own code (web/js/drill.js),
// three seeded draws each, so a checker can solve the same numbers independently.
// usage: node render.js  -> items.json (one entry per problem) and prints a short count
const fs = require('fs'), path = require('path'), vm = require('vm');
const APP = path.resolve(__dirname, '../../../QBank App');
const src = fs.readFileSync(path.join(APP, 'web/js/drill.js'), 'utf8');
const ctx = { QBUI: { h() {}, toast() {}, route() {}, setTitle() {} }, QBDB: {}, window: {}, document: {}, console, Math, JSON };
vm.createContext(ctx); vm.runInContext(src + '\nthis.QBDrill = QBDrill;', ctx);
const D = ctx.QBDrill;
let seed = 20261125; const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
const files = fs.readdirSync(path.join(APP, 'drillbank')).filter(f => /^(units|md1)-.*\.json$/.test(f)).sort();
const out = []; let nullCount = 0;
for (const f of files) {
  const d = JSON.parse(fs.readFileSync(path.join(APP, 'drillbank', f), 'utf8'));
  for (const raw of d.items) {
    const it = JSON.parse(JSON.stringify(raw)); it.topic = d.id;
    if (it.type === 'numeric' && !it.parts) it.parts = [{ ask: raw.ask || '', hint: raw.hint, work: raw.work, answers: [raw.ans] }];
    const draws = [];
    for (let i = 0; i < 3; i++) {
      const x = D.instantiate(it, rnd);
      if (!x) { nullCount++; draws.push(null); continue; }
      draws.push({ stem: x.stem, given: x.given, parts: x.parts.map(p => ({ ask: p.ask, work: p.work, answers: p.answers.map(a => ({ label: a.label, value: a.value, unit: a.unit, dp: a.dp, tol: a.tol })) })) });
    }
    const sets = new Set(); if (it.vars) for (let i = 0; i < 300; i++) { const x = D.instantiate(it, rnd); if (x) sets.add(JSON.stringify(x.parts.map(p => p.answers.map(a => a.value))) + x.stem); }
    out.push({ key: d.id + '|' + raw.id, file: f, tier: raw.tier, vars: raw.vars, calc: raw.calc, ensure: raw.ensure, fixed: !raw.vars, distinct300: it.vars ? sets.size : null, draws });
  }
}
fs.writeFileSync(path.join(__dirname, 'items.json'), JSON.stringify(out, null, 1));
console.log(out.length, 'problems;', nullCount, 'failed draws;', out.filter(o => o.distinct300 !== null && o.distinct300 < 10).map(o => o.key + ':' + o.distinct300).join(' '));
