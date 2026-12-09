"""Home, SeaScape and Hiring pages, built from the Positioning thread's design boards (29 Nov).

Called from build.py. The boards are kept in _blog/design/ exactly as exported from the canvas
"SeaSand home page — shared context concept" (2066ed46…): board 7 Home-Merged, board 8 SeaScape.
Header, nav and footer come from build.py's shared shell, so every page on the site matches.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "tools"))
from dc_render import board, between, render, find_block  # noqa: E402
import story  # noqa: E402
from story_data import ctx  # noqa: E402

# Light shafts, motes and bubbles over a sea band (the initCover function from the post covers), with no sand mask.
NO_SAND = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
BAND_GEO = '{"pearl": [0, 0, 0], "shell": [0.86, 1.04, 0.22], "floor": 1.0, "light": [0.8, -0.45], "bubbleScale": 0.1}'


def band_fx_call(selector, bubbles=True, shafts=True):
    geo = BAND_GEO if bubbles else BAND_GEO[:-1] + ', "bubbles": false}'
    if not shafts:
        geo = geo[:-1] + ', "shafts": false}'
    return f'initCover(document.querySelector("{selector}"), {geo}, "{NO_SAND}");\n'


# ---------- people: the Apollo10 faces (Ani, 30 Nov) ----------
ROLE = {"CIO": "Executive", "DK": "Manager", "LR": "Employee"}
# Faces from the Apollo10 seed deck (Ani, 30 Nov 8:16 am: "Use the faces from the Apollo10 slides").
# Stock photos: licence to be confirmed before they go live (CLO guardrail, clo-to-cits-...-portraits-handoff-1130).
PHOTO = {"CIO": "executive", "DK": "manager", "LR": "employee"}


def photo(init, px):
    return (f'<img src="/assets/people/{PHOTO[init]}.jpg" alt="{ROLE[init]}" width="{px}" height="{px}" loading="lazy" '
            f'style="display:block;width:{px}px;height:{px}px;border-radius:50%;object-fit:cover;border:2px solid #264f86;background:#ece3d2">')


def avatar(init, uid):
    return (f'<span style="position:relative;width:112px;height:112px;margin-top:12px;display:inline-block">'
            f'{photo(init, 112)}'
            f'<span aria-hidden="true" style="position:absolute;right:-6px;bottom:2px;background:#264f86;color:#fbf8f2;font-family:\'IBM Plex Mono\',monospace;'
            f'font-size:11px;font-weight:500;letter-spacing:1px;padding:3px 7px;border:2px solid #f3ebdd">{init}</span></span>')


AVATAR_SPAN = re.compile(r'<span style="width: 112px; height: 112px; border-radius: 50%;[^"]*">(CIO|DK|LR)</span>')
AVATAR_44 = re.compile(r'<span style="width: 44px; height: 44px; border-radius: 50%;[^"]*">(CIO|DK|LR)</span>')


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


HOME_CSS = [""]


def home(design_dir):
    """Retired 9 Dec. This generator predates the 5 Dec hand edits; running it on 8 Dec put 01-04 back on the home page.
    The home page is built by home.py from the 5 Dec page. The old body is in git history (before this commit)."""
    sys.exit("pages.home() is retired: it would overwrite the home page with a stale version. Use home.build().")


# Ani, 30 Nov 8:47 am: "are there a couple of places where we can convert context to Co-context in headers?"
# CLO word rule (13 Nov): an adjective before a noun, ™ on the first use on the page. Clean Room reads any public line
# that names the layer.
CO_CONTEXT_HEADS = [
    ("work from one context.</h2>", "work from one <span style=\"white-space:nowrap\">Co-context™</span> layer.</h2>"),
    (">One layer under every AI.</h2>", ">One <span style=\"white-space:nowrap\">Co-context</span> layer under every AI.</h2>"),
    # Ani, 30 Nov 1:32 pm: "It's missing the human getting context as well...in the hero section of the home page."
    ('<span>Better answers</span><span aria-hidden="true" style="color: #c9a46c">·</span>',
     '<span>Better answers</span><span aria-hidden="true" style="color: #c9a46c">·</span>'
     '<span>Context for your people</span><span aria-hidden="true" style="color: #c9a46c">·</span>'),
    # Ani, 30 Nov 10:31 am: "this sentence is too complicated"
    (">What your people and your AI work out becomes the base for what you build next.</h2>",
     ">Build on everything your people and your AI learn.</h2>"),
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
    close = (close.replace('fill="#dbe4ef"', 'fill="#5c5a52"').replace("padding: 56px 40px 96px", "padding: 56px 40px 96px"))
    # 8 Dec feedback (via Ani): the promise has two elements, cost first, then the one-context line.
    ctx = close.index("<h2", close.index('<section id="promise"'))
    close = (close[:ctx] + '<span style="display: block; width: 48px; height: 2px; background: #264f86"></span>'
             '<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: #6e5729">THE PROMISE · ONE CONTEXT</span>' + close[ctx:])
    o = close.index(">", close.index('<section id="promise"')) + 1
    close = close[:o] + "\n" + story.cost_promise_row() + close[o:]
    # 9 Dec (Ani): "Don't keep paying" and "Let your people" were both sand. The two promise rows are now two bands
    # (cost sand, one context sea) and pages.flow alternates every band below them; the order of the page is unchanged.
    tag_end = close.index(">", close.index('<section id="promise"')) + 1
    open_tag = close[:tag_end]
    split = close.index('<div class="ss-pad" style="max-width: 1200px; margin: 0 auto; padding: 56px 40px 96px')
    hair = '<div style="max-width: 1120px; margin: 0 auto; border-top: 1px solid #d8cfbf"></div>'
    cost_part = close[:split]
    assert hair in cost_part
    cost_part = cost_part.replace(hair, "").replace("padding: 88px 40px 48px", "padding: 88px 40px 96px", 1) + "</section>"
    ctx_part = (open_tag.replace('id="promise" class="ss-promise"', 'id="context" class="ss-promise"', 1)
                + "\n" + close[split:].replace("padding: 56px 40px 96px", "padding: 88px 40px 96px", 1))
    body = body[:cs] + body[ce:]
    hs, he = section(body, "top")
    body = (body[:he] + "\n\n<!-- 2 · THE PROMISE, cost (moved up and on sand, Ani 30 Nov) -->\n" + cost_part
            + "\n\n<!-- 3 · THE PROMISE, one context -->\n" + ctx_part + body[he:])
    # Why now and 03 knowledge go onto sea bands; How it works loses its hairline (sea comes before it now).
    # Why now keeps its sand design; pages.flow decides the ground of every band.
    # 1 Dec: 03 knowledge is now 04 and on sand; the new 03 (people) and who-it's-for take the sea (story.py).
    return body


PIECE_START = re.compile(r"\s*<(\w+)([^>]*)>")


def pieces(body, start):
    """The top-level elements of the page from `start` on: (tag, attrs, html). Comments are skipped."""
    out, pos = [], start
    while True:
        c = re.compile(r"\s*<!--.*?-->", re.S).match(body, pos)
        if c:
            pos = c.end()
            continue
        m = PIECE_START.match(body, pos)
        if not m:
            return out, pos
        st = m.start() + len(m.group(0)) - len(m.group(0).lstrip())
        e = find_block(body, m.group(1), st)[1]
        out.append((m.group(1), m.group(2), body[st:e]))
        pos = e


SEA_DIV = '<div class="ss-sea-band" style="background: #264f86; color: #fbf8f2; overflow: hidden">'


def _bare(tag, attrs, html):
    """A band's section, without the wave dividers and sea wrappers an earlier step put around it."""
    if tag == "div" and "ss-sea-band" in attrs:
        inner = html[html.index(">") + 1:html.rindex("</div>")].strip()
        while inner.rstrip().endswith("</svg>") and "ss-wave" in inner[inner.rindex("<svg"):]:
            inner = inner[:inner.rindex("<svg")].rstrip()
        return inner
    return html


