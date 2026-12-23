# PEB Steel Industrial Contractor website

A dependency-free, statically generated lead-generation website for PEB Steel Industrial Contractor. Every public page is emitted as server-readable HTML, with page-specific metadata, canonical URLs, breadcrumbs, JSON-LD, and sitemap entries.

## Build locally

```sh
python3 build.py
BASE_PATH='' SITE_URL='http://localhost:8000' python3 build.py
python3 -m http.server 8000 --directory dist
```

Open `http://localhost:8000/`. For deployment, set `SITE_URL` to the actual assigned host and `BASE_PATH` to its path prefix; do not use a domain that has not been assigned to the business.

The generated site is in `dist/`. `keyword-map.json` is an internal content-planning artifact and is excluded from the sitemap and robots access. `robots.txt` allows all user agents and points to the generated sitemap. It does not configure individual AI or training crawlers; crawler-specific rules should only be added after checking the relevant current official documentation.

## Publish

The workflow in `.github/workflows/pages.yml` builds and deploys to GitHub Pages on pushes to `main`. The default project URL is:

`https://pebsteelmanufacturer.github.io/peb-steel-manufacturer/`

The GitHub Pages site must be enabled for GitHub Actions in repository settings. The workflow attempts to configure Pages; deployment status is shown in the Actions tab. No custom domain or `CNAME` file is configured.

## Lead handling and factual content

- Quote forms validate the required fields and prepare a WhatsApp message. A lead is not submitted or stored until the visitor reviews the message and sends it in WhatsApp; no backend is configured.
- The calculator reports floor area and selected requirements only. No rates, steel quantities, structural calculations, or cost estimates are invented.
- The Puducherry address is the actual office. Other named cities and industrial areas are service-area pages, not branches or claimed estate affiliations.
- No project portfolio, testimonials, ratings, certifications, or social-media profiles were supplied. Pages do not fabricate these claims.
- GSC and Bing verification meta tags can be supplied at build time with `GOOGLE_SITE_VERIFICATION` and `BING_SITE_VERIFICATION`; verification and indexing are not claimed.
