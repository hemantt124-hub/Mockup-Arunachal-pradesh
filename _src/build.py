"""Assemble static pages: shared head, header and footer around each page body.
Run: python3 _src/build.py   (outputs *.html in the site root)"""
import pathlib, re, hashlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src"
# Version tag on css/js links so browsers fetch the newest files after each update
ASSET_V = hashlib.md5((ROOT / "css/style.css").read_bytes() + (ROOT / "js/main.js").read_bytes()).hexdigest()[:8]

PAGES = [
    # file, title, nav key, overlay header, description
    ("index.html", "Arunachal Pradesh", "home", True, "India's last great frontier. Adventure, luxury, history, wilderness and living culture - planned for you."),
    ("plan.html", "Plan Your Journey | Arunachal Pradesh", "plan", False, "Permits, routes, stays and seasons - sorted, so the only thing left to plan is what you'll remember."),
    ("circuits.html", "The Circuits | Arunachal Pradesh", "circuits", False, "Press play on the trip that's calling you."),
    ("history-trail.html", "The History Trail | Arunachal Pradesh", "circuits", True, "Walk Into the War They Forgot."),
    ("story.html", "The Story | Arunachal Pradesh", "story", True, "Why This Frontier, Why Now"),
    ("watch.html", "Watch the Series | Arunachal Pradesh", "watch", False, "Watch the Series"),
    ("discover.html", "Discover More | Arunachal Pradesh", "discover", False, "Discover More"),
    ("contact.html", "Contact / Trip Concierge | Arunachal Pradesh", "contact", False, "Talk to Someone Who's Been There."),
]

NAV = [("plan.html", "Plan Your Journey", "plan"), ("circuits.html", "The Circuits", "circuits"),
       ("story.html", "The Story", "story"), ("plan.html#stay", "Stay &amp; Travel", "stay")]

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={v}">
</head>
<body>
<a class="sr-only" href="#main">Skip to content</a>
"""

def header(key, overlay):
    links = "".join(
        '<a href="{h}"{cur}>{t}</a>'.format(h=h, t=t, cur=' aria-current="page"' if k == key else "")
        for h, t, k in NAV)
    cls = "site-header site-header--overlay" if overlay else "site-header"
    return f"""<header class="{cls}">
  <div class="wrap site-header__inner">
    <a class="logo-slot" href="index.html" aria-label="Arunachal Pradesh home"><img src="images/logo.png" alt="Arunachal Pradesh" width="162" height="87"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav"><span></span><span class="sr-only">Menu</span></button>
    <nav class="nav" id="primary-nav" aria-label="Primary">{links}</nav>
  </div>
</header>
"""

FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="logo-slot" href="index.html" aria-label="Arunachal Pradesh home"><img src="images/logo.png" alt="Arunachal Pradesh" width="162" height="87"></a>
        <p class="footer-tag">India's last great frontier.</p>
        <div class="footer-ids"><span>TOURISM ID</span><span>PARTNER ID</span></div>
      </div>
      <nav aria-label="Footer">
        <a href="plan.html">Plan Your Journey</a>
        <a href="circuits.html">The Circuits</a>
        <a href="story.html">The Story</a>
        <a href="plan.html#stay">Stay &amp; Travel</a>
        <a href="watch.html">Watch the Series</a>
      </nav>
      <nav class="footer-col" aria-label="Plan Your Journey">
        <span class="eyebrow">Plan Your Journey</span>
        <a href="plan.html#ilp">Inner Line Permit</a>
        <a href="plan.html#getting-there">Getting There</a>
        <a href="plan.html#stay">Where to Stay</a>
        <a href="plan.html#when">When to Go</a>
        <a href="plan.html#know">Know Before You Go</a>
        <a href="plan.html#local">Plan With a Local</a>
      </nav>
      <div class="footer-col">
        <span class="eyebrow">Contact / Trip Concierge</span>
        <a href="contact.html">[Email placeholder]</a>
        <span>[Phone placeholder]</span>
        <span>[Address placeholder]</span>
      </div>
      <div class="footer-col">
        <span class="eyebrow">Discover More</span>
        <a href="discover.html">[Archive link] ↗</a>
        <span>[QR placeholder]</span>
        <div class="socials"><a href="#" aria-label="Instagram">IG</a><a href="#" aria-label="YouTube">YT</a><a href="#" aria-label="Facebook">FB</a><a href="#" aria-label="X">X</a></div>
      </div>
    </div>
    <div class="footer-base"><span>[Copyright placeholder]</span><span>[Legal links placeholder]</span></div>
  </div>
</footer>
<script src="js/main.js?v=__V__"></script>
</body>
</html>
"""


