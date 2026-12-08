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

Also regenerate after editing `site/assets/css/styles.css` or `site/assets/js/main.js`. Pages link to them with a content-hash query string (`styles.css?v=…`) so visitors never mix new HTML with a stylesheet or script still cached by their browser or by Cloudflare. Without regeneration, the old hash stays and caches keep serving the previous file.

## Preview locally

```bash
python3 -m http.server 8000 --directory site
# open http://localhost:8000
```

## Deployment

The site is live at **https://synap-tek.com/** (`www.synap-tek.com` redirects to it). GitHub Pages deploys from GitHub Actions, and each merge to `main` that changes `site/` publishes automatically. You can also run the workflow manually from the Actions tab. The custom domain is set under **Settings → Pages**. Because the site deploys from Actions, there is no `CNAME` file.

Canonical URLs, Open Graph tags, `sitemap.xml`, `robots.txt` and the absolute links in `404.html` all come from `SITE_URL` in `scripts/build_site.py`. If the domain changes, update `SITE_URL`, regenerate the HTML, and update the custom domain in Pages settings.

DNS for synap-tek.com is hosted on Cloudflare. All records are **DNS only** (grey cloud), so GitHub can issue and renew the HTTPS certificate:

| Type | Name | Content |
|------|------|---------|
| A | `@` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153` |
| CNAME | `www` | `sidlabs-research.github.io` |

The MX and SPF records for email are separate and must be kept.

The social preview image (`site/assets/img/og-image.png`) is a static 1200×630 PNG.

## Content guidelines

- Claims must match what each product actually does. Use the "does / does not claim" lists and the disclaimers on each product page as the source of truth.
- The site follows WCAG 2.2 AA: keep colour contrast, focus styles, landmarks and the skip link intact when changing the design.