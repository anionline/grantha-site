"""The home page, 9 Dec 2026.

index.html is the 5 Dec page (Ani's live version, kept in _blog/home-1205.html: the page was edited by hand after the
generator in pages.py/story.py stopped matching it, and the 8 Dec rebuild from that generator brought 01-04 back by mistake).
This module starts from that page and applies the changes made since:
  8 Dec  the promise opens with a cost row (header, line, 6x-60x paragraph, illustration)
  9 Dec  no "See how it works" link in the hero (there is none on this page); sea and sand alternate band after band
Order of the page: hero sea · cost sand · one context sea · why now sand · the problem sea · how it works sand ·
who it's for sea · try it sand · footer.
The wave dividers are the page's own (linear-gradient background tells shore.js which side is sand, so sand and bubbles
respond at every shoreline).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "tools"))
from dc_render import find_block  # noqa: E402
import story  # noqa: E402

SEA_DIV = '<div class="ss-sea-band" style="background: #264f86; color: #fbf8f2; overflow: hidden">'
START = re.compile(r"\s*<(\w+)([^>]*)>")


def _pieces(body, start):
    out, pos = [], start
    while True:
        c = re.compile(r"\s*<!--.*?-->", re.S).match(body, pos)
        if c:
            pos = c.end()
            continue
        m = START.match(body, pos)
        if not m:
            return out, pos
        st = m.start() + len(m.group(0)) - len(m.group(0).lstrip())
        e = find_block(body, m.group(1), st)[1]
        out.append((m.group(1), m.group(2), body[st:e]))
        pos = e


def _waves(html):
    """The page's own dividers: sand above and sea below (IN), sea above and sand below (OUT)."""
    ws = re.findall(r'<svg viewBox="0 0 1440 80"[^>]*>.*?</svg>', html, re.S)
    w_in = next(w for w in ws if "linear-gradient(#f3ebdd calc(100% - 3px), #264f86" in w)
    w_out = next(w for w in ws if "linear-gradient(#264f86 calc(100% - 3px), #f3ebdd" in w)
    return w_in, w_out


def _bare(tag, attrs, html):
    """A band's section without the sea wrapper or the wave dividers around it."""
    if tag == "div" and "ss-sea-band" in attrs:
        inner = html[html.index(">") + 1:html.rindex("</div>")].strip()
        while inner.endswith("</svg>") and "ss-wave" in inner[inner.rindex("<svg"):]:
            inner = inner[:inner.rindex("<svg")].rstrip()
        return inner
    return html


def _sub(t, pairs):
    for a, b in pairs:
        t = t.replace(a, b)
    return t


def _once(t, old, new, what):
    if t.count(old) != 1:
        sys.exit(f"home: {what}: expected one match, found {t.count(old)}")
    return t.replace(old, new)


# ---------- bands, each built for its ground ----------

def cost_band():
    """8 Dec: the promise opens with cost. Sand."""
    row = story.cost_promise_row().replace(
        f'<div style="max-width: 1120px; margin: 0 auto; border-top: 1px solid {story.SAND_LINE}"></div>\n', "")
    row = row.replace("padding: 88px 40px 48px", "padding: 88px 40px 96px", 1)
    return ('<section id="promise" class="ss-promise" style="background: #f3ebdd; color: #151821; overflow: hidden">\n'
            + row + "</section>")


def context_on_sea(sec):
    """The one-context promise on sea: text takes the sea tokens; the illustration (a light card over a dark graph) stays as drawn."""
    f0 = sec.index("<figure")
    f1 = sec.index("</figure>", f0) + len("</figure>")
    fig = sec[f0:f1]
    fig = fig.replace('fill="#8a6d33"', 'fill="#c9a46c"')   # the captions around the picture (they sat on sand)
    head = _sub(sec[:f0], [
        ("background: #f3ebdd; color: #151821;", "background: transparent; color: #fbf8f2;"),
        ("background: #264f86", "background: #c9a46c"), ("color: #6e5729", "color: #c9a46c"),
        ("color: #5c5a52", "color: #dbe4ef")])
    tail = _sub(sec[f1:], [("color: #5c5a52", "color: #dbe4ef")])
    head = head.replace('id="promise" class="ss-promise"', 'id="context" class="ss-promise"', 1)
    head = head.replace("padding: 88px 40px 96px", "padding: 88px 40px 96px", 1)
    return head + fig + tail


