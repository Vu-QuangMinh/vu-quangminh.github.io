"""Rolling Bears Studio website (rollingbearsstudio.com, served by GitHub Pages from this repo).
Edit the GAMES / NEWS lists below, then run:  python build.py   and commit the result.
Trickle Down's own pages live in the trickle-down-web repo and appear at /trickle-down-web/ on this domain.
"""
import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://rollingbearsstudio.com/"
STUDIO = "Rolling Bears Studio"
EMAIL = "hello@rollingbearsstudio.com"  # Cloudflare Email Routing forwards it to the studio inbox
TODAY = date.today().isoformat()
APP_STORE_TD = "https://apps.apple.com/app/id6846703870"

GAMES = [
    dict(slug="trickle-down", name="Trickle Down: The Dollar Game", short="Trickle Down", status="Out now", platforms="iPhone · web",
         hook="Give a dollar, take a dollar. Get the whole seaside town out of debt in as few moves as you can.",
         page="trickle-down-web/game/", img="trickle-down.webp", tall=True, pos="top",
         buttons=[("App Store", APP_STORE_TD), ("Play free in your browser", "trickle-down-web/")]),
    dict(slug="ferry-tale", name="Ferry Tale", short="Ferry Tale", status="Coming soon", platforms="Android · iPhone",
         hook="Row a boatful of clay animals across the river, without anyone getting eaten on the way.",
         img="ferry-tale.webp", tall=True,
         about=["A cozy logic puzzle about the oldest riddle there is: the river crossing. The boat is small, the fox is hungry, "
                "and the hen does not trust the cat.",
                "Every level is checked by an exact solver, so there is always a way across, and a best number of trips to beat."],
         features=["Handmade clay look: hens, foxes, buffalo, elephants and a very nervous mouse",
                   "Levels from gentle to devious, each with a proven best solution",
                   "Hints, rewinds and a new puzzle every day"]),
    dict(slug="floor-is-lava", name="Floor is Lava", short="Floor is Lava", status="In development", platforms="Mobile",
         hook="Lay planks between stone pillars and cross a temple of lava. Every move counts.",
         img="floor-is-lava.webp", tall=True,
         about=["A puzzle adventure in a crumbling temple. You carry one plank at a time: lift it, lay it, walk it, and find the "
                "shortest way to the exit before the moves run out.",
                "Roots, runes, wobbly stools and stranger things change the rules chapter by chapter."],
         features=["Hand-built temple chapters in 3D", "Every board solved by computer, with a true fewest-moves score",
                   "Collect the stars on the way for a perfect run"]),
    dict(slug="behind-the-curtain", name="Behind the Curtain", short="Behind the Curtain", status="In development", platforms="PC",
         hook="A puppet-theatre roguelite: chant fire, water and wind to break your foes and wake your spells.",
         img="behind-the-curtain.webp", tall=False,
         about=["The show must go on. Travel a branching map through three acts, facing puppet enemies on a little wooden stage.",
                "Each enemy's health is a row of Fire, Water and Wind. Chant the right elements to break those rows and wake the "
                "spells in your hand."],
         features=["Chant-and-cast combat with a growing bag of spells", "Artifacts, curses and strange events between fights",
                   "A handmade theatre look: painted backdrops, ropes and curtains"]),
    dict(slug="the-traveler", name="The Traveler", short="The Traveler", status="In development", platforms="PC",
         hook="Fly one small ship through hostile space, build a wild arsenal, and outlast the bosses.",
         img="the-traveler.webp", tall=False,
         about=["A space shooter roguelite. Dodge, dash and blast through waves of creatures across volcanic, electric and "
                "drowned worlds.",
                "Level up between waves, pick new weapons or upgrade the ones you have, and fit them into your ship's inventory."],
         features=["Twenty-minute runs that end in a boss fight", "Weapons, wings and hulls to mix and match",
                   "Several worlds, each with its own creatures"]),
]

NEWS = [
    ("2026-12-17", "Hello from Rolling Bears Studio",
     "We are a tiny independent studio making cozy puzzle games and a couple of bigger adventures. This is our new home on the web."),
    ("2026-12-15", "Trickle Down 1.0.5: Rusty Chains",
     "A new twist: rusty chains carry money once, then snap. Plus a rebuilt Campaign and 110 new Endless puzzles."),
]


