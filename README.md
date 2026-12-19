# ineedto

Live at https://ineedto.live

A library of interface components in plain HTML, CSS and JS, with React versions alongside.

- `index.html` is the library site (home, all components, and the workbench for each one).
- `c/` holds each component as a standalone HTML page.
- `r/` holds the React source and CSS for each component.

It is a static site with no build step. Open `index.html` through any static server, or deploy the folder as it is.

## Design rules

DESIGN.md holds the rules every component follows. `python3 tools/check-ui.py` checks them (`--fix` applies the safe automatic fixes).

## Keeping it organised

The site shows one flat list. For our own bookkeeping, every entry in the `C` list in `index.html` carries a `cat` field: `general`, `web3`, `fintech`, `b2c` or `ai`. It is never shown to visitors. Keep entries of the same category next to each other.

## Changelog

The site has a changelog page (`#changelog`). Every time a component goes live or is removed, or the site itself changes in a way visitors would notice, add one entry at the top of the `LOG` list in `index.html` in the same commit: the date, a kind (`new`, `gone` or `site`), a short title, one or two plain sentences, and the ids of the components it mentions.
