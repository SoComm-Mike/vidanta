#!/bin/sh
# Build the page and copy everything the live site needs into docs/.
set -e
cd "$(dirname "$0")"
python3 build.py vidanta
cp vidanta/index.html vidanta/map.jpg docs/
cp vidanta/web/manifest.webmanifest vidanta/web/sw.js docs/
mkdir -p docs/icons && cp vidanta/web/icons/*.png docs/icons/
rm vidanta/index.html
echo "docs/ is ready. Commit and push to publish."
