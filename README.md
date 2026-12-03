# Vidanta Resort Guide

A phone-first guide to the restaurants, bars, spas and golf at Vidanta Nuevo Vallarta: every menu with prices in pesos or dollars, what's open now, a resort map, favorites and a running tab.

Live site: https://socomm-mike.github.io/vidanta/

## Layout

- `docs/` is the published site (GitHub Pages serves this folder).
- `vidanta/` holds the source: `template.html`, one JSON file per venue, logos and the map image.
- `vidanta/web/` holds the app icon, manifest and offline service worker.
- `build.py` combines the source into a single page; `publish.sh` builds it and copies everything into `docs/`.

## Updating

```
./publish.sh
```

Each publish stamps a build id into the page and `docs/version.json`; open copies compare the two and offer a Refresh bar when a newer build is live.

When `map.jpg` or the icons change, bump the cache name in `vidanta/web/sw.js` (for example `vidanta-v2` to `vidanta-v3`) so phones pick up the new files.

Then commit and push. Pages updates within a minute or two.
