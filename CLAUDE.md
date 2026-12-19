# Components library site

- Static site, no build step. `index.html` is the whole site; `c/` holds each component's HTML page, `r/` its React files.
- Every component and the site follow DESIGN.md (tokens, type, surfaces, motion, touch, interaction). Read it before building or changing anything, and run `python3 tools/check-ui.py` before committing; it must print `ok`.
- Every change that adds or removes a component, or changes the site in a way visitors would notice, gets an entry at the top of the `LOG` list in `index.html`, in the same commit. See the Changelog section of README.md. Internal work (tooling, refactors, design audits) never goes in the public changelog.
- Categories (`cat` on each entry in `C`) are internal only and never shown on the site.
- After pushing to `main`, check that the Vercel production deploy finished.
