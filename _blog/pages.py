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


# ---------- people, drawn (Ani, 29 Nov: "make the human icon a lot better") ----------
PEOPLE = {
    # initials: (skin, hair, hair style, top colour)
    "CIO": ("#e8c4a0", "#3b2a22", "short", "#264f86"),
    "DK": ("#c99872", "#1f1a17", "crop", "#3d5f8f"),
    "MR": ("#a8754f", "#2b1d17", "long", "#8a6d33"),
}


def bust(skin, hair, style, top, uid):
    """A head-and-shoulders portrait in the brand palette, drawn in a 100×100 box."""
    hair_back = {
        "long": f'<path d="M27 46 C24 24 36 14 50 14 C64 14 76 24 73 46 C74 62 72 76 66 84 L34 84 C28 76 26 62 27 46 Z" fill="{hair}"/>',
    }.get(style, "")
    hair_front = {
        "short": f'<path d="M33 41 C32 25 41 18 51 18 C61 18 69 25 68 40 C64 33 57 30 50 30 C43 30 37 34 33 41 Z" fill="{hair}"/>'
                 f'<path d="M33 41 C33 37 34 34 36 32 L37 44 Z" fill="{hair}"/>',
        "crop": f'<path d="M34 38 C34 25 42 19 51 19 C60 19 67 25 67 37 C62 31 56 29 50 29 C44 29 38 32 34 38 Z" fill="{hair}"/>',
        "long": f'<path d="M32 44 C31 26 40 18 51 18 C62 18 70 27 69 44 C63 36 58 30 49 29 C44 33 38 39 32 44 Z" fill="{hair}"/>',
    }[style]
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true" style="display:block;width:100%;height:100%">'
            f'<defs><clipPath id="bust-{uid}"><circle cx="50" cy="50" r="49"/></clipPath>'
            f'<linearGradient id="bg-{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f1e6"/><stop offset="1" stop-color="#e9dcc3"/></linearGradient></defs>'
            f'<g clip-path="url(#bust-{uid})">'
            f'<rect width="100" height="100" fill="url(#bg-{uid})"/>'
            f'{hair_back}'
            f'<path d="M16 100 C16 80 30 70 50 70 C70 70 84 80 84 100 Z" fill="{top}"/>'
            f'<path d="M42 70 L50 82 L58 70 Z" fill="#fbf8f2"/>'
            f'<rect x="44" y="56" width="12" height="15" rx="5" fill="{skin}"/>'
            f'<path d="M44 66 C47 69 53 69 56 66 L56 71 L44 71 Z" fill="#000" fill-opacity=".08"/>'
            f'<ellipse cx="50" cy="43" rx="16" ry="18.5" fill="{skin}"/>'
            f'<ellipse cx="34.5" cy="45" rx="2.6" ry="4" fill="{skin}"/><ellipse cx="65.5" cy="45" rx="2.6" ry="4" fill="{skin}"/>'
            f'{hair_front}'
            f'<circle cx="44" cy="45" r="1.6" fill="#1f1a17"/><circle cx="56" cy="45" r="1.6" fill="#1f1a17"/>'
            f'<path d="M45 53.5 C48 55.5 52 55.5 55 53.5" fill="none" stroke="#7a4a35" stroke-width="1.4" stroke-linecap="round"/>'
            f'</g><circle cx="50" cy="50" r="49" fill="none" stroke="#264f86" stroke-width="2"/></svg>')


def avatar(init, uid):
    skin, hair, style, top = PEOPLE.get(init, PEOPLE["CIO"])
    return (f'<span style="position:relative;width:112px;height:112px;margin-top:12px;display:inline-block">'
            f'{bust(skin, hair, style, top, uid)}'
            f'<span style="position:absolute;right:-6px;bottom:2px;background:#264f86;color:#fbf8f2;font-family:\'IBM Plex Mono\',monospace;'
            f'font-size:11px;font-weight:500;letter-spacing:1px;padding:3px 7px;border:2px solid #f3ebdd">{init}</span></span>')


