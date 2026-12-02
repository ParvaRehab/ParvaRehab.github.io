"""Build the static GitHub Pages site. Run with python -B scripts/build_site.py."""

from html import escape
from pathlib import Path

from site_content import (
    BOOKING_PHONE,
    CONTENT,
    DIRECTIONS,
    INSTAGRAM_HANDLE,
    INSTAGRAM_URL,
    PAGES,
    SITE_URL,
)


ROOT = Path(__file__).resolve().parents[1]
PHOTOS = {
    "balance-training": (1480, 1973),
    "movement-studio": (1320, 1760),
    "training-equipment": (1320, 1760),
    "training-floor": (1240, 1653),
    "training-studio": (1420, 1862),
    "training-space": (1240, 1745),
    "consultation-room": (1240, 1653),
    "office": (1240, 1653),
    "taha-qasemi": (745, 1280),
    "javad-karimi": (729, 1280),
    "entrance-night": (1280, 1024),
    "website-qr": (492, 492),
}
HERO_PHOTO_SIZES = "(max-width: 680px) calc(100vw - 32px), (max-width: 1280px) 47vw, 625px"
SERVICE_PHOTO_SIZES = "(max-width: 680px) calc(100vw - 32px), (max-width: 1280px) 31vw, 400px"
GALLERY_PHOTO_SIZES = "(max-width: 680px) 47vw, (max-width: 1280px) 31vw, 400px"
ENTRANCE_PHOTO_SIZES = "(max-width: 680px) calc(100vw - 32px), (max-width: 1280px) 54vw, 690px"


def path(language, page):
    prefix = "/" if language == "fa" else "/en/"
    return prefix if page == "home" else f"{prefix}{page}/"


def photo(name, copy, *, eager=False, sizes=HERO_PHOTO_SIZES):
    width, height = PHOTOS[name]
    extension = "png" if name == "website-qr" else "webp"
    source = f"/assets/photos/{name}.{extension}"
    preview = f"{name}-720.webp"
    responsive = ""
    if (ROOT / "assets" / "photos" / preview).is_file():
        responsive = f' srcset="/assets/photos/{preview} 720w, {source} {width}w" sizes="{sizes}"'
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (
        f'<img src="{source}"{responsive} width="{width}" height="{height}" '
        f'alt="{escape(copy["alt"][name])}" {loading}>'
    )


def button(href, label, style="primary"):
    return f'<a class="button button-{style}" href="{escape(href)}">{escape(label)}</a>'


def call_button(copy):
    return button(f"tel:{BOOKING_PHONE}", copy["book"])


def phone_link(copy):
    return f'<a class="phone" href="tel:{BOOKING_PHONE}"><bdi>{escape(copy["phone"])}</bdi></a>'


def navigation(language, active, copy):
    links = []
    for page, label in zip(PAGES, copy["nav"], strict=True):
        current = ' aria-current="page"' if page == active else ""
        links.append(f'<a href="{path(language, page)}"{current}>{escape(label)}</a>')
    return "\n".join(links)


def section_heading(title, description=""):
    intro = f'<p>{escape(description)}</p>' if description else ""
    return f'<div class="section-heading"><h2>{escape(title)}</h2>{intro}</div>'


def figure(name, caption, copy, *, sizes):
    return f"<figure>{photo(name, copy, sizes=sizes)}<figcaption>{escape(caption)}</figcaption></figure>"


def next_visit(copy):
    return f"""
<section class="wrap next-visit">
  <div>
    <h2>{escape(copy["next_title"])}</h2>
    <p>{escape(copy["next_text"])}</p>
  </div>
  {call_button(copy)}
</section>"""


def facts(copy, language, *, full_address=False):
    address = f'{escape(copy["address"])}<br>{escape(copy["unit"])}'
    location = address if full_address else (
        f'<a href="{path(language, "contact")}">{escape(copy["city"])}</a>'
    )
    instagram = ""
    if full_address:
        instagram = (
            f'\n  <div><dt>{escape(copy["instagram"])}</dt><dd>'
            f'<a href="{escape(INSTAGRAM_URL)}"><bdi dir="ltr">@{escape(INSTAGRAM_HANDLE)}</bdi></a></dd></div>'
        )
    return f"""
<dl class="facts">
  <div><dt>{escape(copy["appointment"])}</dt><dd>{phone_link(copy)}</dd></div>
  <div><dt>{escape(copy["opening_hours"])}</dt><dd>{escape(copy["hours"])}</dd></div>
  <div><dt>{escape(copy["location"])}</dt><dd>{location}</dd></div>{instagram}
</dl>"""


