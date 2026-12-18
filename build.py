"""Rolling Bears Studio website (rollingbearsstudio.com, served by GitHub Pages from this repo).
Edit the GAMES / NEWS / CAST lists below, then run:  python build.py   and commit the result.
Trickle Down's own pages live in the trickle-down-web repo and appear at /trickle-down-web/ on this domain.
Layout follows habby.com: character line-up hero, then one full-width coloured band per game.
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

# Hero line-up: (image in img/cast, left %, bottom %, height %, depth for mouse parallax, name shown on hover)
CAST = [
    ("bc_giant", 9, 20, 34, 0.6, "Giant Slime · Behind the Curtain"),
    ("ft_elephant", 19, 20, 40, 0.6, "Elephant · Ferry Tale"),
    ("td_king", 31, 24, 36, 0.6, "The Rich Man · Trickle Down"),
    ("bc_greenseer", 68, 20, 46, 0.6, "Greenseer · Behind the Curtain"),
    ("bc_bear", 81, 20, 38, 0.6, "Enraged Bear · Behind the Curtain"),
    ("ft_farmer", 92, 20, 44, 0.6, "The Ferryman · Ferry Tale"),
    ("td_girl", 5, 0, 44, 1.0, "Penny · Trickle Down"),
    ("ft_fox", 18, 0, 36, 1.0, "Fox · Ferry Tale"),
    ("ft_hen", 31, 0, 34, 1.0, "Hen · Ferry Tale"),
    ("bears", 50, 2, 82, 1.4, "The Rolling Bears"),
    ("td_kid", 69, 0, 42, 1.0, "Sleepy · Trickle Down"),
    ("ft_cat", 82, 0, 34, 1.0, "Cat · Ferry Tale"),
    ("bc_slime", 94, 0, 24, 1.0, "Green Slime · Behind the Curtain"),
]

GAMES = [
    dict(slug="trickle-down", name="Trickle Down", full="Trickle Down: The Dollar Game", status="Out now", platforms="iPhone · Web",
         hook="Give a dollar, take a dollar. Get the whole seaside town out of debt in as few moves as you can.",
         page="trickle-down-web/game/", shot="trickle-down.webp", phone=True, pos="top",
         bg="band/td_bg.webp", c1="#ffb25b", c2="#ff7a59", cast=["td_girl", "td_king"],
         buttons=[("appstore", APP_STORE_TD), ("Play free in your browser", "/trickle-down-web/")]),
    dict(slug="ferry-tale", name="Ferry Tale", full="Ferry Tale", status="Coming soon", platforms="Android · iPhone",
         hook="Row a boatful of clay animals across the river, without anyone getting eaten on the way.",
         shot="ferry-tale.webp", phone=True, bg="band/ft_bg.webp", c1="#5ec6e8", c2="#3a8fd6", cast=["ft_fox", "ft_hen"],
         about=["A cozy logic puzzle about the oldest riddle there is: the river crossing. The boat is small, the fox is hungry, "
                "and the hen does not trust the cat.",
                "Every level is checked by an exact solver, so there is always a way across, and a best number of trips to beat."],
         features=["Handmade clay look: hens, foxes, buffalo, elephants and a very nervous mouse",
                   "Levels from gentle to devious, each with a proven best solution",
                   "Hints, rewinds and a new puzzle every day"]),
    dict(slug="floor-is-lava", name="Floor is Lava", full="Floor is Lava", status="In development", platforms="Mobile",
         hook="Lay planks between stone pillars and cross a temple of lava. Every move counts.",
         shot="floor-is-lava.webp", phone=True, bg="band/fl_bg.webp", c1="#ff8a3d", c2="#8a2b1a", cast=[],
         about=["A puzzle adventure in a crumbling temple. You carry one plank at a time: lift it, lay it, walk it, and find the "
                "shortest way to the exit before the moves run out.",
                "Roots, runes, wobbly stools and stranger things change the rules chapter by chapter."],
         features=["Hand-built temple chapters in 3D", "Every board solved by computer, with a true fewest-moves score",
                   "Collect the stars on the way for a perfect run"]),
    dict(slug="behind-the-curtain", name="Behind the Curtain", full="Behind the Curtain", status="In development", platforms="PC",
         hook="A puppet-theatre roguelite: chant fire, water and wind to break your foes and wake your spells.",
         shot="band/btc_shot.webp", phone=False, bg="band/btc_bg.webp", c1="#9b6bd6", c2="#3b2463", cast=["bc_slime", "bc_bear"],
         about=["The show must go on. Travel a branching map through three acts, facing puppet enemies on a little wooden stage.",
                "Each enemy's health is a row of Fire, Water and Wind. Chant the right elements to break those rows and wake the "
                "spells in your hand."],
         features=["Chant-and-cast combat with a growing bag of spells", "Artifacts, curses and strange events between fights",
                   "A handmade theatre look: painted backdrops, ropes and curtains"]),
    dict(slug="the-traveler", name="The Traveler", full="The Traveler", status="In development", platforms="PC",
         hook="Fly one small ship through hostile space, build a wild arsenal, and outlast the bosses.",
         shot="the-traveler.webp", phone=False, bg="band/traveler_bg.webp", c1="#ff5a3c", c2="#1a0f14", cast=[],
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

APPLE_SVG = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.5 2-3.7 '
             '2.1-3.8-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.7.9-.8 0-2-.9-3.2-.9-1.7 0-3.2 1-4.1 2.4-1.8 3-.5 7.5 1.2 10 .8 1.2 1.8 '
             '2.6 3.1 2.5 1.2 0 1.7-.8 3.2-.8s1.9.8 3.2.8c1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.5-1-2.5-3.9zM14 5.2c.7-.8 '
             '1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1 .1 2.1-.6 2.8-1.4z"/></svg>')


def head(title, desc, path, image="img/bears.webp", extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<script>document.documentElement.classList.add("js")</script>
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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{extra}
</head>
<body>
<header class="nav"><a class="logo" href="/" aria-label="{STUDIO} home"><img src="/img/bears.webp" alt="" width="40" height="40"><span>Rolling Bears</span></a>
<nav><a href="/">Home</a><a href="/#games">Games</a><a href="/#about">About</a><a href="/#news">News</a><a href="/press/">Press</a><a href="/#contact">Contact</a></nav></header>
"""


