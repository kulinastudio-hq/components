# ineedto

Product components with the hard parts done.

[ineedto.live](https://ineedto.live) · [Browse components](https://ineedto.live/#components) · [How to use](https://ineedto.live/#usage) · [Changelog](https://ineedto.live/#changelog)

![The ineedto home page](.github/preview.png)

ineedto is a free library of interface components in plain HTML, CSS and JS, with a React version of each. It covers the moments product teams rebuild over and over: filter bars, date pickers, upload queues, approvals, wallet flows, banking cards, AI agent runs and more.

Every component ships with its loading, empty and error states, keyboard support, undo where it matters, and motion that respects reduced-motion settings. Find one by what you're designing for with the "I need to…" filter on the site.

## Use a component

**HTML.** Each component is one standalone file in `c/`. Open it, copy what you need, done. No build step and no dependencies.

**React.** Each component is one `.tsx` file and one scoped `.css` file in `r/<name>/`. It needs React 18 or newer and nothing else: no Tailwind, no UI kit, no icon package.

Install one with the shadcn CLI:

```
npx shadcn@latest add https://ineedto.live/r/<name>.json
```

Or let your AI coding agent do it:

```
npx skills add kulinastudio-hq/components
```

The full list of installable components is at [ineedto.live/registry.json](https://ineedto.live/registry.json). Agents can read [llms.txt](https://ineedto.live/llms.txt).

## What's in the repo

| Path | What it is |
| --- | --- |
| `index.html` | The whole library site: home, all components, and a page for each one |
| `c/` | Each component as a standalone HTML page |
| `r/` | The React source and CSS for each component, plus its install registry item |
| `registry.json` | The shadcn registry index, built by `tools/build-registry.py` |
| `skills/ineedto/` | The agent skill that finds and installs components |
| `DESIGN.md` | The design rules every component follows |
| `tools/` | The design rule checker and the registry builder |

## Run it locally

It's a static site with no build step. Serve the folder with any static server:

```
python3 -m http.server
```

Then open http://localhost:8000.

## Contributing

Bug reports and ideas for new components are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Icons from [Phosphor](https://phosphoricons.com). Token and network icons from [web3icons](https://github.com/0xa3k5/web3icons). Interface sounds on the site from [Ruido](https://ruido.ana.sh). Full details in [CREDITS.md](CREDITS.md).

## License

[MIT](LICENSE.txt) © 2026 Upnishad. Third-party assets keep their own licenses; see [CREDITS.md](CREDITS.md).

---

## Maintainer notes

### Design rules

DESIGN.md holds the rules every component follows. `python3 tools/check-ui.py` checks them (`--fix` applies the safe automatic fixes). It must print `ok` before every commit.

### Keeping it organised

The site shows one flat list. For our own bookkeeping, every entry in the `C` list in `index.html` carries a `cat` field: `general`, `web3`, `fintech`, `b2c` or `ai`. It is never shown to visitors. Keep entries of the same category next to each other.

### Changelog

The site has a changelog page (`#changelog`). Every time a component goes live or is removed, or the site itself changes in a way visitors would notice, add one entry at the top of the `LOG` list in `index.html` in the same commit: the date, a kind (`new`, `gone`, `components` for changes to existing components, or `site`; any other kind shows as a broken tag), a short title, one or two plain sentences, and the ids of the components it mentions.
