"""The whole profile as one calm composition (light and dark).

Soft colour clouds drift slowly behind everything; nothing else moves
except a small pulse next to "now". Activity numbers come from the
GitHub API when a token is available.
"""
import math
import random

from build_profile import esc, doc, wrap, icon_path

PAL = {
    "light": dict(bg="#f5f3f0", ink="#1d1d1f", mute="#6e6e73", soft="#9a9aa0", line="#e2ded8",
                  card="#ffffff", card_op=".72", edge="#ffffff", heat="#8c7a64", faint="#e6e1da",
                  blobs=["#ead7c1", "#dcd5ee", "#d2e7da", "#f0d9d9"]),
    "dark": dict(bg="#141416", ink="#ecebe8", mute="#9a9aa0", soft="#6e6e73", line="#2a2a2e",
                 card="#ffffff", card_op=".05", edge="#ffffff22", heat="#c8b591", faint="#232326",
                 blobs=["#4a3a2a", "#352f50", "#25443a", "#4a2c32"]),
}
TINT = {
    "light": ["#ecdcc8", "#d8e4f0", "#e4dcf0", "#d9eadf", "#f1dfdf", "#efe4d0"],
    "dark": ["#3a3128", "#28323d", "#332d40", "#283a30", "#3d2b2e", "#3a3326"],
}
ABOUT = ["i build ai web apps, 3d tools and things that make music.",
         "software engineering student in minsk. off-screen: guitar and philosophy."]
NOW = ["learning to lead projects", "open to interesting work"]

GLYPH = {
    "yarn": '<circle cx="24" cy="24" r="11" fill="none" stroke="C" stroke-width="2.4"/><path d="M15 20q9 7 18 0M14 27q10 7 20 0" stroke="C" stroke-width="2" fill="none"/>',
    "camera": '<rect x="11" y="16" width="19" height="16" rx="3" fill="none" stroke="C" stroke-width="2.4"/><path d="M30 21l7-4v14l-7-4z" fill="C"/>',
    "bars": '<path d="M12 28v-8M18 33v-18M24 29v-10M30 35v-22M36 28v-8" stroke="C" stroke-width="3" stroke-linecap="round"/>',
    "graph": '<circle cx="15" cy="17" r="3.5" fill="C"/><circle cx="33" cy="15" r="3.5" fill="C"/><circle cx="25" cy="33" r="3.5" fill="C"/><path d="M15 17L33 15L25 33Z" fill="none" stroke="C" stroke-width="1.8"/>',
    "wave": '<path d="M10 24 q3 -10 6 0 t6 0 t6 0 t6 0 t6 0" stroke="C" stroke-width="2.6" fill="none" stroke-linecap="round"/>',
    "cup": '<path d="M13 18h17l-2 15h-13z" fill="none" stroke="C" stroke-width="2.4" stroke-linejoin="round"/><path d="M30 21q6 0 5 5t-6 4" fill="none" stroke="C" stroke-width="2.2"/><path d="M18 12q-2 -3 0 -5M24 12q-2 -3 0 -5" stroke="C" stroke-width="1.8" fill="none" stroke-linecap="round"/>',
}

PROJECTS = [
    dict(name="amikit", url="https://github.com/pasteteee/amikit", glyph="yarn",
         desc="describe a crochet toy as json and get a 3d model, renders and a pattern.", tags="python · 3d"),
    dict(name="video-engine", url="https://github.com/pasteteee/video-engine", glyph="camera",
         desc="nine ai agents take a youtube video from research to upload.", tags="python · agents"),
    dict(name="synthviz", url="https://github.com/pasteteee/synthviz", glyph="bars",
         desc="writes electronic tracks and renders videos that move to the music.", tags="python · audio"),
    dict(name="nexora", url="https://github.com/pasteteee/nexora", glyph="graph",
         desc="notebooks as a knowledge base, with an ai helper that cites sources.", tags="next.js · pgvector"),
    dict(name="voicelab", url="https://github.com/pasteteee/VoiceLab", glyph="wave",
         desc="a windows app that analyses your voice, powered by praat.", tags="c++17 · winapi"),
    dict(name="kvarta", url="https://github.com/pasteteee/coffee-site", glyph="cup",
         desc="landing page for a coffee roastery, 97 on lighthouse mobile.", tags="next.js · supabase"),
]
STACK = ["nextdotjs", "react", "typescript", "tailwindcss", "supabase", "postgresql", "vercel", "threedotjs",
         "python", "cplusplus", "claude", "modelcontextprotocol", "git", "figma", "posthog", "stripe"]
