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
