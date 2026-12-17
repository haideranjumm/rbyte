(function () {
  'use strict';
  window.rbReady = true; // tells the head script that .reveal content will be shown
  var d = document;
  var root = d.documentElement;

  // Theme: follows the system unless the visitor picks the other one.
  // A choice equal to the system setting is forgotten, so the site keeps following the system.
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  var themeBtn = d.querySelector('.theme-btn');
  var themeMeta = d.querySelector('meta[name="theme-color"]');
  function systemDark() { return !!(mq && mq.matches); }
  function isDark() {
    var t = root.getAttribute('data-theme');
    return t ? t === 'dark' : systemDark();
  }
  function syncTheme() {
    var dark = isDark();
    if (themeBtn) themeBtn.setAttribute('aria-pressed', dark ? 'true' : 'false');
    if (themeMeta) themeMeta.setAttribute('content', dark ? '#15171c' : '#f3efe6');
  }
  function store(v) {
    try { v ? localStorage.setItem('theme', v) : localStorage.removeItem('theme'); } catch (e) {}
  }
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = isDark() ? 'light' : 'dark';
      if ((next === 'dark') === systemDark()) {
        root.removeAttribute('data-theme');
        store(null);
      } else {
        root.setAttribute('data-theme', next);
        store(next);
      }
      syncTheme();
    });
  }
  if (mq) {
    var onSystem = function () { syncTheme(); };
    mq.addEventListener ? mq.addEventListener('change', onSystem) : mq.addListener(onSystem);
  }
  syncTheme();

  // Sticky header shadow
  var header = d.querySelector('.site-header');
  function onScroll() {
    if (header) header.classList.toggle('scrolled', window.scrollY > 8);
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Mobile menu
  var btn = d.querySelector('.menu-btn');
  if (btn && header) {
    btn.addEventListener('click', function () {
      var open = header.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    var closeMenu = function () {
      header.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
    };
    d.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', closeMenu);
    });
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && header.classList.contains('open')) {
        closeMenu();
        btn.focus();
      }
    });
  }

  // Reveal on scroll
  var items = d.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add('in');
          io.unobserve(e.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Scroll-linked effects, all updated in one animation frame (CSS does the drawing):
  //  - photo hero: --hp 0..1 as the hero scrolls away (photo drifts, copy rises and fades)
  //  - [data-scroll] sections: --in 0..1 while entering, --bp -1..1 as they cross the screen
  var hero = d.querySelector('.hero-photo') || d.querySelector('.hero');
  var scrollers = d.querySelectorAll('[data-scroll]');
  if (!reduceMotion && (hero || scrollers.length)) {
    var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };
    var tick = false;
    var update = function () {
      tick = false;
      var vh = window.innerHeight;
      if (hero) {
        hero.style.setProperty('--hp', clamp(window.scrollY / (hero.offsetHeight * 0.9), 0, 1).toFixed(3));
        hero.style.setProperty('--hx', clamp(window.scrollY / 160, 0, 1).toFixed(3));
      }
      scrollers.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < -vh * 0.2 || r.top > vh * 1.2) return; // off screen: leave as is
        el.style.setProperty('--in', clamp((vh - r.top) / (vh * 0.75), 0, 1).toFixed(3));
        el.style.setProperty('--bp', clamp(((r.top + r.height / 2) - vh / 2) / (vh / 2 + r.height / 2), -1, 1).toFixed(3));
      });
    };
    var request = function () {
      if (!tick) { tick = true; window.requestAnimationFrame(update); }
    };
    window.addEventListener('scroll', request, { passive: true });
    window.addEventListener('resize', request);
    update();
  }

  // Homepage hero light: follows the pointer on desktop, drifts slowly on touch screens, only while the hero is on screen
  var spot = d.querySelector('[data-spot]');
  var lit = spot && spot.querySelector('.hero-lit');
  if (lit && !reduceMotion) {
    var place = function (x, y) {
      var r = lit.getBoundingClientRect();
      lit.style.setProperty('--mx', (x - r.left).toFixed(0) + 'px');
      lit.style.setProperty('--my', (y - r.top).toFixed(0) + 'px');
    };
    var fine = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    if (fine) {
      var pend = null;
      spot.addEventListener('pointermove', function (e) {
        if (!pend) window.requestAnimationFrame(function () { place(pend.x, pend.y); pend = null; });
        pend = { x: e.clientX, y: e.clientY };
      });
    } else {
      var t0 = performance.now(), on = false, raf = 0;
      var drift = function (now) {
        var r = spot.getBoundingClientRect(), t = (now - t0) / 1000;
        place(r.left + r.width * (0.5 + 0.28 * Math.sin(t * 0.35)), r.top + r.height * (0.42 + 0.16 * Math.sin(t * 0.53 + 1)));
        raf = on ? window.requestAnimationFrame(drift) : 0;
      };
      var setOn = function (v) { on = v; if (on && !raf) raf = window.requestAnimationFrame(drift); };
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (es) { setOn(es[0].isIntersecting); }).observe(spot);
      } else {
        setOn(true);
      }
    }
  }

  // Services panel: the row under the pointer or keyboard focus opens; one row is always open
  var rows = d.querySelectorAll('.svc-row');
  var openRow = function (row) {
    rows.forEach(function (r) { r.classList.toggle('is-open', r === row); });
  };
  rows.forEach(function (row) {
    row.addEventListener('mouseenter', function () { openRow(row); });
    row.addEventListener('focusin', function () { openRow(row); });
  });
  // On touch screens the row nearest the middle of the screen opens while scrolling
  var touch = !(window.matchMedia && window.matchMedia('(hover: hover)').matches);
  if (touch && rows.length) {
    var pick = function () {
      var mid = window.innerHeight / 2, best = null, dist = 1e9;
      rows.forEach(function (r) {
        var b = r.getBoundingClientRect(), c = Math.abs(b.top + 40 - mid);
        if (c < dist) { dist = c; best = r; }
      });
      if (best && !best.classList.contains('is-open')) openRow(best);
    };
    var pickTick = false;
    window.addEventListener('scroll', function () {
      if (!pickTick) { pickTick = true; window.requestAnimationFrame(function () { pickTick = false; pick(); }); }
    }, { passive: true });
  }

  // Pinned services: while the section holds still, one photo splits into the four service cards
  var pins = d.querySelectorAll('[data-pin]');
  if (pins.length && !reduceMotion) {
    var cl = function (v) { return Math.min(1, Math.max(0, v)); };
    var pinTick = false;
    var pinUpdate = function () {
      pinTick = false;
      var vh = window.innerHeight;
      pins.forEach(function (el) {
        var r = el.getBoundingClientRect(), room = r.height - vh;
        if (room <= 0) return;
        var p = cl(-r.top / room), s = cl(p / 0.5), f = cl((p - 0.32) / 0.38);
        el.style.setProperty('--s', s.toFixed(3));
        el.style.setProperty('--f', f.toFixed(3));
        el.style.setProperty('--m', Math.sin(Math.PI * s).toFixed(3));
      });
    };
    var pinReq = function () { if (!pinTick) { pinTick = true; window.requestAnimationFrame(pinUpdate); } };
    window.addEventListener('scroll', pinReq, { passive: true });
    window.addEventListener('resize', pinReq);
    pinUpdate();
  }

  // Phones: hide the bottom contact bar while the contact form or the footer is on screen, or the menu is open
  var mbar = d.querySelector('.cbar');
  if (mbar && 'IntersectionObserver' in window) {
    var inView = [];
    var bo = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var i = inView.indexOf(e.target);
        if (e.isIntersecting && i < 0) inView.push(e.target);
        if (!e.isIntersecting && i > -1) inView.splice(i, 1);
      });
      d.body.classList.toggle('cbar-off', inView.length > 0);
    });
    d.querySelectorAll('#contact, .site-footer').forEach(function (el) { bo.observe(el); });
  }

  // Stats: numbers count up once when they come into view
  var counts = d.querySelectorAll('[data-count]');
  if (counts.length && 'IntersectionObserver' in window && !reduceMotion) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        co.unobserve(e.target);
        var el = e.target, end = +el.getAttribute('data-count'), t0 = null;
        var stepN = function (t) {
          if (!t0) t0 = t;
          var k = Math.min(1, (t - t0) / 1200);
          el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3)));
          if (k < 1) window.requestAnimationFrame(stepN);
        };
        el.textContent = '0';
        window.requestAnimationFrame(stepN);
      });
    }, { threshold: 0.6 });
    counts.forEach(function (c) { co.observe(c); });
  }

  // Statement: split into words that light up as the text moves up the screen
  d.querySelectorAll('[data-words]').forEach(function (el) {
    el.innerHTML = el.textContent.trim().split(/\s+/).map(function (w) {
      return '<span class="w">' + w.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>';
    }).join(' ');
    var words = el.querySelectorAll('.w');
    if (reduceMotion) return;
    var t = false;
    var paint = function () {
      t = false;
      var r = el.getBoundingClientRect(), vh = window.innerHeight;
      var p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
      var n = Math.round(p * words.length);
      words.forEach(function (w, i) { w.classList.toggle('on', i < n); });
    };
    window.addEventListener('scroll', function () { if (!t) { t = true; window.requestAnimationFrame(paint); } }, { passive: true });
    paint();
  });

  // "In practice": the step crossing the middle of the screen picks the example shown on the sticky stage.
  var show = d.querySelector('.show');
  if (show) {
    var steps = show.querySelectorAll('.show-item');
    var stageFigs = show.querySelectorAll('.show-stage .show-fig');
    var counter = show.querySelector('.show-count b');
    var current = -1;
    var activate = function (i) {
      if (i === current) return;
      current = i;
      steps.forEach(function (el, j) {
        el.classList.toggle('is-active', j === i);
        var inline = el.querySelector('.show-fig');
        if (inline) inline.classList.toggle('is-active', j === i);
      });
      stageFigs.forEach(function (f, j) { f.classList.toggle('is-active', j === i); });
      if (counter) counter.textContent = (i < 9 ? '0' : '') + (i + 1);
    };
    activate(0);
    if ('IntersectionObserver' in window) {
      var sio = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) activate(+e.target.getAttribute('data-i'));
        });
      }, { rootMargin: '-45% 0px -45% 0px' });
      steps.forEach(function (el) { sio.observe(el); });
    }
  }

  // Contact form: opens the visitor's mail program (no server, no tracking)
  var form = d.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var f = new FormData(form);
      var to = form.getAttribute('data-to');
      var subject = '[xcode] ' + (f.get('topic') || '') + ' - ' + (f.get('name') || '');
      var body = (f.get('message') || '') + '\n\n--\n' + (f.get('name') || '') +
        (f.get('company') ? ', ' + f.get('company') : '') + '\n' + (f.get('email') || '');
      window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);
    });
  }

  var y = d.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // Concept demo cards: play the preview clip only while the card is on screen (loads nothing until then)
  var clips = d.querySelectorAll('.wk-media video[data-src]');
  if (clips.length && 'IntersectionObserver' in window && !reduceMotion) {
    var vo = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src) { v.src = v.getAttribute('data-src'); v.addEventListener('playing', function () { v.classList.add('on'); }); }
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else { v.pause(); }
      });
    }, { threshold: 0.35 });
    clips.forEach(function (v) { vo.observe(v); });
  }
})();
