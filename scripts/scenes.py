"""Little ink people who live on the profile README.

Every figure is a few round-capped lines; limbs swing with SMIL rotations,
so it plays on github.com without scripts. Light and dark versions.
"""
import math

from build_profile import THEMES, esc, doc, frame, pill, wrap, rep, move, kt

PAL = {
    "dark": dict(ink="#e6edf3", mute="#8b949e", fig="#c9d6ea", line="#30363d", card="#161b22", paper="#0d1117",
                 accent="#7aa2f7"),
    "light": dict(ink="#1f2328", mute="#656d76", fig="#2b3a55", line="#d0d7de", card="#f6f8fa", paper="#ffffff",
                  accent="#3d63dd"),
}


def mode(t):
    return "dark" if t["card"] == THEMES["dark"]["card"] else "light"


# ======================================================================= the figure
def limb(px, py, ln, a, c, dur=0.8, begin=0.0, w=3.2, kts=None):
    """A line hanging from (px, py); a is an angle or a list of angles to swing through."""
    line = f'<line x1="0" y1="0" x2="0" y2="{ln}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    if isinstance(a, (list, tuple)):
        vals = ";".join(str(v) for v in a)
        extra = f'keyTimes="{kts}"' if kts else ""
        inner = (f'<g>{line}<animateTransform attributeName="transform" type="rotate" values="{vals}" '
                 f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite" {extra}/></g>')
    else:
        inner = f'<g transform="rotate({a})">{line}</g>'
    return f'<g transform="translate({px} {py})">{inner}</g>'


def person(c, la=20, ra=-20, ll=8, rl=-8, dur=0.8, begin=0.0, bob=0, prop="", head="", kts=None, s=1.0):
    """Standing figure with feet at (0, 0). Negative angles point forward (to the right)."""
    b = [limb(0, -20, 20, ll, c, dur, begin, kts=kts), limb(0, -20, 20, rl, c, dur, begin, kts=kts),
         f'<line x1="0" y1="-20" x2="0" y2="-36" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/>',
         limb(0, -34, 15, la, c, dur, begin, w=2.8, kts=kts), limb(0, -34, 15, ra, c, dur, begin, w=2.8, kts=kts),
         f'<circle cx="0" cy="-44" r="6" fill="{c}"/>', head, prop]
    g = "".join(b)
    if bob:
        g = f'<g>{g}{move(f"0 0;0 {-bob};0 0", dur / 2, begin)}</g>'
    return f'<g transform="scale({s})">{g}</g>' if s != 1 else g


def walking(c, dur=0.8, begin=0.0, prop="", s=1.0, arms=True):
    sw = [26, -26, 26]
    return person(c, la=sw if arms else 10, ra=[-v for v in sw] if arms else -10, ll=[-v for v in sw],
                  rl=sw, dur=dur, begin=begin, bob=1.5, prop=prop, s=s)


def sitting(c, la=-50, ra=-70, dur=0.6, begin=0.0, prop="", kts=None):
    """Sitting on a ledge: hips at (0, 0), shins hang over the edge."""
    return (f'<path d="M0 0 L12 0 L13 15" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" '
            f'stroke-linejoin="round"/><path d="M0 0 L10 1 L9 16" fill="none" stroke="{c}" stroke-width="3.2" '
            f'stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>'
            f'<line x1="0" y1="0" x2="-2" y2="-16" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/>'
            + limb(-1.5, -14, 14, la, c, dur, begin, w=2.8, kts=kts) + limb(-1.5, -14, 14, ra, c, dur, begin, w=2.8, kts=kts)
            + f'<circle cx="-2" cy="-24" r="6" fill="{c}"/>' + prop)


def travel(inner, x0, x1, y, dur, begin=0.0, kts=None, vals=None, flip=False):
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner}</g>'
    v = vals or f"{x0} {y};{x1} {y}"
    extra = f'keyTimes="{kts}"' if kts else ""
    return (f'<g>{inner}<animateTransform attributeName="transform" type="translate" values="{v}" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite" {extra}/></g>')


