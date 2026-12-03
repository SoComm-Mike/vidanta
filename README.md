# Vidanta Nuevo Vallarta guide

A phone-first guide to the restaurants, bars, spas and golf at Vidanta Nuevo Vallarta: every menu with prices in pesos or dollars, what's open now, a resort map, favorites and a running tab.

Live site: https://socomm-mike.github.io/vidanta/

## Layout

- `docs/` is the published site (GitHub Pages serves this folder).
- `vidanta/` holds the source: `template.html`, one JSON file per venue, logos and the map image.
- `build.py` combines them into a single page.

## Updating

```
python3 build.py vidanta
cp vidanta/index.html vidanta/map.jpg docs/
```

Then commit and push. Pages updates within a minute or two.
