#!/usr/bin/env python3
"""Generates the HTML pages of the static SynapTek site into <repo>/site.

Shared header, footer and components live here once. CSS and JS in site/assets are edited directly.
Usage: python3 scripts/build_site.py
"""
import os
import re
import sys
from urllib.parse import quote

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
EMAIL = "admin@synap-tek.com"
# Public base URL of the deployed site. Change this one value if the site moves to a custom domain.
SITE_URL = "https://synap-tek.com/"
SITEMAP_PAGES = ["index.html", "covelens.html", "firmguard.html", "certforge.html", "wirefault.html", "v6verity.html"]
YEAR = "2026"


def mailto(subject):
    return f"mailto:{EMAIL}?subject={quote(subject)}"


# ---------------------------------------------------------------- icons
_P = {
    "lens": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.6-4.6"/><path d="M7.5 10.5h6M10.5 7.5v6"/>',
    "chip": '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.4-7.5 9.9-4.3-1.5-7.5-5.3-7.5-9.9V6z"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M12 6.8V9M12 15v2.2M6.8 12H9M15 12h2.2"/>',
    "badge": '<circle cx="12" cy="9" r="5.5"/><path d="m9.6 9 1.7 1.7 3.2-3.2"/><path d="M8.3 13.4 7 21l5-2.6 5 2.6-1.3-7.6"/>',
    "wave": '<path d="M2 12h3.5l2.5-6 4 13 3-9 2 4H22"/>',
    "net": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5V12m0 0-5.2 5.2M12 12l5.2 5.2"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "chevl": '<path d="m15 6-6 6 6 6"/>',
    "chevr": '<path d="m9 6 6 6-6 6"/>',
    "pause": '<path d="M9 5v14M15 5v14"/>',
    "play": '<path d="M7.5 5v14L19 12z"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    "scale": '<path d="M12 3v18M7 21h10M5 7h14M5 7l-2.5 6a2.5 2.5 0 0 0 5 0zM19 7l-2.5 6a2.5 2.5 0 0 0 5 0z"/>',
    "filecheck": '<path d="M14 3H6.5A1.5 1.5 0 0 0 5 4.5v15A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5V8z"/><path d="M14 3v5h5M9 14.5l2 2 4-4"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10.5" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/><circle cx="12" cy="15.5" r="1.3"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.2A6.5 6.5 0 0 1 21.5 20"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.4 8.6-8 9.9C7.4 20.6 4 17 4 12V6z"/><path d="m9 12 2 2 4-4"/>',
    "terminal": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="m7 9.5 3 2.5-3 2.5M13 15h4"/>',
    "gov": '<path d="M3 21h18M5 21v-9M9.7 21v-9M14.3 21v-9M19 21v-9M2.5 9.5 12 4l9.5 5.5z"/>',
    "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
    "antenna": '<path d="M12 12v9M8.5 21h7"/><circle cx="12" cy="10" r="2"/><path d="M8 6a5.7 5.7 0 0 0 0 8M16 6a5.7 5.7 0 0 1 0 8M5.2 3.2a9.7 9.7 0 0 0 0 13.6M18.8 3.2a9.7 9.7 0 0 1 0 13.6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "code": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "flask": '<path d="M9 3h6M10 3v6.2L4.6 18.4A1.7 1.7 0 0 0 6.1 21h11.8a1.7 1.7 0 0 0 1.5-2.6L14 9.2V3"/><path d="M7.2 15h9.6"/>',
    "bolt": '<path d="M13 2.5 4.5 13.5H12l-1 8 8.5-11H12z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    "alert": '<path d="M12 3.5 2.5 20h19z"/><path d="M12 10v4.5M12 17.2v.3"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-7"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "link": '<path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4L11.5 6"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1.5-1.5"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 4 19V7.5A1.5 1.5 0 0 1 5.5 6H10"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="9.5" r="1.8"/><path d="m21 16-5-5-9 9"/>',
    "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
    "spell": '<path d="M4 17 8 7l4 10M5.5 13.5h5"/><path d="m13 16 2.5 2.5L21 13"/>',
    "split": '<path d="M12 3v18"/><rect x="3" y="6" width="6" height="12" rx="1.5"/><rect x="15" y="6" width="6" height="12" rx="1.5"/>',
    "hash": '<path d="M9 3 7 21M17 3l-2 18M4 8.5h16.5M3.5 15.5H20"/>',
    "history": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7.5V12l3 2"/>',
    "data": '<ellipse cx="12" cy="5.5" rx="8" ry="3"/><path d="M4 5.5v13c0 1.7 3.6 3 8 3s8-1.3 8-3v-13"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "printer": '<path d="M7 9V3.5h10V9"/><rect x="3.5" y="9" width="17" height="8" rx="2"/><path d="M7 14h10v6.5H7z"/>',
    "box": '<path d="m12 2.5 8.5 4.8v9.4L12 21.5l-8.5-4.8V7.3z"/><path d="m3.5 7.3 8.5 4.8 8.5-4.8M12 12.1v9.4"/>',
    "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L21 13l-8 8-4.5-4.5 8-8z" transform="translate(-2 -2)"/><path d="M3 21l6-6"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "plug": '<path d="M9 2.5V7M15 2.5V7M6 7h12v4a6 6 0 0 1-12 0zM12 17v4.5"/>',
    "key": '<circle cx="8" cy="15" r="4.5"/><path d="m11.2 11.8 9.3-9.3M17 6l3 3M14.5 8.5l2 2"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "git": '<circle cx="6" cy="5" r="2.2"/><circle cx="6" cy="19" r="2.2"/><circle cx="18" cy="8" r="2.2"/><path d="M6 7.2v9.6M18 10.2c0 4-4.5 4-9.8 6.6"/>',
    "heart": '<path d="M3 12h4l2-4 3 8 2-4h7"/>',
    "repeat": '<path d="M17 2.5 20.5 6 17 9.5"/><path d="M3.5 11.5V10A4 4 0 0 1 7.5 6h13M7 21.5 3.5 18 7 14.5"/><path d="M20.5 12.5V14a4 4 0 0 1-4 4h-13"/>',
    "server": '<rect x="3.5" y="4" width="17" height="7" rx="1.8"/><rect x="3.5" y="13" width="17" height="7" rx="1.8"/><path d="M7.5 7.5h.01M7.5 16.5h.01"/>',
    "cloudoff": '<path d="M3 3l18 18"/><path d="M8.5 6.6A6 6 0 0 1 17.7 10 4 4 0 0 1 20.6 16M17 18H7a4.5 4.5 0 0 1-1.3-8.8"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3"/>',
    "car": '<path d="M5 17h14M4.5 17v-4.5L7 7h10l2.5 5.5V17"/><circle cx="8" cy="17" r="1.8"/><circle cx="16" cy="17" r="1.8"/>',
    "factory": '<path d="M3 21V10l6 3.5V10l6 3.5V5h6v16z"/><path d="M7 17h2M12 17h2M17 17h2"/>',
    "med": '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M12 8v8M8 12h8"/>',
    "sync": '<path d="M20 11A8 8 0 0 0 5.6 6.4L3.5 8.5"/><path d="M3.5 3.5v5h5"/><path d="M4 13a8 8 0 0 0 14.4 4.6l2.1-2.1"/><path d="M20.5 20.5v-5h-5"/>',
}


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{_P[name]}</svg>')


LOGO = ('<svg class="brand-mark" viewBox="0 0 40 40" aria-hidden="true" focusable="false">'
        '<rect width="40" height="40" rx="11" fill="#132e52"/>'
        '<path d="M11 27.5 20 12l9 15.5M11 27.5h18M20 12v9.5" fill="none" stroke="#00a89d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="20" cy="12" r="3.8" fill="#f28c28"/><circle cx="11" cy="27.5" r="3.6" fill="#3fd1c6"/>'
        '<circle cx="29" cy="27.5" r="3.6" fill="#3fd1c6"/><circle cx="20" cy="21.5" r="2.6" fill="#fff"/></svg>')

PRODUCTS = [
    # slug, name, icon, domain, short
    ("covelens", "CoveLens", "lens", "Digital public services",
     "GIGW 3.0 and WCAG 2.2 accessibility scanning, guided manual testing and audit-ready evidence."),
    ("firmguard", "FirmGuard", "chip", "Connected devices",
     "Customer-hosted firmware security assurance for CCTV and IoT builders."),
    ("certforge", "CertForge", "badge", "Connected devices",
     "Structured CCTV/IoT test, evaluation and certification-readiness."),
    ("wirefault", "Wirefault", "wave", "Networks &amp; telecom",
     "Protocol fuzzing and robustness testing mapped to NCCS ITSAR clauses."),
    ("v6verity", "V6Verity", "net", "Networks &amp; telecom",
     "IPv6 conformance, interoperability and IPv6 Ready Logo readiness."),
]


# ---------------------------------------------------------------- chrome
def head(title, desc, page, fname):
    full = title if page == "index" else f"{title} | SynapTek"
    url = SITE_URL if fname == "index.html" else SITE_URL + fname
    if page == "404":
        meta = '<meta name="robots" content="noindex">'
    else:
        meta = f'<link rel="canonical" href="{url}">\n  <meta property="og:url" content="{url}">'
    return f"""<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0b1f3a">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="SynapTek">
  <meta property="og:title" content="{full}">
  <meta property="og:description" content="{desc}">
  {meta}
  <meta property="og:image" content="{SITE_URL}assets/img/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="SynapTek: assurance you can evidence, compliance you can defend">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@600;700;800&amp;display=swap">
  <link rel="stylesheet" href="assets/css/styles.css">
  <script>document.documentElement.classList.add("js");</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
"""


