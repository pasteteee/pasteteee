"""Build the profile README and its images.

    python scripts/build_profile.py            # header, project cards, stack, README
    python scripts/build_profile.py stats      # stats card (needs GITHUB_TOKEN, run by the workflow)

Project screenshots are read from assets/shots/*.jpg. Stack icons come from
Simple Icons (CC0), stored in assets/icons/.
"""

import base64
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.join(os.path.dirname(__file__), "..")
A = os.path.join(ROOT, "assets")
USER = os.environ.get("GH_USER", "pasteteee")

# ---------------------------------------------------------------- design tokens
BG = "#0d1117"        # GitHub dark page
CARD = "#151b23"
CARD2 = "#1c2430"
LINE = "#2a3340"
INK = "#f0f3f6"
MUTE = "#8b96a5"
ACCENT = "#7c9cff"    # soft indigo
ACCENT2 = "#c58bff"   # violet
GOOD = "#4ade80"
FONT = "'Segoe UI', -apple-system, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"


def esc(s):
    return html.escape(s, quote=True)


def svg(w, h, body, title, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'
            f'<style>text{{font-family:{FONT}}} .mono{{font-family:{MONO}}}</style>'
            f'<defs>{defs}</defs>{body}</svg>\n')


def save(name, content):
    path = os.path.join(A, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def fade(delay, dy=8):
    return (f'<animate attributeName="opacity" from="0" to="1" dur="0.6s" begin="{delay}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 {dy}" to="0 0" '
            f'dur="0.6s" begin="{delay}s" fill="freeze"/>')


# ---------------------------------------------------------------- header
def header():
    W, H = 960, 300
    defs = (
        f'<radialGradient id="g1" cx="0.82" cy="0.15" r="0.6"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0.35"/>'
        f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="g2" cx="0.95" cy="0.95" r="0.55"><stop offset="0" stop-color="{ACCENT2}" stop-opacity="0.28"/>'
        f'<stop offset="1" stop-color="{ACCENT2}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{INK}"/>'
        f'<stop offset="0.55" stop-color="{INK}"/><stop offset="1" stop-color="{ACCENT}"/></linearGradient>'
        f'<linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT2}"/></linearGradient>'
        f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{LINE}"/></pattern>'
        f'<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
    )
    b = [f'<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{CARD}"/>'
         f'<rect width="{W}" height="{H}" fill="url(#dots)" opacity="0.7"/>'
         f'<rect width="{W}" height="{H}" fill="url(#g1)"><animate attributeName="opacity" values="1;0.55;1" dur="7s" repeatCount="indefinite"/></rect>'
         f'<rect width="{W}" height="{H}" fill="url(#g2)"><animate attributeName="opacity" values="0.6;1;0.6" dur="9s" repeatCount="indefinite"/></rect>'
         f'</g><rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{LINE}"/>']
    b.append(f'<g opacity="0">{fade(0.1)}<text x="56" y="76" fill="{MUTE}" font-size="18" class="mono">hi, i\'m</text></g>')
    b.append(f'<g opacity="0">{fade(0.25)}<text x="52" y="148" fill="url(#name)" font-size="68" font-weight="800" '
             f'letter-spacing="-1.5">Pavel Ivanov</text></g>')
    b.append(f'<g opacity="0">{fade(0.4)}<text x="56" y="192" fill="{INK}" font-size="24" font-weight="600">'
             f'Full-stack AI developer <tspan fill="{MUTE}" font-weight="400">at</tspan> Pyxl.ai</text></g>')
    b.append(f'<g opacity="0">{fade(0.55)}<text x="56" y="226" fill="{MUTE}" font-size="18">'
             f'I take web products from an idea to production.</text></g>')
    # accent bar that grows in
    b.append(f'<rect x="56" y="252" width="0" height="4" rx="2" fill="url(#bar)">'
             f'<animate attributeName="width" from="0" to="120" dur="0.8s" begin="0.7s" fill="freeze"/></rect>')
    # status pill
    pill = "Shipping at Pyxl.ai · Minsk"
    pw = 18 + len(pill) * 8.2 + 22
    x = W - 48 - pw
    b.append(f'<g opacity="0">{fade(0.8, 0)}<rect x="{x}" y="48" width="{pw}" height="36" rx="18" fill="{BG}" '
             f'fill-opacity="0.6" stroke="{LINE}"/><circle cx="{x + 20}" cy="66" r="5" fill="{GOOD}">'
             f'<animate attributeName="r" values="5;7;5" dur="2s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;0.5;1" dur="2s" repeatCount="indefinite"/></circle>'
             f'<text x="{x + 34}" y="71" fill="{INK}" font-size="15">{esc(pill)}</text></g>')
    # floating code chips on the right
    chips = [("next.js", 640, 150, 0), ("supabase", 760, 196, 1.2), ("llm + rag", 650, 236, 0.6), ("three.js", 800, 128, 1.8)]
    for label, cx, cy, d in chips:
        w = 26 + len(label) * 9
        b.append(f'<g opacity="0">{fade(1 + d / 3, 0)}<g><rect x="{cx}" y="{cy}" width="{w}" height="32" rx="8" '
                 f'fill="{CARD2}" stroke="{LINE}"/><text x="{cx + 13}" y="{cy + 21}" fill="{ACCENT}" font-size="14" '
                 f'class="mono">{label}</text><animateTransform attributeName="transform" type="translate" '
                 f'values="0 0;0 -6;0 0" dur="5s" begin="{d}s" repeatCount="indefinite"/></g></g>')
    save("header.svg", svg(W, H, "".join(b), "Pavel Ivanov, full-stack AI developer at Pyxl.ai", defs))


# ---------------------------------------------------------------- section titles
def section_title(slug, label, hint):
    W, H = 960, 56
    b = [f'<rect x="0" y="14" width="4" height="28" rx="2" fill="url(#bar)"/>',
         f'<text x="20" y="38" fill="{INK}" font-size="24" font-weight="700">{esc(label)}</text>',
         f'<text x="{W}" y="38" fill="{MUTE}" font-size="14" text-anchor="end" class="mono">{esc(hint)}</text>',
         f'<rect x="0" y="54" width="{W}" height="1" fill="{LINE}"/>']
    defs = (f'<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACCENT}"/>'
            f'<stop offset="1" stop-color="{ACCENT2}"/></linearGradient>')
    save(f"title-{slug}.svg", svg(W, H, "".join(b), label, defs))


# ---------------------------------------------------------------- project cards
PROJECTS = [
    dict(slug="loresquare", name="LoreSquare", url="https://loresquare.com", host="loresquare.com", color="#e5484d",
         desc="Manga lore platform: canon search, evidence, theory ratings.",
         tags=["Next.js", "Supabase", "Stripe", "OpenAI"]),
    dict(slug="amigurumi", name="amigurumi.ai", url="https://amigurumi.ai", host="amigurumi.ai", color="#30a46c",
         desc="Crochet toy patterns with interactive 3D models.",
         tags=["Next.js", "Three.js", "Supabase", "Python"]),
    dict(slug="crocheting", name="crocheting.ai", url="https://crocheting.ai", host="crocheting.ai", color="#e0a030",
         desc="Patterns and lessons on a TypeScript stitch engine.",
         tags=["Next.js 15", "TypeScript", "Supabase"]),
    dict(slug="kvarta", name="Kvarta", url="https://coffee-site-gamma-ecru.vercel.app", host="coffee roastery",
         color="#d1784b", desc="Coffee roastery landing. Lighthouse 97+ on mobile.",
         tags=["Next.js", "Supabase", "Vercel"]),
]


def project_card(p):
    W, H = 472, 420
    with open(os.path.join(A, "shots", f"{p['slug']}.jpg"), "rb") as f:
        img = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
    defs = (f'<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>'
            f'<clipPath id="i"><rect x="16" y="16" width="{W - 32}" height="250" rx="8"/></clipPath>'
            f'<linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0.6" stop-color="{CARD}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{CARD}" stop-opacity="0.85"/></linearGradient>')
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{CARD}"/>'
         f'<rect width="{W}" height="4" fill="{p["color"]}"/></g>',
         f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{LINE}"/>',
         f'<g clip-path="url(#i)"><image x="16" y="16" width="{W - 32}" height="250" href="{img}" '
         f'preserveAspectRatio="xMidYMin slice"/><rect x="16" y="16" width="{W - 32}" height="250" fill="url(#sh)"/></g>',
         f'<rect x="28" y="232" width="{20 + len(p["host"]) * 7.6}" height="24" rx="12" fill="{BG}" fill-opacity="0.8"/>'
         f'<circle cx="40" cy="244" r="4" fill="{GOOD}"/>'
         f'<text x="50" y="249" fill="{INK}" font-size="12.5" class="mono">{esc(p["host"])}</text>',
         f'<text x="20" y="306" fill="{INK}" font-size="24" font-weight="700">{esc(p["name"])}</text>',
         f'<text x="{W - 20}" y="306" fill="{p["color"]}" font-size="15" font-weight="600" text-anchor="end">Open ↗</text>',
         f'<text x="20" y="336" fill="{MUTE}" font-size="15">{esc(p["desc"])}</text>']
    x = 20
    for t in p["tags"]:
        w = 20 + len(t) * 7.4
        b.append(f'<rect x="{x}" y="364" width="{w}" height="28" rx="14" fill="{CARD2}" stroke="{LINE}"/>'
                 f'<text x="{x + w / 2}" y="383" fill="{INK}" font-size="13" text-anchor="middle">{esc(t)}</text>')
        x += w + 8
    save(f"project-{p['slug']}.svg", svg(W, H, "".join(b), f"{p['name']}: {p['desc']}", defs))