def shown(inner, values, kts, dur, begin=0.0):
    return (f'<g opacity="0">{inner}<animate attributeName="opacity" values="{values}" keyTimes="{kts}" '
            f'calcMode="discrete" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>')


# ======================================================================= shared bits
M = 60  # space above every card frame, where the figures stand and sit


def card_frame(t, W, H):
    return (f'<rect x="1" y="{M}" width="{W - 2}" height="{H - M - 2}" rx="12" fill="{t["card"]}" '
            f'stroke="{t["line"]}" stroke-width="1.5"/>')


def card_text(t, pr, x, chars, size=13, title=18, title_txt=True):
    b = []
    if title_txt:
        b.append(f'<text x="{x}" y="{M + 38}" fill="{t["ink"]}" font-size="{title}" font-weight="650">{esc(pr["name"])}</text>')
    for i, ln in enumerate(wrap(pr["desc"], chars)):
        b.append(f'<text x="{x}" y="{M + 38 + title * .6 + 14 + i * (size + 6)}" fill="{t["mute"]}" font-size="{size}">{esc(ln)}</text>')
    return b


def tags(t, pr, x, y):
    b = []
    for tag in pr["tags"]:
        tw, s = pill(t, x, y, tag)
        b.append(s)
        x += tw + 6
    return b


def sphere(p, cx, cy, R, dur=14):
    out = [f'<g transform="translate({cx} {cy})"><circle r="{R}" fill="none" stroke="{p["accent"]}" stroke-width="1.6"/>']
    for k in range(1, 7):
        y = R * math.cos(math.pi * k / 7)
        rx = math.sqrt(max(R * R - y * y, 0))
        out.append(f'<ellipse cy="{y:.1f}" rx="{rx:.1f}" ry="{rx * .18:.1f}" fill="none" stroke="{p["accent"]}" '
                   f'stroke-width=".9" opacity=".55" stroke-dasharray="3 3"/>')
    half = dur / 2
    for j in range(8):
        out.append(f'<ellipse rx="{R}" ry="{R}" fill="none" stroke="{p["accent"]}" stroke-width="1">'
                   f'<animate attributeName="rx" values="{R};0;{R}" dur="{half}s" begin="{-half * j / 8:.2f}s" '
                   f'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines=".37 0 .63 1;.37 0 .63 1"/>'
                   f'<animate attributeName="opacity" values=".2;.9;.2" dur="{half}s" begin="{-half * j / 8:.2f}s" '
                   f'repeatCount="indefinite"/></ellipse>')
    out.append('</g>')
    return "".join(out)


# ======================================================================= header
ABOUT = ["i build ai web apps, 3d tools and things that make music.",
         "software engineering student in minsk. off-screen: guitar and philosophy."]
NOW = "learning to lead projects"