def header(page):
    def cur(slug):
        return ' aria-current="page"' if slug == page else ""

    items = []
    for i, (slug, name, ic, domain, short) in enumerate(PRODUCTS):
        feat = ' class="dd-featured"' if i == 0 else ""
        label = f"{name} <span class=\"visually-hidden\">(flagship)</span>" if i == 0 else name
        items.append(
            f'<li{feat}><a href="{slug}.html"{cur(slug)}><span class="dd-icon">{icon(ic)}</span>'
            f'<span><strong>{label}</strong><span class="dd-text">{short}</span></span></a></li>')
    prod_active = ' aria-current="true"' if page in [p[0] for p in PRODUCTS] else ""
    home = "" if page == "index" else "index.html"
    return f"""<header class="site-header">
  <div class="container nav">
    <a class="brand" href="index.html" aria-label="SynapTek home">{LOGO}<span>Synap<span class="tek">Tek</span></span></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-menu" aria-label="Open menu">{icon("menu", "icon-open")}{icon("close", "icon-close")}</button>
    <nav class="nav-menu" id="nav-menu" aria-label="Main">
      <ul class="nav-links">
        <li>
          <button type="button" data-dropdown-toggle aria-expanded="false" aria-controls="products-menu"{prod_active}>Products {icon("chev", "chev")}</button>
          <ul class="dropdown" id="products-menu" hidden>
            {"".join(items)}
          </ul>
        </li>
        <li><a href="{home}#values">Values</a></li>
        <li><a href="{home}#customers">Who we serve</a></li>
        <li><a href="{home}#approach">Approach</a></li>
        <li><a href="{home}#contact">Contact</a></li>
      </ul>
      <a class="btn btn-primary btn-sm" href="{mailto("Request a SynapTek demo")}">Book a demo {icon("arrow")}</a>
    </nav>
  </div>
</header>
"""


def footer():
    prod = "".join(f'<li><a href="{s}.html">{n}</a></li>' for s, n, *_ in PRODUCTS)
    return f"""<footer class="site-footer">
  <div class="tricolor" aria-hidden="true"></div>
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="index.html" aria-label="SynapTek home">{LOGO}<span>Synap<span class="tek">Tek</span></span></a>
        <p>Assurance and compliance engineering for connected devices, networks and digital public services.</p>
      </div>
      <div>
        <h2>Products</h2>
        <ul>{prod}</ul>
      </div>
      <div>
        <h2>Company</h2>
        <ul>
          <li><a href="index.html#values">Our values</a></li>
          <li><a href="index.html#customers">Who we serve</a></li>
          <li><a href="index.html#approach">How we engage</a></li>
          <li><a href="index.html#contact">Contact</a></li>
        </ul>
      </div>
      <div>
        <h2>Get in touch</h2>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{mailto("CoveLens GIGW readiness pilot")}">Book a GIGW readiness pilot</a></li>
          <li><a href="{mailto("Partnership enquiry")}">Partnerships</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; <span id="year">{YEAR}</span> SynapTek. All rights reserved.</p>
      <p>SynapTek products provide testing, pre-screening and evidence management. They do not issue certifications or replace accredited audits.</p>
    </div>
  </div>
</footer>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- components
def card(ic, title, text, warm=False, cls="", delay=0):
    w = " warm" if warm else ""
    d = f" d{delay}" if delay else ""
    return (f'<article class="card reveal{d} {cls}"><div class="icon{w}">{icon(ic)}</div>'
            f'<h3>{title}</h3><p>{text}</p></article>')


def cards(items, grid="grid-3", warm_every=0):
    out = []
    for i, it in enumerate(items):
        warm = bool(warm_every) and (i % warm_every == warm_every - 1)
        out.append(card(*it, warm=warm, delay=(i % 3) + 1))
    return f'<div class="{grid}">{"".join(out)}</div>'


def section_head(eyebrow, title, sub="", center=False):
    c = " center" if center else ""
    s = f'<p class="sub">{sub}</p>' if sub else ""
    return f'<div class="section-head{c} reveal"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>{s}</div>'


def checklist(items):
    return '<ul class="checklist">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def xlist(items):
    return '<ul class="xlist">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def stats(items):
    out = []
    for num, text, *rest in items:
        warm = " warm" if rest and rest[0] else ""
        out.append(f'<div class="stat reveal"><dt class="{warm.strip()}">{num}</dt><dd>{text}</dd></div>')
    return f'<dl class="stats">{"".join(out)}</dl>'


def steps(items, cols=5):
    out = []
    for it in items:
        when = f'<span class="when">{it[2]}</span>' if len(it) > 2 else ""
        out.append(f'<li class="step reveal">{when}<h3>{it[0]}</h3><p>{it[1]}</p></li>')
    return f'<ol class="steps" style="--cols: {cols}">{"".join(out)}</ol>'


def callout(text, ic="flag"):
    return f'<div class="callout reveal">{icon(ic)}<p>{text}</p></div>'


def panel(title, rows, foot=None, extra="", label="Illustrative product view"):
    r = []
    for ic, strong, span, pill, tone in rows:
        alt = " alt" if tone == "warm" else ""
        pc = f" {tone}" if tone else ""
        r.append(f'<div class="panel-row"><div class="pr-icon{alt}">{icon(ic)}</div>'
                 f'<div><strong>{strong}</strong><span>{span}</span></div><em class="pill{pc}">{pill}</em></div>')
    f = ""
    if foot:
        f = f'<div class="panel-foot"><span>{foot[0]}</span><span class="ok">{foot[1]}</span></div>'
    return (f'<div class="panel" role="img" aria-label="{label}: {title}">'
            f'<div class="panel-head"><div class="panel-dots"><i></i><i></i><i></i></div>'
            f'<span class="panel-title">{title}</span><span class="panel-meta">Illustrative</span></div>'
            f'{extra}{"".join(r)}{f}</div>')


def product_hero(slug, name, label, tagline, lead, primary, visual, proof=None):
    ic = next(p[2] for p in PRODUCTS if p[0] == slug)
    pp = ""
    if proof:
        pp = '<ul class="proof-points">' + "".join(f"<li>{icon('check')}{p}</li>" for p in proof) + "</ul>"
    return f"""<section class="hero page-hero" aria-labelledby="page-title">
  <div class="container">
    <nav aria-label="Breadcrumb"><ol class="breadcrumb"><li><a href="index.html">Home</a></li><li><a href="index.html#products">Products</a></li><li aria-current="page">{name}</li></ol></nav>
    <div class="hero-grid">
      <div>
        <div class="product-badge"><span class="pb-icon">{icon(ic)}</span><span class="pb-label">{label}</span></div>
        <h1 id="page-title">{name}</h1>
        <p class="tagline">{tagline}</p>
        <p class="lead">{lead}</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="{primary[1]}">{primary[0]} {icon("arrow")}</a>
          <a class="btn btn-ghost" href="#capabilities">Explore capabilities</a>
        </div>
        {pp}
      </div>
      <div class="reveal d2">{visual}</div>
    </div>
  </div>
</section>
<div class="tricolor" aria-hidden="true"></div>
"""


def cta_block(title, text, primary, secondary=None, eyebrow="Next step"):
    sec = ""
    if secondary:
        sec = f'<a class="btn btn-ghost" href="{secondary[1]}">{secondary[0]}</a>'
    return f"""<section class="section tight" aria-labelledby="cta-title">
  <div class="container">
    <div class="cta reveal">
      <div>
        <p class="eyebrow">{eyebrow}</p>
        <h2 id="cta-title">{title}</h2>
        <p>{text}</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-primary" href="{primary[1]}">{primary[0]} {icon("arrow")}</a>
        {sec}
      </div>
    </div>
  </div>
