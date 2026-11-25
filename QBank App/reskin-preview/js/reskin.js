/* QBank 2027 Reskin — Material 3 Expressive + Pinterest Fluid Runtime */
(function () {
  'use strict';
  if (typeof QBUI === 'undefined') return;

  var docEl = document.documentElement;
  var TAB_ORDER = { home: 0, primers: 1, review: 2, driller: 3, cards: 4 };
  var TOP_LEVEL = ['home', 'primers', 'review', 'driller', 'cards'];
  var TAB_OF = { browse: 'cards', cardbrowser: 'cards', drill: 'review' };
  var REDUCED_MQ = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : null;

  var PALETTE_BG = {
    cobalt: { dark: '#0b0f17', light: '#f4f7fc' },
    sage:   { dark: '#0a120e', light: '#f3f8f4' },
    coral:  { dark: '#150e12', light: '#fdf5f7' },
    iris:   { dark: '#0d0c18', light: '#f6f4fc' }
  };

  // ---------- 1. Studio Preferences (Palette, Motion, Phone Frame) ----------
  function lsGet(k, def) {
    try { var v = localStorage.getItem(k); return v || def; } catch (e) { return def; }
  }
  function lsSet(k, v) {
    try { localStorage.setItem(k, v); } catch (e) {}
  }

  var state = {
    palette: lsGet('qb_reskin_palette', 'cobalt'),
    motion:  lsGet('qb_reskin_motion', 'spring'),
    frame:   lsGet('qb_reskin_frame', window.innerWidth >= 720 ? 'phone' : 'wide')
  };

  function syncThemeMeta() {
    var mode = docEl.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
    var meta = document.querySelector('meta[name="theme-color"]');
    var pal = PALETTE_BG[state.palette] || PALETTE_BG.cobalt;
    if (meta) meta.setAttribute('content', pal[mode]);
  }

  function applyStudioState() {
    docEl.setAttribute('data-palette', state.palette);
    docEl.setAttribute('data-motion', state.motion);
    document.body.classList.toggle('phone-frame', state.frame === 'phone');
    syncThemeMeta();
    syncStudioButtons();
    requestAnimationFrame(updateNavIndicator);
  }

  function syncStudioButtons() {
    var themeNow = docEl.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
    document.querySelectorAll('[data-set-palette]').forEach(function (b) {
      b.classList.toggle('on', b.getAttribute('data-set-palette') === state.palette);
    });
    document.querySelectorAll('[data-set-theme]').forEach(function (b) {
      b.classList.toggle('on', b.getAttribute('data-set-theme') === themeNow);
    });
    document.querySelectorAll('[data-set-motion]').forEach(function (b) {
      b.classList.toggle('on', b.getAttribute('data-set-motion') === state.motion);
    });
    document.querySelectorAll('[data-set-frame]').forEach(function (b) {
      b.classList.toggle('on', b.getAttribute('data-set-frame') === state.frame);
    });
  }

  var origApplyTheme = QBUI.applyTheme;
  QBUI.applyTheme = function (t) {
    origApplyTheme(t);
    syncThemeMeta();
    syncStudioButtons();
  };

  // ---------- 2. Material 3 Rounded Icons (Line + Filled active states) ----------
  var M3_ICONS = {
    home: {
      line: '<path d="M4 10.5 12 4l8 6.5V19a2 2 0 0 1-2 2h-4v-6h-4v6H6a2 2 0 0 1-2-2z"/>',
      fill: '<path fill="currentColor" stroke="none" d="M10.75 3.1a2 2 0 0 1 2.5 0l7 5.6A2 2 0 0 1 21 10.26V19a2.5 2.5 0 0 1-2.5 2.5H15a1 1 0 0 1-1-1v-5.5h-4v5.5a1 1 0 0 1-1 1H5.5A2.5 2.5 0 0 1 3 19v-8.74a2 2 0 0 1 .75-1.56l7-5.6Z"/>'
    },
    library: {
      line: '<path d="M5 19V5.5A2.5 2.5 0 0 1 7.5 3H19v15H7.5A2.5 2.5 0 0 0 5 20.5z"/><path d="M5 18.5A2.5 2.5 0 0 0 7.5 21H19"/><path d="M9.5 7.5h5.5"/>',
      fill: '<path fill="currentColor" stroke="none" d="M7.5 2.5H19a1.5 1.5 0 0 1 1.5 1.5v13a1 1 0 0 1-1 1H7.5a3 3 0 0 0-2 .76V5a2.5 2.5 0 0 1 2-2.5Zm2 4.25a.75.75 0 0 0 0 1.5h5.5a.75.75 0 0 0 0-1.5h-5.5ZM5.5 20.2a2 2 0 0 1 2-1.2H19.5a.75.75 0 0 1 0 1.5H7.5a2 2 0 0 1-2-.3Z"/>'
    },
    review: {
      line: '<path d="M6.5 3.5h8l4 4V19a2 2 0 0 1-2 2h-10a2 2 0 0 1-2-2V5.5a2 2 0 0 1 2-2z"/><path d="M14 3.5V8h4.5M8.5 12.5h7M8.5 16h4.5"/>',
      fill: '<path fill="currentColor" stroke="none" d="M6.5 2.5h7.6a1.5 1.5 0 0 1 1.06.44l3.9 3.9a1.5 1.5 0 0 1 .44 1.06V19a2.5 2.5 0 0 1-2.5 2.5H6.5A2.5 2.5 0 0 1 4 19V5a2.5 2.5 0 0 1 2.5-2.5Zm2 9.25a.75.75 0 0 0 0 1.5h7a.75.75 0 0 0 0-1.5h-7Zm0 3.75a.75.75 0 0 0 0 1.5h4.5a.75.75 0 0 0 0-1.5h-4.5Z"/>'
    },
    drill: {
      line: '<rect x="5" y="3" width="14" height="18" rx="3"/><path d="M8.5 7.5h7"/><circle cx="8.8" cy="12.2" r="1" fill="currentColor" stroke="none"/><circle cx="12" cy="12.2" r="1" fill="currentColor" stroke="none"/><circle cx="15.2" cy="12.2" r="1" fill="currentColor" stroke="none"/><circle cx="8.8" cy="16.2" r="1" fill="currentColor" stroke="none"/><circle cx="12" cy="16.2" r="1" fill="currentColor" stroke="none"/><circle cx="15.2" cy="16.2" r="1" fill="currentColor" stroke="none"/>',
      fill: '<path fill="currentColor" stroke="none" d="M7.5 2.5h9A3.5 3.5 0 0 1 20 6v12a3.5 3.5 0 0 1-3.5 3.5h-9A3.5 3.5 0 0 1 4 18V6a3.5 3.5 0 0 1 3.5-3.5ZM8.5 6.8a.9.9 0 0 0 0 1.8h7a.9.9 0 0 0 0-1.8h-7Zm.3 6.5a1.1 1.1 0 1 0 0-2.2 1.1 1.1 0 0 0 0 2.2Zm3.2 0a1.1 1.1 0 1 0 0-2.2 1.1 1.1 0 0 0 0 2.2Zm3.2 0a1.1 1.1 0 1 0 0-2.2 1.1 1.1 0 0 0 0 2.2Zm-6.4 3.9a1.1 1.1 0 1 0 0-2.2 1.1 1.1 0 0 0 0 2.2Zm3.2 0a1.1 1.1 0 1 0 0-2.2 1.1 1.1 0 0 0 0 2.2Zm3.2 0a1.1 1.1 0 1 0 0-2.2 1.1 1.1 0 0 0 0 2.2Z"/>'
    },
    cards: {
      line: '<rect x="3.5" y="6.5" width="13.5" height="14" rx="3"/><path d="M7.5 3.5h10A3 3 0 0 1 20.5 6.5v10"/>',
      fill: '<path fill="currentColor" stroke="none" d="M6.5 5.5h8.5a3 3 0 0 1 3 3V18a3 3 0 0 1-3 3H6.5a3 3 0 0 1-3-3V8.5a3 3 0 0 1 3-3Zm1.5-3h9.5A3.5 3.5 0 0 1 21 6v9.5a1 1 0 0 1-2 0V6a1.5 1.5 0 0 0-1.5-1.5H8a1 1 0 0 1 0-2Z"/>'
    },
    palette: {
      line: '<path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.8-.8 1.8-1.7 0-.4-.15-.8-.42-1.12-.26-.32-.42-.72-.42-1.18a1.6 1.6 0 0 1 1.6-1.6H16.5A4.5 4.5 0 0 0 21 10.9C21 6.4 17 3 12 3z"/><circle cx="7.5" cy="10.5" r="1" fill="currentColor" stroke="none"/><circle cx="10.5" cy="7.5" r="1" fill="currentColor" stroke="none"/><circle cx="14.5" cy="7.5" r="1" fill="currentColor" stroke="none"/><circle cx="16.5" cy="11" r="1" fill="currentColor" stroke="none"/>'
    }
  };

  var origIcon = QBUI.icon;
  QBUI.icon = function (name) {
    var m = M3_ICONS[name];
    if (m && m.fill) {
      return '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
        '<g class="ic-line">' + m.line + '</g>' +
        '<g class="ic-fill">' + m.fill + '</g>' +
        '</svg>';
    }
    if (m && m.line) {
      return '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
        m.line + '</svg>';
    }
    return origIcon(name);
  };

  // ---------- 3. Floating Bottom Dock Indicator ----------
  function updateNavIndicator() {
    var nav = document.getElementById('bottomNav');
    if (!nav || nav.style.display === 'none') return;
    var ind = nav.querySelector('.nav-indicator');
    var active = nav.querySelector('button.active');
    if (!ind) return;
    if (!active) { ind.style.opacity = '0'; return; }
    var navRect = nav.getBoundingClientRect();
    var btnRect = active.getBoundingClientRect();
    if (!btnRect.width) return;
    ind.style.width = btnRect.width + 'px';
    ind.style.transform = 'translateX(' + (btnRect.left - navRect.left) + 'px)';
    ind.style.opacity = '1';
  }

  // ---------- 4. View Transitions + Directional Navigation ----------
  var supportsVT = typeof document.startViewTransition === 'function';
  if (supportsVT) docEl.classList.add('vt-ready');

  var _navHint = null;
  var _prevRoute = null;
  var _prevHash = null;
  var _booted = false;

  var origGo = QBUI.go, origLeave = QBUI.leave, origUp = QBUI.up, origTab = QBUI.tab, origSwap = QBUI.swap;
  QBUI.go = function (h) { _navHint = 'forward'; return origGo(h); };
  QBUI.leave = function (fb) { _navHint = 'backward'; return origLeave(fb); };
  QBUI.up = function (h) { _navHint = 'backward'; return origUp(h); };
  QBUI.tab = function (h) { _navHint = 'tab'; return origTab(h); };
  QBUI.swap = function (h) { _navHint = 'swap'; return origSwap(h); };

  function clearMorphClasses() {
    document.querySelectorAll('.vt-morph').forEach(function (el) {
      el.classList.remove('vt-morph');
    });
  }

  function applyStagger() {
    var screen = document.getElementById('screen');
    if (!screen) return;
    var items = screen.querySelectorAll(
      '.hero, .tile, .continue-card, .fold-subject, .pick-subject, .group > .group-row, .row-list > .row-item, .card'
    );
    var idx = 0;
    for (var i = 0; i < items.length && idx < 10; i++) {
      var el = items[i];
      if (el.closest && el.closest('details:not([open])')) continue;
      el.style.setProperty('--stagger-i', String(idx++));
      el.classList.add('spring-in');
    }
  }

  function routeFocusIfSafe() {
    var screen = document.getElementById('screen');
    if (screen && screen.querySelector('input[type="search"], input[autofocus]')) return;
    var title = document.getElementById('screenTitle');
    if (title && title.focus) {
      try { title.focus({ preventScroll: true }); } catch (e) { title.focus(); }
    }
  }

  function computeTransitionType(nextPath, nextHash) {
    var hint = _navHint;
    _navHint = null;

    if (!_booted) return null;
    if (nextHash === _prevHash && nextPath === 'cards/session') return 'card';

    var prevBase = _prevRoute ? (TAB_OF[_prevRoute.split('/')[0]] || _prevRoute.split('/')[0]) : null;
    var nextBase = TAB_OF[nextPath.split('/')[0]] || nextPath.split('/')[0];
    var prevTop = _prevRoute && TOP_LEVEL.indexOf(_prevRoute) !== -1;
    var nextTop = TOP_LEVEL.indexOf(nextPath) !== -1;

    if (prevTop && nextTop && prevBase !== nextBase) {
      return (TAB_ORDER[nextBase] || 0) > (TAB_ORDER[prevBase] || 0) ? 'tab-right' : 'tab-left';
    }
    if (hint === 'backward') return 'backward';
    if (hint === 'forward') return 'forward';
    if (prevTop && !nextTop) return 'forward';
    if (!prevTop && nextTop) return 'backward';
    if (nextPath === 'cards/session' || nextPath === 'practice' || nextPath === 'drill/run' || nextPath === 'driller/run') {
      return hint === 'swap' ? 'card' : 'forward';
    }
    return 'fade';
  }

  var origNavigate = QBUI.navigate;
  QBUI.navigate = function () {
    var parsed = QBUI.parseHash();
    var nextPath = parsed.path;
    var nextHash = location.hash || '#/home';
    var tType = computeTransitionType(nextPath, nextHash);
    var skipStagger = (nextPath === 'cards/session' && nextHash === _prevHash);

    _prevRoute = nextPath;
    _prevHash = nextHash;
    _booted = true;

    function runUpdate() {
      origNavigate();
      if (!skipStagger) applyStagger();
      requestAnimationFrame(updateNavIndicator);
    }

    var reduced = REDUCED_MQ && REDUCED_MQ.matches;
    if (!supportsVT || reduced || !tType) {
      clearMorphClasses();
      runUpdate();
      routeFocusIfSafe();
      return;
    }

    var vt;
    try {
      vt = document.startViewTransition({ update: runUpdate, types: [tType] });
    } catch (e) {
      vt = document.startViewTransition(runUpdate);
    }
    if (vt && vt.finished) {
      vt.finished.finally(function () {
        clearMorphClasses();
        routeFocusIfSafe();
      });
    } else {
      clearMorphClasses();
    }
  };

  // ---------- 5. Tactile Ink Ripple & Shared-Element Origin Tagging ----------
  var RIPPLE_SEL = '.btn, .tile, .group-row, .row-item, .choice, .capsule, .continue-card, .drill-banner, .cb-chip, .key, .ak-show, .ak-grades button, .iconbtn, nav.bottom button, .sh-item, .studio-pill';

  document.addEventListener('pointerdown', function (e) {
    if (e.button && e.button !== 0) return;
    if (REDUCED_MQ && REDUCED_MQ.matches) return;
    var target = e.target && e.target.closest ? e.target.closest(RIPPLE_SEL) : null;
    if (!target || target.disabled) return;

    var rect = target.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    var size = Math.max(rect.width, rect.height) * 1.15;
    var rip = document.createElement('span');
    rip.className = 'ink-ripple';
    rip.style.width = size + 'px';
    rip.style.height = size + 'px';
    rip.style.left = (e.clientX - rect.left) + 'px';
    rip.style.top = (e.clientY - rect.top) + 'px';
    target.appendChild(rip);

    var cleaned = false;
    function cleanup() {
      if (cleaned) return;
      cleaned = true;
      if (rip.parentNode) rip.parentNode.removeChild(rip);
    }
    rip.addEventListener('animationend', cleanup, { once: true });
    setTimeout(cleanup, 600);
  }, { passive: true });

  // ---------- 6. Scroll-Driven Header Fallback ----------
  var supportsScrollTimeline = window.CSS && CSS.supports &&
    CSS.supports('(animation-timeline: scroll()) and (animation-range: 0% 100%)');

  if (!supportsScrollTimeline) {
    var updateScrollHeader = function () {
      document.body.classList.toggle('header-condensed', (window.scrollY || window.pageYOffset || 0) > 28);
    };
    window.addEventListener('scroll', updateScrollHeader, { passive: true });
  }

  // ---------- 7. Studio Popover Wiring + Boot ----------
  function initStudio() {
    var btn = document.getElementById('studioBtn');
    var panel = document.getElementById('studioPanel');
    if (btn) btn.innerHTML = QBUI.icon('palette');
    if (!btn || !panel) return;

    function setOpen(open) {
      panel.hidden = !open;
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    }

    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      setOpen(panel.hidden);
    });

    panel.addEventListener('click', function (e) {
      var p = e.target.closest('[data-set-palette]');
      if (p) {
        state.palette = p.getAttribute('data-set-palette');
        lsSet('qb_reskin_palette', state.palette);
        applyStudioState();
        return;
      }
      var th = e.target.closest('[data-set-theme]');
      if (th) {
        var mode = th.getAttribute('data-set-theme');
        if (window.QBStore && QBStore.state && QBStore.state.settings) {
          QBStore.state.settings.theme = mode;
          if (QBStore.saveSetting) QBStore.saveSetting('theme', mode);
        }
        QBUI.applyTheme(mode);
        return;
      }
      var mt = e.target.closest('[data-set-motion]');
      if (mt) {
        state.motion = mt.getAttribute('data-set-motion');
        lsSet('qb_reskin_motion', state.motion);
        applyStudioState();
        return;
      }
      var fr = e.target.closest('[data-set-frame]');
      if (fr) {
        state.frame = fr.getAttribute('data-set-frame');
        lsSet('qb_reskin_frame', state.frame);
        applyStudioState();
      }
    });

    document.addEventListener('click', function (e) {
      if (!panel.hidden && !panel.contains(e.target) && !btn.contains(e.target)) {
        setOpen(false);
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !panel.hidden) {
        setOpen(false);
        btn.focus();
      }
    });

    applyStudioState();
  }

  window.addEventListener('resize', function () {
    requestAnimationFrame(updateNavIndicator);
  }, { passive: true });

  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(function () { requestAnimationFrame(updateNavIndicator); });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initStudio);
  } else {
    initStudio();
  }
})();
