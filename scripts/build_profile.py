"""Build the profile README and all its images (light + dark).

    python scripts/build_profile.py          # every card + README.md
    python scripts/build_profile.py stats    # activity card only (needs GITHUB_TOKEN; run by the workflow)

Icons come from Simple Icons (CC0) and live in assets/icons/.
"""

import datetime as dt
import html
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.join(os.path.dirname(__file__), "..")
A = os.path.join(ROOT, "assets")
USER = os.environ.get("GH_USER", "pasteteee")

THEMES = {
    "dark": dict(card="#11161d", line="#262e38", ink="#e8edf2", mute="#8a94a3", faint="#1a212a",
                 accent="#ff8fab", accent2="#c25a78", good="#5ee38b", heat="#ff8fab"),
    "light": dict(card="#ffffff", line="#d8dee4", ink="#1f2328", mute="#66707b", faint="#eef1f4",
                  accent="#e0457b", accent2="#f3a7c0", good="#1f9d55", heat="#e0457b"),
}
SANS = "-apple-system, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', 'Cascadia Mono', Consolas, 'Liberation Mono', monospace"


def esc(s):
    return html.escape(str(s), quote=True)


def doc(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'
            f'<style>text{{font-family:{SANS}}} .m{{font-family:{MONO}}}</style>{body}</svg>\n')


