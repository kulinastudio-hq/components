# Components library site

- Static site, no build step. `index.html` is the whole site; `c/` holds each component's HTML page, `r/` its React files.
- Every change that adds or removes a component, or changes the site in a way visitors would notice, gets an entry at the top of the `LOG` list in `index.html`, in the same commit. See the Changelog section of README.md.
- Categories (`cat` on each entry in `C`) are internal only and never shown on the site.
- After pushing to `main`, check that the Vercel production deploy finished.
