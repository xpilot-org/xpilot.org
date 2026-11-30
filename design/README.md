# xpilot.org design explorations (Nov 2026)

Static HTML/CSS mockups of five creative directions for www.xpilot.org + play.xpilot.org + the in-game view.
Nothing here is deployed; these are reference mockups only.

- `1-phosphor/` refined green-phosphor vector terminal
- `2-workstation/` X11 / Motif-style workstation desktop
- `3-vector-arcade/` neon arcade vector cabinet
- `4-hangar/` modern dark game-launcher shell
- `5-flight-manual/` blueprint / pilot's handbook on paper

Each folder has `home.html`, `servers.html`, `game.html`, `style.css` and rendered `png/` (1440x900).
`build_*.py` regenerate the HTML (shared data in `common/common.py`: servers.json snapshot of 30 Nov 2026).
`render.sh <dir>` renders PNGs with headless Chrome via `shot.mjs`. `current/` has screenshots of the live sites.

## Round 2: Phosphor × Hangar variations

Hangar's layout with Phosphor's palette and CRT screen, in three type/palette/density variations:

- `6a-phosphor-grotesk/` green · Space Grotesk + JetBrains Mono · medium density
- `6b-amber-departure/` amber · Departure Mono + Inter + Commit Mono · compact
- `6c-cyan-vt/` cyan-green · VT323 + Major Mono Display + IBM Plex Sans/Mono · roomy

Each has `home.html`, `servers.html`, `game.html` and `png/` (1440x900 plus `servers-mobile.png` at 390x844).
Regenerate with `python3 build_combo.py`; render with `./render2.sh <dir>`.
`fonts/` self-hosts Departure Mono and Commit Mono (OFL, licences included); the other fonts are Google Fonts (OFL).
`page/` holds the composite images used on the review Page.

### Round 2b: game-first home pages

`home.html` in each 6x variation now leads with a large real NG frame (The Killing Field, captured from play.xpilot.org),
minimal copy (wordmark, one line, Play + one-line requirements), a compact live server list and two more frames.
`png/home-mobile.png` is the phone render. Raw captures are in `frames/`, crops in `common/f-*.png`.