def save(name, content):
    path = os.path.join(A, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def both(name, fn, *args):
    for theme, t in THEMES.items():
        save(f"{name}-{theme}.svg", fn(t, *args))


def frame(t, w, h, r=12):
    return (f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="{t["card"]}" '
            f'stroke="{t["line"]}"/>')


def pill(t, x, y, label):
    w = 16 + len(label) * 7.2
    return w, (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="22" rx="11" fill="none" stroke="{t["line"]}"/>'
               f'<text x="{x + w / 2:.1f}" y="{y + 15}" fill="{t["mute"]}" font-size="11.5" '
               f'text-anchor="middle" class="m">{esc(label)}</text>')


def wrap(s, n):
    lines, cur = [], ""
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def rep(attr, values, dur, begin=0, extra=""):
    return (f'<animate attributeName="{attr}" values="{values}" dur="{dur}s" begin="{begin}s" '
            f'repeatCount="indefinite" {extra}/>')


def move(values, dur, begin=0, kind="translate", extra=""):
    return (f'<animateTransform attributeName="transform" type="{kind}" values="{values}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite" {extra}/>')


def kt(*times):
    return 'keyTimes="' + ";".join(str(x) for x in times) + '"'


# ======================================================================= motifs
# Each motif draws inside a ~72x60 box whose top-left is (x, y).

def yarn_ball(t, cx, cy, r, spin=True):
    a, d = t["accent"], t["accent2"]
    inner = (f'<circle cx="0" cy="0" r="{r}" fill="{a}"/>'
             f'<path d="M{-r * .8:.1f} {-r * .3:.1f} Q0 {-r * 1.1:.1f} {r * .8:.1f} {-r * .3:.1f}" stroke="{d}" stroke-width="1.6" fill="none"/>'
             f'<path d="M{-r * .9:.1f} {r * .15:.1f} Q0 {-r * .55:.1f} {r * .9:.1f} {r * .15:.1f}" stroke="{d}" stroke-width="1.6" fill="none"/>'
             f'<path d="M{-r * .6:.1f} {r * .7:.1f} Q0 {r * .05:.1f} {r * .6:.1f} {r * .7:.1f}" stroke="{d}" stroke-width="1.6" fill="none"/>')
    if spin:
        inner = f'<g>{inner}{move("0;360", 2.4, kind="rotate")}</g>'
    return f'<g transform="translate({cx} {cy})">{inner}</g>'


def m_bounce_ball(t, x, y):  # amigurumi.ai
    return (f'<g transform="translate({x + 36} {y})">'
            f'<ellipse cx="0" cy="54" rx="12" ry="2.5" fill="{t["line"]}">{rep("rx", "12;6;12", 1.1)}</ellipse>'
            f'<g>{yarn_ball(t, 0, 0, 11, spin=False)}'
            f'{move("0 42;0 12;0 42", 1.1, extra=kt(0, .5, 1) + chr(32) + "calcMode=\"spline\" keySplines=\"0.3 0 0.7 1;0.3 0 0.7 1\"")}'
            f'</g></g>')


def m_chain(t, x, y):  # crocheting.ai: chain stitches appear one by one, the hook follows
    out = []
    for i in range(5):
        cx = x + 8 + i * 13
        out.append(f'<ellipse cx="{cx}" cy="{y + 40}" rx="7" ry="4.5" fill="none" stroke="{t["accent"]}" '
                   f'stroke-width="2" opacity="0">'
                   f'{rep("opacity", "0;0;1;1;0", 5, extra=kt(0, round(.08 + i * .12, 2), round(.12 + i * .12, 2), .9, 1))}</ellipse>')
    stops = ";".join(f"{x + 8 + i * 13} {y + 40}" for i in range(5)) + f";{x + 60} {y + 40}"
    hook = (f'<g><line x1="0" y1="0" x2="16" y2="-28" stroke="{t["mute"]}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M0 0 q-5 1 -4 -5" stroke="{t["mute"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            f'{move(stops, 5, extra=chr(32) + "calcMode=\"discrete\"")}</g>')
    return "".join(out) + hook


def m_coffee(t, x, y):  # Kvarta
    c = t["mute"]
    steam = "".join(
        f'<g opacity="0"><path d="M{x + 26 + i * 10} {y + 22} q-5 -6 0 -12 q5 -6 0 -12" stroke="{t["accent"]}" '
        f'stroke-width="2" fill="none" stroke-linecap="round"/>{rep("opacity", "0;0.9;0", 2.4, i * .7)}'
        f'{move("0 4;0 -6", 2.4, i * .7)}</g>' for i in range(3))
    return (steam + f'<path d="M{x + 18} {y + 26} h36 v14 a12 12 0 0 1 -12 12 h-12 a12 12 0 0 1 -12 -12 z" fill="none" '
            f'stroke="{c}" stroke-width="2.2"/><path d="M{x + 54} {y + 30} a6 6 0 0 1 0 12" fill="none" stroke="{c}" '
            f'stroke-width="2.2"/><line x1="{x + 12}" y1="{y + 56}" x2="{x + 60}" y2="{y + 56}" stroke="{c}" '
            f'stroke-width="2.2" stroke-linecap="round"/>')


def m_book(t, x, y):  # LoreSquare: a page keeps turning
    c, sx = t["mute"], x + 38
    lines = "".join(f'<line x1="{sx - 21}" y1="{y + 24 + i * 7}" x2="{sx - 6}" y2="{y + 24 + i * 7}" stroke="{c}" '
                    f'stroke-width="1.6"/>' for i in range(3))
    page = (f'<g transform="translate({sx} {y + 16})"><g><path d="M0 0 h24 v34 h-24 z" fill="{t["faint"]}" '
            f'stroke="{t["accent"]}" stroke-width="2"/>'
            f'{move("1 1;1 1;-1 1;-1 1", 3, kind="scale", extra=kt(0, .4, .6, 1))}</g></g>')
    return (f'<path d="M{sx} {y + 16} h-26 v34 h26 z" fill="none" stroke="{c}" stroke-width="2"/>'
            f'<path d="M{sx} {y + 16} h26 v34 h-26 z" fill="none" stroke="{c}" stroke-width="2"/>' + lines + page)


def m_graph(t, x, y):  # Nexora: a spark travels through a knowledge graph
    pts = [(x + 8, y + 40), (x + 30, y + 14), (x + 56, y + 28), (x + 64, y + 52), (x + 32, y + 52)]
    out = [f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{t["line"]}" '
           f'stroke-width="2"/>' for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 4)]]
    out += [f'<circle cx="{px}" cy="{py}" r="4.5" fill="{t["card"]}" stroke="{t["mute"]}" stroke-width="2"/>'
            for px, py in pts]
    route = ";".join(f"{pts[i][0]} {pts[i][1]}" for i in [0, 1, 2, 3, 4, 0])
    out.append(f'<g><circle r="3.5" fill="{t["accent"]}"/>{move(route, 4)}</g>')
    return "".join(out)


def m_typing(t, x, y):  # NIKA: assistant is typing
    out = [f'<path d="M{x + 6} {y + 14} h56 a6 6 0 0 1 6 6 v18 a6 6 0 0 1 -6 6 h-40 l-10 9 v-9 h-6 a6 6 0 0 1 -6 -6 '
           f'v-18 a6 6 0 0 1 6 -6 z" fill="none" stroke="{t["mute"]}" stroke-width="2"/>']
    for i in range(3):
        out.append(f'<circle cx="{x + 22 + i * 12}" cy="{y + 29}" r="3.2" fill="{t["accent"]}">'
                   f'{rep("cy", f"{y + 29};{y + 24};{y + 29};{y + 29}", 1.2, i * .15)}</circle>')
    return "".join(out)


