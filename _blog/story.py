"""Home page, reshaped so the four hero benefits each get a numbered section (Ani, 1 Dec 2026).

Ani, 1:45 pm: "translate the 4 benefits in the hero segment to 4 benefit sections in the home page (currently, I see
three)", with Jason's three pieces from the concept boards (the fuller system map; people + AI + agents and "who
knows"; who it's for, plus knowledge workers).
Ani, 1:47 pm: "The Lower AI cost has to start with the Oyster architecture, not the replayable - which is secondary."
Ani, 1:51 pm: "better answers is not about replayable. Better (incl more deterministic) answers is by choosing fewer,
better documents with understanding of the state (new, emerging, canonical, deprecating and dead)".
Ani, 1:53 pm: "Who it's for before the close - in the future this will be the use-cases page."

Order and bands: hero sea · promise sand · why now sea · how it works sand · 01 cost sea · 02 answers sand ·
03 people sea · 04 knowledge sand · who it's for sea · footer ink.
"""
import os
import re
import sys

from dc_render import find_block

SEA_TXT, SEA_SUB, GOLD, SEA_LINE, SEA_NOTE = "#fbf8f2", "#dbe4ef", "#c9a46c", "#4a6c9c", "#a8bcd8"
INK, SAND_SUB, SAND_GOLD, SAND_LINE, BLUE = "#151821", "#5c5a52", "#6e5729", "#d8cfbf", "#264f86"
MONO = "font-family: 'IBM Plex Mono', monospace"


def ground(sea):
    """The brand tokens for text on a sea band or on sand (brand book: foam and paper on sea, ink on sand)."""
    if sea:
        return dict(txt=SEA_TXT, sub=SEA_SUB, acc=GOLD, line=SEA_LINE, note=SEA_NOTE, good="#8fd1b0", rule=GOLD)
    return dict(txt=INK, sub=SAND_SUB, acc=SAND_GOLD, line=SAND_LINE, note=SAND_SUB, good="#2e6b55", rule=BLUE)
HEAD = "font-family: 'Inter Tight', sans-serif; font-weight: 500"


def _section(body, sid):
    i = body.index(f'<section id="{sid}"')
    return i, find_block(body, "section", i)[1]


def _once(s, old, new, what):
    if s.count(old) != 1:
        sys.exit(f"story: {what} not found once")
    return s.replace(old, new)


def _header(kicker, title, text, sea):
    rule = GOLD if sea else BLUE
    kc = GOLD if sea else SAND_GOLD
    pc = SEA_SUB if sea else SAND_SUB
    return (f'<div style="display: flex; flex-direction: column; gap: 20px; max-width: 820px">'
            f'<span style="display: block; width: 48px; height: 2px; background: {rule}"></span>'
            f'<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: {kc}">{kicker}</span>'
            f'<h2 style="{HEAD}; font-size: clamp(32px, 3.8vw, 50px); line-height: 1.1; letter-spacing: -0.5px">{title}</h2>'
            f'<p style="font-size: 18px; line-height: 1.65; color: {pc}">{text}</p></div>')


# ---------- How it works: the fuller map (Jason, 1 Dec; the concept board's architecture) ----------

def _box(x, top, w, name, sub=""):
    sub = f'<span style="font-size: 12px; color: {SAND_SUB}">{sub}</span>' if sub else ""
    return (f'<div style="position: absolute; left: {x}px; top: {top}px; width: {w}px; height: 72px; box-sizing: border-box; '
            f'padding: 8px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; '
            f'text-align: center; background: #fbf8f2; border: 1px solid {SAND_LINE}; color: {INK}">'
            f'<span style="font-size: 15px; font-weight: 600">{name}</span>{sub}</div>')


TOP4 = [("People", "SeaSand view"), ("General AI", "MCP server"), ("Agents", "MCP server · APIs"), ("Developers", "APIs")]
SRC3 = ["Documents", "SaaS applications", "Databases"]
READ_T = "Read · Pearls"
READ_S = "What we pass to the AI, why, and how best to use it"
WRITE_T = "Write · Learning"
WRITE_S = "Successes and question–answer pairs go back to your systems and train the Oyster"


def how_upgrade(body):
    s, e = _section(body, "how")
    sec = body[s:e]
    box = ('box-sizing: border-box; padding: 12px; display: flex; align-items: center; justify-content: center; '
           'background: #fbf8f2; border: 1px solid #d8cfbf; color: #151821">')
    sec = _once(sec, f'<div style="position: absolute; left: 200px; top: 0px; width: 260px; height: 72px; {box}People</div>\n'
                     f'<div style="position: absolute; left: 500px; top: 0px; width: 260px; height: 72px; {box}AI and agents</div>',
                "".join(_box(200 + i * 144, 0, 128, n, sub) for i, (n, sub) in enumerate(TOP4)), "how: top boxes")
    sec = _once(sec, f'<div style="position: absolute; left: 200px; top: 388px; width: 560px; height: 72px; {box}'
                     '<span>Your sources <span style="color: #5c5a52">· documents, SaaS applications, databases</span></span></div>',
                "".join(_box(200 + i * 192, 388, 176, n) for i, n in enumerate(SRC3)), "how: sources box")
    # the ⇄ between the two old top boxes has no room now
    a = sec.index('aria-label="People and AI share the same context"')
    a0 = sec.rindex("<svg", 0, a)
    sec = sec[:a0] + sec[sec.index("</svg>", a) + 6:]
    sec = _once(sec, 'font-weight: 600">Read<br><span style="color: #5c5a52; font-weight: 400">Your data rises; a Pearl attaches</span>',
                f'font-weight: 600">{READ_T}<br><span style="color: #5c5a52; font-weight: 400">{READ_S}</span>', "how: read label")
    sec = _once(sec, 'font-weight: 600">Write<br><span style="color: #5c5a52; font-weight: 400">Successes go back to your sources; success and failure train the Oyster</span>',
                f'font-weight: 600">{WRITE_T}<br><span style="color: #5c5a52; font-weight: 400">{WRITE_S}</span>', "how: write label")
    # phones
    mbox = 'background: #fbf8f2; border: 1px solid #d8cfbf; color: #151821; padding: 14px 12px; text-align: center; font-size: 15px">'
    sec = _once(sec, f'<div style="display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); gap: 8px; align-items: center">'
                     f'<div style="{mbox}People</div><span aria-hidden="true" style="color: #264f86; font-size: 20px">⇄</span>'
                     f'<div style="{mbox}AI and agents</div></div>',
                '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">'
                + "".join(f'<div style="{mbox[:-2]}; padding: 10px 8px"><b style="font-weight: 600">{n}</b><br>'
                          f'<span style="font-size: 12px; color: {SAND_SUB}">{sub}</span></div>' for n, sub in TOP4) + "</div>",
                "how: phone top")
    sec = _once(sec, '<b style="color: #264f86">↑ Read</b> · Your data rises; a Pearl attaches',
                f'<b style="color: #264f86">↑ {READ_T}</b> · {READ_S}', "how: phone read")
    sec = _once(sec, '<b style="color: #8a6d33">↓ Write</b> · Successes go back to your sources; success and failure train the Oyster',
                f'<b style="color: #8a6d33">↓ {WRITE_T}</b> · {WRITE_S}', "how: phone write")
    sec = _once(sec, f'<div style="{mbox}Your sources <span style="color: #5c5a52">· documents, SaaS applications, databases</span></div>',
                '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">'
                + "".join(f'<div style="{mbox[:-2]}; padding: 12px 6px; font-size: 14px">{n}</div>' for n in SRC3) + "</div>",
                "how: phone sources")
    sec = _flows(sec)
    return body[:s] + sec + body[e:]


