#!/usr/bin/env python3
"""Build the seasand.ai blog and keep the site navigation in step.

Sources (in _blog/, which GitHub Pages does not publish):
  site.json        site URL, footer line, contact, and the ONE navigation list for every page
  posts.json       one entry per post (slug, title, date, author, role, dek (bold), dek1b, dek2 (italic), description, image, published)
  posts/<slug>.html  the post body (HTML fragment)
  pages/about.html the Founder page body: dormant, not built or linked (off the site since 12 Nov)
  partials/        blog.css, the two lockups, the shore wave

Writes:
  blog/index.html              the index, newest first
  blog/<slug>/index.html       one page per published post, with share links and Older / Newer
  blog/feed.xml                RSS for the published posts
  sitemap.xml                  home + blog pages
  index.html, sea-suite/index.html, about/index.html
                               only the nav list between <!-- nav:start --> and <!-- nav:end -->

Add a post: write posts/<slug>.html, add its entry to posts.json, run `python3 _blog/build.py`, commit.
Add a nav item: add it to site.json "nav" and run the build; home and every blog page pick it up.
"""
import html, json, os, re, sys
sys.dont_write_bytecode = True
from datetime import date, datetime, timezone
from email.utils import format_datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def read(*p):
    with open(os.path.join(HERE, *p), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", path)


SITE = json.loads(read("site.json"))
BASE = SITE["site"].rstrip("/")
CSS = read("partials", "blog.css")
LOCKUP_SEA = read("partials", "lockup-sea.svg")
LOCKUP_FOOT = read("partials", "lockup-foot.svg")
SHORE = read("partials", "shore.svg")  # no longer used on blog pages (16 Nov)
WATER_JS = read("partials", "water.js")
HERO_JS = """<script>
(function () {
  var rk = document.querySelector('svg.rk-hero'); if (!rk) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  rk.classList.add('armed');
  function go() { rk.classList.remove('go'); void rk.getBoundingClientRect(); rk.classList.add('go'); }
  setTimeout(go, 300); rk.addEventListener('click', go); rk.style.cursor = 'pointer';
})();
</script>"""
COVER_FX_JS = read("partials", "cover-fx.js")  # moving light on a post cover (Designer, 25 Nov)
HUSH_JS = read("partials", "hush.js")  # the home headline under sand (from "SeaSand is coming soon")
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600'
         '&family=Noto+Sans+JP:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">')
import pages  # noqa: E402  home, SeaScape and Hiring from the Positioning thread's boards (29 Nov)
import home  # noqa: E402  the home page: the 5 Dec page plus the changes since (9 Dec)

posts = [p for p in json.loads(read("posts.json")) if p.get("published", True)]
posts.sort(key=lambda p: p["date"], reverse=True)          # newest first
slugs = [p["slug"] for p in posts]
if len(set(slugs)) != len(slugs):
    sys.exit("duplicate slug in posts.json")
for p in posts:
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", p["slug"]):
        sys.exit(f"bad slug: {p['slug']}")

e = lambda s: html.escape(s, quote=True)
url_of = lambda p: f"{BASE}/blog/{p['slug']}/"


