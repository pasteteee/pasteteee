"""Calm animated scenes for the profile README.

The hero is a field of slowly breathing ridge lines with a wireframe globe
and a headline revealed by a soft light sweep. Pure SVG + SMIL.
"""
import math
import random

from build_profile import THEMES, esc, doc, frame, pill, wrap, rep, kt

PAL = {
    "dark": dict(bg="#0e0f11", ink="#ecebe8", mute="#8d8f94", line="#3a3c41", accent="#c8b591", glow="#f3e6c8"),
    "light": dict(bg="#f6f5f1", ink="#1d1d1f", mute="#6e6e73", line="#b9b6ae", accent="#9a8462", glow="#ffffff"),
}
EASE4 = 'calcMode="spline" keyTimes="0;0.25;0.5;0.75;1" keySplines="' + ";".join([".45 0 .55 1"] * 4) + '"'


def mode(t):
    return "dark" if t["card"] == THEMES["dark"]["card"] else "light"


# ======================================================================= ridge field
def ridge_path(i, W, base, amp, phase, seed):
    rnd = random.Random(seed * 100 + i)
    bumps = [(rnd.uniform(.15, .85) * W, rnd.uniform(40, 120), rnd.uniform(.4, 1.0)) for _ in range(3)]
    pts = []
    for x in range(0, W + 1, 15):
        y = sum(a * math.exp(-((x - cx) / w) ** 2) for cx, w, a in bumps)
        env = math.exp(-((x - W * .62) / (W * .32)) ** 2)
        wob = math.sin(x / 47 + phase + i * .7) * .18 + math.sin(x / 23 - phase * 1.3 + i) * .08
        pts.append((x, base - (y + wob) * env * amp))
    return f"M{pts[0][0]} {pts[0][1]:.1f} " + " ".join(f"L{x} {y:.1f}" for x, y in pts[1:])


def ridges(p, W, H, top, n, gap, amp, dur, seed=1):
    out = []
    for i in range(n):
        base = top + i * gap
        frames = [ridge_path(i, W, base, amp, ph, seed) for ph in (0, 1.6, 3.2, 4.8)]
        frames.append(frames[0])
        fade = .25 + .75 * (i / max(1, n - 1))
        fills = ";".join(f + f" L{W} {H} L0 {H} Z" for f in frames)
        out.append(f'<path d="{frames[0]} L{W} {H} L0 {H} Z" fill="{p["bg"]}">'
                   f'<animate attributeName="d" values="{fills}" dur="{dur}s" repeatCount="indefinite" {EASE4}/></path>')
        out.append(f'<path d="{frames[0]}" fill="none" stroke="url(#rg)" stroke-width="1.1" opacity="{fade:.2f}">'
                   f'<animate attributeName="d" values="{";".join(frames)}" dur="{dur}s" repeatCount="indefinite" {EASE4}/></path>')
    return "".join(out)


# ======================================================================= wire globe
def globe(p, cx, cy, R, dur=18):
    out = [f'<g transform="translate({cx} {cy})">',
           f'<circle r="{R}" fill="none" stroke="{p["line"]}" stroke-width="1"/>']
    for k in range(1, 6):
        y = R * math.cos(math.pi * k / 6)
        rx = math.sqrt(max(R * R - y * y, 0))
        out.append(f'<ellipse cx="0" cy="{y:.1f}" rx="{rx:.1f}" ry="{rx * .16:.1f}" fill="none" '
                   f'stroke="{p["line"]}" stroke-width=".8"/>')
    m, half = 8, dur / 2
    for j in range(m):
        begin = -half * j / m
        out.append(f'<ellipse cx="0" cy="0" rx="{R}" ry="{R}" fill="none" stroke="{p["mute"]}" stroke-width=".8">'
                   f'<animate attributeName="rx" values="{R};0;{R}" dur="{half}s" begin="{begin:.2f}s" '
                   f'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines=".37 0 .63 1;.37 0 .63 1"/>'
                   f'<animate attributeName="opacity" values=".15;.8;.15" dur="{half}s" begin="{begin:.2f}s" '
                   f'repeatCount="indefinite"/></ellipse>')
    a, c = R * 1.45, R * .32
    orbit = f"M{a:.0f} 0 A{a:.0f} {c:.0f} 0 1 1 {-a:.0f} 0 A{a:.0f} {c:.0f} 0 1 1 {a:.0f} 0"
    out.append(f'<g transform="rotate(-18)"><ellipse rx="{a:.0f}" ry="{c:.0f}" fill="none" '
               f'stroke="{p["accent"]}" stroke-width=".9" stroke-dasharray="2 5" opacity=".7"/>'
               f'<circle r="9" fill="{p["accent"]}" opacity=".18"><animateMotion dur="9s" repeatCount="indefinite" path="{orbit}"/></circle>'
               f'<circle r="3.2" fill="{p["accent"]}"><animateMotion dur="9s" repeatCount="indefinite" path="{orbit}"/></circle></g>')
    out.append('</g>')
    return "".join(out)