# ---------------------------------------------------------------- stack grid
STACK = [
    ("Frontend", [("Next.js", "nextdotjs"), ("React", "react"), ("TypeScript", "typescript"),
                  ("JavaScript", "javascript"), ("Tailwind", "tailwindcss"), ("Vue", "vuedotjs")]),
    ("Backend & data", [("Node.js", "nodedotjs"), ("Supabase", "supabase"), ("PostgreSQL", "postgresql"),
                        ("MySQL", "mysql"), ("Stripe", "stripe"), ("Vercel", "vercel")]),
    ("AI & 3D", [("Claude", "claude"), ("MCP", "modelcontextprotocol"), ("Cursor", "cursor"),
                 ("Three.js", "threedotjs"), ("Python", "python"), ("C++", "cplusplus")]),
    ("Product & PM", [("Jira", "jira"), ("Figma", "figma"), ("PostHog", "posthog"),
                      ("Search Console", "googlesearchconsole"), ("Git", "git"), ("C#", "dotnet")]),
]


def icon(slug):
    with open(os.path.join(A, "icons", f"{slug}.svg"), encoding="utf-8") as f:
        s = f.read()
    path = re.search(r'<path d="([^"]+)"', s).group(1)
    with open(os.path.join(A, "icons", "colors.json"), encoding="utf-8") as f:
        hexes = json.load(f)
    col = "#" + hexes[slug]
    # brand colours that vanish on a dark card become white
    r, g, bb = (int(col[i:i + 2], 16) for i in (1, 3, 5))
    if 0.2126 * r + 0.7152 * g + 0.0722 * bb < 70:
        col = INK
    return path, col


