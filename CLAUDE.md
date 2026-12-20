# Components library site

- Static site, no build step. `index.html` is the whole site; `c/` holds each component's HTML page, `r/` its React files.
- Every component and the site follow DESIGN.md (tokens, light theme, type, surfaces, motion, touch, interaction). Every component ships dark and light. Read it before building or changing anything, and run `python3 tools/check-ui.py` before committing; it must print `ok`.
- Every change that adds or removes a component, or changes the site in a way visitors would notice, gets an entry at the top of the `LOG` list in `index.html`, in the same commit. See the Changelog section of README.md. Internal work (tooling, refactors, design audits) never goes in the public changelog.
- Categories (`cat` on each entry in `C`) are internal only and never shown on the site.
- Every component also sits under at least one moment in `NEED`, the "I need to…" filter on the components page. Tag new components there as part of shipping them; `tools/check-ui.py` fails until every id in `C` is covered.
- Every component also has a quick guide in `GUIDE` (use it when, where it fits, skip it for), one short line each. `tools/check-ui.py` fails without it.
- Every React component is also an install registry item (`r/<id>.json`, listed in `registry.json`) that people add with the shadcn CLI or an AI agent. After adding or changing anything in `r/`, run `python3 tools/build-registry.py` and commit its output. `skills/ineedto/SKILL.md` (the agent skill) and `llms.txt` describe the install flow; keep them true when it changes.
- The site plays Ruido sounds (`vendor/ruido.js`) on its own controls only; never add sound inside a component.
- After pushing to `main`, check that the Vercel production deploy finished.