# Ani, 1 Dec 2:19 pm: "Anything going up from the Oyster architecture should be Pearls. Also ensure the squares/pearls
# are centered properly on the line of the arrow. Bring back the animation in the 'How it works' section."
# Lines (the inner box is 960 × 470): Read runs on x = 150 from the sources (y = 424) up to People (y = 36), and the
# Oyster joins it at y = 230; Write runs on x = 810 from the top (y = 36) down to the sources (y = 424), and goes into
# the Oyster at y = 230. Every moving mark is 10 px, placed by its centre, so it rides on the line.
def _mark(cls, cx, cy, delay, extra=""):
    # read = a small document that picks up a Pearl, attached to its corner, as it passes the Oyster;
    # write = a document coming down, which sprays sand into the Oyster as it passes (Ani, 1 Dec 3:06 pm)
    if cls == "ss-mv-read":
        inner, w, h = '<i class="ss-doc-pearl"></i>', 14, 18
    else:
        inner, w, h = "", 14, 18  # write = a gold document coming down; the sand is what sprays into the Oyster (Ani, 1 Dec 3:06 pm)
    return (f'<span class="ss-mv {cls}" aria-hidden="true" style="left: {cx - w // 2}px; top: {cy - h // 2}px; '
            f'width: {w}px; height: {h}px; animation-delay: {delay}s{extra}">{inner}</span>')


# Ani, 1 Dec 2:20 pm: "it would be great to see the down data box spray sand as it passes the Oyster architecture box
# (instead of the hollow square)". As the work comes down past the Oyster, a spray of sand grains goes into it.
SPRAY = [(-96, -22, 4, "#c9a46c"), (-74, 14, 5, "#e3d4b8"), (-112, 4, 4, "#e3d4b8"), (-58, -26, 3, "#c9a46c"),
         (-88, 28, 4, "#c9a46c"), (-46, 8, 5, "#e3d4b8"), (-70, -8, 3, "#8a6d33"), (-34, -14, 4, "#e3d4b8"),
         (-120, -12, 3, "#c9a46c"), (-40, 22, 3, "#8a6d33"), (-104, 20, 3, "#e3d4b8"), (-64, 2, 4, "#c9a46c"),
         (-82, -18, 5, "#e3d4b8"), (-28, 4, 3, "#c9a46c")]


def _sand(cx, cy, delay):
    return "".join(f'<span class="ss-mv-sand" aria-hidden="true" style="left: {cx - r / 2}px; top: {cy - r / 2}px; width: {r}px; '
                   f'height: {r}px; background: {c}; --dx: {dx}px; --dy: {dy}px; animation-delay: {delay + i * 0.012:.3f}s"></span>'
                   for i, (dx, dy, r, c) in enumerate(SPRAY))


def _flows(sec):
    marks = "".join([
        # data rises from the sources as a square; at the Oyster it leaves as a Pearl and goes up to the readers
        _mark("ss-mv-read", 196, 424, 0), _mark("ss-mv-read", 196, 424, 2.4),
        # work comes back down from the readers; a copy goes into the Oyster, the rest to your sources
        _mark("ss-mv-write", 764, 36, 1.2), _mark("ss-mv-write", 764, 36, 3.6),
    ] + [_sand(810, 230, d) for d in (1.2, 3.6)])
    tag = sec.index('<div class="ss-oyster-inner"')
    end = sec.index(">", tag) + 1
    return sec[:end] + marks + sec[end:]


# ---------- 01 · Lower AI cost: the Oyster first, reuse and replay second ----------

COST_TITLE = "AI reads the context first, then only what it needs."
COST_TEXT = ("The Oyster Architecture gives every source three layers that AI reads before anything else: a header "
             "(what it is and where it stands), a ledger (how it changed) and an abstract (what it says). Your AI opens "
             "only the part it needs, so every question costs a fraction of the tokens.")