def header(t):
    W, H = 900, 310
    p = PAL[mode(t)]
    c = p["fig"]
    BY, FS, NW = 128, 74, 452
    b = [f'<text x="4" y="34" fill="{p["mute"]}" font-size="20">hey, i\'m</text>',
         f'<text x="0" y="{BY}" fill="{p["ink"]}" font-size="{FS}" font-weight="700" letter-spacing="-2" '
         f'textLength="{NW}" lengthAdjust="spacing">pavel ivanov</text>']
    # a painter climbs a ladder at the end of the name and paints a big full stop
    D = 9
    dx, dy = NW + 16, BY - 7
    b.append(f'<circle cx="{dx}" cy="{dy}" r="0" fill="{p["accent"]}">'
             f'<animate attributeName="r" values="0;0;9;9;0" dur="{D}s" {kt(0, .38, .5, .92, 1)} repeatCount="indefinite"/></circle>')
    lx0, lx1, ly1 = NW + 74, NW + 34, BY - 58
    rungs = "".join(f'<line x1="{lx0 + (lx1 - lx0) * k / 6 - 6:.1f}" y1="{BY - (BY - ly1) * k / 6:.1f}" '
                    f'x2="{lx0 + (lx1 - lx0) * k / 6 + 6:.1f}" y2="{BY - (BY - ly1) * k / 6:.1f}" stroke="{p["mute"]}" stroke-width="1.6"/>'
                    for k in range(1, 6))
    b.append(f'<line x1="{lx0 - 7}" y1="{BY}" x2="{lx1 - 7}" y2="{ly1}" stroke="{p["mute"]}" stroke-width="2"/>'
             f'<line x1="{lx0 + 7}" y1="{BY}" x2="{lx1 + 7}" y2="{ly1}" stroke="{p["mute"]}" stroke-width="2"/>{rungs}')
    brush = f'<g transform="rotate(35)"><line x1="0" y1="-34" x2="0" y2="-12" stroke="{p["mute"]}" stroke-width="2"/><rect x="-3" y="-12" width="6" height="8" rx="2" fill="{p["accent"]}"/></g>'
    climber = person(c, la=[-60, -40, -60], ra=[-120, -100, -120], ll=[-20, 20, -20], rl=[20, -20, 20], dur=.7, s=.85,
                     prop=f'<g transform="translate(-4 4)">{brush}</g>')
    b.append(travel(f'<g transform="scale(-1 1)">{climber}</g>', 0, 0, 0, D,
                    vals=f"{lx0 + 14} {BY};{lx0 + 14} {BY};{lx1 + 2} {ly1 + 22};{lx1 + 2} {ly1 + 22};{lx0 + 14} {BY}",
                    kts="0;0.1;0.4;0.85;1"))
    # someone sits on top of the "p", reading
    book = (f'<g transform="translate(9 -20)"><path d="M0 0 L7 -3 L14 0 L14 9 L7 6 L0 9Z" fill="{p["paper"]}" '
            f'stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M7 -3 L10 -2" stroke="{c}" stroke-width="1.2">{rep("opacity", "0;0;1;0", 4, extra=kt(0, .8, .9, 1))}</path></g>')
    b.append(f'<g transform="translate(16 {BY - 40})">{sitting(c, la=-75, ra=-55, prop=book)}</g>')
    # about
    for i, ln in enumerate(ABOUT):
        b.append(f'<text x="4" y="{186 + i * 26}" fill="{p["mute"]}" font-size="17">{esc(ln)}</text>')
    # a "now" sign hangs from the top and sways; someone sits on it
    sx0, sx1, sy = 650, 880, 74
    sign = (f'<line x1="{sx0 + 20}" y1="0" x2="{sx0 + 20}" y2="{sy}" stroke="{p["mute"]}" stroke-width="1.4"/>'
            f'<line x1="{sx1 - 20}" y1="0" x2="{sx1 - 20}" y2="{sy}" stroke="{p["mute"]}" stroke-width="1.4"/>'
            f'<rect x="{sx0}" y="{sy}" width="{sx1 - sx0}" height="56" rx="10" fill="{p["paper"]}" stroke="{p["line"]}" stroke-width="1.5"/>'
            f'<text x="{sx0 + 18}" y="{sy + 22}" fill="{p["accent"]}" font-size="11" class="m">now</text>'
            f'<text x="{sx0 + 18}" y="{sy + 42}" fill="{p["ink"]}" font-size="15">{esc(NOW)}</text>'
            f'<g transform="translate({sx1 - 40} {sy})">{sitting(c, la=-30, ra=20)}</g>')
    b.append(f'<g>{sign}{move(f"-2 {(sx0 + sx1) / 2} 0;2 {(sx0 + sx1) / 2} 0;-2 {(sx0 + sx1) / 2} 0", 4.5, extra=chr(32) + "calcMode=\"spline\" keyTimes=\"0;0.5;1\" keySplines=\".45 0 .55 1;.45 0 .55 1\"")}</g>')
    # pencil walker draws the divider
    gy, D2 = 288, 16
    b.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="{p["line"]}" stroke-width="2" stroke-linecap="round" '
             f'stroke-dasharray="{W}" stroke-dashoffset="{W}">'
             f'{rep("stroke-dashoffset", f"{W};{W};0;0;{W}", D2, extra=kt(0, .02, .55, .97, 1))}</line>')
    pencil = (f'<g transform="translate(9 -22) rotate(-28)"><rect x="-2" y="0" width="4" height="22" rx="1" fill="{p["accent"]}"/>'
              f'<path d="M-2 22 L0 27 L2 22Z" fill="{c}"/></g>')
    drawer = person(c, la=[26, -26, 26], ra=-35, ll=[-26, 26, -26], rl=[26, -26, 26], dur=.8, bob=1.5, prop=pencil, s=.85)
    b.append(travel(drawer, 0, 0, gy, D2, vals=f"-30 {gy};-30 {gy};{W + 30} {gy};{W + 30} {gy}", kts="0;0.02;0.6;1"))
    return doc(W, H, "".join(b), "hey, i'm pavel ivanov. " + " ".join(ABOUT) + " now: " + NOW)


