# Nereus LLC site migration (Base44 → static GitHub site)

Source: https://nereusllc.com (Base44 app). Captured 2026-12-09 from the live site's rendered page,
its stylesheet, app bundle, web manifest, robots.txt and sitemap.xml. Live site and DNS untouched.

## Inventory

- **Pages:** one page, `/` (sections About, Products, Contact reached by `#about`, `#products`,
  `#contact`). The app's router has only `/` and a catch-all "Page Not Found" screen, and the live
  sitemap lists only `/`. Any other path (for example `/about`) shows that 404 screen on the live site.
- **Images:** 6 photos on the page plus the logo in 4 sizes (favicon 180, social card 1200×630,
  app icons 192 and 512) and the original logo file. All are listed in `site/assets-manifest.json`.
- **Documents:** none. The site links no PDFs or other files; contact is by `mailto:` links only
  (info@nereusllc.com, a.tsudikman@nereusllc.com).
- **Forms:** none on the live site.

## How it is built

- `source-snapshot/` holds what was captured from the live site.
- `scripts/build_nereus.py` turns the rendered page into `site/index.html`: same markup, classes and
  words; Base44 runtime, analytics and visitor tracking removed; images pointed at `site/images/`.
- `site/assets/site.css` is the live site's own compiled stylesheet, byte for byte.
- `site/assets/site.js` re-creates what React did: the entrance animations (same durations and
  delays as the original), the mobile menu, the footer year and the 404 screen text.
- `site/404.html` copies the live "Page Not Found" screen.
- Rebuild: `python3 -I scripts/build_nereus.py source-snapshot site && cp static/assets/site.js site/assets/`
- Check: `python3 -I scripts/parity_nereus.py source-snapshot/root.raw.html site/index.html`

## Page-by-page parity

| Path | Page | Text | Links | Images (src + alt) | Headings | Title + meta | Layout |
|---|---|---|---|---|---|---|---|
| `/` | Nereus LLC | pass (330 words) | pass (16) | pass (6) | pass (8) | pass | pass (1440px: 0.002% pixels differ; 390px: 0.005%; 390px menu open: 0.036%) |
| any other path | Page Not Found | pass (copied from live render) | – | – | pass | pass | same markup and classes as live (not screenshotted) |

Layout was checked on 2026-12-10 by the **Visual check against live site** workflow: it screenshots
https://nereusllc.com and this copy in the same browser after scrolling, and compares every pixel.
Page heights match exactly (4345px desktop, 5569px phone). Pictures and numbers are on the
`parity-screenshots` branch. The tiny remaining differences are font anti-aliasing.

**Pages passing every check: 1/1.**

## Images

The Base44 media host can't be reached from the build sandbox, so the **Fetch original images**
workflow (Actions tab) downloads each file in `site/assets-manifest.json` into `site/images/`, checks
it is a real image, and commits it. Run on 2026-12-09: all 11 files copied (real PNGs, original sizes).

## Not copied

- Base44 page-view logging, visitor-tracking cookies and the sign-in token helper.
