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

In **Settings → Pages**, set the source to **GitHub Actions**. Each merge to `main` that changes `site/` then publishes automatically. You can also run the workflow manually from the Actions tab.

## Content guidelines

- Claims must match what each product actually does. Use the "does / does not claim" lists and the disclaimers on each product page as the source of truth.
- The site follows WCAG 2.2 AA: keep colour contrast, focus styles, landmarks and the skip link intact when changing the design.