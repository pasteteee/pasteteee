"""Write README.md. Badge colours follow the active palette (PALETTE env var).

Run:  python scripts/build_readme.py
"""

import os

from pixel import BG2, PINK, CYAN, YELLOW, GREEN, ORANGE, PURPLE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def hx(c):
    return c.lstrip("#")


def badge(label, logo, url, accent):
    q = f"style=for-the-badge&labelColor={hx(BG2)}&color={hx(BG2)}"
    if logo:
        q += f"&logo={logo}&logoColor={hx(accent)}"
    lab = label.replace("-", "--").replace(" ", "%20").replace("#", "%23").replace("+", "%2B")
    return (f'<a href="{url}"><img src="https://img.shields.io/badge/{lab}-{hx(BG2)}?{q}" '
            f'alt="{label}"/></a>')


GROUPS = [
    ("⚔️ FRONTEND", PINK, [
        ("Next.js", "nextdotjs", "https://nextjs.org/"),
        ("React", "react", "https://react.dev/"),
        ("TypeScript", "typescript", "https://www.typescriptlang.org/"),
        ("JavaScript", "javascript", "https://developer.mozilla.org/docs/Web/JavaScript"),
        ("Tailwind CSS", "tailwindcss", "https://tailwindcss.com/"),
        ("Vue.js", "vuedotjs", "https://vuejs.org/"),
        ("HTML5", "html5", "https://developer.mozilla.org/docs/Web/HTML"),
        ("CSS", "css", "https://developer.mozilla.org/docs/Web/CSS"),
    ]),
    ("🛡️ BACKEND + DATA", CYAN, [
        ("Node.js", "nodedotjs", "https://nodejs.org/"),
        ("Supabase", "supabase", "https://supabase.com/"),
        ("PostgreSQL", "postgresql", "https://www.postgresql.org/"),
        ("MySQL", "mysql", "https://www.mysql.com/"),
        ("Stripe", "stripe", "https://stripe.com/"),
        ("Vercel", "vercel", "https://vercel.com/"),
    ]),
    ("🧪 AI MAGIC", YELLOW, [
        ("OpenAI API", None, "https://platform.openai.com/"),
        ("Claude", "claude", "https://claude.ai/"),
        ("MCP", "modelcontextprotocol", "https://modelcontextprotocol.io/"),
        ("RAG", None, "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"),
        ("Cursor", "cursor", "https://cursor.com/"),
    ]),
    ("🧊 3D + SYSTEMS", ORANGE, [
        ("Three.js", "threedotjs", "https://threejs.org/"),
        ("Python", "python", "https://www.python.org/"),
        ("C", "c", "https://en.cppreference.com/w/c"),
        ("C++", "cplusplus", "https://isocpp.org/"),
        ("C#", "dotnet", "https://learn.microsoft.com/dotnet/csharp/"),
    ]),
    ("🗺️ PM + ANALYTICS", PURPLE, [
        ("Jira", "jira", "https://www.atlassian.com/software/jira"),
        ("Confluence", "confluence", "https://www.atlassian.com/software/confluence"),
        ("Figma", "figma", "https://www.figma.com/"),
        ("PostHog", "posthog", "https://posthog.com/"),
        ("Search Console", "googlesearchconsole", "https://search.google.com/search-console"),
        ("Git", "git", "https://git-scm.com/"),
    ]),
]

SOCIALS = [
    ("Telegram", "telegram", "https://t.me/pasteteee", CYAN),
    ("Email", "gmail", "mailto:pavel.meiruz@gmail.com", PINK),
    ("Discord", "discord", "https://discord.gg/pasteteeee", PURPLE),
    ("Instagram", "instagram", "https://instagram.com/pavel.meiruz", ORANGE),
]

PROJECTS = [
    ("loresquare", "https://loresquare.com", "LoreSquare: manga lore platform"),
    ("amigurumi", "https://amigurumi.ai", "amigurumi.ai: crochet toy patterns with 3D models"),
    ("crocheting", "https://crocheting.ai", "crocheting.ai: crochet patterns, lessons and a stitch engine"),
    ("kvarta", "https://coffee-site-gamma-ecru.vercel.app", "Kvarta: coffee roastery landing"),
]

REPOS = [
    ("nexora", "https://github.com/pasteteee/nexora", "Nexora"),
    ("nika", "https://github.com/pasteteee/nika", "NIKA"),
    ("amikit", "https://github.com/pasteteee/amikit", "amikit"),
    ("theorydeck", "https://github.com/pasteteee/theorydesk-project", "TheoryDeck"),
    ("bitrix", "https://github.com/pasteteee/test-bitrix24-proj", "Bitrix24 test task"),
    ("all", "https://github.com/pasteteee?tab=repositories", "All repositories"),
]


