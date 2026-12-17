"""Generate the static pixel-art SVGs used by README.md.

Run:  python scripts/build_assets.py
"""

import os
import random

from pixel import *  # noqa: F401,F403  (palette colours + drawing helpers)
from pixel import PALETTE_NAME

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)
W = 960


def save(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content), "bytes")


def stars(rng, n, w, h, max_y):
    out = []
    for _ in range(n):
        x = rng.randrange(0, w // 4) * 4
        y = rng.randrange(0, max_y // 4) * 4
        dur = rng.choice([1.6, 2.2, 2.8, 3.4])
        delay = round(rng.random() * 3, 2)
        color = rng.choice([WHITE, WHITE, CYAN, YELLOW, PINK])
        if rng.random() < 0.18:  # bigger plus-shaped star
            shape = (
                f'<rect x="{x}" y="{y - 4}" width="4" height="12" fill="{color}"/>'
                f'<rect x="{x - 4}" y="{y}" width="12" height="4" fill="{color}"/>'
            )
        else:
            shape = f'<rect x="{x}" y="{y}" width="4" height="4" fill="{color}"/>'
        out.append(
            f'<g>{shape}<animate attributeName="opacity" values="1;0.15;1" '
            f'dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/></g>'
        )
    return "".join(out)


def skyline(rng, w, base_y, color, win_color, min_h, max_h, step=4, windows=True):
    """Random pixel city silhouette, `w` wide. Returns svg fragment."""
    out = []
    x = 0
    while x < w:
        bw = rng.randrange(6, 16) * step
        bh = rng.randrange(min_h // step, max_h // step) * step
        out.append(f'<rect x="{x}" y="{base_y - bh}" width="{bw}" height="{bh}" fill="{color}"/>')
        if rng.random() < 0.3:  # antenna
            out.append(f'<rect x="{x + bw // 2}" y="{base_y - bh - 12}" width="4" height="12" fill="{color}"/>')
        if windows:
            for wy in range(base_y - bh + 8, base_y - 8, 12):
                for wx in range(x + 8, x + bw - 8, 12):
                    if rng.random() < 0.28:
                        if rng.random() < 0.12:
                            out.append(
                                f'<rect x="{wx}" y="{wy}" width="4" height="4" fill="{win_color}">'
                                f'<animate attributeName="opacity" values="1;1;0;1" dur="{rng.choice([3, 4, 5])}s" '
                                f'repeatCount="indefinite"/></rect>'
                            )
                        else:
                            out.append(f'<rect x="{wx}" y="{wy}" width="4" height="4" fill="{win_color}"/>')
        x += bw + rng.randrange(0, 3) * step
    return "".join(out)


def scrolling(fragment, w, dur):
    """Repeat `fragment` (w wide) twice and scroll it left forever."""
    return (
        f'<g><g>{fragment}</g><g transform="translate({w} 0)">{fragment}</g>'
        f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-{w} 0" '
        f'dur="{dur}s" repeatCount="indefinite"/></g>'
    )


def bob(content, dy=-6, dur=0.8):
    return (
        f'<g>{content}<animateTransform attributeName="transform" type="translate" '
        f'values="0 0;0 {dy}" dur="{dur}s" calcMode="discrete" repeatCount="indefinite"/></g>'
    )


def floating_note(x, y, color, delay, scale=3):
    return (
        f'<g opacity="0">{text("♪", x, y, scale, color)}'
        f'<animateTransform attributeName="transform" type="translate" values="0 0;8 -24;0 -48;8 -72" '
        f'dur="2.4s" begin="{delay}s" calcMode="discrete" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;1;1;0" dur="2.4s" begin="{delay}s" '
        f'calcMode="discrete" repeatCount="indefinite"/></g>'
    )


def blink(content, dur=1.0):
    return (
        f'<g>{content}<animate attributeName="opacity" values="1;0" dur="{dur}s" '
        f'calcMode="discrete" repeatCount="indefinite"/></g>'
    )


def moon(cx, cy, r, color, scale=4):
    out = []
    for yy in range(-r, r + 1):
        for xx in range(-r, r + 1):
            if xx * xx + yy * yy <= r * r:
                # crescent: cut a smaller offset circle
                if (xx + 3) ** 2 + (yy - 2) ** 2 > (r - 1) ** 2 or True:
                    out.append((xx, yy))
    rects = []
    for xx, yy in out:
        shade = color
        if (xx - 2) ** 2 + (yy + 2) ** 2 <= 2 or (xx + 3) ** 2 + (yy - 3) ** 2 <= 1:
            shade = MOON_SPOT
        rects.append(f'<rect x="{cx + xx * scale}" y="{cy + yy * scale}" width="{scale}" height="{scale}" fill="{shade}"/>')
    return "".join(rects)


# ---------------------------------------------------------------- banner
def banner():
    rng = random.Random(7)
    H = 320
    body = []
    bands = SKY
    band_h = 28
    for i, c in enumerate(bands):
        body.append(f'<rect x="0" y="{i * band_h}" width="{W}" height="{H - i * band_h}" fill="{c}"/>')
    body.append(stars(rng, 70, W, H, 190))
    body.append(moon(908, 60, 7, MOON))
    # far mountains / city layers with parallax
    far = skyline(random.Random(3), W, 268, CITY_FAR, EDGE, 40, 110, windows=False)
    near = skyline(random.Random(11), W, 276, CITY_NEAR, YELLOW, 30, 90)
    body.append(scrolling(far, W, 60))
    body.append(scrolling(near, W, 30))
    # ground
    body.append(f'<rect x="0" y="272" width="{W}" height="48" fill="{GROUND}"/>')
    ground = "".join(
        f'<rect x="{x}" y="272" width="16" height="4" fill="{GRASS1 if (x // 16) % 2 else GRASS2}"/>'
        f'<rect x="{x + 8}" y="284" width="4" height="4" fill="{GROUND3}"/>'
        for x in range(0, W, 16)
    )
    body.append(scrolling(ground, W, 30))
    # hero with guitar
    hero = sprite(HERO, HERO_PAL, 64, 144, 8)
    body.append(bob(hero))
    body.append(floating_note(196, 120, PINK, 0))
    body.append(floating_note(220, 100, CYAN, 0.8))
    body.append(floating_note(180, 110, YELLOW, 1.6))
    # title
    title = "PAVEL IVANOV"
    s = 8
    tx = 268
    body.append(text(title, tx, 52, s, WHITE, shadow=PINK))
    body.append(text("PLAYER 1 : @PASTETEEE", tx, 136, 3, YELLOW, shadow=SHADOW))
    body.append(text("FULL-STACK AI DEV @ PYXL.AI ★ MINSK", tx, 172, 2, GREY))
    body.append(blink(text("> PRESS START", tx, 212, 3, GREEN, shadow=SHADOW), 1.1))
    # scanlines for a CRT feel
    body.append(
        '<defs><pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
        '<rect width="4" height="2" fill="#000" opacity="0.18"/></pattern></defs>'
        f'<rect width="{W}" height="{H}" fill="url(#scan)"/>'
    )
    save("banner.svg", svg(W, H, "".join(body), "pasteteee: pixel banner"))


# ---------------------------------------------------------------- typing
def typing():
    lines = [
        "SHIPPING AI PRODUCTS FROM IDEA TO PROD",
        "NEXT.JS + SUPABASE + THREE.JS",
        "RAG, LLM APIS AND HOMEMADE MCP SERVERS",
        "DATA FIRST: SEARCH CONSOLE + POSTHOG",
        "LEVELING UP INTO PROJECT MANAGEMENT",
        "GUITAR IN ONE HAND, CODE IN THE OTHER ♪",
    ]
    H = 56
    scale = 3
    cw = 6 * scale
    x0 = 24 + cw * 2  # after "> "
    y0 = (H - 7 * scale) // 2
    type_t, hold_t, erase_t, gap_t = 0.06, 1.8, 0.025, 0.35
    windows = []
    t = 0.0
    for ln in lines:
        n = len(ln)
        start = t
        t += n * type_t + hold_t + n * erase_t + gap_t
        windows.append((start, t))
    total = t
    body = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    body.append(pixel_box(0, 0, W, H, BG, BG3, EDGE, DEEP, 4))
    body.append(text(">", 24, y0, scale, PINK))
    defs = []
    for i, (ln, (start, end)) in enumerate(zip(lines, windows)):
        n = len(ln)
        pts = [(0.0, 0)]
        tt = start
        for k in range(1, n + 1):
            tt += type_t
            pts.append((tt, k))
        tt += hold_t
        for k in range(n - 1, -1, -1):
            tt += erase_t
            pts.append((tt, k))
        # dedupe / normalise
        key_times = [0.0]
        widths = [0]
        cursor = [x0]
        for p_t, k in pts:
            kt = round(p_t / total, 5)
            if kt <= key_times[-1]:
                widths[-1] = k * cw
                cursor[-1] = x0 + k * cw
                continue
            key_times.append(kt)
            widths.append(k * cw)
            cursor.append(x0 + k * cw)
        if key_times[-1] < 1:
            key_times.append(1.0)
            widths.append(0)
            cursor.append(x0)
        kts = ";".join(str(k) for k in key_times)
        defs.append(
            f'<clipPath id="c{i}"><rect x="{x0}" y="0" width="0" height="{H}">'
            f'<animate attributeName="width" values="{";".join(map(str, widths))}" keyTimes="{kts}" '
            f'dur="{total:.2f}s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>'
        )
        vis_kt = [0.0]
        vis = ["0"]
        s_kt, e_kt = round(start / total, 5), round(end / total, 5)
        if s_kt > 0:
            vis_kt.append(s_kt)
            vis.append("1")
        else:
            vis[0] = "1"
        if e_kt < 1:
            vis_kt.append(e_kt)
            vis.append("0")
        body.append(
            f'<g opacity="0"><animate attributeName="opacity" values="{";".join(vis)}" '
            f'keyTimes="{";".join(map(str, vis_kt))}" dur="{total:.2f}s" calcMode="discrete" '
            f'repeatCount="indefinite"/>'
            f'<g clip-path="url(#c{i})">{text(ln, x0, y0, scale, WHITE if i % 2 else CYAN)}</g>'
            f'<rect x="{x0}" y="{y0 - 2}" width="{cw - scale}" height="{7 * scale + 4}" fill="{PINK}">'
            f'<animate attributeName="x" values="{";".join(map(str, cursor))}" keyTimes="{kts}" '
            f'dur="{total:.2f}s" calcMode="discrete" repeatCount="indefinite"/></rect></g>'
        )
    save("typing.svg", svg(W, H, f"<defs>{''.join(defs)}</defs>" + "".join(body), "pasteteee: typing intro"))


# ---------------------------------------------------------------- headers
ICONS = {
    "heart": ([".##.##.", "#######", "#######", ".#####.", "..###..", "...#..."], {"#": PINK}),
    "sword": (["......#", ".....#.", "....#..", "#..#...", ".##....", ".##....", "#..#..."], {"#": CYAN}),
    "chest": ([".#####.", "#ooooo#", "#######", "#oo#oo#", "#ooooo#", "#######"], {"#": YELLOW, "o": ORANGE}),
    "star": (["...#...", "..###..", "#######", ".#####.", "..###..", ".##.##.", "#.....#"], {"#": YELLOW}),
    "mail": (["#######", "##...##", "#.#.#.#", "#..#..#", "#.....#", "#######"], {"#": GREEN}),
    "joy": (["...#...", "...#...", ".#####.", "##.#.##", "#######", ".#...#."], {"#": PINK}),
    "scroll": (["######.", "#....##", "#.##.#.", "#....#.", "#.##.#.", "######."], {"#": ORANGE}),
}


def header(name, label, icon, color):
    H = 64
    rows, pal = ICONS[icon]
    body = [pixel_box(0, 4, W, H - 8, BG2, BG3, EDGE, DEEP, 4)]
    body.append(sprite(rows, pal, 24, (H - len(rows) * 5) // 2, 5))
    body.append(text(label, 76, 18, 4, color, shadow=SHADOW))
    tw = 76 + text_width(label, 4)
    # dotted trail to the right, with a running sparkle
    for x in range(tw + 24, W - 60, 16):
        body.append(f'<rect x="{x}" y="30" width="8" height="4" fill="{EDGE}"/>')
    body.append(
        f'<g>{text("★", W - 52, 18, 4, YELLOW)}<animate attributeName="opacity" values="1;0.2;1" '
        f'dur="1.4s" repeatCount="indefinite"/></g>'
    )
    save(f"h-{name}.svg", svg(W, H, "".join(body), label.lower()))


# ---------------------------------------------------------------- character sheet
def character_sheet():
    H = 380
    body = [pixel_box(0, 0, W, H, BG, BG3, EDGE, DEEP, 6)]
    # portrait frame
    body.append(pixel_box(28, 28, 216, 216, BG2, CYAN, WHITE, EDGE, 4))
    body.append(bob(sprite(HERO, HERO_PAL, 56, 60, 10), dy=-10, dur=1.0))
    body.append(text("PAVEL IVANOV", 28, 262, 3, WHITE, shadow=PINK))
    body.append(text("CLASS: AI FULL-STACK", 28, 296, 2, YELLOW))
    body.append(text("GUILD: PYXL.AI", 28, 320, 2, CYAN))
    body.append(text("SCHOOL: BSUIR '28", 28, 344, 2, GREY))
    # stats
    stats = [
        ("FRONTEND", 90, PINK),
        ("BACKEND + DB", 80, CYAN),
        ("AI/LLM/MCP", 88, YELLOW),
        ("3D/THREE.JS", 72, ORANGE),
        ("PRODUCT + PM", 76, PURPLE),
        ("ANALYTICS", 74, GREEN),
    ]
    x0, y = 290, 40
    bar_x, bar_w = 540, 380
    body.append(text("ATTRIBUTES", x0, y - 4, 3, WHITE, shadow=SHADOW))
    y += 36
    for i, (name, val, col) in enumerate(stats):
        body.append(text(name, x0, y, 3, col))
        body.append(f'<rect x="{bar_x}" y="{y - 4}" width="{bar_w}" height="28" fill="{DEEP}"/>')
        segs = bar_w // 20
        filled = round(segs * val / 100)
        for s in range(segs):
            body.append(f'<rect x="{bar_x + 4 + s * 20}" y="{y}" width="16" height="20" fill="{GROUND3}"/>')
        seg_rects = "".join(
            f'<rect x="{bar_x + 4 + s * 20}" y="{y}" width="16" height="20" fill="{col}"/>'
            f'<rect x="{bar_x + 4 + s * 20}" y="{y}" width="16" height="4" fill="{WHITE}" opacity="0.35"/>'
            for s in range(filled)
        )
        clip = f"bar{i}"
        body.append(
            f'<clipPath id="{clip}"><rect x="{bar_x}" y="{y - 4}" width="0" height="28">'
            f'<animate attributeName="width" from="0" to="{bar_w}" dur="1.2s" begin="{0.3 + i * 0.25}s" '
            f'fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1"/></rect></clipPath>'
            f'<g clip-path="url(#{clip})">{seg_rects}</g>'
        )
        y += 40
    body.append(text("NEXT CLASS UNLOCK:", x0, H - 60, 2, GREY))
    body.append(blink(text("> PROJECT MANAGER", x0 + 228, H - 64, 3, GREEN), 1.2))
    save("character.svg", svg(W, H, "".join(body), "character sheet"))


# ---------------------------------------------------------------- footer
def footer():
    H = 160
    rng = random.Random(5)
    body = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    body.append(stars(rng, 30, W, H, 80))
    ground = "".join(
        f'<rect x="{x}" y="128" width="16" height="4" fill="{GRASS1 if (x // 16) % 2 else GRASS2}"/>'
        f'<rect x="{x}" y="132" width="16" height="28" fill="{GROUND3 if (x // 32) % 2 else GROUND2}"/>'
        for x in range(0, W, 16)
    )
    body.append(f'<rect x="0" y="128" width="{W}" height="32" fill="{GROUND2}"/>')
    body.append(scrolling(ground, W, 12))
    # coins to collect
    for i, x in enumerate(range(120, W, 140)):
        body.append(
            f'<g><rect x="{x}" y="92" width="12" height="16" fill="{YELLOW}"/>'
            f'<rect x="{x + 4}" y="96" width="4" height="8" fill="{ORANGE}"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" '
            f'dur="0.9s" begin="{i * 0.15}s" repeatCount="indefinite"/></g>'
        )
    hero = sprite(HERO, HERO_PAL, 0, 0, 4)
    body.append(
        f'<g>{bob(hero, dy=-4, dur=0.3)}<animateTransform attributeName="transform" type="translate" '
        f'from="-80 64" to="{W + 20} 64" dur="9s" repeatCount="indefinite"/></g>'
    )
    msg = "THANKS FOR VISITING!"
    body.append(text(msg, (W - text_width(msg, 4)) // 2, 22, 4, WHITE, shadow=PINK))
    sub = "★ GAME SAVED ★ SEE YOU NEXT LEVEL ★"
    body.append(blink(text(sub, (W - text_width(sub, 2)) // 2, 62, 2, YELLOW), 1.3))
    save("footer.svg", svg(W, H, "".join(body), "thanks for visiting"))


# ---------------------------------------------------------------- divider
def divider():
    H = 24
    tiles = "".join(
        f'<rect x="{x}" y="8" width="8" height="8" fill="{[PINK, CYAN, YELLOW, GREEN][(x // 24) % 4]}"/>'
        for x in range(0, W, 24)
    )
    body = scrolling(tiles, W, 20)
    save("divider.svg", svg(W, H, body, "divider"))


# ---------------------------------------------------------------- menu buttons
def button(name, label, color):
    w, h = 176, 52
    body = [pixel_box(0, 0, w, h, BG2, color, WHITE, SHADOW, 4)]
    tw = text_width(label, 2)
    arrow = text(">", (w - tw) // 2 - 16, 19, 2, color)
    body.append(blink(arrow, 0.9))
    body.append(text(label, (w - tw) // 2 + 4, 19, 2, WHITE, shadow=SHADOW))
    save(f"btn-{name}.svg", svg(w, h, "".join(body), label.lower()))


def snake_placeholder():
    path = os.path.join(OUT, "snake.svg")
    if os.path.exists(path):
        return
    H = 120
    body = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    msg = "SNAKE IS HATCHING..."
    body.append(blink(text(msg, (W - text_width(msg, 3)) // 2, 50, 3, GREEN), 1.0))
    save("snake.svg", svg(W, H, "".join(body), "contribution snake"))


# ---------------------------------------------------------------- shipped projects
PROJECTS = [
    # slug, title, tagline, tech, url label
    ("loresquare", "LORESQUARE", "MANGA LORE: THEORIES + EVIDENCE", "NEXT.JS SUPABASE STRIPE OPENAI", "LORESQUARE.COM"),
    ("amigurumi", "AMIGURUMI.AI", "CROCHET TOY PATTERNS IN 3D", "NEXT.JS THREE.JS SUPABASE PYTHON", "AMIGURUMI.AI"),
    ("crocheting", "CROCHETING.AI", "PATTERNS, LESSONS, STITCH ENGINE", "NEXT.JS 15 TYPESCRIPT SUPABASE", "CROCHETING.AI"),
    ("kvarta", "KVARTA", "COFFEE ROASTERY LANDING", "NEXT.JS SUPABASE / LIGHTHOUSE 97+", "VISIT SITE"),
]


def pixelate(slug):
    """Turn a site preview into a chunky pixel thumbnail (assets/px-<slug>.png).

    Source images live outside the repo; set PREVIEWS_DIR to rebuild them.
    """
    import base64
    import io

    png_path = os.path.join(OUT, f"px-{slug}.png")
    src_dir = os.environ.get("PREVIEWS_DIR")
    if src_dir:
        from PIL import Image

        im = Image.open(os.path.join(src_dir, f"{slug}_preview.jpg")).convert("RGB")
        im = im.crop((80, 330, 1120, 960))  # the browser screenshot inside the promo image
        small = im.resize((104, 63), Image.Resampling.BOX).quantize(colors=40, dither=Image.Dither.NONE)
        small.convert("RGB").resize((416, 252), Image.Resampling.NEAREST).save(png_path, optimize=True)
    with open(png_path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def project_card(slug, title, tagline, tech, link, accent):
    w, h = 464, 420
    img = pixelate(slug)
    body = [pixel_box(0, 0, w, h, BG2, accent, WHITE, SHADOW, 4)]
    body.append(f'<rect x="20" y="20" width="424" height="260" fill="{DEEP}"/>')
    body.append(f'<image x="24" y="24" width="416" height="252" href="data:image/png;base64,{img}" '
                f'style="image-rendering:pixelated"/>')
    # scanline sweep over the screenshot
    body.append(
        f'<rect x="24" y="24" width="416" height="8" fill="{WHITE}" opacity="0.12">'
        f'<animate attributeName="y" values="24;268;24" dur="4s" repeatCount="indefinite"/></rect>'
    )
    body.append(text(title, 24, 296, 3, WHITE, shadow=accent))
    body.append(text(tagline, 24, 332, 2, accent))
    body.append(text(tech, 24, 356, 2, GREY))
    body.append(blink(text(f"> {link}", 24, 388, 2, YELLOW), 1.0))
    save(f"proj-{slug}.svg", svg(w, h, "".join(body), title.lower()))


REPOS = [
    ("nexora", "NEXORA", "KNOWLEDGE CANVAS", "TS / NEXT.JS"),
    ("nika", "NIKA", "C++ AI ASSISTANT", "C++ / OSTIS"),
    ("amikit", "AMIKIT", "JSON TO 3D TOYS", "PYTHON"),
    ("theorydeck", "THEORYDECK", "THEORY ANALYSIS", "TS / REACT"),
    ("bitrix", "BITRIX24", "CRM API TEST TASK", "VUE.JS"),
    ("all", "ALL REPOS", "FULL GAME LIBRARY", "GITHUB"),
]


def cartridge(slug, name, desc, lang, accent):
    w, h = 304, 150
    body = []
    # cartridge silhouette
    body.append(f'<rect x="8" y="0" width="{w - 16}" height="{h}" fill="{EDGE}"/>')
    body.append(f'<rect x="12" y="4" width="{w - 24}" height="{h - 8}" fill="{BG2}"/>')
    body.append(f'<rect x="{w - 40}" y="0" width="32" height="16" fill="{BG}"/>')  # corner notch
    for i in range(6):  # grip ridges
        body.append(f'<rect x="{28 + i * 12}" y="10" width="6" height="10" fill="{EDGE}"/>')
    # label
    body.append(f'<rect x="24" y="28" width="{w - 48}" height="88" fill="{accent}"/>')
    body.append(f'<rect x="28" y="32" width="{w - 56}" height="80" fill="{BG}"/>')
    body.append(text(name, 40, 42, 2, accent, shadow=SHADOW))
    body.append(text(desc, 40, 66, 2, WHITE))
    body.append(text(lang, 40, 90, 2, GREY))
    body.append(blink(text(">", w - 52, 90, 2, YELLOW), 0.8))
    body.append(f'<rect x="40" y="{h - 26}" width="{w - 80}" height="6" fill="{EDGE}"/>')
    save(f"cart-{slug}.svg", svg(w, h, "".join(body), name.lower()))


ACHIEVEMENTS = [
    ("trophy", "ICPC", "53RD PLACE, TEAM OF 3"),
    ("medal", "OLYMPIAD", "3RD DEGREE + NATIONAL STAGE"),
    ("rocket", "SHIPPED X3", "AI PRODUCTS IN PRODUCTION"),
    ("bolt", "SPEEDRUN", "LIGHTHOUSE 97+ ON MOBILE"),
    ("brain", "SELF-TAUGHT", "MCP SERVERS IN WEEKS"),
    ("cap", "STUDENT", "BSUIR SOFTWARE ENG '28"),
]
ACH_ICONS = {
    "trophy": ["#.###.#", "#.###.#", ".#####.", "..###..", "...#...", "..###..", ".#####."],
    "medal": ["#.....#", ".#...#.", "..###..", ".#####.", ".##o##.", ".#####.", "..###.."],
    "rocket": ["...#...", "..###..", "..#o#..", "..###..", ".#####.", "##.#.##", "...#..."],
    "bolt": ["...###.", "..###..", ".###...", "#######", "...###.", "..###..", ".##...."],
    "brain": [".##.##.", "#######", "##o#o##", "#######", ".#####.", "..#.#..", "..#.#.."],
    "cap": ["...#...", ".#####.", "#######", ".#####.", ".#...#.", ".#####.", "......#"],
}


def achievements():
    cols, tw, th, gap = 2, 452, 92, 16
    rows = (len(ACHIEVEMENTS) + 1) // 2
    h = rows * (th + gap) + 24
    body = [f'<rect width="{W}" height="{h}" fill="none"/>']
    accents = [YELLOW, PINK, CYAN, ORANGE, PURPLE, GREEN]
    for i, (icon, title, sub) in enumerate(ACHIEVEMENTS):
        c, r = i % cols, i // cols
        x, y = 12 + c * (tw + gap + 8), 12 + r * (th + gap)
        a = accents[i % len(accents)]
        body.append(pixel_box(x, y, tw, th, BG2, EDGE, BG3, DEEP, 4))
        body.append(f'<rect x="{x + 16}" y="{y + 16}" width="60" height="60" fill="{BG}"/>')
        body.append(sprite(ACH_ICONS[icon], {"#": a, "o": BG}, x + 25, y + 25, 6))
        body.append(text(title, x + 92, y + 20, 3, a, shadow=SHADOW))
        body.append(text(sub, x + 92, y + 56, 2, WHITE))
        # shine sweeping across the tile
        body.append(
            f'<clipPath id="ach{i}"><rect x="{x + 4}" y="{y + 4}" width="{tw - 8}" height="{th - 8}"/></clipPath>'
            f'<g clip-path="url(#ach{i})"><rect x="{x - 20}" y="{y + 4}" width="12" height="{th - 8}" '
            f'fill="{WHITE}" opacity="0.10">'
            f'<animate attributeName="x" values="{x - 20};{x + tw};{x + tw}" keyTimes="0;0.3;1" dur="5s" '
            f'begin="{i * 0.4}s" repeatCount="indefinite"/></rect></g>'
        )
    save("achievements.svg", svg(W, h, "".join(body), "achievements"))


if __name__ == "__main__":
    banner()
    typing()
    header("about", "ABOUT ME", "heart", PINK)
    header("inventory", "INVENTORY", "chest", YELLOW)
    header("stats", "PLAYER STATS", "star", CYAN)
    header("socials", "PARTY CHAT", "mail", ORANGE)
    character_sheet()
    footer()
    divider()
    button("about", "ABOUT", PINK)
    button("projects", "QUESTS", CYAN)
    button("inventory", "ITEMS", YELLOW)
    button("stats", "STATS", GREEN)
    button("party", "PARTY", ORANGE)
    header("projects", "SHIPPED QUESTS", "sword", CYAN)
    header("achievements", "ACHIEVEMENTS", "star", YELLOW)
    header("quests", "MINI-GAME", "joy", GREEN)
    accents = [PINK, CYAN, YELLOW, ORANGE, PURPLE, GREEN]
    for i, pr in enumerate(PROJECTS):
        project_card(*pr, accents[i % 4])
    for i, rp in enumerate(REPOS):
        cartridge(*rp, accents[i])
    achievements()
    snake_placeholder()
