# www.xpilot.org

> Part of [XPilot Web](https://github.com/xpilot-org/xpilot-web), bringing XPilot to the web era. See that repo for the architecture, protocols, and roadmap.

Static sources for [www.xpilot.org](https://www.xpilot.org), the classic XPilot website.

The site is served by Cloudflare Pages project `xpilot-org`, published from `htdocs/`. Apex `xpilot.org` 301s to `www.xpilot.org` via a Page Rule. DNS and the custom domain are managed with Pulumi in a separate (private) infrastructure repo. Do not orange-cloud `meta`, `meta2`, `play`, `wisp`, or game-server names.

## What’s in this repo

- `htdocs/` — the published tree (Editorial redesign plus every legacy static file).
- `site/` — the generator that rebuilds the new pages from the Editorial design (TypeScript + Python). Run it only when changing the design or copy, then commit the updated `htdocs/` files.
- Legacy recordings, images, the classic `FAQ.html`, `/NM/`, and `/project/` stay at their original paths.

## Rebuild the site

```bash
cd site
npx -p typescript tsc -p tsconfig.json   # also run automatically by the next step
python3 build_prod.py
```

That writes the production HTML into `htdocs/` without deleting legacy assets (`.xpr.gz` recordings, original images, `FAQ.html`, and so on). Preview locally:

```bash
python3 site/preview.py 8765
# open http://127.0.0.1:8765/
```

## Deploy

The Pages GitHub app is not installed on `xpilot-org`, so production is a direct upload:

```bash
# CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID must be set in the environment
npx wrangler pages deploy htdocs --project-name xpilot-org --branch main \
  --commit-hash "$(git rev-parse HEAD)"
```

Account id: `3fea5563acad414fa36c40d5c440368f`.

## URLs

Pages: `/`, `/gameplay/`, `/development/`, `/community/`, `/about/`, `/modern/`, `/play/`.

`/play/` is a short server-list page that links through to [play.xpilot.org](https://play.xpilot.org), where Join opens XPilot JS (the native browser client) at `/join?host=&port=` (or the Linux/WASM fallback). xpilot.io is linked out to https://xpilot.io/. If the list is unavailable, the page still links to play.xpilot.org.

Legacy HTML paths either still serve their original file (`/FAQ.html`, `/NM/`, `/project/`) or redirect to the matching new section (for example `/gaming/` → `/gameplay/`, `/gaming/#classic` keeps the hash so play.xpilot.org’s family links work, `/community/tournament_advice.html` → `/community/#xp-advice`). Static files (`/community/matches/*.xpr.gz`, `/about/authors.png`, identity templates, `/shared/…`) stay at their exact original paths.

## Notes

- `htdocs/project/index.php` is leftover SourceForge placeholder PHP and will not run on Pages; `htdocs/project/index.html` is the static page for that path.
- `sync.sh` rsyncs `htdocs` to SourceForge; it is kept for history and should not be used for the Pages site.
