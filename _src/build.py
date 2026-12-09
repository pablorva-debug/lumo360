#!/usr/bin/env python3
"""Builds the Lumo360 and Lumo Practice landing pages.

Each page's content lives in _src/pages/<name>.py as a PAGE dict.
Run from the repo root:  python3 _src/build.py

Pages belong to a brand, defined in BRANDS below. The brand supplies the
wordmark, navigation, breadcrumb root, footer wording and sign-up link for
the shared template, so the same template prints either a Lumo360 page or a
Lumo Practice page.

It writes <slug>.html for every page, refreshes the footer link list in
index.html (between the footer-links markers) and rewrites sitemap.xml.
_src/ is excluded from the deployed site by .assetsignore.
"""
import html
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES_DIR = ROOT / "_src" / "pages"
sys.path.insert(0, str(PAGES_DIR))  # lets page files import _blocks
SITE = "https://lumo360.io"
ANALYTICS = """<!-- Cloudflare Web Analytics -->
<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "459b66a3a97c4500aeb68c1223ba2dfc"}'></script>
<!-- End Cloudflare Web Analytics -->
"""
LASTMOD = "2026-10-09"
# Case studies are hand-written static pages in the repo root, not generated.
STORIES = ["story-graduate-scheme", "story-seasonal-hiring", "story-tech-scaleup"]

# ---------------------------------------------------------------------------
# Brands. Everything that differs between Lumo360 and Lumo Practice lives here;
# the template below reads from it and knows nothing about either name.
# ---------------------------------------------------------------------------
BRANDS = {
    "hire": {
        "wordmark": ("Lumo", "360"),
        "name": "Lumo360",
        "home": "/",
        "body_class": "",
        "logo_colours": ("#1A3252", "#2060A8"),
        "nav": [("/#problem", "Why Lumo360"), ("/#how", "How it works"),
                ("/#trust", "Trust"), ("/#faq", "FAQ")],
        "start_extra": "",
        "footer_line": "Screening Intelligence · Lumo360",
        "footer_tagline": "Designed for people. Built for trust.",
        "footer_copy": "© 2026 Lumo360",
        "cta_title": "Give candidates a conversation.<br>Give your team <em>the evidence.</em>",
        "cta_sub": ("See a Lumo360 interview and the report it produces, using one of your own "
                    "job descriptions."),
        "cta_label": "Book a demo",
        "cross_links": [("Lumo Practice for educators", "/lumopractice")],
    },
    "practice": {
        "wordmark": ("Lumo ", "Practice"),
        "name": "Lumo Practice",
        "home": "/lumopractice",
        "body_class": "practice",
        "logo_colours": ("#1A3252", "#2060A8"),
        "nav": [("/lumopractice#how", "How it works"), ("/lumopractice#report", "The report"),
                ("/lumopractice#trust", "Privacy"), ("/lumopractice#faq", "FAQ")],
        "start_extra": "&amp;aud=practice",
        "footer_line": "Interview Practice · Lumo Practice",
        "footer_tagline": "Practice that says what to fix.",
        "footer_copy": "© 2026 Lumo Practice",
        "cta_title": "Give every student the practice<br><em>only a few of them get.</em>",
        "cta_sub": ("See a real practice interview and the report it produces, set for one of the "
                    "roles your students actually apply for."),
        "cta_label": "Book a walkthrough",
        "cross_links": [("Lumo360 for hiring teams", "/")],
    },
}

# Order controls the footer link list on every page.
ORDER = [
    "one_way_video",
    "phone_screen",
    "agencies",
    "ico",
    "eu_ai_act",
    "structured",
    "hirevue",
    "spark_hire",
    "willo",
    "odro",
    "sonru",
    "launchpad",
]

# Pages belonging to each brand, in footer order.
PRACTICE_ORDER = [
    "practice_home",
    "practice_universities",
    "practice_mock_interview",
]

BRAND_ORDER = {
    "hire": ORDER,
    "practice": PRACTICE_ORDER,
}


