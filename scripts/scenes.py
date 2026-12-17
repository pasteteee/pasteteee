"""Animated crochet-toy scenes for the profile README.

Little amigurumi toys (bear, bunny, cat, frog, chick) walk, hop and work
inside SVG scenes. Everything is plain SVG + SMIL, so it plays on github.com.
"""
import math
import random

from build_profile import THEMES, esc, doc, frame, pill, wrap, rep, move, kt, SANS, MONO

# toy colours stay the same in both themes
TOYS = {
    "bear": ("#c99a6b", "#a07650"),
    "bunny": ("#f4e9ef", "#d5c3cd"),
    "cat": ("#ffb36b", "#de8a43"),
    "frog": ("#8fd17a", "#64a853"),
    "chick": ("#ffd85e", "#e0b52f"),
    "pink": ("#ff9fbd", "#e07397"),
}
BLUSH = "#ff7fa6"
EYE = "#2a2230"

SKY = {
    "dark": dict(sky1="#0f1626", sky2="#1d2740", hill="#1d3a2c", hill2="#24483a", stitch="#2f5c48",
                 cloud="#2a3550", text="#eef2f7", sub="#9aa6b8", house="#3a2f4a", roof="#c25a78",
                 window="#ffd36b", sign="#8a6a4c"),
    "light": dict(sky1="#dff0ff", sky2="#fff4e8", hill="#bfe3b4", hill2="#a8d69c", stitch="#93c486",
                  cloud="#ffffff", text="#1f2328", sub="#59636e", house="#fff1e0", roof="#e0457b",
                  window="#ffcf4d", sign="#b98a5e"),
}


def mode(t):
    return "dark" if t["card"] == THEMES["dark"]["card"] else "light"