def _oyster_card(sea=True):
    g = ground(sea)

    def row(label, text):
        return (f'<div style="display: grid; grid-template-columns: 92px minmax(0, 1fr); gap: 12px; align-items: baseline; '
                f'border-top: 1px solid {g["line"]}; padding-top: 12px"><span style="{MONO}; font-size: 12px; color: {g["acc"]}">{label}</span>'
                f'<span style="font-size: 15px; line-height: 1.5; color: {g["txt"]}">{text}</span></div>')
    chip = (f'<span style="{MONO}; font-size: 11px; color: {g["good"]}; border: 1px solid {g["good"]}; padding: 1px 6px">CANONICAL</span>')
    return (f'<div style="flex: 1 1 460px; min-width: 0; border: 1px solid {g["line"]}; padding: 26px 28px; display: flex; '
            f'flex-direction: column; gap: 14px">'
            f'<span style="font-size: 12px; font-weight: 600; letter-spacing: 2px; color: {g["sub"]}">OYSTER ARCHITECTURE · ONE SOURCE</span>'
            f'<span style="{MONO}; font-size: 16px; color: {g["txt"]}">Wire Transfer Policy v4</span>'
            + row("HEADER", f"Policy · Treasury · {chip} · replaces v3")
            + row("LEDGER", "v3 → v4: who changed what, and why")
            + row("ABSTRACT", "What it says: limits, approvals, new payees")
            + f'<span style="border-top: 1px solid {g["line"]}; padding-top: 12px; font-size: 14px; color: {g["acc"]}">'
              'The AI reads these three first, then opens §3 only.</span></div>')


def _tokens_card(stat_block, note, sea=True):
    # On sand the card is a sea-blue panel with foam text (brand book); on a sea band it is a deeper blue so it still reads as a card.
    bg = "#1f4475" if sea else "#264f86"
    return (f'<div style="flex: 1 1 380px; min-width: 0; border: 1px solid {GOLD}; background: {bg}; color: {SEA_TXT}; padding: 26px 28px; '
            f'display: flex; flex-direction: column; justify-content: center; gap: 14px">'
            f'<span style="font-size: 12px; font-weight: 600; letter-spacing: 2px; color: {GOLD}">WHAT IT SAVES</span>'
            + stat_block + note + "</div>")


FLOW = [("ASKED", GOLD, "“What’s the daily limit for a new payee?” · analyst"),
        ("READ", SEA_NOTE, "Policy v4, §3 only"),
        ("KEPT", "#8fd1b0", "The answer, with its sources"),
        ("ASKED", GOLD, "Same question · treasury agent"),
        ("REUSED", "#8fd1b0", "Starts from the kept answer")]


def cost_oyster_first(body, sea=True):
    s, e = _section(body, "cost")
    sec = body[s:e]
    rule = f'<span style="display: block; width: 48px; height: 2px; background: {GOLD}"></span>\n'
    kick = f'<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: {GOLD}">01 · LOWER AI COST</span>\n'
    sec = _once(sec, rule + kick,
                f'<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: {GOLD}">AND REUSE ON TOP</span>\n',
                "cost: kicker")
    sec = _once(sec, "font-size: clamp(36px, 4.4vw, 58px); line-height: 1.08; letter-spacing: -1px; max-width: 760px\">AI’s SpaceX moment</p>",
                "font-size: clamp(30px, 3.4vw, 44px); line-height: 1.1; letter-spacing: -0.5px; max-width: 760px\">AI’s SpaceX moment</p>",
                "cost: SpaceX heading")
    # the 5×–60× numbers move up beside the Oyster; the reuse panel gets the question-to-answer flow and replay
    a = sec.index('<div style="border-top: 1px solid #c9a46c; padding-top: 16px; display: flex; flex-direction: column; gap: 4px">')
    b = sec.index("</div>", sec.index("6× to 60× fewer tokens", a)) + 6
    n0 = sec.index('<span style="font-size: 12px; color: #a8bcd8">Measured on our own', b)
    n1 = sec.index("</span>", n0) + 7
    stat, note = sec[a:b], sec[n0:n1]
    stat = stat.replace("border-top: 1px solid #c9a46c; padding-top: 16px; ", "").replace(" Reuse saves more on top.", "")
    flow = (f'<div style="border-top: 1px solid {GOLD}; padding-top: 16px; display: flex; flex-direction: column; gap: 8px">'
            + "".join(f'<div style="display: grid; grid-template-columns: 72px minmax(0, 1fr); gap: 10px; align-items: baseline">'
                      f'<span style="{MONO}; font-size: 11px; color: {c}">{k}</span><span style="font-size: 14px; color: {SEA_TXT}">{t}</span></div>'
                      for k, c, t in FLOW)
            + f'<span style="font-size: 14px; color: {GOLD}; padding-top: 6px">Any kept answer can be replayed, with the sources it used.</span></div>')
    sec = sec[:a] + flow + sec[b:n0] + sec[n1:]
    top = (_header("01 · LOWER AI COST", COST_TITLE, COST_TEXT, sea=sea).replace("<h2 ", '<h2 id="cost-h" ', 1)
           + f'\n<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: stretch">{_oyster_card(sea)}{_tokens_card(stat, note, sea)}</div>\n')
    pad = sec.index('<div class="ss-pad"')
    first = sec.index(">", pad) + 1
    sec = sec[:first] + "\n" + top + sec[first:]
    return body[:s] + sec + body[e:]


def how_on_sea(sec):
    """How it works on a sea band: the header takes the sea tokens; the diagram, drawn for sand, sits on a light panel
    (the same pattern as the people panel), so its labels keep their contrast."""
    h0 = sec.index('<div style="display: flex; flex-direction: column; gap: 20px; max-width: 820px">')
    h1 = find_block(sec, "div", h0)[1]
    head = sec[h0:h1]
    for a, b in ((f"color: {SAND_SUB}", f"color: {SEA_SUB}"), (f"color: {SAND_GOLD}", f"color: {GOLD}"),
                 (f"background: {BLUE}", f"background: {GOLD}")):
        head = head.replace(a, b)
    k = sec.rindex("</section>")
    panel = (f'<div class="ss-how-panel" style="background: #f3ebdd; color: {INK}; padding: 36px 32px 40px; display: flex; '
             f'flex-direction: column; gap: 28px">\n' + sec[h1:k].strip() + "\n</div>\n")
    return sec[:h0] + head + "\n" + panel + sec[k:]