def fmt(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%b %-d, %Y")


def nav(current=None, home=False):
    items = []
    for n in SITE["nav"]:
        href = n["home"] if home else n["href"]
        cur = ' aria-current="page"' if current and n.get("section") == current else ""
        items.append(f'<li><a href="{e(href)}"{cur}>{e(n["label"])}</a></li>')
    if SITE.get("cta"):
        c = SITE["cta"]
        items.append(f'<li class="cta"><a href="{e(c["href"])}">{e(c["label"])}</a></li>')
    # Under 768 px the links collapse into one Menu button (review item 2, 1 Dec): a <details> panel, no script.
    panel = "".join(items)
    items.append(f'<li class="menu"><details><summary>Menu</summary><ul>{panel}</ul></details></li>')
    return "\n          ".join(items)


def header_html(current=None):
    """The one sticky sea bar, on every page."""
    return f"""<div class="bar">
  <div class="wrap">
    <header class="top">
      <a href="/" aria-label="SeaSand, home">{LOCKUP_SEA}</a>
      <nav aria-label="Sections">
        <ul>
          <!-- nav:start -->
          {nav(current=current)}
          <!-- nav:end -->
        </ul>
      </nav>
    </header>
  </div>
</div>"""


def footer_html():
    """The one ink footer, on every page."""
    lock = LOCKUP_SEA.replace('id="b1"', 'id="bf"').replace('url(#b1)', 'url(#bf)')
    links = "".join(f'<a href="{e(n["href"])}">{e(n["label"])}</a>' for n in SITE["nav"])
    return f"""<footer class="ss-foot">
  <div class="wrap">
    <a href="/" aria-label="SeaSand, home">{lock}</a>
    <nav aria-label="Footer">{links}</nav>
    <span>{SITE["footer"]} · <span class="addr-small">{e(SITE["contact"])}</span></span>
  </div>
</footer>"""


import hashlib
CSS_V = hashlib.md5(open(os.path.join(HERE, "..", "assets", "site.css"), "rb").read()).hexdigest()[:8]  # new CSS reaches visitors at once, not after the 10-minute cache
HEAD_LINKS = f"""<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="SeaSand Ship’s Log" href="/blog/feed.xml">
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">"""


def share(p, cls=""):
    u = e(url_of(p))
    from urllib.parse import quote
    q = quote(url_of(p), safe="")
    return f"""<div class="share {cls}" aria-label="Share this post">
          <span class="lbl">Share</span>
          <a href="https://www.linkedin.com/sharing/share-offsite/?url={q}" target="_blank" rel="noopener">LinkedIn</a>
          <a href="https://www.facebook.com/sharer/sharer.php?u={q}" target="_blank" rel="noopener">Facebook</a>
          <button type="button" data-copy="{u}">Copy link</button>
        </div>"""


def page(*, title, canonical, description, hero, main, og=None, current="blog", band="", extra_js=""):
    og = og or {}
    meta = [
        f'<link rel="canonical" href="{e(canonical)}">',
        f'<meta name="description" content="{e(description)}">',
        f'<meta property="og:site_name" content="{e(SITE["name"])}">',
        f'<meta property="og:type" content="{og.get("type", "website")}">',
        f'<meta property="og:title" content="{e(og.get("title", title))}">',
        f'<meta property="og:description" content="{e(description)}">',
        f'<meta property="og:url" content="{e(canonical)}">',
    ]
    if og.get("image"):
        meta += [
            f'<meta property="og:image" content="{e(og["image"])}">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="627">',
            '<meta name="twitter:card" content="summary_large_image">',
        ]
    if og.get("published"):
        meta.append(f'<meta property="article:published_time" content="{og["published"]}">')
    meta = "\n".join(meta)
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
{meta}
{HEAD_LINKS}
<style>
{CSS}</style>
</head>
<body>
<!-- Generated by _blog/build.py. Edit the sources in _blog/, not this file. -->
{header_html(current)}
<div class="sea sea-sub{band}">
  <canvas class="water" aria-hidden="true"></canvas>{'' if band else '<canvas class="fx" aria-hidden="true"></canvas>'}
  <div class="wrap">
    <div class="hero hero-sub">
      {hero}
    </div>
  </div>
  <div class="shore-wave" aria-hidden="true"></div>
</div>

<main class="part">
{main}
</main>

{footer_html()}

<script>
{WATER_JS}
document.addEventListener('click', function (ev) {{
  var b = ev.target.closest('[data-copy]'); if (!b) return;
  var text = b.getAttribute('data-copy'), label = b.textContent;
  function done(ok) {{ b.textContent = ok ? 'Copied' : text; setTimeout(function () {{ b.textContent = label; }}, 2000); }}
  try {{ navigator.clipboard.writeText(text).then(function () {{ done(true); }}, function () {{ done(false); }}); }} catch (err) {{ done(false); }}
}});
</script>
{extra_js or band_fx_js(".sea-sub")}
<script src="/assets/shore.js" defer></script>
</body>
</html>
"""


def post_nav(current_slug):
    """Left nav on every blog page: all posts, newest first, the one on screen marked."""
    items = "".join(
        f"""
          <li><a href="/blog/{q['slug']}/"{' aria-current="page"' if q['slug'] == current_slug else ''}>"""
        f"""<span class="date"><time datetime="{q['date']}">{fmt(q['date'])}</time></span>"""
        f"""<span class="t">{e(q['title'])}</span></a></li>"""
        for q in posts)
    return f"""<nav class="postnav" aria-label="Ship’s Log posts">
        <p class="kicker">Posts</p>
        <ul>{items}
        </ul>
      </nav>"""


def post_parts(i):
    """Hero and main for post i; used by the post's own page and, for the newest post, by /blog/."""
    p = posts[i]
    newer = posts[i - 1] if i > 0 else None
    older = posts[i + 1] if i + 1 < len(posts) else None
    body = read("posts", f"{p['slug']}.html")
    # Top band matches /about/ and /sea-suite/ (Ani, 16 Nov); the post's own heading opens the article column.
    hero = '<p class="where">SeaSand</p>\n      <p class="title">Ship’s Log</p>'
    band, extra_js = "", ""
    if p.get("cover"):
        # Post with a cover: the painting sits in the top band, feathered into the moving water (Designer v1126_1).
        hero = (f'<p class="where">Ship’s Log</p>\n      <figure class="cover" data-dir="a">'
                f'<img src="/blog/{p["slug"]}/{p["cover"]}" alt="{e(p.get("cover_alt", ""))}" width="1600" height="840" fetchpriority="high" decoding="async">'
                '<canvas class="fx" aria-hidden="true"></canvas><canvas class="water cover-water" aria-hidden="true"></canvas></figure>')
        band, extra_js = " sea-cover", f"<script>\n{COVER_FX_JS}{read('fx', p['slug'] + '.js')}</script>"
    if p.get("cover") and p.get("cover_full"):
        # Original cover, full width, no shimmering sea around it (Ani, 5 Dec 2026); eyebrow over it at the standard spot.
        hero = hero.replace('<p class="where">', '<p class="where hero-over-where">', 1).replace('<figure class="cover"', '<figure class="cover cover-full"', 1)
        band = " hero-full"
    if p.get("hero_html"):
        # Full-width hero written by hand in _blog/heroes/ (Ani, 5 Dec 2026): surf on the sand, the rocket landing.
        hero, band, extra_js = '<p class="where hero-full-where">Ship’s Log</p>\n      ' + read("heroes", p["hero_html"]), " hero-full", "<!-- hero script below -->" + HERO_JS
    elif p.get("hero"):
        # Full-width sand hero, title written in the sand (Ani, 5 Dec 2026): no sea band, no feathering.
        stem = p["hero"].rsplit(".", 1)[0]
        widths = [w for w in (1200, 1800, 2400) if os.path.exists(os.path.join(ROOT, "blog", p["slug"], f"{stem}-{w}.webp"))]
        # Lighter, sized-to-screen copies so the hero paints fast (Ani, 5 Dec: "blog hero is loading slowly")
        srcset = (f' srcset="' + ", ".join(f'/blog/{p["slug"]}/{stem}-{w}.webp {w}w' for w in widths) + '" sizes="100vw"') if widths else ""
        img_src = f'/blog/{p["slug"]}/{stem}-{widths[0]}.webp' if widths else f'/blog/{p["slug"]}/{p["hero"]}'
        hero = (f'<p class="where hero-over-where">Ship’s Log</p>\n      <figure class="hero-full-img"><img src="{img_src}"{srcset} alt="{e(p.get("cover_alt", ""))}" '
                f'width="{p.get("hero_w", 2400)}" height="{p.get("hero_h", 945)}" fetchpriority="high" decoding="async"></figure>')
        if p.get("hero_phone"):
            # Taller crop on phones, so the picture stays large enough to read.
            hero = hero.replace("<img ", f'<picture><source media="(max-width: 640px)" srcset="/blog/{p["slug"]}/{p["hero_phone"]}" width="1200" height="{p.get("hero_phone_h", 1080)}"><img ', 1).replace("></figure>", "></picture></figure>", 1)
        if p.get("hero_ink"):
            # Light cover: the eyebrow is printed in ink instead of white.
            # hero_label_min: keep the eyebrow clear of something at the picture's left edge (not on the phone picture).
            label = f' @media (min-width: 641px) {{ .hero-full .hero-over-where {{ left: max({p["hero_label_min"]}, calc((100% - 1104px)/2)); }} }}' if p.get("hero_label_min") else ""
            hero = f'<style>.hero-full .hero-over-where {{ color: {p["hero_ink"]}; text-shadow: none; }} .hero-full .hero-over-where::before {{ background: {p["hero_ink"]}; }}{label}</style>\n      ' + hero
        band, extra_js = " hero-full", "<!-- no cover fx on a full sand hero -->"
    head = (f'<header class="post-head">\n        <p class="date"><time datetime="{p["date"]}">{fmt(p["date"])}</time></p>\n'
            f'        <h1>{e(p["title"])}</h1>\n        <p class="dek"><strong>{e(p["dek"])}</strong>'
            + (f' {e(p["dek1b"])}' if p.get("dek1b") else '') + '</p>')
    if p.get("dek2"):
        head += f'\n        <p class="dek2">{e(p["dek2"])}</p>'
    head += '\n      </header>'
    older_html = (f'<a href="/blog/{older["slug"]}/"><span class="k">&#8592; Older</span><span class="t">{e(older["title"])}</span></a>'
                  if older else '<span class="none">This is the first post.</span>')
    newer_html = (f'<a class="newer" href="/blog/{newer["slug"]}/"><span class="k">Newer &#8594;</span><span class="t">{e(newer["title"])}</span></a>'
                  if newer else '<span class="none newer">This is the newest post.</span>')
    main = f"""  <div class="wrap">
    <div class="rail"><div class="stick">
      {post_nav(p['slug'])}
    </div></div>
    <div class="main">
      {head}
      <article class="prose">
{body}
      </article>
      <div class="post-end">
        {share(p)}
        <nav class="pn" aria-label="Older and newer posts">
          {older_html}
          {newer_html}
        </nav>
      </div>
    </div>
  </div>"""
    return p, hero, main, band, extra_js


def build_index():
    # /blog/ opens on the newest post, with every post in the left nav (Ani, 16 Nov).
    p, hero, main, band, extra_js = post_parts(0)
    image = f"{url_of(p)}{p['image']}" if p.get("image") else None
    write("blog/index.html", page(
        title=f"{p['title']} · SeaSand Ship’s Log",
        canonical=url_of(p),
        description=p.get("description", p["dek"]),
        hero=hero,
        main=main,
        og={"type": "article", "title": p["title"], "image": image, "published": p["date"]},
        band=band, extra_js=extra_js,
    ))


def build_post(i):
    p, hero, main, band, extra_js = post_parts(i)
    image = f"{url_of(p)}{p['image']}" if p.get("image") else None
    write(f"blog/{p['slug']}/index.html", page(
        title=f"{p['title']} · SeaSand",
        canonical=url_of(p),
        description=p.get("description", p["dek"]),
        hero=hero,
        main=main,
        og={"type": "article", "title": p["title"], "image": image, "published": p["date"]},
        band=band, extra_js=extra_js,
    ))


def build_about():
    body = read("pages", "about.html")
    main = f"""  <div class="wrap">
    <div class="rail"><p class="kicker">Founder</p></div>
    <div class="main founder">
{body}    </div>
  </div>"""
    write("about/index.html", page(
        title="Who's building it · SeaSand",
        canonical=f"{BASE}/about/",
        description="Ani Chaudhuri, founder and CEO of SeaSand. Four companies, four acquisitions.",
        hero='<p class="where">About</p>\n      <h1>Who\'s building it</h1>',
        main=main,
        og={"title": "Who's building it · SeaSand"},
        current="about",
    ))


def band_fx_js(selector):
    """Sun shafts, motes and bubbles over a plain sea band (the same light as the post covers)."""
    return f"<script>\n{COVER_FX_JS}{pages.band_fx_call(selector)}</script>"


def shell(*, title, canonical, description, current, body, css, js, og=None):
    """A full page in the shared shell, for pages whose body is a design board (home, SeaScape)."""
    og = og or {}
    image = og.get("image", f"{BASE}/assets/og-home.jpg")
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<link rel="canonical" href="{e(canonical)}">
<meta name="description" content="{e(description)}">
<meta property="og:site_name" content="{e(SITE["name"])}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(og.get("title", title))}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonical)}">
{HEAD_LINKS}
<style>
{CSS}
/* From the design board (Positioning thread, 29 Nov) */
{css}</style>
</head>
<body>
<!-- Generated by _blog/build.py from _blog/design/. Edit the sources in _blog/, not this file. -->
{header_html(current)}
<main class="ss-page">
{body}
</main>
{footer_html()}
<script>
{WATER_JS}
</script>
<script>
{js}
</script>
<script src="/assets/shore.js" defer></script>
</body>
</html>
"""


DESIGN = os.path.join(HERE, "design")
BOARD_GLOBALS = ("body{margin:0;background:#f3ebdd}", "a{color:#264f86}a:hover{color:#1b3a63}", "h1,h2,h3,p{margin:0}",
                 "@media (max-width: 720px){.ss-navlink{display:none}}",
                 "@media (max-width: 720px){.ss-pad{padding-left:20px!important;padding-right:20px!important}")


def board_css(css):
    # The board's page-wide rules give way to the shared shell (nav, padding, element margins).
    for g in BOARD_GLOBALS[:4]:
        css = css.replace(g, "")
    return css.replace(BOARD_GLOBALS[4], "@media (max-width: 720px){")


def build_home():
    """The home page is the 5 Dec page with the later changes applied (see home.py); pages.home (the old generator) is no longer used."""
    write("index.html", home.build(css_v=CSS_V))
    sync_page_nav("index.html", current="home")


def build_how():
    """/how-it-works/: the detail that left home (Ani, 1 Dec 2:19 pm; story.split_how_page)."""
    body = pages.story.HOW_PAGE["body"]
    write("how-it-works/index.html", shell(
        title="How it works · SeaSand",
        canonical=f"{BASE}/how-it-works/",
        description="How SeaSand reads less, answers the same way, shows its work and keeps what it learns, for your people, your AI and your agents.",
        current="how", body=body, css=board_css(pages.HOME_CSS[0]),
        js=COVER_FX_JS + pages.band_fx_call("#top.ss-hero", bubbles=False) + pages.ROCKET_JS,
    ))


def build_seascape():
    body, css = pages.seascape(DESIGN)
    write("seascape/index.html", shell(
        title="SeaScape · SeaSand",
        canonical=f"{BASE}/seascape/",
        description="SeaScape shows each person the work they own first, then where AI is helping, growing, drifting or holding back. One context underneath, three views on top.",
        current="seascape", body=body, css=board_css(css),
        js=COVER_FX_JS + pages.band_fx_call("#top.ss-hero") + pages.SEASCAPE_JS,
    ))


def build_seascape_redirect():
    """SeaScape is parked; its three views are on the home page (Ani, 29 Nov). Old links land there."""
    write("seascape/index.html", f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>SeaScape · SeaSand</title>
<link rel="canonical" href="{BASE}/#answers">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=/#answers">
<script>location.replace('/#answers');</script>
</head>
<body><p>SeaScape's three views are now on the <a href="/#answers">home page</a>.</p></body>
</html>
""")


