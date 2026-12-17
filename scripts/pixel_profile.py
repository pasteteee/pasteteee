"""Profile drawn with GitHub contribution squares.

board:  one panel. the name turns into a pixel photo and back; next to it who I am,
        real numbers (refreshed daily by the Action), languages and stack; below,
        a snake eats the last year of real contributions.
cards:  pinned-repo style cards with pixel icons that draw themselves.
"""
import json
import os
import random

from build_profile import A, esc, icon_path

S = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
M = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
T = {"light": dict(lv=["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"], fg="#1f2328", mu="#59636e",
                   bd="#d1d9e0", bg="#ffffff", link="#0969da", snake="#e5609a", snake2="#b8406f", glow="#0a4d23", shade="#d4f5da"),
     "dark": dict(lv=["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"], fg="#f0f6fc", mu="#9198a1",
                  bd="#3d444d", bg="#0d1117", link="#4493f8", snake="#f778ba", snake2="#c4407e", glow="#aff5b4", shade="#0f3d1f")}
F = {  # 5x9 capitals for the pixel name
    "P": ["####.", "#...#", "#...#", "#...#", "####.", "#....", "#....", "#....", "#...."],
    "A": [".###.", "#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#", "#...#"],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", ".#.#.", "..#.."],
    "E": ["#####", "#....", "#....", "#....", "####.", "#....", "#....", "#....", "#####"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "N": ["#...#", "##..#", "##..#", "#.#.#", "#.#.#", "#.#.#", "#..##", "#..##", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
}
ABOUT = "i build ai web apps, 3d tools and things that make music"
ROLE = "full-stack · ai · 3d · games · audio"
BIO = ["I build whole products end to end: AI agent pipelines, Next.js apps,",
       "Unity and Godot games with their own multiplayer servers, C++ audio tools."]


def t(x, y, s, size=14, fill="#000", fam=S, w=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" font-weight="{w}" '
            f'text-anchor="{anchor}">{s}</text>')


def svg(W, H, body, c, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="{esc(title)}"><title>{esc(title)}</title>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="6" fill="{c["bg"]}" stroke="{c["bd"]}"/>{body}</svg>\n')


def rect(x, y, fill, s=10.6, inner=""):
    if inner:
        return f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{s}" rx="2" fill="{fill}">{inner}</rect>'
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{s}" height="{s}" rx="2" fill="{fill}"/>'


def levels(days):
    nz = sorted(v for v in days if v)
    if not nz:
        return [0] * len(days)
    q = [nz[int(len(nz) * k / 4)] for k in (1, 2, 3)]
    return [0 if v == 0 else 1 + sum(v > x for x in q) for v in days]


def legend(c, W, y):
    lx = W - 20 - 5 * 14 - 36
    b = t(lx - 6, y + 4, "Less", 12, c["mu"], anchor="end")
    for i in range(5):
        b += rect(lx + i * 14, y - 7, c["lv"][i])
    return b + t(lx + 5 * 14 + 2, y + 4, "More", 12, c["mu"])


# ======================================================================= board
def name_cells(spec):
    """cell -> (letter number, row inside the letter)"""
    out, n = {}, 0
    for word, r0, c0 in spec:
        for k, ch in enumerate(word):
            for ry, row in enumerate(F[ch]):
                for rx, px in enumerate(row):
                    if px == "#":
                        out[(c0 + k * 6 + rx, r0 + ry)] = (n, ry)
            n += 1
    return out


def backdrop(col, row, LC, ROWS, lv):
    """Behind the photo: a halo of contribution levels around the head, dithered at the edges."""
    cx, cy = LC / 2 - .5, 10.5
    r = ((col - cx) ** 2 + ((row - cy) * 1.1) ** 2) ** .5
    dith = .6 if (col + row) % 2 else 0
    k = r + dith
    if k < 9.5:
        return lv[3]
    if k < 12.5:
        return lv[2]
    if k < 16:
        return lv[1]
    return lv[1] if (col * 7 + row * 13) % 11 == 0 else lv[0]


def title_name(c, x, y, D):
    """'Pavel Ivanov' in clean bold type: letters fade in one by one, then a row of
    contribution squares lights up underneath like a loading bar."""
    txt, size = "Pavel Ivanov", 32
    lv = c["lv"]
    sp = []
    for k, ch in enumerate(txt):
        t0 = .02 + k * .012
        sp.append(f'<tspan opacity="0">{esc(ch) if ch != " " else "&#160;"}'
                  f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{t0:.3f};.97;1" dur="{D}s" '
                  f'calcMode="linear" repeatCount="indefinite"/></tspan>')
    out = [f'<text x="{x}" y="{y}" font-family="{S}" font-size="{size}" font-weight="700" fill="{c["fg"]}" '
           f'letter-spacing="-.5">{"".join(sp)}</text>']
    # underline of 24 squares
    for i in range(24):
        t0 = .2 + i * .01
        lvl = (lv[4], lv[3], lv[2], lv[3])[i % 4] if i < 20 else lv[1]
        out.append(rect(x + i * 9, y + 12, lv[0], 7, f'<animate attributeName="fill" values="{lv[0]};{lvl};{lvl};{lv[0]}" '
                                                     f'keyTimes="0;{t0:.3f};.97;1" dur="{D}s" calcMode="discrete" repeatCount="indefinite"/>'))
    return "".join(out)


def snake_game(lvls, SC, SR):
    """Snake: from where it is, head for the nearest commit in an L-shaped run
    (rows first, then columns, so it moves like a real snake), eat it, repeat."""
    food = {(cc, r) for cc in range(SC) for r in range(SR) if lvls[cc * SR + r]}
    pos = (0, SR // 2)
    path, when, eats = [pos], {}, []
    while food:
        x0, y0 = pos
        tx, ty = min(food, key=lambda p: (abs(p[0] - x0) + abs(p[1] - y0), p[0], p[1]))
        sx = 1 if tx > x0 else -1
        for x in range(x0 + sx, tx + sx, sx) if tx != x0 else ():
            path.append((x, y0))
        sy = 1 if ty > y0 else -1
        for y in range(y0 + sy, ty + sy, sy) if ty != y0 else ():
            path.append((tx, y))
        pos = path[-1]
        for p in path[len(path) - (abs(tx - x0) + abs(ty - y0)):]:
            if p in food:
                food.discard(p)
                when[p] = path.index(p, len(path) - (abs(tx - x0) + abs(ty - y0)))
                eats.append(when[p])
    return path, when, eats


def board(th, d):
    """One panel: name/photo tile, who I am + numbers + stack, and a year of commits with a snake."""
    c = T[th]
    lv = c["lv"]
    W, H = 900, 486
    b = []
    # ---- name / photo tile
    P, CS, X0, Y0 = 9.6, 7.8, 24, 24
    LC, ROWS = 36, 28
    photo = json.load(open(os.path.join(A, "photo.json")))
    PN = len(photo)
    pc0 = (LC - PN) // 2
    name = name_cells((("PAVEL", 3, 3), ("IVANOV", 15, 0)))
    shade = {(x + 1, y + 1) for x, y in name} - set(name)
    rnd = random.Random(4)
    D = 12.0
    shimmer = []
    for col in range(LC):
        for row in range(ROWS):
            x, y = X0 + col * P, Y0 + row * P
            spark = lv[1] if rnd.random() < .05 else lv[0]
            pcol = photo[row][col - pc0] if 0 <= col - pc0 < PN and row < PN else None
            bcol = pcol or backdrop(col, row, LC, ROWS, lv)
            t1 = .40 + col * .004 + row * .001
            t2 = .90 + col * .0018
            if (col, row) in name or (col, row) in shade:
                if (col, row) in name:
                    k, ry = name[(col, row)]
                    face = c["glow"] if ry <= 1 else (lv[4] if ry <= 5 else lv[3])
                else:
                    k = max(name[(cx, cy)][0] for cx, cy in ((col - 1, row - 1),) if (cx, cy) in name) if (col - 1, row - 1) in name else 0
                    face = c["shade"]
                tl = .01 + k * .016
                b.append(rect(x, y, lv[0], CS, f'<animate attributeName="fill" values="{lv[0]};{face};{bcol};{lv[0]}" '
                                               f'keyTimes="0;{tl:.4f};{t1:.4f};{t2:.4f}" dur="{D}s" calcMode="discrete" repeatCount="indefinite"/>'))
                if (col, row) in name:
                    tw = .2 + col * .005 + row * .002
                    shimmer.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{CS}" height="{CS}" rx="2" fill="{c["fg"]}" opacity="0">'
                                   f'<animate attributeName="opacity" values="0;0;.9;0;0" keyTimes="0;{tw:.4f};{tw + .006:.4f};{tw + .03:.4f};1" '
                                   f'dur="{D}s" repeatCount="indefinite"/></rect>')
                continue
            if bcol == spark:
                b.append(rect(x, y, spark, CS))
                continue
            b.append(rect(x, y, spark, CS, f'<animate attributeName="fill" values="{spark};{bcol};{spark}" keyTimes="0;{t1:.4f};{t2:.4f}" '
                                           f'dur="{D}s" calcMode="discrete" repeatCount="indefinite"/>'))
    # ---- right column: who, numbers, languages, stack
    RX, RW = 396, 480
    b += shimmer
    b.append(title_name(c, RX, 54, D))
    b.append(t(RX + 228, 72, esc(ROLE), 12, c["mu"], M))
    for i, ln in enumerate(BIO):
        b.append(t(RX, 102 + i * 19, esc(ln), 13.5, c["fg"] if i == 0 else c["mu"]))
    dash = "—"
    nums = [(f'{d["contrib"]:,}' if d else dash, "commits, last year"), (str(d["repos"]) if d else dash, "public repos"),
            (f'{d["best"]}d' if d else dash, "longest streak"), (str(d["prs"]) if d else dash, "pull requests")]
    for i, (v, lab) in enumerate(nums):
        x = RX + i * 122
        b.append(t(x, 160, v, 22, c["fg"], w=600) + t(x, 178, lab, 12, c["mu"]))
    langs = d["langs"] if d else []
    total = sum(s for _, (s, _) in langs) or 1
    cells, CN = [], 32
    for n, (s, col) in langs:
        cells += [col] * round(CN * s / total)
    cells = (cells + [lv[0]] * CN)[:CN]
    for i, col in enumerate(cells):
        b.append(rect(RX + i * 15, 192, col, 11.6))
    x = RX
    for n, (s, col) in langs[:5]:
        lab = f"{n.lower()} {100 * s / total:.0f}%"
        b.append(rect(x, 211, col, 8) + t(x + 12, 219, esc(lab), 11, c["mu"], M))
        x += 24 + len(lab) * 6.7
    if not langs:
        b.append(t(RX, 219, "languages fill in after the first daily refresh", 11, c["mu"], M))
    IS = 34
    gap = (RW - 8 * IS) / 7
    for i, (label, slug) in enumerate(STACK):
        x = RX + (i % 8) * (IS + gap)
        y = 232 + (i // 8) * (IS + 4)
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{IS}" height="{IS}" rx="7" fill="{lv[0]}">'
                 f'<animate attributeName="fill" values="{lv[0]};{lv[2]};{lv[0]}" dur="1.2s" begin="{.3 + i * .12:.2f}s"/></rect>'
                 f'<g transform="translate({x + 9:.1f} {y + 9}) scale(.667)"><path d="{icon_path(slug)}" fill="{c["fg"]}"/></g>')
    # ---- a year of commits, eaten by a snake
    b.append(f'<line x1="24" y1="318" x2="{W - 24}" y2="318" stroke="{c["bd"]}"/>')
    b.append(t(24, 342, "snake vs. my last year of commits", 12, c["mu"]))
    lx = W - 24 - 5 * 14 - 30
    b.append(t(lx - 6, 342, "less", 12, c["mu"], anchor="end"))
    for i in range(5):
        b.append(rect(lx + i * 14, 332, lv[i]))
    b.append(t(lx + 5 * 14 + 2, 342, "more", 12, c["mu"]))
    SP, SCS, SX, SY, SC, SR = 16, 12.6, 24.5, 356, 53, 7
    days = [v for w in (d["weeks"] if d else []) for v in w][-SC * SR:]
    if not days:
        r2 = random.Random(9)
        days = [r2.choice([0, 0, 0, 1, 2, 3, 5]) for _ in range(SC * SR)]
    days = [0] * (SC * SR - len(days)) + days
    lvls = levels(days)
    path, when, eats = snake_game(lvls, SC, SR)
    HOLD = 14  # steps of pause at the end, with everything eaten
    n = len(path) + HOLD
    step = min(.075, 36.0 / n)
    DS = n * step
    for col in range(SC):
        for row in range(SR):
            x, y = SX + col * SP, SY + row * SP
            lvl = lvls[col * SR + row]
            if lvl:
                tw = when[(col, row)] * step / DS
                b.append(rect(x, y, lv[lvl], SCS, f'<animate attributeName="fill" values="{lv[lvl]};{lv[0]};{lv[lvl]}" '
                                                   f'keyTimes="0;{tw:.4f};0.995" dur="{DS:.2f}s" calcMode="discrete" repeatCount="indefinite"/>'))
            else:
                b.append(rect(x, y, lv[0], SCS))
    pts = [f"{SX + cc * SP + SCS / 2:.1f},{SY + r * SP + SCS / 2:.1f}" for cc, r in path]
    pts += [pts[-1]] * HOLD
    vals = ";".join(pts)
    end = (len(path) - 1) * step / DS
    # body grows by one square every few commits eaten
    # body: starts 3 squares long, grows by one every 3 commits eaten, up to 22
    grow = [0, 0, 0] + [i for k, i in enumerate(eats) if k % 3 == 2][:19]
    NB = len(grow)
    seg_end = min(end + .004, .999)
    for k in range(NB, 0, -1):
        g = grow[k - 1] * step / DS
        taper = max(.55, 1 - max(0, k - (NB - 6)) * .08) if k > NB - 6 else 1
        sz = 14 * taper
        col = c["snake"] if k % 2 else c["snake2"]
        b.append(f'<rect x="{-sz / 2:.1f}" y="{-sz / 2:.1f}" width="{sz:.1f}" height="{sz:.1f}" rx="{sz / 2.6:.1f}" fill="{col}" opacity="0">'
                 f'<animateTransform attributeName="transform" type="translate" values="{";".join([pts[0]] * k + pts[:len(pts) - k])}" '
                 f'calcMode="linear" dur="{DS:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;{g:.4f};{seg_end:.4f}" '
                 f'dur="{DS:.2f}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    # head: drawn facing right, turned along the path; eyes and a flicking tongue
    eye = "#ffffff"
    ang, last = [], 0
    raw = path + [path[-1]] * HOLD
    for i in range(len(raw)):
        if i + 1 < len(raw) and raw[i + 1] != raw[i]:
            dx, dy = raw[i + 1][0] - raw[i][0], raw[i + 1][1] - raw[i][1]
            last = {(1, 0): 0, (-1, 0): 180, (0, 1): 90, (0, -1): 270}[(dx, dy)]
        ang.append(str(last))
    b.append(f'<g><animateTransform attributeName="transform" type="translate" values="{vals}" calcMode="linear" dur="{DS:.2f}s" repeatCount="indefinite"/>'
             f'<g><animateTransform attributeName="transform" type="rotate" values="{";".join(ang)}" calcMode="discrete" dur="{DS:.2f}s" repeatCount="indefinite"/>'
             f'<path d="M9 0 h5 M14 0 l3 -2.5 M14 0 l3 2.5" stroke="#e5534b" stroke-width="1.6" stroke-linecap="round" fill="none" opacity="0">'
             f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.3;.5;1" dur=".9s" calcMode="discrete" repeatCount="indefinite"/></path>'
             f'<rect x="-9" y="-8" width="19" height="16" rx="7" fill="{c["snake"]}"/>'
             f'<circle cx="3.5" cy="-4" r="3" fill="{eye}"/><circle cx="3.5" cy="4" r="3" fill="{eye}"/>'
             f'<circle cx="4.6" cy="-4" r="1.5" fill="#0d1117"/><circle cx="4.6" cy="4" r="1.5" fill="#0d1117"/>'
             f'</g></g>')
    # score: commits eaten so far
    score, marks = 0, [(0, 0)]
    for i in eats:
        cc, r = path[i]
        score += days[cc * SR + r]
        marks.append((i, score))
    sx = 24 + 222
    for k, (i, sc) in enumerate(marks):
        t0 = i * step / DS
        t1 = marks[k + 1][0] * step / DS if k + 1 < len(marks) else .995
        if t1 <= t0:
            continue
        vis = f'values="hidden;visible;hidden" keyTimes="0;{t0:.4f};{t1:.4f}"' if t0 > 0 else f'values="visible;hidden" keyTimes="0;{t1:.4f}"'
        b.append(f'<text x="{sx}" y="342" font-family="{M}" font-size="12" fill="{c["fg"]}" visibility="hidden">score {sc:,}'
                 f'<animate attributeName="visibility" {vis} dur="{DS:.2f}s" calcMode="discrete" repeatCount="indefinite"/></text>')
    b.append(f'<text x="{SX + SC * SP / 2:.1f}" y="{SY + SR * SP / 2 + 5:.1f}" font-family="{M}" font-size="15" font-weight="600" '
             f'fill="{c["fg"]}" text-anchor="middle" visibility="hidden">all eaten · score {score:,}'
             f'<animate attributeName="visibility" values="hidden;visible;hidden" keyTimes="0;{end + .002:.4f};.995" dur="{DS:.2f}s" '
             f'calcMode="discrete" repeatCount="indefinite"/></text>')
    return svg(W, H, "".join(b), c, "pavel ivanov: name in contribution squares that turns into a pixel photo; "
                                    + ABOUT + "; github numbers, stack, and a snake eating the last year of commits.")


# ======================================================================= repo cards
REPOS = [
    dict(slug="amikit", name="amikit", url="https://github.com/pasteteee/amikit", lang=("Python", "#3572A5"), scene="toy",
         desc="Describe a crochet toy in JSON and get a 3D model, renders and a stitch-by-stitch pattern ready to crochet."),
    dict(slug="video-engine", name="video-engine", url="https://github.com/pasteteee/video-engine", lang=("Python", "#3572A5"),
         scene="video", desc="Nine AI agents take a YouTube video from topic research to script, voice, edit and upload."),
    dict(slug="synthviz", name="synthviz", url="https://github.com/pasteteee/synthviz", lang=("Python", "#3572A5"), scene="eq",
         desc="Writes electronic tracks in code and renders music videos where every visual moves to the beat."),
    dict(slug="wheels", name="wheels", url="https://github.com/pasteteee/wheels", lang=("C#", "#178600"), scene="race",
         desc="Online racing in Godot on my own WebSocket server, with race rooms, boosts and live voice chat."),
    dict(slug="nexora", name="nexora", url="https://github.com/pasteteee/nexora", lang=("TypeScript", "#3178c6"), scene="graph",
         desc="Turns notebooks into a knowledge base with an AI helper that answers and links to its sources."),
    dict(slug="carsimulator", name="CarSimulator", url="https://github.com/pasteteee/CarSimulator", lang=("C#", "#178600"),
         scene="wheel", desc="A VR driving simulator in Unity: sit in the car, open the doors, honk and steer with your hands."),
    dict(slug="voicelab", name="VoiceLab", url="https://github.com/pasteteee/VoiceLab", lang=("C++", "#f34b7d"), scene="wave",
         desc="A Windows app that puts Praat's lab-grade voice analysis behind a few clicks instead of scripts."),
    dict(slug="nika", name="nika", url="https://github.com/pasteteee/nika", lang=("C++", "#f34b7d"), scene="chat",
         fork="ostis-apps/nika",
         desc="An assistant that reasons over its own semantic knowledge graph, built on OSTIS technology."),
    dict(slug="kvarta", name="kvarta", url="https://github.com/pasteteee/coffee-site", lang=("TypeScript", "#3178c6"), scene="cup",
         desc="A landing page for a coffee roastery that scores 97 on Lighthouse mobile."),
]

GW, GH, NF = 32, 10, 24  # scene grid and frames


def _line(x0, y0, x1, y1):
    pts, n = [], max(abs(x1 - x0), abs(y1 - y0)) or 1
    for i in range(n + 1):
        pts.append((round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)))
    return pts


def _disc(on, cx, cy, r0, r1, lvl):
    for x in range(GW):
        for y in range(GH):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** .5
            if r0 <= d <= r1:
                on[(x, y)] = lvl


def scene(kind, f):
    """cells lit at frame f: {(x, y): level 1..4}"""
    import math
    on = {}
    ph = f / NF * 2 * math.pi
    if kind == "toy":  # amigurumi bear crocheted round by round, yarn running from the ball
        r = min(f, 12) * .38
        for x in range(GW):
            for y in range(GH):
                d = ((x - 19) ** 2 + (y - 5.2) ** 2) ** .5
                if d <= min(r, 4.6):
                    on[(x, y)] = 3 if int(d * 1.2) % 2 else 2
        if f >= 13:
            for ex in (15, 22):
                for p in ((ex, 0), (ex + 1, 0), (ex, 1), (ex + 1, 1)):
                    on[p] = 4
            on[(17, 4)] = on[(21, 4)] = 1 if f % 8 == 0 else 4
            for p in ((18, 7), (19, 7), (20, 7)):
                on[p] = 4
            on[(19, 6)] = 4
        _disc(on, 4, 6.5, 0, 2.6, 2)
        on[(3, 5)] = on[(5, 7)] = 3
        if f < 13:  # yarn from the ball to the growing round
            for p in _line(6, 5, 19 - round(r), 5):
                if p not in on:
                    on[p] = 1
            on[(19 - round(r), 5)] = 4
    elif kind == "video":  # nine agents pass the work along, then the video plays
        for i in range(9):
            x = 2 + i * 3
            on[(x, 0)] = on[(x + 1, 0)] = 4 if f // 2 % 9 == i else 2
        for x in range(7, 26):
            on[(x, 2)] = on[(x, 8)] = 2
        for y in range(2, 9):
            on[(7, y)] = on[(25, y)] = 2
        for k, w in enumerate((1, 2, 3, 2, 1)):
            for x in range(15, 15 + w):
                on[(x, 3 + k)] = 4
        prog = f * 17 // NF
        for x in range(8, 25):
            on[(x, 9)] = 3 if x - 8 <= prog else 1
    elif kind == "eq":
        for x in range(GW):
            h = 1 + 4.2 * (1 + math.sin(ph * 2 + x * .55) * math.cos(x * .23 - ph))
            h = int(min(h, GH))
            for k in range(h):
                on[(x, GH - 1 - k)] = 4 if k == h - 1 else (3 if k > 4 else (2 if k > 1 else 1))
    elif kind == "race":  # two-lane road, curbs, moving dashes, two cars and a boost
        for x in range(GW):
            on[(x, 0)] = on[(x, 9)] = 3 if (x + f) % 4 < 2 else 1
            if (x + f * 2) % 6 < 3:
                on[(x, 5)] = 1
        if f % 6 < 4:
            on[(24, 7)] = on[(25, 7)] = 4
        for cx, cy, lvl, sp in ((f * 2 % 38 - 5, 2, 4, 2), ((f * 3 + 14) % 38 - 5, 6, 3, 3)):
            for dx in range(5):
                for dy in range(2):
                    if 0 <= cx + dx < GW:
                        on[(cx + dx, cy + dy)] = lvl
            for dx in (0, 4):
                if 0 <= cx + dx < GW:
                    on[(cx + dx, cy + 2)] = 1
            if 0 <= cx + 3 < GW:
                on[(cx + 3, cy)] = 2
    elif kind == "graph":  # notes connect into a knowledge graph, a pulse runs along it
        nodes = [(2, 1), (9, 0), (16, 3), (24, 1), (30, 4), (5, 6), (12, 8), (20, 7), (27, 9), (1, 9)]
        edges = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 2), (6, 7), (7, 8), (7, 2), (4, 8), (5, 9)]
        shown = min(f // 1 + 1, len(edges))
        for i, (a2, b2) in enumerate(edges[:shown]):
            pts = _line(*nodes[a2], *nodes[b2])
            for p in pts:
                on[p] = 2
            if i == f % len(edges):
                on[pts[len(pts) // 2]] = 4
        for p in nodes:
            on[p] = 4 if p != nodes[f % len(nodes)] else 3
    elif kind == "wheel":  # steering wheel turning, road edges rushing past
        ang = math.sin(ph) * .8
        _disc(on, 15.5, 5, 3.2, 4.7, 3)
        for k in (0, 2.1, 4.2):
            a2 = ang + k + math.pi / 2
            for rr in (1, 2, 3):
                on[(round(15.5 + math.cos(a2) * rr), round(5 + math.sin(a2) * rr))] = 4
        on[(15, 5)] = on[(16, 5)] = 4
        for y in range(GH):
            if (y + f) % 3 == 0:
                on[(2 + (9 - y) // 3, y)] = 2
                on[(29 - (9 - y) // 3, y)] = 2
    elif kind == "wave":  # waveform with a pitch line above it
        for x in range(GW):
            env = math.sin(math.pi * x / (GW - 1)) ** .7
            h = abs(math.sin(x * .7 + ph * 2)) * env * 3.4
            for k in range(-int(h), int(h) + 1):
                on[(x, 6 + k)] = 4 if abs(k) == int(h) else 2
            py = round(1.5 + math.sin(x * .25 - ph) * 1.2)
            on[(x, py)] = 3
    elif kind == "chat":  # a question, typing dots, an answer written line by line
        for x in range(1, 15):
            on[(x, 0)] = on[(x, 3)] = 2
        for y in (1, 2):
            on[(1, y)] = on[(14, y)] = 2
        for x in range(3, 12):
            on[(x, 1)] = 1
        for x in range(3, 9):
            on[(x, 2)] = 1
        on[(3, 4)] = 2
        if f < 8:
            for i in range(3):
                on[(20 + i * 3, 7)] = 4 if f % 3 == i else 1
        else:
            for x in range(14, 31):
                on[(x, 5)] = on[(x, 9)] = 3
            for y in range(5, 10):
                on[(14, y)] = on[(30, y)] = 3
            n = (f - 7) * 3
            for row, ln in ((6, 14), (7, 12), (8, 9)):
                for x in range(16, 16 + ln):
                    if n > 0:
                        on[(x, row)] = 4
                        n -= 1
    elif kind == "cup":  # cup on a saucer, steam curling, beans around
        for x in range(9, 24):
            on[(x, 9)] = 2
        for x in range(11, 21):
            on[(x, 8)] = 3
        for y in range(4, 8):
            on[(10, y)] = on[(20, y)] = 3
        for x in range(11, 20):
            on[(x, 4)] = 2
            for y in (5, 6, 7):
                on[(x, y)] = 4
        for p in ((21, 5), (22, 5), (22, 6), (21, 7)):
            on[p] = 3
        for i, sx in enumerate((13, 15, 17)):
            for k in range(4):
                yy = 3 - k
                if (k + f + i * 2) % 5 < 3:
                    on[(sx + round(math.sin(k * 1.3 + ph * 2 + i)), yy)] = 1 + (k < 2)
        for p in ((3, 7), (4, 7), (27, 6), (28, 6), (5, 3), (26, 2)):
            on[p] = 3
    return {k: v for k, v in on.items() if v and 0 <= k[0] < GW and 0 <= k[1] < GH}


def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return out + [cur]


def card(th, r, idx):
    c = T[th]
    lv = c["lv"]
    W, H = 290, 188
    P, CS, x0, y0 = 8.2, 6.6, 14 + .8, 14
    frames = [scene(r["scene"], f) for f in range(NF)]
    D = NF * .2
    b = []
    for gy in range(GH):
        for gx in range(GW):
            cols = [lv[fr.get((gx, gy), 0)] for fr in frames]
            x, y = x0 + gx * P, y0 + gy * P
            if len(set(cols)) == 1:
                b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{CS}" height="{CS}" rx="1.5" fill="{cols[0]}"/>')
            else:
                b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{CS}" height="{CS}" rx="1.5" fill="{cols[0]}">'
                         f'<animate attributeName="fill" values="{";".join(cols + [cols[0]])}" dur="{D:.1f}s" '
                         f'begin="{idx * .3:.1f}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    ty = y0 + GH * P + 22
    b.append(t(14, ty, esc(r["name"]), 14.5, c["link"], w=600))
    tag = r["lang"][0] + (" · fork" if r.get("fork") else "")
    b.append(f'<circle cx="{W - 23 - len(tag) * 6.1:.1f}" cy="{ty - 4}" r="4.5" fill="{r["lang"][1]}"/>'
             + t(W - 14, ty, esc(tag), 11, c["mu"], anchor="end"))
    for i, ln in enumerate(wrap(r["desc"], 44)[:3]):
        b.append(t(14, ty + 19 + i * 15, esc(ln), 11.5, c["mu"]))
    return svg(W, H, "".join(b), c, f'{r["name"]}: {r["desc"]}')


# ======================================================================= stack
STACK = [("next.js", "nextdotjs"), ("react", "react"), ("typescript", "typescript"), ("tailwind", "tailwindcss"),
         ("node.js", "nodedotjs"), ("supabase", "supabase"), ("postgres", "postgresql"), ("vercel", "vercel"),
         ("three.js", "threedotjs"), ("python", "python"), ("c++", "cplusplus"), ("claude", "claude"),
         ("mcp", "modelcontextprotocol"), ("stripe", "stripe"), ("figma", "figma"), ("git", "git")]


def build(d):
    for th in T:
        def save(name, x):
            with open(os.path.join(A, f"{name}-{th}.svg"), "w", encoding="utf-8") as f:
                f.write(x)
        save("board", board(th, d))
        for i, r in enumerate(REPOS):
            save(f"repo-{r['slug']}", card(th, r, i))


def build_live(d):
    for th in T:
        with open(os.path.join(A, f"board-{th}.svg"), "w", encoding="utf-8") as f:
            f.write(board(th, d))