# ======================================================================= the toy
def toy(kind, s=1.0, step=0.5, wave=False, legs=True, prop="", head_bob=False, begin=0.0):
    """A crochet toy standing with its feet at (0, 0), facing the viewer."""
    c, d = TOYS[kind]
    b = []
    if legs:
        for i, x in enumerate((-6, 6)):
            off = 0 if i == 0 else step / 2
            b.append(f'<g><ellipse cx="{x}" cy="-3" rx="5.5" ry="3.8" fill="{d}"/>'
                     f'{move("0 0;0 -3;0 0;0 0", step, begin + off, extra=kt(0, .25, .5, 1))}</g>')
    body = [f'<ellipse cx="0" cy="-17" rx="13" ry="13" fill="{c}" stroke="{d}" stroke-width="1"/>']
    for k in range(3):  # crochet rounds
        yy = -24 + k * 7
        body.append(f'<path d="M-11 {yy} Q0 {yy + 4} 11 {yy}" stroke="{d}" stroke-width="1" fill="none" '
                    f'stroke-dasharray="2 2" opacity=".8"/>')
    # arms
    la = f'<ellipse cx="-12" cy="-17" rx="3.8" ry="6.5" fill="{c}" stroke="{d}" stroke-width="1"/>'
    ra = f'<ellipse cx="12" cy="-17" rx="3.8" ry="6.5" fill="{c}" stroke="{d}" stroke-width="1"/>'
    if wave:
        ra = (f'<g><ellipse cx="13" cy="-27" rx="3.8" ry="6.5" fill="{c}" stroke="{d}" stroke-width="1"/>'
              f'{move("0 12 -22;-35 12 -22;0 12 -22", 0.7, begin, kind="rotate")}</g>')
    else:
        la = f'<g>{la}{move("-12 -12 -22;12 -12 -22;-12 -12 -22", step * 2, begin, kind="rotate")}</g>'
        ra = f'<g>{ra}{move("12 12 -22;-12 12 -22;12 12 -22", step * 2, begin, kind="rotate")}</g>'
    body += [la, ra]
    # head
    h = []
    if kind == "bear" or kind == "pink":
        h += [f'<circle cx="{x}" cy="-50" r="5.5" fill="{c}" stroke="{d}" stroke-width="1"/>'
              f'<circle cx="{x}" cy="-50" r="2.6" fill="{d}"/>' for x in (-10, 10)]
    elif kind == "bunny":
        for x, r in ((-6, -10), (6, 10)):
            h.append(f'<g transform="rotate({r} {x} -50)"><ellipse cx="{x}" cy="-62" rx="4.6" ry="12" fill="{c}" '
                     f'stroke="{d}" stroke-width="1"/><ellipse cx="{x}" cy="-61" rx="2" ry="8" fill="#ffc2d4"/></g>')
    elif kind == "cat":
        h += [f'<path d="M{x - 6} -46 L{x} -58 L{x + 6} -46Z" fill="{c}" stroke="{d}" stroke-width="1" '
              f'stroke-linejoin="round"/>' for x in (-8, 8)]
    elif kind == "frog":
        h += [f'<circle cx="{x}" cy="-50" r="6" fill="{c}" stroke="{d}" stroke-width="1"/>' for x in (-7, 7)]
    elif kind == "chick":
        h.append(f'<path d="M-2 -52 q2 -8 4 0 q3 -6 3 1" stroke="{d}" stroke-width="2" fill="none" '
                 f'stroke-linecap="round"/>')
    h.append(f'<circle cx="0" cy="-38" r="14" fill="{c}" stroke="{d}" stroke-width="1"/>')
    ey = -50 if kind == "frog" else -39
    for x in (-5, 5) if kind != "frog" else (-7, 7):
        h.append(f'<ellipse cx="{x}" cy="{ey}" rx="1.9" ry="2.2" fill="{EYE}">'
                 f'{rep("ry", "2.2;2.2;0.3;2.2;2.2", 4, begin, extra=kt(0, .9, .93, .96, 1))}</ellipse>')
    h += [f'<ellipse cx="{x}" cy="-33" rx="3" ry="1.8" fill="{BLUSH}" opacity=".55"/>' for x in (-9, 9)]
    if kind == "bear" or kind == "pink":
        h.append(f'<ellipse cx="0" cy="-34" rx="4.5" ry="3.2" fill="#f1dcc6"/><circle cx="0" cy="-35" r="1.3" fill="{EYE}"/>')
    elif kind == "chick":
        h.append('<path d="M-3 -35 L0 -31 L3 -35Z" fill="#ff8a3d"/>')
    elif kind == "cat":
        h.append(f'<path d="M-14 -35 h-7 M-14 -33 l-6 2 M14 -35 h7 M14 -33 l6 2" stroke="{d}" stroke-width=".8"/>')
    elif kind == "frog":
        h.append(f'<path d="M-5 -33 Q0 -29 5 -33" stroke="{d}" stroke-width="1.4" fill="none"/>')
    else:
        h.append(f'<path d="M-2.5 -33 Q0 -31 2.5 -33" stroke="{EYE}" stroke-width="1" fill="none"/>')
    head = "".join(h)
    if head_bob:
        head = f'<g>{head}{move("-8 0 -26;8 0 -26;-8 0 -26", 0.9, begin, kind="rotate")}</g>'
    inner = (f'<g>{"".join(body)}{head}{prop}'
             f'{move("0 0;0 -2;0 0", step, begin)}</g>')
    return f'<g transform="scale({s})">{"".join(b)}{inner}</g>'


def walker(svg_toy, x0, x1, y, dur, begin=0.0, flip=False, hop=0):
    inner = svg_toy
    if hop:
        inner = f'<g>{inner}{move(f"0 0;0 {-hop};0 0", 0.6, begin)}</g>'
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    return (f'<g>{inner}<animateTransform attributeName="transform" type="translate" '
            f'values="{x0} {y};{x1} {y}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>')


def yarn(r, col="#ff8fab", dk="#c25a78", spin=0):
    g = (f'<circle r="{r}" fill="{col}"/>'
         f'<path d="M{-r * .8:.1f} {-r * .3:.1f} Q0 {-r * 1.1:.1f} {r * .8:.1f} {-r * .3:.1f}" stroke="{dk}" stroke-width="1.5" fill="none"/>'
         f'<path d="M{-r * .9:.1f} {r * .2:.1f} Q0 {-r * .5:.1f} {r * .9:.1f} {r * .2:.1f}" stroke="{dk}" stroke-width="1.5" fill="none"/>'
         f'<path d="M{-r * .6:.1f} {r * .7:.1f} Q0 {r * .1:.1f} {r * .6:.1f} {r * .7:.1f}" stroke="{dk}" stroke-width="1.5" fill="none"/>')
    if spin:
        g = f'<g>{g}{move("0;360", spin, kind="rotate")}</g>'
    return g


