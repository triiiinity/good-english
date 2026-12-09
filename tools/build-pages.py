"""Builds every HTML page from shared pieces (header, footer, data).
Run from the repo root:  python3 tools/build-pages.py
"""
import html
import os

NAV = [("index.html", "Home"), ("artists.html", "Artists"), ("news.html", "News"), ("store.html", "Store"), ("contact.html", "Contact")]

ARTISTS = [  # (name as written, slug)
    ("bloodsports", "bloodsports"),
    ("Family Vision", "family-vision"),
    ("Victoryland", "victoryland"),
    ("face of ancient gallery", "face-of-ancient-gallery"),
    ("proun", "proun"),
]

SLIDES = [  # (image, hover caption, press release link)
    ("images/artists-1.jpg", "Press release headline one — caption goes here", "#"),
    ("images/artists-2.jpg", "Press release headline two — caption goes here", "#"),
    ("images/artists-3.jpg", "Press release headline three — caption goes here", "#"),
]

NEWS = [  # newest first. (image, date, title, artist, summary, link)
    # The first 3 also show in the News page gallery and the home page "Recent" row.
    # A link of "news/<slug>.html" builds a full announcement page from tools/news/<slug>.txt
    # (one paragraph per blank-line-separated block). Use "#" for no page yet.
    ("images/artists-1.jpg", "December 5, 2026", "Or Best Offer release new album It Will Appear", "Or Best Offer",
     "Brooklyn duo Or Best Offer return with It Will Appear.",
     "news/or-best-offer-it-will-appear.html"),
    ("images/artists-2.jpg", "November 21, 2026", "Announcement title 2", "Family Vision",
     "A one- or two-sentence summary of the announcement goes here, giving readers the gist before they click through.", "#"),
    ("images/artists-3.jpg", "November 7, 2026", "Announcement title 3", "Victoryland",
     "A one- or two-sentence summary of the announcement goes here, giving readers the gist before they click through.", "#"),
    ("images/artists/face-of-ancient-gallery-wide.jpg", "October 24, 2026", "Announcement title 4", "face of ancient gallery",
     "A one- or two-sentence summary of the announcement goes here, giving readers the gist before they click through.", "#"),
    ("images/artists/proun-wide.jpg", "October 10, 2026", "Announcement title 5", "proun",
     "A one- or two-sentence summary of the announcement goes here, giving readers the gist before they click through.", "#"),
    ("images/artists/bloodsports-wide.jpg", "September 26, 2026", "Announcement title 6", "bloodsports",
     "A one- or two-sentence summary of the announcement goes here, giving readers the gist before they click through.", "#"),
]
# Images shown side by side in the middle of an announcement page: slug -> [(image, alt text)]
NEWS_IMAGES = {
    "or-best-offer-it-will-appear": [
        ("images/news/or-best-offer-it-will-appear-artwork.jpg", "It Will Appear album artwork"),
        ("images/news/or-best-offer-it-will-appear-cd.jpg", "It Will Appear CD packaging"),
    ],
}
NEWS_GALLERY = 4  # how many of the newest announcements rotate in the News page gallery

PRODUCTS = [  # (name, artist, price, category "vinyl" or "cd", image or "", Big Cartel link or "#")
    ("Product name 1", "Artist name", "$00.00", "vinyl", "", "#"),
    ("Product name 2", "Artist name", "$00.00", "vinyl", "", "#"),
    ("Product name 3", "Artist name", "$00.00", "cd", "", "#"),
    ("Product name 4", "Artist name", "$00.00", "vinyl", "", "#"),
    ("Product name 5", "Artist name", "$00.00", "cd", "", "#"),
    ("Product name 6", "Artist name", "$00.00", "vinyl", "", "#"),
    ("Product name 7", "Artist name", "$00.00", "cd", "", "#"),
]
FORMAT = {"vinyl": "Vinyl", "cd": "CD"}

BIO = [
    "Good English Records is an independent record label based in New York City and Nashville. "
    "Founded by artists and music lovers in 2025, we connect talent with their potential by developing artists with a DIY ethos.",
    "Good English’s mission is to empower independent artists to create work however, whenever and wherever they want. "
    "We are advocates for artists — prioritizing equity, creative freedom and stability to build partnerships that work for everyone.",
]
EMAIL = "team@goodenglishrecords.com"

STAR = ('<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 4 C53 36 64 47 96 50 C64 53 53 64 50 96 '
        'C47 64 36 53 4 50 C36 47 47 36 50 4 Z"/></svg>')


def href(p, link):
    return link if link == "#" or link.startswith("http") else p + link