# ======================================================================= hero
def hero(t):
    W, H = 900, 360
    p = PAL[mode(t)]
    rnd = random.Random(11)
    head = (f'<text x="44" y="138" font-size="56" font-weight="300" letter-spacing="-1.5" FILL>building ai</text>'
            f'<text x="44" y="196" font-size="56" font-weight="300" letter-spacing="-1.5" FILL>products at '
            f'<tspan font-weight="600">pyxl.ai</tspan></text>')
    b = [f'<defs>'
         f'<linearGradient id="rg" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="{p["mute"]}" stop-opacity="0"/><stop offset=".35" stop-color="{p["mute"]}"/>'
         f'<stop offset=".62" stop-color="{p["accent"]}"/><stop offset="1" stop-color="{p["mute"]}" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="sweep" x1="-900" y1="0" x2="0" y2="0" gradientUnits="userSpaceOnUse">'
         f'<stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#fff"/>'
         f'<stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
         f'<animate attributeName="x1" values="-900;900" dur="2.4s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 0 .2 1"/>'
         f'<animate attributeName="x2" values="0;1800" dur="2.4s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 0 .2 1"/>'
         f'</linearGradient>'
         f'<mask id="reveal"><rect width="{W}" height="{H}" fill="url(#sweep)"/></mask>'
         f'<linearGradient id="shine" x1="-300" y1="0" x2="-140" y2="0" gradientUnits="userSpaceOnUse">'
         f'<stop offset="0" stop-color="{p["glow"]}" stop-opacity="0"/><stop offset=".5" stop-color="{p["glow"]}" stop-opacity=".85"/>'
         f'<stop offset="1" stop-color="{p["glow"]}" stop-opacity="0"/>'
         f'<animate attributeName="x1" values="-300;-300;900" dur="8s" begin="2.4s" repeatCount="indefinite" keyTimes="0;0.6;1"/>'
         f'<animate attributeName="x2" values="-140;-140;1060" dur="8s" begin="2.4s" repeatCount="indefinite" keyTimes="0;0.6;1"/>'
         f'</linearGradient>'
         f'<radialGradient id="vig" cx=".7" cy=".45" r=".6"><stop offset="0" stop-color="{p["accent"]}" stop-opacity=".09"/>'
         f'<stop offset="1" stop-color="{p["accent"]}" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
         f'</defs><g clip-path="url(#card)">'
         f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/><rect width="{W}" height="{H}" fill="url(#vig)"/>']
    for _ in range(26):  # dust drifting up
        x, y, r, d = rnd.uniform(0, W), rnd.uniform(40, H), rnd.uniform(.5, 1.4), rnd.uniform(9, 18)
        bg = -rnd.uniform(0, d)
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{p["mute"]}" opacity="0">'
                 f'<animate attributeName="cy" values="{y:.0f};{y - 70:.0f}" dur="{d:.1f}s" begin="{bg:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;.6;0" dur="{d:.1f}s" begin="{bg:.1f}s" repeatCount="indefinite"/></circle>')
    b.append(globe(p, 700, 120, 66))
    b.append(ridges(p, W, H, 204, 16, 10, 62, 14))
    b.append(f'<g mask="url(#reveal)">'
             f'<text x="46" y="74" fill="{p["mute"]}" font-size="13" letter-spacing="3" class="m">PAVEL IVANOV · MINSK</text>'
             + head.replace("FILL", f'fill="{p["ink"]}"') + '</g>')
    b.append(head.replace("FILL", 'fill="url(#shine)"'))
    b.append(f'<g opacity="0"><text x="46" y="{H - 26}" fill="{p["mute"]}" font-size="12.5" class="m" letter-spacing="1">'
             f'loresquare · amigurumi.ai · crocheting.ai</text>'
             f'<text x="{W - 40}" y="{H - 26}" fill="{p["mute"]}" font-size="12.5" class="m" text-anchor="end" letter-spacing="1">'
             f'next.js · llm · 3d</text>'
             f'<animate attributeName="opacity" values="0;1" begin="1.6s" dur="1.2s" fill="freeze"/></g>')
    b.append('</g>')
    return doc(W, H, "".join(b), "pavel ivanov, minsk. building ai products at pyxl.ai: loresquare, amigurumi.ai, crocheting.ai")


