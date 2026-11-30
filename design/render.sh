#!/bin/bash
# render.sh <direction> [pages...]  -> <direction>/png/<page>.png at 1440x900
d=$1; shift; pages=${@:-home servers game}; mkdir -p $(cd "$(dirname "$0")" && pwd)/$d/png
for p in $pages; do node $(cd "$(dirname "$0")" && pwd)/shot.mjs file://$(cd "$(dirname "$0")" && pwd)/$d/$p.html $(cd "$(dirname "$0")" && pwd)/$d/png/$p.png desktop 2500 0 >/dev/null & done; wait
mkdir -p /tmp/view; t=$(date +%s%N | tail -c 7); for p in $pages; do cp $(cd "$(dirname "$0")" && pwd)/$d/png/$p.png /tmp/view/$d-$p-$t.png; echo /tmp/view/$d-$p-$t.png; done