def m_cube(t, x, y):  # amikit: a floating 3d block
    cx, cy, s, c = x + 36, y + 32, 16, t["mute"]
    top = f"M{cx} {cy - s} l{s} {s / 2} l{-s} {s / 2} l{-s} {-s / 2} z"
    left = f"M{cx - s} {cy - s / 2} l{s} {s / 2} v{s} l{-s} {-s / 2} z"
    right = f"M{cx + s} {cy - s / 2} l{-s} {s / 2} v{s} l{s} {-s / 2} z"
    return (f'<g>{move("0 2;0 -3;0 2", 2.6)}'
            f'<path d="{top}" fill="{t["accent"]}" stroke="{c}" stroke-width="1.6">{rep("opacity", "1;0.45;1", 2.6)}</path>'
            f'<path d="{left}" fill="none" stroke="{c}" stroke-width="1.6"/>'
            f'<path d="{right}" fill="{t["faint"]}" stroke="{c}" stroke-width="1.6"/></g>')


def m_cards(t, x, y):  # TheoryDeck: the top card slides out
    out = [f'<rect x="{x + 14 + i * 6}" y="{y + 18 - i * 5}" width="34" height="40" rx="4" fill="{t["card"]}" '
           f'stroke="{t["mute"]}" stroke-width="1.8"/>' for i in range(2)]
    out.append(f'<g><rect x="{x + 26}" y="{y + 8}" width="34" height="40" rx="4" fill="{t["card"]}" '
               f'stroke="{t["accent"]}" stroke-width="2"/><line x1="{x + 32}" y1="{y + 18}" x2="{x + 52}" '
               f'y2="{y + 18}" stroke="{t["accent"]}" stroke-width="2"/>{move("0 0;0 0;10 -2;10 -2;0 0", 3.2)}</g>')
    return "".join(out)


def m_guitar(t, x, y):  # strings vibrate
    c = t["mute"]
    strings = "".join(
        f'<line x1="{x + 10}" y1="{y + 24 + i * 4}" x2="{x + 66}" y2="{y + 24 + i * 4}" stroke="{t["accent"]}" '
        f'stroke-width="1.2">{rep("y2", f"{y + 24 + i * 4};{y + 26 + i * 4};{y + 22 + i * 4};{y + 24 + i * 4}", .2, i * .05)}</line>'
        for i in range(3))
    return (f'<ellipse cx="{x + 18}" cy="{y + 28}" rx="14" ry="13" fill="{t["card"]}" stroke="{c}" stroke-width="2"/>'
            f'<circle cx="{x + 18}" cy="{y + 28}" r="4" fill="none" stroke="{c}" stroke-width="1.6"/>' + strings)