</section>
"""


def page(fname, title, desc, slug, body):
    html = head(title, desc, slug, fname) + header(slug) + '<main id="main" tabindex="-1">\n' + body + "</main>\n" + footer()
    if slug == "404":
        # 404.html is served for missing paths at any depth, so its own links and assets must be absolute.
        html = re.sub(r'(href|src)="(?!https?:|mailto:|#|data:)([^"]+)"', lambda m: f'{m.group(1)}="{SITE_URL}{m.group(2)}"', html)
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as fh:
        fh.write(html)


# ================================================================ HOME
def build_home():
    hero_panel = panel("Assurance workspace", [
        ("lens", "CoveLens · GIGW 3.0 pre-screen", "All 50 Annexure II points reported", "Human review", ""),
        ("chip", "FirmGuard · Release comparison", "Firmware v2.4 compared with v2.3", "Evidence pack", "warm"),
        ("badge", "CertForge · Readiness profile", "Signed catalog · every gap stays visible", "Auditable", "cool"),
        ("wave", "Wirefault · Robustness trace", "Every test case mapped to an ITSAR clause", "Traceable", ""),
        ("net", "V6Verity · Core conformance", "RFC 8200 · RFC 4861 · RFC 4862", "Readiness", "warm"),
    ], foot=("sha256 9f2c…a71e", "✓ integrity verified"), label="Illustration of a SynapTek assurance workspace")

    standards = [
        ("GIGW 3.0", "Govt. websites"), ("WCAG 2.2", "Accessibility"), ("NCCS ITSAR", "Telecom security"),
        ("IPv6 Ready", "Networking"), ("IoTSCS-P01", "CCTV &amp; IoT"), ("GitHub Enterprise", "DevSecOps"),
    ]
    std = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in standards)

    # Every figure below is taken from the matching product page; keep them in sync.
    showcase = {
        "covelens": ("Flagship · Digital public services",
                     "GIGW 3.0 and WCAG 2.2 accessibility scanning, guided manual testing and audit-ready evidence for government websites, from first scan to signed-off evidence.",
                     ["Automated pre-screening across all 50 GIGW Annexure II points", "Guided manual protocols with independent sign-off", "Integrity-hashed <em>gigw-pack</em> evidence bundles"],
                     [("50/50", "GIGW accessibility points in every report"), ("46", "points with guided manual protocols"),
                      ("10,000", "link destinations checked per scan"), ("0", "automated “pass” claims. Humans sign off")],
                     ("Book a pilot", mailto("CoveLens GIGW readiness pilot"))),
        "firmguard": ("Connected devices",
                      "Customer-hosted firmware security assurance for CCTV and IoT builders. One assessment covers firmware source and the shipped root filesystem, without either leaving your network.",
                      ["Source analysis and safe firmware extraction in one assessment", "Release-to-release comparison against a pinned assessment", "Findings published to GitHub Enterprise Cloud or Server"],
                      [("2", "inputs in one assessment: source and firmware"), ("3", "editions: Code, Binary and Scanner Core"),
                       ("SARIF", "and Checks published to GitHub Enterprise"), ("0", "uploads of source or firmware during analysis")],
                      ("Request a briefing", mailto("FirmGuard product briefing"))),
        "certforge": ("Connected devices · Certification readiness",
                      "Turn firmware, authorised device observations, operator declarations and signed assessment catalogs into auditable evidence for IoTSCS-P01 workflows.",
                      ["Profiles selected from vendor-signed assessment catalogs", "Every job records catalog version, profiles and omitted checks", "Incomplete and unsupported results stay visible, never collapsed into a pass"],
                      [("7", "distinct result states, never collapsed into “no findings”"), ("3", "evidence sources: firmware, device and declarations"),
                       ("Signed", "assessment catalogs, verified before use"), ("0", "telemetry or vendor callbacks in the Local Edition")],
                      ("Request a briefing", mailto("CertForge product briefing"))),
        "wirefault": ("In development · Networks &amp; telecom",
                      "Protocol fuzzing and robustness testing that checks network equipment behaves safely under malformed, unexpected or hostile input, with evidence mapped to NCCS ITSAR clauses.",
                      ["Open, documented protocol-model DSL for custom and proprietary protocols", "Every test case traces back to an ITSAR clause", "Self-hosted in your lab, with PCAP evidence and crash triage"],
                      [("~55", "target protocol suites, scoped to the ITSAR list"), ("15", "suites planned for the M1 MVP"),
                       ("4", "platform pillars beyond a mutation engine"), ("3", "milestones to full protocol parity")],
                      ("Ask about early access", mailto("Wirefault early access"))),
        "v6verity": ("Networks &amp; telecom",
                     "IPv6 conformance, interoperability, regression and diagnostics, so you walk into formal IPv6 Ready Logo testing already knowing where your product stands.",
                     ["Tests mapped to RFCs and IPv6 Ready test-specification versions", "Real IPv6 frames on a real link, captured and decoded", "Regression runs on every build to catch IPv6 behaviour changes"],
                     [("7", "IPv6 Core domains mapped, from base header to SLAAC"), ("5", "IPv6 Ready Logo programme categories aligned"),
                      ("5", "stages, from conformance to pre-certification"), ("0", "logos conferred. Official testing stays with approved labs")],
                     ("Request a briefing", mailto("V6Verity product briefing"))),
    }
    tabs, slides = [], []
    for i, (slug, name, ic, domain, _short) in enumerate(PRODUCTS):
        flag, desc, points, figures, (cta, href) = showcase[slug]
        on = i == 0
        tabs.append(f'<button type="button" role="tab" class="ct" id="ct-{slug}" aria-controls="cs-{slug}" '
                    f'aria-selected="{str(on).lower()}" tabindex="{0 if on else -1}">'
                    f'<span class="ct-icon">{icon(ic)}</span><span class="ct-text"><span class="ct-name">{name}</span>'
                    f'<span class="ct-domain">{domain}</span></span><span class="ct-progress" aria-hidden="true"></span></button>')
        warm = ' class="warm"'
        figs = "".join(f'<div class="mini-stat"><dt{warm if n % 3 else ""}>{v}</dt><dd>{d}</dd></div>'
                       for n, (v, d) in enumerate(figures))
        slides.append(f"""<div class="featured-product carousel-slide" role="tabpanel" id="cs-{slug}" aria-roledescription="slide" aria-label="{i + 1} of {len(PRODUCTS)}">
        <div>
          <p class="flag">{icon(ic)} {flag}</p>
          <h3>{name}</h3>
          <p>{desc}</p>
          {checklist(points)}
          <div class="btn-row">
            <a class="btn btn-primary" href="{slug}.html">Explore {name} {icon("arrow")}</a>
            <a class="btn btn-ghost" href="{href}">{cta}</a>
          </div>
        </div>
        <dl class="mini-stats">{figs}</dl>
      </div>""")
    carousel = f"""<div class="carousel reveal" role="region" aria-roledescription="carousel" aria-label="SynapTek products" data-carousel>
      <div class="carousel-bar">
        <div class="carousel-tabs" role="tablist" aria-label="Products">{"".join(tabs)}</div>
        <div class="carousel-controls">
          <button type="button" class="cc-btn" data-carousel-toggle aria-label="Pause automatic rotation">{icon("pause", "i-pause")}{icon("play", "i-play")}</button>
          <button type="button" class="cc-btn" data-carousel-prev aria-label="Previous product">{icon("chevl")}</button>
          <button type="button" class="cc-btn" data-carousel-next aria-label="Next product">{icon("chevr")}</button>
        </div>
      </div>
      <div class="carousel-viewport" aria-live="off">
        <div class="carousel-track">
      {"".join(slides)}
        </div>
      </div>
    </div>"""

    values = [
        ("scale", "Honest by design",
         "We never report more than the evidence supports. Gaps, unknowns and manual checks stay visible instead of being collapsed into a clean result."),
        ("filecheck", "Evidence you can defend",
         "Every finding traces back to a clause, point or RFC, with integrity hashes, provenance and audit history that reviewers can inspect."),
        ("lock", "Your data stays yours",
         "Customer-hosted and offline-first options. No hidden telemetry, no vendor callbacks, and no source or firmware leaves your network unless you choose."),
        ("users", "People make the call",
         "Automation pre-screens; people decide. Separation of duties, independent review and locked verdicts are built into the workflow."),
        ("shield", "Security built in",
         "Tenant isolation, SSRF defences, least privilege and signed artefacts are product requirements from day one, not add-ons."),
        ("terminal", "Fits how you deliver",
         "Dashboard, API, CLI and CI integration, including GitHub Enterprise, so assurance becomes part of every release rather than a last-minute scramble."),
    ]

    audience = [
        ("gov", "Ministries, departments and state portals",
         "Track GIGW readiness across portals, compare progress over time and keep evidence ready ahead of formal review.", ["CoveLens"]),
        ("users", "PSUs and public bodies",
         "Bring citizen-facing sites and services in line with GIGW accessibility expectations.", ["CoveLens"]),
        ("cpu", "CCTV and IoT device builders",
         "Ship firmware with security findings, release comparisons and certification-readiness evidence.", ["FirmGuard", "CertForge"]),
        ("antenna", "Telecom vendors and TSTLs",
         "Meet robustness-testing obligations with fuzzing evidence that traces to ITSAR clauses.", ["Wirefault"]),
        ("globe", "Network equipment vendors",
         "Prepare for IPv6 Ready Logo testing with conformance, interoperability and regression runs.", ["V6Verity"]),
        ("code", "Agencies, integrators and test labs",
         "Build assurance into delivery and CI, run structured manual testing and hand over evidence with each release.", ["CoveLens", "FirmGuard"]),
    ]
    aud = []
    for i, (ic, t, d, prods) in enumerate(audience):
        tags = "".join(f"<li>{p}</li>" for p in prods)
        aud.append(f'<article class="card reveal d{(i % 3) + 1}"><div class="icon{" warm" if i % 3 == 2 else ""}">{icon(ic)}</div>'
                   f'<h3>{t}</h3><p>{d}</p><ul class="tags" aria-label="Relevant products">{tags}</ul></article>')

    contact = [
        ("lens", "Book a CoveLens pilot", "A focused four-week GIGW readiness pilot on one of your priority portals.",
         mailto("CoveLens GIGW readiness pilot"), "Request a pilot"),
        ("layers", "Get a product briefing", "A technical walkthrough of FirmGuard, CertForge, Wirefault or V6Verity for your team.",
         mailto("SynapTek product briefing"), "Request a briefing"),
        ("users", "Partner with us", "System integrators, agencies and test labs who want to deliver SynapTek to their customers.",
         mailto("Partnership enquiry"), "Start a conversation"),
    ]
    cc = []
    for i, (ic, t, d, href, link) in enumerate(contact):
        cc.append(f'<article class="card contact-card reveal d{i + 1}"><div class="icon{" warm" if i == 1 else ""}">{icon(ic)}</div>'
                  f'<h3><a href="{href}">{t}</a></h3><p>{d}</p>'
                  f'<span class="text-link more" aria-hidden="true">{link} {icon("arrow")}</span></article>')

    body = f"""<section class="hero" aria-labelledby="hero-title">
  <div class="container hero-grid">
    <div>
      <p class="eyebrow">Assurance &amp; compliance engineering</p>
      <h1 id="hero-title">Assurance you can evidence. <span class="accent">Compliance you can defend.</span></h1>
      <p class="lead">SynapTek builds assurance platforms for connected devices, networks and digital public services, so every claim you make traces back to evidence.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="#products">Explore our products {icon("arrow")}</a>
        <a class="btn btn-ghost" href="{mailto("Request a SynapTek demo")}">Book a demo</a>
      </div>
      <ul class="proof-points">
        <li>{icon("check")}Standards-traceable reports</li>
        <li>{icon("check")}Customer-hosted options</li>
        <li>{icon("check")}Human sign-off built in</li>
      </ul>
    </div>
    <div class="reveal d2">{hero_panel}</div>
  </div>
</section>
<div class="tricolor" aria-hidden="true"></div>

<section class="standards" aria-labelledby="standards-title">
  <div class="container standards-inner">
    <h2 id="standards-title" class="standards-label">Built around the standards our customers answer to</h2>
    <ul class="standards-list">{std}</ul>
  </div>