# ======================================================================= project cards
def c_amikit(t, pr):
    W, H = 900, 300
    p = PAL[mode(t)]
    c = p["fig"]
    b = [card_frame(t, W, H)] + card_text(t, pr, 30, 46, 15, 26) + tags(t, pr, 30, H - 44)
    cx, cy = 640, M + 120
    b.append(sphere(p, cx, cy, 78))
    rounds = ["R1: 6 sc", "R2: inc ×6", "R3: (sc, inc) ×6", "R4–9: 24 sc"]
    for i, r in enumerate(rounds):
        vis = ";".join("1" if j == i else "0" for j in range(4))
        b.append(shown(f'<text x="{cx}" y="{H - 18}" fill="{p["mute"]}" font-size="12" class="m" text-anchor="middle">{r}</text>',
                       vis, "0;0.25;0.5;0.75", 6))
    # knitter sits on the top border and feeds yarn into the sphere
    kx = 800
    yarnball = (f'<g transform="translate(16 -14)"><circle r="7" fill="none" stroke="{p["accent"]}" stroke-width="2"/>'
                f'<path d="M-5 -3 Q0 3 5 -4" stroke="{p["accent"]}" stroke-width="1.4" fill="none"/></g>')
    b.append(f'<g transform="translate({kx} {M})">{sitting(c, la=[-70, -45, -70], ra=[-45, -70, -45], dur=.5, prop=yarnball)}</g>')
    b.append(f'<path d="M{kx + 16} {M - 8} C{kx + 20} {M + 40} {cx + 120} {cy - 70} {cx + 50} {cy - 58}" fill="none" '
             f'stroke="{p["accent"]}" stroke-width="1.4" stroke-dasharray="4 4">{rep("stroke-dashoffset", "0;-16", .8)}</path>')
    # someone strolls along the top border
    b.append(travel(shown(walking(c, s=.9), "1;0", "0;0.92", 14), 0, 0, M, 14, vals=f"-30 {M};{kx - 40} {M}"))
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


def c_video(t, pr):
    W, H = 440, 280
    p = PAL[mode(t)]
    c = p["fig"]
    b = [card_frame(t, W, H)] + card_text(t, pr, 22, 30) + tags(t, pr, 22, H - 38)
    vx0, vy0, vx1, vy1 = 250, M + 70, 420, M + 196
    corners = "".join(f'<path d="M{x} {y + dy * 12} V{y} H{x + dx * 16}" fill="none" stroke="{p["mute"]}" stroke-width="2"/>'
                      for x, y, dx, dy in ((vx0, vy0, 1, 1), (vx1, vy0, -1, 1), (vx0, vy1, 1, -1), (vx1, vy1, -1, -1)))
    b.append(f'<defs><clipPath id="vf"><rect x="{vx0}" y="{vy0}" width="{vx1 - vx0}" height="{vy1 - vy0}"/></clipPath></defs>' + corners)
    b.append(f'<g transform="translate({vx0 + 12} {vy0 + 16})"><circle r="3.5" fill="#f85149">{rep("opacity", "1;0;1", 1.2)}</circle>'
             f'<text x="8" y="4" fill="{p["mute"]}" font-size="10" class="m">rec</text></g>')
    b.append(f'<g clip-path="url(#vf)">{travel(walking(c, s=.9), vx0 - 20, vx1 + 20, vy1 - 10, 5)}</g>')
    cam = (f'<g transform="translate(14 -30)"><rect x="-8" y="-8" width="18" height="12" rx="3" fill="{c}"/>'
           f'<path d="M10 -5 L16 -8 V3 L10 0Z" fill="{c}"/></g>')
    b.append(f'<g transform="translate(300 {M})">{person(c, la=-70, ra=-90, ll=8, rl=-8, prop=cam, s=.95)}</g>')
    b.append(f'<path d="M318 {M - 30} L{vx0 + 20} {vy0} M318 {M - 30} L{vx1} {vy0 + 10}" stroke="{p["accent"]}" '
             f'stroke-width="1" stroke-dasharray="3 4" opacity=".5"/>')
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


