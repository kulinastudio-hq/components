# Design rules

Every component in `c/` and `r/`, and the site in `index.html`, follows these rules. A new component copies the base `<style>` block and tokens from an existing one (for example `c/tx-status.html`) and then keeps to everything below. Run `python3 tools/check-ui.py` before committing; `--fix` applies the two automatic fixes.

## Tokens

Use the variables, never raw hex, outside the `:root` block (`.u*` root class in React CSS).

| Role | Token | Value |
|---|---|---|
| Page | `--page` | #0A0A0A |
| Card | `--canvas` | #111111 |
| Panel inside a card | `--surface` | #171717 |
| Raised control, chip, secondary button | `--raised` | #1F1F1F |
| Hover on raised | `--hover` | #2A2C30 |
| Pressed or selected | `--active` | #33363A |
| Card edge | `--ring` (inset 1px), `--ring2` on hover | white 9% / 16% |
| Dividers | `--div` at `--hair` (1px, 0.5px on 2x screens) | white 7% |
| Text | `--t1` titles and values, `--t2` labels and descriptions, `--t3` meta | |
| Faint | `--t4` | only for disabled text, placeholders, out-of-month days, decoration. Never for text people need to read: it fails 4.5:1. |
| Status | `--green`, `--amber`, `--red`, `--blue`, `--purple`, each with a `*bg` tint | meaning only, never rank |
| Accent | `--accent`, `--on-accent`, `--accent-h` | primary buttons, selection, progress. The site sets it through `#embed-RRGGBB-RRGGBB`. |

## Palette

Greys and status colours follow Custory (usecustory.com): pure neutral greys with no tint and Tailwind status hues. The accent stays our own: Mono by default, with the pastel/deep swatch pairs.

## Light theme

Dark is the default. Light turns on with `data-theme="light"` on `<html>` (HTML), or on `<html>`, any ancestor or the component root (React). Every file carries both, right after the dark tokens: `:root[data-theme=light]{…}` in `c/`, `:where([data-theme=light]) .uXX,.uXX[data-theme=light]{…}` in `r/`.

| Role | Dark | Light |
|---|---|---|
| `--page` / `--canvas` / `--surface` | #0A0A0A / #111111 / #171717 | #FAFAFA / #FFFFFF / #F5F5F5 |
| `--raised` / `--hover` / `--active` | #1F1F1F / #262626 / #2E2E2E | #EBEBEB / #E5E5E5 / #D4D4D4 |
| `--t1` / `--t2` / `--t3` / `--t4` | #FAFAFA / #A1A1A1 / #8F8F8F / #525252 | #0A0A0A / #666666 / #6B6B6B / #A1A1A1 |
| Status | Tailwind 300–400 hues on dark tints: `--red` #F87171, `--green` #4ADE80, `--amber` #FBBF24, `--blue` #60A5FA, `--purple` #C084FC, `--sky` #22D3EE | Tailwind 700 hues on their 50 tints: `--red` #B91C1C, `--green` #15803D, `--amber` #A16207, `--blue` #1D4ED8, `--purple` #7E22CE, `--sky` #0E7490, each 4.5:1 or more on white, its tint and `--surface` |
| Accent default (Mono) | #fff on #111 | #121316 on #fff |

- In light, a card is white with an edge and its panel is a step darker: elevation reads by edge, not by getting lighter.
- Never hard-code white or black alphas. Use `rgb(var(--fg)/a)` for ink-coloured tints (white in dark, near-black in light) and `rgb(0 0 0/calc(a*var(--sh)))` for shadows and scrims (`--sh` is 1 in dark, .5 in light).
- The site's accent swatches each have a pair: a light shade for dark (dark text on it) and a deep shade of the same hue for light (white text, 5:1 or more). Hover lightens in light and darkens in dark.
- White logo tiles get `inset 0 0 0 1px var(--ring)` so they don't vanish on a white panel.

## Type

- Inter at 400 and 500 only. Geist Mono only for addresses, hashes, keys, code and key chips.
- Even sizes only: 10 (thumbnails), 12 meta, 14 body and controls, 16 titles and figures, 20+ display.
- Headings `text-wrap: balance`, paragraphs `text-wrap: pretty`, tracking −.011em on 16px titles, −.02em and tighter on display sizes.
- Numbers that change use `.num` (tabular figures).
- Never change font weight with state (hover, selected, checked). Change colour or background.

## Surfaces