def img(src, alt, width="100%"):
    return f'<img src="{src}" width="{width}" alt="{alt}"/>'


def section(anchor, header, alt):
    return f'<a id="{anchor}"></a>\n{img("assets/divider.svg", "")}\n{img(f"assets/h-{header}.svg", alt)}\n'


def build():
    out = []
    w = out.append
    w("<!-- ★ PIXEL PROFILE ★ art: scripts/build_assets.py · this file: scripts/build_readme.py · "
      "stats: .github/workflows/pixel-profile.yml -->\n")
    w('<div align="center">\n')
    w(f'<a href="#about">{img("assets/banner.svg", "Pavel Ivanov, @pasteteee: full-stack AI developer at Pyxl.ai, Minsk. Press start.")}</a>\n')
    w(img("assets/typing.svg", "Shipping AI products from idea to production") + "\n")
    for a, b, alt in [("about", "about", "About"), ("projects", "projects", "Quests"),
                      ("inventory", "inventory", "Items"), ("stats", "stats", "Stats"), ("party", "party", "Party")]:
        w(f'<a href="#{a}"><img src="assets/btn-{b}.svg" height="44" alt="{alt}"/></a>')
    w("\n<br/><br/>\n")
    w(f'<img src="https://komarev.com/ghpvc/?username=pasteteee&label=PLAYERS%20VISITED&color={hx(PINK)}&style=for-the-badge" alt="Profile views"/>')
    w(f'<a href="https://github.com/pasteteee?tab=followers"><img src="https://img.shields.io/github/followers/pasteteee?label=PARTY%20MEMBERS&style=for-the-badge&color={hx(CYAN)}&labelColor={hx(BG2)}&logo=github" alt="Followers"/></a>')
    w(f'<a href="#projects"><img src="https://img.shields.io/badge/STATUS-SHIPPING%20%E2%97%8F-{hx(GREEN)}?style=for-the-badge&labelColor={hx(BG2)}" alt="Status: shipping"/></a>')
    w("\n</div>\n")

    # ---- about
    w(section("about", "about", "About me"))
    w(img("assets/character.svg", "Character sheet: Pavel Ivanov, class AI full-stack, guild Pyxl.ai, school BSUIR. Next class unlock: project manager.") + "\n")
    w("""
- 🧙 **Full-stack AI developer at [Pyxl.ai](https://pyxl.ai)** since December 2025: I take web products from an idea to production.
- 🚀 Shipped **[LoreSquare](https://loresquare.com)**, **[amigurumi.ai](https://amigurumi.ai)** and **[crocheting.ai](https://crocheting.ai)**: Next.js, Supabase, Stripe, Three.js, LLMs.
- 📊 I decide what to build next with data: **Google Search Console, Yandex Webmaster and PostHog**.
- 🧭 Next class unlock: **project management**. I like owning the whole result, and a dev background helps me talk to engineers and estimate honestly.
- 🎓 3rd-year **Software Engineering** student at **BSUIR**, Minsk (class of 2028).
- 🎸 Off-duty: guitar and philosophy.
""")

    # ---- projects
    w(section("projects", "projects", "Shipped quests"))
    w('<div align="center">\n')
    for i, (slug, url, alt) in enumerate(PROJECTS):
        w(f'<a href="{url}"><img src="assets/proj-{slug}.svg" width="49%" alt="{alt}"/></a>')
        if i % 2 == 1:
            w("<br/>")
    w("\n<sub>🕹️ every card is a live site: click to play</sub>\n")
    w("\n**🎮 MORE CARTRIDGES**\n")
    for slug, url, alt in REPOS:
        w(f'<a href="{url}"><img src="assets/cart-{slug}.svg" width="32%" alt="{alt}"/></a>')
    w("\n</div>\n")

    # ---- achievements
    w(section("achievements", "achievements", "Achievements"))
    w(img("assets/achievements.svg", "Achievements: ICPC 53rd place in a team of 3; informatics olympiad 3rd degree diploma and national stage; 3 AI products shipped; Lighthouse 97+ on mobile; MCP servers self-taught in weeks; BSUIR software engineering, class of 2028.") + "\n")

    # ---- inventory
    w(section("inventory", "inventory", "Inventory"))
    w('<div align="center">\n')
    for title, accent, items in GROUPS:
        w(f"\n**{title}**\n")
        w(" ".join(badge(lbl, logo, url, accent) for lbl, logo, url in items))
    w("\n<sub>every item is clickable: it opens the official docs</sub>\n\n</div>\n")
    w("""
<details>
<summary><b>🔍 INSPECT ITEMS</b> <sub>(how I actually use them)</sub></summary>
<br/>

| Item | Slot | Effect |
|:--|:--|:--|
| ⚛️ Next.js + React + TypeScript | main weapon | every product I ship: App Router, reusable components, SEO, fast pages |
| 🟩 Supabase + PostgreSQL | armor | schemas, migrations, auth and row-level security |
| 💳 Stripe | gold pouch | subscriptions and webhooks |
| 🧪 OpenAI, Claude, RAG, MCP | spellbook | LLM features, RAG search and homemade MCP servers |
| 🧊 Three.js / React Three Fiber | crafting table | interactive 3D models of crochet toys |
| 🐍 Python | familiar | the engine that turns specs (and pet photos) into 3D toys |
| ⚙️ C / C++ / C# | heavy hammer | desktop apps, system programming, VoiceLab voice analysis |
| 🗺️ Jira, Confluence, Figma | map + compass | sprints, tasks, requirements and UML |
| 📊 Search Console, Yandex Webmaster, PostHog | scouting lens | data-driven backlog: what to fix and build next |
| 🤖 Claude Code, Codex, Cursor | companions | AI-assisted development with custom skills and configs |

</details>
""")

    # ---- stats
    w(section("stats", "stats", "Player stats"))
    w('<div align="center">\n')
    w(f'<a href="https://github.com/pasteteee?tab=repositories">{img("assets/stats.svg", "GitHub stats card, refreshed daily")}</a>\n')
    w(img("assets/snake.svg", "Snake eating the contribution graph") + "\n")
    w("<sub>🐍 the snake eats my contribution graph · both cards refresh every day via GitHub Actions</sub>\n\n</div>\n")

    # ---- mini-game
    w(section("quests", "quests", "Mini-game"))
    w("""
<details>
<summary><b>🕹️ LEVEL 1: THE FRIDAY RELEASE</b> <sub>(click to enter)</sub></summary>
<br/>

> It's Friday, 17:42. The client wants a new feature **"by Monday"**.<br/>
> A wild **🐛 BUG** also appears in production. What do you do?

<details>
<summary>📋 <b>Split the work and set priorities</b></summary>

> You fix the bug first, cut the feature down to an MVP and agree on Monday's scope.<br/>
> **+80 XP · PRODUCT + PM +1** 🗺️

<details>
<summary>📊 <b>Check PostHog before you build</b></summary>

> The data shows users need a different button entirely. You saved a week.<br/>
> 🏆 **ACHIEVEMENT UNLOCKED: DATA OVER VIBES**

</details>
</details>

<details>
<summary>🤝 <b>Call the team</b></summary>

> Pair debugging deals **2× damage**. The bug is gone before 18:00.<br/>
> 🏆 **ACHIEVEMENT UNLOCKED: PARTY OF TWO**

</details>

<details>
<summary>🔥 <b>Push straight to prod</b></summary>

> The bug splits into 12 smaller bugs. Your phone starts ringing.<br/>
> 💀 **GAME OVER** · fold this and pick another door ↺

</details>
</details>

<details>
<summary><b>🔒 LEVEL 2: THE PHILOSOPHER'S TOWER</b> <sub>(beat level 1 first… or don't)</sub></summary>
<br/>

> An old sage asks you one question: *"Why do you write code?"*

<details>
<summary>💰 <b>"For the money"</b></summary>

> The sage sighs. *"Then you will never finish."* Try again ↺

</details>

<details>
<summary>🚀 <b>"To build things that truly help people"</b></summary>

> *"The only true wisdom is in knowing you know nothing."* (Socrates)<br/>
> 🏆 **ACHIEVEMENT UNLOCKED: FOREVER STUDENT**<br/>
> 🎁 Secret reward: the [party chat](#party) is open. Say hi!

</details>
</details>
""")

    # ---- socials
    w(section("party", "socials", "Party chat"))
    w('<div align="center">\n')
    w("**Looking for a teammate for your next quest? Send an invite 👇**\n")
    w(" ".join(badge(lbl, logo, url, acc) for lbl, logo, url, acc in SOCIALS))
    w("\n<br/><br/>\n")
    w(img("assets/footer.svg", "Thanks for visiting! Game saved.") + "\n")
    w("</div>\n")
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("wrote README.md")


if __name__ == "__main__":
    build()