def build_hiring():
    body = read("pages", "hiring.html")
    write("hiring/index.html", page(
        title="Hiring · SeaSand",
        canonical=f"{BASE}/hiring/",
        description="We're hiring disruptors. Engineering, product and sales roles in the San Francisco Bay Area.",
        hero='<p class="where">SeaSand</p>\n      <p class="title">Hiring</p>',
        main=body,
        og={"title": "Hiring · SeaSand"},
        current="hiring",
    ).replace('<main class="part">', '<main>'))


def build_feed():
    items = "".join(f"""
  <item>
    <title>{e(p['title'])}</title>
    <link>{url_of(p)}</link>
    <guid>{url_of(p)}</guid>
    <pubDate>{format_datetime(datetime.strptime(p['date'], '%Y-%m-%d').replace(hour=12, tzinfo=timezone.utc))}</pubDate>
    <description>{e(p.get('description', p['dek']))}</description>
  </item>""" for p in posts)
    write("blog/feed.xml", f"""<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0">
<channel>
  <title>SeaSand Ship’s Log</title>
  <link>{BASE}/blog/</link>
  <description>Writing from SeaSand.</description>
  <language>en</language>{items}
</channel>
</rss>
""")


def build_sitemap():
    urls = [f"{BASE}/"] + ([f"{BASE}/how-it-works/"] if pages.story.HOW_PAGE.get("body") else []) + [f"{BASE}/use-cases/", f"{BASE}/blog/", f"{BASE}/sea-suite/", f"{BASE}/hiring/"] + [url_of(p) for p in posts]
    body = "".join(f"\n  <url><loc>{u}</loc></url>" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="utf-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}\n</urlset>\n')


def sync_page_nav(rel, home=False, current=None):
    """Rewrite the nav list between <!-- nav:start --> and <!-- nav:end --> in a hand-built page."""
    path = os.path.join(ROOT, rel)
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"(<!-- nav:start -->\n)(.*?)(\n\s*<!-- nav:end -->)", re.S)
    if not pat.search(s):
        sys.exit(f"{rel}: nav markers not found")
    s2 = pat.sub(lambda m: m.group(1) + "          " + nav(current=current, home=home) + m.group(3), s, count=1)
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)
        print(f"updated {rel} nav")


