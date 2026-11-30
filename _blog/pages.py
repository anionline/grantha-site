"""Home, SeaScape and Hiring pages, built from the Positioning thread's design boards (29 Nov).

Called from build.py. The boards are kept in _blog/design/ exactly as exported from the canvas
"SeaSand home page — shared context concept" (2066ed46…): board 7 Home-Merged, board 8 SeaScape.
Header, nav and footer come from build.py's shared shell, so every page on the site matches.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "tools"))
from dc_render import board, between, render, find_block  # noqa: E402
from story_data import ctx  # noqa: E402

# Light shafts, motes and bubbles over a sea band (the initCover function from the post covers), with no sand mask.
NO_SAND = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
BAND_GEO = '{"pearl": [0, 0, 0], "shell": [0.86, 1.04, 0.22], "floor": 1.0, "light": [0.8, -0.45]}'


def band_fx_call(selector, bubbles=True):
    geo = BAND_GEO if bubbles else BAND_GEO[:-1] + ', "bubbles": false}'
    return f'initCover(document.querySelector("{selector}"), {geo}, "{NO_SAND}");\n'


# ---------- people: the Apollo10 faces (Ani, 30 Nov) ----------
ROLE = {"CIO": "Executive", "DK": "Manager", "MR": "Employee"}
# Faces from the Apollo10 seed deck (Ani, 30 Nov 8:16 am: "Use the faces from the Apollo10 slides").
# Stock photos: licence to be confirmed before they go live (CLO guardrail, clo-to-cits-...-portraits-handoff-1130).
PHOTO = {"CIO": "executive", "DK": "manager", "MR": "employee"}


def photo(init, px):
    return (f'<img src="/assets/people/{PHOTO[init]}.jpg" alt="{ROLE[init]}" width="{px}" height="{px}" loading="lazy" '
            f'style="display:block;width:{px}px;height:{px}px;border-radius:50%;object-fit:cover;border:2px solid #264f86;background:#ece3d2">')


def avatar(init, uid):
    return (f'<span style="position:relative;width:112px;height:112px;margin-top:12px;display:inline-block">'
            f'{photo(init, 112)}'
            f'<span aria-hidden="true" style="position:absolute;right:-6px;bottom:2px;background:#264f86;color:#fbf8f2;font-family:\'IBM Plex Mono\',monospace;'
            f'font-size:11px;font-weight:500;letter-spacing:1px;padding:3px 7px;border:2px solid #f3ebdd">{init}</span></span>')


AVATAR_SPAN = re.compile(r'<span style="width: 112px; height: 112px; border-radius: 50%;[^"]*">(CIO|DK|MR)</span>')
AVATAR_44 = re.compile(r'<span style="width: 44px; height: 44px; border-radius: 50%;[^"]*">(CIO|DK|MR)</span>')


def avatar44(init, uid):
    return (f'<span title="{ROLE[init]}" style="width:44px;height:44px;flex:none;display:inline-block">'
            f'{photo(init, 44)}</span>')

# The reader in the close illustration: a person at a desk reading the see-through front page.
OLD_PERSON = re.compile(r'<g transform="translate\(10 336\) scale\(1\.0\)"[^>]*><circle cx="24" cy="16" r="8"/><path d="M9 41 C9 31 16 26 24 26 C32 26 39 31 39 41"/></g>')
NEW_PERSON = ('<g transform="translate(2 318)" aria-hidden="true">'
              '<defs><clipPath id="reader-c"><circle cx="32" cy="34" r="30"/></clipPath></defs>'
              '<image href="/assets/people/manager.jpg" x="2" y="4" width="60" height="60" clip-path="url(#reader-c)" preserveAspectRatio="xMidYMid slice"/>'
              '<circle cx="32" cy="34" r="30" fill="none" stroke="#264f86" stroke-width="2"/>'
              '<path d="M54 40 L66 34" stroke="#c9a46c" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="2 3"/>'
              '</g>')


def people(html, prefix):
    n = [0]

    def sub(m):
        n[0] += 1
        return avatar(m.group(1), f"{prefix}{n[0]}")
    html = AVATAR_SPAN.sub(sub, html)

    def sub44(m):
        n[0] += 1
        return avatar44(m.group(1), f"{prefix}{n[0]}")
    return AVATAR_44.sub(sub44, html)


def body_of(path, v=0):
    s, css = board(path)
    body = render(between(s, "<!-- 1 ·", "<!-- FOOTER -->"), ctx(v))
    for bad in ("{{", "sc-if", "sc-for"):
        if bad in body:
            sys.exit(f"{path}: unrendered {bad}")
    return body, css


def hero_band(body, *, hush):
    """The first section (the sea hero): add the moving water, the shafts and motes, and, on home, the sand grains."""
    m = re.search(r'<section id="top" style="([^"]*)">', body)
    canvases = '<canvas class="water" aria-hidden="true"></canvas><canvas class="fx" aria-hidden="true"></canvas>'
    if hush:
        canvases += '<canvas class="grains" id="grains" aria-hidden="true"></canvas>'
    body = body[:m.start()] + f'<section id="top" class="ss-hero" style="{m.group(1)}">\n{canvases}' + body[m.end():]
    return body


def home(design_dir):
    body, css = body_of(os.path.join(design_dir, "Home-Merged.dc.html"))
    body = hero_band(body, hush=True)
    # The question lies on the sea floor and comes clear under the pointer, as "SeaSand is coming soon" did.
    q = "Do your people and your AI know the same things about your company’s work?"  # Ani, 29 Nov 11:44 pm
    h1 = re.search(r'(<h1 style="[^"]*")>' + re.escape(q) + r'</h1>', body)
    body = body.replace(h1.group(0), f'{h1.group(1)} id="stealth" aria-label="{q}"><span class="hush" aria-hidden="true">{q}</span></h1>')
    # The answer line stays empty: Ani, 29 Nov, "remove, leave the space"; the promise lives in the close.
    body = people(body, "h")
    body, n = OLD_PERSON.subn(NEW_PERSON, body)
    if n != 1:
        sys.exit("home: reader icon not found")
    body = body.replace('href="#how"', 'href="/#how"').replace('href="#top"', 'href="/"')
    body = rocket_lands(body)
    body = promise_second(body)
    body, css = views_inline(body, css, design_dir)
    body = co_context_heads(body)
    return body, css


# Ani, 30 Nov 8:47 am: "are there a couple of places where we can convert context to Co-context in headers?"
# CLO word rule (13 Nov): an adjective before a noun, ™ on the first use on the page. Clean Room reads any public line
# that names the layer.
CO_CONTEXT_HEADS = [
    ("work from one context.</h2>", "work from one <span style=\"white-space:nowrap\">Co-context™</span> layer.</h2>"),
    (">One layer under every AI.</h2>", ">One <span style=\"white-space:nowrap\">Co-context</span> layer under every AI.</h2>"),
]


def co_context_heads(body):
    for old, new in CO_CONTEXT_HEADS:
        if body.count(old) != 1:
            sys.exit(f"home: heading not found once: {old}")
        body = body.replace(old, new)
    return body


def section(body, sid):
    """(start, end) of <section id="sid"> … </section>."""
    i = body.index(f'<section id="{sid}"')
    return i, find_block(body, "section", i)[1]


def _svg_before(body, marker):
    """The wave <svg> that sits right before a section marker or tag."""
    i = body.index(marker)
    j = body.rindex("<svg", 0, i)
    k = body.index("</svg>", j) + 6
    return body[j:k]


def _svg_after(body, marker):
    i = body.index(marker)
    j = body.index("</section>", i) + len("</section>")
    k = body.index("<svg", j)
    return body[k:body.index("</svg>", k) + 6]


# Ink and sand colours of a section → their sea-band equivalents (text, kickers, rules, hairlines, chart lines).
TO_SEA = [
    ("color: #151821", "color: #fbf8f2"), ('fill="#151821"', 'fill="#fbf8f2"'),
    ("color: #5c5a52", "color: #dbe4ef"), ('fill="#5c5a52"', 'fill="#dbe4ef"'),
    ("color: #6e5729", "color: #c9a46c"), ('fill="#6e5729"', 'fill="#c9a46c"'),
    ("background: #264f86", "background: #c9a46c"),
    ('stroke="#264f86"', 'stroke="#fbf8f2"'), ('fill="#264f86"', 'fill="#fbf8f2"'),
    ('stroke="#e4dccd"', 'stroke="#4d6d9b"'), ('stroke="#d8cfbf"', 'stroke="#5873a0"'),
    ("1px solid #d8cfbf", "1px solid #5873a0"), ("1px solid #151821", "1px solid #fbf8f2"), ("2px solid #151821", "2px solid #fbf8f2"),
    ('fill="#a8a9a3"', 'fill="#a8bcd8"'), ("color: #a8a9a3", "color: #a8bcd8"),
    ('fill="#6e7079"', 'fill="#a8bcd8"'), ('fill="#8a6d33"', 'fill="#c9a46c"'), ("color: #8a6d33", "color: #c9a46c"),
    ('fill="#bfb4a2"', 'fill="#7f97ba"'),
    ('fill="#e9eef5"', 'fill="#3d5f8f"'),  # chart call-out box
]


def sea_band(sec, wave_in, wave_out):
    """Put a sand section on a full-width sea band, with the waves in and out."""
    sec = sec.replace("border-top: 1px solid #d8cfbf; ", "")
    for a, b in TO_SEA:
        sec = sec.replace(a, b)
    return (wave_in + '\n<div class="ss-sea-band" style="background: #264f86; color: #fbf8f2; overflow: hidden">\n'
            + sec + ("\n" + wave_out if wave_out else "") + "\n</div>")


def promise_second(body):
    """Ani, 30 Nov: "Let your people and your AI work from one context" is the second section, right after the hero.
    Ani, 7:23 am: "readjust the backgrounds so it's not blue after blue or sand after sand". The bands now alternate:
    hero sea · promise sand · why now sea · how it works sand · 01 cost sea · 02 answers sand · 03 knowledge sea."""
    wave_in = _svg_before(body, '<section id="cost"')   # sand above, sea below
    wave_out = _svg_after(body, '<section id="cost"')   # sea above, sand below
    # The promise, moved up, on sand.
    cs, ce = section(body, "close")
    close = body[cs:ce]
    t0 = close.index("<svg")
    close = close[:t0] + close[close.index("</svg>", t0) + 6:]
    close = close.replace('<section id="close" style="background: #264f86; color: #fbf8f2;',
                          '<section id="promise" class="ss-promise" style="background: #f3ebdd; color: #151821;', 1)
    close = (close.replace('fill="#dbe4ef"', 'fill="#5c5a52"').replace("padding: 56px 40px 96px", "padding: 88px 40px 96px"))
    body = body[:cs] + body[ce:]
    hs, he = section(body, "top")
    body = body[:he] + "\n\n<!-- 2 · THE PROMISE (moved up and on sand, Ani 30 Nov) -->\n" + close + body[he:]
    # Why now and 03 knowledge go onto sea bands; How it works loses its hairline (sea comes before it now).
    w0 = body.index("<!-- 2 · WHY NOW")
    ws = body.index("<section", w0)
    we = find_block(body, "section", ws)[1]
    body = body[:ws] + sea_band(body[ws:we], wave_in, wave_out) + body[we:]
    ks, ke = section(body, "knowledge")
    body = body[:ks] + sea_band(body[ks:ke], wave_in, "") + body[ke:]
    hs2, he2 = section(body, "how")
    body = body[:hs2] + body[hs2:he2].replace("border-top: 1px solid #d8cfbf; ", "", 1) + body[he2:]
    return body


def views_inline(body, css, design_dir):
    """Ani, 30 Nov: the three views from the SeaScape page (tabs: Executive, Manager, Employee) replace the
    figure in 02 Better answers. The SeaScape page itself is removed."""
    sbody, scss = seascape(design_dir)
    vs, ve = section(sbody, "views")
    views = sbody[vs:ve]
    f0 = views.index("<figure")
    f1 = find_block(views, "figure", f0)[1]
    fig = views[f0:f1]
    a0, a1 = section(body, "answers")
    ans = body[a0:a1]
    g0 = ans.index("<figure")
    g1 = find_block(ans, "figure", g0)[1]
    ans = ans[:g0] + fig + ans[g1:]
    body = body[:a0] + ans + body[a1:]
    return body, css + "\n/* SeaScape views (board 8) */\n" + scss


def seascape(design_dir):
    path = os.path.join(design_dir, "SeaScape.dc.html")
    views = []
    for v in range(3):
        b, css = body_of(path, v)
        i = b.index('<div class="ss-scape"')
        _, end = find_block(b, "div", i)
        views.append((b, i, end))
    b0, i0, e0 = views[0]
    panes = "".join(
        f'<div class="ss-scape-pane" data-view="{v}" role="tabpanel"{"" if v == 0 else " hidden"}>{b[i:e]}</div>'
        for v, (b, i, e) in enumerate(views))
    body = b0[:i0] + f'<div class="ss-viewset">{panes}</div>' + b0[e0:]
    # Tabs: drop the board's handler, number them for the switcher.
    k = [0]

    def tab(m):
        k[0] += 1
        return f'<button type="button" role="tab" data-v="{k[0] - 1}" aria-selected='
    body = re.sub(r'<button type="button" role="tab" aria-selected=', tab, body)
    body = body.replace(' onClick="None"', "")
    body = hero_band(body, hush=False)
    body = people(body, "s")
    return body, css


# ---------- 01 · the rocket lands (Ani, 30 Nov: "have the rocket land ... animate it") ----------
OLD_ROCKET = re.compile(r'<svg viewBox="66 34 88 356" aria-hidden="true" style="width: 40px; height: auto; display: block">.*?</svg>', re.S)
NEW_ROCKET = """<svg class="rk" viewBox="0 0 170 430" aria-hidden="true" style="width: 120px; height: auto; display: block; overflow: hidden">
<defs><linearGradient id="rk-fade" gradientUnits="userSpaceOnUse" x1="0" y1="40" x2="0" y2="70"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>
<mask id="rk-in" maskUnits="userSpaceOnUse" x="-20" y="-20" width="210" height="470"><rect x="-20" y="-20" width="210" height="470" fill="url(#rk-fade)"/></mask>
<radialGradient id="rk-glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f6d48f" stop-opacity=".9"/><stop offset="1" stop-color="#f6d48f" stop-opacity="0"/></radialGradient></defs>
<ellipse class="rk-glow" cx="85" cy="404" rx="70" ry="16" fill="url(#rk-glow)"/>
<g mask="url(#rk-in)"><g transform="translate(85 396) scale(.5) translate(-85 -396)"><g class="rk-ship">
  <g class="rk-burn"><path d="M73 396 C75 428 79 448 85 474 C91 448 95 428 97 396 Z" fill="#c9a46c"/><path class="rk-core" d="M79 396 C81 418 83 432 85 448 C87 432 89 418 91 396 Z" fill="#fbf8f2" opacity=".8"/></g>
  <path d="M85 120 C97 134 103 154 103 176 L103 380 L67 380 L67 176 C67 154 73 134 85 120 Z" fill="#fbf8f2"/>
  <rect x="67" y="276" width="36" height="5" fill="#264f86"/>
  <rect x="67" y="330" width="36" height="3" fill="#c9a46c"/>
  <path d="M79 380 L91 380 L89 394 L81 394 Z" fill="#dbe4ef"/>
  <g class="rk-legs"><path d="M67 332 L47 380 L45 396 L51 396 L67 380 Z" fill="#dbe4ef"/><path d="M103 332 L123 380 L125 396 L119 396 L103 380 Z" fill="#dbe4ef"/></g>
