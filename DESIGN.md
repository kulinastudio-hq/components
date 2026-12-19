# Design rules

Every component in `c/` and `r/`, and the site in `index.html`, follows these rules. A new component copies the base `<style>` block and tokens from an existing one (for example `c/tx-status.html`) and then keeps to everything below. Run `python3 tools/check-ui.py` before committing; `--fix` applies the two automatic fixes.

## Tokens

Use the variables, never raw hex, outside the `:root` block (`.u*` root class in React CSS).

| Role | Token | Value |
|---|---|---|
| Page | `--page` | #08090A |
| Card | `--canvas` | #0D0E10 |
| Panel inside a card | `--surface` | #161719 |
| Raised control, chip, secondary button | `--raised` | #212326 |
| Hover on raised | `--hover` | #2A2C30 |
| Pressed or selected | `--active` | #33363A |
| Card edge | `--ring` (inset 1px), `--ring2` on hover | white 9% / 16% |
| Dividers | `--div` at `--hair` (1px, 0.5px on 2x screens) | white 7% |
| Text | `--t1` titles and values, `--t2` labels and descriptions, `--t3` meta | |
| Faint | `--t4` | only for disabled text, placeholders, out-of-month days, decoration. Never for text people need to read: it fails 4.5:1. |
| Status | `--green`, `--amber`, `--red`, `--blue`, `--purple`, each with a `*bg` tint | meaning only, never rank |
| Accent | `--accent`, `--on-accent`, `--accent-h` | primary buttons, selection, progress. The site sets it through `#embed-RRGGBB-RRGGBB`. |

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
- Free text truncates with an ellipsis; flex children holding text have `min-width: 0` (already in the base block).

## Shipping a component

1. `c/<id>.html` (standalone page, base block, demo controls, `#embed` support) and `r/<id>/` (component, scoped CSS, `Example.tsx`), with matching behaviour.
2. An entry in `C` and a thumbnail in `M` in `index.html`, with its internal `cat`, and its id added to every moment it fits in `NEED` (the "I need to…" filter on the components page; at least one, most fit two or three). Add a new moment only when a component fits none of them.
3. A `LOG` entry at the top of the changelog for visitor-facing changes. Internal work (tooling, refactors, audits like this one) stays out of the public changelog.
4. `python3 tools/check-ui.py` prints `ok`.

## Site themes

- The site (not the components) follows a theme picked from the top bar: Light, Dark and seven pastels, the same set as upni.design. The choice is stored as `cmp:skin`.
- Component previews always stay on the dark ramp: anything that shows a component (card previews `.pv`, the workbench stage) carries the `dark` class, which resets every token to the component values.
- Site styles use the tokens and roles only (`--bg`, `--ink`, `--muted`, `--faint`, `--card`, `--panel`, `--fill`, `--line`, `--btn` and the ramp), never raw colours, so every theme keeps working. Body text stays at 4.5:1 or more in every theme; check new colours in Light and one pastel before shipping.
