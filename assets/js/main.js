(function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp = function (v) { return Math.max(0, Math.min(1, v)); };

  /* Menu */
  var nav = $('#nav'), menu = $('.menu');
  function setMenu(open) {
    nav.classList.toggle('is-open', open);
    menu.setAttribute('aria-expanded', open);
    menu.textContent = open ? 'বন্ধ' : 'মেনু';
  }
  menu.addEventListener('click', function () { setMenu(!nav.classList.contains('is-open')); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menu.focus(); } });

  /* Opening: six columns, one per force, fall in and close up into the photo */
  (function () {
    var box = $('.ranks'), photo = $('.ranks-photo'), N = 6;
    if (calm) return;
    box.classList.add('is-forming');
    function form() {
      if (!photo.naturalWidth) { box.classList.remove('is-forming'); return; }
      var w = box.clientWidth, cols = [];
      for (var i = 0; i < N; i++) {
        var a = Math.round(w * i / N), b = Math.round(w * (i + 1) / N);
        var c = document.createElement('div'), im = photo.cloneNode();
        c.className = 'rank'; im.className = ''; im.alt = '';
        c.setAttribute('aria-hidden', 'true');
        c.style.cssText = 'left:' + a + 'px;width:' + (b - a) + 'px;--from:' + (w - a + 20 + i * 30) + 'px;--d:' + (.1 + i * .17) + 's';
        im.style.cssText = 'width:' + w + 'px;left:' + -a + 'px';
        c.appendChild(im); box.appendChild(c); cols.push(c);
      }
      var done = function () { box.classList.remove('is-forming'); cols.forEach(function (c) { c.remove(); }); };
      cols[N - 1].addEventListener('animationend', done);
      addEventListener('resize', done, { once: true });
    }
    if (photo.complete) form(); else { photo.onload = form; photo.onerror = form; }
  })();

  /* The lap: a track drawn to fit the screen, run by scrolling */
  var lap = $('#lap'), track = $('.track'), svg = $('.track-svg'), infield = $('.infield'), stages = $$('.stage');
  var NS = 'http://www.w3.org/2000/svg', path, trail, len = 0, runners = [], pos = 0, on = 0, wide = 0;
  function el(n, at, txt) {
    var x = document.createElementNS(NS, n);
    for (var k in at) x.setAttribute(k, at[k]);
    if (txt) x.textContent = txt;
    svg.appendChild(x); return x;
  }
  function ring(x, y, w, h, o, at) {
    var r = Math.min(w, h) / 2 + o;
    at.x = x - o; at.y = y - o; at.width = w + 2 * o; at.height = h + 2 * o; at.rx = r; at.ry = r; at.fill = 'none';
    return el('rect', at);
  }
  function build() {
    var run = !calm && innerHeight >= 520;
    lap.classList.toggle('is-run', run);
    svg.textContent = ''; runners = []; path = null;
    if (!run) { infield.removeAttribute('style'); lap.classList.remove('is-tall'); return; }
    var W = track.clientWidth, H = track.clientHeight, tall = W < 760;
    lap.classList.toggle('is-tall', tall);
    var T = tall ? 46 : Math.min(92, H * .17), lane = T / 4;
    var tw = tall ? Math.min(W, H * .74) : Math.min(W, H * 2.5), x = (W - tw) / 2 + T / 2, y = T / 2, w = tw - T, h = H - T, r = Math.min(w, h) / 2;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    ring(x, y, w, h, 0, { stroke: '#a93a2a', 'stroke-width': T });
    for (var i = -2; i <= 2; i++) ring(x, y, w, h, i * (lane - .5), { stroke: '#fff', 'stroke-width': 1.5, opacity: .75 });
    // Runners go anticlockwise, starting from the home straight
    var R = x + w, B = y + h, a = 'A' + r + ' ' + r + ' 0 0 0 ', d;
    if (tall) d = 'M' + R + ' ' + (y + h / 2) + 'V' + (y + r) + a + (R - r) + ' ' + y + 'H' + (x + r) + a + x + ' ' + (y + r) + 'V' + (B - r) + a + (x + r) + ' ' + B + 'H' + (R - r) + a + R + ' ' + (B - r) + 'V' + (y + h / 2);
    else d = 'M' + (x + w / 2) + ' ' + B + 'H' + (R - r) + a + R + ' ' + (B - r) + 'V' + (y + r) + a + (R - r) + ' ' + y + 'H' + (x + r) + a + x + ' ' + (y + r) + 'V' + (B - r) + a + (x + r) + ' ' + B + 'H' + (x + w / 2);
    path = el('path', { d: d, fill: 'none', stroke: 'none' });
    len = path.getTotalLength(); wide = lane;
    trail = el('path', { d: d, fill: 'none', stroke: '#fff', 'stroke-width': 5, 'stroke-dasharray': len, 'stroke-dashoffset': len });
    var s = at(0, 0);
    el('path', { d: 'M' + (s.x - s.nx * T / 2) + ' ' + (s.y - s.ny * T / 2) + 'L' + (s.x + s.nx * T / 2) + ' ' + (s.y + s.ny * T / 2), stroke: '#fff', 'stroke-width': 7 });
    '১২৩৪৫'.split('').forEach(function (n, i) {
      var q = at(i / 5 + .035, 0);
      el('circle', { cx: q.x, cy: q.y, r: tall ? 17 : 23, fill: '#a93a2a' });
      el('text', { x: q.x, y: q.y + 2 }, n);
    });
    runners = [[-1.1, .028, '#d9c48f'], [1.1, .017, '#d9c48f'], [0, 0, '#fff']].map(function (c) {
      return { o: c[0], lag: c[1], n: el('circle', { r: tall ? 7 : 10, fill: c[2], stroke: '#0c3a2d', 'stroke-width': 3 }) };
    });
    var k = T / 2 + 5;
    infield.style.cssText = 'left:' + (x + k - 0) + 'px;top:' + (y + k) + 'px;width:' + (w - 2 * k) + 'px;height:' + (h - 2 * k) + 'px;border-radius:' + r + 'px';
    draw();
  }
  // Stage photos are clipped until their turn, so fetch them as the track comes near
  new IntersectionObserver(function (es, o) {
    if (!es[0].isIntersecting) return;
    $$('.stage img').forEach(function (im) { im.loading = 'eager'; });
    o.disconnect();
  }, { rootMargin: '1500px 0px' }).observe(lap);
  function at(p, off) {
    var l = clamp(p) * len, q = path.getPointAtLength(l), z = path.getPointAtLength(Math.min(len, l + 1)), y = path.getPointAtLength(Math.max(0, l - 1));
    var dx = z.x - y.x, dy = z.y - y.y, m = Math.hypot(dx, dy) || 1, nx = -dy / m, ny = dx / m;
    return { x: q.x + nx * off, y: q.y + ny * off, nx: nx, ny: ny };
  }
  function draw() {
    if (!path) return;
    trail.setAttribute('stroke-dashoffset', len * (1 - pos));
    runners.forEach(function (r) {
      var q = at(Math.max(0, pos - r.lag * Math.min(1, pos * 12)), r.o * wide);
      r.n.setAttribute('cx', q.x); r.n.setAttribute('cy', q.y);
    });
    var i = Math.min(4, Math.floor(pos * 5 + .001));
    if (i !== on) {
      stages.forEach(function (s, j) { s.classList.toggle('was-on', j === on); s.classList.toggle('is-on', j === i); });
      on = i;
    }
  }

  /* Walking down the line: the wide group photo passes sideways as you scroll */
  var line = $('.line'), lineImg = line.firstElementChild;
  if (!calm) line.classList.add('is-walk');

  var ticking = false, then = 0;
  function frame(now) {
    var dt = Math.min(200, now - then || 16); then = now;
    ticking = false;
    if (calm) return;
    var b = line.getBoundingClientRect();
    if (b.bottom > 0 && b.top < innerHeight) lineImg.style.transform = 'translate3d(' + -(lineImg.offsetWidth - line.clientWidth) * clamp((innerHeight - b.top) / (innerHeight + b.height)) + 'px,0,0)';
    if (!path) return;
    var l = lap.getBoundingClientRect(), head = $('.head').offsetHeight;
    var goal = clamp((head - l.top) / (l.height - innerHeight + head) * 1.04);
    if (Math.abs(goal - pos) < .0004) { if (pos !== goal) { pos = goal; draw(); } return; }
    pos += (goal - pos) * (1 - Math.exp(-dt / 110)); draw(); ask();
  }
  function ask() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  addEventListener('scroll', ask, { passive: true });
  build(); ask();
  var lw = innerWidth, lh = innerHeight;
  addEventListener('resize', function () {
    // Phones resize when the address bar hides; only redraw for real changes
    if (innerWidth === lw && Math.abs(innerHeight - lh) < 120) return;
    lw = innerWidth; lh = innerHeight; build(); ask();
  });

  /* Photos */
  var viewer = $('.viewer');
  $$('.ph button').forEach(function (b) {
    b.addEventListener('click', function () {
      var im = viewer.querySelector('img'), alt = b.firstElementChild.alt;
      im.src = b.dataset.full; im.alt = alt; viewer.querySelector('p').textContent = alt; viewer.showModal();
    });
  });
  viewer.addEventListener('click', function (e) { if (e.target.tagName !== 'IMG') viewer.close(); });

  /* The application letter */
  var f = $('#letter'), err = $('#err');
  $$('[data-force]').forEach(function (a) { a.addEventListener('click', function () { f.elements.force.value = a.dataset.force; }); });
  f.elements.name.addEventListener('input', function () { $('#sign').textContent = this.value || '\u00a0'; });
  f.addEventListener('input', function (e) { e.target.removeAttribute('aria-invalid'); err.textContent = ''; });
  function digits(s) { return s.replace(/[০-৯]/g, function (c) { return c.charCodeAt(0) - 0x9E6; }).replace(/[\s-]/g, ''); }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = f.elements, bad = [];
    if (!v.name.value.trim()) bad.push([v.name, 'আপনার নাম লিখুন।']);
    if (!v.district.value.trim()) bad.push([v.district, 'আপনার জেলার নাম লিখুন।']);
    if (!/^(\+?88)?01[3-9]\d{8}$/.test(digits(v.phone.value))) bad.push([v.phone, '১১ সংখ্যার মোবাইল নম্বর লিখুন, যেমন ০১৭ দিয়ে শুরু।']);
    bad.forEach(function (b) { b[0].setAttribute('aria-invalid', 'true'); });
    err.textContent = bad.map(function (b) { return b[1]; }).join(' ');
    if (bad.length) { bad[0][0].focus(); return; }
    var msg = 'বরাবর\nপরিচালক, অরিয়ান ডিফেন্স একাডেমি\n\nবিষয়: ভর্তির জন্য আবেদন।\n\nজনাব,\nআমি ' + v.name.value.trim() + ', ' + v.district.value.trim() + ' জেলার বাসিন্দা। আমি ' + v.force.value + ' নিয়োগের প্রস্তুতির জন্য ' + v.mode.value + ' প্রোগ্রামে ভর্তি হতে চাই। আমার ফোন নম্বর ' + v.phone.value.trim() + '।\n\nভর্তির নিয়ম ও ফি জানিয়ে বাধিত করবেন।\n\nবিনীত\n' + v.name.value.trim();
    window.open('https://wa.me/8801619687824?text=' + encodeURIComponent(msg), '_blank', 'noopener');
  });
})();