- Card: `--canvas`, radius 28, `box-shadow: inset 0 0 0 1px var(--ring)`, 4px padding around a `--surface` panel of radius 24 (inner radius = outer − padding).
- Overlays (menus, popovers, dialogs) are the only things with drop shadows.
- Pills and buttons are fully round.
- Containers hug their content. A card or panel never keeps a fixed height or an empty row (a footer with nothing in it is `display:none`), so the bottom inset always matches the sides: 4px between card and panel.
- Empty states share one look: a 40px round tile with an 18px icon, a 16px medium title, a 12px `--t2` line of at most 30ch, 8px between each. A fixed-height table may centre it, but the parts stay the same.

## Buttons and controls

- `.btn` is 44px tall: `primary` (accent), `secondary` (raised), `ghost`, `danger`. One primary per card.
- Press: `scale(.97)` on `:active`, 100ms. Disabled: raised fill, `--t4` text, no pointer events.
- Smaller controls (chips, segmented options, icon buttons) keep their look but get a 44px tall hit area on `(pointer: coarse)` through a `::before`. `--fix` adds it.
- Inputs are 16px on `(pointer: coarse)` so iOS doesn't zoom, tablets included. A width breakpoint is not enough.
- Focus: `:focus-visible` ring `2px solid rgb(255 255 255/.55)` with 2px offset; fields deepen their ring on focus instead.

## Motion

- Curves: `--out` cubic-bezier(.22,1,.36,1) for anything the user causes; `--pop` (small overshoot) only for tiny confirmations like a radio dot or a tick; `--sheet` cubic-bezier(.32,.72,0,1) for bottom sheets. Never `ease-in` on UI, never `transition: all`.
- Durations: hover and colour 150ms, press 100ms, small swaps 200ms, panels and height changes 250–300ms, sheets 500ms, data bars 350ms. Exits faster than entrances.
- Animate `transform`, `opacity`, `scale`, `translate`. Height changes go through `grid-template-rows: 0fr → 1fr` or a measured height. Progress bars may animate width.
- Nothing appears from `scale(0)`: start at .5–.95 with `opacity: 0`. Progress fills that grow along one axis (`scale: 0 1`) are fine.
- Hover styles live inside `@media (hover:hover) and (pointer:fine)` so they never stick after a tap. `--fix` moves them.
- Anything opened from a keyboard shortcut (F, D, I, N, ⌘K) shows at once: the `instant()` helper or `data-instant`.
- Every file has a `prefers-reduced-motion` block: keep opacity and colour, drop movement.

## Interaction

- Tooltips open after 400ms, then instantly for 300ms after one closes; close after ~100ms; Escape and click dismiss.
- Bottom sheets on phones drag down from their handle (44px hit area): close past 25% of their height or on a flick over 0.4px/ms averaged over the gesture; a pointer held still 90ms before release only counts distance; upward pulls give with capped tension (`d / (1.5 + |d| / 20)`).
- Timers people read (undo toasts) pause on hover and when the tab is hidden.
- Copy buttons confirm in place on the click (tick, "Copied") and revert if the clipboard refuses. No toast for a copy.
- Escape closes the top layer only and returns focus to what opened it.

## Content

- Sentence case, verb-first button labels, a real ellipsis (…), no em dashes in the UI.
- Every component ships believable sample data, an empty state and its error states, all reachable from the demo controls.
- Free text truncates with an ellipsis; flex children holding text have `min-width: 0` (already in the base block). Never let the sample data truncate: if a sample title is cut off, let it wrap to two lines instead.
- Placeholders are `--t2`. Counters like "1 of 3" are sans with tabular figures; mono is for addresses, codes and timestamps only.
- One label per action across states ("Hold bill" stays "Hold bill"). Steps that haven't run read as what will happen ("Draft the email"), steps that ran in the past tense ("Drafted the email").
- Every state has a result: a reject, cancel or approve changes the pill and the footer, so the card never looks unchanged after an action.
- `[hidden]` always wins (`[hidden]{display:none!important}` in the base block). The demo status line is `#log`, so nothing else on the page uses that id.
- Each React stylesheet is scoped to its own root class (`.uXX`), never shared with another component.

## Shipping a component

1. `c/<id>.html` (standalone page, base block, demo controls, `#embed` support) and `r/<id>/` (component, scoped CSS, `Example.tsx`), with matching behaviour.
2. An entry in `C` and a thumbnail in `M` in `index.html`, with its internal `cat`, and its id added to every moment it fits in `NEED` (the "I need to…" filter on the components page; at least one, most fit two or three). Add a new moment only when a component fits none of them. Add its quick guide to `GUIDE` too: when to use it, where it fits, when to skip it, one short line each.
3. A `LOG` entry at the top of the changelog for visitor-facing changes. Internal work (tooling, refactors, audits like this one) stays out of the public changelog.
4. `python3 tools/build-registry.py` has been run, so the component installs with one command.
5. `python3 tools/check-ui.py` prints `ok`.