def cloud(x, y, s, col, dur, begin=0):
    c = (f'<g transform="scale({s})"><ellipse cx="0" cy="0" rx="26" ry="12" fill="{col}"/>'
         f'<circle cx="-10" cy="-8" r="11" fill="{col}"/><circle cx="8" cy="-11" r="14" fill="{col}"/></g>')
    return (f'<g opacity=".9">{c}<animateTransform attributeName="transform" type="translate" '
            f'values="{x} {y};{x + 960} {y}" dur="{dur}s" begin="{-begin}s" repeatCount="indefinite"/></g>')


# ======================================================================= hero scene
def hero(t):
    W, H = 900, 330
    k = SKY[mode(t)]
    dark = mode(t) == "dark"
    rnd = random.Random(3)
    b = [f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{k["sky1"]}"/>'
         f'<stop offset="1" stop-color="{k["sky2"]}"/></linearGradient>'
         f'<clipPath id="r"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>'
         f'<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="url(#sky)"/>']
    if dark:
        for i in range(40):
            x, y, r = rnd.uniform(10, W - 10), rnd.uniform(8, 190), rnd.uniform(.6, 1.6)
            b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff">'
                     f'{rep("opacity", "1;.15;1", round(rnd.uniform(1.5, 4), 1), round(rnd.uniform(0, 3), 1))}</circle>')
        b.append('<circle cx="560" cy="62" r="26" fill="#f4ecd2"/><circle cx="572" cy="54" r="24" fill="#16203a"/>')
        # shooting star
        b.append('<g opacity="0"><line x1="0" y1="0" x2="-60" y2="-18" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'
                 + move("760 30;520 102", 9, 2, extra=f'calcMode="spline" {kt(0, 1)} keySplines=".3 0 .7 1"')
                 + rep("opacity", "0;1;0;0", 9, 2, extra=kt(0, .04, .1, 1)) + '</g>')
    else:
        rays = "".join(f'<line x1="{38 * math.cos(math.radians(a)):.1f}" y1="{38 * math.sin(math.radians(a)):.1f}" '
                       f'x2="{48 * math.cos(math.radians(a)):.1f}" y2="{48 * math.sin(math.radians(a)):.1f}" '
                       f'stroke="#ffb547" stroke-width="4" stroke-linecap="round"/>' for a in range(0, 360, 30))
        b.append(f'<g transform="translate(560 66)"><g>{rays}{move("0;360", 30, kind="rotate")}</g>'
                 f'<circle r="28" fill="#ffc94d"/><circle cx="-9" cy="-3" r="2.5" fill="{EYE}"/>'
                 f'<circle cx="9" cy="-3" r="2.5" fill="{EYE}"/><path d="M-7 7 Q0 13 7 7" stroke="{EYE}" '
                 f'stroke-width="2" fill="none" stroke-linecap="round"/></g>')
    for x, y, s, dur, bg in ((-100, 60, 1.0, 70, 0), (-100, 120, 0.7, 90, 40), (-100, 40, 0.8, 80, 55)):
        b.append(cloud(x, y, s, k["cloud"], dur, bg))
    # title
    b += [f'<text x="40" y="62" fill="{k["sub"]}" font-size="20">hey, i\'m</text>',
          f'<text x="36" y="124" fill="{k["text"]}" font-size="60" font-weight="800" letter-spacing="-2">pavel ivanov</text>',
          f'<text x="40" y="160" fill="{k["sub"]}" font-size="19">i ship ai products at '
          f'<tspan fill="{k["text"]}" font-weight="600">pyxl.ai</tspan> and crochet them toys in 3d</text>']
    # hills
    b.append(f'<path d="M0 250 Q160 205 330 238 T660 228 T900 222 V{H} H0Z" fill="{k["hill2"]}"/>')
    b.append(f'<path d="M0 268 Q220 240 450 262 T900 255 V{H} H0Z" fill="{k["hill"]}"/>')
    for row in range(3):  # knitted ground: rows of little v stitches
        y = 286 + row * 14
        b.append(f'<path d="' + " ".join(f"M{x} {y} l5 7 l5 -7" for x in range(4 + row * 5, W, 14))
                 + f'" stroke="{k["stitch"]}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".8"/>')
    # tree (a pompom tree)
    b.append(f'<g transform="translate(110 262)"><rect x="-4" y="-40" width="8" height="40" rx="3" fill="{k["sign"]}"/>'
             f'<g transform="translate(0 -60)"><g>{yarn(26, "#63b36b", "#3f8a4a")}<circle cx="-10" cy="-6" r="3" fill="#ff8fab"/>'
             f'<circle cx="9" cy="5" r="3" fill="#ff8fab"/><circle cx="4" cy="-14" r="3" fill="#ffd85e"/>'
             f'{move("-3 0 26;3 0 26;-3 0 26", 4, kind="rotate")}</g></g></g>')
    # house with pyxl sign + smoke
    hx, hy = 760, 250
    b.append(f'<g transform="translate({hx} {hy})">'
             f'<rect x="20" y="-92" width="14" height="30" fill="{k["roof"]}"/>'
             f'<rect x="-40" y="-60" width="80" height="62" rx="4" fill="{k["house"]}" stroke="{k["roof"]}" stroke-width="2"/>'
             f'<path d="M-50 -58 L0 -98 L50 -58Z" fill="{k["roof"]}" stroke-linejoin="round"/>'
             f'<rect x="-28" y="-44" width="20" height="18" rx="3" fill="{k["window"]}">'
             f'{rep("opacity", "1;.6;1", 3) if dark else ""}</rect>'
             f'<rect x="8" y="-30" width="18" height="32" rx="3" fill="{k["roof"]}"/>'
             f'<circle cx="22" cy="-14" r="1.6" fill="{k["window"]}"/>'
             f'<rect x="-24" y="-82" width="48" height="14" rx="3" fill="{k["house"]}" stroke="{k["roof"]}"/>'
             f'<text x="0" y="-71.5" fill="{k["roof"]}" font-size="9.5" font-weight="700" text-anchor="middle" '
             f'class="m">pyxl.ai</text>')
    for i in range(3):
        b.append(f'<circle cx="27" cy="-96" r="5" fill="{k["cloud"]}" opacity="0">'
                 f'<animate attributeName="cy" values="-96;-140" dur="3s" begin="{i}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="cx" values="27;40" dur="3s" begin="{i}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="r" values="4;11" dur="3s" begin="{i}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;.8;0" dur="3s" begin="{i}s" repeatCount="indefinite"/></circle>')
    b.append('</g>')
    # signpost to the three products
    sx, sy = 520, 262
    b.append(f'<g transform="translate({sx} {sy})"><rect x="-3" y="-78" width="6" height="78" rx="2" fill="{k["sign"]}"/>')
    for i, (name, right) in enumerate((("loresquare", True), ("amigurumi.ai", False), ("crocheting.ai", True))):
        y = -74 + i * 22
        w = 14 + len(name) * 6.6
        if right:
            pth = f"M3 {y} h{w} l8 8 l-8 8 h-{w}Z"
            tx = 10
        else:
            pth = f"M0 {y} h-{w} l-8 8 l8 8 h{w}Z"
            tx = -w + 2
        b.append(f'<g><path d="{pth}" fill="{k["house"]}" stroke="{k["sign"]}" stroke-width="1.5"/>'
                 f'<text x="{tx}" y="{y + 11.5}" fill="{k["text"]}" font-size="10" class="m">{name}</text>'
                 f'{move(f"{-2 if right else 2} 0 {y + 8};{2 if right else -2} 0 {y + 8};{-2 if right else 2} 0 {y + 8}", 3 + i * .7, kind="rotate")}</g>')
    b.append('</g>')
    # the walkers
    dur = 22
    b.append(walker(toy("bear", 1.0, prop=f'<g transform="translate(16 -20)">{yarn(7, spin=2)}</g>'),
                    -60, 960, 292, dur, 0))
    b.append(walker(toy("bunny", 0.95, step=0.6), 960, -60, 300, 26, -6, flip=True, hop=10))
    # cat chasing a rolling yarn ball that unwinds
    b.append(walker(f'<g transform="translate(36 -9)">{yarn(9, spin=1.2)}</g>' + toy("cat", 0.95, step=0.4),
                    -260, 960, 304, 18, -9))
    b.append(walker(toy("chick", 0.8, step=0.35), -40, 960, 296, 30, -18))
    # frog sits on the hill and waves at everyone
    b.append(f'<g transform="translate(300 258)">{toy("frog", 0.9, legs=True, wave=True, step=2.0)}</g>')
    b.append('</g>')
    return doc(W, H, "".join(b), "animated scene: crochet toys walk past. hey, i'm pavel ivanov. "
                                  "i ship ai products at pyxl.ai: loresquare, amigurumi.ai, crocheting.ai")