def foot():
    return f"""<footer id="contact">
<img class="roll" src="/img/bears.webp" alt="" width="96" height="96">
<h2>Say hello!</h2>
<p>Players, press, publishers and anyone curious: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="links"><a href="/#games">Games</a><a href="/about/">About</a><a href="/press/">Press kit</a><a href="/trickle-down-web/support.html">Trickle Down support</a><a href="/trickle-down-web/privacy.html">Privacy</a></p>
<p class="small">© {date.today().year} {STUDIO} · small games with big hearts</p>
</footer>
<script src="/site.js" defer></script>
</body>
</html>
"""


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'


def game_link(g):
    return "/" + (g.get("page") or f"games/{g['slug']}/")


def pill_class(status):
    return {"Out now": "out", "Coming soon": "soon"}.get(status, "dev")


def buttons(g, more=True):
    out = []
    for t, u in g.get("buttons", []):
        if t == "appstore":
            out.append(f'<a class="store" href="{u}">{APPLE_SVG}<span><small>Download on the</small>App Store</span></a>')
        else:
            out.append(f'<a class="btn light" href="{u}">▶ {t}</a>')
    if more:
        out.append(f'<a class="btn" href="{game_link(g)}">Learn more</a>')
    elif not g.get("buttons"):
        out.append(f'<a class="btn" href="mailto:{EMAIL}?subject={g["name"]}">Tell me when it\'s out</a>')
    return '<div class="btns">' + "".join(out) + "</div>"