def load_pages():
    """Every page across every brand, each tagged with the brand it belongs to."""
    pages = []
    for brand_key, names in BRAND_ORDER.items():
        for name in names:
            path = PAGES_DIR / f"{name}.py"
            spec = importlib.util.spec_from_file_location(name, path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            page = dict(mod.PAGE)
            page.setdefault("brand", brand_key)
            pages.append(page)
    return pages


def brand_of(p):
    return BRANDS[p.get("brand", "hire")]


def siblings(p, pages):
    """Pages of the same brand, in order."""
    return [q for q in pages if q.get("brand", "hire") == p.get("brand", "hire")]


def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


LOGO = """<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 44 44" fill="none">
        <circle cx="22" cy="22" r="16" stroke="{c1}" stroke-width="2.5" stroke-dasharray="84 16" stroke-dashoffset="4" stroke-linecap="round"/>
        <circle cx="22" cy="22" r="9" stroke="{c2}" stroke-width="2" stroke-dasharray="44 12" stroke-dashoffset="-8" stroke-linecap="round"/>
        <circle cx="22" cy="22" r="2.5" fill="{c2}"/>
      </svg>"""

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 44 44'%3E"
           "%3Ccircle cx='22' cy='22' r='16' stroke='%231A3252' stroke-width='2.5' stroke-dasharray='84 16' "
           "stroke-dashoffset='4' stroke-linecap='round' fill='none'/%3E%3Ccircle cx='22' cy='22' r='9' "
           "stroke='%232060A8' stroke-width='2' stroke-dasharray='44 12' stroke-dashoffset='-8' "
           "stroke-linecap='round' fill='none'/%3E%3Ccircle cx='22' cy='22' r='2.5' fill='%232060A8'/%3E%3C/svg%3E")


def footer_links_html(p, pages, indent="      "):
    brand = brand_of(p)
    home_slug = brand["home"].strip("/")
    lines = [f'{indent}<a href="{brand["home"]}">Home</a>']
    for q in siblings(p, pages):
        if q["slug"] == home_slug:
            continue  # "Home" already points here
        lines.append(f'{indent}<a href="/{q["slug"]}">{esc(q["footer_label"])}</a>')
    for label, href in brand.get("cross_links", []):
        lines.append(f'{indent}<a href="{href}">{esc(label)}</a>')
    return "\n".join(lines)


def faq_schema(faqs):
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in faqs
        ],
    }, indent=2, ensure_ascii=False)


def breadcrumb_schema(p):
    brand = brand_of(p)
    home = SITE + brand["home"]
    items = [{"@type": "ListItem", "position": 1, "name": brand["name"], "item": home}]
    if p.get("crumb"):
        items.append({"@type": "ListItem", "position": 2, "name": p["crumb"],
                      "item": f'{SITE}/{p["slug"]}'})
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    }, indent=2, ensure_ascii=False)


def faq_html(faqs):
    items = "\n".join(
        f"""      <details>
        <summary>{esc(q)}</summary>
        <p>{a}</p>
      </details>""" for q, a in faqs)
    return f"""<section id="faq">
  <div class="page">
    <div class="section-head">
      <p class="section-label">FAQ</p>
      <h2 class="section-title">Common questions</h2>
    </div>
    <div class="faq">
{items}
    </div>
  </div>
</section>"""


def related_html(page, pages):
    picks = [p for p in siblings(page, pages) if p["slug"] in page.get("related", [])]
    if not picks:
        return ""
    cards = "\n".join(
        f'      <a href="/{p["slug"]}">{esc(p["footer_label"])}<span>{esc(p["related_blurb"])}</span></a>'
        for p in picks)
    return f"""<section class="bg-white" id="related">
  <div class="page">
    <div class="section-head">
      <p class="section-label">Keep reading</p>
      <h2 class="section-title">Related guides</h2>
    </div>
    <div class="related">
{cards}
    </div>
  </div>
</section>"""


def sources_html(sources):
    if not sources:
        return ""
    items = "\n".join(f'      <li id="src-{i}">{s}</li>' for i, s in enumerate(sources, 1))
    return f"""<div class="sources">
  <div class="page">
    <h2>Sources</h2>
    <ol>
{items}
    </ol>
  </div>
</div>"""