AVATAR_SPAN = re.compile(r'<span style="width: 112px; height: 112px; border-radius: 50%;[^"]*">(CIO|DK|MR)</span>')
AVATAR_44 = re.compile(r'<span style="width: 44px; height: 44px; border-radius: 50%;[^"]*">(CIO|DK|MR)</span>')


def avatar44(init, uid):
    skin, hair, style, top = PEOPLE.get(init, PEOPLE["CIO"])
    return (f'<span title="{init}" style="width:44px;height:44px;flex:none;display:inline-block">'
            f'{bust(skin, hair, style, top, uid)}</span>')

# The reader in the close illustration: a person at a desk reading the see-through front page.
OLD_PERSON = re.compile(r'<g transform="translate\(10 336\) scale\(1\.0\)"[^>]*><circle cx="24" cy="16" r="8"/><path d="M9 41 C9 31 16 26 24 26 C32 26 39 31 39 41"/></g>')
NEW_PERSON = ('<g transform="translate(2 318)" aria-hidden="true">'
              '<defs><clipPath id="reader-c"><circle cx="32" cy="34" r="30"/></clipPath></defs>'
              '<circle cx="32" cy="34" r="31" fill="#3d5f8f" stroke="#fbf8f2" stroke-width="2"/>'
              '<g clip-path="url(#reader-c)">'
              '<path d="M8 70 C8 54 18 46 32 46 C46 46 56 54 56 70 Z" fill="#fbf8f2"/>'
              '<path d="M26 46 L32 55 L38 46 Z" fill="#c9a46c"/>'
              '<rect x="28" y="38" width="8" height="9" rx="3" fill="#e8c4a0"/>'
              '</g>'
              '<ellipse cx="32" cy="28" rx="10" ry="11.5" fill="#e8c4a0"/>'
              '<path d="M22 27 C21 17 26 13 32.5 13 C39 13 43.5 17.5 42.5 26 C39.5 21.5 35 20 31 20 C27 20 24 22.5 22 27 Z" fill="#3b2a22"/>'
              '<circle cx="28.5" cy="29" r="1.2" fill="#1f1a17"/><circle cx="35.5" cy="29" r="1.2" fill="#1f1a17"/>'
              '<path d="M29 34 C31 35.2 33 35.2 35 34" fill="none" stroke="#7a4a35" stroke-width="1.1" stroke-linecap="round"/>'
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
    return body, css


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
<defs><radialGradient id="rk-glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f6d48f" stop-opacity=".9"/><stop offset="1" stop-color="#f6d48f" stop-opacity="0"/></radialGradient></defs>
<ellipse class="rk-glow" cx="85" cy="404" rx="70" ry="16" fill="url(#rk-glow)"/>
<g class="rk-ship">
  <g class="rk-burn"><path d="M73 396 C75 428 79 448 85 474 C91 448 95 428 97 396 Z" fill="#c9a46c"/><path class="rk-core" d="M79 396 C81 418 83 432 85 448 C87 432 89 418 91 396 Z" fill="#fbf8f2" opacity=".8"/></g>
  <path d="M85 120 C97 134 103 154 103 176 L103 380 L67 380 L67 176 C67 154 73 134 85 120 Z" fill="#fbf8f2"/>
  <rect x="67" y="276" width="36" height="5" fill="#264f86"/>
  <rect x="67" y="330" width="36" height="3" fill="#c9a46c"/>
  <path d="M79 380 L91 380 L89 394 L81 394 Z" fill="#dbe4ef"/>
  <g class="rk-legs"><path d="M67 332 L47 380 L45 396 L51 396 L67 380 Z" fill="#dbe4ef"/><path d="M103 332 L123 380 L125 396 L119 396 L103 380 Z" fill="#dbe4ef"/></g>
</g>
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
