"""Build assets/stats.svg: a pixel-art "player stats" card from live GitHub data.

Runs in GitHub Actions (see .github/workflows/pixel-profile.yml) with
GITHUB_TOKEN set. Without a token it renders a "loading" placeholder.

    GITHUB_TOKEN=... GH_USER=pasteteee python scripts/stats_card.py
"""

import datetime as dt
import json
import os
import urllib.request

from pixel import (
    BG, BG2, BG3, PINK, CYAN, YELLOW, GREEN, ORANGE, WHITE, GREY, SHADOW,
    svg, text, text_width, pixel_box,
)

USER = os.environ.get("GH_USER", "pasteteee")
TOKEN = os.environ.get("GITHUB_TOKEN")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "stats.svg")
W, H = 960, 380

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    u = data["data"]["user"]
    repos = u["repositories"]["nodes"]
    langs = {}
    for repo in repos:
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            size, color = langs.get(name, (0, e["node"]["color"] or GREY))
            langs[name] = (size + e["size"], color)
    days = [d for w in u["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    days.sort(key=lambda d: d["date"])
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        longest = max(longest, run)
    current = 0
    today = dt.date.today().isoformat()
    for d in reversed(days):
        if d["date"] == today and not d["contributionCount"]:
            continue  # today isn't over yet
        if d["contributionCount"]:
            current += 1
        else:
            break
    return {
        "contrib": u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "commits": u["contributionsCollection"]["totalCommitContributions"],
        "prs": u["pullRequests"]["totalCount"],
        "issues": u["issues"]["totalCount"],
        "repos": u["repositories"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in repos),
        "followers": u["followers"]["totalCount"],
        "streak": current,
        "best": longest,
        "langs": sorted(langs.items(), key=lambda kv: -kv[1][0])[:6],
    }


def level(contrib):
    """Every level needs a bit more XP than the last."""
    lvl, need, xp = 1, 25, contrib
    while xp >= need:
        xp -= need
        lvl += 1
        need = int(need * 1.25)
    return lvl, xp, need


def render(d):
    body = [pixel_box(0, 0, W, H, BG, BG3, "#4d3a8a", "#140d29", 6)]
    # ---- left panel: player stats
    body.append(text("CHARACTER", 32, 30, 3, CYAN, shadow=SHADOW))
    if d:
        lvl, xp, need = level(d["contrib"])
        body.append(text(f"LVL {lvl}", 452 - text_width(f"LVL {lvl}", 3), 30, 3, YELLOW, shadow=SHADOW))
        # XP bar
        bx, by, bw = 32, 70, 420
        body.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="20" fill="#140d29"/>')
        fill = max(8, int((bw - 8) * xp / need))
        body.append(
            f'<rect x="{bx + 4}" y="{by + 4}" width="0" height="12" fill="{GREEN}">'
            f'<animate attributeName="width" from="0" to="{fill}" dur="1.5s" begin="0.3s" fill="freeze"/></rect>'
        )
        body.append(text(f"XP {xp}/{need}", bx + bw - text_width(f"XP {xp}/{need}", 2) - 0, by + 28, 2, GREY))
        rows = [
            ("★", "STARS EARNED", d["stars"], YELLOW),
            ("+", "COMMITS (1Y)", d["commits"], CYAN),
            (">", "PULL REQUESTS", d["prs"], PINK),
            ("!", "ISSUES", d["issues"], ORANGE),
            ("#", "REPOSITORIES", d["repos"], GREEN),
            ("♥", "FOLLOWERS", d["followers"], PINK),
            ("*", "STREAK / BEST", f"{d['streak']}/{d['best']}D", YELLOW),
        ]
    else:
        body.append(text("LVL ??", 452 - text_width("LVL ??", 3), 30, 3, YELLOW, shadow=SHADOW))
        rows = [(c, n, "???", col) for c, n, col in [
            ("★", "STARS EARNED", YELLOW), ("+", "COMMITS (1Y)", CYAN), (">", "PULL REQUESTS", PINK),
            ("!", "ISSUES", ORANGE), ("#", "REPOSITORIES", GREEN), ("♥", "FOLLOWERS", PINK),
            ("*", "STREAK / BEST", YELLOW)]]
    y = 128
    for i, (icon, name, val, col) in enumerate(rows):
        val = str(val)
        body.append(
            f'{text(icon, 32, y, 3, col)}{text(name, 64, y + 4, 2, WHITE)}'
            f'{text(val, 452 - text_width(val, 3), y, 3, col)}'
        )
        y += 32
    # divider
    for yy in range(28, H - 28, 12):
        body.append(f'<rect x="484" y="{yy}" width="4" height="6" fill="#4d3a8a"/>')
    # ---- right panel: languages
    body.append(text("SPELLBOOK", 516, 30, 3, PINK, shadow=SHADOW))
    body.append(text("TOP LANGUAGES", 516, 62, 2, GREY))
    if d and d["langs"]:
        total = sum(s for _, (s, _) in d["langs"])
        y = 100
        for i, (name, (size, color)) in enumerate(d["langs"]):
            pct = size * 100 / total
            label = f"{pct:.0f}%"
            body.append(text(name[:14], 516, y, 2, WHITE))
            body.append(text(label, 928 - text_width(label, 2), y, 2, color))
            bw = 412
            body.append(f'<rect x="516" y="{y + 20}" width="{bw}" height="12" fill="#140d29"/>')
            segs = bw // 12
            n = max(1, round(segs * pct / 100))
            seg = "".join(
                f'<rect x="{516 + s * 12}" y="{y + 20}" width="10" height="12" fill="{color}"/>' for s in range(n)
            )
            body.append(seg)
            y += 42
    else:
        body.append(text("LOADING SPELLS...", 516, 120, 2, WHITE))
        body.append(text("THE GITHUB ACTION FILLS", 516, 160, 2, GREY))
        body.append(text("THIS CARD ONCE A DAY", 516, 184, 2, GREY))
    stamp = f"UPDATED {dt.date.today().isoformat()}" if d else "WAITING FOR FIRST RUN"
    body.append(text(stamp, W - 32 - text_width(stamp, 2), H - 34, 2, GREY))
    return svg(W, H, "".join(body), "pasteteee github stats")


if __name__ == "__main__":
    data = fetch() if TOKEN else None
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(data))
    print("wrote", OUT, "(live data)" if data else "(placeholder)")