def home(language, copy):
    item = copy["home"]
    title, accent = map(escape, item["heading"])
    service_cards = []
    for name, description, page, image, fragment in item["service_cards"]:
        href = path(language, page) + fragment
        service_cards.append(f"""
      <article class="service-card">
        <a href="{href}">
          <div class="card-photo">{photo(image, copy, sizes=SERVICE_PHOTO_SIZES)}</div>
          <div class="card-copy"><h3>{escape(name)}</h3><p>{escape(description)}</p></div>
        </a>
      </article>""")
    visit = path(language, "corrective-exercise") + "#first-visit"
    return f"""
<section class="hero-shell">
  <div class="wrap home-hero">
    <div class="hero-copy">
      <p class="location-line">{escape(copy["city"])}</p>
      <h1>{title}<span>{accent}</span></h1>
      <p class="lead">{escape(item["intro"])}</p>
      <div class="actions">{call_button(copy)}{button("#services", copy["read_more"], "outline")}</div>
    </div>
    <figure class="hero-photo">
      {photo("balance-training", copy, eager=True)}
      <figcaption>{escape(item["hero_caption"])}</figcaption>
    </figure>
  </div>
  <div class="wrap home-facts">{facts(copy, language)}</div>
</section>

<section class="wrap section" id="services">
  {section_heading(item["services_heading"], item["services_intro"])}
  <div class="service-grid">{"".join(service_cards)}
  </div>
</section>

<section class="wrap section feature">
  <div class="feature-photo">{photo("consultation-room", copy)}</div>
  <div class="feature-copy">
    <h2>{escape(item["visit_heading"])}</h2>
    <p>{escape(item["visit_intro"])}</p>
    {button(visit, item["visit_link"], "outline")}
  </div>
</section>
{next_visit(copy)}"""


def page_intro(item, image, copy):
    return f"""
<div class="hero-shell">
  <section class="wrap inner-hero">
    <div class="inner-copy">
      <p class="location-line">{escape(copy["city"])}</p>
      <h1>{escape(item["heading"])}</h1>
      <p class="lead">{escape(item["intro"])}</p>
    </div>
    <div class="inner-photo">{photo(image, copy, eager=True)}</div>
  </section>
</div>"""


def story_steps(steps):
    return "\n".join(
        f"    <li><h3>{escape(title)}</h3><p>{escape(detail)}</p></li>"
        for title, detail in steps
    )


def corrective(language, copy):
    item = copy["corrective-exercise"]
    conditions = "\n".join(
        f"    <article><h3>{escape(title)}</h3><p>{escape(detail)}</p></article>"
        for title, detail in item["conditions"]
    )
    return f"""
{page_intro(item, "movement-studio", copy)}
<section class="wrap section">
  {section_heading(item["conditions_title"])}
  <div class="detail-grid">
{conditions}
  </div>
</section>
<section class="wrap section visit-section" id="first-visit">
  {section_heading(item["visit_title"])}
  <div class="visit-layout">
    <ol class="story-steps">
{story_steps(item["visit_steps"])}
    </ol>
    <aside class="visit-note">
      <h3>{escape(item["bring_title"])}</h3>
      <p>{escape(item["bring"])}</p>
      <h3>{escape(item["audience_title"])}</h3>
      <p>{escape(item["audience"])}</p>
    </aside>
  </div>
</section>
{next_visit(copy)}"""


def sport(language, copy):
    item = copy["return-to-sport"]
    points = "\n".join(f"      <li>{escape(point)}</li>" for point in item["performance_points"])
    visit = path(language, "corrective-exercise") + "#first-visit"
    return f"""
{page_intro(item, "balance-training", copy)}
<section class="wrap section">
  {section_heading(item["process_title"])}
  <ol class="story-steps sport-steps">
{story_steps(item["process"])}
  </ol>
</section>
<section class="wrap section feature" id="performance">
  <div class="feature-photo">{photo("training-equipment", copy)}</div>
  <div class="feature-copy">
    <h2>{escape(item["performance_title"])}</h2>
    <p>{escape(item["performance_text"])}</p>
    <ul class="key-points">
{points}
    </ul>
    {button(visit, item["visit_link"], "outline")}
  </div>
</section>
{next_visit(copy)}"""


def about(language, copy):
    item = copy["about"]
    people = "\n".join(
        f"""    <article class="profile">
      <div class="profile-photo">{photo(image, copy)}</div>
      <div class="profile-copy"><h3>{escape(name)}</h3><p>{escape(title)}</p></div>
    </article>"""
        for name, title, image in item["team"]
    )
    gallery = "\n".join(
        f"    {figure(name, caption, copy, sizes=GALLERY_PHOTO_SIZES)}"
        for name, caption in item["space"]
    )
    return f"""
{page_intro(item, "training-studio", copy)}
<section class="wrap section">
  {section_heading(item["team_title"])}
  <div class="team-grid">
{people}
  </div>
</section>
<section class="wrap section">
  {section_heading(item["space_title"], item["space_intro"])}
  <div class="facility-gallery">
{gallery}
  </div>
</section>
{next_visit(copy)}"""