def sync_block(rel, name, html_text):
    """Rewrite a shared block between <!-- name:start --> and <!-- name:end --> in a hand-built page."""
    path = os.path.join(ROOT, rel)
    s = open(path, encoding="utf-8").read()
    pat = re.compile(rf"(<!-- {name}:start -->\n)(.*?)(\n<!-- {name}:end -->)", re.S)
    if not pat.search(s):
        sys.exit(f"{rel}: {name} markers not found")
    s2 = pat.sub(lambda m: m.group(1) + html_text + m.group(3), s, count=1)
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)
        print(f"updated {rel} {name}")


def sync_home_nav():
    # Home, SeaScape and Hiring are generated (29 Nov); Sea Suite is still hand-built.
    sync_page_nav("sea-suite/index.html", current="sea-suite")
    sync_block("sea-suite/index.html", "foot", footer_html())
    sync_block("sea-suite/index.html", "fx", band_fx_js(".sea-sub"))
    # /about/ taken down (Ani, 17 Nov); restore from git (c010187) and re-add the nav entry in site.json.


def clean_stale():
    blog = os.path.join(ROOT, "blog")
    if not os.path.isdir(blog):
        return
    for d in os.listdir(blog):
        full = os.path.join(blog, d)
        if os.path.isdir(full) and d not in slugs:
            print(f"note: blog/{d}/ is not a published post; remove it if it should be offline")


if __name__ == "__main__":
    build_home()  # the SeaScape page is removed (Ani, 30 Nov); its three views are on home
    if pages.story.HOW_PAGE.get("body"):
        build_how()  # 1 Dec
    build_hiring()
    build_index()
    for i in range(len(posts)):
        build_post(i)
    # build_about() stays off: /about/ is now a hand-built page (about/index.html, 16 Nov); only its nav is synced.
    build_feed()
    build_sitemap()
    sync_home_nav()
    clean_stale()