def render(p, pages):
    brand = brand_of(p)
    url = f'{SITE}/{p["slug"]}'
    demo = f'/start?src={p["slug"]}&amp;intent=demo{brand["start_extra"]}'
    sections = "\n\n".join(p["sections"])
    cta = p.get("cta", {})
    cta_title = cta.get("title", brand["cta_title"])
    cta_sub = cta.get("sub", brand["cta_sub"])
    cta_label = cta.get("label", brand["cta_label"])
    secondary = p.get("secondary")
    secondary_html = (f'\n      <a href="{secondary[1]}" class="btn-secondary">{esc(secondary[0])}</a>'
                      if secondary else "")
    # Pages in a subfolder need an absolute stylesheet path; root pages keep the
    # relative one they have always had.
    css_href = "/assets/landing.css" if "/" in p["slug"] else "assets/landing.css"
    body_attr = f' class="{brand["body_class"]}"' if brand["body_class"] else ""
    word_a, word_b = brand["wordmark"]
    c1, c2 = brand["logo_colours"]
    nav_items = "\n".join(f'      <li><a href="{href}">{esc(label)}</a></li>'
                          for href, label in brand["nav"])
    crumbs_html = (f'\n    <p class="crumbs"><a href="{brand["home"]}">{esc(brand["name"])}</a>'
                   f' &nbsp;/&nbsp; {esc(p["crumb"])}</p>' if p.get("crumb") else "")
    hero_copy = f"""{crumbs_html}
    <p class="hero-kicker">{esc(p["kicker"])}</p>
    <h1>{p["h1"]}</h1>
    <p class="hero-sub">{p["sub"]}</p>
    <div class="hero-actions">
      <a href="{demo}" class="btn-primary">{esc(cta_label)} <span aria-hidden="true">→</span></a>{secondary_html}
    </div>"""
    # A page can carry an illustrative visual beside the hero copy (hero_visual).
    # Without one the hero stays a single column, exactly as before.
    if p.get("hero_visual"):
        hero_inner = f"""
    <div class="hero-grid">
      <div class="hero-copy">{hero_copy}
      </div>
      {p["hero_visual"]}
    </div>"""
    else:
        hero_inner = hero_copy
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- Generated by _src/build.py from _src/pages/. Edit the source, not this file. -->
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["description"])}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="{FAVICON}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(p["og_title"])}">
<meta property="og:description" content="{esc(p["description"])}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:locale" content="en_GB">
<meta property="og:site_name" content="{esc(brand["name"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(p["og_title"])}">
<meta name="twitter:description" content="{esc(p["description"])}">
<meta name="twitter:image" content="{SITE}/og-image.jpg">
<script type="application/ld+json">
{breadcrumb_schema(p)}
</script>
<script type="application/ld+json">
{faq_schema(p["faqs"])}
</script>
<link rel="preload" href="/assets/fonts/dm-sans-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/archivo-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts/fonts.css">
<link rel="stylesheet" href="{css_href}">
</head>
<body{body_attr}>

<nav class="nav">
  <div class="page">
    <a href="{brand["home"]}" class="nav-left" aria-label="{esc(brand["name"])} home">
      {LOGO.format(size=30, c1=c1, c2=c2)}
      <span class="nav-wordmark">{word_a}<span>{word_b}</span></span>
    </a>
    <ul class="nav-links" id="nav-links">
{nav_items}
    </ul>
    <div style="display:flex; align-items:center; gap:8px;">
      <a href="{demo}" class="nav-cta">{esc(cta_label)}</a>
      <button class="nav-toggle" id="nav-toggle" aria-label="Toggle menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
</nav>

<header class="hero">
  <div class="page">{hero_inner}
  </div>
</header>

<main>

{sections}

{faq_html(p["faqs"])}

{related_html(p, pages)}

<section id="demo-cta">
  <div class="page">
    <div class="cta-block">
      <h2 class="section-title">{cta_title}</h2>
      <p class="cta-sub">{cta_sub}</p>
      <a href="{demo}" class="btn-primary-light">{esc(cta_label)} <span aria-hidden="true">→</span></a>
    </div>
  </div>
</section>

{sources_html(p.get("sources", []))}

</main>

