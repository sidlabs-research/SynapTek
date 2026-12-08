# SynapTek

Marketing website for SynapTek: assurance and compliance engineering for connected devices, networks and digital public services.

It showcases CoveLens (flagship), FirmGuard, CertForge, Wirefault and V6Verity, and is deployed to GitHub Pages.

## Structure

```
site/                 Static site published to GitHub Pages (no build step)
  *.html              Home, one page per product, and 404
  assets/css/         Styles (edit directly)
  assets/js/          Navigation, scroll reveal (edit directly)
  assets/img/         Favicon
scripts/build_site.py Generates the HTML pages from shared header, footer and components
.github/workflows/pages.yml  Deploys site/ on every push to main that touches it
```

## Editing content

Page copy, navigation and the footer are defined in `scripts/build_site.py`. After editing it, regenerate the HTML:

```bash
python3 scripts/build_site.py
```

Commit the regenerated files in `site/`. Don't hand-edit the generated HTML, because the next regeneration overwrites it.

## Preview locally

```bash
python3 -m http.server 8000 --directory site
# open http://localhost:8000
```

## Deployment

The site is live at **https://sidlabs-research.github.io/SynapTek/**. GitHub Pages deploys from GitHub Actions, and each merge to `main` that changes `site/` publishes automatically. You can also run the workflow manually from the Actions tab.

Canonical URLs, Open Graph tags, `sitemap.xml`, `robots.txt` and the absolute links in `404.html` all come from `SITE_URL` in `scripts/build_site.py`. If the site moves to a custom domain:

1. Update `SITE_URL` and regenerate the HTML.
2. Set the custom domain under **Settings → Pages**.
3. Point DNS at GitHub Pages.

The social preview image (`site/assets/img/og-image.png`) is a static 1200×630 PNG.

## Content guidelines

- Claims must match what each product actually does. Use the "does / does not claim" lists and the disclaimers on each product page as the source of truth.
- The site follows WCAG 2.2 AA: keep colour contrast, focus styles, landmarks and the skip link intact when changing the design.