</g></g></g>
<g class="rk-clouds"><g class="rk-cloud-a" fill="#dbe4ef" opacity=".92"><circle cx="40" cy="48" r="15"/><circle cx="62" cy="36" r="21"/><circle cx="92" cy="28" r="25"/><circle cx="120" cy="40" r="19"/><circle cx="140" cy="52" r="12"/><rect x="28" y="44" width="122" height="22" rx="11"/></g>
<g class="rk-cloud-b" fill="#fbf8f2"><circle cx="34" cy="62" r="10"/><circle cx="54" cy="56" r="15"/><circle cx="82" cy="52" r="18"/><circle cx="110" cy="56" r="16"/><circle cx="134" cy="63" r="10"/><circle cx="36" cy="66" r="8"/><circle cx="49" cy="68" r="7"/><circle cx="62" cy="66" r="8"/><circle cx="75" cy="68" r="7"/><circle cx="88" cy="66" r="8"/><circle cx="101" cy="68" r="7"/><circle cx="114" cy="66" r="8"/><circle cx="127" cy="68" r="7"/><rect x="34" y="58" width="102" height="8"/></g></g>
<ellipse class="rk-puff rk-puff-l" cx="52" cy="398" rx="22" ry="9" fill="#dbe4ef"/>
<ellipse class="rk-puff rk-puff-r" cx="118" cy="398" rx="22" ry="9" fill="#dbe4ef"/>
<rect x="18" y="396" width="134" height="7" fill="#c9a46c"/>
<rect x="30" y="403" width="110" height="14" fill="#3d5f8f"/>
<rect x="0" y="417" width="170" height="13" fill="#264f86"/>
</svg>"""

ROCKET_JS = """
/* 01 · the rocket comes down on its flame, puts its legs out, lands and stays; again each time it scrolls into view. */
(function () {
  var rk = document.querySelector('svg.rk');
  if (!rk) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  rk.classList.add('armed');
  if (!('IntersectionObserver' in window)) { rk.classList.add('go'); return; }
  new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting) { rk.classList.remove('go'); void rk.getBoundingClientRect(); rk.classList.add('go'); }
    });
  }, { threshold: 0.5 }).observe(rk);
})();
"""


def rocket_lands(body):
    body, n = OLD_ROCKET.subn(NEW_ROCKET, body)
    if n != 1:
        sys.exit("home: rocket not found")
    return body


SEASCAPE_JS = """
/* SeaScape views: the tabs switch the view; it turns by itself every 7 s until someone picks one. */
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.ss-tabs [role=tab]'));
  var panes = Array.prototype.slice.call(document.querySelectorAll('.ss-scape-pane'));
  if (!tabs.length) return;
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var cur = 0, timer = 0;
  function show(v) {
    cur = v;
    tabs.forEach(function (t, i) {
      var on = i === v;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.style.background = on ? '#ffffff' : '#fbf8f2';
      t.style.color = on ? '#151821' : '#5c5a52';
      t.style.borderTopColor = on ? '#264f86' : 'transparent';
    });
    panes.forEach(function (p, i) { p.hidden = i !== v; });
  }
  tabs.forEach(function (t, i) { t.addEventListener('click', function () { clearInterval(timer); timer = 0; show(i); }); });
  if (!still) timer = setInterval(function () { show((cur + 1) % tabs.length); }, 7200);
})();
"""