def socials(p):
    return f'''        <a href="https://www.instagram.com/goodenglishrecords" target="_blank" rel="noopener" aria-label="Instagram"><img src="{p}icons/instagram.svg" alt=""></a>
        <a href="https://www.tiktok.com/@goodenglishrecords" target="_blank" rel="noopener" aria-label="TikTok"><img src="{p}icons/tiktok.svg" alt=""></a>
        <a href="https://goodenglishrecords.bandcamp.com/" target="_blank" rel="noopener" aria-label="Bandcamp"><img src="{p}icons/bandcamp.svg" alt=""></a>
        <a href="#" aria-label="YouTube"><img src="{p}icons/youtube.svg" alt=""></a>'''


def header(cur, p):
    nav = "\n".join(f'      <a href="{p}{f}"{" aria-current=\"page\"" if n == cur else ""}>{n}</a>' for f, n in NAV)
    return f'''  <header class="site-header">
    <div class="header-left">
      <a class="logo" href="{p}index.html"><img src="{p}images/logo.png" alt="Good English Records"></a>
      <nav class="socials" aria-label="Social media">
{socials(p)}
      </nav>
    </div>
    <nav class="site-nav" aria-label="Main">
{nav}
    </nav>
  </header>'''


def footer(p):
    return f'''  <footer class="site-footer">
    <a class="footer-logo" href="{p}index.html"><img src="{p}images/logo.png" alt="Good English Records"></a>
    <nav class="socials" aria-label="Social media">
{socials(p)}
    </nav>
    <p class="credit"><a href="https://trinitylester.com" target="_blank" rel="noopener">website made by trinity</a></p>
  </footer>'''


def page(path, title, cur, body):
    p = "../" * path.count("/")
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="icon" href="{p}images/logo.png">
  <link rel="stylesheet" href="{p}css/style.css">
</head>
<body class="page-{cur.lower()}">
{header(cur, p)}

{body(p)}

{footer(p)}
  <script src="{p}js/main.js"></script>
</body>
</html>
'''
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(html)


def artist_cards(p, cls):
    return "\n".join(f'''      <a class="artist" href="{p}artists/{slug}.html">
        <div class="artist-img" style="background-image: url('{p}images/artists/{slug}.jpg')"></div>
        <p>{name}</p>
      </a>''' for name, slug in ARTISTS)


def product_data(p, n, artist, price, cat, img, link):
    """Data the product pop-up reads when a product is clicked."""
    src = f"{p}{img}" if img else ""
    return (f'data-product data-name="{html.escape(n)}" data-artist="{html.escape(artist)}" data-price="{price}" '
            f'data-format="{FORMAT.get(cat, cat)}" data-img="{src}" data-buy="{link}"')


def img_style(p, img):
    return f' style="background-image: url(\'{p}{img}\')"' if img else ""


def release_cards(p):
    return "\n".join(f'''      <a class="artist release" href="{link}" {product_data(p, n, artist, price, cat, img, link)}>
        <div class="artist-img"{img_style(p, img)}></div>
        <p>{n}<span class="release-price">{price}</span></p>
      </a>''' for n, artist, price, cat, img, link in PRODUCTS)


PRODUCT_POP = '''  <div class="product-pop" id="product-pop" role="dialog" aria-modal="true" aria-labelledby="pop-name" hidden>
    <div class="product-pop-box">
      <button class="product-pop-close" aria-label="Close">&times;</button>
      <div class="product-pop-img"></div>
      <div class="product-pop-info">
        <p class="product-pop-format"></p>
        <h2 id="pop-name" class="product-pop-name"></h2>
        <p class="product-pop-artist"></p>
        <p class="product-pop-price"></p>
        <a class="product-pop-buy" href="#" target="_blank" rel="noopener">Buy on Big Cartel</a>
      </div>
    </div>
  </div>'''



def signup(extra_class=""):
    return f'''<div class="signup {extra_class}">
      <h2 class="signup-title">Join the Newsletter</h2>
      <p class="signup-text">New releases, shows and news from Good English Records.</p>
      <form class="signup-form">
        <input type="email" placeholder="Email address" aria-label="Email address" required>
        <button type="submit">Sign Up</button>
      </form>
      <p class="signup-thanks">Thanks for signing up.</p>
    </div>'''


# ---------- Home ----------
def home(p):
    slides = "\n".join(f'      <a class="slide{" active" if i == 0 else ""}" href="{l}" data-caption="{c}"><img src="{s}" alt=""></a>'
                       for i, (s, c, l) in enumerate(SLIDES))
    stars = "\n".join(f'      <button class="star{" active" if i == 0 else ""}" aria-label="Show photo {i + 1}">{STAR}</button>'
                      for i in range(len(SLIDES)))
    press = "\n".join(f'''      <a class="press-card" href="{href(p, l)}">
        <div class="press-img"><img src="{img}" alt=""></div>
        <p class="press-date">{d}</p>
        <h3>{t}</h3>
        <p class="press-summary">{sm}</p>
      </a>''' for img, d, t, a, sm, l in NEWS[:3])
    return f'''  <section class="banner-wrap" aria-label="Featured press">
    <div class="banner">
{slides}
      <div class="stars">
{stars}
      </div>
    </div>
    <p class="banner-caption" aria-live="polite"></p>
  </section>

  <section class="section">
    <h2 class="section-title">Recent</h2>
    <div class="press-grid">
{press}
    </div>
  </section>

  <section class="section section-dark">
    <h2 class="section-title">Artists</h2>
    <div class="tile-row">
{artist_cards(p, "")}
    </div>
  </section>

  <section class="section section-releases">
    <h2 class="section-title">New Releases</h2>
    <div class="tile-row">
{release_cards(p)}
    </div>
  </section>

  <section class="section section-signup">
    {signup()}
  </section>