def flow(body, wave_in, wave_out):
    """Sea and sand alternate, band after band, in the order of the page (Ani, 9 Dec: "don't cut corners when there's a standard").
    After the hero and the cost promise: one context sea · why now sand · how it works sea · 01 sand · 02 sea · 03 sand ·
    04 sea · who it's for sand. Each band is built for its ground (story.py); the wave dividers are the ones the design used,
    so the sand and bubbles under the pointer (shore.js) work on every shoreline."""
    start = body.index('<section id="context"')
    items, end = pieces(body, start)
    items = [(t, a, h) for t, a, h in items if t != "svg"]
    secs = [_bare(t, a, h) for t, a, h in items]
    ids = [re.search(r'id="([^"]*)"', x).group(1) if 'id="' in x[:200] else "why" for x in secs]
    if ids != ["context", "why", "how", "cost", "answers", "people", "knowledge", "who"]:
        sys.exit(f"flow: unexpected bands {ids}")
    sea = [True, False, True, False, True, False, True, False]
    conv = {
        "context": lambda x: _context_on_sea(x),
        "how": lambda x: story.how_on_sea(x.replace("border-top: 1px solid #d8cfbf; ", "", 1)),
        "knowledge": lambda x: _tosea(x),
    }
    # the design's cost section carries its own sea ground; on sand it takes ink
    secs = [x.replace('style="background: #264f86; color: #fbf8f2; overflow: hidden"', 'style="color: #151821; overflow: hidden"', 1)
            if i == "cost" else x for i, x in zip(ids, secs)]
    out = []
    for n, (sid, x, is_sea) in enumerate(zip(ids, secs, sea)):
        if is_sea and sid in conv:
            x = conv[sid](x)
        if not is_sea:
            # a sand band after a sea band has no hairline above it: the shoreline is its edge
            head = x[:x.index(">") + 1]
            x = head.replace("border-top: 1px solid #d8cfbf; ", "", 1) + x[len(head):]
        if is_sea:
            last = n == len(secs) - 1
            out.append(wave_in + "\n" + SEA_DIV + "\n" + x + ("" if last else "\n" + wave_out) + "\n</div>")
        else:
            out.append(x)
    return body[:start] + "\n\n".join(out) + body[end:]


