# re-proc.com

Website for re:proc (process reengineering), a consulting firm delivering OpenText and Quadient CCM / ECM professional services.

Plain static site (HTML, CSS, a little JavaScript), no build step.

## Structure

- `index.html`: the whole one-page site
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