<footer class="footer">
  <div class="page">
    <nav class="footer-links" aria-label="Footer">
{footer_links_html(p, pages)}
    </nav>
    <div class="footer-row">
      <div class="footer-left">
        {LOGO.format(size=18, c1="#B0B8C4", c2="#B0B8C4")}
        <span class="footer-copy">{esc(brand["footer_line"])}</span>
      </div>
      <span class="footer-tagline">{esc(brand["footer_tagline"])}</span>
      <span class="footer-copy">{esc(brand["footer_copy"])} · <a href="/privacy" style="color: #6B7280; text-decoration: underline; text-underline-offset: 3px;">Privacy</a></span>
    </div>
  </div>
</footer>

<script>
  const navToggle = document.getElementById('nav-toggle');
  const navLinks = document.getElementById('nav-links');
  navToggle.addEventListener('click', () => {{
    const open = navLinks.classList.toggle('open');
    navToggle.classList.toggle('open', open);
    navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  }});
</script>
{ANALYTICS}</body>
</html>
"""


FOOTER_GROUPS = [
    ("Compare alternatives", ["one-way-video-interview-alternative", "hirevue-alternative", "spark-hire-alternative",
                              "willo-alternative", "sonru-alternative", "odro-alternative", "launchpad-alternative"]),
    ("Use cases", ["automate-phone-screening", "ai-screening-for-recruitment-agencies"]),
    ("Guides and case studies", ["ico-ai-recruitment-questions", "eu-ai-act-recruitment", "structured-interviews"]),
]
STORY_LABELS = [("story-graduate-scheme", "Graduate scheme: 1,000 applicants"),
                ("story-seasonal-hiring", "Seasonal hiring: 300 roles"),
                ("story-tech-scaleup", "Tech scale-up: 12 roles")]
# Extra columns appended to the homepage footer, as (title, [(label, href)]).
HOMEPAGE_EXTRA_GROUPS = [
    ("For educators", [("Lumo Practice", "/lumopractice"),
                       ("University careers services", "/lumopractice/university-careers-services")]),
]


def homepage_footer_nav(pages, indent="      "):
    by_slug = {p["slug"]: p for p in pages}
    cols = []
    for title, slugs in FOOTER_GROUPS:
        links = [f'{indent}    <a href="/{sl}">{esc(by_slug[sl]["footer_label"])}</a>' for sl in slugs]
        if title.startswith("Guides"):
            links += [f'{indent}    <a href="/{sl}.html">{esc(lbl)}</a>' for sl, lbl in STORY_LABELS]
        cols.append(f'{indent}<div>\n{indent}  <p class="footer-nav-title">{esc(title)}</p>\n'
                    + "\n".join(links) + f"\n{indent}</div>")
    for title, links_in in HOMEPAGE_EXTRA_GROUPS:
        links = [f'{indent}    <a href="{href}">{esc(label)}</a>' for label, href in links_in]
        cols.append(f'{indent}<div>\n{indent}  <p class="footer-nav-title">{esc(title)}</p>\n'
                    + "\n".join(links) + f"\n{indent}</div>")
    return "\n".join(cols)


def update_index(pages):
    path = ROOT / "index.html"
    s = path.read_text()
    start, end = "<!-- footer-links:start -->", "<!-- footer-links:end -->"
    if start not in s:
        print("index.html has no footer-links markers; leaving it unchanged")
        return
    block = f"{start}\n{homepage_footer_nav(pages)}\n      {end}"
    s2 = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: block, s, flags=re.S)
    path.write_text(s2)


def write_sitemap(pages):
    urls = [(SITE + "/", LASTMOD, "1.0")] + [
        (f'{SITE}/{p["slug"]}', p.get("lastmod", LASTMOD), p.get("priority", "0.7")) for p in pages] + [
        (f"{SITE}/{n}.html", LASTMOD, "0.6") for n in STORIES]
    body = "\n".join(
        f"""  <url>
    <loc>{u}</loc>
    <lastmod>{d}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{pr}</priority>
  </url>""" for u, d, pr in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n')


def main():
    pages = load_pages()
    for p in pages:
        out = ROOT / f'{p["slug"]}.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(p, pages))
        print("wrote", p["slug"] + ".html")
    update_index([p for p in pages if p.get("brand", "hire") == "hire"])
    write_sitemap(pages)
    print("updated index.html footer and sitemap.xml")


if __name__ == "__main__":
    main()
