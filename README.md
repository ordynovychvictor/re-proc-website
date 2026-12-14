# re-proc.com

Website for re:proc (process reengineering), a consulting firm delivering OpenText and Quadient CCM / ECM professional services.

Plain static site (HTML, CSS, a little JavaScript), no build step. Header and footer are repeated in each page: change all three when editing them.

Team members are placeholders ("Name Surname" with a silhouette). To add a photo, replace the `<svg>` inside `.leader-photo` or `.avatar` with `<img src="assets/team/name.jpg" alt="Full name">`.

## Structure

- `index.html`: home page (services, platforms, approach, engagement models, team teaser, short contact section)
- `contact.html`: contact page (office address, phone, email, contact form, Google Maps)
- `team.html`: team page (CEO & Chief Architect, project managers, consultants)
- `services.html`: detailed services page
- `news.html`: News & Blog index with News / Blog filter
- `news-*.html`, `blog-*.html`: individual articles. To add one, copy an article page, change its text, and add a card for it to `news.html`
- `assets/styles.css`: styles
- `assets/main.js`: mobile menu and contact form (opens a pre-filled email to info@re-proc.com)
- `assets/favicon.svg`: icon mark
- `assets/logo-light.svg`, `assets/logo-dark.svg`: full logos (also used as the social preview image)
- `CNAME`: custom domain for GitHub Pages
- `.github/workflows/pages.yml`: deploys to GitHub Pages on every push to `main`

## Local preview

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Custom domain

1. In the repository's Settings → Pages, set Source to "GitHub Actions".
2. At your DNS provider, point `re-proc.com` at GitHub Pages: A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`, and a `www` CNAME to `<github-user>.github.io`.
3. Once DNS resolves, tick "Enforce HTTPS" in Settings → Pages.

## Brand merchandise

T-shirt, hoodie, cap, mug, notebook and pen designs with print-ready artwork are in [`brand/merch/`](brand/merch/README.md).
