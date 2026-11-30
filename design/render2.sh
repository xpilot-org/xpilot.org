#!/bin/bash
# render2.sh <dir> : home/servers/game desktop + servers mobile
d=$1; B=$(cd "$(dirname "$0")" && pwd); mkdir -p $B/$d/png
for p in home servers game; do node $B/shot.mjs file://$B/$d/$p.html $B/$d/png/$p.png desktop 2500 0 >/dev/null & done
node $B/shot.mjs file://$B/$d/servers.html $B/$d/png/servers-mobile.png mobile 2500 0 >/dev/null & wait
mkdir -p /tmp/view; t=$(date +%s%N | tail -c 7); for p in home servers game servers-mobile; do cp $B/$d/png/$p.png /tmp/view/$d-$p-$t.png; echo /tmp/view/$d-$p-$t.png; done
