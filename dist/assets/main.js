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

  // Photo cards: tilt towards the pointer, with a soft light where it points (mouse and pen only)
  var finePointer = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (finePointer && !reduceMotion) {
    d.querySelectorAll('.photo-card').forEach(function (card) {
      card.addEventListener('pointerenter', function () { card.classList.add('tilting'); });
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.style.setProperty('--ry', ((x - 0.5) * 8).toFixed(2) + 'deg');
        card.style.setProperty('--rx', ((0.5 - y) * 8).toFixed(2) + 'deg');
        card.style.setProperty('--mx', (x * 100).toFixed(1) + '%');
        card.style.setProperty('--my', (y * 100).toFixed(1) + '%');
      });
      card.addEventListener('pointerleave', function () {
        card.style.setProperty('--rx', '0deg');
        card.style.setProperty('--ry', '0deg');
      });
    });
  }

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
})();
