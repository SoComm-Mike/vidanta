#!/bin/sh
# Build the page and copy everything the live site needs into docs/.
set -e
cd "$(dirname "$0")"
python3 build.py vidanta
# Stamp a build id (hash of the page) so open copies can tell a newer version is live.
B=$(sha256sum vidanta/index.html | cut -c1-12)
sed -i "s/const BUILD='__BUILD__'/const BUILD='$B'/" vidanta/index.html
printf '{"v":"%s"}\n' "$B" > docs/version.json
cp vidanta/index.html vidanta/map.jpg docs/
cp vidanta/web/manifest.webmanifest vidanta/web/sw.js docs/
mkdir -p docs/icons && cp vidanta/web/icons/*.png docs/icons/
rm vidanta/index.html
echo "docs/ is ready. Commit and push to publish."