def c_synth(t, pr):
    W, H = 440, 280
    p = PAL[mode(t)]
    c = p["fig"]
    b = [card_frame(t, W, H)] + card_text(t, pr, 22, 30) + tags(t, pr, 22, H - 38)
    for i in range(14):
        hs = [8 + ((i * 7 + j * 11) % 40) for j in range(4)]
        x = 236 + i * 13
        b.append(f'<rect x="{x}" y="{H - 14 - hs[0]}" width="8" height="{hs[0]}" rx="2" fill="{p["accent"]}" opacity=".85">'
                 f'{rep("height", ";".join(map(str, hs + hs[:1])), 1.2, -i * .07)}'
                 f'{rep("y", ";".join(str(H - 14 - h) for h in hs + hs[:1]), 1.2, -i * .07)}</rect>')
    dancer = person(c, la=[150, 110, 150], ra=[-150, -110, -150], ll=[-20, 10, -20], rl=[20, -10, 20], dur=.6, bob=4)
    dj = person(c, la=[-120, -150, -120], ra=[-40, -60, -40], ll=6, rl=-6, dur=.6, bob=2)
    b.append(f'<g transform="translate(300 {M})">{dancer}</g><g transform="translate(380 {M})">{dj}</g>')
    b += [f'<text x="{250 + i * 30}" y="{M - 10}" fill="{p["mute"]}" font-size="14" opacity="0">♪'
          f'{rep("y", f"{M - 6};{M - 50}", 2.4, i * .8)}{rep("opacity", "0;1;0", 2.4, i * .8)}</text>' for i in range(3)]
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


def c_nexora(t, pr):
    W, H = 290, 280
    p = PAL[mode(t)]
    c = p["fig"]
    b = [card_frame(t, W, H)] + card_text(t, pr, 20, 26, 12.5, 17) + tags(t, pr, 20, H - 36)
    pts = [(150, H - 90), (196, H - 108), (228, H - 74), (180, H - 58)]
    for a, bb in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2)):
        b.append(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[bb][0]}" y2="{pts[bb][1]}" stroke="{p["line"]}" stroke-width="1.5"/>')
    for i, (x, y) in enumerate(pts):
        b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{t["card"]}" stroke="{p["accent"]}" stroke-width="2">'
                 f'{rep("r", "5;7;5", 2.4, i * .6)}</circle>')
    path = "M{} {} ".format(*pts[0]) + " ".join(f"L{x} {y}" for x, y in pts[1:]) + " Z"
    b.append(f'<circle r="3" fill="{p["accent"]}"><animateMotion path="{path}" dur="3s" repeatCount="indefinite"/></circle>')
    # someone hangs from the top border and swings
    hang = person(c, la=[160, 166, 160], ra=[200, 194, 200], ll=[-30, -14, -30], rl=[14, 30, 14], dur=2.4)
    b.append(f'<g transform="translate(250 {M})"><g><g transform="translate(0 49)">{hang}</g>'
             f'<animateTransform attributeName="transform" type="rotate" values="-14;14;-14" dur="2.4s" repeatCount="indefinite" '
             f'calcMode="spline" keyTimes="0;0.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/></g></g>')
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


