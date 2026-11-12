/* Card management in the AnkiDroid manner: the card menu (edit, flag, bury, suspend,
 * reset, set due date, card info), the card editor with proper "Filed under" pickers,
 * and the card browser with search, filters and bulk actions.
 *
 * Scheduling marks live on the spaced-repetition state of the card (RT.srs):
 *   cf   flag colour 1-7      susp  suspended      bury  ms epoch the bury ends
 * Content changes (question, options, subject area, topic ...) are edits (QBStore.saveEdit)
 * laid over the bundled bank and uploaded to GitHub by QBSync.
 */
var QBCards = (function () {
  'use strict';
  var h = QBUI.h, toast = QBUI.toast, RT = QBUI.RT;
  var St = QBStore.state;
  var DAY = 24 * 60 * 60 * 1000;

  var FLAGS = [
    null,
    { name: 'Red', color: '#ff3b30' },
    { name: 'Orange', color: '#ff9500' },
    { name: 'Green', color: '#34c759' },
    { name: 'Blue', color: '#007aff' },
    { name: 'Pink', color: '#ff2d55' },
    { name: 'Turquoise', color: '#30b0c7' },
    { name: 'Purple', color: '#af52de' }
  ];

  // ---------- action sheet ----------
  // A bottom sheet in the iOS manner: a title, a column of actions, Cancel apart.
  var _open = null;
  function closeSheet() { if (_open) _open(); }
  function sheet(opts) {
    closeSheet();
    var scrim = h('div', { class: 'sh-scrim' });
    var box = h('div', { class: 'sh', role: 'dialog' });
    var panel = h('div', { class: 'sh-panel' });
    if (opts.title || opts.message) {
      panel.appendChild(h('div', { class: 'sh-head' },
        opts.title ? h('div', { class: 'sh-title', text: opts.title }) : null,
        opts.message ? h('div', { class: 'sh-msg', text: opts.message }) : null));
    }
    if (opts.content) panel.appendChild(h('div', { class: 'sh-content' }, opts.content));
    (opts.items || []).forEach(function (it) {
      if (!it) return;
      var b = h('button', {
        class: 'sh-item' + (it.danger ? ' danger' : '') + (it.on ? ' on' : ''),
        onclick: function () { if (!it.keepOpen) close(); if (it.onclick) it.onclick(); }
      },
        it.swatch ? h('span', { class: 'sh-swatch', style: 'background:' + it.swatch }) : null,
        h('span', { class: 'sh-label', text: it.label }),
        it.detail ? h('span', { class: 'sh-detail', text: it.detail }) : null,
        it.on ? h('span', { class: 'sh-check', text: '✓' }) : null);
      panel.appendChild(b);
    });
    box.appendChild(panel);
    if (opts.cancel !== false) box.appendChild(h('button', { class: 'sh-cancel', text: opts.cancelText || 'Cancel', onclick: function () { close(); } }));
    document.body.appendChild(scrim);
    document.body.appendChild(box);
    void box.offsetWidth;
    scrim.classList.add('open'); box.classList.add('open');
    scrim.onclick = function () { close(); };
    function onHash() { close(); }
    window.addEventListener('hashchange', onHash);
    var done = false;
    function close() {
      if (done) return; done = true;
      _open = null;
      window.removeEventListener('hashchange', onHash);
      scrim.classList.remove('open'); box.classList.remove('open');
      setTimeout(function () { scrim.remove(); box.remove(); }, 260);
      if (opts.onclose) opts.onclose();
    }
    _open = close;
    return close;
  }

  // ---------- card state ----------
  function stateOf(id) { return RT.srs.get(id) || null; }
  function patch(id, fn) {
    var s = Object.assign({}, RT.srs.get(id) || QBSR.newState());
    fn(s);
    return QBUI.setSrs(id, s);
  }
  function patchMany(ids, fn) { return Promise.all(ids.map(function (id) { return patch(id, fn); })); }

  function isSusp(id) { var s = stateOf(id); return !!(s && s.susp); }
  function isBuried(id, now) { var s = stateOf(id); return !!(s && s.bury && s.bury > (now || Date.now())); }
  function flagOf(id) { var s = stateOf(id); return (s && s.cf) || 0; }

  function setFlag(ids, n) { return patchMany(ids, function (s) { if (n) s.cf = n; else delete s.cf; }); }
  function setSuspended(ids, on) { return patchMany(ids, function (s) { if (on) s.susp = true; else delete s.susp; }); }
  function setBuried(ids, on) { return patchMany(ids, function (s) { if (on) s.bury = QBSR.nextDayStart(); else delete s.bury; }); }
  function forget(ids) {
    return patchMany(ids, function (s) {
      var keep = { cf: s.cf, susp: s.susp };
      Object.keys(s).forEach(function (k) { delete s[k]; });
      Object.assign(s, QBSR.newState());
      if (keep.cf) s.cf = keep.cf;
      if (keep.susp) s.susp = true;
    });
  }
  // "3" = due in 3 days, "0" = today, "1-7" = spread at random over that range
  function parseDays(txt) {
    var m = /^\s*(\d+)\s*(?:-\s*(\d+))?\s*$/.exec(txt || '');
    if (!m) return null;
    var a = +m[1], b = m[2] != null ? +m[2] : a;
    if (b < a) { var t = a; a = b; b = t; }
    return { lo: a, hi: b };
  }
  function setDue(ids, range) {
    var now = Date.now();
    return patchMany(ids, function (s) {
      var d = range.lo + Math.floor(Math.random() * (range.hi - range.lo + 1));
      s.due = d === 0 ? now : now + d * DAY;
      if (!s.reps) { s.reps = 1; s.last = now; }
      s.ivl = Math.max(1, d);
      delete s.bury;
    });
  }

  function dueLabel(id, now) {
    var s = stateOf(id);
    if (s && s.susp) return { text: 'Suspended', cls: 'susp' };
    if (s && s.bury && s.bury > now) return { text: 'Buried', cls: 'susp' };
    if (QBSR.isNew(s)) return { text: 'New', cls: 'new' };
    if (s.due <= now) return { text: 'Due', cls: 'due' };
    return { text: rel(s.due - now), cls: '' };
  }
  function rel(ms) {
    if (ms < 3600000) return Math.max(1, Math.round(ms / 60000)) + 'm';
    if (ms < DAY) return Math.round(ms / 3600000) + 'h';
    var d = Math.round(ms / DAY);
    if (d < 30) return d + 'd';
    if (d < 365) return (d / 30).toFixed(1).replace(/\.0$/, '') + 'mo';
    return (d / 365).toFixed(1).replace(/\.0$/, '') + 'y';
  }
  function fmtDate(ms) {
    return ms ? new Date(ms).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' }) : 'never';
  }
  function filedPath(q) {
    return [q.subjectArea, q.topic, q.subtopic && q.subtopic !== q.topic ? q.subtopic : null].filter(Boolean).join(' › ');
  }

  // ---------- flag / due / info sheets ----------
  function flagSheet(ids, done) {
    var cur = ids.length === 1 ? flagOf(ids[0]) : -1;
    var items = FLAGS.slice(1).map(function (f, i) {
      return { label: f.name, swatch: f.color, on: cur === i + 1, onclick: function () { setFlag(ids, i + 1).then(function () { toast(f.name + ' flag'); if (done) done(); }); } };
    });
    items.push({ label: 'No flag', on: cur === 0, onclick: function () { setFlag(ids, 0).then(function () { toast('Flag removed'); if (done) done(); }); } });
    sheet({ title: ids.length > 1 ? 'Flag ' + ids.length + ' cards' : 'Flag card', items: items });
  }

  function dueSheet(ids, done) {
    var inp = h('input', { type: 'text', inputmode: 'numeric', class: 'sh-input', placeholder: 'Days from today, e.g. 3 or 1-7' });
    function apply(txt) {
      var r = parseDays(txt);
      if (!r) { toast('Type a number of days, like 3 or 1-7'); return false; }
      setDue(ids, r).then(function () { toast(r.lo === 0 && r.hi === 0 ? 'Due today' : 'Due date set'); if (done) done(); });
      return true;
    }
    var content = h('div', null, inp,
      h('div', { class: 'sh-quick' },
        [['Today', '0'], ['Tomorrow', '1'], ['3 days', '3'], ['1 week', '7'], ['1 month', '30']].map(function (p) {
          return h('button', { class: 'capsule', text: p[0], onclick: function () { if (apply(p[1])) closeSheet(); } });
        })));
    sheet({
      title: ids.length > 1 ? 'Set due date for ' + ids.length + ' cards' : 'Set due date',
      message: 'A range like 1-7 spreads the cards over those days.',
      content: content,
      items: [{ label: 'Set', keepOpen: true, onclick: function () { if (apply(inp.value)) closeSheet(); } }]
    });
    setTimeout(function () { inp.focus(); }, 300);
  }

  function infoSheet(q) {
    var s = stateOf(q.id), now = Date.now();
    var a = RT.attempts.get(q.id);
    var rec = St.edits.get(q.id);
    var rows = [
      ['Filed under', filedPath(q) || 'not filed'],
      ['Source', [q.group, q.sheet, q.no ? '#' + q.no : ''].filter(Boolean).join(' · ')],
      ['Card type', typeName(q)],
      ['Answer status', q.status || 'unknown'],
      ['Due', s && s.susp ? 'Suspended' : (s && s.bury > now ? 'Buried until ' + fmtDate(s.bury) : (QBSR.isNew(s) ? 'New' : fmtDate(s.due)))],
      ['Interval', s && s.ivl ? s.ivl + ' day' + (s.ivl === 1 ? '' : 's') : '—'],
      ['Ease', s && s.reps ? Math.round(s.ef * 100) + '%' : '—'],
      ['Reviews', s ? String(s.reps || 0) : '0'],
      ['Lapses', s ? String(s.lapses || 0) : '0'],
      ['Last review', s && s.last ? fmtDate(s.last) : 'never'],
      ['Answered right', a ? a.correct + ' of ' + a.n : 'not tried yet'],
      ['Flag', flagOf(q.id) ? FLAGS[flagOf(q.id)].name : 'none'],
      ['Edited', rec ? Object.keys(rec.fields).join(', ') + ' (' + fmtDate(Date.parse(rec.at)) + ')' : 'no'],
      ['Card ID', q.id]
    ];
    var g = h('div', { class: 'sh-info' });
    rows.forEach(function (r) { g.appendChild(h('div', { class: 'sh-info-row' }, h('span', { class: 'k', text: r[0] }), h('span', { class: 'v', text: r[1] }))); });
    sheet({ title: 'Card info', content: g, cancelText: 'Done' });
  }

  // ---------- card type ----------
  // The Type field decides how a card is reviewed: a problem-solving card is worked out and
  // then checked, without its options, whatever the source printed under it.
  var TYPES = [['Theory', 'Theory'], ['Problem solving', 'Problem solving'], ['Direct answer', 'Direct answer'], ['', 'Not set']];
  function typeName(q) {
    var how = q.kind === 'mcq' ? 'multiple choice' : (QBStore.hasChoices(q) ? 'options hidden' : 'open');
    return (q.type || 'Not set') + ' · ' + how;
  }
  function typeSheet(q, done) {
    sheet({ title: 'Card type', message: 'Problem-solving cards are reviewed without their options. Other cards show options when they have them.',
      items: TYPES.map(function (t) {
        return { label: t[1], on: (q.type || '') === t[0], onclick: function () {
          if ((q.type || '') === t[0]) return;
          QBStore.saveEdit(q.id, { type: t[0] }, originalOf(q)).then(function () {
            if (window.QBSync) QBSync.changed();
            toast('Card type: ' + t[1]);
            if (done) done();
          });
        } };
      }) });
  }

  // ---------- the card menu ----------
  // ctx: { from: 'session'|'browser'|'q', onRemoved(), onChanged() }
  function cardMenu(q, ctx) {
    ctx = ctx || {};
    var id = q.id, susp = isSusp(id), buried = isBuried(id);
    var changed = function () { if (ctx.onChanged) ctx.onChanged(); };
    var removed = function () { if (ctx.onRemoved) ctx.onRemoved(); else changed(); };
    sheet({
      title: (q.q || '').replace(/\s+/g, ' ').slice(0, 90) + ((q.q || '').length > 90 ? '…' : ''),
      message: filedPath(q),
      items: [
        { label: 'Edit card', onclick: function () { QBUI.go('#/edit?id=' + encodeURIComponent(id) + '&from=' + (ctx.from || 'q')); } },
        { label: 'Card type', detail: typeName(q), onclick: function () { typeSheet(q, changed); } },
        { label: 'Flag card', detail: flagOf(id) ? FLAGS[flagOf(id)].name : '', onclick: function () { flagSheet([id], changed); } },
        { label: buried ? 'Unbury card' : 'Bury card', detail: buried ? '' : 'until tomorrow', onclick: function () {
          setBuried([id], !buried).then(function () { toast(buried ? 'Unburied' : 'Buried until tomorrow'); if (buried) changed(); else removed(); });
        } },
        { label: susp ? 'Unsuspend card' : 'Suspend card', onclick: function () {
          setSuspended([id], !susp).then(function () { toast(susp ? 'Unsuspended' : 'Suspended'); if (susp) changed(); else removed(); });
        } },
        { label: 'Set due date…', onclick: function () { dueSheet([id], removed); } },
        { label: 'Reset card…', danger: true, onclick: function () {
          sheet({ title: 'Reset this card?', message: 'It becomes a new card again. Its review history is forgotten; the flag stays.',
            items: [{ label: 'Reset card', danger: true, onclick: function () { forget([id]).then(function () { toast('Card reset'); changed(); }); } }] });
        } },
        { label: 'Card info', onclick: function () { infoSheet(q); } }
      ]
    });
  }

  // ---------- "Filed under" pickers ----------
  var OTHER = '\u0000other';
  function semesterAreas() {
    var out = [];
    ((St._taxonomy || {}).semesters || []).forEach(function (sem) {
      out.push({ label: sem.name, areas: (sem.courses || []).map(function (c) { return c.name; }) });
    });
    var own = QBStore.extraAreas();
    if (own.length) out.push({ label: 'Not in the outline', areas: own });
    return out;
  }
  function pickerRow(label, onChange) {
    var sel = h('select', { class: 'fu-select' });
    var txt = h('input', { type: 'text', class: 'fu-text', placeholder: 'Type a name', hidden: 'hidden' });
    var row = h('label', { class: 'group-row fu-row' }, h('span', { class: 'fu-label', text: label }), sel, txt);
    var api = {
      row: row, sel: sel,
      value: function () { return sel.value === OTHER ? txt.value.trim() : sel.value; },
      fill: function (groups, current) {
        sel.innerHTML = '';
        var all = [];
        sel.appendChild(h('option', { value: '', text: 'None' }));
        groups.forEach(function (g) {
          var parent = sel;
          if (g.label) { parent = h('optgroup', { label: g.label }); sel.appendChild(parent); }
          g.items.forEach(function (n) { all.push(n); parent.appendChild(h('option', { value: n, text: n })); });
        });
        if (current && all.indexOf(current) < 0) sel.insertBefore(h('option', { value: current, text: current + ' (not in the outline)' }), sel.children[1] || null);
        sel.appendChild(h('option', { value: OTHER, text: 'Other…' }));
        sel.value = current || '';
        txt.hidden = true;
      }
    };
    sel.addEventListener('change', function () {
      txt.hidden = sel.value !== OTHER;
      if (!txt.hidden) setTimeout(function () { txt.focus(); }, 50);
      onChange();
    });
    txt.addEventListener('input', onChange);
    return api;
  }
  // returns { el, value() -> {subjectArea, topic, subtopic} }
  function filedUnder(init) {
    var g = h('div', { class: 'group fu' });
    var area, topic, sub;
    function topicsNow() { return QBStore.topicsFor(area.value()); }
    function fillTopics(cur) {
      topic.fill([{ items: topicsNow().map(function (t) { return t.name; }) }], cur);
    }
    function fillSubs(cur) {
      var t = topicsNow().filter(function (x) { return x.name.toLowerCase() === (topic.value() || '').toLowerCase(); })[0];
      sub.fill([{ items: t ? t.subtopics : [] }], cur);
    }
    area = pickerRow('Subject area', function () {
      var keepT = topic.value();
      fillTopics(topicsNow().some(function (t) { return t.name === keepT; }) ? keepT : '');
      fillSubs('');
    });
    topic = pickerRow('Topic', function () { fillSubs(''); });
    sub = (function () {
      var cur = [];
      var val = h('span', { class: 'fu-multi-val' });
      var row = h('button', { class: 'group-row fu-row fu-multi', type: 'button', onclick: function () {
        pickSubtopics(area.value(), topic.value(), cur, function (list) { cur = list; show(); });
      } }, h('span', { class: 'fu-label', text: 'Subtopics' }), val, h('span', { class: 'tag-caret', text: '\u25BE' }));
      function show() { val.textContent = cur.length ? cur.join('; ') : 'None'; val.classList.toggle('none', !cur.length); }
      return { row: row, value: function () { return cur.join('; '); },
        fill: function (groups, current) { cur = QBStore.subtopicsOf({ subtopic: current || '' }); show(); } };
    })();
    area.fill(semesterAreas().map(function (s) { return { label: s.label, items: s.areas }; }), init.subjectArea);
    fillTopics(init.topic);
    fillSubs(init.subtopic);
    g.appendChild(area.row); g.appendChild(topic.row); g.appendChild(sub.row);
    return {
      el: g,
      value: function () { return { subjectArea: area.value(), topic: topic.value(), subtopic: sub.value() }; }
    };
  }

  // ---------- quick tags: subject area, topic and subtopics, changed from a list ----------
  var MAX_SUBTOPICS = 5;
  function originalOf(q) {
    var rec = St.edits.get(q.id), o = {};
    QBStore.EDITABLE.forEach(function (f) { o[f] = (rec && rec.original && f in rec.original) ? rec.original[f] : fieldValue(q, f); });
    return o;
  }
  // A list to pick from, in a sheet. opts: { title, groups: [{label, items}], current: [names],
  // multi, max, allowNone, onDone(names) }. A new name can be typed at the bottom.
  function pickSheet(opts) {
    var picked = (opts.current || []).slice();
    var has = function (n) { return picked.some(function (x) { return x.toLowerCase() === n.toLowerCase(); }); };
    var list = h('div', { class: 'pk-list' });
    var count = h('div', { class: 'pk-count' });
    var rows = [];
    function paint() {
      rows.forEach(function (r) { r.el.classList.toggle('on', has(r.name)); });
      if (opts.multi) count.textContent = picked.length ? picked.length + ' chosen' + (opts.max ? ' (up to ' + opts.max + ')' : '') : 'None chosen';
    }
    function choose(name) {
      if (!opts.multi) { closeSheet(); opts.onDone(name ? [name] : []); return; }
      if (has(name)) picked = picked.filter(function (x) { return x.toLowerCase() !== name.toLowerCase(); });
      else if (opts.max && picked.length >= opts.max) { toast('Up to ' + opts.max + ' subtopics on one card'); return; }
      else picked.push(name);
      paint();
    }
    // Edit mode: tapping a name opens a small editor under it to rename it, or delete it
    // from every card that carries it.
    var editing = false, openEd = null;
    function closeEd() { if (openEd) { openEd.remove(); openEd = null; } }
    function openEditor(r) {
      var was = openEd && openEd._row === r;
      closeEd();
      if (was) return;
      var n = QBStore.tagCards(opts.edit.level, opts.edit.area, opts.edit.topic, r.name).length;
      var inp = h('input', { type: 'text', class: 'pk-new', value: r.name });
      var del = h('button', { class: 'pk-del', text: 'Delete' });
      var save = h('button', { class: 'pk-add', text: 'Save' });
      var ed = h('div', { class: 'pk-ed' },
        h('div', { class: 'pk-ed-row' }, inp, save),
        h('div', { class: 'pk-ed-foot' },
          h('span', { class: 'pk-ed-n', text: n === 1 ? 'On 1 card' : 'On ' + n + ' cards' }), del));
      ed._row = r;
      function apply(to) {
        save.disabled = del.disabled = true;
        QBStore.renameTag(opts.edit.level, opts.edit.area, opts.edit.topic, r.name, to).then(function (k) {
          var from = r.name;
          picked = picked.map(function (x) { return x.toLowerCase() === from.toLowerCase() ? to : x; }).filter(Boolean);
          var dup = to && rows.some(function (o) { return o !== r && o.name.toLowerCase() === to.toLowerCase(); });
          if (!to || dup) { r.el.remove(); rows = rows.filter(function (o) { return o !== r; }); }
          else { r.name = to; r.el.querySelector('.pk-name').textContent = to; }
          delete known[from.toLowerCase()]; if (to) known[to.toLowerCase()] = 1;
          picked = picked.filter(function (x, i) { return picked.findIndex(function (y) { return y.toLowerCase() === x.toLowerCase(); }) === i; });
          closeEd(); paint();
          if (window.QBSync) QBSync.changed();
          toast((to ? 'Renamed' : 'Deleted') + (k ? ' on ' + k + ' card' + (k === 1 ? '' : 's') : ''));
          if (opts.onEdited) opts.onEdited();
        });
      }
      save.onclick = function (e) {
        e.stopPropagation();
        var to = inp.value.replace(/;/g, ',').trim();
        if (!to) { del.click(); return; }
        if (to === r.name) { closeEd(); return; }
        apply(to);
      };
      inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); save.click(); } });
      var armed = false;
      del.onclick = function (e) {
        e.stopPropagation();
        if (!armed) { armed = true; del.textContent = n ? 'Remove from ' + n + ' card' + (n === 1 ? '' : 's') + '?' : 'Delete?'; del.classList.add('armed'); return; }
        apply('');
      };
      r.el.parentNode.insertBefore(ed, r.el.nextSibling);
      openEd = ed;
      setTimeout(function () { inp.focus(); if (ed.scrollIntoView) ed.scrollIntoView({ block: 'nearest' }); }, 30);
    }
    function addRow(name, parent) {
      var r = { name: name };
      var el = h('button', { class: 'pk-row', onclick: function (e) { e.stopPropagation(); if (editing) openEditor(r); else choose(r.name); } },
        h('span', { class: 'pk-name', text: name }), h('span', { class: 'pk-check', text: '✓' }), h('span', { class: 'pk-pen', text: 'Edit' }));
      r.el = el;
      rows.push(r);
      parent.appendChild(el);
      if (origOrder) origOrder.push(el);
    }
    var known = {};
    (opts.groups || []).forEach(function (g) {
      if (!g.items.length) return;
      if (g.label) list.appendChild(h('div', { class: 'pk-group', text: g.label }));
      g.items.forEach(function (n) { if (!known[n.toLowerCase()]) { known[n.toLowerCase()] = 1; addRow(n, list); } });
    });
    // values the card already has that the list does not offer stay visible and removable
    picked.forEach(function (n) { if (!known[n.toLowerCase()]) { known[n.toLowerCase()] = 1; addRow(n, list); } });
    if (!rows.length) list.appendChild(h('div', { class: 'pk-empty', text: 'Nothing listed yet. Type a name below.' }));
    var txt = h('input', { type: 'text', class: 'pk-new', placeholder: 'New name' });
    var add = h('button', { class: 'pk-add', text: 'Add', onclick: function (e) {
      e.stopPropagation();
      var n = txt.value.replace(/;/g, ',').trim();
      if (!n) return;
      if (!known[n.toLowerCase()]) { known[n.toLowerCase()] = 1; addRow(n, list); var em = list.querySelector('.pk-empty'); if (em) em.remove(); }
      txt.value = '';
      if (!opts.multi || !has(n)) choose(n);
    } });
    txt.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); add.click(); } });
    var editBtn = opts.edit ? h('button', { class: 'pk-editbtn', text: 'Edit names', onclick: function (e) {
      e.stopPropagation();
      editing = !editing; closeEd();
      editBtn.textContent = editing ? 'Finish editing' : 'Edit names';
      content.classList.toggle('editing', editing);
    } }) : null;
    // sort the names: the outline's own order, by name, or by how many cards carry them
    var origOrder = Array.prototype.slice.call(list.childNodes);
    var nCache = {};
    function nCards(name) {
      if (!opts.edit) return 0;
      if (!(name in nCache)) nCache[name] = QBStore.tagCards(opts.edit.level, opts.edit.area, opts.edit.topic, name).length;
      return nCache[name];
    }
    function applySort(how) {
      list.innerHTML = '';
      if (how === 'order') { origOrder.forEach(function (el) { list.appendChild(el); }); return; }
      var rs = rows.slice().sort(function (x, y) {
        return how === 'count' ? (nCards(y.name) - nCards(x.name)) || QBUI.cmpText(x.name, y.name) : QBUI.cmpText(x.name, y.name);
      });
      rs.forEach(function (r) { list.appendChild(r.el); });
    }
    var sortOpts = [['order', 'Outline order'], ['az', 'Name A–Z']];
    if (opts.edit) sortOpts.push(['count', 'Most cards']);
    var pkSort = rows.length > 5 ? QBUI.sortControl({ key: 'tagpick', options: sortOpts, onChange: applySort }) : null;
    if (pkSort && pkSort.value() !== 'order') applySort(pkSort.value());
    var content = h('div', { class: 'pk' }, h('div', { class: 'pk-top' }, opts.multi ? count : h('span'), pkSort ? pkSort.el : null, editBtn),
      list, h('div', { class: 'pk-newrow' }, txt, add));
    var items = [];
    if (opts.multi) items.push({ label: 'Done', onclick: function () { opts.onDone(picked); } });
    else if (opts.allowNone !== false && picked.length) items.push({ label: 'Remove', danger: true, onclick: function () { opts.onDone([]); } });
    sheet({ title: opts.title, content: content, items: items });
    paint();
    var cur = list.querySelector('.pk-row.on');
    if (cur && cur.scrollIntoView) setTimeout(function () { cur.scrollIntoView({ block: 'center' }); }, 60);
  }
  function pickArea(current, onDone, onEdited) {
    pickSheet({ title: 'Subject area', current: current ? [current] : [], edit: { level: 'area' }, onEdited: onEdited,
      groups: semesterAreas().map(function (s) { return { label: s.label, items: s.areas }; }), onDone: function (v) { onDone(v[0] || ''); } });
  }
  function pickTopic(area, current, onDone, onEdited) {
    pickSheet({ title: 'Topic' + (area ? ' in ' + area : ''), current: current ? [current] : [], onEdited: onEdited,
      edit: area ? { level: 'topic', area: area } : null,
      groups: [{ items: QBStore.topicsFor(area).map(function (t) { return t.name; }) }], onDone: function (v) { onDone(v[0] || ''); } });
  }
  function pickSubtopics(area, topic, current, onDone, onEdited) {
    var t = QBStore.topicsFor(area).filter(function (x) { return x.name.toLowerCase() === (topic || '').toLowerCase(); })[0];
    pickSheet({ title: 'Subtopics' + (topic ? ' of ' + topic : ''), current: current, multi: true, max: MAX_SUBTOPICS,
      edit: area && topic ? { level: 'subtopic', area: area, topic: topic } : null, onEdited: onEdited,
      groups: [{ items: t ? t.subtopics : [] }], onDone: onDone });
  }
  // The row of tags on a card. Each tag opens a list; a choice is saved at once.
  // opts: { onChange() } called after a save.
  function tagRow(q, opts) {
    opts = opts || {};
    var row = h('div', { class: 'side-label tagrow' });
    function save(fields) {
      var changed = {};
      Object.keys(fields).forEach(function (f) { if (String(fields[f]) !== fieldValue(q, f)) changed[f] = fields[f]; });
      if (!Object.keys(changed).length) return;
      QBStore.saveEdit(q.id, changed, originalOf(q)).then(function () {
        if (window.QBSync) QBSync.changed();
        paint();
        if (opts.onChange) opts.onChange();
      });
    }
    function tag(text, placeholder, onclick) {
      return h('button', { class: 'tag' + (text ? '' : ' empty'), onclick: function (e) { e.stopPropagation(); onclick(); } },
        h('span', { class: 'tag-text', text: text || placeholder }), h('span', { class: 'tag-caret', text: '▾' }));
    }
    function edited() { paint(); if (opts.onChange) opts.onChange(); }
    function paint() {
      row.innerHTML = '';
      var subs = QBStore.subtopicsOf(q);
      row.appendChild(tag(q.subjectArea, 'Subject area', function () {
        pickArea(q.subjectArea, function (a) {
          // a topic that the new area does not own would file the card nowhere useful
          var keep = !a || QBStore.topicsFor(a).some(function (t) { return t.name.toLowerCase() === (q.topic || '').toLowerCase(); });
          save(keep ? { subjectArea: a } : { subjectArea: a, topic: '', subtopic: '' });
          if (!keep && q.topic) toast('Topic cleared: it belongs to another subject area');
        }, edited);
      }));
      row.appendChild(tag(q.topic, 'Topic', function () {
        pickTopic(q.subjectArea, q.topic, function (t) {
          save(t.toLowerCase() === (q.topic || '').toLowerCase() ? { topic: t } : { topic: t, subtopic: '' });
        }, edited);
      }));
      row.appendChild(tag(subs.length > 1 ? subs[0] + ' +' + (subs.length - 1) : subs[0], 'Subtopic', function () {
        pickSubtopics(q.subjectArea, q.topic, subs, function (list) { save({ subtopic: list.join('; ') }); }, edited);
      }));
    }
    paint();
    return row;
  }

  // ---------- the editor ----------
  function fieldValue(q, f) {
    if (/^[A-D]$/.test(f)) return (q.choices && q.choices[f]) || '';
    return q[f] == null ? '' : String(q[f]);
  }
  function label(text) { return h('div', { class: 'section-label', text: text }); }
  function autosize(t) {
    var fit = function () { t.style.height = 'auto'; t.style.height = Math.max(22, t.scrollHeight) + 'px'; };
    t.addEventListener('input', fit);
    setTimeout(fit, 0);
    return t;
  }
  function textRow(name, value, multi, placeholder) {
    var el = multi ? autosize(h('textarea', { class: 'ed-area', rows: '1', placeholder: placeholder || '' }))
                   : h('input', { type: 'text', class: 'ed-line', placeholder: placeholder || '' });
    el.value = value;
    return { row: h('label', { class: 'group-row ed-row' }, h('span', { class: 'ed-label', text: name }), el), el: el };
  }
  function segmented(options, value) {
    var wrap = h('div', { class: 'segmented ed-seg' }), cur = value;
    var btns = options.map(function (o) {
      var b = h('button', { type: 'button', class: o[0] === value ? 'on' : '', text: o[1], onclick: function () {
        cur = o[0]; btns.forEach(function (x) { x.classList.toggle('on', x === b); });
      } });
      wrap.appendChild(b);
      return b;
    });
    return { el: wrap, value: function () { return cur; } };
  }

  // Leave the editor by stepping back, so the editor does not stay behind in the history and
  // Back from the card returns to where you were before, not into the editor again.
  function backTo(params, id) {
    var from = params.get('from');
    var fall = from === 'session' ? '#/cards/session' : from === 'practice' ? '#/practice' : from === 'browser' ? '#/cardbrowser' : '#/q?id=' + encodeURIComponent(id);
    QBUI.leave(fall);
  }

  QBUI.route('edit', function (params, main) {
    var id = params.get('id');
    var q = St.byId[id];
    if (!q) { main.appendChild(h('p', { class: 'muted', text: 'That card is not in the bank.' })); return; }
    QBUI.setTitle('Edit card');
    var rec = St.edits.get(id);
    var original = {};
    QBStore.EDITABLE.forEach(function (f) { original[f] = (rec && f in rec.original) ? rec.original[f] : fieldValue(q, f); });

    // ---- filed under (what this request is about: moving a card) ----
    main.appendChild(label('Filed under'));
    var fu = filedUnder({ subjectArea: q.subjectArea, topic: q.topic, subtopic: q.subtopic });
    main.appendChild(fu.el);
    if (rec && ('subjectArea' in rec.fields || 'topic' in rec.fields || 'subtopic' in rec.fields)) {
      main.appendChild(h('p', { class: 'footnote', text: 'Was: ' + [original.subjectArea, original.topic, original.subtopic].filter(Boolean).join(' › ') }));
    }

    // ---- front ----
    main.appendChild(label('Front'));
    var fg = h('div', { class: 'group' });
    var fq = textRow('Question', fieldValue(q, 'q'), true);
    fg.appendChild(fq.row);
    var opts = {};
    ['A', 'B', 'C', 'D'].forEach(function (L) { opts[L] = textRow(L, fieldValue(q, L), true, 'Option ' + L); fg.appendChild(opts[L].row); });
    main.appendChild(fg);

    // ---- back ----
    main.appendChild(label('Back'));
    var bg = h('div', { class: 'group' });
    var ans = segmented([['A', 'A'], ['B', 'B'], ['C', 'C'], ['D', 'D'], ['', 'None']], (fieldValue(q, 'answer') || '').toUpperCase());
    bg.appendChild(h('div', { class: 'group-row ed-row' }, h('span', { class: 'ed-label', text: 'Answer' }), ans.el));
    var fat = textRow('Answer text', fieldValue(q, 'answerText'), true);
    var fcor = textRow('Correction', fieldValue(q, 'correction'), true, 'Shown as a warning under the answer');
    var fmy = textRow('My notes', fieldValue(q, 'myNotes'), true);
    [fat, fcor, fmy].forEach(function (x) { bg.appendChild(x.row); });
    main.appendChild(bg);

    // ---- details ----
    main.appendChild(label('Details'));
    var dg = h('div', { class: 'group' });
    var types = ['', 'Theory', 'Problem solving', 'Direct answer'];
    (St.questions || []).forEach(function (x) { if (x.type && types.indexOf(x.type) < 0) types.push(x.type); });
    if (types.indexOf(fieldValue(q, 'type')) < 0) types.push(fieldValue(q, 'type'));
    var ftype = h('select', { class: 'fu-select' });
    types.forEach(function (t) { ftype.appendChild(h('option', { value: t, text: t || 'Not set' })); });
    ftype.value = fieldValue(q, 'type');
    dg.appendChild(h('label', { class: 'group-row fu-row' }, h('span', { class: 'fu-label', text: 'Type' }), ftype));
    dg.appendChild(h('div', { class: 'group-row ed-hint', text: 'Problem solving: reviewed without the options, as a problem to work out.' }));
    var stat = segmented([['confirmed', 'Confirmed'], ['unchecked', 'Unchecked'], ['unknown', 'Unknown']], (fieldValue(q, 'status') || 'unknown').toLowerCase());
    dg.appendChild(h('div', { class: 'group-row ed-row' }, h('span', { class: 'ed-label', text: 'Status' }), stat.el));
    var fbasis = textRow('Basis', fieldValue(q, 'basis'), true);
    var fflag = textRow('Problem note', fieldValue(q, 'flag'), true, 'What is wrong with the source, if anything');
    var fsrc = textRow('Source', fieldValue(q, 'source'), false);
    [fbasis, fflag, fsrc].forEach(function (x) { dg.appendChild(x.row); });
    main.appendChild(dg);

    function collect() {
      var v = fu.value();
      var out = {
        subjectArea: v.subjectArea, topic: v.topic, subtopic: v.subtopic,
        q: fq.el.value, A: opts.A.el.value, B: opts.B.el.value, C: opts.C.el.value, D: opts.D.el.value,
        answer: ans.value(), answerText: fat.el.value, correction: fcor.el.value, myNotes: fmy.el.value,
        type: ftype.value, status: stat.value(), basis: fbasis.el.value, flag: fflag.el.value, source: fsrc.el.value
      };
      var fields = {};
      Object.keys(out).forEach(function (f) { if (String(out[f]) !== fieldValue(q, f)) fields[f] = out[f]; });
      return fields;
    }
    function save() {
      var fields = collect();
      if (!Object.keys(fields).length) { toast('Nothing changed'); backTo(params, id); return; }
      if (!fq.el.value.trim()) { toast('The question cannot be empty'); return; }
      QBStore.saveEdit(id, fields, original).then(function () {
        toast('Saved');
        if (window.QBSync) QBSync.changed();
        backTo(params, id);
      });
    }
    QBUI.setAction('check', save);
    main.appendChild(h('button', { class: 'btn block', text: 'Save', onclick: save }));
    if (rec) {
      main.appendChild(h('button', {
        class: 'link-btn danger', text: 'Undo all my edits to this card',
        onclick: function () {
          sheet({ title: 'Undo all edits?', message: 'The card goes back to what the question bank says.',
            items: [{ label: 'Undo edits', danger: true, onclick: function () {
              QBStore.revertEdit(id).then(function () { toast('Edits undone'); if (window.QBSync) QBSync.changed(); backTo(params, id); });
            } }] });
        }
      }));
    }
    main.appendChild(h('button', { class: 'link-btn', text: 'Cancel', onclick: function () { backTo(params, id); } }));
  });

  // ---------- the card browser ----------
  var B = { query: '', filter: 'all', area: '', topic: '', shown: 60, selected: null };
  var CHIPS = [
    ['all', 'All'], ['rotation', 'In rotation'], ['due', 'Due'], ['new', 'New'], ['flagged', 'Flagged'], ['suspended', 'Suspended'],
    ['buried', 'Buried'], ['edited', 'Edited'], ['starred', 'Starred'], ['missed', 'Missed last time'],
    ['problem', 'Problem solving']
  ];
  var CB_SORTS = [['auto', 'Default'], ['due', 'Due date'], ['az', 'Question A–Z'], ['area', 'Subject area'],
                  ['edited', 'Recently edited'], ['lapses', 'Most forgotten']];
  function lc(s) { return (s || '').toLowerCase(); }

  function results() {
    var now = Date.now();
    var terms = lc(B.query).split(/\s+/).filter(Boolean);
    var out = [];
    var qs = St.questions || [];
    for (var i = 0; i < qs.length; i++) {
      var q = qs[i];
      if (B.area && q.subjectArea !== B.area) continue;
      if (B.topic && q.topic !== B.topic) continue;
      var s = RT.srs.get(q.id);
      switch (B.filter) {
        case 'due': if (!s || QBSR.isNew(s) || QBSR.isHidden(s, now) || s.due > now) continue; break;
        case 'rotation': if (!s || QBSR.isNew(s)) continue; break;
        case 'new': if (!QBSR.isNew(s) || QBSR.isHidden(s, now)) continue; break;
        case 'flagged': if (!s || !s.cf) continue; break;
        case 'suspended': if (!s || !s.susp) continue; break;
        case 'buried': if (!s || !(s.bury > now)) continue; break;
        case 'edited': if (!St.edits.has(q.id)) continue; break;
        case 'starred': if (!RT.bookmarks.has(q.id)) continue; break;
        case 'missed': var a = RT.attempts.get(q.id); if (!a || a.lastCorrect !== false) continue; break;
        case 'problem': if (!QBStore.isProblemType(q.type)) continue; break;
      }
      if (terms.length) {
        var hay = lc(q.q + ' ' + Object.keys(q.choices || {}).map(function (k) { return q.choices[k]; }).join(' ') + ' ' +
          q.answerText + ' ' + q.subjectArea + ' ' + q.topic + ' ' + q.subtopic + ' ' + q.id);
        var ok = true;
        for (var t = 0; t < terms.length; t++) if (hay.indexOf(terms[t]) < 0) { ok = false; break; }
        if (!ok) continue;
      }
      out.push(q);
    }
    var how = QBUI.sortValue('cardbrowser', 'auto');
    if (how === 'auto') how = (B.filter === 'due' || B.filter === 'rotation') ? 'due' : 'bank';
    function dueOf(q) { var st = RT.srs.get(q.id); return st && !QBSR.isNew(st) ? st.due : Infinity; }
    function editedAt(q) { var r = St.edits.get(q.id); return r && r.at ? Date.parse(r.at) : 0; }
    var cmp = {
      due: function (a, b) { return dueOf(a) - dueOf(b); },
      az: function (a, b) { return QBUI.cmpText(a.q, b.q); },
      area: function (a, b) { return QBUI.cmpText(a.subjectArea, b.subjectArea) || QBUI.cmpText(a.topic, b.topic); },
      edited: function (a, b) { return editedAt(b) - editedAt(a); },
      lapses: function (a, b) { var x = RT.srs.get(a.id), y = RT.srs.get(b.id); return ((y && y.lapses) || 0) - ((x && x.lapses) || 0); }
    }[how];
    if (cmp) out = out.map(function (q, i) { return [q, i]; }).sort(function (x, y) { return cmp(x[0], y[0]) || x[1] - y[1]; }).map(function (x) { return x[0]; });
    return out;
  }

  QBUI.route('cardbrowser', function (params, main) {
    QBUI.setTitle('Card browser');
    if (params.get('filter')) { B.filter = params.get('filter'); B.selected = null; }
    var list = h('div', { class: 'group cb-list' });
    var countEl = h('span', { class: 'cb-count' });
    var selBtn = h('button', { class: 'link-btn cb-selbtn' });
    var bar = h('div', { class: 'cb-bar', hidden: 'hidden' });
    var current = [];

    var search = h('input', { type: 'search', placeholder: 'Search cards', value: B.query, autocapitalize: 'off' });
    var timer = null;
    search.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () { B.query = search.value; B.shown = 60; paint(); }, 180);
    });
    main.appendChild(search);

    var chips = h('div', { class: 'cb-chips' });
    CHIPS.forEach(function (c) {
      chips.appendChild(h('button', { class: 'cb-chip' + (B.filter === c[0] ? ' on' : ''), text: c[1], onclick: function () {
        B.filter = c[0]; B.shown = 60;
        chips.querySelectorAll('.cb-chip').forEach(function (x) { x.classList.toggle('on', x.textContent === c[1]); });
        paint();
      } }));
    });
    main.appendChild(chips);

    // subject area and topic narrowing
    var areaSel = h('select', { class: 'cb-select' });
    var topicSel = h('select', { class: 'cb-select' });
    var areasInBank = {};
    (St.questions || []).forEach(function (q) { if (q.subjectArea) areasInBank[q.subjectArea] = (areasInBank[q.subjectArea] || 0) + 1; });
    areaSel.appendChild(h('option', { value: '', text: 'All subject areas' }));
    var ordered = QBStore.subjectAreas().filter(function (a) { return areasInBank[a]; });
    Object.keys(areasInBank).sort().forEach(function (a) { if (ordered.indexOf(a) < 0) ordered.push(a); });
    ordered.forEach(function (a) { areaSel.appendChild(h('option', { value: a, text: a + '  (' + areasInBank[a] + ')' })); });
    areaSel.value = B.area;
    function fillTopicSel() {
      topicSel.innerHTML = '';
      topicSel.appendChild(h('option', { value: '', text: 'All topics' }));
      var seen = {};
      (St.questions || []).forEach(function (q) { if (q.subjectArea === B.area && q.topic) seen[q.topic] = (seen[q.topic] || 0) + 1; });
      Object.keys(seen).sort().forEach(function (t) { topicSel.appendChild(h('option', { value: t, text: t + '  (' + seen[t] + ')' })); });
      topicSel.value = B.topic;
      topicSel.hidden = !B.area;
    }
    areaSel.addEventListener('change', function () { B.area = areaSel.value; B.topic = ''; B.shown = 60; fillTopicSel(); paint(); });
    topicSel.addEventListener('change', function () { B.topic = topicSel.value; B.shown = 60; paint(); });
    fillTopicSel();
    main.appendChild(h('div', { class: 'cb-filters' }, areaSel, topicSel));

    var overview = h('div', { class: 'cb-overview' });
    main.appendChild(overview);
    var cbSort = QBUI.sortControl({ key: 'cardbrowser', options: CB_SORTS, onChange: function () { B.shown = 60; paint(); } });
    main.appendChild(h('div', { class: 'cb-tools' }, countEl, cbSort.el, selBtn));
    main.appendChild(list);
    var more = h('button', { class: 'link-btn', text: 'Show more', onclick: function () { B.shown += 120; paint(true); } });
    main.appendChild(more);
    document.body.appendChild(bar);
    // the bar lives outside the screen; take it away when the screen goes
    var watch = function () { if (!document.body.contains(list)) { bar.remove(); document.body.classList.remove('cb-selecting'); window.removeEventListener('hashchange', watch); } };
    window.addEventListener('hashchange', watch);

    function selecting() { return !!B.selected; }
    function setSelecting(on, firstId) {
      B.selected = on ? new Set(firstId ? [firstId] : []) : null;
      paint(true);
    }
    selBtn.onclick = function () {
      if (!selecting()) setSelecting(true);
      else setSelecting(false);
    };

    function row(q, now) {
      var f = flagOf(q.id);
      var d = dueLabel(q.id, now);
      var on = selecting() && B.selected.has(q.id);
      var r = h('div', { class: 'cb-row' + (on ? ' sel' : '') + (isSusp(q.id) ? ' susp' : ''), 'data-id': q.id },
        selecting() ? h('span', { class: 'cb-tick' + (on ? ' on' : '') }) : null,
        h('span', { class: 'cb-flag', style: f ? 'background:' + FLAGS[f].color : '' }),
        h('div', { class: 'grow' },
          h('div', { class: 'cb-q', text: (q.q || '').replace(/\s+/g, ' ') }),
          h('div', { class: 'cb-sub', text: [q.subjectArea, q.topic].filter(Boolean).join(' · ') + (St.edits.has(q.id) ? '  · edited' : '') })),
        h('span', { class: 'cb-due ' + d.cls, text: d.text }));
      var pressTimer = null, longPressed = false;
      r.addEventListener('touchstart', function () {
        longPressed = false;
        pressTimer = setTimeout(function () {
          longPressed = true;
          if (navigator.vibrate) try { navigator.vibrate(12); } catch (e) { /* ignore */ }
          if (!selecting()) setSelecting(true, q.id);
          else { toggle(q.id); }
        }, 450);
      }, { passive: true });
      ['touchend', 'touchmove', 'touchcancel'].forEach(function (ev) { r.addEventListener(ev, function () { clearTimeout(pressTimer); }, { passive: true }); });
      r.addEventListener('contextmenu', function (e) { e.preventDefault(); if (!selecting()) setSelecting(true, q.id); });
      r.addEventListener('click', function () {
        if (longPressed) { longPressed = false; return; }
        if (selecting()) toggle(q.id);
        else cardMenu(q, { from: 'browser', onChanged: function () { paint(true); }, onRemoved: function () { paint(true); } });
      });
      return r;
    }
    function toggle(id) {
      if (B.selected.has(id)) B.selected.delete(id); else B.selected.add(id);
      paint(true);
    }

    function paint(keepScroll) {
      var y = window.scrollY;
      current = results();
      var now = Date.now();
      list.innerHTML = '';
      var n = Math.min(B.shown, current.length);
      for (var i = 0; i < n; i++) list.appendChild(row(current[i], now));
      if (!current.length) list.appendChild(h('div', { class: 'group-row' }, h('span', { class: 'sub', text: 'No cards match.' })));
      more.hidden = current.length <= n;
      var total = current.length.toLocaleString();
      countEl.textContent = selecting() ? B.selected.size + ' selected of ' + total : total + ' card' + (current.length === 1 ? '' : 's');
      selBtn.textContent = selecting() ? 'Done' : 'Select';
      document.body.classList.toggle('cb-selecting', selecting());
      paintOverview(now);
      paintBar();
      if (keepScroll) window.scrollTo(0, y);
    }

    // the cards being studied, by when they come back
    function paintOverview(now) {
      overview.innerHTML = '';
      if (B.filter !== 'rotation' && B.filter !== 'due') { overview.hidden = true; return; }
      overview.hidden = false;
      var end = QBSR.nextDayStart(now), buckets = [0, 0, 0, 0], held = 0, ease = 0, n = 0;
      current.forEach(function (q) {
        var st = RT.srs.get(q.id);
        if (!st) return;
        if (QBSR.isHidden(st, now)) { held++; return; }
        n++; ease += st.ef || 2.5;
        if (st.due <= now) buckets[0]++;
        else if (st.due < end) buckets[0]++;
        else if (st.due < end + DAY) buckets[1]++;
        else if (st.due < end + 7 * DAY) buckets[2]++;
        else buckets[3]++;
      });
      [['Due today', buckets[0]], ['Tomorrow', buckets[1]], ['This week', buckets[2]], ['Later', buckets[3]]].forEach(function (b) {
        overview.appendChild(h('div', { class: 'cb-ov' }, h('div', { class: 'n', text: String(b[1]) }), h('div', { class: 'l', text: b[0] })));
      });
      if (held) overview.appendChild(h('div', { class: 'cb-ov-note', text: held + ' suspended or buried' }));
    }
    function ids() { return Array.from(B.selected || []); }
    function afterBulk(msg) { toast(msg); paint(true); }
    function paintBar() {
      bar.hidden = !selecting();
      if (!selecting()) return;
      bar.innerHTML = '';
      var none = !B.selected.size;
      var allSusp = !none && ids().every(isSusp);
      [
        ['Move', function () { moveSheet(ids(), function (n) { afterBulk('Moved ' + n + ' card' + (n === 1 ? '' : 's')); }); }],
        ['Flag', function () { flagSheet(ids(), function () { paint(true); }); }],
        [allSusp ? 'Unsuspend' : 'Suspend', function () {
          var list2 = ids();
          setSuspended(list2, !allSusp).then(function () { afterBulk((allSusp ? 'Unsuspended ' : 'Suspended ') + list2.length); });
        }],
        ['More', function () {
          var list3 = ids();
          sheet({ title: list3.length + ' card' + (list3.length === 1 ? '' : 's') + ' selected', items: [
            { label: 'Select all ' + current.length.toLocaleString(), onclick: function () { B.selected = new Set(current.map(function (q) { return q.id; })); paint(true); } },
            { label: 'Clear selection', onclick: function () { B.selected = new Set(); paint(true); } },
            list3.length ? { label: 'Bury until tomorrow', onclick: function () { setBuried(list3, true).then(function () { afterBulk('Buried ' + list3.length); }); } } : null,
            list3.length ? { label: 'Unbury', onclick: function () { setBuried(list3, false).then(function () { afterBulk('Unburied ' + list3.length); }); } } : null,
            list3.length ? { label: 'Set due date…', onclick: function () { dueSheet(list3, function () { paint(true); }); } } : null,
            list3.length ? { label: 'Star', onclick: function () {
              Promise.all(list3.filter(function (id) { return !RT.bookmarks.has(id); }).map(QBUI.toggleBookmark)).then(function () { afterBulk('Starred ' + list3.length); });
            } } : null,
            list3.length ? { label: 'Reset cards…', danger: true, onclick: function () {
              sheet({ title: 'Reset ' + list3.length + ' cards?', message: 'They become new cards again and their review history is forgotten.',
                items: [{ label: 'Reset', danger: true, onclick: function () { forget(list3).then(function () { afterBulk('Reset ' + list3.length); }); } }] });
            } } : null
          ] });
        }]
      ].forEach(function (b) {
        var btn = h('button', { class: 'cb-bar-btn', text: b[0], onclick: b[1] });
        if (none && b[0] !== 'More') btn.disabled = true;
        bar.appendChild(btn);
      });
    }

    paint();
  });

  // Move several cards to one place in the outline.
  function moveSheet(idList, done) {
    var first = St.byId[idList[0]] || {};
    var fu = filedUnder({ subjectArea: first.subjectArea, topic: first.topic, subtopic: first.subtopic });
    sheet({
      title: 'Move ' + idList.length + ' card' + (idList.length === 1 ? '' : 's'),
      message: 'Choose where they belong.',
      content: fu.el,
      items: [{ label: 'Move', keepOpen: true, onclick: function () {
        var v = fu.value();
        if (!v.subjectArea) { toast('Choose a subject area'); return; }
        var edits = idList.map(function (id) { return { id: id, fields: v }; });
        QBStore.saveEdits(edits).then(function () {
          if (window.QBSync) QBSync.changed();
          closeSheet();
          done(idList.length);
        });
      } }]
    });
  }

  return {
    sheet: sheet, closeSheet: closeSheet, cardMenu: cardMenu, flagOf: flagOf, FLAGS: FLAGS,
    isSusp: isSusp, isBuried: isBuried, parseDays: parseDays, filedUnder: filedUnder,
    tagRow: tagRow, pickSheet: pickSheet
  };
})();
