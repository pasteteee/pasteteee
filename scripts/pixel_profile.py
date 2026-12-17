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
                   bd="#d1d9e0", bg="#ffffff", link="#0969da", snake="#e07397", snake2="#c25a78", glow="#0a4d23", shade="#d4f5da"),
     "dark": dict(lv=["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"], fg="#f0f6fc", mu="#9198a1",
                  bd="#3d444d", bg="#0d1117", link="#4493f8", snake="#f778ba", snake2="#c25a78", glow="#aff5b4", shade="#0f3d1f")}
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
BIO = ["I write code that makes things: crochet toys out of JSON,",
       "YouTube videos out of nine AI agents, and electronic tracks",
       "with visuals that move to the beat. Web, 3D and sound."]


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
    """'pavel ivanov' typed in, with a shimmer running through it and a blinking cursor."""
    txt, size = "Pavel Ivanov", 30
    cw = size * .6
    n = len(txt)
    lv = c["lv"]
    g = (f'<defs><linearGradient id="nm" gradientUnits="userSpaceOnUse" x1="{x}" y1="0" x2="{x + n * cw}" y2="0" spreadMethod="repeat">'
         f'<stop offset="0" stop-color="{lv[4]}"/><stop offset=".45" stop-color="{c["fg"]}"/><stop offset=".55" stop-color="{c["snake"]}"/>'
         f'<stop offset="1" stop-color="{lv[4]}"/>'
         f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{n * cw:.0f} 0" dur="4s" repeatCount="indefinite"/>'
         f'</linearGradient><clipPath id="nmc"><rect x="{x - 2}" y="{y - size}" height="{size + 10}" width="0">'
         f'<animate attributeName="width" values="{";".join(str(round(k * cw + 2)) for k in range(n + 1))};{round(n * cw + 2)};0" '
         f'keyTimes="{";".join(f"{.012 * k:.3f}" for k in range(n + 1))};.96;1" dur="{D}s" calcMode="discrete" repeatCount="indefinite"/>'
         f'</rect></clipPath></defs>')
    tx = (f'<text x="{x}" y="{y}" font-family="{M}" font-size="{size}" font-weight="700" fill="url(#nm)" clip-path="url(#nmc)" '
          f'letter-spacing="0">{txt}</text>')
    cur = (f'<rect x="{x}" y="{y - size + 6}" width="3" height="{size - 2}" fill="{c["snake"]}">'
           f'<animate attributeName="x" values="{";".join(f"{x + k * cw + 2:.1f}" for k in range(n + 1))}" '
           f'keyTimes="{";".join(f"{.012 * k:.3f}" for k in range(n + 1))}" dur="{D}s" calcMode="discrete" repeatCount="indefinite"/>'
           f'<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    return g + tx + cur


def snake_game(lvls, SC, SR):
    """Greedy snake: from where it is, walk the shortest way to the nearest commit, eat it, repeat."""
    food = {(cc, r) for cc in range(SC) for r in range(SR) if lvls[cc * SR + r]}
    pos = (0, SR // 2)
    path, when, eats = [pos], {}, []
    from collections import deque
    while food:
        prev, q = {pos: None}, deque([pos])
        hit = None
        while q:
            cur = q.popleft()
            if cur in food:
                hit = cur
                break
            x, y = cur
            for nx, ny in ((x + 1, y), (x, y + 1), (x, y - 1), (x - 1, y)):
                if 0 <= nx < SC and 0 <= ny < SR and (nx, ny) not in prev:
                    prev[(nx, ny)] = cur
                    q.append((nx, ny))
        seg = []
        while hit != pos:
            seg.append(hit)
            hit = prev[hit]
        path += seg[::-1]
        pos = path[-1]
        food.discard(pos)
        when[pos] = len(path) - 1
        eats.append(len(path) - 1)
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
    for i, ln in enumerate(BIO):
        b.append(t(RX, 82 + i * 19, esc(ln), 13.5, c["mu"]))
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
    grow = [i for k, i in enumerate(eats) if k % 3 == 2][:16]
    for k in range(len(grow), 0, -1):
        g = grow[k - 1] * step / DS
        op = 1 - k * .045
        b.append(f'<rect x="-5" y="-5" width="10" height="10" rx="3" fill="{c["snake2"]}" opacity="0">'
                 f'<animateMotion values="{vals}" calcMode="linear" dur="{DS:.2f}s" begin="{-k * step:.3f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;{op:.2f};0" keyTimes="0;{g:.4f};{min(end + .004, .999):.4f}" '
                 f'dur="{DS:.2f}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    b.append(f'<circle r="7" fill="{c["snake"]}"><animateMotion values="{vals}" calcMode="linear" dur="{DS:.2f}s" repeatCount="indefinite"/></circle>')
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
ICONS = {
    "amikit": ["..####..", ".#....#.", "#.####.#", "#......#", "#.####.#", "#......#", ".#.##.#.", "..####.."],
    "video": ["........", "######..", "#....###", "#....#.#", "#....#.#", "#....###", "######..", "........"],
    "synth": ["......#.", "..#...#.", "..#.#.#.", "#.#.#.#.", "#.#.#.##", "#.#.####", "########", "........"],
    "nexora": ["#.....#.", ".#...#..", "..#.#...", "...#....", "..#.#...", ".#...#..", "#.....##", "......##"],
    "voice": ["........", "...#....", "..#.#..#", "#.#.#.#.", ".#...#.#", ".#...#..", "........", "........"],
    "kvarta": [".#.#....", "#.#.....", "........", "######..", "#....###", "#....#.#", "#....##.", ".####..."],
}
REPOS = [
    dict(slug="amikit", name="amikit", url="https://github.com/pasteteee/amikit", lang=("Python", "#3572A5"), icon="amikit",
         desc="describe a crochet toy as json and get a 3d model, renders and a written pattern."),
    dict(slug="video-engine", name="video-engine", url="https://github.com/pasteteee/video-engine", lang=("Python", "#3572A5"),
         icon="video", desc="nine ai agents take a youtube video from topic research to upload."),
    dict(slug="synthviz", name="synthviz", url="https://github.com/pasteteee/synthviz", lang=("Python", "#3572A5"), icon="synth",
         desc="writes electronic tracks and renders videos that move to the music."),
    dict(slug="nexora", name="nexora", url="https://github.com/pasteteee/nexora", lang=("TypeScript", "#3178c6"), icon="nexora",
         desc="notebooks as a knowledge base, with an ai helper that cites its sources."),
    dict(slug="voicelab", name="VoiceLab", url="https://github.com/pasteteee/VoiceLab", lang=("C++", "#f34b7d"), icon="voice",
         desc="a windows app that analyses your voice, powered by praat."),
    dict(slug="kvarta", name="kvarta", url="https://github.com/pasteteee/coffee-site", lang=("TypeScript", "#3178c6"), icon="kvarta",
         desc="landing page for a coffee roastery, 97 on lighthouse mobile."),
]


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
    W, H = 440, 124
    b = [f'<path d="M18 18 h10 a2 2 0 0 1 2 2 v12 h-10 a2 2 0 0 0 -2 2z M18 34 v-14" fill="none" stroke="{c["mu"]}" stroke-width="1.4"/>',
         t(38, 31, esc(r["name"]), 14, c["link"], w=600)]
    for i, ln in enumerate(wrap(r["desc"], 44)):
        b.append(t(18, 56 + i * 18, esc(ln), 12, c["mu"]))
    b.append(f'<circle cx="24" cy="{H - 20}" r="6" fill="{r["lang"][1]}"/>' + t(36, H - 16, r["lang"][0], 12, c["mu"]))
    grid = ICONS[r["icon"]]
    P, x0, y0, D = 10, W - 18 - 80, 22, 6
    on = [(cx, cy) for cy in range(8) for cx in range(8) if grid[cy][cx] == "#"]
    for cy in range(8):
        for cx in range(8):
            x, y = x0 + cx * P, y0 + cy * P
            if (cx, cy) in on:
                t0 = .05 + .55 * on.index((cx, cy)) / len(on)
                b.append(rect(x, y, lv[0], 8, f'<animate attributeName="fill" values="{lv[0]};{lv[0]};{lv[4]};{lv[3]};{lv[3]};{lv[0]}" '
                                              f'keyTimes="0;{t0:.3f};{t0 + .03:.3f};{t0 + .08:.3f};0.92;1" dur="{D}s" begin="{idx * .4}s" repeatCount="indefinite"/>'))
            else:
                b.append(rect(x, y, lv[0], 8))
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