</section>

<section class="section" id="products" aria-labelledby="products-title">
  <div class="container">
    <div class="section-head reveal"><p class="eyebrow">Product portfolio</p><h2 id="products-title">One assurance mindset. Five specialised platforms.</h2>
      <p class="sub">From government websites to camera firmware and telecom protocol stacks, each SynapTek product turns testing into traceable, reviewable evidence.</p></div>

    {carousel}
  </div>
</section>

<section class="section alt" id="values" aria-labelledby="values-title">
  <div class="container">
    <div class="section-head center reveal"><p class="eyebrow">What we stand for</p><h2 id="values-title">Values engineered into every product</h2>
      <p class="sub">Compliance work is only as good as the evidence behind it. These principles shape how we design, build and ship.</p></div>
    {cards(values, "grid-3", warm_every=3)}
  </div>
</section>

<section class="section dark" id="approach" aria-labelledby="approach-title">
  <div class="container">
    <div class="section-head reveal"><p class="eyebrow">How we engage</p><h2 id="approach-title">Start focused. Prove value. Scale with confidence.</h2>
      <p class="sub">Every engagement begins with a real system of yours and ends with evidence your reviewers can inspect.</p></div>
    {steps([
        ("Scope", "Pick a priority portal, device or product line, along with the standard or programme that matters most.", "Week 1"),
        ("Assess", "Run automated checks, then guided manual testing where people need to judge.", "Weeks 1–3"),
        ("Evidence", "Review findings, a prioritised remediation backlog and a sample evidence pack.", "Week 4"),
        ("Scale", "Roll out across your portfolio with API, CLI and CI integration, plus regression tracking release after release.", "Ongoing"),
    ], cols=4)}
    {callout("Honest by design: our products never report an automated check as a pass on its own. Within recorded scope, only signed human verdicts close a point.", "scale")}
  </div>
</section>

<section class="section" id="customers" aria-labelledby="customers-title">
  <div class="container">
    <div class="section-head reveal"><p class="eyebrow">Who we serve</p><h2 id="customers-title">Built for the teams who carry the compliance burden</h2>
      <p class="sub">Departments see readiness, vendors fix and attach evidence, and independent reviewers sign off, all from one shared source of truth.</p></div>
    <div class="grid-3">{"".join(aud)}</div>
  </div>
</section>

<section class="section alt" id="contact" aria-labelledby="contact-title">
  <div class="container">
    <div class="split center">
      <div class="reveal">
        <p class="eyebrow">Contact</p>
        <h2 id="contact-title">Let’s make your next audit uneventful.</h2>
        <p>Tell us what you need to prove and to whom. We’ll show you how SynapTek gets you there with evidence you can stand behind.</p>
      </div>
      <div class="reveal d1">
        <a class="email-big" href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a>
      </div>
    </div>
    <div class="contact-cards">{"".join(cc)}</div>
  </div>
</section>
"""
    page("index.html", "SynapTek | Assurance and compliance engineering",
         "SynapTek builds assurance and compliance engineering platforms for connected devices, networks and digital public services: CoveLens, FirmGuard, CertForge, Wirefault and V6Verity.",
         "index", body)


# ================================================================ COVELENS
def build_covelens():
    meter = ('<div class="meter"><div class="meter-label"><span>Annexure II accessibility points</span><span>50</span></div>'
             '<div class="meter-bar"><i style="width:8%;background:#3fd1c6"></i><i style="width:92%;background:#f28c28"></i></div>'
             '<div class="meter-legend"><span><b style="background:#3fd1c6"></b>4 automatable checks</span>'
             '<span><b style="background:#f28c28"></b>46 guided manual protocols</span></div></div>')
    visual = panel("GIGW 3.0 readiness", [
        ("search", "Automated pre-screen", "Element-level findings with curated fixes", "Tracked", ""),
        ("users", "Guided manual testing", "Protocols, explicit scope, attached evidence", "In review", "warm"),
        ("box", "gigw-pack export", "Report, evidence, hashes, audit history", "Ready", "cool"),
    ], foot=("automation never reports “passed”", "✓ signed human verdicts"), extra=meter,
        label="Illustration of a CoveLens GIGW readiness report")

    pilot_href = mailto("CoveLens GIGW readiness pilot")
    body = product_hero(
        "covelens", "CoveLens", "Flagship · Digital public services",
        "GIGW 3.0 accessibility readiness, from first scan to signed-off evidence.",
        "Automated pre-screening across all 50 Annexure II points, guided manual testing and an audit-ready evidence pack, all in one platform.",
        ("Book a GIGW readiness pilot", pilot_href), visual,
        proof=["Also scans against WCAG 2.2", "Web dashboard, API and CLI", "CI-ready"])

    body += f"""<section class="section" id="capabilities" aria-labelledby="exec-title">
  <div class="container">
    {section_head("For leadership", '<span id="exec-title">Readiness you can measure, evidence you can defend</span>', "CoveLens shows teams where to act first, proves what people verified, and keeps every site on one platform.")}
    {cards([
        ("bolt", "Faster to readiness", "Automated pre-screening across all 50 GIGW points on every scan, plus regression tracking, shows teams where to act first."),
        ("filecheck", "Evidence you can defend", "Guided manual protocols, independent sign-off, locked verdicts and integrity-hashed evidence packs."),
        ("layers", "One platform, many sites", "GIGW 3.0, WCAG 2.2, regression trends and security scanning, available through the dashboard, API and CLI."),
    ], warm_every=2)}
  </div>
</section>

<section class="section dark tight" aria-label="CoveLens at a glance">
  <div class="container">
    {stats([
        ("50/50", "GIGW accessibility points in every report"),
        ("46", "points with guided manual protocols", True),
        ("10,000", "link destinations checked per scan"),
        ("0", "automated “pass” claims. Humans sign off", True),
    ])}
  </div>
</section>

<section class="section alt" aria-labelledby="challenge-title">
  <div class="container">
    {section_head("The challenge", '<span id="challenge-title">GIGW readiness today is slow, manual and hard to evidence</span>')}
    {cards([
        ("layers", "50 accessibility points", "GIGW 3.0 Annexure II lists 50 accessibility points. Each must be checked across pages, templates and user journeys."),
        ("alert", "Automation alone misleads", "Automated tools detect only a subset of failures. A clean scan is easily mistaken for compliance."),
        ("users", "Manual testing does not scale", "Spreadsheets, screenshots and email threads make tester work hard to repeat, review or trust."),
        ("filecheck", "Evidence is scattered", "Reviewers need scope, tester environment, independent sign-off and history, not just a pass/fail list."),
    ], "grid-4", warm_every=2)}
    {callout("The result: late surprises before audit, repeated rework, and accessibility claims nobody can trace back to evidence.", "alert")}
  </div>
</section>

<section class="section" id="workflow" aria-labelledby="workflow-title">
  <div class="container">
    {section_head("The CoveLens solution", '<span id="workflow-title">One workflow from automated scan to signed-off evidence</span>')}
    {steps([
        ("Scan", "Crawl the site and run a GIGW 3.0 scan across all 50 points."),
        ("Triage", "Element-level findings with curated fixes and code examples."),
        ("Test", "Guided manual protocols for the 46 points that need human judgement."),
        ("Review", "Independent reviewer sign-off. Results lock on approval."),
        ("Export", "gigw-pack evidence bundle, printable report, JSON and CSV."),
    ])}
    <div class="grid-2" style="margin-top:32px">
      {card("chart", "Track progress over time", "Every finding is classified as new, persisting, proven fixed or regressed across repeated scans.")}
      {card("scale", "Honest by design", "Automation never reports a point as “passed”. Within recorded scope, only signed human verdicts close a point.", warm=True)}
    </div>
  </div>
</section>

<section class="section dark" aria-labelledby="coverage-title">
  <div class="container">
    {section_head("GIGW 3.0 coverage", '<span id="coverage-title">Every GIGW report covers all 50 Annexure II accessibility points</span>')}
    {stats([
        ("50", "points listed in every GIGW report, including those that need manual review"),
        ("4", "points with automatable checks: 1.4.3 Contrast, 2.4.2 Page Titled, 3.1.1 Language, 4.1.2 Name/Role/Value", True),
        ("25", "points that were manual-only in WCAG tooling now get bounded, GIGW-specific heuristic signals"),
        ("46", "points covered by versioned, guided manual-testing protocols with pass, fail and N/A criteria", True),
    ])}
    <div class="split" style="margin-top:56px">
      <div class="reveal"><h3 style="font-size:1.5rem;color:#fff">GIGW-specific heuristics include</h3>
        <p style="color:var(--muted-on-dark)">Bounded signals that point testers to likely problems, then leave the verdict to people.</p></div>
      <div class="reveal d1">{checklist([
        "Keyboard operability and keyboard traps",
        "Content on hover or focus, visual order and meaningful sequence",
        "Use of colour, sensory characteristics and images of text",
        "Media alternatives: captions, audio description and live media",
        "Forms, labels, error identification and input events",
        "Cross-page consistency, including the GIGW-only 4.1.1 Parsing point",
    ])}</div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="supp-title">
  <div class="container">
    {section_head("Supplementary GIGW evidence", '<span id="supp-title">GIGW-focused checks that go beyond the 50 points</span>')}
    {cards([
        ("image", "Non-text content (1.1.1) inventory", "Inventories images, SVG, canvas, CSS graphics, image maps and media. Flags placeholder or filename alt text, empty informative alternatives and reused descriptions. Optional on-premises vision model with no cloud fallback."),
        ("link", "Link health", "Internal and external link checks with HTTP status and source pages, bounded to 10,000 destinations and five minutes per scan."),
        ("external", "External website links", "Classifies destinations as government (gov.in, nic.in) or non-government and probes for missing “leaving this website” notices."),
        ("flag", "Offensive-language check", "On by default for new GIGW scans. Flags potentially offensive English terms in text, titles and accessibility labels for human review."),
        ("spell", "Spelling check", "Optional. Accepts British and American English and common Indian government terms, with your own ignore list."),
        ("split", "Kept separate from the 50 points", "Supplementary findings appear in their own report sections and CSVs. They never change accessibility counts or CLI exit codes."),
    ], warm_every=3)}
  </div>