# ======================================================================= header
def header(t):
    W, H = 900, 250
    b = [f'<text x="4" y="40" fill="{t["mute"]}" font-size="20">hey, i\'m</text>',
         f'<text x="0" y="104" fill="{t["ink"]}" font-size="62" font-weight="700" letter-spacing="-2">pavel ivanov</text>',
         f'<text x="4" y="142" fill="{t["mute"]}" font-size="20">i ship ai products at '
         f'<tspan fill="{t["ink"]}">pyxl.ai</tspan></text>']
    x0, w = 560, 340
    b.append(f'<g transform="translate({x0} 0)">{frame(t, w, 176)}'
             f'<text x="22" y="30" fill="{t["mute"]}" font-size="13">my path so far</text>'
             f'<line x1="22" y1="42" x2="{w - 22}" y2="42" stroke="{t["line"]}"/>')
    steps = [("dec 2025", "joined pyxl.ai", False), ("2026", "shipped 3 ai products", False),
             ("now", "growing into project management", True), ("2028", "bsuir software engineering", False)]
    for i, (when, what, now) in enumerate(steps):
        yy = 64 + i * 28
        col = t["accent"] if now else t["mute"]
        if i < len(steps) - 1:
            b.append(f'<line x1="28" y1="{yy}" x2="28" y2="{yy + 28}" stroke="{t["line"]}" stroke-width="2"/>')
        if now:
            b.append(f'<circle cx="28" cy="{yy}" r="4.5" fill="none" stroke="{col}" stroke-width="2">'
                     f'{rep("r", "4.5;10", 1.8)}{rep("opacity", "0.8;0", 1.8)}</circle>')
        b.append(f'<circle cx="28" cy="{yy}" r="4.5" fill="{col if now else t["card"]}" stroke="{col}" stroke-width="2"/>')
        b.append(f'<text x="44" y="{yy + 4.5}" fill="{col}" font-size="12.5" class="m">{when}</text>'
                 f'<text x="{w - 22}" y="{yy + 4.5}" fill="{t["ink"] if now else t["mute"]}" font-size="13" '
                 f'text-anchor="end">{what}</text>')
    b.append("</g>")
    # a yarn ball rolls across, unspooling its thread
    yb, dur = 222, 14
    wave = f"M0 {yb} " + " ".join(f"q 15 {-5 if i % 2 else 5} 30 0" for i in range(30))
    fade = rep("opacity", "1;1;0;0", dur, extra=kt(0, .86, .93, 1))
    b.append(f'<path d="{wave}" pathLength="1000" fill="none" stroke="{t["accent"]}" stroke-width="2" '
             f'stroke-linecap="round" stroke-dasharray="1000" stroke-dashoffset="1000">'
             f'{rep("stroke-dashoffset", "1000;0;0", dur, extra=kt(0, .8, 1))}{fade}</path>')
    b.append(f'<g>{yarn_ball(t, 0, 0, 13)}{move(f"0 {yb - 10};{W - 14} {yb - 10};{W - 14} {yb - 10}", dur, extra=kt(0, .8, 1))}'
             f'{fade}</g>')
    return doc(W, H, "".join(b), "hey, i'm pavel ivanov. i ship ai products at pyxl.ai")


# ======================================================================= link pills
LINKS = [("telegram", "@pasteteee", "https://t.me/pasteteee"),
         ("gmail", "email me", "mailto:pavel.meiruz@gmail.com"),
         ("discord", "discord", "https://discord.gg/pasteteeee"),
         ("instagram", "instagram", "https://instagram.com/pavel.meiruz")]


def icon_path(slug):
    with open(os.path.join(A, "icons", f"{slug}.svg"), encoding="utf-8") as f:
        return re.search(r'<path d="([^"]+)"', f.read()).group(1)


def link_pill(t, slug, label):
    w, h = int(50 + len(label) * 8.2), 40
    return doc(w, h, frame(t, w, h, 20)
               + f'<g transform="translate(16 12) scale(0.667)"><path d="{icon_path(slug)}" fill="{t["mute"]}"/></g>'
               + f'<text x="40" y="25.5" fill="{t["ink"]}" font-size="14" font-weight="500">{esc(label)}</text>', label)


# ======================================================================= project cards
PROJECTS = [
    dict(slug="loresquare", name="loresquare", url="https://loresquare.com", motif=m_book, status="live",
         desc="manga lore hub: canon search, evidence and theories rated by fans.",
         tags=["next.js", "supabase", "stripe", "openai"]),
    dict(slug="amigurumi", name="amigurumi.ai", url="https://amigurumi.ai", motif=m_bounce_ball, status="live",
         desc="crochet toy patterns with interactive 3d models from my own python engine.",
         tags=["three.js", "next.js", "python"]),
    dict(slug="crocheting", name="crocheting.ai", url="https://crocheting.ai", motif=m_chain, status="live",
         desc="patterns and lessons on a typescript stitch engine that counts every loop.",
         tags=["next.js 15", "typescript", "supabase"]),
    dict(slug="kvarta", name="kvarta", url="https://coffee-site-gamma-ecru.vercel.app", motif=m_coffee,
         status="97+ lighthouse", desc="landing page for a minsk coffee roastery, fast on every phone.",
         tags=["next.js", "supabase", "vercel"]),
]
REPOS = [
    dict(slug="nexora", name="nexora", url="https://github.com/pasteteee/nexora", motif=m_graph, status="scrum",
         desc="a knowledge canvas with a context-aware ai helper.", tags=["typescript", "next.js"]),
    dict(slug="nika", name="nika", url="https://github.com/pasteteee/nika", motif=m_typing, status="w/ ostis",
         desc="an intelligent assistant written in c++.", tags=["c++"]),
    dict(slug="amikit", name="amikit", url="https://github.com/pasteteee/amikit", motif=m_cube, status="engine",
         desc="turns a json spec into a 3d crochet toy and its pattern.", tags=["python"]),
    dict(slug="theorydeck", name="theorydeck", url="https://github.com/pasteteee/theorydesk-project",
         motif=m_cards, status="", desc="a place to break theories down into arguments.", tags=["typescript", "react"]),
]


