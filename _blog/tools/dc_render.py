#!/usr/bin/env python3
"""Render a Design-canvas board (.dc.html) to a static HTML fragment for the site.

Handles the board template language used by the SeaSand boards:
  {{ a.b }}                     value from the render data
  <sc-if value="{{ x }}"> … </sc-if>      kept only when x is true
  <sc-for list="{{ xs }}" as="x"> … </sc-for>   repeated for each item
Returns (css, body): the board's <helmet><style> and the markup between the
first and the last section marker given.
"""
import re

TOK = re.compile(r"\{\{\s*([^}]+?)\s*\}\}")


def get(ctx, path):
    cur = ctx
    for part in path.split("."):
        if isinstance(cur, dict):
            cur = cur.get(part, "")
        else:
            return ""
    return cur


def subst(s, ctx):
    return TOK.sub(lambda m: str(get(ctx, m.group(1))) if not callable(get(ctx, m.group(1))) else "", s)


def find_block(s, tag, start):
    """Return the end index of the element opened at `start`, honouring nesting."""
    depth, i = 0, start
    pat = re.compile(rf"<(/?){tag}\b[^>]*>")
    for m in pat.finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.start(), m.end()
    raise ValueError(f"unclosed <{tag}>")


def render(s, ctx):
    out, i = [], 0
    pat = re.compile(r"<(sc-if|sc-for)\b([^>]*)>")
    while True:
        m = pat.search(s, i)
        if not m:
            out.append(subst(s[i:], ctx)); break
        out.append(subst(s[i:m.start()], ctx))
        tag, attrs = m.group(1), m.group(2)
        cstart, end = find_block(s, tag, m.start())
        inner = s[m.end():cstart]
        if tag == "sc-if":
            val = get(ctx, TOK.search(re.search(r'value="([^"]*)"', attrs).group(1)).group(1))
            if val:
                out.append(render(inner, ctx))
        else:
            lst = get(ctx, TOK.search(re.search(r'list="([^"]*)"', attrs).group(1)).group(1)) or []
            name = re.search(r'as="([^"]*)"', attrs).group(1)
            for item in lst:
                out.append(render(inner, dict(ctx, **{name: item})))
        i = end
    return "".join(out)


def board(path):
    s = open(path, encoding="utf-8").read()
    css = re.search(r"<helmet>.*?<style>(.*?)</style>", s, re.S).group(1)
    return s, css


def between(s, start_marker, end_marker):
    a = s.index(start_marker)
    b = s.index(end_marker, a)
    return s[a:b]