# ---------- 02 · Better answers: fewer, better documents, chosen by their state ----------

STATES = [("NEW", "#9fb3cf", "Noticed, not relied on yet"),
          ("EMERGING", "#c9a46c", "Used with care, and flagged"),
          ("CANONICAL", "#2e6b55", "Read first"),
          ("DEPRECATING", "#b3412e", "Skipped; points to what replaced it"),
          ("DEAD", "#8a8f99", "Ignored")]

DOCS = [("Wire Transfer Policy v4", "CANONICAL", "#2e6b55", "Read, §3 only"),
        ("Wire Transfer Policy v5 · draft", "EMERGING", "#8a6d33", "Noted, not used"),
        ("Wire Transfer Policy v3 and 4 copies", "DEPRECATING", "#b3412e", "Skipped → v4"),
        ("2022 wire limits FAQ", "DEAD", "#6e7079", "Ignored")]


def answers_state(sea=False):
    g = ground(sea)
    # On a sea band the five bars are tints of foam and sand (no green or red on sea blue); the words carry the state.
    bars = {"NEW": "#a8bcd8", "EMERGING": GOLD, "CANONICAL": SEA_TXT, "DEPRECATING": "#7f97ba", "DEAD": "#4d6d9b"}
    strip = ('<div class="ss-states" role="list" aria-label="The five states of a source, and what the AI does with each">'
             + "".join(f'<div role="listitem" style="display: flex; flex-direction: column; gap: 8px">'
                       f'<span style="height: 6px; background: {bars[n] if sea else c}"></span>'
                       f'<span style="{MONO}; font-size: 13px; font-weight: 500; letter-spacing: 1px; color: {g["txt"]}">{n}</span>'
                       f'<span style="font-size: 14px; line-height: 1.45; color: {g["sub"]}">{t}</span></div>'
                       for n, c, t in STATES) + "</div>")
    rows = "".join(f'<div class="ss-docrow" style="display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 6px 16px; align-items: center; '
                   f'border-top: 1px solid #ece4d6; padding: 12px 0"><span style="font-size: 15px; color: {INK}">{d}</span>'
                   f'<span style="display: flex; gap: 12px; align-items: center; justify-content: flex-end; flex-wrap: wrap">'
                   f'<span style="{MONO}; font-size: 11px; color: {c}; border: 1px solid {c}; padding: 1px 7px">{st}</span>'
                   f'<span style="font-size: 14px; color: {SAND_SUB}; min-width: 120px">{act}</span></span></div>'
                   for d, st, c, act in DOCS)
    panel = (f'<div style="background: #ffffff; border: 1px solid {SAND_LINE}; padding: 24px 28px; display: flex; flex-direction: column">'
             f'<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; padding-bottom: 12px">'
             f'<span style="font-size: 12px; font-weight: 600; letter-spacing: 2px; color: {SAND_GOLD}">“WHAT’S THE DAILY LIMIT FOR A NEW PAYEE?” · WHAT THE AI READS</span>'
             f'<span style="font-size: 12px; font-weight: 600; letter-spacing: 2px; color: {INK}; background: {GOLD}; padding: 3px 10px">SAMPLE</span></div>'
             + rows
             + f'<div style="border-top: 1px solid {SAND_LINE}; padding-top: 14px; font-size: 15px; font-weight: 600; color: {BLUE}">'
               'One document read instead of seven. The same answer, every time, for every person and every AI.</div></div>')
    return ('<section id="answers" class="ss-pad" style="max-width: 1200px; margin: 0 auto; padding: 88px 40px 96px; '
            'display: flex; flex-direction: column; gap: 40px">\n'
            + _header("02 · BETTER ANSWERS", "Fewer, better documents, chosen by their state.",
                      "Most wrong answers start with the wrong document: an old version, a copy, a draft. SeaSand knows "
                      "where every source stands, from new to dead, so your AI reads fewer documents and the right ones. "
                      "The same question gets the same answer.", sea=sea)
            + "\n" + strip + "\n" + panel + "\n</section>")


# ---------- 03 · Context for your people (new): the three views, the two-way flow, who knows ----------