def c_voice(t, pr):
    W, H = 290, 280
    p = PAL[mode(t)]
    c = p["fig"]
    b = [card_frame(t, W, H)] + card_text(t, pr, 20, 26, 12.5, 17) + tags(t, pr, 20, H - 36)
    x0, x1 = 96, 270

    def wave(amp, ph):
        return f"M{x0} {M} " + " ".join(f"L{x} {M + math.sin((x - x0) / 6 + ph) * amp * math.sin(math.pi * (x - x0) / (x1 - x0)):.1f}"
                                         for x in range(x0 + 3, x1 + 1, 3))
    frames = [wave(a, ph) for a, ph in ((1, 0), (9, 1), (4, 2), (12, 3), (1, 0))]
    b.append(f'<line x1="{x0}" y1="{M}" x2="{x1}" y2="{M}" stroke="{t["card"]}" stroke-width="4"/>')
    b.append(f'<path d="{frames[0]}" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-linejoin="round">'
             f'<animate attributeName="d" values="{";".join(frames)}" dur="2s" repeatCount="indefinite"/></path>')
    mic = f'<g transform="translate(14 -36)"><rect x="-3" y="-6" width="7" height="11" rx="3.5" fill="{c}"/></g>'
    b.append(f'<g transform="translate(60 {M})">{person(c, la=[-130, -150, -130], ra=-60, ll=8, rl=-8, dur=1, prop=mic)}</g>')
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


def c_kvarta(t, pr):
    W, H = 290, 280
    p = PAL[mode(t)]
    c = p["fig"]
    b = [card_frame(t, W, H)] + card_text(t, pr, 20, 26, 12.5, 17) + tags(t, pr, 20, H - 36)
    # lighthouse score ring fills to 97
    cx, cy, r = 230, H - 76, 28
    circ = 2 * math.pi * r
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{p["line"]}" stroke-width="5"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["good"]}" stroke-width="5" stroke-linecap="round" '
             f'transform="rotate(-90 {cx} {cy})" stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}">'
             f'{rep("stroke-dashoffset", f"{circ:.1f};{circ * .03:.1f};{circ * .03:.1f};{circ:.1f}", 5, extra=kt(0, .4, .9, 1))}</circle>'
             f'<text x="{cx}" y="{cy + 6}" fill="{p["ink"]}" font-size="17" font-weight="650" text-anchor="middle">97</text>')
    cup = (f'<g transform="translate(10 -16)"><path d="M-5 -8 h11 l-2 9 h-7Z" fill="{p["accent"]}"/>'
           + "".join(f'<path d="M{-2 + i * 4} -12 q-3 -5 0 -10" stroke="{p["mute"]}" stroke-width="1.4" fill="none" opacity="0">'
                     f'{move("0 0;0 -8", 2, i * .7)}{rep("opacity", "0;1;0", 2, i * .7)}</path>' for i in range(2)) + '</g>')
    b.append(f'<g transform="translate(200 {M})">{sitting(c, la=-30, ra=[-80, -110, -80], dur=2.5, prop=cup)}</g>')
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


def c_theory(t, pr):
    W, H = 440, 256
    p = PAL[mode(t)]
    c = p["fig"]
    fy = H - 16
    inner = [f'<rect x="1" y="{M}" width="{W - 2}" height="{fy - M}" rx="12" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>']
    inner += card_text(t, pr, 22, 38) + tags(t, pr, 22, fy - 38)
    a = person(c, la=12, ra=[-70, -100, -70], ll=6, rl=-6, dur=1, s=.9)
    bb = person(c, la=12, ra=[-90, -60, -90], ll=6, rl=-6, dur=1, begin=.5, s=.9)
    inner.append(f'<g transform="translate(40 {M})">{a}</g><g transform="translate({W - 40} {M}) scale(-1 1)">{bb}</g>')
    for x, txt, vis in ((60, "for", "1;0"), (W - 130, "against", "0;1")):
        w = 14 + len(txt) * 7
        inner.append(shown(f'<rect x="{x}" y="6" width="{w}" height="20" rx="10" fill="{t["card"]}" stroke="{p["mute"]}" stroke-width="1.4"/>'
                           f'<text x="{x + w / 2}" y="20" fill="{p["ink"]}" font-size="11" text-anchor="middle" class="m">{txt}</text>',
                           vis, "0;0.5", 4))
    b = [f'<path d="M{W / 2 - 14} {H} L{W / 2} {fy} L{W / 2 + 14} {H}Z" fill="{p["mute"]}"/>',
         f'<g>{"".join(inner)}<animateTransform attributeName="transform" type="rotate" '
         f'values="-2.2 {W / 2} {fy};2.2 {W / 2} {fy};-2.2 {W / 2} {fy}" dur="4s" repeatCount="indefinite" '
         f'calcMode="spline" keyTimes="0;0.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/></g>']
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