# ======================================================================= repo stages
# Each stage draws a tiny scene in a 150x130 box whose ground line is y=118.

def ground(t):
    return f'<path d="M0 118 h150" stroke="{t["line"]}" stroke-width="2" stroke-dasharray="3 4"/>'


def st_amikit(t):
    # a bear gets crocheted row by row from the bottom up while the hook works
    dur = 6
    kts = kt(0, .7, .95, 1)
    hook = ('<line x1="0" y1="0" x2="26" y2="-26" stroke="#9aa6b8" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M0 0 q-4 2 -3 -4" stroke="#9aa6b8" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return (ground(t) + '<defs><clipPath id="grow"><rect x="0" y="118" width="150" height="0">'
            f'<animate attributeName="y" values="118;54;54;118" dur="{dur}s" {kts} repeatCount="indefinite"/>'
            f'<animate attributeName="height" values="0;64;64;0" dur="{dur}s" {kts} repeatCount="indefinite"/>'
            '</rect></clipPath></defs>'
            f'<g clip-path="url(#grow)"><g transform="translate(62 118)">{toy("bear", 1.1, legs=False, step=1.2)}</g></g>'
            f'<g>{hook}{move("88 116;74 108;88 100;74 92;88 84;74 76;88 68;74 60;96 58;96 58;88 116", dur, extra=kt(0, .07, .14, .21, .28, .35, .42, .5, .7, .95, 1))}</g>'
            f'<g transform="translate(128 108)">{yarn(8, "#c99a6b", "#a07650", 3)}</g>')