def _tosea(t):
    t = t.replace("border-top: 1px solid #d8cfbf; ", "")
    for a, b in TO_SEA:
        t = t.replace(a, b)
    return t


def _context_on_sea(x):
    """The one-context row on a sea band: text takes the sea tokens; the figure (a light card over a dark graph) is kept as drawn."""
    f0 = x.index("<figure")
    f1 = x.index("</figure>", f0) + len("</figure>")
    fig = x[f0:f1].replace('<g font-family="Inter Tight, Inter, sans-serif" font-size="13" fill="#5c5a52">',
                           '<g font-family="Inter Tight, Inter, sans-serif" font-size="13" fill="#dbe4ef">')
    x = _tosea(x[:f0]) + fig + _tosea(x[f1:])
    x = x.replace("background: #f3ebdd; color: #fbf8f2;", "background: transparent; color: #fbf8f2;", 1)
    return x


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
    fig = views_upgrade(fig)
    ans = ans[:g0] + fig + ans[g1:]
    body = body[:a0] + ans + body[a1:]
    return body, css + "\n/* SeaScape views (board 8) */\n" + scss


# Maya R. renamed Lisa R. (Ani, 1 Dec 1:54 pm: "Actually switch Maya to Lisa").
# Ani, 30 Nov 9:57 am: "User should be able to pause and play. Employee tab should be 'Project'. It would be great if
# the whole dashboard was viewable in the same screen (instead of bleeding out). Add more AI insights in all 3 views -
# relevant to the Report/Overview/Project."  Sample data, like the rest of the figure.
INSIGHTS = [
    # Executive · Overview
    [("Lending answers from two rate sheets. Retire v1 and alignment rises to 97%; AI pricing answers come back.", "Retire v1"),
     ("Payments: agents draft 41% of answers, up three weeks running. The next team to roll AI out to.", "Plan rollout"),
     ("The 21% saving comes from reuse: 62% of answers were served again, not rebuilt. Treasury FAQs led.", "See savings")],
    # Manager · Reports
    [("Lisa carries two of three Treasury projects. Moving FX cut-off to Sam evens the week.", "Reassign"),
     ("FX cut-off: two memos in use since Tuesday. Merge them and the payments agent answers again.", "Merge memos"),
     ("Reviewers accept 9 in 10 agent-drafted new-payee checks; review time is down 30%.", "Review sample")],
    # Employee · Projects
    [("Your FAQ fix answered 34 questions in Copilot and Gemini; Payments and Compliance reuse it.", "See answers"),
     ("FX cut-off memo v2 moves the cut-off to 4 pm; v1 still says 3 pm. Confirm which is current.", "Confirm"),
     ("Cash forecasting: 3 questions had no current source this week. A short note would cover them.", "Draft note")],
]


