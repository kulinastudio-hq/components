# Contributing to ineedto

Thanks for wanting to help. ineedto is a small, design-led library, so the bar for each component is high and the process is simple.

## Ways to help

- **Report a bug.** Something broken, misaligned, inaccessible or janky in a component or on the site. [Open a bug report](../../issues/new?template=bug_report.yml) with the component name, your browser and what you expected.
- **Suggest a component.** Describe the moment you're designing for ("I need to let people undo a bulk delete"), not just the widget name. [Open a component request](../../issues/new?template=component_request.yml).
- **Fix something.** Small fixes (typos, a11y, a broken state) are welcome as pull requests. For anything bigger, open an issue first so we can agree on the approach before you spend time on it.

## Before you open a pull request

1. Read [DESIGN.md](DESIGN.md). Every component follows its tokens, type, surfaces, motion and interaction rules.
2. Run the checker. It must print `ok`:
   ```
   python3 tools/check-ui.py
   ```
3. If you changed anything in `r/`, rebuild the install registry and commit the output:
   ```
   python3 tools/build-registry.py
   ```
4. Keep the HTML (`c/<name>.html`) and React (`r/<name>/`) versions of a component in step. A fix in one goes in the other.
5. Check every state you touched: default, loading, empty, error and success, with mouse and keyboard.

## A new component also needs

- An entry in the `C` list in `index.html`, tagged with at least one moment in `NEED` (the "I need to…" filter) and a quick guide in `GUIDE`.
- A changelog entry at the top of `LOG` in `index.html` (see the README).
- Original assets only: real icons from Phosphor or web3icons and official brand logos, never hand-drawn stand-ins.
- No sounds inside the component.

## License

By contributing, you agree that your contribution is released under the project's [MIT License](LICENSE.txt).