def _v2_people(design_dir):
    s = open(os.path.join(design_dir, "Home-v2-Question.dc.html"), encoding="utf-8").read()
    a = s.index("<!-- 4 · WHAT CO-CONTEXT MEANS -->")
    d0 = s.index('<div style="overflow-x: auto; margin: 0 -8px; padding: 8px">', a)
    d1 = find_block(s, "div", d0)[1]
    diagram = s[d0:d1]
    p0 = s.index("<!-- PEOPLE ARE CONTEXT TOO", a)
    p1 = s.index("</section>", p0)
    who = s[s.index("<div", p0):p1].strip()
    # Ani, 1 Dec 1:53 pm: rename so the card doesn't clash with Dan K. (Lisa went to Maya, so this one is Nora D.)
    who = _once(who, ">Dana K.<", ">Nora D.<", "v2: Dana K.")
    who = _once(who, "border-top: 1px solid #d8cfbf; padding-top: 56px", "padding-top: 8px", "v2: who hairline")
    who = _once(who, ">Your AI knows who knows.</h3>",
                f'>Your AI knows who knows.</h3><span style="align-self: flex-start; font-size: 12px; font-weight: 600; '
                f'letter-spacing: 2px; color: {INK}; background: {GOLD}; padding: 3px 10px">SAMPLE</span>', "v2: who heading")
    # Ani, 1 Dec 2:52 pm: soften the inference claim beside the heading
    who = _once(who, "SeaSand learns who knows what from the work itself: what people write, edit, answer and decide. "
                     "No tags, no profiles to fill in, and the quiet expert counts as much as the loud one. "
                     "When the context runs out, the AI knows whom to ask.",
                "SeaSand shows who has worked on what: the documents people write, edit and own. "
                "The quiet expert counts as much as the loud one. "
                "When the context runs out, the AI can point to the right person to ask.", "v2: who paragraph")
    # narrow phones (320): the cards may shrink below 300 px instead of running past the panel
    who = who.replace("minmax(300px, 1fr)", "minmax(min(300px, 100%), 1fr)")
    # Ani, 1 Dec 2:50 pm: cut the bottom row of each person card (response time and "inferred, not tagged")
    who, n = re.subn(r'<div style="display: flex; justify-content: space-between; gap: 8px; border-top: 1px solid #d8cfbf; '
                     r'padding-top: 12px; font-size: 13px; color: #5c5a52"><span>[^<]*</span><span[^>]*>◐ inferred, not tagged</span></div>\n?', "", who)
    if n != 3:
        sys.exit(f"story: expected 3 person-card footers, cut {n}")
    diagram = diagram.replace('style="overflow-x: auto; margin: 0 -8px; padding: 8px"', 'class="ss-cc-diagram"', 1)
    # CLO word rule: Co-context only as an adjective before a noun
    diagram = _once(diagram, 'color: #c9a46c">CO-CONTEXT</div>', 'color: #c9a46c">THE CO-CONTEXT LAYER</div>', "v2: layer label")
    # reads rise from the layer: Pearls, not squares (Ani, 1 Dec 2:19 pm)
    diagram = re.sub(r'(<span aria-hidden="true" style="position: absolute; left: \d+px; top: 242px; width: 7px; height: 7px;) background: #264f86;',
                     r'\1 border-radius: 50%; background: #fbf8f2; box-shadow: 0 0 0 2px #c9a46c;', diagram)
    if "{{" in diagram + who:
        sys.exit("story: unrendered template in the v2 board")
    return diagram, who


def _cc_box(name, sub):
    return (f'<div style="background: #fbf7ef; border: 1px solid {SAND_LINE}; padding: 14px 16px"><b style="{HEAD}; font-size: 20px">{name}</b>'
            f'<br><span style="font-size: 14px; color: {SAND_SUB}">{sub}</span></div>')


def _cc_link(down, up):
    return (f'<div style="display: flex; justify-content: center; gap: 18px; font-size: 13px; padding: 2px 0">'
            f'<span style="color: {BLUE}">↓ {down}</span><span style="color: {SAND_GOLD}">↑ {up}</span></div>')


# Phones: the same picture, stacked (the wide diagram scrolls sideways under 720 px, so it is hidden there).
CC_PHONE = ('<div class="ss-cc-m" role="group" aria-label="People, AI and agents each read from and write to one shared context, '
            'and pass work to each other in both directions" style="flex-direction: column; gap: 6px">'
            + _cc_box("People", "Employees, owners, experts") + _cc_link("AI learns", "people see")
            + _cc_box("AI", "Frontier, open-weight and AI applications") + _cc_link("agents reuse", "work flows back")
            + _cc_box("Agents", "Your own and your vendors’")
            + f'<div style="text-align: center; font-size: 13px; padding: 4px 0"><span style="color: {BLUE}">↑ every one reads from it</span> · '
              f'<span style="color: {SAND_GOLD}">↓ and writes back</span></div>'
            + f'<div style="background: {BLUE}; color: #fbf8f2; padding: 16px 18px; display: flex; flex-direction: column; gap: 6px">'
              f'<span style="font-size: 12px; font-weight: 600; letter-spacing: 2px; color: {GOLD}">THE CO-CONTEXT LAYER</span>'
              f'<span style="{HEAD}; font-size: 20px; line-height: 1.25">One shared context. Every read and every write makes it better.</span></div></div>')


def _with_play(fig, sea=True):
    """The pause / play control above the figure, where it can be seen (Ani, 1 Dec 2:16 pm)."""
    import pages
    btn = pages.PLAY_BTN if sea else pages.PLAY_BTN.replace("color: #151821; background: #fbf8f2; border: 1px solid #fbf8f2",
                                                         "color: #fbf8f2; background: #264f86; border: 1px solid #264f86")
    row = (f'<div style="display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap">'
           f'<span style="font-size: 14px; color: {SEA_SUB if sea else SAND_SUB}">The views turn by themselves. Pick a tab, or pause them.</span>'
           f'{btn}</div>')
    return f'<div style="display: flex; flex-direction: column; gap: 14px">{row}\n{fig}</div>'


def people_band(fig, design_dir, sea=False):
    diagram, who = _v2_people(design_dir)
    head = _header("03 · CONTEXT FOR YOUR PEOPLE", "Your people see the context their AI uses.",
                   "People, AI and agents work from one context, and every flow runs both ways. AI learns from how people "
                   "decide. People see what AI and agents produce, and can correct it. Agents start from what was "
                   "already worked out.", sea=sea)
    # Ani, 1 Dec 3:10 pm: everything stays on home; the two-way diagram and who knows share one panel, one at a time (click).
    # On sand the panel is a raised card (brand token #eae1d0 with a hairline), so it still reads as a panel.
    pbg = "#f3ebdd" if sea else "#eae1d0; border: 1px solid #d6cbb7"
    panel = (f'<div class="ss-cc-panel ss-cc-tabs" style="background: {pbg}; color: {INK}; padding: 36px 32px 40px; display: flex; '
             f'flex-direction: column; gap: 28px">\n'
             '<input type="radio" name="cc" id="cc-t1" class="ss-cc-r" checked><input type="radio" name="cc" id="cc-t2" class="ss-cc-r">\n'
             f'<div class="ss-cc-bar"><span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: {SAND_GOLD}">ONE CONTEXT, BOTH WAYS</span>'
             '<div class="ss-cc-tl" role="group" aria-label="Show"><label for="cc-t1">Both ways</label><label for="cc-t2">Who knows</label></div></div>\n'
             f'<div class="ss-cc-p1">{diagram}\n{CC_PHONE}</div>\n<div class="ss-cc-p2">{who}</div>\n</div>')
    sec = ('<section id="people" class="ss-pad" style="max-width: 1200px; margin: 0 auto; padding: 88px 40px 96px; '
           'display: flex; flex-direction: column; gap: 40px">\n' + head + "\n" + _with_play(fig, sea) + "\n" + panel + "\n</section>")
    return sec


