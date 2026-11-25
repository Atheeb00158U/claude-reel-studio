#!/bin/sh
# Reel Studio: the cloud workspace blocks cdn.jsdelivr.net and unpkg.com, but npm works.
# Installs three.js and MapLibre once and prints the export line render.py reads.
D="${1:-$HOME/.animate-vendor}"
mkdir -p "$D" && cd "$D" && npm i --silent three@0.180.0 maplibre-gl@5.20.1 >/dev/null 2>&1
echo "export ANIMATE_VENDOR=$D/node_modules"