def stack():
    W = 960
    colw, row_h, top = 232, 62, 48
    H = top + 6 * row_h + 16
    b = []
    for c, (group, items) in enumerate(STACK):
        x = c * (colw + 10)
        b.append(f'<rect x="{x + 0.5}" y="0.5" width="{colw - 1}" height="{H - 1}" rx="14" fill="{CARD}" stroke="{LINE}"/>')
        b.append(f'<text x="{x + 20}" y="32" fill="{MUTE}" font-size="13" font-weight="600" letter-spacing="1.2">'
                 f'{esc(group.upper())}</text>')
        for r, (label, slug) in enumerate(items):
            y = top + r * row_h
            path, col = icon(slug)
            b.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur="0.4s" '
                     f'begin="{0.1 + c * 0.12 + r * 0.06:.2f}s" fill="freeze"/>'
                     f'<rect x="{x + 14}" y="{y}" width="{colw - 28}" height="50" rx="10" fill="{CARD2}"/>'
                     f'<g transform="translate({x + 28} {y + 13}) scale(1)"><path d="{path}" fill="{col}"/></g>'
                     f'<text x="{x + 66}" y="{y + 31}" fill="{INK}" font-size="16" font-weight="500">{esc(label)}</text></g>')
    save("stack.svg", svg(W, H, "".join(b), "Tech stack"))


# ---------------------------------------------------------------- stats card
QUERY = """query($login:String!){user(login:$login){followers{totalCount} pullRequests{totalCount}
repositories(ownerAffiliations:OWNER,isFork:false,first:100,privacy:PUBLIC){totalCount nodes{stargazerCount
languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
contributionsCollection{totalCommitContributions contributionCalendar{totalContributions
weeks{contributionDays{date contributionCount}}}}}}"""