def card(t, p, h):
    W = 440
    b = [frame(t, W, h),
         f'<text x="22" y="36" fill="{t["ink"]}" font-size="18" font-weight="600">{esc(p["name"])}</text>',
         f'<path d="M{W - 40} 22 l9 9 l-9 9 M{W - 49} 31 h18" fill="none" stroke="{t["mute"]}" '
         f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>']
    for i, ln in enumerate(wrap(p["desc"], 40)):
        b.append(f'<text x="22" y="{62 + i * 20}" fill="{t["mute"]}" font-size="14">{esc(ln)}</text>')
    x = 22
    for tag in p["tags"]:
        w, s = pill(t, x, h - 38, tag)
        b.append(s)
        x += w + 6
    st = p["status"]
    if st:
        sx = W - 62 - len(st) * 7.2
        if st == "live":
            b.append(f'<circle cx="{sx - 10}" cy="{27}" r="3.5" fill="{t["good"]}">{rep("opacity", "1;0.3;1", 2)}</circle>')
        b.append(f'<text x="{sx}" y="31" fill="{t["mute"]}" font-size="12" class="m">{esc(st)}</text>')
    b.append(p["motif"](t, W - 88, h - 74))
    return doc(W, h, "".join(b), f'{p["name"]}: {p["desc"]}')


# ======================================================================= about + wins
def about(t):
    W, H = 900, 230
    b = [frame(t, W, H)]
    cols = [("what i do", ["take web products from idea to production", "next.js, react, typescript, supabase, stripe",
                           "llm features, rag and my own mcp servers", "interactive 3d with three.js"]),
            ("how i work", ["start with an mvp, then iterate", "decide with data: search console + posthog",
                            "speak the devs' language, estimate honestly", "next level: project management"])]
    for c, (title, items) in enumerate(cols):
        x = 26 + c * 440
        b.append(f'<text x="{x}" y="40" fill="{t["mute"]}" font-size="13" class="m">{title}</text>')
        for i, it in enumerate(items):
            yy = 76 + i * 30
            b.append(f'<text x="{x}" y="{yy}" fill="{t["accent"]}" font-size="14" class="m">~</text>'
                     f'<text x="{x + 20}" y="{yy}" fill="{t["ink"]}" font-size="15">{esc(it)}</text>')
    b.append(f'<line x1="26" y1="{H - 50}" x2="{W - 26}" y2="{H - 50}" stroke="{t["line"]}"/>')
    b.append(f'<text x="26" y="{H - 21}" fill="{t["mute"]}" font-size="13" class="m">'
             f'bsuir · software engineering · class of 2028 · minsk</text>')
    b.append(f'<text x="{W - 110}" y="{H - 21}" fill="{t["mute"]}" font-size="13" class="m" text-anchor="end">'
             f'off-duty: guitar &amp; philosophy</text>')
    b.append(m_guitar(t, W - 100, H - 54))
    return doc(W, H, "".join(b), "about pavel")


WINS = [("3 in prod", "loresquare, amigurumi.ai and crocheting.ai, shipped from idea to release"),
        ("icpc #53", "53rd place at icpc with a team of three"),
        ("olympiad", "3rd-degree informatics diploma, reached the national stage"),
        ("97+", "lighthouse score on mobile for the kvarta landing page")]


def wins(t):
    W, H = 900, 24 + len(WINS) * 46
    b = [frame(t, W, H)]
    for i, (k, v) in enumerate(WINS):
        yy = 44 + i * 46
        if i:
            b.append(f'<line x1="26" y1="{yy - 29}" x2="{W - 26}" y2="{yy - 29}" stroke="{t["line"]}"/>')
        b.append(f'<text x="26" y="{yy}" fill="{t["accent"]}" font-size="15" font-weight="600" class="m">{esc(k)}</text>'
                 f'<text x="170" y="{yy}" fill="{t["ink"]}" font-size="15">{esc(v)}</text>')
    return doc(W, H, "".join(b), "wins")


# ======================================================================= stack
STACK = [("next.js", "nextdotjs"), ("react", "react"), ("typescript", "typescript"), ("javascript", "javascript"),
         ("tailwind", "tailwindcss"), ("vue", "vuedotjs"), ("node.js", "nodedotjs"), ("supabase", "supabase"),
         ("postgres", "postgresql"), ("mysql", "mysql"), ("stripe", "stripe"), ("vercel", "vercel"),
         ("three.js", "threedotjs"), ("python", "python"), ("c++", "cplusplus"), ("c#", "dotnet"),
         ("claude", "claude"), ("mcp", "modelcontextprotocol"), ("cursor", "cursor"), ("git", "git"),
         ("figma", "figma"), ("jira", "jira"), ("posthog", "posthog"), ("console", "googlesearchconsole")]


def stack(t):
    W, per = 900, 12
    cw, H = W / per, 2 * 90
    b = []
    for i, (label, slug) in enumerate(STACK):
        x, y = (i % per) * cw, (i // per) * 90
        b.append(f'<rect x="{x + 6:.1f}" y="{y + 4}" width="{cw - 12:.1f}" height="54" rx="12" fill="{t["card"]}" '
                 f'stroke="{t["line"]}"/><g transform="translate({x + cw / 2 - 12:.1f} {y + 19})">'
                 f'<path d="{icon_path(slug)}" fill="{t["ink"]}"/></g>'
                 f'<text x="{x + cw / 2:.1f}" y="{y + 78}" fill="{t["mute"]}" font-size="10.5" text-anchor="middle" '
                 f'class="m">{esc(label)}</text>')
    return doc(W, H, "".join(b), "stack: " + ", ".join(s for s, _ in STACK))


# ======================================================================= activity
QUERY = """query($login:String!){user(login:$login){pullRequests{totalCount}
repositories(ownerAffiliations:OWNER,isFork:false,first:100,privacy:PUBLIC){totalCount nodes{
languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
contributionsCollection{totalCommitContributions contributionCalendar{totalContributions
weeks{contributionDays{contributionCount}}}}}}"""


def fetch(token):
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
                                 headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    u = data["data"]["user"]
    langs = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            s, c = langs.get(n, (0, e["node"]["color"] or "#8a94a3"))
            langs[n] = (s + e["size"], c)
    cal = u["contributionsCollection"]["contributionCalendar"]
    weeks = [[d["contributionCount"] for d in w["contributionDays"]] for w in cal["weeks"]]
    best = run = 0
    for c in (c for w in weeks for c in w):
        run = run + 1 if c else 0
        best = max(best, run)
    return dict(contrib=cal["totalContributions"], commits=u["contributionsCollection"]["totalCommitContributions"],
                prs=u["pullRequests"]["totalCount"], repos=u["repositories"]["totalCount"], best=best,
                weeks=weeks, langs=sorted(langs.items(), key=lambda kv: -kv[1][0])[:5])


def activity(t, d):
    W, H = 900, 330
    b = [frame(t, W, H)]
    nums = [("contributions", d and f'{d["contrib"]:,}'), ("commits", d and d["commits"]),
            ("pull requests", d and d["prs"]), ("public repos", d and d["repos"]),
            ("longest streak", d and f'{d["best"]}d')]
    for i, (lab, v) in enumerate(nums):
        x = 26 + i * 172
        b.append(f'<text x="{x}" y="54" fill="{t["ink"]}" font-size="28" font-weight="600" class="m">'
                 f'{v if v is not None else "…"}</text><text x="{x}" y="78" fill="{t["mute"]}" font-size="13">{lab}</text>')
    b.append(f'<line x1="26" y1="98" x2="{W - 26}" y2="98" stroke="{t["line"]}"/>')
    weeks = (d["weeks"] if d else [[0] * 7 for _ in range(53)])[-53:]
    mx = max([c for w in weeks for c in w] + [1])
    cell, gap = 12, 4
    x0 = (W - 53 * (cell + gap) + gap) / 2
    for wi, w in enumerate(weeks):
        for di, c in enumerate(w):
            lvl = 0 if c == 0 else min(4, 1 + int(4 * c / (mx + 1)))
            fill = t["faint"] if lvl == 0 else t["heat"]
            b.append(f'<rect x="{x0 + wi * (cell + gap):.1f}" y="{116 + di * (cell + gap)}" width="{cell}" '
                     f'height="{cell}" rx="3" fill="{fill}" opacity="{[1, .35, .55, .78, 1][lvl]}"/>')
    yl = 250
    if d and d["langs"]:
        total = sum(s for _, (s, _) in d["langs"]) or 1
        x = 26
        for n, (s, c) in d["langs"]:
            w = (W - 52) * s / total
            b.append(f'<rect x="{x:.1f}" y="{yl}" width="{max(w - 3, 2):.1f}" height="6" rx="3" fill="{c}"/>')
            x += w
        x = 26
        for n, (s, c) in d["langs"]:
            lab = f"{n.lower()} {100 * s / total:.0f}%"
            b.append(f'<circle cx="{x + 4}" cy="{yl + 26}" r="4" fill="{c}"/><text x="{x + 14}" y="{yl + 30}" '
                     f'fill="{t["mute"]}" font-size="12" class="m">{esc(lab)}</text>')
            x += 30 + len(lab) * 7.2
    else:
        b.append(f'<text x="26" y="{yl + 12}" fill="{t["mute"]}" font-size="12" class="m">'
                 f'numbers arrive with the first github action run</text>')
    stamp = f"last 12 months · updated {dt.date.today():%b %d, %Y}".lower() if d else "last 12 months"
    b.append(f'<text x="26" y="{H - 18}" fill="{t["mute"]}" font-size="11.5" class="m">{stamp}</text>')
    lx = W - 26 - 5 * 16 - 40
    b.append(f'<text x="{lx}" y="{H - 18}" fill="{t["mute"]}" font-size="11.5" class="m" text-anchor="end">less</text>')
    for i, op in enumerate([None, .35, .55, .78, 1]):
        b.append(f'<rect x="{lx + 8 + i * 16}" y="{H - 29}" width="12" height="12" rx="3" '
                 f'fill="{t["faint"] if op is None else t["heat"]}" opacity="{op or 1}"/>')
    b.append(f'<text x="{lx + 92}" y="{H - 18}" fill="{t["mute"]}" font-size="11.5" class="m">more</text>')
    return doc(W, H, "".join(b), "github activity")


# ======================================================================= README
def pic(name, alt, width=None):
    w = f' width="{width}"' if width else ""
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<img alt="{esc(alt)}" src="assets/{name}-light.svg"{w}></picture>')


def grid(items, prefix):
    rows = []
    for i in range(0, len(items), 2):
        rows.append("&nbsp;".join(
            f'<a href="{p["url"]}">{pic(f"{prefix}-{p["slug"]}", p["name"] + ": " + p["desc"], "49%")}</a>'
            for p in items[i:i + 2]))
    return "\n\n".join(rows)


def readme():
    links = "&nbsp;\n".join(f'<a href="{url}">{pic(f"link-{slug}", label)}</a>' for slug, label, url in LINKS)
    md = f"""{pic("hero", "animated scene: crochet toys walk past. hey, i'm pavel ivanov. i ship ai products at pyxl.ai", "100%")}

{links}

<br>

### about

{pic("about", "what i do: take web products from idea to production with next.js, supabase, stripe, llms, rag, mcp and three.js. how i work: mvp first, decisions from data, growing into project management. bsuir software engineering, class of 2028.", "100%")}

<br>

### things i build

{grid(scenes.REPOS, "repo")}

<br>

### wins

{pic("wins", "3 products in production; icpc 53rd place; informatics olympiad 3rd-degree diploma; lighthouse 97+ on mobile", "100%")}

<br>

### activity

{pic("activity", "github activity for the last 12 months", "100%")}

<br>

### stack

{pic("stack", "stack: " + ", ".join(s for s, _ in STACK), "100%")}

<br>

{pic("footer", "crochet toys waving goodbye. thanks for stopping by", "100%")}
"""
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    if sys.argv[1:] == ["stats"]:
        tok = os.environ.get("GITHUB_TOKEN")
        both("activity", activity, fetch(tok) if tok else None)
        sys.exit()
    import scenes
    both("hero", scenes.hero)
    both("footer", scenes.footer)
    for slug, label, _ in LINKS:
        both(f"link-{slug}", link_pill, slug, label)
    for p in scenes.REPOS:
        both(f"repo-{p['slug']}", scenes.repo_card, p)
    both("about", about)
    both("wins", wins)
    both("stack", stack)
    if not os.path.exists(os.path.join(A, "activity-dark.svg")):
        both("activity", activity, None)
    readme()
    print("built")