def band(g, i, heading="h2", more=True):
    side = "flip" if i % 2 else ""
    frame = "phone" if g["phone"] else "screen"
    pos = f' style="object-position:{g["pos"]}"' if g.get("pos") else ""
    cast = "".join(f'<img class="peek p{j}" src="/img/cast/{c}.webp" alt="" loading="lazy">' for j, c in enumerate(g["cast"]))
    return f"""<section class="band {side}" id="{g['slug']}" style="--c1:{g['c1']};--c2:{g['c2']};--bg:url('/img/{g['bg']}')">
<div class="inner">
<div class="text reveal"><span class="pill {pill_class(g['status'])}">{g['status']}</span><span class="plat">{g['platforms']}</span>
<{heading} class="title">{g['name']}</{heading}><p>{g['hook']}</p>{buttons(g, more)}</div>
<div class="visual reveal"><div class="{frame}"><img src="/img/{g['shot']}" alt="{g['name']} gameplay"{pos} loading="lazy"></div>{cast}</div>
</div></section>"""


def write(path, html):
    out = HERE / path / "index.html" if path else HERE / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def lineup():
    actors = []
    for name, left, bottom, h, depth, tip in CAST:
        src = "/img/bears.webp" if name == "bears" else f"/img/cast/{name}.webp"
        cls = "actor star" if name == "bears" else ("actor back" if bottom else "actor")
        actors.append(f'<img class="{cls}" src="{src}" alt="{tip}" title="{tip}" data-depth="{depth}" '
                      f'style="left:{left}%;bottom:{bottom}%;height:{h}%;--d:{(left * 37) % 23 / 10}s">')
    return '<div class="lineup" aria-label="Characters from our games">' + "".join(actors) + '<div class="ground"></div></div>'


def home():
    org = {"@context": "https://schema.org", "@type": "Organization", "name": STUDIO, "url": URL, "logo": URL + "img/bears.webp",
           "email": EMAIL, "description": "A tiny independent game studio making cozy puzzle games and bigger adventures."}
    news = "".join(f'<article class="reveal"><time datetime="{d}">{date.fromisoformat(d).strftime("%d %B %Y")}</time><h3>{t}</h3><p>{b}</p></article>'
                   for d, t, b in NEWS)
    html = head(f"{STUDIO}: cozy puzzle games and small adventures",
                "Rolling Bears Studio is a tiny independent game studio. Our first game, Trickle Down, is out now on iPhone; "
                "Ferry Tale, Floor is Lava, Behind the Curtain and The Traveler are on the way.", "", extra=ld(org))
    html += f"""<main>
<section class="hero">
<h1 class="word">ROLLING BEARS</h1>
<p class="tag">Small games · Big hearts</p>
{lineup()}
<a class="scroll" href="#games" aria-label="See our games">▼</a>
</section>
<div id="games">{''.join(band(g, i) for i, g in enumerate(GAMES))}</div>
<section class="philo" id="about">
<img class="side left reveal" src="/img/bears.webp" alt="">
<div class="reveal"><h2>Our philosophy</h2>
<p>Games should be easy to start and hard to put down. Ours are built around one simple rule that turns out to go surprisingly deep:
pass a dollar, row a boat, lay a plank. Every puzzle we ship is checked by a solver, so there is always a way through, and a best
score worth chasing. We're a tiny studio, two bears who keep rolling into each other, and we make the games we'd want on our own phones.</p>
<a class="btn" href="/about/">More about us</a></div>
<img class="side right reveal" src="/img/cast/ft_elephant.webp" alt="">
</section>
<section class="news" id="news"><h2>News</h2><div class="cards">{news}</div></section>
</main>
"""
    write("", html + foot())


def game_page(g):
    sc = {"@context": "https://schema.org", "@type": "VideoGame", "name": g["full"], "url": URL + f"games/{g['slug']}/",
          "image": URL + "img/" + g["shot"], "description": g["hook"], "publisher": {"@type": "Organization", "name": STUDIO},
          "gamePlatform": g["platforms"].split(" · ")}
    html = head(f"{g['full']}: {g['status'].lower()} | {STUDIO}", g["hook"], f"games/{g['slug']}/", "img/" + g["shot"], ld(sc))
    html += f"""<main class="gamepage">
{band(g, 0, heading="h1", more=False)}
<section class="prose reveal"><p class="crumbs"><a href="/#games">← All games</a></p>
{''.join(f'<p>{p}</p>' for p in g['about'])}
<h2>Features</h2><ul class="feat">{''.join(f'<li>{f}</li>' for f in g['features'])}</ul>
<p class="note">Want to know when it's out? Write to <a href="mailto:{EMAIL}?subject={g['name']}">{EMAIL}</a> and we'll tell you first.</p></section>
</main>
"""
    write(f"games/{g['slug']}", html + foot())