def st_video(t):
    # a cat director claps the board while film frames roll by
    film = "".join(f'<rect x="{i * 24}" y="0" width="20" height="16" rx="2" fill="{t["faint"]}" stroke="{t["line"]}"/>'
                   for i in range(12))
    return (ground(t) + f'<g><g>{film}{move("0 14;-96 14", 3)}</g></g>'
            f'<rect x="0" y="8" width="150" height="28" fill="none"/>'
            f'<g transform="translate(58 118)">{toy("cat", 1.05, legs=False, step=0.8)}</g>'
            f'<g transform="translate(96 100)"><rect x="0" y="0" width="32" height="18" rx="2" fill="#2a2230"/>'
            f'<path d="M4 4 h24 M4 9 h16" stroke="#fff" stroke-width="1.5" opacity=".6"/>'
            f'<g><rect x="0" y="-7" width="32" height="6" rx="1" fill="#fff"/>'
            f'<path d="M4 -7 l4 6 M12 -7 l4 6 M20 -7 l4 6" stroke="#2a2230" stroke-width="2"/>'
            f'{move("0 0 -1;-28 0 -1;0 0 -1;0 0 -1", 1.6, extra=kt(0, .15, .3, 1))}</g></g>'
            f'<text x="110" y="78" fill="{t["accent"]}" font-size="11" font-weight="700" class="m" opacity="0">'
            f'action!{rep("opacity", "0;0;1;0", 1.6, extra=kt(0, .25, .35, 1))}</text>')