# ---------- 04 · Derived knowledge, then who it's for ----------

def knowledge_04(sec):
    sec = _once(sec, "03 · DERIVED KNOWLEDGE TO BUILD ON", "04 · DERIVED KNOWLEDGE TO BUILD ON", "knowledge: kicker")
    sec = sec.replace("border-top: 1px solid #d8cfbf; ", "", 1)
    h = sec.index("</h2>")
    loop = (f'<p style="font-size: 18px; line-height: 1.65; color: {SAND_SUB}; max-width: 820px">What worked goes back to your '
            'sources and trains the Oyster, so every new AI and agent starts from what your company has already worked out.</p>')
    return sec[:h + 5] + "\n" + loop + sec[h + 5:]


AUDIENCES = [
    ("CIOs, CTOs, VPs of Engineering and CAIOs",
     "Your AI rereads your company on every question, and you pay for it every time. Give your people and your AI one "
     "context they share, kept under your key, with answers an auditor can trace to their sources."),
    ("AI platform teams",
     "Stop rebuilding context for every agent and every source. One shared context through MCP and APIs: the same read "
     "every time, far fewer tokens."),
    ("Knowledge workers",
     "Answers from the current source, so you spend less time checking them. And when the context runs out, see which "
     "colleague knows, and ask them."),
]


def who_band(sea=False):
    g = ground(sea)
    cols = "".join(f'<div style="display: flex; flex-direction: column; gap: 12px; border-top: 1px solid {g["line"]}; padding-top: 20px">'
                   f'<h3 style="{HEAD}; font-size: 24px; line-height: 1.2; color: {g["txt"]}">{t}</h3>'
                   f'<p style="font-size: 16px; line-height: 1.6; color: {g["sub"]}">{p}</p></div>' for t, p in AUDIENCES)
    sec = ('<section id="who" class="ss-pad" style="max-width: 1200px; margin: 0 auto; padding: 88px 40px 104px; '
           'display: flex; flex-direction: column; gap: 40px">\n'
           f'<div style="display: flex; flex-direction: column; gap: 20px; max-width: 820px">'
           f'<span style="display: block; width: 48px; height: 2px; background: {g["rule"]}"></span>'
           f'<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: {g["acc"]}">WHO IT’S FOR</span>'
           f'<h2 style="{HEAD}; font-size: clamp(32px, 3.8vw, 50px); line-height: 1.1; letter-spacing: -0.5px">'
           'For the people who run AI, pay for it and work with it.</h2></div>\n'
           f'<div class="ss-who" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 32px">{cols}</div>\n'
           "</section>")
    return sec


def reshape(body, design_dir, wave_in, wave_out):
    # Review fixes, 1 Dec 2:56 pm: (1) the headline matches the subline, canon and deck: 6× to 60×, not 5×;
    # (4) the promise line says who corrects what SeaSand learns (the 29 Nov review had dropped "no one has to confirm");
    # (6) 04: agents are built on the Oyster, not "trained" on it (same fix as the deck).
    body = _once(body, "5× to 60× fewer tokens", "6× to 60× fewer tokens", "fix 1: headline")
    body = _once(body, "No one has to confirm what SeaSand learns. The people who own the work can correct it, and every change is recorded, so the human is truly in the loop.",
                 "The people who own the work correct what SeaSand learns, and every change is recorded.", "fix 4: promise line")
    body = _once(body, "are built and trained on the Oyster", "are built on the Oyster", "fix 6: 04 line")
    # (2, eyebrow) "HUMANS & AI" stays together, so "AI" never sits alone on a phone line
    body = _once(body, "FOR HUMANS &amp; AI</span>", "FOR HUMANS&nbsp;&amp;&nbsp;AI</span>", "fix 2: eyebrow")
    body = how_upgrade(body)
    body = cost_oyster_first(body, sea=False)   # 9 Dec: bands alternate; see pages.flow
    s, e = _section(body, "answers")
    ans = body[s:e]
    f0 = ans.index("<figure")
    fig = ans[f0:find_block(ans, "figure", f0)[1]]
    body = body[:s] + answers_state(sea=True) + "\n\n<!-- 03 · CONTEXT FOR YOUR PEOPLE -->\n" + people_band(fig, design_dir, sea=False) + body[e:]
    s, e = _section(body, "knowledge")
    body = body[:s] + knowledge_04(body[s:e]) + "\n\n<!-- WHO IT'S FOR (later the use-cases page) -->\n" + who_band(sea=False) + body[e:]
    return drop_replay(body)


# ---------- The How it works page (Ani, 1 Dec 2:19 pm: "Evaluate if there's too much on the home page and if we need
# a new page for some of the elements"; 2:29 pm: "Let's progress on that too") ----------
# Home keeps one picture per benefit and the animated map; the detail moves to /how-it-works/:
#   the reuse story (AI's SpaceX moment, the question flow, replay) · people, AI and agents both ways + who knows ·
#   the gray box vs with SeaSand. Bands on the page: hero sea · map sand · reuse sea · both ways sand · gray box sea.
HOW_PAGE = {}   # empty: no /how-it-works/ page for now (Ani, 1 Dec 3:10 pm: "maybe we are being too premature")


def drop_replay(body):
    """Home keeps everything except the replay description: 01's reuse half (the rocket, the reuse panels, the question flow)
    comes out (Ani, 1 Dec 3:10 pm: "just remove the replayability description and keep everything else in the home page")."""
    a = body.index('<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: #c9a46c">AND REUSE ON TOP</span>')
    head0 = body.rindex('<div style="display: flex; flex-wrap: wrap; gap: 48px; align-items: center">', 0, a)
    head1 = find_block(body, "div", head0)[1]
    p0 = body.index('<div role="group"', head1)
    p1 = find_block(body, "div", p0)[1]
    return body[:head0] + body[p1:]