def about():
    html = head(f"About {STUDIO}", f"{STUDIO} is a tiny independent game studio making cozy puzzle games and bigger adventures.", "about/")
    html += f"""<main class="page"><section class="prose">
<img class="float roll" src="/img/bears.webp" alt="" width="220" height="220">
<h1>About us</h1>
<p>{STUDIO} is a tiny independent game studio: a couple of people, a lot of ideas, and two bears who can't stop rolling into each other.</p>
<p>We like games that are easy to start and hard to put down. Most of ours are puzzles with one simple rule that turns out to go
surprisingly deep: pass a dollar, row a boat, lay a plank. Every level we ship is checked by a solver, so there is always a way through
and a best score worth chasing.</p>
<p>Next to the puzzles we're building two bigger games for PC: <a href="/games/behind-the-curtain/">Behind the Curtain</a>, a puppet-theatre
roguelite, and <a href="/games/the-traveler/">The Traveler</a>, a space shooter.</p>
<h2>Say hello</h2>
<p>Players, press, publishers and anyone curious: <a href="mailto:{EMAIL}">{EMAIL}</a>. We read everything.</p>
</section></main>
"""
    write("about", html + foot())


def press():
    rows = "".join(f'<tr><td><a href="{game_link(g)}">{g["full"]}</a></td><td>{g["status"]}</td><td>{g["platforms"]}</td><td>{g["hook"]}</td></tr>'
                   for g in GAMES)
    html = head(f"Press kit | {STUDIO}", f"Press kit for {STUDIO}: studio facts, games, logos and contact.", "press/")
    html += f"""<main class="page"><section class="prose">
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
<div class="tablewrap"><table class="games"><tr><th>Game</th><th>Status</th><th>Platforms</th><th>In one line</th></tr>{rows}</table></div>
<h2>Trickle Down: facts</h2>
<ul><li>Released on iPhone in 2026; free with ads; also playable free in a browser.</li>
<li>Based on the Dollar Game, a puzzle from graph mathematics (Baker and Norine).</li>
<li>27-level Campaign, 110 Endless puzzles, a new Daily Challenge every day.</li>
<li>Screenshots and more: <a href="/trickle-down-web/game/">Trickle Down page</a>.</li></ul>
<h2>Logo</h2>
<p><img src="/img/bears.webp" alt="{STUDIO} logo" width="200" height="200"><br>
<a class="btn" href="/press/rolling-bears-logo.png" download>Download the logo (PNG, transparent)</a></p>
<p>You're welcome to use our logos and screenshots in coverage of our games.</p>
</section></main>
"""
    write("press", html + foot())


def extras():
    page404 = head(f"Page not found | {STUDIO}", "This page rolled away.", "404.html") + """<main class="page"><section class="prose center">
<img class="roll" src="/img/bears.webp" alt="" width="200" height="200"><h1>This page rolled away.</h1>
<p>Try the <a href="/">home page</a> or <a href="/#games">our games</a>.</p></section></main>
""" + foot()
    (HERE / "404.html").write_text(page404, encoding="utf-8")
    pages = ["", "about/", "press/"] + [f"games/{g['slug']}/" for g in GAMES if not g.get("page")]
    (HERE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in pages)
                                      + "</urlset>\n", encoding="utf-8")
    (HERE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\nSitemap: {URL}trickle-down-web/sitemap.xml\n",
                                     encoding="utf-8")
    (HERE / "llms.txt").write_text(f"# {STUDIO}\n\n> A tiny independent game studio making cozy puzzle games and bigger adventures.\n\n"
                                   + "".join(f"- [{g['full']}]({URL}{game_link(g)[1:]}): {g['status']}, {g['platforms']}. {g['hook']}\n"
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
