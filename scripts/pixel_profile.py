"""Profile drawn with GitHub contribution squares.

hero:   the name turns into a pixel photo and back; next to it a yarn snake
        eats the last year of real contributions.
cards:  pinned-repo style cards with pixel icons that draw themselves.
stack:  tools in squares.
stats:  real numbers from the GitHub API (refreshed daily by the Action).
"""
import json
import os
import random

from build_profile import A, esc, icon_path

S = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
M = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
T = {"light": dict(lv=["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"], fg="#1f2328", mu="#59636e",
                   bd="#d1d9e0", bg="#ffffff", link="#0969da", snake="#e07397", snake2="#c25a78"),
     "dark": dict(lv=["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"], fg="#f0f6fc", mu="#9198a1",
                  bd="#3d444d", bg="#0d1117", link="#4493f8", snake="#f778ba", snake2="#c25a78")}
F = {
    "p": [".....", "####.", "#...#", "#...#", "####.", "#....", "#...."],
    "a": [".....", ".###.", "....#", ".####", "#...#", "#..##", ".##.#"],
    "v": [".....", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "e": [".....", ".###.", "#...#", "#####", "#....", "#...#", ".###."],
    "l": [".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "i": ["..#..", ".....", ".##..", "..#..", "..#..", "..#..", ".###."],
    "n": [".....", "####.", "#...#", "#...#", "#...#", "#...#", "#...#"],
    "o": [".....", ".###.", "#...#", "#...#", "#...#", "#...#", ".###."],
}
ABOUT = "i build ai web apps, 3d tools and things that make music"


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


# ======================================================================= hero
def hero(th, d):
    c = T[th]
    lv = c["lv"]
    W, H = 900, 390
    P, CS, X0, Y0 = 13.6, 10.6, 20, 52
    LC, ROWS = 44, 22
    photo = json.load(open(os.path.join(A, "photo.json")))
    name = set()
    for word, r0, c0 in (("pavel", 3, 7), ("ivanov", 12, 4)):
        for k, ch in enumerate(word):
            for ry, row in enumerate(F[ch]):
                for rx, px in enumerate(row):
                    if px == "#":
                        name.add((c0 + k * 6 + rx, r0 + ry))
    rnd = random.Random(4)
    b = [t(20, 32, "pavel ivanov", 16, c["fg"], w=600), t(128, 32, "· " + ABOUT, 14, c["mu"])]
    D = 12.0
    PN = len(photo)
    pc0 = (LC - PN) // 2
    for col in range(LC):
        for row in range(ROWS):
            x, y = X0 + col * P, Y0 + row * P
            a = lv[4] if (col, row) in name else (lv[1] if rnd.random() < .07 else lv[0])
            pcol = photo[row][col - pc0] if 0 <= col - pc0 < PN and row < PN else None
            bcol = pcol or lv[0]
            t1 = .42 + col * .0035 + row * .001
            t2 = .92 + col * .0015
            b.append(rect(x, y, a, CS, f'<animate attributeName="fill" values="{a};{bcol};{a}" keyTimes="0;{t1:.4f};{t2:.4f}" '
                                       f'dur="{D}s" calcMode="discrete" repeatCount="indefinite"/>'))
    # snake field: the last year of real contributions, one column = 18 days
    SC0, SC = LC + 2, 17
    days = [v for w in (d["weeks"] if d else []) for v in w][-SC * ROWS:]
    if not days:
        r2 = random.Random(9)
        days = [r2.choice([0, 0, 0, 1, 2, 3, 5]) for _ in range(SC * ROWS)]
    days = [0] * (SC * ROWS - len(days)) + days
    lvls = levels(days)
    path = []
    for col in range(SC):
        rows = range(ROWS) if col % 2 == 0 else range(ROWS - 1, -1, -1)
        path += [(col, r) for r in rows]
    DS = 26.0
    step = DS / len(path)
    when = {p: i * step for i, p in enumerate(path)}
    for col in range(SC):
        for row in range(ROWS):
            x, y = X0 + (SC0 + col) * P, Y0 + row * P
            lvl = lvls[col * ROWS + row]
            if lvl:
                tw = when[(col, row)] / DS
                b.append(rect(x, y, lv[lvl], CS, f'<animate attributeName="fill" values="{lv[lvl]};{lv[0]};{lv[lvl]}" '
                                                  f'keyTimes="0;{tw + .004:.4f};0.985" dur="{DS}s" calcMode="discrete" repeatCount="indefinite"/>'))
            else:
                b.append(rect(x, y, lv[0], CS))
    dpath = "M" + " L".join(f"{X0 + (SC0 + cc) * P + CS / 2:.1f} {Y0 + r * P + CS / 2:.1f}" for cc, r in path)
    for k in range(6, 0, -1):
        b.append(f'<rect x="-4.5" y="-4.5" width="9" height="9" rx="2.5" fill="{c["snake2"] if k > 1 else c["snake"]}" '
                 f'opacity="{1 - (k - 1) * .13:.2f}"><animateMotion path="{dpath}" dur="{DS}s" begin="{-(k - 1) * step:.2f}s" '
                 f'repeatCount="indefinite"/></rect>')
    b.append(f'<circle r="6.5" fill="{c["snake"]}"><animateMotion path="{dpath}" dur="{DS}s" repeatCount="indefinite"/></circle>')
    ly = H - 20
    b.append(t(20, ly + 4, "name ⇄ photo", 12, c["mu"]) +
             t(X0 + SC0 * P, ly + 4, "a snake eats my last year of commits", 12, c["mu"]))
    return svg(W, H, "".join(b), c, "pavel ivanov written in contribution squares, switching to a pixel photo; "
                                    "a snake eats the last year of contributions. " + ABOUT)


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


def stack(th):
    c = T[th]
    lv = c["lv"]
    W, H = 900, 84
    b = []
    n = len(STACK)
    gap = (W - 40 - n * 44) / (n - 1)
    for i, (label, slug) in enumerate(STACK):
        x = 20 + i * (44 + gap)
        b.append(f'<rect x="{x:.1f}" y="20" width="44" height="44" rx="8" fill="{lv[0]}">'
                 f'<animate attributeName="fill" values="{lv[0]};{lv[2]};{lv[0]}" dur="1.2s" begin="{.3 + i * .12:.2f}s"/></rect>'
                 f'<g transform="translate({x + 11:.1f} 31) scale(.917)"><path d="{icon_path(slug)}" fill="{c["fg"]}"/></g>')
    return svg(W, H, "".join(b), c, "stack: " + ", ".join(s for s, _ in STACK))


# ======================================================================= numbers
def stats(th, d):
    c = T[th]
    lv = c["lv"]
    W, H = 900, 150
    dash = "—"
    nums = [(f'{d["contrib"]:,}' if d else dash, "contributions, last year"), (str(d["repos"]) if d else dash, "public repos"),
            (f'{d["best"]} days' if d else dash, "longest streak"), (str(d["prs"]) if d else dash, "pull requests")]
    b = []
    for i, (v, lab) in enumerate(nums):
        x = 24 + i * 218
        b.append(t(x, 52, v, 26, c["fg"], w=600) + t(x, 74, lab, 12.5, c["mu"]))
    # languages as a row of squares
    langs = d["langs"] if d else []
    total = sum(s for _, (s, _) in langs) or 1
    cells, CN = [], 60
    for n, (s, col) in langs:
        cells += [col] * round(CN * s / total)
    cells = (cells + [lv[0]] * CN)[:CN]
    for i, col in enumerate(cells):
        b.append(rect(24 + i * 14.2, 96, col))
    x = 24
    for n, (s, col) in langs:
        lab = f"{n.lower()} {100 * s / total:.0f}%"
        b.append(rect(x, 120, col, 9) + t(x + 14, 129, esc(lab), 11.5, c["mu"], M))
        x += 30 + len(lab) * 7
    if not langs:
        b.append(t(24, 130, "numbers and languages fill in after the first daily refresh", 11.5, c["mu"], M))
    return svg(W, H, "".join(b), c, "github numbers")


def build(d):
    for th in T:
        def save(name, s):
            with open(os.path.join(A, f"{name}-{th}.svg"), "w", encoding="utf-8") as f:
                f.write(s)
        save("hero", hero(th, d))
        save("stats", stats(th, d))
        save("stack", stack(th))
        for i, r in enumerate(REPOS):
            save(f"repo-{r['slug']}", card(th, r, i))


def build_live(d):
    for th in T:
        for name, s in (("hero", hero(th, d)), ("stats", stats(th, d))):
            with open(os.path.join(A, f"{name}-{th}.svg"), "w", encoding="utf-8") as f:
                f.write(s)