LINK = ('<a href="{href}" style="align-self: flex-start; font-size: 16px; font-weight: 600; color: {c}; '
        'text-decoration: underline; text-underline-offset: 4px">{t} →</a>')


def _cut(body, start_marker, tag="div"):
    i = body.index(start_marker)
    j = find_block(body, tag, i)[1]
    return body[:i], body[i:j], body[j:]


def split_how_page(body, wave_in, wave_out):
    # 01: the reuse half (header with the rocket, then the two panels) leaves home
    a = body.index('<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: #c9a46c">AND REUSE ON TOP</span>')
    head0 = body.rindex('<div style="display: flex; flex-wrap: wrap; gap: 48px; align-items: center">', 0, a)
    head1 = find_block(body, "div", head0)[1]
    p0 = body.index('<div role="group"', head1)
    p1 = find_block(body, "div", p0)[1]
    reuse = body[head0:head1] + "\n" + body[p0:p1]
    body = (body[:head0] + LINK.format(href="/how-it-works/#reuse", c=GOLD, t="And reuse cuts it further: AI’s SpaceX moment")
            + body[p1:])
    # 03: the two-way diagram and who knows leave home
    pre, panel, post = _cut(body, '<div class="ss-cc-panel"')
    body = pre + LINK.format(href="/how-it-works/#both-ways", c=GOLD, t="How people, AI and agents share one context") + post
    # Why now: the gray box leaves home
    g = body.index('AI is a gray box. No one can see the picture it built.')
    g0 = body.rindex('<div style="flex: 1 1 100%; min-width: 0; display: flex; flex-direction: column; gap: 18px">', 0, g)
    g1 = find_block(body, "div", g0)[1]
    gray = body[g0:g1]
    body = body[:g0] + body[g1:]
    # How it works on home: a way into the full page
    s, e = _section(body, "how")
    sec = body[s:e]
    k = sec.rindex("</section>")
    sec = sec[:k] + LINK.format(href="/how-it-works/", c=BLUE, t="See how it works, in full") + "\n" + sec[k:]
    body = body[:s] + sec + body[e:]
    body = body.replace('href="/#how" style="color: #fbf8f2; font-size: 16px; padding: 14px 4px">See how it works →',
                        'href="/how-it-works/" style="color: #fbf8f2; font-size: 16px; padding: 14px 4px">See how it works →')
    s, e = _section(body, "how")
    HOW_PAGE["body"] = _how_page(body[s:e], reuse, panel, gray, wave_in, wave_out)
    return body


def _sea(inner, wave_in, wave_out, sid):
    return (wave_in + f'\n<div class="ss-sea-band" style="background: #264f86; color: #fbf8f2; overflow: hidden">\n'
            f'<section id="{sid}" class="ss-pad" style="max-width: 1200px; margin: 0 auto; padding: 88px 40px 96px; '
            f'display: flex; flex-direction: column; gap: 40px">\n{inner}\n</section>\n' + (wave_out or "") + "\n</div>")


def _how_page(how, reuse, panel, gray, wave_in, wave_out):
    hero = ('<section id="top" class="ss-hero" style="background: #264f86; color: #fbf8f2; position: relative; overflow: hidden">'
            '<canvas class="water" aria-hidden="true"></canvas><canvas class="fx" aria-hidden="true"></canvas>'
            '<div class="ss-pad" style="position: relative; max-width: 1200px; margin: 0 auto; padding: 96px 40px 72px; '
            'display: flex; flex-direction: column; gap: 20px">'
            f'<span style="display: block; width: 48px; height: 2px; background: {GOLD}"></span>'
            f'<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: {GOLD}">HOW IT WORKS</span>'
            f'<h1 style="{HEAD}; font-size: clamp(40px, 5vw, 66px); line-height: 1.05; letter-spacing: -1px; max-width: 900px">'
            'One <span style="white-space:nowrap">Co-context™</span> layer under every AI.</h1>'
            f'<p style="font-size: 20px; line-height: 1.6; color: {SEA_SUB}; max-width: 760px">How SeaSand reads less, answers the same way, '
            'shows its work and keeps what it learns, for your people, your AI and your agents.</p></div></section>\n' + wave_out)
    # the map: the home section, without its kicker heading repeated as h2 → h2 stays; without the link back to itself
    how = how.replace('<section id="how"', '<section id="map"', 1)
    how = re.sub(r'<a href="/how-it-works/"[^>]*>See how it works, in full →</a>\n', "", how)
    # the page's h1 already says it; the map gets its own heading
    how = _once(how, ">HOW IT WORKS</span>", ">THE MAP</span>", "how page: kicker")
    how = _once(how, '>One <span style="white-space:nowrap">Co-context</span> layer under every AI.</h2>',
                ">From your sources to every reader, and back.</h2>", "how page: heading")
    reuse = reuse.replace('AND REUSE ON TOP</span>', 'REUSE · REPLAY</span>', 1)
    both = ('<section id="both-ways" class="ss-pad" style="max-width: 1200px; margin: 0 auto; padding: 88px 40px 96px; '
            'display: flex; flex-direction: column; gap: 32px">\n'
            + _header("BOTH WAYS", "People, AI and agents work from one context.",
                      "AI learns from how people decide. People see what AI and agents produce, and can correct it. "
                      "Agents start from what was already worked out.", sea=False)
            + "\n" + panel + "\n</section>")
    return ("\n".join([hero, how, _sea(reuse, wave_in, wave_out, "reuse"), both, _sea(gray, wave_in, "", "gray-box")]))



