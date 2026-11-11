/* Drills: step-by-step numeric practice with an on-screen calculator keypad.
 *
 * Data: data/drills.json  { drills: [ { id, title, lesson, subject, reviewer,
 *   sections: [ { title, items: [ item ] } ] } ] }
 *   numeric item: { id, type:'numeric', title?, stem, given?, parts: [ { ask, hint, work,
 *                   answers: [ { label (TeX), value, unit, tol (relative) | int:true, dp } ] } ] }
 *   recall item:  { id, type:'recall', ask, reveal }
 *   numeric item with fresh numbers every time it is shown (no fixed values to memorise):
 *     vars:   { rp: { min: 6, max: 14, step: 2 }, Pr1: { pick: [1.386, 1.2311] } }
 *     calc:   { Pr2: "rp*Pr1", eta: "1 - 1/rp^0.2857" }      worked out in this order
 *     ensure: [ "Pr2 > 5" ]                                    optional; numbers are redrawn until all hold
 *     In stem, given, ask, hint and work write {{rp}} or {{Pr2:2}} (2 decimal places) to show a value.
 *     An answer's value is then a name or a formula: { label, value: "Pr2", unit, dp }.
 *     Formulas: + - * / ^ ( ), sqrt ln log exp abs min max round(x, dp), sin cos tan (radians),
 *     sind cosd tand (degrees), asin acos atan, pi.
 * Progress: kv 'drillProgress' = { drillId: { itemId: { ok, tries, at } } }
 */