</section>

<section class="section alt" aria-labelledby="manual-title">
  <div class="container split">
    <div class="reveal">
      <p class="eyebrow">Human verification, built in</p>
      <h2 id="manual-title">Guided manual testing with a defensible audit trail</h2>
      {checklist([
        "<strong>Versioned protocols</strong> for all 46 partial points: applicability, expected outcomes, exceptions and pass/fail/N/A criteria.",
        "<strong>Explicit scope.</strong> Testers acknowledge the pages, components and templates a verdict covers.",
        "<strong>Pre-filled workbench.</strong> Automated findings and heuristic observations seed each evaluation.",
        "<strong>Rich evidence.</strong> Screen capture or upload, annotated copies with required text alternatives, plus browser, OS and assistive-technology versions.",
        "<strong>Separation of duties.</strong> Contributors cannot independently review their own work.",
        "<strong>Locked results.</strong> Submitted and approved verdicts are locked; reopening needs an audited reason.",
    ])}
    </div>
    <div class="lifecycle-wrap reveal d2">
      <p class="lifecycle-title">Evaluation lifecycle</p>
      <ol class="lifecycle">
        <li>Create evaluation and confirm scope</li>
        <li>Assign testers</li>
        <li>Test, save drafts, attach evidence</li>
        <li>Submit for independent review</li>
        <li>Approve and lock, or reopen with reason</li>
      </ol>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="pack-title">
  <div class="container">
    {section_head("Reporting and export", '<span id="pack-title">The gigw-pack: audit-ready evidence in one download</span>')}
    {cards([
        ("printer", "Printable report", "All 50 points with recorded scope, independent sign-off and evidence provenance. Print or save as PDF."),
        ("layers", "Protocols and snapshots", "The exact protocol versions used and point-in-time result snapshots."),
        ("image", "Evidence files", "Screenshots and annotated captures, up to 5 MB per object and 50 MB per evaluation."),
        ("hash", "Integrity hashes", "File integrity hashes for every artefact in the pack."),
        ("history", "Verified audit history", "Checkpoint-verified history of who did what, and when."),
        ("data", "Machine-readable data", "JSON and CSV exports, including links, non-text, spelling and offensive-language CSVs."),
    ], warm_every=3)}
    {callout("Automated results and signed human verdicts are always kept separate, so reviewers can see exactly what a person verified.", "filecheck")}
  </div>
</section>

<section class="section alt" aria-labelledby="beyond-title">
  <div class="container">
    {section_head("Beyond GIGW", '<span id="beyond-title">A complete accessibility platform, not just a GIGW checker</span>', "GIGW 3.0 and WCAG 2.2 share one engine, one dashboard and one evidence model.")}
    {cards([
        ("search", "WCAG 2.2 scanning", "The default standard, with element-level findings and per-criterion reporting."),
        ("wrench", "Remediation guidance", "A curated fix for each supported rule, with correct and incorrect code examples."),
        ("chart", "Trends and regressions", "Domain dashboards track new, persisting, fixed and regressed issues over time."),
        ("calendar", "Schedules and crawl profiles", "Recurring WCAG 2.2 scans with saved crawl settings for consistent comparisons."),
        ("terminal", "API, CLI and CI", "Public API with API keys, a standalone CLI that runs locally, and CI-friendly exit codes."),
        ("shield", "Security scanning module", "Optional web security assessments with CI policy gates and retest workflows."),
    ], warm_every=3)}
  </div>
</section>

<section class="section dark" aria-labelledby="hood-title">
  <div class="container">
    {section_head("For technical decision makers", '<span id="hood-title">How it works under the hood</span>')}
    <ol class="pipeline reveal">
      <li><strong>URL guard</strong><span>Scheme allowlist, DNS checks, private and metadata address blocking</span></li>
      <li><strong>Crawler</strong><span>Same-origin crawl, robots.txt and sitemap ingestion, URL normalisation</span></li>
      <li><strong>Scanner</strong><span>Headless browser rendering with axe-core rules and GIGW heuristics</span></li>
      <li><strong>Analysis</strong><span>Normalisation, component grouping, coverage matrix, trend lifecycle</span></li>
      <li><strong>Reporting</strong><span>Dashboard, printable report, gigw-pack, JSON and CSV</span></li>
    </ol>
    <dl class="stack reveal">
      <div><dt>Interfaces</dt><dd>React web dashboard · Fastify HTTP API with session auth and API keys · wcag-scan CLI (local or remote)</dd></div>
      <div><dt>Execution</dt><dd>Queue-based workers run scans and project trend history on completion</dd></div>
      <div><dt>Data</dt><dd>PostgreSQL with row-level security per tenant · blob storage for evidence · durable audit and lifecycle history</dd></div>
      <div><dt>Optional</dt><dd>Loopback-only local vision model for non-text review · independently deployable security callback service</dd></div>
    </dl>
  </div>
</section>

<section class="section" aria-labelledby="trust-title">
  <div class="container split">
    <div class="reveal">
      <p class="eyebrow">Security and data handling</p>
      <h2 id="trust-title">Built for government-grade trust</h2>
      {checklist([
        "<strong>Tenant isolation:</strong> a multi-tenant service with database row-level security.",
        "<strong>SSRF defence:</strong> scheme allowlist; private, link-local and metadata address blocking; redirect re-validation.",
        "<strong>Scoped crawling:</strong> same-origin crawl that respects robots.txt and sitemaps within configured limits.",
        "<strong>Local-only AI:</strong> the optional vision model runs on loopback only. No cloud fallback and no model download during scans.",
        "<strong>Controlled sharing:</strong> printing is user-triggered; reports are not uploaded or shared via public links.",
    ])}
    </div>
    <div class="reveal d2">
      <h3 style="font-size:1.4rem;color:var(--navy)">Deployment options</h3>
      <div class="grid-2" style="grid-template-columns:1fr">
        {card("server", "Managed service", "Web dashboard and public API for your team and vendors.")}
        {card("terminal", "Standalone CLI", "Run GIGW scans locally against a URL and write reports to disk.", warm=True)}
        {card("git", "Pipeline integration", "Submit scans from CI with idempotency keys and gate builds on results.")}
      </div>
    </div>
  </div>
</section>

<section class="section alt" id="claims" aria-labelledby="claims-title">
  <div class="container">
    {section_head("Claims you can defend", '<span id="claims-title">Honest by design: what CoveLens does and does not claim</span>', center=True)}
    <div class="claims">
      <div class="claim-col accent-bar reveal d1">
        <h3>CoveLens does</h3>
        {checklist([
            "Pre-screen all 50 GIGW accessibility points automatically",
            "Show every point automation cannot fully decide",
            "Record signed human verdicts within explicit scope",
            "Produce traceable, integrity-protected evidence",
            "Produce a VPAT or Accessibility Conformance Report",
            "Shorten preparation for formal audits",
        ])}
      </div>
      <div class="claim-col accent-bar warm reveal d2">
        <h3>CoveLens does not</h3>
        {xlist([
            "Issue a GIGW compliance certificate",
            "Replace an STQC or NIC audit",
            "Report an automated point as “passed”",
            "Establish legal compliance on its own",
        ])}
      </div>
    </div>
    {callout("Why it matters: your team never has to walk back a claim in front of an auditor.", "scale")}
  </div>
</section>

<section class="section" aria-labelledby="for-title">
  <div class="container">
    {section_head("Customers", '<span id="for-title">Who CoveLens is for</span>')}
    {cards([
        ("gov", "Ministries and departments", "Track GIGW readiness across portals and keep evidence ready ahead of formal review."),
        ("globe", "State government portals", "Scan many sites consistently and compare progress over time."),
        ("users", "PSUs and public bodies", "Bring citizen-facing sites and services in line with GIGW accessibility expectations."),
        ("code", "Web agencies and system integrators", "Build accessibility into delivery and CI, and hand over evidence with each release."),
        ("flask", "Accessibility consultants and test labs", "Run structured manual testing with independent review and exportable packs."),
    ], "grid-5", warm_every=2)}
    {callout("One shared source of truth: departments see readiness, vendors fix issues and attach evidence, and independent reviewers sign off, all in the same platform.", "users")}
  </div>
</section>

<section class="section dark" aria-labelledby="pilot-title">
  <div class="container">
    {section_head("Next steps", '<span id="pilot-title">Start with a focused GIGW readiness pilot</span>')}
    {steps([
        ("Scope", "Select a priority portal, key templates and critical user journeys.", "Week 1"),
        ("Automated scan", "Run a GIGW 3.0 scan with link, language and non-text checks.", "Weeks 1–2"),
        ("Manual testing", "We walk your team, or ours, through protocols for high-priority points.", "Weeks 2–3"),
        ("Readout", "Review findings, remediation priorities and a sample gigw-pack.", "Week 4"),
    ], cols=4)}
    {callout("You leave the pilot with a 50-point GIGW readiness picture, a prioritised remediation backlog and a sample evidence pack your auditors can inspect.", "filecheck")}
  </div>
