/* Hero headline on the sea floor: sand settles over it and the pointer blows it off (from the "SeaSand is coming soon" home, 12 Nov). Verbatim. */
(function () {
  var h = document.querySelector('#stealth .hush');
  if (!h) return;
  var t = h.textContent; h.textContent = '';
  /* Letters sit inside a no-wrap span per word, so narrow screens break between words, never inside one. */
  var w = null;
  for (var i = 0; i < t.length; i++) {
    var s = document.createElement('span'); s.className = 'ch settled blown'; s.textContent = t[i];
    s.style.setProperty('--i', i);
    if (t[i] === ' ') { w = null; s.style.display = 'inline'; s.style.whiteSpace = 'normal'; h.appendChild(s); continue; }
    if (!w) { w = document.createElement('span'); w.style.whiteSpace = 'nowrap'; w.style.display = 'inline-block'; h.appendChild(w); }
    w.appendChild(s);
  }
  h.classList.add('split');
  /* Seen clearly underwater at first, then the sand drifts over the letters one by one. */
  var cs = h.querySelectorAll('.ch');
  setTimeout(function () {
    for (var j = 0; j < cs.length; j++) (function (c, k) { setTimeout(function () { c.classList.remove('blown'); }, k * 80); })(cs[j], j);
  }, 1400);
})();
(function () {
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var h1 = document.getElementById('stealth'), cv = document.getElementById('grains');
  if (still || !h1 || !cv || !cv.getContext) return;
  var chars = Array.prototype.slice.call(h1.querySelectorAll('.ch'));
  chars.forEach(function (c) { c.addEventListener('animationend', function () { c.classList.add('settled'); }); });
  var ctx = cv.getContext('2d'), dpr = Math.min(window.devicePixelRatio || 1, 2);
  var grains = [], raf = 0, timers = new Map();
  var colors = ['#ffffff', '#fbf8f2', '#eef2f8', '#ffffff'];
  function size() { var r = cv.getBoundingClientRect(); cv.width = Math.round(r.width * dpr); cv.height = Math.round(r.height * dpr); }
  size(); window.addEventListener('resize', size);
  function blow(c, px, py) {
    var box = cv.getBoundingClientRect(), r = c.getBoundingClientRect();
    if (!c.textContent.trim() || r.width < 2) return;
    c.classList.add('blown');
    clearTimeout(timers.get(c));
    timers.set(c, setTimeout(function () { c.classList.remove('blown'); }, 3200));
    var n = Math.round(r.width * r.height / 70);
    for (var k = 0; k < n; k++) {
      var x = r.left + r.width * (0.15 + Math.random() * 0.7) - box.left;
      var y = r.top + r.height * (0.25 + Math.random() * 0.6) - box.top;
      var away = x + box.left >= px ? 1 : -0.35;          /* the wind mostly carries grains to the right */
      grains.push({ x: x, y: y, vx: (0.35 + Math.random() * 0.9) * (away > 0 ? 1 : 0.5) + (away < 0 ? 0.25 : 0),
        vy: -0.15 - Math.random() * 0.45, life: 0, max: 140 + Math.random() * 140,
        ph: Math.random() * 6.28, f: 0.02 + Math.random() * 0.03,
        s: 0.8 + Math.random() * 1.6, c: colors[(Math.random() * colors.length) | 0] });
    }
    if (!raf) raf = requestAnimationFrame(tick);
  }
  function tick() {
    ctx.clearRect(0, 0, cv.width, cv.height);
    for (var i = grains.length - 1; i >= 0; i--) {
      var g = grains[i];
      g.life++; g.vx *= 0.995; g.vy = g.vy * 0.995 - 0.002;            /* water drag, a slow rise */
      g.x += g.vx + Math.sin(g.life * g.f + g.ph) * 0.35;              /* sway in the current */
      g.y += g.vy + Math.cos(g.life * g.f * 0.8 + g.ph) * 0.2;
      var p = g.life / g.max, a = p < 0.1 ? p / 0.1 : 1 - (p - 0.1) / 0.9;
      a *= 0.85;
      if (a <= 0) { grains.splice(i, 1); continue; }
      ctx.globalAlpha = a; ctx.fillStyle = g.c;
      ctx.fillRect(g.x * dpr, g.y * dpr, g.s * dpr, g.s * dpr);
    }
    ctx.globalAlpha = 1;
    raf = grains.length ? requestAnimationFrame(tick) : 0;
  }
  function near(px, py) {
    chars.forEach(function (c) {
      if (c.classList.contains('blown') || !c.classList.contains('settled')) return;
      var r = c.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      if (Math.abs(cx - px) < 46 && Math.abs(cy - py) < r.height * 0.75) blow(c, px, py);
    });
  }
  h1.addEventListener('pointermove', function (e) { near(e.clientX, e.clientY); });
  h1.addEventListener('pointerdown', function (e) { near(e.clientX, e.clientY); });
})();

