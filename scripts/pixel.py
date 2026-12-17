"""Tiny pixel-art toolkit for the profile README.

Everything is drawn with plain SVG rectangles/paths so the images look crisp
at any size and need no external fonts.
"""

# 5x7 bitmap font. '#' = pixel on.
FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    ",": [".....", ".....", ".....", ".....", ".##..", "..#..", ".#..."],
    ":": [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    "?": [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    ">": [".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."],
    "<": ["...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."],
    "_": [".....", ".....", ".....", ".....", ".....", ".....", "#####"],
    "'": ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."],
    "#": [".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."],
    "%": ["##..#", "##..#", "...#.", "..#..", ".#...", "#..##", "#..##"],
    "(": ["...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."],
    ")": [".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."],
    "*": [".....", "#.#.#", ".###.", "#####", ".###.", "#.#.#", "....."],
    "=": [".....", ".....", "#####", ".....", "#####", ".....", "....."],
    "&": [".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    "@": [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."],
    # custom symbols
    "♥": [".....", ".#.#.", "#####", "#####", ".###.", "..#..", "....."],
    "★": ["..#..", "..#..", "#####", ".###.", ".###.", "##.##", "#...#"],
    "♪": ["..##.", "..#.#", "..#..", "..#..", ".##..", "###..", ".#..."],
    "█": ["#####"] * 7,
}

GLYPH_W, GLYPH_H = 5, 7


def text_width(s, scale, spacing=1):
    return len(s) * (GLYPH_W + spacing) * scale - spacing * scale


def text_path(s, x, y, scale, spacing=1):
    """Return an SVG path `d` drawing string `s` with top-left at (x, y)."""
    parts = []
    cx = x
    for ch in s.upper():
        glyph = FONT.get(ch, FONT["?"])
        for row, line in enumerate(glyph):
            col = 0
            while col < GLYPH_W:
                if line[col] == "#":
                    start = col
                    while col < GLYPH_W and line[col] == "#":
                        col += 1
                    w = (col - start) * scale
                    px = cx + start * scale
                    py = y + row * scale
                    parts.append(f"M{px} {py}h{w}v{scale}h-{w}z")
                else:
                    col += 1
        cx += (GLYPH_W + spacing) * scale
    return "".join(parts)


def text(s, x, y, scale, fill, shadow=None, spacing=1, extra=""):
    """Pixel text, optionally with a hard drop shadow (retro style)."""
    out = []
    if shadow:
        out.append(f'<path d="{text_path(s, x + scale, y + scale, scale, spacing)}" fill="{shadow}"/>')
    out.append(f'<path d="{text_path(s, x, y, scale, spacing)}" fill="{fill}" {extra}/>')
    return "".join(out)


def sprite(rows, palette, x, y, scale):
    """Draw a sprite given as list of strings; each char maps to a colour."""
    out = []
    for r, line in enumerate(rows):
        c = 0
        while c < len(line):
            ch = line[c]
            if ch in palette:
                start = c
                while c < len(line) and line[c] == ch:
                    c += 1
                out.append(
                    f'<rect x="{x + start * scale}" y="{y + r * scale}" '
                    f'width="{(c - start) * scale}" height="{scale}" fill="{palette[ch]}"/>'
                )
            else:
                c += 1
    return "".join(out)


def svg(w, h, body, title=""):
    t = f"<title>{title}</title>" if title else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" aria-label="{title}">'
        f"{t}{body}</svg>\n"
    )


def pixel_box(x, y, w, h, fill, border, light, dark, b=4):
    """A chunky retro window with bevelled border."""
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{border}"/>'
        f'<rect x="{x + b}" y="{y + b}" width="{w - 2 * b}" height="{h - 2 * b}" fill="{fill}"/>'
        f'<rect x="{x + b}" y="{y + b}" width="{w - 2 * b}" height="{b}" fill="{light}"/>'
        f'<rect x="{x + b}" y="{y + b}" width="{b}" height="{h - 2 * b}" fill="{light}"/>'
        f'<rect x="{x + b}" y="{y + h - 2 * b}" width="{w - 2 * b}" height="{b}" fill="{dark}"/>'
        f'<rect x="{x + w - 2 * b}" y="{y + b}" width="{b}" height="{h - 2 * b}" fill="{dark}"/>'
    )