def _insights(v):
    rows = "".join(
        f'<div style="display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 10px; align-items: baseline; '
        f'padding: 7px 0; border-top: 1px solid #ece4d6; font-size: 13px; line-height: 1.4">'
        f'<span style="font-family: \'IBM Plex Mono\', monospace; font-size: 10px; font-weight: 500; color: #264f86; '
        f'border: 1.5px solid #264f86; padding: 1px 6px">AI</span><span>{t}</span>'
        f'<span style="font-size: 12px; font-weight: 600; color: #264f86; white-space: nowrap">{a} →</span></div>'
        for t, a in INSIGHTS[v])
    return ('<div class="ss-insights" style="display: flex; flex-direction: column">'
            '<span style="font-size: 10px; font-weight: 600; letter-spacing: 1.5px; color: #5c5a52; padding-bottom: 4px">AI INSIGHTS</span>'
            f'{rows}</div>')


PLAY_BTN = ('<button type="button" class="ss-play" aria-pressed="false" aria-label="Pause the views" '
            'style="font: inherit; font-size: 13px; font-weight: 600; letter-spacing: 1.5px; color: #151821; background: #fbf8f2; '
            'border: 1px solid #fbf8f2; padding: 8px 16px; cursor: pointer; display: inline-flex; align-items: center; gap: 8px">'
            '<span class="ss-play-i" aria-hidden="true">❚❚</span><span class="ss-play-t">PAUSE</span></button>')