{PRODUCT_POP}

  <div class="newsletter" id="newsletter" role="dialog" aria-modal="true" aria-labelledby="newsletter-title">
    <div class="newsletter-box">
      <button class="newsletter-close" aria-label="Close">&times;</button>
      <h2 id="newsletter-title">Join our newsletter</h2>
      <p>New releases, shows and news from Good English Records.</p>
      <form>
        <input type="email" placeholder="Email address" required>
        <button type="submit">Join</button>
      </form>
      <p class="newsletter-thanks">Thanks for joining.</p>
    </div>
  </div>'''


# ---------- News ----------
def news(p):
    feat = NEWS[:NEWS_GALLERY]
    slides = "\n".join(f'          <a class="slide{" active" if i == 0 else ""}" href="{href(p, l)}"><img src="{p}{img}" alt=""><span class="news-caption">{t} — {a}</span></a>'
                        for i, (img, d, t, a, sm, l) in enumerate(feat))
    picks = "\n".join(f'''          <button class="star news-pick{" active" if i == 0 else ""}" aria-label="Show {t}">
            <span class="news-x">{STAR}</span>
            <img src="{p}{img}" alt="">
          </button>''' for i, (img, d, t, a, sm, l) in enumerate(feat))
    items = "\n".join(f'''      <li>
        <a class="news-item" href="{href(p, l)}">
          <div class="news-img"><img src="{p}{img}" alt=""></div>
          <div class="news-text">
            <h3>{t}</h3>
            <p class="news-meta"><span>{d}</span><span>{a}</span></p>
            <p class="news-summary">{sm}</p>
          </div>
        </a>
      </li>''' for img, d, t, a, sm, l in NEWS)
    return f'''  <main class="news-page">
    <section class="news-gallery" aria-label="Featured announcements">
      <div class="news-side">
        <h1 class="news-title">News</h1>
        <div class="news-picks">
{picks}
        </div>
      </div>
      <div class="news-main">
        <div class="news-frame">
{slides}
        </div>
      </div>
    </section>

    <section class="news-all">
      <h2 class="section-title">All News</h2>
      <ul class="news-list">
{items}
      </ul>
    </section>
  </main>'''


def news_article(img, date, title, artist, summary, slug):
    paras = [b.strip() for b in open(f"tools/news/{slug}.txt").read().split("\n\n") if b.strip()]
    pics = NEWS_IMAGES.get(slug, [])

    def body(p):
        out = []
        middle = len(paras) // 2
        for n, text in enumerate(paras):
            cls = ' class="article-riyl"' if text.upper().startswith("RIYL") else ""
            out.append(f"      <p{cls}>{html.escape(text, quote=False)}</p>")
            if pics and n == middle - 1:
                figs = "\n".join(f'        <img src="{p}{src}" alt="{html.escape(alt)}">' for src, alt in pics)
                out.append(f'      <figure class="article-pair">\n{figs}\n      </figure>')
        text = "\n".join(out)
        return f'''  <main class="article">
    <div class="article-hero"><img src="{p}{img}" alt=""></div>
    <header class="article-head">
      <p class="news-meta"><span>{date}</span><span>{artist}</span></p>
      <h1>{title}</h1>
    </header>
    <div class="article-body">
{text}
    </div>
    <p class="back-link"><a href="{p}news.html">&larr; All news</a></p>
  </main>'''
    return body


# ---------- Artists ----------
def artists(p):
    squares = "\n".join(f'          <a href="{p}artists/{slug}.html" data-artist="{slug}"><div class="artist-img" style="background-image: url(\'{p}images/artists/{slug}.jpg\')"></div></a>'
                        for name, slug in ARTISTS)
    names = "\n".join(f'      <li><a href="{p}artists/{slug}.html" data-artist="{slug}">{name}</a></li>' for name, slug in ARTISTS)
    return f'''  <main class="artists-page">
    <section class="artist-band" aria-label="Artist photos">
      <div class="artist-viewport">
        <div class="artist-row">
{squares}
        </div>
      </div>
    </section>
    <ul class="artist-names">
{names}
    </ul>
  </main>'''


def artist_page(name, slug):
    tracks = "\n".join(f'''        <li class="track" data-src="">
          <button class="track-play" aria-label="Play Track title {n}"><span class="icon-play"></span></button>
          <span class="track-num">{n:02d}</span>
          <span class="track-title">Track title {n}</span>
          <span class="track-time">0:00</span>
        </li>''' for n in range(1, 5))

    def body(p):
        return f'''  <main class="artist-detail">
    <div class="artist-top">
      <div class="artist-photo"><img src="{p}images/artists/{slug}.jpg" alt="{name}"></div>
      <div class="artist-info">
        <h1 class="artist-name">{name}</h1>
        <nav class="socials artist-socials" aria-label="{name} on social media">
          <a href="#" aria-label="{name} on Instagram"><img src="{p}icons/instagram.svg" alt=""></a>
          <a href="#" aria-label="{name} on TikTok"><img src="{p}icons/tiktok.svg" alt=""></a>
          <a href="#" aria-label="{name} on Bandcamp"><img src="{p}icons/bandcamp.svg" alt=""></a>
          <a href="#" aria-label="{name} on YouTube"><img src="{p}icons/youtube.svg" alt=""></a>
        </nav>
        <p class="artist-links">
          <a href="{p}store.html?filter=vinyl">Vinyl</a>
          <a href="{p}store.html?filter=cd">CDs</a>
        </p>
        <p class="artist-bio">Bio placeholder. A few sentences about {name} will go here: where they're from, who's in the band, how they formed, their sound and recent releases. A second sentence or two can cover press quotes, upcoming shows or what's coming next.</p>
      </div>
    </div>

    <section class="player" aria-label="Listen to {name}">
      <h2 class="player-title">Listen</h2>
      <div class="player-now">
        <button class="player-main" aria-label="Play"><span class="icon-play"></span></button>
        <div class="player-meta">
          <p class="player-track">Select a track</p>
          <div class="player-bar"><div class="player-progress"></div></div>
        </div>
        <span class="player-clock">0:00</span>
      </div>
      <ol class="track-list">
{tracks}
      </ol>
      <audio preload="none"></audio>
    </section>

    <p class="back-link"><a href="{p}artists.html">&larr; All artists</a></p>
  </main>'''
    return body


# ---------- Store ----------
def store(p):
    items = "\n".join(f'''      <a class="product" href="{link}" data-category="{cat}" {product_data(p, n, artist, price, cat, img, link)}>
        <div class="product-img"{img_style(p, img)}></div>
        <p class="product-name">{n}</p>
        <p class="product-price">{price}</p>
      </a>''' for n, artist, price, cat, img, link in PRODUCTS)
    return f'''  <main class="store-page">
    <div class="store-logo"><img src="{p}images/logo.png" alt="Good English Records"></div>
    <nav class="store-filters" aria-label="Filter products">
      <button class="filter active" data-filter="all">All Products</button>
      <button class="filter" data-filter="vinyl">Vinyl</button>
      <button class="filter" data-filter="cd">CDs</button>
    </nav>
    <div class="product-grid">
{items}
    </div>
  </main>

{PRODUCT_POP}'''


# ---------- Contact ----------
def contact(p):
    bio = "\n".join(f"      <p>{b}</p>" for b in BIO)
    return f'''  <main class="contact-page">
    <div class="contact-info">
      <h1>Good English Records</h1>
{bio}
      <p class="contact-email"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      {signup("signup-left")}
    </div>
  </main>'''


page("index.html", "Good English Records", "Home", home)
page("artists.html", "Artists — Good English Records", "Artists", artists)
for name, slug in ARTISTS:
    page(f"artists/{slug}.html", f"{name} — Good English Records", "Artists", artist_page(name, slug))
page("store.html", "Store — Good English Records", "Store", store)
page("news.html", "News — Good English Records", "News", news)
for img, date, title, artist, summary, link in NEWS:
    if link.startswith("news/"):
        slug = link[len("news/"):-len(".html")]
        page(link, f"{title} — Good English Records", "News", news_article(img, date, title, artist, summary, slug))
page("contact.html", "Contact — Good English Records", "Contact", contact)
