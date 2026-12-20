---
name: ineedto
description: Find and install ineedto UI components (React, scoped CSS, no dependencies) by what the user is designing for. Use when the user mentions ineedto or ineedto.live, asks to add a ready-made product component (upload queue, delete confirmation, approval, wallet, billing, agent run and similar), or wants polished UI with loading, empty and error states already done.
license: MIT
---

# ineedto components

ineedto (https://ineedto.live) is a free, MIT-licensed library of product components in plain HTML and React. Each React component is one `.tsx` file plus one scoped `.css` file. It needs React 18 or newer and nothing else: no Tailwind, no UI kit and no icon package.

## 1. Pick the component

Fetch the index at https://ineedto.live/registry.json. Each item has a `name` (the id), a `title` and a one-line `description`. Choose by what the user's screen needs to do, not by name alone. If two fit, say which you picked and why in one line. If nothing fits, say so; don't force one.

Each component's page, at `https://ineedto.live/#<name>`, has a live preview and a quick guide on when to use it and when to skip it.

## 2. Install it

If the project has a `components.json` (shadcn is set up), run:

```
npx shadcn@latest add https://ineedto.live/r/<name>.json
```

Otherwise, install it yourself:

1. Fetch `https://ineedto.live/r/<name>.json`.
2. For every entry in `files`, write `content` to `target`. Put it under `src/` when the project keeps its code there (for example `src/components/ineedto/<name>/`). Keep the `.tsx` and `.css` files together, because the component imports its CSS with a relative path.
3. Don't rewrite the files while installing. They are complete as shipped.

## 3. Use it

- Read the props type at the top of the `.tsx` file, render the component and pass the user's real data and handlers. The component draws the state it is given; your code does the uploading, saving or signing.
- The full example for each component is the **React → Example.tsx** tab on its page.
- Change the colour with the `accent` prop (or `--accent` and `--on-accent` in the CSS). Don't edit the other tokens.
- Styles are scoped under one root class, so they won't touch the rest of the app. Don't move them into global CSS.
- The components use Allo (Regular 400 and Medium 500, loaded by the component CSS from jsDelivr) and Geist Mono. If the app blocks the CDN, self-host allo-font (npm i allo-font) or accept the system fallback; never switch to other font weights.
- They are built for desktop widths.

## Keep the craft

When changing an installed component, keep what makes it ineedto: every state stays reachable (loading, empty, error), there is one primary button per card, hover styles stay behind `(hover:hover) and (pointer:fine)`, and the `prefers-reduced-motion` block stays.