# The sand → sea pairs the generator used for Why now (pages.TO_SEA), and what undoes them.
TO_SEA = [
    ("color: #151821", "color: #fbf8f2"), ('fill="#151821"', 'fill="#fbf8f2"'),
    ("color: #5c5a52", "color: #dbe4ef"), ('fill="#5c5a52"', 'fill="#dbe4ef"'),
    ("color: #6e5729", "color: #c9a46c"), ('fill="#6e5729"', 'fill="#c9a46c"'),
    ("background: #264f86", "background: #c9a46c"),
    ("1px solid #d8cfbf", "1px solid #5873a0"), ("1px solid #151821", "1px solid #fbf8f2"), ("2px solid #151821", "2px solid #fbf8f2"),
    ("color: #8a6d33", "color: #c9a46c"), ('fill="#8a6d33"', 'fill="#c9a46c"'),
]


def to_sea_chrome(t):
    return _sub(t, TO_SEA)


def who_on_sea(sec):
    sec = to_sea_chrome(sec)
    return sec.replace("border-top: 1px solid #5873a0", "border-top: 1px solid #4a6c9c")


def problem_on_sea(sec):
    """The problem band on sea: header takes sea tokens; the four root-cause cards are light cards, as drawn."""
    g0 = sec.index('<div class="ssx-grid ssx-pgrid">')
    head = to_sea_chrome(sec[:g0])
    return head + sec[g0:]


# ---------- sea → sand ----------

def why_on_sand(sec):
    """Why now on sand: three light chart cards (the charts were drawn for sand and put on sea by the generator)."""
    sec = _sub(sec, [
        ("background: #1f4170; border: 1px solid #3d5f8f", "background: #fbf8f2; border: 1px solid #d8cfbf"),
        ("background: #264f86; color: #fbf8f2; overflow: hidden", "background: transparent; color: #151821; overflow: hidden"),
        ("color: #fbf8f2", "color: #151821"), ("color: #dbe4ef", "color: #5c5a52"), ("color: #c9a46c", "color: #6e5729"),
        ("background: #c9a46c", "background: #264f86"), ("color: #a8bcd8", "color: #5c5a52"),
        ('stroke="#fbf8f2"', 'stroke="#264f86"'), ('stroke="#dbe4ef"', 'stroke="#5c5a52"'), ('stroke="#4d6d9b"', 'stroke="#e4dccd"'),
        ('stroke="#3d5f8f"', 'stroke="#d8cfbf"'), ('stroke="#5873a0"', 'stroke="#d8cfbf"'), ('stroke="#c9a46c"', 'stroke="#8a6d33"'),
        ('fill="#fbf8f2"', 'fill="#151821"'), ('fill="#dbe4ef"', 'fill="#5c5a52"'), ('fill="#a8bcd8"', 'fill="#6e7079"'),
        ('fill="#c9a46c"', 'fill="#8a6d33"'), ('fill="#bfb4a2"', 'fill="#bfb4a2"'), ('fill="#4d6d9b"', 'fill="#e4dccd"'),
        ('fill="#3d5f8f"', 'fill="#e9eef5"')])
    return sec