</section>
"""
    body += cta_block("Make GIGW readiness measurable, repeatable and defensible.",
                      "Talk to the SynapTek team to schedule a live CoveLens demo or a GIGW readiness pilot.",
                      ("Book a GIGW readiness pilot", pilot_href), ("Request a live demo", mailto("CoveLens live demo")),
                      eyebrow="CoveLens by SynapTek")
    body += ('<div class="container"><p class="disclaimer" style="margin:0 auto 72px">CoveLens provides automated pre-screening '
             'and evidence management. It is not a GIGW certificate or an STQC or NIC audit.</p></div>\n')
    page("covelens.html", "CoveLens: GIGW 3.0 and WCAG 2.2 accessibility readiness",
         "CoveLens by SynapTek: automated pre-screening across all 50 GIGW 3.0 Annexure II points, guided manual testing and audit-ready evidence packs for government websites.",
         "covelens", body)


# ================================================================ FIRMGUARD
def build_firmguard():
    term = ('<div class="terminal"><span class="prompt">$</span> firmguard-binary scan --rootfs ./camera-rootfs --output ./out\n'
            '<span class="ok">✓</span> rootfs extracted safely <span class="dim">(SquashFS 4.0)</span>\n'
            '<span class="ok">✓</span> services and attack surface inventoried\n'
            '<span class="ok">✓</span> credentials and key material checked\n'
            '<span class="ok">✓</span> ELF hardening and BusyBox analysed\n'
            '<span class="dim">→ report.html · summary.json · scan.json</span></div>')
    visual = panel("Firmware assessment", [
        ("git", "Publish to GitHub Enterprise", "SARIF and Checks from a separate job", "GHEC · GHES", ""),
        ("repeat", "Release comparison", "v2.4 vs v2.3 with one pinned assessment", "Diff ready", "warm"),
    ], extra=term, label="Illustration of a FirmGuard firmware scan")
    href = mailto("FirmGuard product briefing")
    body = product_hero(
        "firmguard", "FirmGuard", "Connected devices",
        "Customer-hosted firmware security assurance for CCTV and IoT builders.",
        "FirmGuard runs inside your environment, analyses both firmware source and the extracted root filesystem, and publishes findings to GitHub Enterprise without your code or firmware leaving your network.",
        ("Request a FirmGuard briefing", href), visual,
        proof=["Source and firmware analysis", "Offline scanner core", "GitHub Enterprise Cloud and Server"])

    body += f"""<section class="section" aria-labelledby="why-title">
  <div class="container split center">
    <div class="reveal">
      <p class="eyebrow">Why FirmGuard</p>
      <h2 id="why-title">Camera firmware is a supply chain you have to vouch for</h2>
      <p>CCTV and IoT builders ship firmware assembled from vendor SDKs, BusyBox, open-source daemons and in-house code. Customers, regulators and certification programmes increasingly expect evidence that every release was checked, and that nothing regressed since the last one.</p>
    </div>
    <div class="card reveal d2">
      <h3>What FirmGuard gives your team</h3>
      {checklist([
          "One assessment across firmware source <em>and</em> the shipped root filesystem",
          "Release-to-release comparisons against a pinned assessment",
          "Findings published where engineers already work: GitHub Enterprise",
          "Evidence that feeds certification readiness with <a href=\"certforge.html\">CertForge</a>",
      ])}
    </div>
  </div>
</section>

<section class="section alt" id="capabilities" aria-labelledby="cap-title">
  <div class="container">
    {section_head("Capabilities", '<span id="cap-title">Deep firmware analysis, purpose-built for cameras and IoT</span>')}
    {cards([
        ("code", "Source analysis with Scanner Core", "C/C++ and POSIX shell analysis on real language grammars, with taint tracking from CGI, DHCP hooks, hotplug and network sources into dangerous sinks."),
        ("box", "Safe firmware extraction", "Hardened unpacking of archives, U-Boot images, SquashFS, CramFS, ext2/3/4, JFFS2, UBIFS and UBI, including nested images. Anything not unpacked is named, never silently skipped."),
        ("target", "Attack-surface inventory", "Services and daemons across every recognised init system, plus in-depth ONVIF, RTSP and firmware-update analysis built for IP cameras."),
        ("key", "Credentials and key material", "Detects private keys, certificates, provider secrets, local accounts, credential stores and strings compiled into binaries."),
        ("shield", "Binary hardening", "Whole-rootfs ELF hardening analysis, kernel-module posture and in-depth BusyBox configuration review."),
        ("repeat", "Release-to-release comparison", "Scan two firmware versions against one pinned assessment and see exactly what changed, including kernel release and CVE evidence."),
        ("git", "GitHub Enterprise integration", "Publish SARIF and Checks to GitHub Enterprise Cloud or Server from a separate, credentialed job. Scanning itself stays offline."),
        ("printer", "Reports leaders can read", "Executive HTML risk summary, a complete native PDF, JSON output and offline report history. Exports never need a rescan."),
        ("eye", "Authorised live probing", "An optional, read-only assessment of a live camera you are authorised to test, correlated with the static scan."),
    ], warm_every=3)}
  </div>
</section>

<section class="section" aria-labelledby="flow-title">
  <div class="container">
    {section_head("How it works", '<span id="flow-title">An assessment-first flow that explains its gaps</span>', "No supplemental questionnaire blocks a useful scan. Source-only and firmware-only runs are both valid.")}
    {steps([
        ("Choose assessment", "Start with the general assessment, or pick an exact profile from a signed catalog."),
        ("Provide inputs", "Point FirmGuard at firmware source, a firmware image, an extracted rootfs, or any combination."),
        ("Discover facts", "FirmGuard inventories what is actually present before deciding which checks apply."),
        ("Run checks", "Supported analyzers run locally, under strict resource and extraction budgets."),
        ("Explain gaps", "Anything that could not be analysed is reported as a gap, not passed over in silence."),
    ])}
  </div>
</section>

<section class="section dark" aria-labelledby="editions-title">
  <div class="container">
    {section_head("Editions", '<span id="editions-title">Licensed for how you ship</span>', "Signed licences are verified offline before any analysis runs. Licence identifiers are never written to scan output.")}
    {cards([
        ("code", "FirmGuard Code", "Licensed source-language analysis of your firmware repositories, powered by the full FirmGuard Scanner Core."),
        ("cpu", "FirmGuard Binary", "Licensed firmware and root-filesystem analysis for teams that ship images rather than source."),
        ("terminal", "FirmGuard Scanner Core", "The offline static-analysis engine behind FirmGuard: C/C++, POSIX shell and Python, delivered as a compiled binary with a versioned JSON protocol."),
    ], warm_every=2)}
  </div>
</section>

<section class="section" aria-labelledby="privacy-title">
  <div class="container split center">
    <div class="reveal">
      <p class="eyebrow">Privacy by architecture</p>
      <h2 id="privacy-title">Built to run where your firmware lives</h2>
      {checklist([
          "<strong>Customer-hosted:</strong> FirmGuard runs inside your own environment.",
          "<strong>No network access during analysis:</strong> the scanner core never uploads source anywhere.",
          "<strong>Separate credential boundary:</strong> publishing to GitHub is an explicit, separate step.",
          "<strong>Bounded evidence:</strong> customer evidence is referenced without embedding secret values or logs.",
      ])}
    </div>
    <article class="card product-card accent-bar reveal d2">
      <div class="pc-top"><div class="icon">{icon("badge")}</div><span class="domain">Works with</span></div>
      <h3><a href="certforge.html">CertForge</a></h3>
      <p>Turn FirmGuard findings, device observations and operator declarations into auditable certification-readiness evidence.</p>
      <span class="text-link more" aria-hidden="true">Explore CertForge {icon("arrow")}</span>
    </article>
  </div>
</section>
"""
    body += '<div class="container">' + callout(
        "FirmGuard reports what was actually checked. Its findings are security evidence, not a certification, and any content it cannot analyse is listed as an explicit gap.",
        "scale") + "</div>\n"
    body += cta_block("See FirmGuard on your own firmware.",
                      "Book a technical briefing and we’ll walk through source and firmware analysis, release comparison and GitHub Enterprise publishing.",
                      ("Request a FirmGuard briefing", href), ("All products", "index.html#products"))
    page("firmguard.html", "FirmGuard: firmware security assurance for CCTV and IoT",
         "FirmGuard by SynapTek: customer-hosted firmware security assurance for CCTV and IoT builders, with source and root-filesystem analysis and GitHub Enterprise integration.",
         "firmguard", body)


# ================================================================ CERTFORGE
def build_certforge():
    visual = panel("Assessment results", [
        ("check", "Assessment complete", "Every required check terminal, all evidence present", "Complete", ""),
        ("filecheck", "No violation", "Outcome of one executed mapped check", "Check-level", "cool"),
        ("alert", "Incomplete · unsupported", "Stays visible and is never collapsed into a pass", "Visible gap", "warm"),
        ("users", "Manual evidence missing", "Required declaration not yet supplied", "Action needed", "warm"),
    ], foot=("catalog seq 42 · envelope sha256 …c19e", "✓ signature verified"),
        label="Illustration of CertForge assessment result states")
    href = mailto("CertForge product briefing")
    body = product_hero(
        "certforge", "CertForge", "Connected devices · Certification readiness",
        "Structured CCTV/IoT test, evaluation and certification-readiness.",
        "CertForge turns firmware, authorised device observations, operator declarations and signed assessment catalogs into auditable evidence for IoTSCS-P01 workflows, so you know exactly where a product stands before formal testing.",
        ("Request a CertForge briefing", href), visual,
        proof=["Signed assessment catalogs", "Offline by default", "Built on FirmGuard"])

    body += f"""<section class="section" aria-labelledby="why-title">
  <div class="container split center">
    <div class="reveal">
      <p class="eyebrow">Why CertForge</p>
      <h2 id="why-title">Certification readiness needs more than a scan report</h2>
      <p>Certification programmes define required requirements, mapped evidence and a clear record of what was and was not tested. Spreadsheets and ad-hoc scan output make it hard to show an assessor exactly which checks ran, against which profile, with which evidence.</p>
    </div>
    <div class="card reveal d2">
      <h3>Every CertForge job records</h3>
      {checklist([
          "The exact catalog version, sequence and envelope digest",
          "The profile versions that were applied",
          "Which checks were selected, and which were omitted",
          "The evidence behind every result, alongside the job",
      ])}
    </div>
  </div>