def head(title, desc, path, image="img/bears.webp", extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{STUDIO}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
{extra}
</head>
<body>
<header class="top"><a class="brand" href="/"><img src="/img/bears.webp" alt="" width="44" height="44">{STUDIO}</a>
<nav><a href="/#games">Games</a><a href="/#news">News</a><a href="/about/">About</a><a href="/press/">Press</a><a href="/#contact">Contact</a></nav></header>
"""


def foot():
    return f"""<footer id="contact">
<img src="/img/bears.webp" alt="" width="72" height="72">
<p><strong>{STUDIO}</strong> · small games with big hearts</p>
<p>Say hello: <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="/press/">Press kit</a> · <a href="/trickle-down-web/support.html">Trickle Down support</a> · <a href="/trickle-down-web/privacy.html">Privacy</a></p>
<p class="small">© {date.today().year} {STUDIO}</p>
</footer>
</body>
</html>
"""


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'


def game_link(g):
    return "/" + (g.get("page") or f"games/{g['slug']}/")


def pill_class(status):
    return {"Out now": "out", "Coming soon": "soon"}.get(status, "dev")


def card(g):
    return f"""<a class="card" href="{game_link(g)}">
<div class="shot{' tall' if g['tall'] else ''}"><img src="/img/{g['img']}" alt="{g['short']} screenshot" loading="lazy" style="object-position:{g.get('pos', 'center')}"></div>
<div class="body"><span class="pill {pill_class(g['status'])}">{g['status']}</span><span class="plat">{g['platforms']}</span>
<h3>{g['short']}</h3><p>{g['hook']}</p><span class="more">Learn more →</span></div></a>"""


def write(path, html):
    out = HERE / path / "index.html" if path else HERE / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def home():
    org = {"@context": "https://schema.org", "@type": "Organization", "name": STUDIO, "url": URL, "logo": URL + "img/bears.webp",
           "email": EMAIL, "description": "A tiny independent game studio making cozy puzzle games and bigger adventures."}
    feat = GAMES[0]
    btns = " ".join(f'<a class="btn{" dark" if i == 0 else ""}" href="{u if u.startswith("http") else "/" + u}">{t}</a>'
                    for i, (t, u) in enumerate(feat["buttons"]))
    news = "".join(f'<article><time datetime="{d}">{date.fromisoformat(d).strftime("%d %B %Y")}</time><h3>{t}</h3><p>{b}</p></article>'
                   for d, t, b in NEWS)
    html = head(f"{STUDIO}: cozy puzzle games and small adventures",
                "Rolling Bears Studio is a tiny independent game studio. Our first game, Trickle Down, is out now on iPhone; "
                "Ferry Tale, Floor is Lava, Behind the Curtain and The Traveler are on the way.", "", extra=ld(org))
    html += f"""<main>
<section class="hero"><img src="/img/bears.webp" alt="A black bear and a white bear curled into a yin-yang ball" width="300" height="300">
<div><h1>Small games<br>with big hearts.</h1>
<p>We're {STUDIO}, a tiny independent studio. We make cozy puzzle games you can play in a coffee break, and a couple of bigger adventures for when the coffee runs out.</p>
<a class="btn" href="#games">See our games</a></div></section>
<section class="featured"><div class="shot tall"><img src="/img/{feat['img']}" alt="Trickle Down screenshot"></div>
<div><span class="pill out">Out now</span><h2>{feat['name']}</h2><p>{feat['hook']}</p>
<p class="btns">{btns}</p>
<p><a href="/{feat['page']}">More about Trickle Down →</a></p></div></section>
<h2 id="games">Our games</h2>
<div class="grid">{''.join(card(g) for g in GAMES)}</div>
<h2 id="news">News</h2>
<div class="news">{news}</div>
</main>
"""
    write("", html + foot())


def game_page(g):
    sc = {"@context": "https://schema.org", "@type": "VideoGame", "name": g["name"], "url": URL + f"games/{g['slug']}/",
          "image": URL + "img/" + g["img"], "description": g["hook"], "publisher": {"@type": "Organization", "name": STUDIO},
          "gamePlatform": g["platforms"].split(" · ")}
    html = head(f"{g['name']}: {g['status'].lower()} | {STUDIO}", g["hook"], f"games/{g['slug']}/", "img/" + g["img"], ld(sc))
    html += f"""<main class="game">
<p class="crumbs"><a href="/#games">← All games</a></p>
<div class="gamehead"><div class="shot{' tall' if g['tall'] else ''}"><img src="/img/{g['img']}" alt="{g['name']} screenshot"></div>
<div><span class="pill {pill_class(g['status'])}">{g['status']}</span><span class="plat">{g['platforms']}</span>
<h1>{g['name']}</h1><p class="lead">{g['hook']}</p>
{''.join(f'<p>{p}</p>' for p in g['about'])}
<ul>{''.join(f'<li>{f}</li>' for f in g['features'])}</ul>
<p class="note">Want to know when it's out? Write to <a href="mailto:{EMAIL}?subject={g['short']}">{EMAIL}</a> and we'll tell you first.</p></div></div>
</main>
"""
    write(f"games/{g['slug']}", html + foot())


def about():
    html = head(f"About {STUDIO}", f"{STUDIO} is a tiny independent game studio making cozy puzzle games and bigger adventures.", "about/")
    html += f"""<main class="prose">
<h1>About us</h1>
<img class="float" src="/img/bears.webp" alt="" width="220" height="220">
<p>{STUDIO} is a tiny independent game studio: a couple of people, a lot of ideas, and two bears who can't stop rolling into each other.</p>
<p>We like games that are easy to start and hard to put down. Most of ours are puzzles with one simple rule that turns out to go
surprisingly deep: pass a dollar, row a boat, lay a plank. Every level we ship is checked by a solver, so there is always a way through
and a best score worth chasing.</p>
<p>Next to the puzzles we're building two bigger games for PC: <a href="/games/behind-the-curtain/">Behind the Curtain</a>, a puppet-theatre
roguelite, and <a href="/games/the-traveler/">The Traveler</a>, a space shooter.</p>
<h2>Say hello</h2>
<p>Players, press, publishers and anyone curious: <a href="mailto:{EMAIL}">{EMAIL}</a>. We read everything.</p>
</main>
"""
    write("about", html + foot())


def press():
    rows = "".join(f'<tr><td><a href="{game_link(g)}">{g["name"]}</a></td><td>{g["status"]}</td><td>{g["platforms"]}</td><td>{g["hook"]}</td></tr>'
                   for g in GAMES)
    html = head(f"Press kit | {STUDIO}", f"Press kit for {STUDIO}: studio facts, games, logos and contact.", "press/")
    html += f"""<main class="prose">
<h1>Press kit</h1>
<h2>Studio facts</h2>
<table>
<tr><th>Name</th><td>{STUDIO}</td></tr>
<tr><th>Founded</th><td>2026</td></tr>
<tr><th>Size</th><td>Tiny and independent</td></tr>
<tr><th>Website</th><td><a href="{URL}">rollingbearsstudio.com</a></td></tr>
<tr><th>Press contact</th><td><a href="mailto:{EMAIL}?subject=Press">{EMAIL}</a></td></tr>
</table>
<h2>Games</h2>
<table class="games"><tr><th>Game</th><th>Status</th><th>Platforms</th><th>In one line</th></tr>{rows}</table>
<h2>Trickle Down: facts</h2>
<ul><li>Released on iPhone in 2026; free with ads; also playable free in a browser.</li>
<li>Based on the Dollar Game, a puzzle from graph mathematics (Baker and Norine).</li>
<li>27-level Campaign, 110 Endless puzzles, a new Daily Challenge every day.</li>
<li>Screenshots and more: <a href="/trickle-down-web/game/">Trickle Down page</a>.</li></ul>
<h2>Logo</h2>
<p><img src="/img/bears.webp" alt="{STUDIO} logo" width="200" height="200"><br>
<a href="/press/rolling-bears-logo.png" download>Download the logo (PNG, transparent)</a></p>
<p>You're welcome to use our logos and screenshots in coverage of our games.</p>
</main>
"""
    write("press", html + foot())


def extras():
    page404 = head(f"Page not found | {STUDIO}", "This page rolled away.", "404.html") + """<main class="prose"><h1>This page rolled away.</h1>
<p>Try the <a href="/">home page</a> or <a href="/#games">our games</a>.</p></main>
""" + foot()
    (HERE / "404.html").write_text(page404, encoding="utf-8")
    pages = ["", "about/", "press/"] + [f"games/{g['slug']}/" for g in GAMES if not g.get("page")]
    (HERE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in pages)
                                      + "</urlset>\n", encoding="utf-8")
    (HERE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\nSitemap: {URL}trickle-down-web/sitemap.xml\n",
                                     encoding="utf-8")
    (HERE / "llms.txt").write_text(f"# {STUDIO}\n\n> A tiny independent game studio making cozy puzzle games and bigger adventures.\n\n"
                                   + "".join(f"- [{g['name']}]({URL}{game_link(g)[1:]}): {g['status']}, {g['platforms']}. {g['hook']}\n"
                                             for g in GAMES)
                                   + f"- [About]({URL}about/)\n- [Press kit]({URL}press/)\n- [The Dollar Game explained]({URL}trickle-down-web/dollar-game/)\n",
                                   encoding="utf-8")
    (HERE / "CNAME").write_text("rollingbearsstudio.com\n", encoding="utf-8")


def main():
    home()
    for g in GAMES:
        if not g.get("page"):
            game_page(g)
    about()
    press()
    extras()
    print("built:", ", ".join(["home", "about", "press"] + [g["slug"] for g in GAMES if not g.get("page")]))


if __name__ == "__main__":
    main()