def c_erudit(t, pr):
    W, H = 440, 256
    p = PAL[mode(t)]
    c = p["fig"]
    b = [card_frame(t, W, H - 16)] + card_text(t, pr, 22, 38, title_txt=False) + tags(t, pr, 22, H - 54)
    D = 9
    word = "erudit-game"
    for i, ch in enumerate(word):
        x = 22 + i * 21
        t0 = .06 + i * .06
        tile = (f'<rect x="{x}" y="{M + 20}" width="19" height="22" rx="4" fill="{t["card"]}" stroke="{p["accent"]}" stroke-width="1.8"/>'
                f'<text x="{x + 9.5}" y="{M + 36}" fill="{p["ink"]}" font-size="13" font-weight="700" text-anchor="middle" class="m">{ch}</text>')
        b.append(f'<g opacity="0">{tile}'
                 f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{t0:.2f};{t0 + .01:.2f};0.95;1" dur="{D}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" values="0 -40;0 -40;0 0;0 0" '
                 f'keyTimes="0;{t0:.2f};{t0 + .04:.2f};1" dur="{D}s" repeatCount="indefinite"/></g>')
    bag = f'<rect x="6" y="-30" width="14" height="14" rx="3" fill="none" stroke="{p["accent"]}" stroke-width="1.8"/>'
    walker = walking(c, prop=bag, s=.9)
    end = 22 + len(word) * 21
    t_end = .06 + len(word) * .06
    b.append(travel(walker, 0, 0, M, D, vals=f"10 {M};{end} {M};{end} {M};10 {M}", kts=f"0;{t_end:.2f};0.95;1"))
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')


PROJECTS = [
    dict(slug="amikit", name="amikit", url="https://github.com/pasteteee/amikit", fn=c_amikit, w="100%",
         desc="describe a crochet toy as json and get a 3d model, renders and a written pattern, round by round.",
         tags=["python", "3d", "glb"]),
    dict(slug="video-engine", name="video-engine", url="https://github.com/pasteteee/video-engine", fn=c_video, w="49%",
         desc="nine ai agents take a youtube video from topic research to upload.", tags=["python", "agents"]),
    dict(slug="synthviz", name="synthviz", url="https://github.com/pasteteee/synthviz", fn=c_synth, w="49%",
         desc="writes electronic tracks and renders videos that move to the music.", tags=["python", "audio"]),
    dict(slug="nexora", name="nexora", url="https://github.com/pasteteee/nexora", fn=c_nexora, w="32%",
         desc="notebooks as a knowledge base, with an ai helper that cites sources.", tags=["next.js"]),
    dict(slug="voicelab", name="voicelab", url="https://github.com/pasteteee/VoiceLab", fn=c_voice, w="32%",
         desc="a windows app that analyses your voice, powered by praat.", tags=["c++17"]),
    dict(slug="kvarta", name="kvarta", url="https://github.com/pasteteee/coffee-site", fn=c_kvarta, w="32%",
         desc="landing page for a coffee roastery, fast on every phone.", tags=["next.js"]),
    dict(slug="theorydeck", name="theorydeck", url="https://github.com/pasteteee/theorydesk-project", fn=c_theory, w="49%",
         desc="lay out arguments for and against a theory and see which side wins.", tags=["react", "typescript"]),
    dict(slug="erudit", name="erudit-game", url="https://github.com/pasteteee/erudit-game", fn=c_erudit, w="49%",
         desc="multiplayer word game: build words from a shared letter bank.", tags=["delphi"]),
]
ROWS = [[0], [1, 2], [3, 4, 5], [6, 7]]


def project_card(t, pr):
    return pr["fn"](t, pr)