# ---------- The promise, first element: cost (feedback relayed by Ani, 8 Dec) ----------
def _pages(x0, y0, solid=None, ghost=False):
    """A 10 × 4 grid of small document icons (40 documents). One can be solid and highlighted; the rest ghost."""
    out = []
    for r in range(4):
        for c in range(10):
            x, y = x0 + c * 28, y0 + r * 34
            hit = solid == (c, r)
            if ghost and not hit:
                out.append(f'<rect x="{x}" y="{y}" width="22" height="28" rx="2" fill="none" stroke="#b9b2a2" stroke-width="1" stroke-dasharray="3 3" opacity=".7"/>')
            elif hit:
                out.append(f'<rect x="{x - 3}" y="{y - 4}" width="28" height="36" rx="2.5" fill="#fbf8f2" stroke="#264f86" stroke-width="1.6"/>'
                           f'<rect x="{x + 1}" y="{y + 7}" width="20" height="11" fill="#c9a46c" fill-opacity=".7" stroke="#6e5729" stroke-width=".8"/>'
                           f'<path d="M{x + 2} {y + 2} H{x + 17} M{x + 2} {y + 22} H{x + 18}" stroke="#9aa6b8" stroke-width="1.4"/>')
            else:
                out.append(f'<rect x="{x}" y="{y}" width="22" height="28" rx="2" fill="#e9e3d8" stroke="#b9b2a2" stroke-width="1"/>'
                           f'<path d="M{x + 4} {y + 8} H{x + 18} M{x + 4} {y + 14} H{x + 18} M{x + 4} {y + 20} H{x + 14}" stroke="#a49d8e" stroke-width="1.2"/>')
    return "".join(out)


def _pill(y):
    return (f'<rect x="12" y="{y}" width="104" height="38" rx="19" fill="#fbf8f2" stroke="#264f86" stroke-width="1.4"/>'
            f'<text x="64" y="{y + 24}" font-family="Inter, sans-serif" font-size="17" fill="{INK}" text-anchor="middle">A question</text>'
            f'<path d="M124 {y + 19} H168" stroke="#264f86" stroke-width="1.6"/><path d="M162 {y + 13} L170 {y + 19} L162 {y + 25}" fill="none" stroke="#264f86" stroke-width="1.6"/>')


COST_GRAPHIC = (
    '<figure aria-label="Illustration: the same question asked two ways. Today the AI reads a whole folder of forty documents and you pay for all forty. '
    'With SeaSand it reads the one paragraph that serves the question and leaves the other thirty-nine closed." style="flex: 1 1 460px; min-width: 0; margin: 0">'
    '<svg viewBox="0 0 620 490" role="img" aria-label="Top: a question sends the AI through all forty documents in a folder. Bottom: the same question reaches one paragraph in one document; the other thirty-nine stay closed." '
    'style="width: 100%; max-width: 600px; height: auto; display: block; margin: 0 auto">'
    f'<text x="12" y="24" font-family="IBM Plex Mono, monospace" font-size="15" font-weight="600" letter-spacing="3" fill="{SAND_SUB}">TODAY</text>'
    f'<text x="608" y="24" font-family="IBM Plex Mono, monospace" font-size="13" letter-spacing="2" fill="#8a8276" text-anchor="end">ILLUSTRATION</text>'
    + _pill(78) + _pages(180, 40)
    + f'<text x="180" y="200" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="{INK}">The whole folder, every time</text>'
    f'<text x="180" y="226" font-family="Inter, sans-serif" font-size="17" fill="#a8321f">40 read, and you pay for all 40</text>'
    f'<path d="M12 246 H608" stroke="{SAND_LINE}" stroke-width="1"/>'
    f'<text x="12" y="276" font-family="IBM Plex Mono, monospace" font-size="15" font-weight="600" letter-spacing="3" fill="{BLUE}">WITH SEASAND</text>'
    + _pill(318) + _pages(180, 284, solid=(3, 1), ghost=True)
    + f'<text x="180" y="442" font-family="Inter, sans-serif" font-size="20" font-weight="600" fill="{INK}">Only what serves the ask</text>'
    f'<text x="180" y="468" font-family="Inter, sans-serif" font-size="17" fill="{BLUE}">1 paragraph read, 39 stay closed</text>'
    '</svg></figure>')


def cost_promise_row():
    """The promise opens with cost, then goes on to the one-context line (Ani, 8 Dec: 'two elements ... cost probably comes first')."""
    return (
        '<div class="ss-pad" style="max-width: 1200px; margin: 0 auto; padding: 88px 40px 48px; display: flex; flex-wrap: wrap; gap: 48px; align-items: center">\n'
        '<div style="flex: 1 1 440px; min-width: 0; display: flex; flex-direction: column; gap: 24px">\n'
        '<span style="display: block; width: 48px; height: 2px; background: #264f86"></span>'
        f'<span style="font-size: 13px; font-weight: 600; letter-spacing: 3px; color: {SAND_GOLD}">THE PROMISE · LOWER AI COST</span>'
        "<h2 style=\"font-family: 'Inter Tight', sans-serif; font-weight: 500; font-size: clamp(32px, 4vw, 52px); line-height: 1.1; letter-spacing: -1px; max-width: 860px\">"
        "Don’t keep paying for your AI to re-read all your files every time you ask it a question.</h2>"
        f"<p style=\"font-family: 'Inter Tight', sans-serif; font-weight: 500; font-size: clamp(24px, 2.6vw, 32px); line-height: 1.2; color: {BLUE}; max-width: 640px\">"
        "Read what serves the ask, not the whole folder.</p>"
        '<p style="font-size: 19px; line-height: 1.6; max-width: 640px">SeaSand gives your AI a short map of your company’s documents, so it opens the few that answer the question and skips the rest. '
        'Measured on our own documents, that is 6× to 60× fewer tokens.*</p>'
        f'<span style="font-size: 13px; color: {SAND_SUB}">* Measured on our own 1,134 documents, 46 scored questions.</span>'
        '</div>\n' + COST_GRAPHIC + '\n</div>\n'
        f'<div style="max-width: 1120px; margin: 0 auto; border-top: 1px solid {SAND_LINE}"></div>\n')