def st_synth(t):
    # a bunny in headphones nods to the beat, notes float up
    bars = ""
    for i in range(7):
        hs = [6 + ((i * 7 + j * 5) % 17) for j in range(4)]
        vals = ";".join(str(h) for h in hs + hs[:1])
        ys = ";".join(str(118 - h) for h in hs + hs[:1])
        bars += (f'<rect x="{96 + i * 7}" y="110" width="5" height="8" rx="1.5" fill="{t["accent"]}">'
                 f'{rep("height", vals, 1.2, -i * .1)}{rep("y", ys, 1.2, -i * .1)}</rect>')
    phones = ('<path d="M-15 -40 Q0 -60 15 -40" stroke="#2a2230" stroke-width="3" fill="none"/>'
              '<rect x="-19" y="-44" width="7" height="12" rx="3" fill="#ff8fab"/>'
              '<rect x="12" y="-44" width="7" height="12" rx="3" fill="#ff8fab"/>')
    notes = "".join(
        f'<text x="{50 + i * 18}" y="60" fill="{t["accent"]}" font-size="16" opacity="0">{"♪♫♪"[i]}'
        f'{rep("y", "70;20", 2.4, i * .8)}{rep("opacity", "0;1;0", 2.4, i * .8)}</text>' for i in range(3))
    bunny = toy("bunny", 1.0, step=0.6, head_bob=True, prop="")
    return (ground(t) + bars + notes +
            f'<g transform="translate(50 118)"><g>{bunny}<g transform="translate(0 0)">{phones}'
            f'{move("-8 0 -26;8 0 -26;-8 0 -26", 0.9, kind="rotate")}</g></g></g>')


def st_nexora(t):
    # a frog reads a book; ideas pop up and link into a small graph
    pts = [(96, 40), (124, 28), (138, 58), (110, 70), (84, 64)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4)]
    g = "".join(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{t["line"]}" '
                f'stroke-width="1.5"/>' for a, b in edges)
    g += "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{t["mute"]}">'
                 f'{rep("fill", t["mute"] + ";" + t["accent"] + ";" + t["mute"], 2.5, i * .5)}</circle>'
                 for i, (x, y) in enumerate(pts))
    path = "M{} {} ".format(*pts[0]) + " ".join(f"L{x} {y}" for x, y in pts[1:4]) + " Z"
    g += f'<circle r="3" fill="{t["accent"]}"><animateMotion path="{path}" dur="2.5s" repeatCount="indefinite"/></circle>'
    book = ('<g transform="translate(0 -14)"><path d="M-14 0 L0 3 L14 0 L14 -14 L0 -11 L-14 -14Z" fill="#fff" '
            'stroke="#8a94a3"/><path d="M0 3 V-11" stroke="#8a94a3"/></g>')
    bulb = (f'<g transform="translate(46 56)"><circle r="7" fill="#ffd36b">{rep("opacity", ".3;1;.3", 2)}</circle>'
            f'<rect x="-3" y="6" width="6" height="4" fill="#8a94a3"/></g>')
    return ground(t) + g + bulb + f'<g transform="translate(40 118)">{toy("frog", 1.0, legs=False, prop=book, step=1.5)}</g>'


def st_voice(t):
    # a chick sings; sound waves ripple out and a voice line draws itself
    waves = "".join(f'<path d="M0 -12 Q8 0 0 12" stroke="{t["accent"]}" stroke-width="2" fill="none" opacity="0">'
                    f'{move(f"0 0;30 0", 1.5, i * .5)}{rep("opacity", "0;1;0", 1.5, i * .5)}</path>' for i in range(3))
    line = "M0 0 " + " ".join(f"L{x} {round(math.sin(x / 5) * (8 if 30 < x < 90 else 3), 1)}" for x in range(2, 122, 3))
    return (ground(t) + f'<g transform="translate(60 78)">{waves}</g>'
            f'<g transform="translate(16 28)"><path d="{line}" stroke="{t["mute"]}" stroke-width="1.5" fill="none" '
            f'stroke-dasharray="400" stroke-dashoffset="400">{rep("stroke-dashoffset", "400;0;0", 3, extra=kt(0, .7, 1))}</path></g>'
            f'<g transform="translate(46 118)">{toy("chick", 1.05, legs=False, step=0.4)}</g>'
            f'<g transform="translate(46 118) scale(1.05)"><ellipse cx="0" cy="-32" rx="3" ry="1.5" fill="#ff8a3d">'
            f'{rep("ry", "1;3.5;1", 0.4)}</ellipse></g>')