# ======================================================================= repo cards
REPOS = [
    dict(slug="amikit", name="amikit", url="https://github.com/pasteteee/amikit", kind="engine",
         desc="describe a crochet toy as json and get a 3d model, renders and a pattern.", tags=["python", "3d"]),
    dict(slug="video-engine", name="video-engine", url="https://github.com/pasteteee/video-engine", kind="pipeline",
         desc="nine ai agents take a youtube video from research to upload.", tags=["python", "agents"]),
    dict(slug="synthviz", name="synthviz", url="https://github.com/pasteteee/synthviz", kind="generative",
         desc="composes electronic tracks and renders music-driven videos.", tags=["python", "audio"]),
    dict(slug="nexora", name="nexora", url="https://github.com/pasteteee/nexora", kind="team",
         desc="notebooks as a knowledge base with an ai helper that cites sources.", tags=["next.js", "pgvector"]),
    dict(slug="voicelab", name="voicelab", url="https://github.com/pasteteee/VoiceLab", kind="desktop",
         desc="voice analysis app for windows, powered by praat.", tags=["c++17", "winapi"]),
    dict(slug="kvarta", name="kvarta", url="https://github.com/pasteteee/coffee-site", kind="97 lighthouse",
         desc="landing page for a coffee roastery, fast on every phone.", tags=["next.js", "supabase"]),
    dict(slug="theorydeck", name="theorydeck", url="https://github.com/pasteteee/theorydesk-project", kind="web app",
         desc="weigh arguments for and against a theory.", tags=["react", "typescript"]),
    dict(slug="erudit", name="erudit-game", url="https://github.com/pasteteee/erudit-game", kind="★ 3",
         desc="multiplayer word game: build words from a letter bank.", tags=["delphi"]),
]


def repo_card(t, p):
    W, H = 440, 150
    idx = REPOS.index(p) + 1
    pal = PAL[mode(t)]
    b = [frame(t, W, H, 14),
         f'<text x="{W - 24}" y="40" fill="{t["mute"]}" font-size="12" class="m" text-anchor="end">'
         f'{idx:02d} · {esc(p["kind"])}</text>',
         f'<text x="24" y="42" fill="{t["ink"]}" font-size="19" font-weight="600">{esc(p["name"])}</text>']
    w = 20 + len(p["name"]) * 10
    b.append(f'<line x1="24" y1="55" x2="{24 + w}" y2="55" stroke="{pal["accent"]}" stroke-width="1.5" '
             f'stroke-linecap="round" stroke-dasharray="{w} {w}" stroke-dashoffset="{w}">'
             f'{rep("stroke-dashoffset", f"{w};0;0;{-w}", 6, idx * .5, extra=kt(0, .3, .7, 1))}</line>')
    for i, ln in enumerate(wrap(p["desc"], 52)):
        b.append(f'<text x="24" y="{82 + i * 20}" fill="{t["mute"]}" font-size="14">{esc(ln)}</text>')
    x = 24
    for tag in p["tags"]:
        tw, s = pill(t, x, H - 36, tag)
        b.append(s)
        x += tw + 6
    b.append(f'<path d="M{W - 40} {H - 18} l10 -10 m-8 0 h8 v8" fill="none" stroke="{t["mute"]}" stroke-width="1.6" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    return doc(W, H, "".join(b), f'{p["name"]}: {p["desc"]}')


# ======================================================================= footer
def footer(t):
    W, H = 900, 130
    p = PAL[mode(t)]
    b = [f'<defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="{p["mute"]}" stop-opacity="0"/><stop offset=".5" stop-color="{p["accent"]}"/>'
         f'<stop offset="1" stop-color="{p["mute"]}" stop-opacity="0"/></linearGradient>'
         f'<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>'
         f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="{p["bg"]}"/>',
         ridges(p, W, H, 74, 6, 9, 34, 12, seed=4),
         f'<text x="{W / 2}" y="44" fill="{p["mute"]}" font-size="13" class="m" text-anchor="middle" letter-spacing="3">'
         f'THANKS FOR STOPPING BY</text></g>']
    return doc(W, H, "".join(b), "thanks for stopping by")