# ---------------------------------------------------------------- palettes
# Pick one with the PALETTE env var; "sakura" is the default.
PALETTES = {
    # pink + teal, taken from the avatar
    "sakura": dict(
        BG="#0a1214", BG2="#102024", BG3="#18323a", DEEP="#060c0e", EDGE="#2c5a63",
        SKY=["#0a1214", "#0d1a1d", "#112327", "#152d32", "#1b383d", "#2e3d4a", "#4a3f52"],
        CITY_FAR="#1a3036", CITY_NEAR="#0c191c", GROUND="#0a1416", GROUND2="#14282d", GROUND3="#18323a",
        GRASS1="#3ddbc4", GRASS2="#2bb3a0", MOON="#ffe3c4", MOON_SPOT="#e8c9a6",
        PINK="#ff8fab", CYAN="#3ddbc4", YELLOW="#ffd59e", GREEN="#a8f0c6", ORANGE="#ffa07a",
        PURPLE="#c3a6ff", WHITE="#f3eee6", GREY="#86a6ab", SHADOW="#030708",
        HERO=dict(H="#f07a9a", S="#ffd6b8", E="#1a1214", M="#d9776a", T="#2bb3a0", o="#ffa07a",
                  O="#5a2a1a", N="#c9a26b", K="#f3eee6", P="#2c3e66", B="#f3eee6"),
    ),
    # classic handheld green
    "gameboy": dict(
        BG="#0b1a0b", BG2="#0f2a12", BG3="#173d1a", DEEP="#071107", EDGE="#306230",
        SKY=["#0b1a0b", "#0d200e", "#102612", "#132d15", "#173419", "#1d3d1d", "#244722"],
        CITY_FAR="#173d1a", CITY_NEAR="#0a170a", GROUND="#0b1a0b", GROUND2="#132d15", GROUND3="#173d1a",
        GRASS1="#9bbc0f", GRASS2="#8bac0f", MOON="#c4e05a", MOON_SPOT="#9bbc0f",
        PINK="#9bbc0f", CYAN="#c4e05a", YELLOW="#e0f8a0", GREEN="#8bac0f", ORANGE="#b5d43a",
        PURPLE="#6f9a2a", WHITE="#e0f8d0", GREY="#6a8f4a", SHADOW="#041004",
        HERO=dict(H="#0f380f", S="#c4e05a", E="#0f380f", M="#306230", T="#8bac0f", o="#9bbc0f",
                  O="#0f380f", N="#306230", K="#e0f8d0", P="#306230", B="#0f380f"),
    ),
    # warm amber CRT terminal
    "amber": dict(
        BG="#120b05", BG2="#1d1209", BG3="#2c1c0e", DEEP="#0a0603", EDGE="#5a3a16",
        SKY=["#120b05", "#180e06", "#1f1208", "#29160a", "#36190c", "#4a1d0f", "#5e2411"],
        CITY_FAR="#2c1c0e", CITY_NEAR="#120b05", GROUND="#120b05", GROUND2="#24170b", GROUND3="#2c1c0e",
        GRASS1="#ffb000", GRASS2="#e08a00", MOON="#ffe0a0", MOON_SPOT="#e8c080",
        PINK="#ff6a3d", CYAN="#ffb000", YELLOW="#ffd27a", GREEN="#ffc94a", ORANGE="#ff8c1a",
        PURPLE="#e8453c", WHITE="#fff1d6", GREY="#a07c4c", SHADOW="#050200",
        HERO=dict(H="#3b2010", S="#ffd6a0", E="#1a0a04", M="#c0502a", T="#ffb000", o="#ff6a3d",
                  O="#3b2010", N="#c9a26b", K="#fff1d6", P="#5a3a16", B="#ff6a3d"),
    ),
}

import os as _os

PALETTE_NAME = _os.environ.get("PALETTE", "sakura")
_P = PALETTES[PALETTE_NAME]
globals().update({k: v for k, v in _P.items() if k != "HERO"})
HERO_PAL = _P["HERO"]

# The player: a little dev with a guitar (16x16)
HERO = [
    "................",
    ".....HHHHHH.....",
    "...HHHHHHHHHH...",
    "....HHSSSSHH....",
    "....HSSSSSSH....",
    "....SSESSESS....",
    "....SSSSSSSS....",
    ".....SSMMSS.....",
    "......SSSS......",
    "....TTTTTTTT....",
    "...TTTTTTTTTT...",
    "...SToooooTTT...",
    "...SooOOooNNNNNK",
    "....oooooo.TT...",
    ".....PPPPPP.....",
    ".....BB..BB.....",
]
