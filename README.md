# www.xpilot.org

Static sources for the classic XPilot website, converted from the Mercurial tree at `~/code/Archive/xpilot/www.xpilot.org` on Unimac (htdocs + historical `sync.sh`; Mercurial history was not imported because `hg` was not available on that machine).

This is a Cloudflare Pages-ready static site. The publish directory is `htdocs/`.

## What is not done yet

- Public repository: https://github.com/xpilot-org/xpilot-web
- `www.xpilot.org` DNS still points at SourceForge (`vhost.sourceforge.net`, proxied through Cloudflare). Do not switch it until cutover.
- A preview deploy to `*.pages.dev` was not possible with the current Cloudflare connector: it can manage the `xpilot.org` zone, but lacks Pages scopes (`page.read` / `page.write`). Reconnect the Cloudflare connector and grant Pages Write, then create a direct-upload (or later GitHub-connected) project named `xpilot-www` and deploy `htdocs/` to a `*.pages.dev` preview only.

## Cutover (later)

1. Grant the Cloudflare connector Pages Write, or deploy with Wrangler after a GitHub repo exists.
2. Deploy a preview, review it, then promote a production Pages deployment. Do not attach custom domains until ready.
3. Point `www` at the Pages project (Cloudflare will typically CNAME `www` to `xpilot-www.pages.dev`, proxied). Leave `meta.xpilot.org` as a DNS-only CNAME to `do.stabell.org`.
4. Keep the existing apex Page Rule (`xpilot.org/*` → `https://www.xpilot.org/$1`) unless apex is also attached to Pages.
5. Leave MX and the other email records alone.

## Notes

- `htdocs/project/index.php` is leftover SourceForge placeholder PHP and will not run on Pages. `htdocs/project/index.html` is the static page for that path.
- `sync.sh` rsyncs `htdocs` to SourceForge; it is kept for history and should not be used for the Pages site.
- A short November 2026 status note was added at the top of `htdocs/index.html`. Historical 2009–2010 news was not rewritten.
