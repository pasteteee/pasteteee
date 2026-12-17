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


# ======================================================================= header
ABOUT = ["i build ai web apps, 3d tools and things that make music.",
         "software engineering student in minsk. off-screen: guitar and philosophy."]


def header(t):
    W, H = 900, 270
    p = PAL[mode(t)]
    c = p["fig"]
    b = [f'<text x="4" y="40" fill="{p["mute"]}" font-size="20">hey, i\'m</text>',
         f'<text x="0" y="106" fill="{p["ink"]}" font-size="66" font-weight="700" letter-spacing="-2">pavel ivanov</text>']
    for i, ln in enumerate(ABOUT):
        b.append(f'<text x="4" y="{146 + i * 26}" fill="{p["mute"]}" font-size="17">{esc(ln)}</text>')
    gy = 250
    # 1) a figure walks in with a pencil and draws the ground line, then walks off
    D = 16
    b.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="{p["line"]}" stroke-width="2" stroke-linecap="round" '
             f'stroke-dasharray="{W}" stroke-dashoffset="{W}">'
             f'{rep("stroke-dashoffset", f"{W};{W};0;0;{W}", D, extra=kt(0, .02, .55, .97, 1))}</line>')
    pencil = (f'<g transform="translate(9 -22) rotate(-28)"><rect x="-2" y="0" width="4" height="22" rx="1" fill="{p["accent"]}"/>'
              f'<path d="M-2 22 L0 27 L2 22Z" fill="{c}"/></g>')
    drawer = person(c, la=[26, -26, 26], ra=-35, ll=[-26, 26, -26], rl=[26, -26, 26], dur=.8, bob=1.5, prop=pencil)
    b.append(travel(drawer, 0, 0, gy, D,
                    vals=f"-30 {gy};-30 {gy};{W + 30} {gy};{W + 30} {gy}", kts="0;0.02;0.6;1"))
    # 2) someone sits on the right end of the line with a laptop, typing
    lap = (f'<g transform="translate(12 -10)"><path d="M0 0 L16 0 L22 -12" stroke="{p["accent"]}" stroke-width="2.6" '
           f'fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    typer = sitting(c, la=[-62, -50, -62], ra=[-50, -62, -50], dur=.35, prop=lap)
    b.append(f'<g transform="translate(784 {gy - 46})"><rect x="-26" y="0" width="56" height="46" rx="4" fill="none" '
             f'stroke="{p["line"]}" stroke-width="2"/><text x="2" y="28" fill="{p["mute"]}" font-size="11" '
             f'text-anchor="middle" class="m">&lt;/&gt;</text>{"" if False else ""}</g>')
    b.append(f'<g transform="translate(772 {gy - 46})">{typer}</g>')
    for i in range(3):  # ideas float up from the laptop
        b.append(f'<text x="{800 + i * 8}" y="{gy - 70}" fill="{p["accent"]}" font-size="11" class="m" opacity="0">'
                 f'{"{ }" if i == 0 else ("ai" if i == 1 else "3d")}'
                 f'{rep("y", f"{gy - 66};{gy - 110}", 3, i)}{rep("opacity", "0;1;0", 3, i)}</text>')
    # 3) a figure walks in from the right, stops and waves, then walks back
    D2 = 12
    walkL = walking(c)
    wave = person(c, la=12, ra=[-150, -120, -150], ll=6, rl=-6, dur=.5)
    stop = 690
    b.append(travel(shown(f'<g transform="scale(-1 1)">{walkL}</g>', "1;0;1", "0;0.3;0.7", D2) +
                    shown(wave, "0;1;0", "0;0.3;0.7", D2), 0, 0, gy, D2,
                    vals=f"{W + 30} {gy};{stop} {gy};{stop} {gy};{W + 30} {gy};{W + 30} {gy}", kts="0;0.3;0.7;0.95;1"))
    return doc(W, H, "".join(b), "hey, i'm pavel ivanov. " + " ".join(ABOUT))


# ======================================================================= stages (160 x 120, ground y = 112)
def g_line(p):
    return f'<line x1="0" y1="112" x2="160" y2="112" stroke="{p["line"]}" stroke-width="2" stroke-linecap="round"/>'


def yarn(cx, cy, r, col, spin=True):
    g = (f'<circle r="{r}" fill="none" stroke="{col}" stroke-width="2"/>'
         f'<path d="M{-r * .7:.1f} {-r * .5:.1f} Q0 {r * .2:.1f} {r * .7:.1f} {-r * .5:.1f} M{-r * .8:.1f} {r * .2:.1f} '
         f'Q0 {r * .9:.1f} {r * .8:.1f} {r * .2:.1f}" stroke="{col}" stroke-width="1.6" fill="none"/>')
    if spin:
        g = f'<g>{g}{move("0;360", 3, kind="rotate")}</g>'
    return f'<g transform="translate({cx} {cy})">{g}</g>'


def st_amikit(p):
    # someone crochets a 3d cube out of a yarn ball; the cube rotates as it grows
    c = p["fig"]
    hook = f'<line x1="0" y1="0" x2="0" y2="0"/>'
    knit = sitting(c, la=[-70, -40, -70], ra=[-40, -70, -40], dur=.5)
    cube = (f'<g transform="translate(110 84)"><g>'
            f'<path d="M0 -14 L14 -6 L0 2 L-14 -6Z M-14 -6 V10 L0 18 V2 M14 -6 V10 L0 18" fill="none" '
            f'stroke="{p["accent"]}" stroke-width="2" stroke-linejoin="round"/>'
            f'{move("0 0;0 -5;0 0", 2.4)}</g></g>')
    thread = f'<path d="M58 106 Q80 112 100 98" stroke="{p["mute"]}" stroke-width="1.4" fill="none" stroke-dasharray="3 3">{rep("stroke-dashoffset", "0;-12", 1)}</path>'
    return (g_line(p) + f'<rect x="20" y="84" width="34" height="28" rx="3" fill="none" stroke="{p["line"]}" stroke-width="2"/>'
            + f'<g transform="translate(34 84)">{knit}</g>' + yarn(14, 104, 7, p["mute"]) + thread + cube)


def st_video(p):
    # a camera operator films someone walking across the stage
    c = p["fig"]
    cam = (f'<g transform="translate(36 68)"><rect x="-10" y="-10" width="22" height="14" rx="3" fill="{c}"/>'
           f'<path d="M12 -6 L20 -10 V4 L12 0Z" fill="{c}"/><circle cx="-6" cy="-14" r="4" fill="none" stroke="{c}" '
           f'stroke-width="2"/><circle cx="4" cy="-14" r="4" fill="none" stroke="{c}" stroke-width="2"/>'
           f'<path d="M0 4 L-10 44 M0 4 L10 44 M0 4 V44" stroke="{p["mute"]}" stroke-width="2"/>'
           f'<circle cx="-4" cy="-3" r="2" fill="#ff5d5d">{rep("opacity", "1;0;1", 1)}</circle></g>')
    op = person(c, la=-60, ra=-80, ll=6, rl=-6, s=.9)
    actor = walking(c, s=.85)
    rays = f'<path d="M56 62 L160 40 M56 62 L160 96" stroke="{p["accent"]}" stroke-width="1" opacity=".35" stroke-dasharray="3 4"/>'
    return (g_line(p) + rays + cam + f'<g transform="translate(16 112)">{op}</g>'
            + travel(actor, 70, 170, 112, 5))


def st_synth(p):
    # a dj nods behind a deck while the crowd of one dances
    c = p["fig"]
    bars = ""
    for i in range(6):
        hs = [6 + ((i * 7 + j * 5) % 15) for j in range(4)]
        bars += (f'<rect x="{100 + i * 8}" y="90" width="5" height="10" rx="1.5" fill="{p["accent"]}">'
                 f'{rep("height", ";".join(map(str, hs + hs[:1])), 1.1, -i * .1)}'
                 f'{rep("y", ";".join(str(100 - h) for h in hs + hs[:1]), 1.1, -i * .1)}</rect>')
    deck = f'<rect x="92" y="100" width="58" height="12" rx="2" fill="none" stroke="{p["line"]}" stroke-width="2"/>'
    dj = person(c, la=[-120, -150, -120], ra=[-40, -60, -40], ll=6, rl=-6, dur=.55, bob=2)
    dancer = person(c, la=[150, 110, 150], ra=[-150, -110, -150], ll=[-20, 10, -20], rl=[20, -10, 20], dur=.55, bob=4)
    notes = "".join(f'<text x="{30 + i * 22}" y="40" fill="{p["mute"]}" font-size="13" opacity="0">♪'
                    f'{rep("y", "50;10", 2.2, i * .7)}{rep("opacity", "0;1;0", 2.2, i * .7)}</text>' for i in range(3))
    return (g_line(p) + notes + f'<g transform="translate(120 100)">{dj}</g>' + deck + bars
            + f'<g transform="translate(40 112)">{dancer}</g>')


def st_nexora(p):
    # someone pins notes to a board and strings them together
    c = p["fig"]
    notes = [(70, 26), (110, 18), (130, 52), (90, 60)]
    b = [f'<rect x="58" y="8" width="96" height="76" rx="4" fill="none" stroke="{p["line"]}" stroke-width="2"/>']
    for i, (x, y) in enumerate(notes):
        b.append(f'<rect x="{x - 8}" y="{y - 6}" width="16" height="12" rx="2" fill="{p["card"]}" stroke="{p["mute"]}" stroke-width="1.5"/>'
                 f'<circle cx="{x}" cy="{y - 6}" r="2" fill="{p["accent"]}"/>')
    path = "M70 26 L110 18 L130 52 L90 60 Z"
    b.append(f'<path d="{path}" fill="none" stroke="{p["accent"]}" stroke-width="1.5" stroke-dasharray="160" '
             f'stroke-dashoffset="160">{rep("stroke-dashoffset", "160;0;0;160", 5, extra=kt(0, .5, .9, 1))}</path>')
    pinner = person(c, la=[-150, -130, -150], ra=-20, ll=6, rl=-6, dur=.9)
    return g_line(p) + "".join(b) + f'<g transform="translate(40 112)">{pinner}</g>'


def st_voice(p):
    # a singer at a mic; the voice turns into a waveform
    c = p["fig"]
    mic = (f'<path d="M58 112 V70" stroke="{p["mute"]}" stroke-width="2"/><path d="M50 112 h16" stroke="{p["mute"]}" '
           f'stroke-width="2"/><rect x="54" y="60" width="8" height="12" rx="4" fill="{c}"/>')
    singer = person(c, la=-70, ra=[160, 130, 160], ll=6, rl=-6, dur=1.2, head=f'<circle cx="4" cy="-42" r="1.6" fill="{p["card"]}"/>')
    wave = "M70 66 " + " ".join(f"L{x} {66 + math.sin(x / 4) * (10 if 90 < x < 140 else 4):.1f}" for x in range(72, 160, 3))
    return (g_line(p) + mic + f'<g transform="translate(36 112)">{singer}</g>'
            + f'<path d="{wave}" fill="none" stroke="{p["accent"]}" stroke-width="2" stroke-dasharray="200" '
              f'stroke-dashoffset="200">{rep("stroke-dashoffset", "200;0;0", 2.5, extra=kt(0, .6, 1))}</path>')


def st_kvarta(p):
    # a barista slides a cup to a customer; steam rises
    c = p["fig"]
    bar = f'<rect x="40" y="80" width="80" height="32" rx="2" fill="none" stroke="{p["line"]}" stroke-width="2"/>'
    cup = (f'<g><path d="M-6 -10 h12 l-2 10 h-8Z" fill="{p["accent"]}"/>'
           + "".join(f'<path d="M{-3 + i * 4} -14 q-3 -5 0 -10" stroke="{p["mute"]}" stroke-width="1.5" fill="none" opacity="0">'
                     f'{move("0 0;0 -8", 2, i * .6)}{rep("opacity", "0;1;0", 2, i * .6)}</path>' for i in range(2))
           + f'{move("56 80;104 80;104 80;56 80", 4, extra=kt(0, .3, .9, 1))}</g>')
    barista = person(c, la=-10, ra=[-60, -90, -60, -60], ll=6, rl=-6, dur=4, kts="0;0.3;0.9;1")
    guest = person(c, la=[10, 10, -80, 10], ra=-10, ll=-6, rl=6, dur=4, kts="0;0.3;0.6;1")
    return (g_line(p) + bar + cup + f'<g transform="translate(26 112)">{barista}</g>'
            + f'<g transform="translate(140 112) scale(-1 1)">{guest}</g>')


def st_theory(p):
    # two people argue; speech bubbles take turns: for / against
    c = p["fig"]
    a = person(c, la=12, ra=[-70, -100, -70], ll=6, rl=-6, dur=1)
    bb = person(c, la=12, ra=[-90, -60, -90], ll=6, rl=-6, dur=1, begin=.5)

    def bubble(x, text, vis):
        w = 10 + len(text) * 7
        return shown(f'<rect x="{x}" y="26" width="{w}" height="20" rx="10" fill="none" stroke="{p["mute"]}" stroke-width="1.5"/>'
                     f'<text x="{x + w / 2}" y="40" fill="{p["ink"]}" font-size="11" text-anchor="middle" class="m">{text}</text>',
                     vis, "0;0.5", 3)
    return (g_line(p) + f'<g transform="translate(40 112)">{a}</g>'
            + f'<g transform="translate(120 112) scale(-1 1)">{bb}</g>'
            + bubble(20, "but...", "1;0") + bubble(92, "what if", "0;1"))


def st_erudit(p):
    # someone carries letter tiles one by one and stacks a word
    c = p["fig"]
    word = "WORD"
    D = 8
    b = [g_line(p)]
    for i, ch in enumerate(word):
        x = 70 + i * 20
        t0 = .12 + i * .18
        b.append(f'<g opacity="0"><rect x="{x}" y="94" width="18" height="18" rx="3" fill="none" stroke="{p["accent"]}" stroke-width="2"/>'
                 f'<text x="{x + 9}" y="107.5" fill="{p["ink"]}" font-size="11" font-weight="700" text-anchor="middle" class="m">{ch}</text>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{t0:.2f};0.95;1" calcMode="discrete" '
                 f'dur="{D}s" repeatCount="indefinite"/></g>')
    tile = f'<rect x="-9" y="-58" width="18" height="18" rx="3" fill="none" stroke="{p["accent"]}" stroke-width="2"/>'
    carrier = person(c, la=[-160, -150, -160], ra=[160, 150, 160], ll=[-22, 22, -22], rl=[22, -22, 22], dur=.6, bob=1.5, prop=tile)
    xs = [64, 84, 104, 124]
    vals, kts = [], []
    for i, x in enumerate(xs):
        t0 = .12 + i * .18
        vals += [f"10 112", f"{x} 112"]
        kts += [max(0, t0 - .1), t0]
    vals = ["10 112"] + vals + ["10 112"]
    kts = [0] + kts + [1]
    b.append(f'<g>{carrier}<animateTransform attributeName="transform" type="translate" values="{";".join(vals)}" '
             f'keyTimes="{";".join(f"{k:.2f}" for k in kts)}" dur="{D}s" repeatCount="indefinite"/></g>')
    return "".join(b)


PROJECTS = [
    dict(slug="amikit", name="amikit", url="https://github.com/pasteteee/amikit", stage=st_amikit,
         desc="describe a crochet toy as json and get a 3d model, renders and a written pattern.", tags=["python", "3d"]),
    dict(slug="video-engine", name="video-engine", url="https://github.com/pasteteee/video-engine", stage=st_video,
         desc="nine ai agents take a youtube video from topic research to upload.", tags=["python", "agents"]),
    dict(slug="synthviz", name="synthviz", url="https://github.com/pasteteee/synthviz", stage=st_synth,
         desc="writes electronic tracks and renders videos that move to the music.", tags=["python", "audio"]),
    dict(slug="nexora", name="nexora", url="https://github.com/pasteteee/nexora", stage=st_nexora,
         desc="notebooks as a knowledge base, with an ai helper that cites sources.", tags=["next.js", "pgvector"]),
    dict(slug="voicelab", name="voicelab", url="https://github.com/pasteteee/VoiceLab", stage=st_voice,
         desc="a windows app that analyses your voice, powered by praat.", tags=["c++17", "winapi"]),
    dict(slug="kvarta", name="kvarta", url="https://github.com/pasteteee/coffee-site", stage=st_kvarta,
         desc="landing page for a coffee roastery, 97 on lighthouse mobile.", tags=["next.js", "supabase"]),
    dict(slug="theorydeck", name="theorydeck", url="https://github.com/pasteteee/theorydesk-project", stage=st_theory,
         desc="lay out arguments for and against a theory and see which side wins.", tags=["react", "typescript"]),
    dict(slug="erudit", name="erudit-game", url="https://github.com/pasteteee/erudit-game", stage=st_erudit,
         desc="multiplayer word game: build words from a shared letter bank.", tags=["delphi"]),
]


def project_card(t, pr):
    W, H = 440, 150
    p = PAL[mode(t)]
    b = [frame(t, W, H, 10),
         f'<text x="22" y="36" fill="{t["ink"]}" font-size="16" font-weight="600">{esc(pr["name"])}</text>']
    for i, ln in enumerate(wrap(pr["desc"], 34)):
        b.append(f'<text x="22" y="{60 + i * 18}" fill="{t["mute"]}" font-size="12.5">{esc(ln)}</text>')
    x = 22
    for tag in pr["tags"]:
        tw, s = pill(t, x, H - 34, tag)
        b.append(s)
        x += tw + 6
    b.append(f'<defs><clipPath id="stage"><rect x="0" y="0" width="170" height="130"/></clipPath></defs>'
             f'<g transform="translate({W - 178} 18)"><g clip-path="url(#stage)">{pr["stage"](p)}</g></g>')
    return doc(W, H, "".join(b), f'{pr["name"]}: {pr["desc"]}')
