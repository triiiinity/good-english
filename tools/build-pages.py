pages = [("index.html","Home"),("artists.html","Artists"),("store.html","Store"),("contact.html","Contact")]
SOCIALS = '''        <a href="https://www.instagram.com/goodenglishrecords" target="_blank" rel="noopener" aria-label="Instagram"><img src="icons/instagram.svg" alt=""></a>
        <a href="https://www.tiktok.com/@goodenglishrecords" target="_blank" rel="noopener" aria-label="TikTok"><img src="icons/tiktok.svg" alt=""></a>
        <a href="#" aria-label="Bandcamp"><img src="icons/bandcamp.svg" alt=""></a>
        <a href="#" aria-label="YouTube"><img src="icons/youtube.svg" alt=""></a>'''
STAR = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 4 C53 36 64 47 96 50 C64 53 53 64 50 96 C47 64 36 53 4 50 C36 47 47 36 50 4 Z"/></svg>'
def header(cur):
    nav = "\n".join(f'      <a href="{f}"{" aria-current=\"page\"" if n==cur else ""}>{"Contact Us" if n=="Contact" else n}</a>' for f,n in pages)
    return f'''  <header class="site-header">
    <div class="header-left">
      <a class="logo" href="index.html"><img src="images/logo.png" alt="Good English Records"></a>
      <nav class="socials" aria-label="Social media">
{SOCIALS}
      </nav>
    </div>
    <nav class="site-nav" aria-label="Main">
{nav}
    </nav>
  </header>'''
FOOTER = f'''  <footer class="site-footer">
    <a class="footer-logo" href="index.html"><img src="images/logo.png" alt="Good English Records"></a>
    <nav class="socials" aria-label="Social media">
{SOCIALS}
    </nav>
    <p class="credit"><a href="https://trinitylester.com" target="_blank" rel="noopener">website made by trinity</a></p>
  </footer>'''
def page(title, body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="icon" href="images/logo.png">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
{body}

{FOOTER}
  <script src="js/main.js"></script>
</body>
</html>
'''
# Banner slides: image, caption, link to press release (placeholders for now)
slides = [("images/artists-1.jpg","Press release headline one — caption goes here","#"),
          ("images/artists-2.jpg","Press release headline two — caption goes here","#"),
          ("images/artists-3.jpg","Press release headline three — caption goes here","#")]
slide_html = "\n".join(f'      <a class="slide{" active" if i==0 else ""}" href="{l}" data-caption="{c}"><img src="{s}" alt=""></a>' for i,(s,c,l) in enumerate(slides))
star_html = "\n".join(f'      <button class="star{" active" if i==0 else ""}" aria-label="Show photo {i+1}">{STAR}</button>' for i in range(len(slides)))
press = "\n".join(f'''      <a class="press-card" href="#">
        <div class="press-img"><img src="{s}" alt=""></div>
        <p class="press-date">Month DD, 2026</p>
        <h3>Press release title {i+1}</h3>
        <p class="press-summary">A one- or two-sentence summary of the announcement goes here, giving readers the gist before they click through.</p>
      </a>''' for i,(s,_,_) in enumerate(slides))
artists = "\n".join(f'''      <a class="artist" href="#">
        <div class="artist-img"></div>
        <p>Band Name {i}</p>
      </a>''' for i in range(1,6))
home = header("Home") + f'''

  <section class="banner-wrap" aria-label="Featured press">
    <div class="banner">
{slide_html}
      <div class="stars">
{star_html}
      </div>
    </div>
    <p class="banner-caption" aria-live="polite"></p>
  </section>

  <section class="section">
    <h2 class="section-title">Announcements</h2>
    <div class="press-grid">
{press}
    </div>
  </section>

  <section class="section">
    <h2 class="section-title">Artists</h2>
    <div class="artist-grid">
{artists}
    </div>
  </section>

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
open("index.html","w").write(page("Good English Records", home))
for f,n in pages[1:]:
    label = "Contact Us" if n=="Contact" else n
    open(f,"w").write(page(f"{label} — Good English Records", header(n)+f'\n\n  <main class="placeholder">{label} — coming soon</main>'))
