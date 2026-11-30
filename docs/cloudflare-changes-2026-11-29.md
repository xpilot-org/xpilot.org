# Cloudflare changes for xpilot.org (29 Nov 2026, America/Los_Angeles)

Account: Beorn (`3fea5563acad414fa36c40d5c440368f`)
Zone: `xpilot.org` (`206941858d1da881b71a712e33b24d8d`)
Connector identity: `bjorn@stabell.org`

These two changes are live and are the only mutations made. Import them into Pulumi rather than re-applying. MX and `meta.xpilot.org` were not touched.

## 1. Page Rule: apex → www (created)

Before: no Page Rules (`GET /zones/{zone_id}/pagerules` returned `[]`).

After (created 2026-11-29 10:45 PM PT / 2026-11-30 06:45:17 UTC):

- id: `9fa126369ea7766126a71d87993cb729`
- status: `active`
- priority: `1`
- target: url matches `xpilot.org/*`
- action: `forwarding_url` 301 → `https://www.xpilot.org/$1`

This is an edge redirect, so requests never reach the dead apex origin. Redirect Rules could not be used: the connector lacks Rulesets scopes.

Revert: `DELETE /zones/206941858d1da881b71a712e33b24d8d/pagerules/9fa126369ea7766126a71d87993cb729`

## 2. SPF TXT: removed stale ServerPoint IP (updated in place)

Record id: `1a134b4cc6f5b5b550e2dec4c595301e` (name `xpilot.org`, type TXT, TTL 1 / Auto)

- Before content: `v=spf1 a include:aspmx.googlemail.com ip4:64.235.48.198/32 -all`
- After content: `v=spf1 a include:aspmx.googlemail.com -all`
- Before comment: `null`
- After comment: `Removed stale ServerPoint ip4:64.235.48.198/32 on 2026-11-29`
- created_on unchanged: `2022-11-24T21:11:09.959582Z`
- modified_on after: `2026-11-30T06:45:17.524528Z`

MX records were not changed. Revert by PATCHing `content` (and comment) back to the before values.

## Unchanged records / settings (for import)

- Apex A `xpilot.org` → `216.34.181.97`, proxied, id `e6a46ff6f5bf80ebfa8e6410efe66a86`. This origin times out and is why apex hung before the Page Rule.
- www CNAME `www.xpilot.org` → `vhost.sourceforge.net`, proxied, id `309d068f0ddd116d624568ae17f6025b`. Still the live site origin. Do not switch to Pages yet.
- meta CNAME `meta.xpilot.org` → `do.stabell.org`, DNS-only (`proxied: false`), id `dc9ebdc71e8f97bd81d8f0ef0db59bfa`. Do not proxy or change.
- Google site-verification TXT unchanged, id `e6b0780345c4aa523abad00731de8899`.
- All five MX records unchanged.
- SSL/TLS mode: `flexible` (modified 2026-03-07). Always Use HTTPS: `off`. ssl_automatic_mode: `custom`. Universal certificate covers `xpilot.org` and `*.xpilot.org`.