var QBDrill = (function () {
  'use strict';
  var h = QBUI.h, toast = QBUI.toast;
  var _drills = null;           // id -> drill
  var _prog = null;             // drillProgress
  var _run = null;              // active run

  // ---------- data ----------
  function load() {
    if (_drills) return Promise.resolve(_drills);
    var pData = fetch('data/drills.json').then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .catch(function () { return { drills: [] }; });
    var pProg = QBDB.get('kv', 'drillProgress').then(function (v) { return v || {}; });
    return Promise.all([pData, pProg]).then(function (r) {
      _drills = {};
      (r[0].drills || []).forEach(function (d) { _drills[d.id] = d; });
      _prog = r[1];
      return _drills;
    });
  }
  function list() { return _drills ? Object.keys(_drills).map(function (k) { return _drills[k]; }) : []; }
  function saveProg() { return QBDB.set('kv', 'drillProgress', _prog); }
  function progOf(id) { return (_prog[id] = _prog[id] || {}); }
  function allItems(d) {
    var out = [];
    d.sections.forEach(function (s, si) { s.items.forEach(function (it) { out.push({ sec: si, item: it }); }); });
    return out;
  }
  function stats(d, items) {
    var p = progOf(d.id), done = 0, right = 0;
    (items || allItems(d)).forEach(function (x) {
      var r = p[x.item.id];
      if (r) { done++; if (r.ok) right++; }
    });
    return { done: done, right: right, total: (items || allItems(d)).length };
  }

  // ---------- math ----------
  // Expressions as typed on the keypad: + − × ÷ ^ ( ) √ ln log π E (×10^n), implicit ×.
  function evaluate(src) {
    var s = String(src || '').replace(/\s+/g, '');
    if (!s) return NaN;
    var toks = [], i = 0, m;
    while (i < s.length) {
      var rest = s.slice(i);
      if ((m = /^(\d+\.?\d*|\.\d+)(E[−\-+]?\d+)?/.exec(rest))) {
        toks.push({ t: 'n', v: parseFloat(m[0].replace('−', '-')) }); i += m[0].length; continue;
      }
      if ((m = /^(ln|log|√)/.exec(rest))) { toks.push({ t: 'f', v: m[0] }); i += m[0].length; continue; }
      var c = s[i];
      if (c === 'π') { toks.push({ t: 'n', v: Math.PI }); i++; continue; }
      if ('+−-×*÷/^()'.indexOf(c) >= 0) {
        toks.push({ t: 'o', v: c === '−' ? '-' : c === '×' ? '*' : c === '÷' ? '/' : c }); i++; continue;
      }
      return NaN;
    }
    var p = 0;
    function peek() { return toks[p]; }
    function isStart(t) { return t && (t.t === 'n' || t.t === 'f' || (t.t === 'o' && t.v === '(')); }
    function expr() {
      var v = term();
      while (peek() && peek().t === 'o' && (peek().v === '+' || peek().v === '-')) {
        var o = toks[p++].v, r = term();
        v = o === '+' ? v + r : v - r;
      }
      return v;
    }
    function term() {
      var v = unary();
      for (;;) {
        var t = peek();
        if (t && t.t === 'o' && (t.v === '*' || t.v === '/')) { p++; var r = unary(); v = t.v === '*' ? v * r : v / r; }
        else if (isStart(t)) v = v * unary();           // implicit multiplication: 2(3), 2π, 3√(2)
        else return v;
      }
    }
    function unary() {
      var t = peek();
      if (t && t.t === 'o' && (t.v === '-' || t.v === '+')) { p++; var v = unary(); return t.v === '-' ? -v : v; }
      return power();
    }
    function power() {
      var b = primary();
      var t = peek();
      if (t && t.t === 'o' && t.v === '^') { p++; return Math.pow(b, unary()); }
      return b;
    }
    function primary() {
      var t = toks[p++];
      if (!t) throw 0;
      if (t.t === 'n') return t.v;
      if (t.t === 'f') {
        var arg;
        if (peek() && peek().v === '(') { p++; arg = expr(); if (peek() && peek().v === ')') p++; }
        else arg = power();
        if (t.v === '√') return Math.sqrt(arg);
        if (t.v === 'ln') return Math.log(arg);
        return Math.log(arg) / Math.LN10;
      }
      if (t.v === '(') { var v = expr(); if (peek() && peek().v === ')') p++; return v; }   // missing ")" at the end is forgiven
      throw 0;
    }
    try {
      var v = expr();
      if (p < toks.length) return NaN;
      return isFinite(v) ? v : NaN;
    } catch (e) { return NaN; }
  }
  function fmtNum(v, dp) {
    if (!isFinite(v)) return '';
    if (dp != null) return Number(v).toLocaleString('en-US', { minimumFractionDigits: dp, maximumFractionDigits: dp });
    var a = Math.abs(v);
    if (a >= 1000) return Number(v).toLocaleString('en-US', { maximumFractionDigits: 1 });
    if (a >= 1) return String(+v.toFixed(3));
    if (a === 0) return '0';
    return String(+v.toPrecision(4));
  }
  // 'ok' | 'unit' (right number, wrong unit) | 'no'
  function grade(v, a) {
    if (!isFinite(v)) return 'no';
    var x = a.value;
    function near(y) {
      if (a.int) return Math.abs(y - x) < 1e-9;
      return Math.abs(y - x) <= (a.tol != null ? a.tol : 0.01) * Math.abs(x) + 1e-9;
    }
    if (near(v)) return 'ok';
    if (a.unit === '%' && near(v * 100)) return 'ok';            // typed 0.1184 for 11.84 %
    if (near(v * 1000) || near(v / 1000)) return 'unit';         // kW vs MW, kPa vs MPa
    return 'no';
  }
  // ---------- items with fresh numbers ----------
  var FN = {
    sqrt: Math.sqrt, ln: Math.log, log: function (x) { return Math.log(x) / Math.LN10; }, exp: Math.exp, abs: Math.abs,
    sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan,
    sind: function (x) { return Math.sin(x * Math.PI / 180); }, cosd: function (x) { return Math.cos(x * Math.PI / 180); },
    tand: function (x) { return Math.tan(x * Math.PI / 180); },
    min: Math.min, max: Math.max,
    round: function (x, dp) { var k = Math.pow(10, dp || 0); return Math.round(x * k) / k; }
  };
  // A formula with names: calc('rp*Pr1', { rp: 10, Pr1: 1.386 }) -> 13.86. NaN when it cannot be worked out.
  function calc(src, env) {
    var s = String(src), toks = [], i = 0, m;
    while (i < s.length) {
      var rest = s.slice(i);
      if ((m = /^\s+/.exec(rest))) { i += m[0].length; continue; }
      if ((m = /^(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?/.exec(rest))) { toks.push({ t: 'n', v: parseFloat(m[0]) }); i += m[0].length; continue; }
      if ((m = /^[A-Za-z_][A-Za-z0-9_]*/.exec(rest))) { toks.push({ t: 'id', v: m[0] }); i += m[0].length; continue; }
      if ((m = /^(<=|>=|[-+*\/^(),<>])/.exec(rest))) { toks.push({ t: 'o', v: m[0] }); i += m[0].length; continue; }
      return NaN;
    }
    var p = 0;
    function is(v) { return toks[p] && toks[p].t === 'o' && toks[p].v === v; }
    function cmp() {
      var v = sum();
      while (is('<') || is('>') || is('<=') || is('>=')) {
        var o = toks[p++].v, r = sum();
        v = (o === '<' ? v < r : o === '>' ? v > r : o === '<=' ? v <= r : v >= r) ? 1 : 0;
      }
      return v;
    }
    function sum() {
      var v = prod();
      while (is('+') || is('-')) { var o = toks[p++].v, r = prod(); v = o === '+' ? v + r : v - r; }
      return v;
    }
    function prod() {
      var v = unary();
      while (is('*') || is('/')) { var o = toks[p++].v, r = unary(); v = o === '*' ? v * r : v / r; }
      return v;
    }
    function unary() {
      if (is('-')) { p++; return -unary(); }
      if (is('+')) { p++; return unary(); }
      return power();
    }
    function power() {
      var b = atom();
      if (is('^')) { p++; return Math.pow(b, unary()); }
      return b;
    }
    function atom() {
      var t = toks[p++];
      if (!t) throw new Error('ended early');
      if (t.t === 'n') return t.v;
      if (t.t === 'o' && t.v === '(') { var v = cmp(); if (!is(')')) throw new Error('missing )'); p++; return v; }
      if (t.t === 'id') {
        if (is('(')) {
          var f = FN[t.v]; if (!f) throw new Error('unknown function ' + t.v);
          p++;
          var args = [];
          if (!is(')')) { args.push(cmp()); while (is(',')) { p++; args.push(cmp()); } }
          if (!is(')')) throw new Error('missing )'); p++;
          return f.apply(null, args);
        }
        if (t.v === 'pi') return Math.PI;
        if (env && Object.prototype.hasOwnProperty.call(env, t.v)) return env[t.v];
        throw new Error('unknown name ' + t.v);
      }
      throw new Error('unexpected ' + t.v);
    }
    try {
      var out = cmp();
      if (p < toks.length) return NaN;
      return typeof out === 'number' && isFinite(out) ? out : NaN;
    } catch (e) { return NaN; }
  }
  function draw(spec, rnd) {
    if (typeof spec === 'number') return spec;
    if (spec && spec.pick && spec.pick.length) return spec.pick[Math.floor(rnd() * spec.pick.length)];
    var step = spec.step || 1, n = Math.floor((spec.max - spec.min) / step + 1e-9);
    return +(spec.min + step * Math.floor(rnd() * (n + 1))).toPrecision(12);
  }
  // A copy of the item with numbers drawn, formulas worked out and {{name}} filled in.
  // Items without "vars" are returned unchanged. Returns null when the item's formulas do not work.
  function instantiate(it, rnd) {
    if (!it || !it.vars) return it;
    rnd = rnd || Math.random;
    var env = null, tries = 0, k, ok;
    for (; tries < 200; tries++) {
      env = {}; ok = true;
      for (k in it.vars) env[k] = draw(it.vars[k], rnd);
      for (k in (it.calc || {})) { env[k] = calc(it.calc[k], env); if (isNaN(env[k])) ok = false; }
      (it.ensure || []).forEach(function (c) { if (!(calc(c, env) > 0)) ok = false; });
      if (ok) break;
    }
    if (!ok) return null;
    function fill(txt) {
      if (typeof txt !== 'string') return txt;
      return txt.replace(/\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*(?::\s*(\d+))?\s*\}\}/g, function (all, name, dp) {
        if (!Object.prototype.hasOwnProperty.call(env, name)) return all;
        var v = env[name];
        return dp != null ? fmtNum(v, +dp) : String(+v.toPrecision(10));
      });
    }
    var bad = false;
    var out = { id: it.id, type: 'numeric', title: it.title, stem: fill(it.stem), given: fill(it.given), fresh: true };
    out.parts = (it.parts || []).map(function (pt) {
      return {
        ask: fill(pt.ask), hint: fill(pt.hint), work: fill(pt.work),
        answers: (pt.answers || []).map(function (a) {
          var b = {}, key;
          for (key in a) b[key] = a[key];
          if (typeof a.value === 'string') { b.value = calc(a.value, env); if (isNaN(b.value)) bad = true; }
          if (a.dp != null && !a.int) b.value = +b.value.toFixed(a.dp);     // graded against the value as shown
          return b;
        })
      };
    });
    return bad ? null : out;
  }

  function tex(src, display) {
    var span = h('span', { class: 'tex' });
    if (typeof katex !== 'undefined') {
      try { katex.render(src, span, { throwOnError: false, displayMode: !!display }); return span; } catch (e) { /* fall through */ }
    }
    span.textContent = src;
    return span;
  }
  function md(src) { return QBUI.renderMarkdown(src || ''); }

  // ---------- drill home ----------
  function renderHome(params, main) {
    load().then(function () {
      var d = _drills[params.get('id')];
      if (!d) { main.appendChild(h('div', { class: 'empty', text: 'This drill is not in the app.' })); return; }
      QBUI.setTitle(d.title);
      var st = stats(d);
      var pending = allItems(d).filter(function (x) { var r = progOf(d.id)[x.item.id]; return !r || !r.ok; });
      var missed = allItems(d).filter(function (x) { var r = progOf(d.id)[x.item.id]; return r && !r.ok; });

      main.appendChild(h('div', { class: 'hero' },
        h('div', { class: 'hero-kicker', text: [d.subject, d.lesson].filter(Boolean).join(' · ') }),
        h('div', { class: 'hero-title', text: d.title + ' drill' }),
        h('div', { class: 'hero-sub', text: st.total + ' questions · ' + st.done + ' done · ' + st.right + ' right' }),
        h('div', { class: 'meter' }, h('div', { style: 'width:' + (st.total ? Math.round(100 * st.right / st.total) : 0) + '%' }))));

      main.appendChild(h('button', {
        class: 'btn block', text: st.done === 0 ? 'Start' : (pending.length ? 'Continue · ' + pending.length + ' to go' : 'Go through it again'),
        onclick: function () { go(d.id, pending.length ? 'pending' : 'all'); }
      }));
      if (missed.length) main.appendChild(h('button', {
        class: 'btn secondary block', text: 'Practise the ' + missed.length + ' you missed',
        onclick: function () { go(d.id, 'missed'); }
      }));

      main.appendChild(h('div', { class: 'section-label', text: 'Sections' }));
      var g = h('div', { class: 'group' });
      d.sections.forEach(function (s, si) {
        var items = allItems(d).filter(function (x) { return x.sec === si; });
        var ss = stats(d, items);
        g.appendChild(h('button', { class: 'group-row nav', onclick: function () { go(d.id, 's' + si); } },
          h('div', { class: 'grow' },
            h('span', { class: 'title', text: s.title }),
            h('span', { class: 'sub', text: ss.total + ' · ' + (ss.done ? ss.right + ' right of ' + ss.done + ' done' : 'not started') })),
          ss.done === ss.total && ss.right === ss.total ? h('span', { class: 'tick', text: '✓' }) : null,
          h('span', { class: 'chev' })));
      });
      main.appendChild(g);

      var note = d.reviewer && QBStore.resolveWikilink(d.reviewer);
      if (note) {
        var g2 = h('div', { class: 'group' });
        g2.appendChild(h('button', { class: 'group-row nav', onclick: function () { location.hash = QBUI.noteHref(note); } },
          h('div', { class: 'grow' }, h('span', { class: 'title', text: 'Read the reviewer' }), h('span', { class: 'sub', text: note.title })),
          h('span', { class: 'chev' })));
        main.appendChild(g2);
      }
      if (st.done) main.appendChild(h('button', {
        class: 'link-btn danger', text: 'Clear my answers for this drill',
        onclick: function () {
          if (!confirm('Clear your answers for this drill?')) return;
          _prog[d.id] = {}; saveProg().then(function () { QBUI.navigate(); });
        }
      }));
    });
  }
  function go(id, mode) { location.hash = '#/drill/run?id=' + encodeURIComponent(id) + '&mode=' + mode; }

  // ---------- runner ----------
  function renderRun(params, main) {
    load().then(function () {
      var d = _drills[params.get('id')];
      if (!d) { main.appendChild(h('div', { class: 'empty', text: 'This drill is not in the app.' })); return; }
      var mode = params.get('mode') || 'all';
      var key = d.id + '|' + mode;
      if (!_run || _run.key !== key) {
        var items = allItems(d), p = progOf(d.id);
        if (mode === 'pending') items = items.filter(function (x) { var r = p[x.item.id]; return !r || !r.ok; });
        else if (mode === 'missed') items = items.filter(function (x) { var r = p[x.item.id]; return r && !r.ok; });
        else if (/^s\d+$/.test(mode)) items = items.filter(function (x) { return x.sec === +mode.slice(1); });
        if (!items.length) items = allItems(d);
        _run = { key: key, drill: d, items: items, idx: 0, firstTry: 0, missed: [] };
      }
      QBUI.setTitle(d.title);
      showItem(main);
    });
  }

  function showItem(main) {
    var r = _run;
    main.innerHTML = '';
    if (r.idx >= r.items.length) return summary(main);
    var ref = r.items[r.idx], it = ref.item, d = r.drill;
    if (it.vars) {
      it = instantiate(it);
      if (!it) { toast('This drill item has a formula that does not work; skipped.'); r.idx++; return showItem(main); }
    }
    window.scrollTo(0, 0);

    main.appendChild(h('div', { class: 'drill-top' },
      h('div', { class: 'drill-count', text: d.sections[ref.sec].title + ' · ' + (r.idx + 1) + ' of ' + r.items.length }),
      h('div', { class: 'meter thin' }, h('div', { style: 'width:' + Math.round(100 * r.idx / r.items.length) + '%' }))));

    var card = h('div', { class: 'drill-card' });
    main.appendChild(card);
    if (it.title) card.appendChild(h('div', { class: 'drill-title', text: it.title }));

    if (it.type === 'recall') return recallItem(main, card, it);
    numericItem(main, card, it);
  }

  function record(it, ok, tries) {
    var p = progOf(_run.drill.id);
    p[it.id] = { ok: !!ok, tries: tries || 0, at: Date.now() };
    if (ok) _run.firstTry++; else _run.missed.push(it.id);
    saveProg();
  }
  function next(main) { _run.idx++; showItem(main); }

  function recallItem(main, card, it) {
    card.classList.add('recall');
    card.appendChild(h('div', { class: 'drill-ask' }, md(it.ask)));
    var ans = h('div', { class: 'drill-reveal', hidden: 'hidden' }, md(it.reveal));
    card.appendChild(ans);
    var bar = h('div', { class: 'drill-actions' });
    var show = h('button', { class: 'btn block', text: 'Show answer', onclick: function () {
      ans.hidden = false; bar.innerHTML = '';
      bar.appendChild(h('div', { class: 'btnrow' },
        h('button', { class: 'btn secondary', text: 'Not yet', onclick: function () { record(it, false, 1); next(main); } }),
        h('button', { class: 'btn', text: 'I knew it', onclick: function () { record(it, true, 0); next(main); } })));
    } });
    bar.appendChild(show);
    main.appendChild(bar);
  }

  function numericItem(main, card, it) {
    card.appendChild(h('div', { class: 'drill-stem' }, md(it.stem)));
    if (it.given) {
      // one state per line: the given strings separate states with "; " and ". "
      var givenMd = it.given.replace(/;\s+/g, '\n\n').replace(/\.\s+(?=[A-Z0-9$])/g, '.\n\n');
      var gv = h('details', { class: 'drill-given', open: 'open' }, h('summary', { text: 'Given values' }), md(givenMd));
      card.appendChild(gv);
    }
    var done = h('div', { class: 'drill-done' });
    card.appendChild(done);
    var area = h('div', { class: 'drill-part' });
    card.appendChild(area);

    var pi = 0, wrongTotal = 0, revealed = false;
    var fields = [], focus = null, ans = null;
    var feedback = h('div', { class: 'drill-feedback' });
    var actions = h('div', { class: 'drill-actions' });
    main.appendChild(feedback);
    var pad = keypad(function (k) { press(k); });
    pad.insertBefore(actions, pad.firstChild);   // Check stays in reach above the keys
    main.appendChild(pad);
    var spacer = h('div', { class: 'pad-spacer' });
    main.appendChild(spacer);

    function setFocus(f, quiet) {
      fields.forEach(function (x) { x.box.classList.toggle('focus', x === f); });
      focus = f;
      pad.classList.toggle('open', !!f);
      sizeSpacer();
      if (f && !quiet && f.row.scrollIntoView) setTimeout(function () { f.row.scrollIntoView({ block: 'center', behavior: 'smooth' }); }, 30);
    }
    function sizeSpacer() { spacer.style.height = ((pad.offsetHeight || 0) + padCfg().lift + 24) + 'px'; }
    var relayT = null;
    pad._onLayout = function () {
      if (typeof spacer !== 'undefined' && spacer) sizeSpacer();
      // keep the box being typed into visible above the moved keypad
      clearTimeout(relayT);
      relayT = setTimeout(function () { if (focus && focus.row.scrollIntoView) focus.row.scrollIntoView({ block: 'center', behavior: 'smooth' }); }, 250);
    };
    function paintField(f) {
      // one span per character so a tap can put the caret between any two of them
      var ex = f.expr || '';
      if (f.pos == null || f.pos > ex.length) f.pos = ex.length;
      f.disp.innerHTML = '';
      for (var c = 0; c <= ex.length; c++) {
        if (c === f.pos) f.disp.appendChild(f.caret);
        if (c < ex.length) f.disp.appendChild(h('span', { class: 'ch', 'data-i': String(c), text: ex.charAt(c) }));
      }
      f.box.classList.toggle('empty', !f.expr);
      var v = evaluate(f.expr);
      var showPrev = f.expr && /[+−\-×÷^√lnogπ()E]/.test(f.expr.replace(/^−/, ''));
      f.prev.textContent = showPrev ? (isFinite(v) ? '= ' + fmtNum(v) : '…') : '';
    }
    function makeField(a, scratch) {
      var disp = h('span', { class: 'f-expr' });
      var prev = h('span', { class: 'f-prev' });
      var caret = h('span', { class: 'caret' });
      var box = h('div', { class: 'f-box empty', role: 'textbox', tabindex: '0' }, disp);
      var row = h('div', { class: 'f-row' + (scratch ? ' scratch' : '') },
        h('div', { class: 'f-label' }, scratch ? h('span', { text: 'Scratch' }) : tex(a.label)),
        h('div', { class: 'f-main' }, box, prev),
        h('div', { class: 'f-unit', text: scratch ? '' : (a.unit || '') }));
      var f = { a: a, box: box, disp: disp, prev: prev, row: row, expr: '', pos: 0, caret: caret, scratch: !!scratch, state: null };
      box.addEventListener('click', function (e) {
        if (f.locked) return;
        var t = e.target;
        if (t && t.classList && t.classList.contains('ch')) {
          var i = +t.getAttribute('data-i');
          var r = t.getBoundingClientRect ? t.getBoundingClientRect() : null;
          f.pos = (r && r.width && e.clientX > r.left + r.width / 2) ? i + 1 : i;
        } else if (focus === f) {
          f.pos = (f.expr || '').length;   // tap on empty space: caret to the end
        }
        setFocus(f, true);
        paintField(f);
      });
      return f;
    }
    function showPart() {
      var part = it.parts[pi];
      area.innerHTML = ''; feedback.innerHTML = ''; feedback.className = 'drill-feedback';
      fields = [];
      if (it.parts.length > 1) area.appendChild(h('div', { class: 'part-n', text: 'Step ' + (pi + 1) + ' of ' + it.parts.length }));
      area.appendChild(h('div', { class: 'drill-ask' }, md(part.ask)));
      var fl = h('div', { class: 'f-list' });
      part.answers.forEach(function (a) { var f = makeField(a); fields.push(f); fl.appendChild(f.row); });
      area.appendChild(fl);
      part._tries = 0;
      // short questions open the keypad straight away; long ones let you read first
      var long = (it.given || '').length + (it.stem || '').length > 260;
      if (long && pi === 0) setFocus(null); else setFocus(fields[0], pi === 0);
      fields.forEach(paintField);
      actionsFor('answer');
    }
    function addScratch() {
      var fl = area.querySelector('.f-list');
      if (!fl || fields.some(function (f) { return f.scratch; })) return;
      var f = makeField({}, true);
      fields.unshift(f); fl.insertBefore(f.row, fl.firstChild);
      setFocus(f); paintField(f);
    }
    function actionsFor(state) {
      actions.innerHTML = '';
      var part = it.parts[pi];
      if (state === 'answer') {
        var row = h('div', { class: 'btnrow' });
        row.appendChild(h('button', { class: 'btn secondary', text: 'Formula', onclick: function () { showHint(); } }));
        if (part._tries >= 2) row.appendChild(h('button', { class: 'btn secondary', text: 'Show answer', onclick: function () { reveal(); } }));
        row.appendChild(h('button', { class: 'btn', text: 'Check', onclick: function () { check(); } }));
        actions.appendChild(row);
      } else {
        var last = pi >= it.parts.length - 1;
        actions.appendChild(h('button', { class: 'btn block', text: last ? (_run.idx + 1 >= _run.items.length ? 'Finish' : 'Next question') : 'Next step',
          onclick: function () {
            if (!last) { lockDone(); pi++; showPart(); return; }
            record(it, !revealed && wrongTotal < 2, wrongTotal);
            next(main);
          } }));
      }
    }
    function showHint() {
      var part = it.parts[pi];
      if (!part.hint) { toast('No formula hint for this one.'); return; }
      var old = area.querySelector('.drill-hint'); if (old) { old.remove(); return; }
      area.insertBefore(h('div', { class: 'drill-hint' }, md(part.hint)), area.querySelector('.f-list'));
    }
    function workBlock(part, open) {
      if (!part.work) return null;
      var det = h('details', { class: 'drill-work' }, h('summary', { text: 'Working' }), md(part.work));
      if (open) det.open = true;
      return det;
    }
    function check() {
      var part = it.parts[pi];
      var graded = fields.filter(function (f) { return !f.scratch; });
      if (graded.some(function (f) { return !f.expr; })) { toast('Fill in every box first.'); return; }
      var results = graded.map(function (f) {
        var v = evaluate(f.expr);
        if (isFinite(v)) ans = v;
        f.state = grade(v, f.a);
        f.box.classList.remove('ok', 'no');
        f.box.classList.add(f.state === 'ok' ? 'ok' : 'no');
        return f.state;
      });
      if (results.every(function (x) { return x === 'ok'; })) {
        graded.forEach(function (f) { f.locked = true; });
        setFocus(null);
        feedback.className = 'drill-feedback good';
        feedback.innerHTML = '';
        feedback.appendChild(h('div', { class: 'fb-title', text: 'Correct' }));
        var wb = workBlock(part, false); if (wb) feedback.appendChild(wb);
        pad.classList.add('dim');
        actionsFor('done');
      } else {
        part._tries++; wrongTotal++;
        feedback.className = 'drill-feedback bad';
        feedback.innerHTML = '';
        var unit = results.indexOf('unit') >= 0;
        feedback.appendChild(h('div', { class: 'fb-title', text: unit ? 'Right number, wrong unit' : (part._tries >= 2 ? 'Still not it' : 'Not quite') }));
        feedback.appendChild(h('div', { class: 'fb-sub', text: unit
          ? 'Give the answer in ' + graded[results.indexOf('unit')].a.unit + '.'
          : (part._tries >= 2 ? 'Check the formula, or show the answer and its working.' : 'Fix the red box and check again.') }));
        var bad = graded.filter(function (f) { return f.state !== 'ok'; })[0];
        if (bad) setFocus(bad);
        actionsFor('answer');
      }
    }
    function reveal() {
      var part = it.parts[pi];
      revealed = true;
      fields.filter(function (f) { return !f.scratch; }).forEach(function (f) {
        f.expr = fmtNum(f.a.value, f.a.dp).replace(/,/g, ''); f.pos = f.expr.length;
        paintField(f); f.prev.textContent = '';
        f.box.classList.remove('no'); f.box.classList.add('shown'); f.locked = true;
      });
      setFocus(null);
      feedback.className = 'drill-feedback shown';
      feedback.innerHTML = '';
      feedback.appendChild(h('div', { class: 'fb-title', text: 'Here is the working' }));
      var wb = workBlock(part, true); if (wb) feedback.appendChild(wb);
      pad.classList.add('dim');
      actionsFor('done');
    }
    function lockDone() {
      var part = it.parts[pi];
      var line = h('div', { class: 'done-row' }, h('span', { class: 'tick', text: revealed ? '•' : '✓' }),
        h('div', { class: 'grow' }, md(part.ask),
          h('div', { class: 'done-vals' }, part.answers.map(function (a) {
            return h('span', { class: 'done-val' }, tex(a.label), ' = ' + fmtNum(a.value, a.dp) + (a.unit ? ' ' + a.unit : ''));
          }))));
      done.appendChild(line);
      pad.classList.remove('dim');
    }
    function press(k) {
      if (k === 'scratch') return addScratch();
      if (k === 'hide') return setFocus(null);
      if (k === 'check') return actions.querySelector('.btn:last-child') && actions.querySelector('.btn:last-child').click();
      var f = focus;
      if (!f || f.locked) return;
      var ex = f.expr || '', p0 = f.pos == null ? ex.length : f.pos;
      var ins = function (txt) { f.expr = ex.slice(0, p0) + txt + ex.slice(p0); f.pos = p0 + txt.length; };
      if (k === 'del') {
        var m = /(ln\(|log\(|√\()$/.exec(ex.slice(0, p0));
        var n = m ? m[0].length : (p0 > 0 ? 1 : 0);
        f.expr = ex.slice(0, p0 - n) + ex.slice(p0); f.pos = p0 - n;
      } else if (k === 'clear') { f.expr = ''; f.pos = 0; }
      else if (k === 'left') { f.pos = Math.max(0, p0 - 1); }
      else if (k === 'right') { f.pos = Math.min(ex.length, p0 + 1); }
      else if (k === 'ans') { if (ans != null) ins(fmtNum(ans).replace(/,/g, '')); }
      else if (k === 'next') {
        var i = fields.indexOf(f);
        var nx = fields.slice(i + 1).concat(fields.slice(0, i)).filter(function (x) { return !x.locked; })[0];
        if (nx) setFocus(nx);
        return;
      } else ins(k);
      if (f.box.classList.contains('no')) f.box.classList.remove('no');
      paintField(f);
      if (f.scratch) { var v = evaluate(f.expr); if (isFinite(v)) ans = v; }
    }
    // desktop keyboard
    var onKey = function (e) {
      if (!document.body.contains(pad)) { document.removeEventListener('keydown', onKey); return; }
      var map = { '*': '×', '/': '÷', '-': '−', 'Backspace': 'del', 'Enter': 'check', 'Tab': 'next', 'e': 'E', 'E': 'E', 'ArrowLeft': 'left', 'ArrowRight': 'right' };
      var k = map[e.key] || e.key;
      if (/^[0-9.+^()×÷−E]$/.test(k) || ['del', 'check', 'next', 'left', 'right'].indexOf(k) >= 0) { e.preventDefault(); press(k); }
    };
    document.addEventListener('keydown', onKey);
    showPart();
  }

  function keypad(onKey) {
    var rows = [
      [['(', '('], [')', ')'], ['xʸ', '^'], ['√', '√('], ['⌫', 'del', 'fn']],
      [['7', '7'], ['8', '8'], ['9', '9'], ['÷', '÷', 'op'], ['AC', 'clear', 'fn']],
      [['4', '4'], ['5', '5'], ['6', '6'], ['×', '×', 'op'], ['ln', 'ln(', 'fn']],
      [['1', '1'], ['2', '2'], ['3', '3'], ['−', '−', 'op'], ['E', 'E', 'fn']],
      [['0', '0'], ['.', '.'], ['ans', 'ans', 'fn'], ['+', '+', 'op'], ['next', 'next', 'fn']]
    ];
    var pad = h('div', { class: 'keypad' });
    // Gboard-style placement: drag the bar to raise or lower the keypad; the Adjust
    // chip sets key size, width and side. Saved with the app settings.
    var grip = h('div', { class: 'pad-grip', 'aria-label': 'Drag to move the keypad' }, h('span'));
    pad.appendChild(grip);
    var adjust = adjustPanel(pad);
    var strip = h('div', { class: 'pad-strip' },
      h('button', { class: 'pad-chip', text: 'Scratch', onclick: function () { onKey('scratch'); } }),
      h('button', { class: 'pad-chip arrow', 'aria-label': 'Move left', text: '\u2039', onclick: function () { onKey('left'); } }),
      h('button', { class: 'pad-chip arrow', 'aria-label': 'Move right', text: '\u203a', onclick: function () { onKey('right'); } }),
      h('button', { class: 'pad-chip', text: 'π', onclick: function () { onKey('π'); } }),
      h('button', { class: 'pad-chip', text: 'log', onclick: function () { onKey('log('); } }),
      h('button', { class: 'pad-chip', text: 'Adjust', onclick: function () { adjust.hidden = !adjust.hidden; } }),
      h('button', { class: 'pad-chip hide-chip', 'aria-label': 'Hide keypad', text: 'Hide', onclick: function () { onKey('hide'); } }));
    pad.appendChild(adjust);
    pad.appendChild(strip);
    rows.forEach(function (r) {
      var row = h('div', { class: 'pad-row' });
      r.forEach(function (k) {
        var label = k[0] === 'next' ? 'next' : k[0] === 'ans' ? 'ans' : k[0];
        row.appendChild(h('button', {
          class: 'key' + (k[2] ? ' ' + k[2] : ''), text: label, 'data-k': k[1],
          onpointerdown: function (e) { e.preventDefault(); },
          onclick: function () { onKey(k[1]); if (navigator.vibrate) try { navigator.vibrate(6); } catch (x) { /* none */ } }
        }));
      });
      pad.appendChild(row);
    });
    applyLayout(pad);
    // drag the grip bar up or down
    var startY = 0, startLift = 0, dragging = false;
    grip.addEventListener('pointerdown', function (e) {
      dragging = true; startY = e.clientY; startLift = padCfg().lift;
      try { grip.setPointerCapture(e.pointerId); } catch (x) { /* jsdom */ }
      e.preventDefault();
    });
    grip.addEventListener('pointermove', function (e) {
      if (!dragging) return;
      var max = Math.max(0, (window.innerHeight || 800) - (pad.offsetHeight || 300) - 60);
      padCfg().lift = Math.round(Math.min(max, Math.max(0, startLift + (startY - e.clientY))));
      applyLayout(pad);
    });
    var end = function () { if (dragging) { dragging = false; QBStore.saveSettings(); } };
    grip.addEventListener('pointerup', end);
    grip.addEventListener('pointercancel', end);
    return pad;
  }

  var PAD_DEFAULT = { key: 42, lift: 0, width: 100, side: 'center' };
  function padCfg() {
    var st = QBStore.state.settings;
    if (!st.keypad) st.keypad = {};
    Object.keys(PAD_DEFAULT).forEach(function (k) { if (st.keypad[k] == null) st.keypad[k] = PAD_DEFAULT[k]; });
    return st.keypad;
  }
  function applyLayout(pad) {
    var c = padCfg();
    pad.style.setProperty('--key-h', c.key + 'px');
    pad.style.bottom = c.lift + 'px';
    pad.style.maxHeight = 'calc(100vh - ' + (c.lift + 16) + 'px)';
    pad.classList.toggle('lifted', c.lift > 0 || c.width < 100);
    if (c.width >= 100) { pad.style.width = ''; pad.style.left = '0'; pad.style.right = '0'; pad.style.transform = ''; }
    else {
      pad.style.width = c.width + '%';
      pad.style.transform = '';
      if (c.side === 'left') { pad.style.left = '0'; pad.style.right = 'auto'; }
      else if (c.side === 'right') { pad.style.left = 'auto'; pad.style.right = '0'; }
      else { pad.style.left = '50%'; pad.style.right = 'auto'; pad.style.transform = 'translateX(-50%)'; }
    }
    if (pad._onLayout) pad._onLayout();
  }
  function adjustPanel(pad) {
    var c = padCfg();
    var box = h('div', { class: 'pad-adjust', hidden: 'hidden' });
    function slider(label, key, min, max, unit) {
      var val = h('span', { class: 'pa-val', text: c[key] + unit });
      var r = h('input', { type: 'range', min: String(min), max: String(max), value: String(c[key]) });
      r.addEventListener('input', function () { c[key] = +r.value; val.textContent = r.value + unit; applyLayout(pad); });
      r.addEventListener('change', function () { QBStore.saveSettings(); });
      box.appendChild(h('label', { class: 'pa-row' }, h('span', { class: 'pa-lbl', text: label }), r, val));
      return r;
    }
    var sKey = slider('Key size', 'key', 34, 64, ' px');
    var sLift = slider('Height', 'lift', 0, 320, ' px');
    var sW = slider('Width', 'width', 60, 100, ' %');
    var seg = h('div', { class: 'segmented' });
    [['left', 'Left'], ['center', 'Centre'], ['right', 'Right']].forEach(function (o) {
      seg.appendChild(h('button', { class: c.side === o[0] ? 'on' : '', text: o[1], onclick: function () {
        c.side = o[0]; QBStore.saveSettings(); applyLayout(pad);
        Array.prototype.forEach.call(seg.children, function (b) { b.classList.toggle('on', b.textContent === o[1]); });
      } }));
    });
    box.appendChild(h('div', { class: 'pa-row' }, h('span', { class: 'pa-lbl', text: 'Side' }), seg));
    box.appendChild(h('div', { class: 'pa-row end' },
      h('button', { class: 'link-btn', text: 'Reset', onclick: function () {
        Object.keys(PAD_DEFAULT).forEach(function (k) { c[k] = PAD_DEFAULT[k]; });
        sKey.value = c.key; sLift.value = c.lift; sW.value = c.width;
        box.querySelectorAll('.pa-val')[0].textContent = c.key + ' px';
        box.querySelectorAll('.pa-val')[1].textContent = c.lift + ' px';
        box.querySelectorAll('.pa-val')[2].textContent = c.width + ' %';
        QBStore.saveSettings(); applyLayout(pad);
      } }),
      h('button', { class: 'btn tiny', text: 'Done', onclick: function () { box.hidden = true; } })));
    return box;
  }

  function summary(main) {
    var r = _run, d = r.drill;
    QBUI.setTitle(d.title);
    var n = r.items.length;
    main.appendChild(h('div', { class: 'hero center' },
      h('div', { class: 'big-score', text: r.firstTry + ' / ' + n }),
      h('div', { class: 'hero-sub', text: 'right without showing the answer' })));
    if (r.missed.length) main.appendChild(h('button', {
      class: 'btn block', text: 'Practise the ' + r.missed.length + ' missed',
      onclick: function () { _run = null; go(d.id, 'missed'); }
    }));
    main.appendChild(h('button', { class: 'btn secondary block', text: 'Back to the drill', onclick: function () { _run = null; location.hash = '#/drill?id=' + encodeURIComponent(d.id); } }));
    _run = null;
  }

  // ---------- library tile ----------
  // A row for the Library's Reviewer section.
  function drillRowStats(id) {
    var d = _drills && _drills[id];
    if (!d) return null;
    var st = stats(d);
    return st;
  }

  QBUI.route('drill', renderHome);
  QBUI.route('drill/run', renderRun);

  return { load: load, list: list, evaluate: evaluate, grade: grade, stats: drillRowStats, _fmt: fmtNum,
    calc: calc, instantiate: instantiate };
})();