def st_kvarta(t):
    # a bear sips a coffee, steam curls up
    cup = ('<g transform="translate(16 -20)"><path d="M-7 -8 h14 l-2 12 h-10Z" fill="#fff" stroke="#8a94a3"/>'
           '<path d="M7 -5 q5 0 4 4 q-1 3 -5 2" stroke="#8a94a3" fill="none"/></g>')
    steam = "".join(f'<path d="M{100 + i * 10} 96 q-5 -8 0 -16 q5 -8 0 -16" stroke="{t["mute"]}" stroke-width="2" '
                    f'fill="none" stroke-linecap="round" opacity="0">{move("0 0;0 -14", 2.4, i * .8)}'
                    f'{rep("opacity", "0;.9;0", 2.4, i * .8)}</path>' for i in range(3))
    big = ('<g transform="translate(110 100)"><path d="M-14 -8 h28 l-3 22 h-22Z" fill="#c25a78"/>'
           '<path d="M14 -2 q9 0 7 7 q-2 5 -9 3" stroke="#c25a78" stroke-width="3" fill="none"/>'
           '<ellipse cx="0" cy="-8" rx="14" ry="3" fill="#6b4226"/></g>')
    return (ground(t) + steam + big +
            f'<g transform="translate(46 118)">{toy("bear", 1.05, legs=False, prop=cup, step=1.4)}</g>'
            f'<text x="108" y="38" fill="{t["mute"]}" font-size="11" class="m" text-anchor="middle">97/100</text>')


def st_theory(t):
    # a cat weighs a theory: the scales tip back and forth
    beam = (f'<g><line x1="-34" y1="0" x2="34" y2="0" stroke="{t["mute"]}" stroke-width="3" stroke-linecap="round"/>'
            f'<g><line x1="-34" y1="0" x2="-34" y2="14" stroke="{t["mute"]}"/><path d="M-46 14 h24 l-4 6 h-16Z" fill="{t["good"]}"/>'
            f'<text x="-34" y="10" fill="{t["good"]}" font-size="9" text-anchor="middle" class="m">for</text></g>'
            f'<g><line x1="34" y1="0" x2="34" y2="14" stroke="{t["mute"]}"/><path d="M22 14 h24 l-4 6 h-16Z" fill="{t["accent"]}"/>'
            f'<text x="34" y="10" fill="{t["accent"]}" font-size="9" text-anchor="middle" class="m">vs</text></g>'
            f'{move("-12;12;-12", 3, kind="rotate")}</g>')
    return (ground(t) + f'<g transform="translate(104 64)"><rect x="-2" y="0" width="4" height="54" fill="{t["mute"]}"/>'
            f'<path d="M-12 54 h24" stroke="{t["mute"]}" stroke-width="3"/>{beam}</g>'
            f'<g transform="translate(40 118)">{toy("cat", 1.0, legs=False, step=1.0, head_bob=True)}</g>')


def st_erudit(t):
    # letter tiles fall and spell a word; a pink bear cheers
    word = "WORD"
    tiles = ""
    for i, ch in enumerate(word):
        x = 70 + i * 19
        tiles += (f'<g><rect x="{x}" y="0" width="17" height="17" rx="3" fill="#ffe7a8" stroke="#d1a94a"/>'
                  f'<text x="{x + 8.5}" y="13" fill="#6b4c12" font-size="11" font-weight="700" text-anchor="middle" '
                  f'class="m">{ch}</text>{move("0 -30;0 -30;0 101;0 101;0 -30", 5, extra=kt(0, i * .08, i * .08 + .12, .9, 1))}</g>')
    return (ground(t) + tiles +
            f'<g transform="translate(36 118)">{toy("pink", 1.0, legs=False, wave=True, step=1.0)}</g>')