</section>

<section class="section alt" id="capabilities" aria-labelledby="cap-title">
  <div class="container">
    {section_head("Capabilities", '<span id="cap-title">From signed catalog to auditable evidence</span>')}
    {cards([
        ("badge", "Assessment-first model", "Select an applicable profile from an immutable, vendor-signed catalog. Requirements, native FirmGuard checks, prerequisites and evidence expectations are resolved before anything runs."),
        ("filecheck", "Evidence packs that stand up", "Each job stores the catalog identity, profile versions and selected and omitted checks alongside its evidence, so the assessment can be reproduced and reviewed."),
        ("scale", "Honest result states", "Complete, no violation, incomplete, error, unsupported, not applicable and missing manual evidence all stay distinct. None is collapsed into “no findings”."),
        ("layers", "Firmware, device and declarations", "Combine FirmGuard firmware analysis, authorised device observations and operator declarations in one assessment."),
        ("repeat", "Release comparison", "Publish paired FirmGuard scans with their linked comparison, so reviewers see what changed between firmware releases."),
        ("cloudoff", "Local Edition, offline by default", "No telemetry, vendor callbacks, hidden updates or licence heartbeat. Online features run only when an operator explicitly configures them."),
    ], warm_every=3)}
  </div>
</section>

<section class="section dark" aria-labelledby="states-title">
  <div class="container">
    {section_head("Result semantics", '<span id="states-title">Results that mean exactly what they say</span>', "Optional information can enrich a report, but it never satisfies a required check, and it never changes a profile’s required set.")}
    {cards([
        ("check", "Assessment complete", "Every required selected check reached a terminal result, and all required mapped evidence was present."),
        ("filecheck", "No violation", "The outcome of one successfully executed mapped check. It is not a product-wide compliance or certification claim."),
        ("alert", "Incomplete, error, unsupported, N/A", "These states, and missing manual evidence, remain visible in every report. They cannot be collapsed into a clean result."),
    ], warm_every=3)}
  </div>
</section>

<section class="section" aria-labelledby="flow-title">
  <div class="container">
    {section_head("How it works", '<span id="flow-title">A repeatable path to certification readiness</span>')}
    {steps([
        ("Select profile", "Choose the applicable assessment profile from a signed catalog."),
        ("Gather inputs", "Bring firmware, authorised device observations and operator declarations together."),
        ("Run mapped checks", "Native FirmGuard checks run against the requirements the profile selects."),
        ("Review gaps", "See exactly what is complete, what failed and what still needs evidence."),
        ("Export evidence", "Hand assessors an auditable pack with full catalog and check provenance."),
    ])}
  </div>
</section>

<section class="section alt" aria-labelledby="privacy-title">
  <div class="container split center">
    <div class="reveal">
      <p class="eyebrow">Privacy and deployment</p>
      <h2 id="privacy-title">Your firmware never becomes our data</h2>
      {checklist([
          "Firmware, source, snippets, credentials, private keys and host paths are not sent to CertForge by the catalog integration.",
          "Catalog and licence signing keys never enter customer runtimes.",
          "Release images run as non-root and are verified as binary-only artefacts.",
          "Online catalog, advisory, SCM, probe or export features need an explicitly configured endpoint, credential, trust root and retention policy.",
      ])}
    </div>
    <article class="card product-card accent-bar reveal d2">
      <div class="pc-top"><div class="icon">{icon("chip")}</div><span class="domain">Built on</span></div>
      <h3><a href="firmguard.html">FirmGuard</a></h3>
      <p>CertForge uses FirmGuard’s native firmware checks and respects its product editions: a binary-only entitlement is never upgraded into code analysis.</p>
      <span class="text-link more" aria-hidden="true">Explore FirmGuard {icon("arrow")}</span>
    </article>
  </div>
</section>
"""
    body += '<div class="container" style="padding-top:72px">' + callout(
        "CertForge prepares evidence for certification programmes. It does not issue a certification, and it never turns an incomplete assessment into a clean result.",
        "scale") + "</div>\n"
    body += cta_block("Know where your product stands before formal testing.",
                      "We’ll walk you through a CertForge assessment on a representative CCTV or IoT product.",
                      ("Request a CertForge briefing", href), ("All products", "index.html#products"))
    page("certforge.html", "CertForge: CCTV/IoT certification readiness",
         "CertForge by SynapTek: firmware assessment, evidence and release-readiness for CCTV and IoT certification programmes, built on signed assessment catalogs.",
         "certforge", body)


# ================================================================ WIREFAULT
def build_wirefault():
    visual = panel("Robustness campaign", [
        ("wave", "SSHv2 server suite", "Model-aware anomaly in key exchange", "Clause 2.9.1", ""),
        ("heart", "DUT health monitor", "ICMP · TCP probe · SNMP · serial console", "Healthy", "cool"),
        ("filecheck", "Evidence capture", "PCAP · minimised test case · triage", "Traceable", "warm"),
    ], foot=("suite: sshv2-server · role: server", "✓ every case maps to an ITSAR clause"),
        label="Illustration of a Wirefault robustness campaign")
    href = mailto("Wirefault early access")
    body = product_hero(
        "wirefault", "Wirefault", "Networks &amp; telecom",
        "Protocol fuzzing and robustness testing mapped to NCCS ITSAR clauses.",
        "Wirefault validates that network equipment behaves safely when it receives malformed, unexpected or hostile protocol input, and produces evidence where every test case traces back to an ITSAR clause.",
        ("Talk to us about early access", href), visual,
        proof=["Open protocol-model DSL", "ITSAR clause mapping", "Self-hosted"])

    rows = [
        ("Core networking", "ARP, BGP4, DHCPv4/v6, DNS, ICMPv4/v6, IPv4/IPv6, IGMP v1/v2/v3, OSPFv2/v3, IS-IS, PIM, MPLS/LDP, TCP, UDP, VRRP v1/v2/v3"),
        ("Time synchronisation", "IEEE 1588 PTP (client and server), NTP (client and server)"),
        ("Security and remote management", "SSHv2, SNMPv3, NETCONF, SFTP, TLS 1.0–1.3, DTLS"),
        ("Wi-Fi", "DHCP, ICMP, ARP, NAT, TCP/UDP, LWAPP, CAPWAP, WPA2, WPA3/SAE, HTTPS"),
    ]
    trs = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)

    body += f"""<section class="section" aria-labelledby="why-title">
  <div class="container split center">
    <div class="reveal">
      <p class="eyebrow">Why Wirefault</p>
      <h2 id="why-title">Robustness testing that survives accreditation</h2>
      <p>NCCS ITSAR Section 9, Clause 2.9.1 requires that externally reachable services are “reasonably robust when receiving unexpected input”. Meeting it means fuzz testing across a wide set of telecom protocols, with evidence that stands up to scrutiny.</p>
      <p>Accreditation covers a laboratory’s method and evidence rather than a specific tool, so what matters most is <strong>report defensibility</strong>: coverage, methodology and traceable results.</p>
    </div>
    <div class="card reveal d2">
      <h3>What makes Wirefault different</h3>
      {checklist([
          "<strong>Open, documented protocol-model DSL:</strong> write your own suites, including custom and proprietary protocols.",
          "<strong>First-class ITSAR clause mapping</strong> rather than a reporting afterthought.",
          "<strong>Coverage-guided grey-box fuzzing</strong> against device firmware is on the roadmap.",
          "<strong>Self-hosted,</strong> inside your lab.",
      ])}
    </div>
  </div>
</section>

<section class="section alt" id="capabilities" aria-labelledby="cap-title">
  <div class="container">
    {section_head("Platform", '<span id="cap-title">Four pillars beyond a mutation engine</span>', "Mutating bytes is the easy part. The hard part is a deliberately malformable stack for every protocol, and that is where Wirefault focuses.")}
    {cards([
        ("layers", "Protocol models", "Structured, malformable grammars for each protocol and role, client or server, expressed in a documented DSL rather than compiled into the binary."),
        ("bolt", "Intelligent test generation", "Anomaly libraries combined with model-aware mutation, so inputs reach parsing and state-machine logic instead of being rejected at the first length check."),
        ("heart", "Execution and instrumentation", "Stateful sessions, raw L2/L3 injection, DUT health monitoring (ICMP, TCP probe, SNMP, serial), automated power-cycle recovery and full PCAP capture."),
        ("filecheck", "Analysis and reporting", "Crash triage, deduplication, test-case minimisation, a configurable scoring matrix, and reports where every test case traces to an ITSAR clause."),
    ], "grid-4", warm_every=2)}
  </div>
</section>

<section class="section" aria-labelledby="cov-title">
  <div class="container">
    {section_head("Target protocol coverage", '<span id="cov-title">About 55 suites, scoped to the NCCS ITSAR mandated list</span>', "Client and server roles are counted separately.")}
    <div class="table-wrap reveal" tabindex="0" role="region" aria-label="Wirefault target protocol coverage">
      <table>
        <thead><tr><th scope="col">Group</th><th scope="col">Protocols</th></tr></thead>
        <tbody>{trs}</tbody>
      </table>
    </div>
  </div>
</section>

<section class="section dark" aria-labelledby="road-title">
  <div class="container">
    {section_head("Roadmap", '<span id="road-title">A milestone plan built around what labs need</span>', "Wirefault is in active development. Suites arrive in milestones, and M2 is the point where a lab can discharge its ITSAR obligations end to end.")}
    {steps([
        ("M1: MVP", "Platform core plus 15 suites: ARP, ICMP, IP, TCP/UDP, DHCP, DNS, NTP, SSHv2 and TLS 1.2/1.3.", "Milestone 1"),
        ("M2: ITSAR-sufficient", "Adds routing, PTP, SNMPv3, NETCONF and SFTP for end-to-end ITSAR coverage.", "Milestone 2"),
        ("M3: Full parity", "Complete Wi-Fi including WPA3/SAE and CAPWAP, plus hardening and scale.", "Milestone 3"),
    ], cols=3)}
  </div>