def how_on_sand(sec):
    """How it works on sand: header in ink tokens; the Oyster box stays sea-blue with foam text; arrows in blue and gold."""
    h0 = sec.index('<div style="display: flex; flex-direction: column; gap: 20px; max-width: 820px">')
    h1 = find_block(sec, "div", h0)[1]
    head = _sub(sec[h0:h1], [("color: #dbe4ef", "color: #5c5a52"), ("color: #c9a46c", "color: #6e5729"), ("background: #c9a46c", "background: #264f86")])
    body = sec[h1:]
    body = body.replace('color: #c9a46c">OYS', 'color: @@GOLD@@">OYS')      # the box label stays gold on the blue box
    body = _sub(body, [
        ("background: #1f4170; border: 1px solid #3d5f8f", "background: #264f86; border: 1px solid #264f86"),
        ("stroke: #9fb3cf", "stroke: #264f86"), ('fill="#9fb3cf"', 'fill="#264f86"'), ("fill: #9fb3cf", "fill: #264f86"),
        ("color: #9fb3cf", "color: #264f86"),
        ("stroke: #c9a46c", "stroke: #8a6d33"), ('fill="#c9a46c"', 'fill="#8a6d33"'), ("fill: #c9a46c", "fill: #8a6d33"),
        ("line-height: 1.45; color: #dbe4ef", "line-height: 1.45; color: #5c5a52"),
        ("color: #c9a46c", "color: #6e5729")])
    body = body.replace("@@GOLD@@", "#c9a46c")
    return sec[:h0] + head + body


def try_on_sand(sec):
    return _sub(sec, [("color:#fbf8f2;font-family", "color:#151821;font-family"), ("color:#dbe4ef", "color:#5c5a52"),
                      ("color:#264f86;background:#fbf8f2;padding:14px 26px", "color:#fbf8f2;background:#264f86;padding:14px 26px")])


# ---------- the page ----------

def build(css_v=None):
    base = open(os.path.join(HERE, "home-1205.html"), encoding="utf-8").read()
    i = base.index("<main")
    j = base.index("</main>")
    m = base[i:j]
    start = m.index(">") + 1
    items, end = _pieces(m, start)
    w_in, w_out = _waves(m)
    hero = items[0][2]
    rest = [(t, a, h) for t, a, h in items[1:] if t != "svg"]
    secs = [_bare(t, a, h) for t, a, h in rest]
    ids = [re.search(r'id="([^"]*)"', x[:300]).group(1) if 'id="' in x[:300] else "why" for x in secs]
    if ids != ["promise", "why", "problem", "how", "who", "try"]:
        sys.exit(f"home: unexpected bands in the 5 Dec page: {ids}")
    promise, why, problem, how, who, tr = secs
    bands = [  # (section, on sea?)
        (cost_band(), False),
        (context_on_sea(promise), True),
        (why_on_sand(why), False),
        (problem_on_sea(problem), True),
        (how_on_sand(how), False),
        (who_on_sea(who), True),
        (try_on_sand(tr), False),
    ]
    out = []
    for n, (x, sea) in enumerate(bands):
        if sea:
            out.append(w_in + "\n" + SEA_DIV + "\n" + x + "\n" + w_out + "\n</div>")
        else:
            out.append(x)
    new_main = m[:start] + "\n" + hero + "\n\n" + "\n\n".join(out) + "\n" + m[end:]
    html = base[:i] + new_main + base[j:]
    if css_v:
        html = re.sub(r'(/assets/site\.css\?v=)\w+', r'\g<1>' + css_v, html, count=1)
    return check(html)


MUST_HAVE = ["Don’t keep paying for your AI to r", 'id="promise"', 'id="context"', 'id="how"', 'id="try"', "Lower AI cost"]
MUST_NOT = ["See how it works", "AI reads the context first", "Fewer, better documents", "see the context their AI uses", "Build on everything"]


def check(html):
    """Stop the build if the home page has drifted back toward the stale generator's version (the 8 Dec regression)."""
    problems = [f"missing: {t}" for t in MUST_HAVE if t not in html] + [f"should not be on home: {t}" for t in MUST_NOT if t in html]
    if len(re.findall(r'class="ss-sea-band"', html)) != 3:
        problems.append("expected 3 sea bands below the hero")
    if problems:
        raise SystemExit("home page check failed:\n  " + "\n  ".join(problems))
    return html