def views_upgrade(fig):
    # 1 · pause / play, beside the SAMPLE badge
    old = '<span style="font-size: 12px; font-weight: 600; letter-spacing: 2px; color: #151821; background: #c9a46c; padding: 3px 10px">SAMPLE</span>'
    if fig.count(old) != 1:
        sys.exit("views: SAMPLE badge not found")
    # 1 Dec 2:16 pm (Ani): "Move the Pause/Play button out of the illustration. It's not visible." It now sits above the
    # figure, on the sea band (story.people_band); the SAMPLE badge stays in the figure.
    # 2 · the employee's screen is on Projects, not Reports
    p2 = fig.index('data-view="2"')
    head, tail = fig[:p2], fig[p2:]
    on = 'background: #fbf8f2; color: #264f86">'
    off = 'color: #dbe4ef">'
    tabs_old = (f'<span style="padding: 10px 14px; font-size: 12px; font-weight: 600; letter-spacing: 1px; {off}OVERVIEW</span>'
                f'<span style="padding: 10px 14px; font-size: 12px; font-weight: 600; letter-spacing: 1px; {on}REPORTS</span>'
                f'<span style="padding: 10px 14px; font-size: 12px; font-weight: 600; letter-spacing: 1px; {off}PROJECTS</span>')
    tabs_new = (f'<span style="padding: 10px 14px; font-size: 12px; font-weight: 600; letter-spacing: 1px; {off}OVERVIEW</span>'
                f'<span style="padding: 10px 14px; font-size: 12px; font-weight: 600; letter-spacing: 1px; {off}REPORTS</span>'
                f'<span style="padding: 10px 14px; font-size: 12px; font-weight: 600; letter-spacing: 1px; {on}PROJECTS</span>')
    if tail.count(tabs_old) != 1:
        sys.exit("views: employee app tabs not found")
    tail = tail.replace(tabs_old, tabs_new, 1)
    wr = '<span style="font-size: 15px; font-weight: 600">Weekly report</span>'
    if tail.count(wr) != 1:
        sys.exit("views: employee heading not found")
    tail = tail.replace(wr, '<span style="font-size: 15px; font-weight: 600">Project · Wire limits</span>', 1)
    fig = head + tail
    fig = fig.replace('Employee: Lisa R. files her weekly report on wire limits.', 'Employee: Lisa R. updates her wire limits project. Each view adds AI insights. Pause and play control the turning.')
    # 3 · AI insights in each view, after the three AI numbers
    out, pos = [], 0
    for v in range(3):
        pv = fig.index(f'data-view="{v}"', pos)
        st = fig.index('<div class="ss-aistats"', pv)
        end = find_block(fig, "div", st)[1]
        out.append(fig[pos:end] + "\n" + _insights(v))
        pos = end
    return "".join(out) + fig[pos:]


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
/* SeaScape views: the tabs switch the view; it turns by itself every 7 s. Pause / play stops and restarts it
   (Ani, 30 Nov 9:57 am); picking a tab pauses it. On wide screens the dashboard is scaled to fit the window. */
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.ss-tabs [role=tab]'));
  var panes = Array.prototype.slice.call(document.querySelectorAll('.ss-scape-pane'));
  var btn = document.querySelector('.ss-play');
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
  function mark(playing) {
    if (!btn) return;
    btn.setAttribute('aria-pressed', playing ? 'false' : 'true');
    btn.setAttribute('aria-label', playing ? 'Pause the views' : 'Play the views');
    btn.querySelector('.ss-play-i').textContent = playing ? '❚❚' : '▶';
    btn.querySelector('.ss-play-t').textContent = playing ? 'PAUSE' : 'PLAY';
  }
  function play() { clearInterval(timer); timer = setInterval(function () { show((cur + 1) % tabs.length); }, 7200); mark(true); }
  function pause() { clearInterval(timer); timer = 0; mark(false); }
  tabs.forEach(function (t, i) { t.addEventListener('click', function () { pause(); show(i); }); });
  if (btn) btn.addEventListener('click', function () { if (timer) pause(); else { show((cur + 1) % tabs.length); play(); } });
  if (still) pause(); else play();

  /* Fit: the whole figure, title to bottom, on one screen (Ani, 30 Nov). Wide screens only; phones stack and scroll. */
  var set = document.querySelector('.ss-viewset');
  var fig = set && set.closest('figure');
  var bar = document.querySelector('.bar');
  function fit() {
    if (!fig) return;
    fig.style.zoom = '';
    if (window.innerWidth < 1100) return;
    var tallest = 0;
    panes.forEach(function (p) {
      panes.forEach(function (q) { q.hidden = q !== p; });
      tallest = Math.max(tallest, fig.offsetHeight);
    });
    panes.forEach(function (q, i) { q.hidden = i !== cur; });
    var room = window.innerHeight - (bar ? bar.offsetHeight : 0) - 20;
    var z = Math.max(0.75, Math.min(1, room / tallest));
    if (z < 1) fig.style.zoom = String(Math.floor(z * 1000) / 1000);
  }
  fit();
  window.addEventListener('resize', function () { clearTimeout(fit.t); fit.t = setTimeout(fit, 120); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
})();
"""


# ---------- hero photos on the top sea band (Ani, 9 Dec): diver on Hiring, big-wave barrel on Sea Suite ----------
# Free Unsplash photos, served from Unsplash's CDN: diver by Clint Bustrillos (1CfmH5WGwMQ), barrel by Matt Paul Catalano (MUwfuO5RXEo).
# Toned into the sea navy; a little motion (Ani: "a bit of animation"): slow push-in, the diver bobs, the barrel drifts.
SEA_PHOTO_CSS = """<style>
.sea-photo { position: absolute; inset: 0; z-index: 0; pointer-events: none; overflow: hidden; }
.sea-photo i { position: absolute; inset: -6% -4%; background-repeat: no-repeat; will-change: transform; }
.sea-photo::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, #264f86 0%, #264f86 40%, rgba(38,79,134,0) 66%), linear-gradient(rgba(38,79,134,.48), rgba(38,79,134,.48)); }
.sea-photo--diver i { background-image: url(https://images.unsplash.com/photo-1597332631449-19e77016b782?w=2400&q=80&auto=format); background-size: 64% auto; background-position: 100% 47%; animation: sp-push 26s ease-in-out infinite alternate, sp-bob 6.5s ease-in-out infinite; }
.sea-photo--barrel i { background-image: url(https://images.unsplash.com/photo-1616645728806-838c6bf184af?w=2400&q=80&auto=format); background-size: 72% auto; background-position: 100% 74%; animation: sp-push 30s ease-in-out infinite alternate, sp-drift 14s ease-in-out infinite alternate; }
@keyframes sp-push { from { scale: 1; } to { scale: 1.08; } }
@keyframes sp-bob { 0%, 100% { translate: 0 0; } 50% { translate: 0 1.2%; } }
@keyframes sp-drift { from { translate: 1.5% 0.6%; } to { translate: -1.5% -0.6%; } }
.sea-sub.has-photo > canvas { opacity: .35; }
@media (prefers-reduced-motion: reduce) { .sea-photo i { animation: none; } }
</style>"""


def sea_photo(kind):
    return SEA_PHOTO_CSS + f'<div class="sea-photo sea-photo--{kind}" aria-hidden="true"><i></i></div>'
