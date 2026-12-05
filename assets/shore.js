/* Sand stirs where the cursor meets a sea-sand shoreline, on move or while the page scrolls under a still cursor.
   The same motion as the hero's sand: each patch of shore near the cursor lifts a puff of grains that rise slowly
   and float off with the current, then rests for a few seconds (Ani, 5 Dec 1:22 am: "copy the animation from the hero") */
(function () {
  var mq = window.matchMedia;
  if (!mq || mq('(prefers-reduced-motion: reduce)').matches || !mq('(pointer: fine)').matches) return;
  /* shorelines: the home page's wave dividers, and the straight bottom edge of the sea header on every other page */
  var shores = Array.prototype.slice.call(document.querySelectorAll('svg[preserveAspectRatio="none"]')).filter(function (s) { return s.querySelector('.ss-wave'); });
  var edges = Array.prototype.slice.call(document.querySelectorAll('.sea'));
  shores = shores.concat(edges);
  if (!shores.length) return;
  /* where sand lies above the water, the water gives up a few tiny bubbles instead of sand (Ani, 5 Dec 1:29 am) */
  var sandAbove = shores.map(function (s) { return s.tagName.toLowerCase() === 'svg' && /linear-gradient\(\s*#f3ebdd/i.test(s.getAttribute('style') || ''); });
  /* the band around each shoreline where the cursor stirs it */
  function band(i, r) {
    if (shores[i].tagName.toLowerCase() === 'svg') return [r.top + r.height * 0.1, r.bottom - r.height * 0.1];
    return shores[i].querySelector(".shore-wave") ? [r.bottom - 58, r.bottom - 4] : [r.bottom - 26, r.bottom + 14];  /* curved shore at the band foot (Ani, 5 Dec) */
  }
  var cv = document.createElement('canvas');
  cv.setAttribute('aria-hidden', 'true');
  cv.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:30';
  document.body.appendChild(cv);
  var ctx = cv.getContext('2d'), dpr = Math.min(window.devicePixelRatio || 1, 2);
  var colors = ['#c9a46c', '#e3d4b8', '#d8c49a', '#f3ebdd'];
  var grains = [], raf = 0, px = -1, py = -1, rest = new Map(), CELL = 32;
  function size() { cv.width = Math.round(innerWidth * dpr); cv.height = Math.round(innerHeight * dpr); }
  size(); addEventListener('resize', size);
  function blow(cx, cy) {                      /* one patch of shore, like one letter in the hero */
    var w = CELL, h = 40, n = Math.round(w * h / 160 * (0.4 + Math.random() * 0.6)), sy = scrollY;  /* fewer grains, and a different amount each time */
    for (var k = 0; k < n; k++) {
      var x = cx - w / 2 + w * (0.15 + Math.random() * 0.7);
      var y = cy - h / 2 + h * (0.25 + Math.random() * 0.6);
      var away = x >= px ? 1 : -0.35;          /* the current mostly carries grains to the right */
      grains.push({ x: x, y: y + sy, vx: (0.35 + Math.random() * 0.9) * (away > 0 ? 1 : 0.5) + (away < 0 ? 0.25 : 0),
        vy: -0.15 - Math.random() * 0.45, life: 0, max: 140 + Math.random() * 140,
        ph: Math.random() * 6.28, f: 0.02 + Math.random() * 0.03,
        s: 0.8 + Math.random() * 1.6, c: colors[(Math.random() * colors.length) | 0] });
    }
    if (!raf) raf = requestAnimationFrame(tick);
  }
  function bubble(cx, cy) {                    /* one or two very small bubbles rising through the water */
    var n = Math.random() < 0.7 ? 2 : 4, sy = scrollY;  /* bubbles doubled (Ani, 5 Dec) */
    for (var k = 0; k < n; k++) {
      grains.push({ b: 1, x: cx + (Math.random() - 0.5) * 16, y: cy + Math.random() * 30 + sy, vx: 0,
        vy: -0.18 - Math.random() * 0.17, life: 0, max: 60 + Math.random() * 50,
        ph: Math.random() * 6.28, f: 0.05 + Math.random() * 0.05, s: 0.7 + Math.random() * 0.9 });
    }
    if (!raf) raf = requestAnimationFrame(tick);
  }
  function tick() {
    ctx.clearRect(0, 0, cv.width, cv.height);
    var sy = scrollY;
    for (var i = grains.length - 1; i >= 0; i--) {
      var g = grains[i];
      if (g.b) {                                                     /* a bubble: rises, wobbles a hair, fades */
        g.life++; g.x += Math.sin(g.life * g.f + g.ph) * 0.12; g.y += g.vy;
        var q = g.life / g.max, ab = (q < 0.2 ? q / 0.2 : 1 - (q - 0.2) / 0.8) * 0.45;
        if (ab <= 0) { grains.splice(i, 1); continue; }
        ctx.globalAlpha = ab; ctx.strokeStyle = '#eef2f8'; ctx.lineWidth = 0.7 * dpr;
        ctx.beginPath(); ctx.arc(g.x * dpr, (g.y - sy) * dpr, g.s * dpr, 0, 6.2832); ctx.stroke();
        continue;
      }
      g.life++; g.vx *= 0.995; g.vy = g.vy * 0.995 - 0.002;            /* water drag, a slow rise */
      g.x += g.vx + Math.sin(g.life * g.f + g.ph) * 0.35;              /* sway in the current */
      g.y += g.vy + Math.cos(g.life * g.f * 0.8 + g.ph) * 0.2;
      var p = g.life / g.max, a = p < 0.1 ? p / 0.1 : 1 - (p - 0.1) / 0.9;
      a *= 0.85;
      if (a <= 0) { grains.splice(i, 1); continue; }
      ctx.globalAlpha = a; ctx.fillStyle = g.c;
      ctx.fillRect(g.x * dpr, (g.y - sy) * dpr, g.s * dpr, g.s * dpr);
    }
    ctx.globalAlpha = 1;
    raf = grains.length ? requestAnimationFrame(tick) : 0;
  }
  function near() {
    if (px < 0) return;
    var now = performance.now();
    for (var i = 0; i < shores.length; i++) {
      var r = shores[i].getBoundingClientRect();
      var bd = band(i, r);
      if (px < r.left || px > r.right || py < bd[0] || py > bd[1]) continue;
      var top = r.top + scrollY, c0 = Math.floor((px - 46) / CELL), c1 = Math.floor((px + 46) / CELL);
      for (var c = c0; c <= c1; c++) {
        var key = i + ':' + c;
        if (now < (rest.get(key) || 0)) continue;
        rest.set(key, now + 2000 + Math.random() * 3500);   /* rests for a random while */
        if (sandAbove[i]) { if (Math.random() < 0.72) bubble(c * CELL + CELL / 2, r.bottom + 4); continue; }  /* far fewer bubbles */
        if (Math.random() < 0.55) continue;                  /* and only some patches stir, at random */
        blow(c * CELL + CELL * (0.2 + Math.random() * 0.6), py + (Math.random() - 0.5) * 14);
      }
    }
  }
  addEventListener('pointermove', function (e) { px = e.clientX; py = e.clientY; near(); }, { passive: true });
  document.addEventListener('pointerleave', function () { px = py = -1; });
  addEventListener('scroll', near, { passive: true });
})();