def fetch_stats(token):
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
                                 headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    u = data["data"]["user"]
    langs = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            s, c = langs.get(n, (0, e["node"]["color"] or MUTE))
            langs[n] = (s + e["size"], c)
    cal = u["contributionsCollection"]["contributionCalendar"]
    days = sorted((d for w in cal["weeks"] for d in w["contributionDays"]), key=lambda d: d["date"])
    return {
        "contrib": cal["totalContributions"],
        "commits": u["contributionsCollection"]["totalCommitContributions"],
        "prs": u["pullRequests"]["totalCount"],
        "repos": u["repositories"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
        "langs": sorted(langs.items(), key=lambda kv: -kv[1][0])[:5],
        "days": [d["contributionCount"] for d in days][-182:],
    }


def stats_card(d):
    W, H = 960, 250
    b = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{CARD}" stroke="{LINE}"/>']
    nums = [("Contributions", "past year", d and d["contrib"]), ("Commits", "past year", d and d["commits"]),
            ("Pull requests", "all time", d and d["prs"]), ("Public repos", "", d and d["repos"])]
    for i, (lab, sub, v) in enumerate(nums):
        x = 28 + (i % 2) * 210
        y = 28 + (i // 2) * 104
        b.append(f'<text x="{x}" y="{y + 44}" fill="{INK}" font-size="40" font-weight="800">{v if v is not None else "…"}</text>')
        b.append(f'<text x="{x}" y="{y + 70}" fill="{MUTE}" font-size="14">{lab}'
                 f'{f" · {sub}" if sub else ""}</text>')
    # contribution sparkline (last 26 weeks)
    b.append(f'<rect x="456" y="24" width="1" height="{H - 48}" fill="{LINE}"/>')
    b.append(f'<text x="484" y="48" fill="{MUTE}" font-size="13" font-weight="600" letter-spacing="1.2">LAST 6 MONTHS</text>')
    if d:
        days = d["days"]
        weeks = [sum(days[i:i + 7]) for i in range(0, len(days), 7)]
        mx = max(weeks) or 1
        for i, wv in enumerate(weeks):
            h = max(3, 110 * wv / mx)
            b.append(f'<rect x="{484 + i * 17}" y="{172 - h}" width="12" height="{h}" rx="3" fill="{ACCENT}" '
                     f'opacity="{0.35 + 0.65 * wv / mx:.2f}"/>')
        langs = d["langs"]
        total = sum(s for _, (s, _) in langs) or 1
        x = 484
        for n, (s, c) in langs:
            w = 448 * s / total
            b.append(f'<rect x="{x:.1f}" y="190" width="{max(w - 2, 1):.1f}" height="8" rx="4" fill="{c}"/>')
            x += w
        x = 484
        for n, (s, c) in langs[:4]:
            lab = f"{n} {100 * s / total:.0f}%"
            b.append(f'<circle cx="{x + 5}" cy="221" r="5" fill="{c}"/><text x="{x + 15}" y="226" fill="{MUTE}" '
                     f'font-size="13">{esc(lab)}</text>')
            x += 22 + len(lab) * 7.4
    else:
        b.append(f'<text x="484" y="120" fill="{MUTE}" font-size="15">Filled in by the daily GitHub Action.</text>')
    stamp = f"updated {dt.date.today().isoformat()}" if d else "waiting for first run"
    b.append(f'<text x="28" y="{H - 16}" fill="{LINE}" font-size="11" class="mono">{stamp}</text>')
    save("stats.svg", svg(W, H, "".join(b), "GitHub activity"))


# ---------------------------------------------------------------- README
def readme():
    def title(slug, alt):
        return f'<img src="assets/title-{slug}.svg" width="100%" alt="{alt}"/>'

    cards = []
    for i, p in enumerate(PROJECTS):
        cards.append(f'<a href="{p["url"]}"><img src="assets/project-{p["slug"]}.svg" width="49%" '
                     f'alt="{esc(p["name"])}: {esc(p["desc"])}"/></a>')
    md = f"""<div align="center">

<img src="assets/header.svg" width="100%" alt="Pavel Ivanov. Full-stack AI developer at Pyxl.ai. I take web products from an idea to production."/>

<a href="https://t.me/pasteteee"><img src="https://img.shields.io/badge/Telegram-@pasteteee-26A5E4?style=flat-square&logo=telegram&logoColor=white&labelColor={CARD[1:]}" alt="Telegram"/></a>
<a href="mailto:pavel.meiruz@gmail.com"><img src="https://img.shields.io/badge/Email-pavel.meiruz@gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white&labelColor={CARD[1:]}" alt="Email"/></a>
<a href="https://discord.gg/pasteteeee"><img src="https://img.shields.io/badge/Discord-pasteteeee-5865F2?style=flat-square&logo=discord&logoColor=white&labelColor={CARD[1:]}" alt="Discord"/></a>
<a href="https://instagram.com/pavel.meiruz"><img src="https://img.shields.io/badge/Instagram-pavel.meiruz-E4405F?style=flat-square&logo=instagram&logoColor=white&labelColor={CARD[1:]}" alt="Instagram"/></a>
<img src="https://komarev.com/ghpvc/?username=pasteteee&label=Profile%20views&color=7c9cff&style=flat-square" alt="Profile views"/>

</div>

{title("about", "About")}

<table>
<tr>
<td width="50%" valign="top">

**🛠 What I do**

- Build web products at **[Pyxl.ai](https://pyxl.ai)** (since Dec 2025), from the first idea to production
- Next.js, React and TypeScript on the front, Supabase, PostgreSQL and Stripe on the back
- AI features: LLM integrations, RAG and my own MCP servers
- Interactive 3D with Three.js / React Three Fiber

</td>
<td width="50%" valign="top">

**🧭 How I work**

- Split work into tasks, start with an MVP, watch the deadlines
- Pick the next task based on data from Search Console, Yandex Webmaster and PostHog
- Moving toward **project management**: I like owning the whole result
- 🎓 Software Engineering at **BSUIR**, Minsk · class of 2028

</td>
</tr>
</table>

{title("projects", "Featured projects")}

<div align="center">

{cards[0]}
{cards[1]}
{cards[2]}
{cards[3]}

</div>

<details>
<summary><b>More repositories</b></summary>
<br/>

| Project | What it is | Stack |
|:--|:--|:--|
| [Nexora](https://github.com/pasteteee/nexora) | Knowledge canvas with an AI assistant, built in Scrum sprints | Next.js, TypeScript, Supabase |
| [NIKA](https://github.com/pasteteee/nika) | Intelligent assistant, together with OSTIS | C++ |
| [amikit](https://github.com/pasteteee/amikit) | Builds a 3D crochet toy and its pattern from a JSON spec | Python |
| [TheoryDeck](https://github.com/pasteteee/theorydesk-project) | Platform for analysing theories and arguments | TypeScript, React |
| [Bitrix24 test task](https://github.com/pasteteee/test-bitrix24-proj) | Bitrix24 API integration | Vue.js |
| [All repositories →](https://github.com/pasteteee?tab=repositories) | | |

</details>

{title("stack", "Tech stack")}

<img src="assets/stack.svg" width="100%" alt="Tech stack: Next.js, React, TypeScript, JavaScript, Tailwind, Vue, Node.js, Supabase, PostgreSQL, MySQL, Stripe, Vercel, Claude, MCP, Cursor, Three.js, Python, C++, Jira, Figma, PostHog, Search Console, Git, C#"/>

{title("achievements", "Achievements")}

| Achievement | Details |
|:--|:--|
| 🚀 **3 products in production** | LoreSquare, amigurumi.ai and crocheting.ai, from idea to release |
| 🏆 **ICPC** | 53rd place, team of three |
| 🥉 **Informatics olympiad** | 3rd-degree diploma at the regional stage, reached the national stage |
| ⚡ **Lighthouse 97+** | on mobile for the Kvarta landing page |

{title("activity", "GitHub activity")}

<a href="https://github.com/pasteteee?tab=repositories"><img src="assets/stats.svg" width="100%" alt="GitHub activity, refreshed daily"/></a>

<p align="center"><sub>Updated daily by a GitHub Action · Off-duty: guitar 🎸 and philosophy 📖</sub></p>
"""
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(md)


if __name__ == "__main__":
    if sys.argv[1:] == ["stats"]:
        tok = os.environ.get("GITHUB_TOKEN")
        stats_card(fetch_stats(tok) if tok else None)
    else:
        header()
        for slug, label, hint in [("about", "About", "whoami"), ("projects", "Featured projects", "ls ~/shipped"),
                                  ("stack", "Tech stack", "cat stack.txt"), ("achievements", "Achievements", "git log --wins"),
                                  ("activity", "GitHub activity", "updated daily")]:
            section_title(slug, label, hint)
        for p in PROJECTS:
            project_card(p)
        stack()
        if not os.path.exists(os.path.join(A, "stats.svg")):
            stats_card(None)
        readme()
        print("built")