CONTACTS = [("telegram", "@pasteteee", "https://t.me/pasteteee"),
            ("email", "pavel.meiruz@gmail.com", "mailto:pavel.meiruz@gmail.com"),
            ("discord", "pasteteeee", "https://discord.gg/pasteteeee"),
            ("instagram", "@pavel.meiruz", "https://instagram.com/pavel.meiruz")]


def empty():
    return dict(contrib=None, repos=None, best=None, weeks=[[0] * 7 for _ in range(53)])


def glass(p, x, y, w, h, r=18):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{p["card"]}" fill-opacity="{p["card_op"]}" '
            f'stroke="{p["edge"]}" stroke-width="1"/>')


def compose(theme, d):
    p = PAL[theme]
    W, H = 900, 906
    b = [f'<defs><filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>'
         f'<clipPath id="panel"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>'
         f'<g clip-path="url(#panel)"><rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
    # drifting colour clouds
    clouds = [(700, 90, 170, 0), (850, 330, 150, 1), (180, 560, 190, 2), (560, 760, 160, 3)]
    for i, (cx, cy, r, ci) in enumerate(clouds):
        dx, dy = (60, 30) if i % 2 == 0 else (-50, 40)
        b.append(f'<g filter="url(#blur)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{p["blobs"][ci]}">'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dy};0 0" '
                 f'dur="{22 + i * 5}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
                 f'keySplines=".45 0 .55 1;.45 0 .55 1"/></circle></g>')
    # header
    b += [f'<text x="44" y="74" fill="{p["mute"]}" font-size="18">hey, i\'m</text>',
          f'<text x="40" y="136" fill="{p["ink"]}" font-size="60" font-weight="700" letter-spacing="-2">pavel ivanov</text>']
    for i, ln in enumerate(ABOUT):
        b.append(f'<text x="44" y="{176 + i * 24}" fill="{p["mute"]}" font-size="16">{esc(ln)}</text>')
    nx, ny, nw, nh = 616, 46, 244, 104
    b.append(glass(p, nx, ny, nw, nh))
    b.append(f'<circle cx="{nx + 24}" cy="{ny + 27}" r="4" fill="#5ab47a"/>'
             f'<circle cx="{nx + 24}" cy="{ny + 27}" r="4" fill="none" stroke="#5ab47a" stroke-width="1.5">'
             f'<animate attributeName="r" values="4;10" dur="2.4s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values=".8;0" dur="2.4s" repeatCount="indefinite"/></circle>'
             f'<text x="{nx + 38}" y="{ny + 31}" fill="{p["mute"]}" font-size="11.5" class="m" letter-spacing="1">NOW</text>')
    for i, ln in enumerate(NOW):
        b.append(f'<text x="{nx + 22}" y="{ny + 60 + i * 24}" fill="{p["ink"] if i == 0 else p["mute"]}" '
                 f'font-size="{15 if i == 0 else 13.5}">{esc(ln)}</text>')
    # selected work
    y0 = 252
    b.append(f'<text x="44" y="{y0}" fill="{p["soft"]}" font-size="11.5" class="m" letter-spacing="2">SELECTED WORK</text>'
             f'<line x1="170" y1="{y0 - 4}" x2="{W - 40}" y2="{y0 - 4}" stroke="{p["line"]}"/>')
    cw, ch, gap = 264, 150, 14
    for i, pr in enumerate(PROJECTS):
        x = 40 + (i % 3) * (cw + gap)
        y = y0 + 20 + (i // 3) * (ch + gap)
        b.append(glass(p, x, y, cw, ch))
        g = GLYPH[pr["glyph"]].replace('"C"', f'"{p["ink"]}"')
        b.append(f'<g transform="translate({x + 18} {y + 18})"><rect width="44" height="44" rx="12" fill="{TINT[theme][i]}"/>'
                 f'<g transform="translate(-2 -2) scale(1)" opacity=".75">{g}</g></g>')
        b.append(f'<text x="{x + 76}" y="{y + 36}" fill="{p["ink"]}" font-size="16" font-weight="650">{esc(pr["name"])}</text>'
                 f'<text x="{x + 76}" y="{y + 55}" fill="{p["soft"]}" font-size="11" class="m">{esc(pr["tags"])}</text>')
        for j, ln in enumerate(wrap(pr["desc"], 36)):
            b.append(f'<text x="{x + 18}" y="{y + 92 + j * 19}" fill="{p["mute"]}" font-size="13">{esc(ln)}</text>')
    # stack + activity
    y1 = y0 + 20 + 2 * (ch + gap) + 34
    b.append(f'<text x="44" y="{y1}" fill="{p["soft"]}" font-size="11.5" class="m" letter-spacing="2">STACK</text>'
             f'<text x="474" y="{y1}" fill="{p["soft"]}" font-size="11.5" class="m" letter-spacing="2">THIS YEAR ON GITHUB</text>')
    b.append(glass(p, 40, y1 + 16, 412, 160))
    for i, slug in enumerate(STACK):
        x = 40 + 30 + (i % 8) * 46
        y = y1 + 16 + 34 + (i // 8) * 58
        b.append(f'<g transform="translate({x} {y}) scale(1)"><path d="{icon_path(slug)}" fill="{p["mute"]}"/></g>')
    b.append(glass(p, 466, y1 + 16, 394, 160))
    dash = "—"
    nums = [(f'{d["contrib"]:,}' if d["contrib"] is not None else dash, "contributions"),
            (str(d["repos"]) if d["repos"] is not None else dash, "public repos"),
            (f'{d["best"]}d' if d["best"] is not None else dash, "best streak")]
    for i, (v, lab) in enumerate(nums):
        x = 490 + i * 124
        b.append(f'<text x="{x}" y="{y1 + 62}" fill="{p["ink"]}" font-size="24" font-weight="650">{v}</text>'
                 f'<text x="{x}" y="{y1 + 82}" fill="{p["mute"]}" font-size="12">{lab}</text>')
    weeks = d["weeks"][-26:]
    mx = max([c for w in weeks for c in w] + [1])
    for wi, w in enumerate(weeks):
        for di, c in enumerate(w):
            lvl = 0 if c == 0 else min(4, 1 + int(4 * c / (mx + 1)))
            col = p["faint"] if lvl == 0 else p["heat"]
            b.append(f'<rect x="{490 + wi * 13.5:.1f}" y="{y1 + 100 + di * 9.5:.1f}" width="10" height="7" rx="2" '
                     f'fill="{col}" opacity="{[1, .35, .55, .78, 1][lvl]}"/>')
    # contacts
    y2 = y1 + 16 + 160 + 44
    x = 44
    for kind, label, _ in CONTACTS:
        b.append(f'<text x="{x}" y="{y2}" fill="{p["soft"]}" font-size="11" class="m" letter-spacing="1.5">{kind.upper()}</text>'
                 f'<text x="{x}" y="{y2 + 20}" fill="{p["ink"]}" font-size="13.5">{esc(label)}</text>')
        x += 48 + max(len(label) * 7.6, len(kind) * 8)
    b.append('</g>')
    alt = ("pavel ivanov. " + " ".join(ABOUT) + " projects: " + ", ".join(pr["name"] for pr in PROJECTS))
    return doc(W, H, "".join(b), alt)