REPOS = [
    dict(slug="amikit", name="amikit", url="https://github.com/pasteteee/amikit", stage=st_amikit, status="engine",
         desc="describe a crochet toy as json, get a 3d model, renders and a pattern.", tags=["python", "3d"]),
    dict(slug="video-engine", name="video-engine", url="https://github.com/pasteteee/video-engine", stage=st_video,
         status="pipeline", desc="nine ai agents take a youtube video from research to upload.",
         tags=["python", "agents"]),
    dict(slug="synthviz", name="synthviz", url="https://github.com/pasteteee/synthviz", stage=st_synth,
         status="generative", desc="composes electronic tracks and renders music videos.", tags=["python", "audio"]),
    dict(slug="nexora", name="nexora", url="https://github.com/pasteteee/nexora", stage=st_nexora, status="team",
         desc="notebooks as a knowledge base with an ai helper that cites sources.", tags=["next.js", "pgvector"]),
    dict(slug="voicelab", name="voicelab", url="https://github.com/pasteteee/VoiceLab", stage=st_voice,
         status="desktop", desc="voice analysis app for windows, powered by praat.", tags=["c++17", "winapi"]),
    dict(slug="kvarta", name="kvarta", url="https://github.com/pasteteee/coffee-site", stage=st_kvarta,
         status="", desc="landing page for a coffee roastery, fast on every phone.", tags=["next.js", "supabase"]),
    dict(slug="theorydeck", name="theorydeck", url="https://github.com/pasteteee/theorydesk-project",
         stage=st_theory, status="", desc="weigh arguments for and against a theory.", tags=["react", "ts"]),
    dict(slug="erudit", name="erudit-game", url="https://github.com/pasteteee/erudit-game", stage=st_erudit,
         status="★ 3", desc="multiplayer word game: build words from a letter bank.", tags=["delphi"]),
]


def repo_card(t, p):
    W, H = 440, 170
    b = [frame(t, W, H, 14),
         f'<text x="22" y="38" fill="{t["ink"]}" font-size="18" font-weight="650">{esc(p["name"])}</text>']
    if p["status"]:
        b.append(f'<text x="22" y="58" fill="{t["accent"]}" font-size="11.5" class="m">{esc(p["status"])}</text>')
    y0 = 84 if p["status"] else 66
    for i, ln in enumerate(wrap(p["desc"], 31)):
        b.append(f'<text x="22" y="{y0 + i * 19}" fill="{t["mute"]}" font-size="13.5">{esc(ln)}</text>')
    x = 22
    for tag in p["tags"]:
        w, s = pill(t, x, H - 36, tag)
        b.append(s)
        x += w + 6
    b.append(f'<defs><clipPath id="stage"><rect x="0" y="0" width="150" height="130"/></clipPath></defs>'
             f'<g transform="translate({W - 170} 22)"><g clip-path="url(#stage)">{p["stage"](t)}</g></g>')
    return doc(W, H, "".join(b), f'{p["name"]}: {p["desc"]}')


# ======================================================================= footer
def footer(t):
    W, H = 900, 150
    k = SKY[mode(t)]
    b = [frame(t, W, H, 16)]
    # bunting made of yarn
    b.append(f'<path d="M20 18 Q450 46 880 18" stroke="{t["mute"]}" stroke-width="1.5" fill="none"/>')
    cols = ["#ff8fab", "#ffd85e", "#8fd17a", "#8ab4ff", "#ffb36b"]
    for i in range(17):
        x = 40 + i * 50
        y = 18 + 14 * (1 - ((x - 450) / 430) ** 2) - 0
        b.append(f'<g transform="translate({x} {y:.1f})"><g><path d="M-9 0 L9 0 L0 15Z" fill="{cols[i % 5]}"/>'
                 f'{move("-6;6;-6", 2 + (i % 3) * .4, i * .1, kind="rotate")}</g></g>')
    kinds = ["bear", "bunny", "cat", "frog", "chick", "pink"]
    for i, kd in enumerate(kinds):
        x = 330 + i * 48
        b.append(f'<g transform="translate({x} 134)"><g>{toy(kd, 0.9, legs=True, wave=True, step=0.8, begin=i * .15)}'
                 f'{move("0 0;0 -8;0 0;0 0", 2.4, i * .2, extra=kt(0, .15, .3, 1))}</g></g>')
    b.append(f'<text x="40" y="110" fill="{t["ink"]}" font-size="18" font-weight="650">thanks for stopping by</text>'
             f'<text x="40" y="132" fill="{t["mute"]}" font-size="13">the toys say hi too</text>')
    b.append(f'<text x="{W - 40}" y="132" fill="{t["mute"]}" font-size="12" text-anchor="end" class="m">'
             f'made with yarn &amp; svg</text>')
    return doc(W, H, "".join(b), "crochet toys waving goodbye. thanks for stopping by")