# Stock placeholders (Unsplash License, photos from Arunachal Pradesh / Northeast India).
# A file with the same name in images/ always wins over the stock photo.
U = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&w={}&q=70"
P = {
    "hills": "1639134956623-0d094b12b0dc", "river": "1672399444836-3f2d667ded8e",
    "river2": "1672399447224-b63b8f67b44d", "town": "1597074866923-dc0589150358",
    "town2": "1638192431428-1d5d3c68d742", "snow": "1668437824006-1be44600774b",
    "monastery": "1648963798678-a921079b98b9", "temple": "1628070018796-a9f4e2dd482a",
    "field": "1589808015717-a626de258af0", "village": "1617159156637-dfb8655c9f95",
    "pagoda": "1672399452696-121553f9ece0", "pagoda2": "1672399452678-dba92a84725f",
    "people": "1602020234671-15fd6180428d", "people2": "1729495215025-4e2885a8475c",
    "mist": "1626761627604-f27d98885f4b", "valley": "1609488971595-a4c457ee4e12",
}
STOCK = {
    "hero": ("hills", 2400), "fork-circuits": ("river", 1800), "fork-plan": ("town", 1800),
    "circuit-history": ("field", 1000), "circuit-wild": ("river2", 1000), "circuit-kingdom": ("pagoda", 1000),
    "circuit-adventure": ("snow", 1000), "circuit-culture": ("people", 1000), "circuit-mystery": ("mist", 1000),
    "story-1": ("monastery", 900), "story-2": ("valley", 900), "story-3": ("people2", 900),
    "playlist-stilwell": ("village", 1600), "chapter-1": ("field", 600), "chapter-2": ("monastery", 600),
    "chapter-3": ("snow", 600), "chapter-4": ("valley", 600),
    "episode-tv18": ("hills", 1600), "episode-tvus": ("town2", 1600), "closing": ("town2", 2400),
    "episode-thumb-1": ("river", 400), "episode-thumb-2": ("village", 400), "episode-thumb-3": ("pagoda2", 400), "episode-thumb-4": ("mist", 400),
    "map-getting-there": ("valley", 1600), "stay-1": ("village", 900), "stay-2": ("town", 900), "stay-3": ("temple", 900),
    "guide-1": ("people2", 700), "guide-2": ("river2", 700), "guide-3": ("snow", 700), "guide-4": ("hills", 700),
    "history-hero": ("field", 2400), "history-story": ("village", 1000), "history-route-map": ("valley", 1600), "history-feel": ("mist", 2400),
    "story-hero": ("hills", 2400), "story-still-1": ("people", 900), "story-still-2": ("monastery", 900), "story-still-3": ("pagoda2", 900),
    "archive-main": ("temple", 1600), "archive-1": ("monastery", 600), "archive-2": ("village", 600), "archive-3": ("pagoda", 600),
    "concierge": ("town", 1200),
}
# Client photos (assets/images, web copies in images/) used for each spot.
LOCAL = {
    "hero": "hero-snow-peaks", "fork-circuits": "valley-aerial", "fork-plan": "travellers-mountains-clean",
    "circuit-history": "mist-mountains", "circuit-wild": "forest-aerial", "circuit-kingdom": "mountain-home",
    "circuit-adventure": "river-aerial", "circuit-culture": "dancers", "circuit-mystery": "valley-aerial",
    "story-1": "hat-badge", "story-2": "forest-aerial", "story-3": "children-festival",
    "playlist-stilwell": "mist-mountains", "chapter-1": "mountain-home", "chapter-2": "river-aerial",
    "chapter-3": "snow-peaks", "chapter-4": "valley-aerial",
    "episode-tv18": "valley-aerial", "episode-tvus": "snow-peaks",
    "episode-thumb-1": "dancers", "episode-thumb-2": "orange-market", "episode-thumb-3": "women-market", "episode-thumb-4": "orchard",
    "closing": "travellers-mountains-clean", "map-getting-there": "valley-aerial",
    "stay-1": "mountain-home", "stay-2": "garden-house", "stay-3": "oranges-window",
    "guide-1": "local-guide", "guide-2": "women-market", "guide-3": "travellers-mountains-clean", "guide-4": "musician-mountains",
    "history-hero": "mist-mountains", "history-story": "hat-badge", "history-route-map": "valley-aerial", "history-feel": "river-aerial",
    "story-hero": "snow-peaks", "story-still-1": "children-festival", "story-still-2": "dancers", "story-still-3": "women-market",
    "archive-main": "orange-market", "archive-1": "orange-baskets", "archive-2": "orchard", "archive-3": "orange-grove",
    "concierge": "local-guide",
}

def add_stock(html):
    def rep(m):
        name = m.group(1)
        out = 'data-src="images/' + LOCAL.get(name, name) + '.jpg"'
        if name in STOCK:
            key, w = STOCK[name]
            out += ' data-stock="' + U.format(P[key], w) + '"'
        return out
    return re.sub(r'data-src="images/([a-z0-9-]+)\.jpg"', rep, html)

for fname, title, key, overlay, desc in PAGES:
    body = (SRC / fname.replace(".html", ".body.html")).read_text(encoding="utf-8")
    out = HEAD.format(title=title, desc=desc, v=ASSET_V) + header(key, overlay) + '<main id="main">\n' + body + "</main>\n" + FOOTER
    (ROOT / fname).write_text(add_stock(out).replace("__V__", ASSET_V), encoding="utf-8")
    print("built", fname)