</section>

<section class="section" aria-labelledby="beyond-title">
  <div class="container">
    {section_head("Beyond compliance labs", '<span id="beyond-title">ITSAR is the entry point, not the ceiling</span>', "The same engine applies wherever robustness testing is mandated or explicitly recommended.")}
    {cards([
        ("flask", "Telecom test labs", "NCCS ITSAR robustness requirements for equipment evaluated by TSTLs and Conformity Assessment Bodies."),
        ("antenna", "Telecom vendors", "3GPP TS 33.117 explicitly calls for robustness and fuzz testing, as do GSMA NESAS programmes."),
        ("factory", "Industrial and OT", "IEC 62443 and ISASecure CRT, the scheme with a formal recognised-tool process."),
        ("med", "Medical devices", "FDA premarket cybersecurity guidance names fuzz testing among expected methods."),
        ("car", "Automotive", "UN R155 and ISO/SAE 21434 recognise fuzzing as valid evidence."),
        ("sync", "Vendor QA and CI", "Robustness regression testing in engineering pipelines, using the same protocol stack."),
    ], warm_every=3)}
  </div>
</section>
"""
    body += cta_block("Help shape Wirefault as an early-access partner.",
                      "Telecom labs, CABs and equipment vendors: tell us which protocols and clauses matter most to you.",
                      ("Talk to us about early access", href), ("All products", "index.html#products"))
    page("wirefault.html", "Wirefault: protocol fuzzing for NCCS ITSAR",
         "Wirefault by SynapTek: protocol fuzzing and robustness testing for telecom security assurance, mapped to NCCS ITSAR clauses with an open protocol-model DSL.",
         "wirefault", body)


# ================================================================ V6VERITY
def build_v6verity():
    visual = panel("IPv6 packet plane", [
        ("net", "Router Advertisement", "RFC 4861 · prefix information, flags", "Observed", ""),
        ("search", "Neighbor Solicitation (DAD)", "RFC 4862 · duplicate address detection", "Observed", ""),
        ("alert", "ICMPv6 Parameter Problem", "RFC 4443 · unknown extension header", "Review", "warm"),
    ], foot=("real IPv6 frames on a real link", "✓ captured and decoded"),
        label="Illustration of V6Verity packet-level IPv6 test results")
    href = mailto("V6Verity product briefing")
    body = product_hero(
        "v6verity", "V6Verity", "Networks &amp; telecom",
        "IPv6 conformance, interoperability and IPv6 Ready Logo pre-certification readiness.",
        "A standards-traceable platform for IPv6 conformance, interoperability, regression and diagnostics, so you walk into formal IPv6 Ready Logo testing already knowing where your product stands.",
        ("Request a V6Verity briefing", href), visual,
        proof=["RFC-traceable tests", "Real packet plane", "Readiness reporting"])

    rows = [
        ("IPv6 base header", "RFC 8200, RFC 4291", "Header validity, addressing and scope, hop-limit behaviour, next-header processing"),
        ("Extension headers", "RFC 8200, RFC 7045, RFC 6564", "Ordering, option action bits, unknown headers, forwarding versus endpoint behaviour"),
        ("Fragmentation", "RFC 8200, RFC 5722, RFC 6946, RFC 7112", "Source-only fragmentation, overlap rejection, atomic fragments, complete first-fragment header chain"),
        ("ICMPv6", "RFC 4443", "Echo, errors, checksums, suppression rules, Parameter Problem, Packet Too Big"),
        ("Path MTU Discovery", "RFC 8201", "PTB processing, minimum IPv6 MTU behaviour, cache updates"),
        ("Neighbor Discovery", "RFC 4861, RFC 6980", "RS/RA/NS/NA, Redirect, NUD, cache state, no fragmented ND"),
        ("SLAAC", "RFC 4862, RFC 7217, RFC 8106", "DAD, address lifetimes, stable opaque IIDs, RDNSS/DNSSL"),
    ]
    trs = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)

    body += f"""<section class="section" aria-labelledby="why-title">
  <div class="container split center">
    <div class="reveal">
      <p class="eyebrow">Why V6Verity</p>
      <h2 id="why-title">Find IPv6 gaps before the lab does</h2>
      <p>IPv6 Ready Logo testing is detailed, versioned and unforgiving. Header processing, extension headers, fragmentation, ICMPv6, Neighbor Discovery and SLAAC are each tested against specific test-specification versions, and failing late means another lab cycle.</p>
    </div>
    <div class="card reveal d2">
      <h3>One platform for every stage</h3>
      {checklist(["Conformance", "Interoperability", "Regression", "Diagnostics", "Pre-certification readiness"])}
    </div>
  </div>
</section>

<section class="section alt" id="capabilities" aria-labelledby="cap-title">
  <div class="container">
    {section_head("Capabilities", '<span id="cap-title">Standards-traceable IPv6 testing, end to end</span>')}
    {cards([
        ("filecheck", "Standards-traceable tests", "Each test maps to the RFCs and IPv6 Ready test-specification versions it exercises, with every claim labelled by evidence confidence."),
        ("net", "Real packet plane", "Real IPv6 frames on a real link, captured and decoded, in versioned runner containers built on Scapy, libpcap and tshark."),
        ("split", "Conformance and interoperability", "Separate suites that mirror how the programme evaluates, so results line up with formal testing."),
        ("repeat", "Regression tracking", "Rerun suites on every build and catch IPv6 behaviour changes before they reach customers."),
        ("search", "Diagnostics", "Packet-level evidence that shows why a test failed, not just that it failed."),
        ("server", "Platform for labs and vendors", "An API-first, multi-tenant control plane designed for test labs and vendor engineering teams."),
    ], warm_every=3)}
  </div>
</section>

<section class="section" aria-labelledby="cov-title">
  <div class="container">
    {section_head("Core coverage", '<span id="cov-title">Mapped to the IPv6 Core protocols</span>')}
    <div class="table-wrap reveal" tabindex="0" role="region" aria-label="V6Verity IPv6 core coverage">
      <table>
        <thead><tr><th scope="col">Domain</th><th scope="col">Primary references</th><th scope="col">Observable behaviour</th></tr></thead>
        <tbody>{trs}</tbody>
      </table>
    </div>
  </div>
</section>

<section class="section dark" aria-labelledby="prog-title">
  <div class="container">
    {section_head("Programme alignment", '<span id="prog-title">Aligned with the IPv6 Ready Logo programme</span>', "Active programme categories, plus complementary suites that matter in real deployments.")}
    {cards([
        ("globe", "IPv6 Core Protocols", "Host and router conformance and interoperability."),
        ("server", "CE Router", "Customer-edge routers and gateways."),
        ("data", "DHCPv6", "Client-focused programme material, with broader engineering coverage."),
        ("lock", "IPsec / IKEv2", "End nodes and security gateways, with IKEv2 as the baseline."),
        ("layers", "SRv6", "Separate conformance and interoperability suites for SRv6 Silver and Gold tracks."),
        ("chart", "Beyond the programme", "DNS64/NAT64, OSPFv3, BGP and IS-IS for IPv6, MLDv2 and performance benchmarking."),
    ], warm_every=3)}
  </div>
</section>
"""
    body += '<div class="container" style="padding-top:72px">' + callout(
        "V6Verity does not independently confer an IPv6 Ready Logo. Official certification remains subject to approved laboratory testing and IPv6 Ready Logo Committee review.",
        "scale") + "</div>\n"
    body += cta_block("Go into IPv6 Ready testing with confidence.",
                      "We’ll show you conformance, interoperability and readiness reporting on a device class you care about.",
                      ("Request a V6Verity briefing", href), ("All products", "index.html#products"))
    page("v6verity.html", "V6Verity: IPv6 conformance and IPv6 Ready readiness",
         "V6Verity by SynapTek: IPv6 conformance, interoperability, regression and IPv6 Ready Logo pre-certification readiness testing.",
         "v6verity", body)


# ================================================================ 404
def build_404():
    body = f"""<section class="hero" aria-labelledby="nf-title">
  <div class="container notfound">
    <div>
      <p class="code accent" aria-hidden="true">404</p>
      <h1 id="nf-title" style="font-size:clamp(1.8rem,3vw,2.4rem)">We couldn’t find that page</h1>
      <p class="lead" style="margin-inline:auto">The link may be out of date. Try the home page or one of our products.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="index.html">Back to home {icon("arrow")}</a>
        <a class="btn btn-ghost" href="covelens.html">Explore CoveLens</a>
      </div>
    </div>
  </div>
</section>
"""
    page("404.html", "Page not found", "The page you were looking for could not be found.", "404", body)


def build_assets():
    fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">'
           '<rect width="40" height="40" rx="11" fill="#0b1f3a"/>'
           '<path d="M11 27.5 20 12l9 15.5M11 27.5h18M20 12v9.5" fill="none" stroke="#00a89d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
           '<circle cx="20" cy="12" r="3.8" fill="#f28c28"/><circle cx="11" cy="27.5" r="3.6" fill="#3fd1c6"/>'
           '<circle cx="29" cy="27.5" r="3.6" fill="#3fd1c6"/><circle cx="20" cy="21.5" r="2.6" fill="#fff"/></svg>\n')
    os.makedirs(os.path.join(OUT, "assets", "img"), exist_ok=True)
    with open(os.path.join(OUT, "assets", "img", "favicon.svg"), "w") as fh:
        fh.write(fav)
    urls = "".join(f"  <url><loc>{SITE_URL if p == 'index.html' else SITE_URL + p}</loc></url>\n" for p in SITEMAP_PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_assets()
    build_home()
    build_covelens()
    build_firmguard()
    build_certforge()
    build_wirefault()
    build_v6verity()
    build_404()
    print("built", sorted(f for f in os.listdir(OUT) if f.endswith(".html")))