def contact(language, copy):
    item = copy["contact"]
    return f"""
<div class="hero-shell">
  <section class="wrap contact-hero">
    <div class="inner-copy">
      <p class="location-line">{escape(copy["city"])}</p>
      <h1>{escape(item["heading"])}</h1>
      <p class="lead">{escape(item["intro"])}</p>
      <div class="actions">
        {call_button(copy)}
        {button(DIRECTIONS, copy["directions"], "outline")}
      </div>
    </div>
    <div class="contact-details">{facts(copy, language, full_address=True)}</div>
  </section>
</div>
<section class="wrap section entrance-section">
  {section_heading(item["entrance_title"], item["entrance_text"])}
  <div class="entrance-photo">
    {figure("entrance-night", item["entrance_caption"], copy, sizes=ENTRANCE_PHOTO_SIZES)}
  </div>
</section>
<section class="wrap section contact-notes">
  <div class="booking-note">
    <h2>{escape(item["booking_title"])}</h2>
    <p>{escape(item["booking_text"])}</p>
    {call_button(copy)}
  </div>
  <div class="qr-note">
    {photo("website-qr", copy)}
    <div><h2>{escape(item["qr_title"])}</h2><p>{escape(item["qr_text"])}</p></div>
  </div>
</section>"""


RENDER = {
    "home": home,
    "corrective-exercise": corrective,
    "return-to-sport": sport,
    "about": about,
    "contact": contact,
}


def render_page(language, page):
    copy = CONTENT[language]
    item = copy[page]
    other = "en" if language == "fa" else "fa"
    direction = "rtl" if language == "fa" else "ltr"
    switch_label = "English" if other == "en" else "فارسی"
    title = escape(f'{item["title"]} | {copy["site_name"]}')
    description = escape(item["description"])
    current_url = SITE_URL + path(language, page)
    links = navigation(language, page, copy)
    homepage = path(language, "home")
    language_switch = (
        f'<a class="language-switch" href="{path(other, page)}" lang="{other}" '
        f'hreflang="{other}">{switch_label}</a>'
    )
    return f"""<!doctype html>
<html lang="{language}" dir="{direction}" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#191a16">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{current_url}">
  <link rel="alternate" hreflang="fa" href="{SITE_URL}{path("fa", page)}">
  <link rel="alternate" hreflang="en" href="{SITE_URL}{path("en", page)}">
  <link rel="alternate" hreflang="x-default" href="{SITE_URL}{path("fa", page)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{current_url}">
  <meta property="og:image" content="{SITE_URL}/assets/parva-logo.jpg">
  <link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48 64x64" type="image/x-icon">
  <link rel="apple-touch-icon" href="/assets/parva-icon.png" sizes="180x180">
  <script src="/assets/theme.js"></script>
  <link rel="stylesheet" href="/assets/styles.css">
</head>
<body class="page-{page}">
  <a class="skip-link" href="#content">{escape(copy["skip"])}</a>
  <header class="site-header">
    <div class="wrap header-layout">
      <a class="brand" href="{homepage}" aria-label="{escape(copy["site_name"])}">
        <img src="/assets/parva-logo.jpg" width="52" height="52" alt="">
        <span><strong>{escape(copy["brand"])}</strong><small>{escape(copy["tagline"])}</small></span>
      </a>
      <nav class="desktop-nav" aria-label="{escape(copy["navigation"])}">
{links}
      </nav>
      <div class="header-actions">
        {language_switch}
        <button class="theme-toggle" type="button" hidden
          data-light-label="{escape(copy["light_theme"])}" data-dark-label="{escape(copy["dark_theme"])}">
          <span class="theme-icon" aria-hidden="true"></span>
          <span class="theme-label">{escape(copy["light_theme"])}</span>
        </button>
        <details class="mobile-nav">
          <summary>{escape(copy["menu"])}</summary>
          <nav aria-label="{escape(copy["navigation"])}">
{links}
          </nav>
        </details>
      </div>
    </div>
  </header>

  <main id="content" tabindex="-1">{RENDER[page](language, copy)}
  </main>

  <footer class="site-footer">
    <div class="wrap footer-layout">
      <a class="brand footer-brand" href="{homepage}">
        <img src="/assets/parva-logo.jpg" width="52" height="52" alt="">
        <span><strong>{escape(copy["brand"])}</strong><small>{escape(copy["tagline"])}</small></span>
      </a>
      <div><p>{escape(copy["address"])}</p><p>{escape(copy["unit"])}</p></div>
      <div><p>{phone_link(copy)}</p><p>{escape(copy["hours"])}</p></div>
    </div>
  </footer>
</body>
</html>
"""


def main():
    for language in CONTENT:
        for page in PAGES:
            target = ROOT / path(language, page).lstrip("/") / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render_page(language, page), encoding="utf-8")


if __name__ == "__main__":
    main()
