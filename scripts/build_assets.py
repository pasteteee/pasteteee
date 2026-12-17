"""Generate the static pixel-art SVGs used by README.md.

Run:  python scripts/build_assets.py
"""

import os
import random

from pixel import (
    BG, BG2, BG3, PINK, CYAN, YELLOW, GREEN, ORANGE, WHITE, GREY, SHADOW,
    HERO, HERO_PAL, sprite, svg, text, text_width, pixel_box,
)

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
            shade = "#d9c98f"
        rects.append(f'<rect x="{cx + xx * scale}" y="{cy + yy * scale}" width="{scale}" height="{scale}" fill="{shade}"/>')
    return "".join(rects)


# ---------------------------------------------------------------- banner
def banner():
    rng = random.Random(7)
    H = 320
    body = []
    bands = [BG, "#140d29", BG2, "#22164a", BG3, "#3a1f5e", "#4d2466"]
    band_h = 28
    for i, c in enumerate(bands):
        body.append(f'<rect x="0" y="{i * band_h}" width="{W}" height="{H - i * band_h}" fill="{c}"/>')
    body.append(stars(rng, 70, W, H, 190))
    body.append(moon(860, 64, 7, "#fff3b0"))
    # far mountains / city layers with parallax
    far = skyline(random.Random(3), W, 268, "#2b1b52", "#5b4a9a", 40, 110, windows=False)
    near = skyline(random.Random(11), W, 276, "#170f30", YELLOW, 30, 90)
    body.append(scrolling(far, W, 60))
    body.append(scrolling(near, W, 30))
    # ground
    body.append(f'<rect x="0" y="272" width="{W}" height="48" fill="#120c26"/>')
    ground = "".join(
        f'<rect x="{x}" y="272" width="16" height="4" fill="{GREEN if (x // 16) % 2 else "#3bbf5a"}"/>'
        f'<rect x="{x + 8}" y="284" width="4" height="4" fill="#2a1b52"/>'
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
    title = "PASTETEEE"
    s = 9
    tx = 268
    body.append(text(title, tx, 52, s, WHITE, shadow=PINK))
    body.append(text("PLAYER 1 : PAVEL", tx, 140, 3, YELLOW, shadow=SHADOW))
    body.append(text("FULL-STACK DEV ★ GUITARIST ★ FOREVER STUDENT", tx, 172, 2, GREY))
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
        "BUILDING THINGS THAT ACTUALLY HELP PEOPLE",
        "REACT + NODE + TYPESCRIPT ON THE KEYBOARD",
        "C / C++ / C# WHEN THINGS GET LOW-LEVEL",
        "GUITAR IN ONE HAND, CODE IN THE OTHER ♪",
        "TEAMWORK > SOLO RUNS",
        "PHILOSOPHY NERD. FOREVER STUDENT.",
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
    body.append(pixel_box(0, 0, W, H, BG, BG3, "#4d3a8a", "#140d29", 4))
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
    body = [pixel_box(0, 4, W, H - 8, BG2, BG3, "#4d3a8a", "#140d29", 4)]
    body.append(sprite(rows, pal, 24, (H - len(rows) * 5) // 2, 5))
    body.append(text(label, 76, 18, 4, color, shadow=SHADOW))
    tw = 76 + text_width(label, 4)
    # dotted trail to the right, with a running sparkle
    for x in range(tw + 24, W - 60, 16):
        body.append(f'<rect x="{x}" y="30" width="8" height="4" fill="#4d3a8a"/>')
    body.append(
        f'<g>{text("★", W - 52, 18, 4, YELLOW)}<animate attributeName="opacity" values="1;0.2;1" '
        f'dur="1.4s" repeatCount="indefinite"/></g>'
    )
    save(f"h-{name}.svg", svg(W, H, "".join(body), label.lower()))


# ---------------------------------------------------------------- character sheet
def character_sheet():
    H = 360
    body = [pixel_box(0, 0, W, H, BG, BG3, "#4d3a8a", "#140d29", 6)]
    # portrait frame
    body.append(pixel_box(28, 28, 216, 216, BG2, CYAN, "#9af8ff", "#1d8f99", 4))
    body.append(bob(sprite(HERO, HERO_PAL, 56, 60, 10), dy=-10, dur=1.0))
    body.append(text("PAVEL", 28, 262, 4, WHITE, shadow=PINK))
    body.append(text("CLASS: DEV + BARD", 28, 302, 2, YELLOW))
    body.append(text("HOME: GITHUB.COM", 28, 326, 2, GREY))
    # stats
    stats = [
        ("TEAMWORK", 95, PINK),
        ("CLEAN CODE", 88, CYAN),
        ("CURIOSITY", 99, YELLOW),
        ("GUITAR", 80, ORANGE),
        ("PHILOSOPHY", 76, "#b48cff"),
        ("HELPFULNESS", 93, GREEN),
    ]
    x0, y = 290, 40
    bar_x, bar_w = 520, 400
    body.append(text("ATTRIBUTES", x0, y - 4, 3, WHITE, shadow=SHADOW))
    y += 36
    for i, (name, val, col) in enumerate(stats):
        body.append(text(name, x0, y, 3, col))
        body.append(f'<rect x="{bar_x}" y="{y - 4}" width="{bar_w}" height="28" fill="#140d29"/>')
        segs = bar_w // 20
        filled = round(segs * val / 100)
        for s in range(segs):
            body.append(f'<rect x="{bar_x + 4 + s * 20}" y="{y}" width="16" height="20" fill="#2a1b52"/>')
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
    body.append(blink(text("+ SKILL POINTS AVAILABLE: INFINITE", x0, H - 36, 2, GREEN), 1.2))
    save("character.svg", svg(W, H, "".join(body), "character sheet"))


# ---------------------------------------------------------------- footer
def footer():
    H = 160
    rng = random.Random(5)
    body = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    body.append(stars(rng, 30, W, H, 80))
    ground = "".join(
        f'<rect x="{x}" y="128" width="16" height="4" fill="{GREEN if (x // 16) % 2 else "#3bbf5a"}"/>'
        f'<rect x="{x}" y="132" width="16" height="28" fill="{"#2a1b52" if (x // 32) % 2 else "#22164a"}"/>'
        for x in range(0, W, 16)
    )
    body.append(f'<rect x="0" y="128" width="{W}" height="32" fill="#22164a"/>')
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


if __name__ == "__main__":
    banner()
    typing()
    header("about", "ABOUT ME", "heart", PINK)
    header("inventory", "INVENTORY", "chest", YELLOW)
    header("stats", "PLAYER STATS", "star", CYAN)
    header("quests", "SIDE QUESTS", "sword", GREEN)
    header("socials", "PARTY CHAT", "mail", ORANGE)
    character_sheet()
    footer()
    divider()
    button("about", "ABOUT", PINK)
    button("inventory", "ITEMS", YELLOW)
    button("stats", "STATS", CYAN)
    button("quests", "QUESTS", GREEN)
    button("party", "PARTY", ORANGE)
    snake_placeholder()
