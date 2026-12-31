# MDX 3.1.1 — overview

The official documentation of MDX (Markdown with JSX and JavaScript expressions) for version **3.1.1** of all `@mdx-js/*` packages,
from the `mdx-js/mdx` repository at tag `3.1.1`.

## Layout

- `content/` — the main articles: `what-is-mdx.md` (syntax), `getting-started.md` (integrations), `using-mdx.md` (props, components,
  provider), `extending-mdx.md` (plugins), `troubleshooting-mdx.md`, `table-of-components.md`.
- `content/guides/` — frontmatter, GFM, math, syntax highlighting, embeds, MDX on demand, injecting components.
- `content/packages/` — API of each package: `mdx.md` (compile options), `loader.md` (webpack), `react.md`, `rollup.md` and others.
- `content/migrating/` — from v0, v1 and v2. `content/release-notes/` — 3.0.0 to 3.1.1.

## Where to look for…

| Task | File |
|---|---|
| Use your own component for a heading or link | `content/using-mdx.md` ("Components", "MDX provider") |
| Element names you can replace (`h1`, `a`, `img`…) | `content/table-of-components.md` |
| `MDXProvider`, `useMDXComponents` | `content/packages/react.md` |
| `mdx-components.tsx` in Next.js | `content/getting-started.md` ("Next.js"), `content/guides/injecting-components.md` |
| webpack loader options | `content/packages/loader.md`, all options in `content/packages/mdx.md` |
| Props, `import` and `export` in MDX | `content/using-mdx.md`, `content/what-is-mdx.md` |
| Tables, strikethrough, task lists | `content/guides/gfm.md` |
| Frontmatter | `content/guides/frontmatter.md` |
| Compile MDX from a database or at run time | `content/guides/mdx-on-demand.md` |
| An error message | `content/troubleshooting-mdx.md` |

## Version notes

- v3 needs Node.js 16 or later and its migration guide says to switch to the automatic JSX runtime (`content/migrating/v3.md`).
- In v3, `useMDXComponents` replaces `MDXContext` and `withMDXComponents`.
- `@mdx-js/react` is not needed for MDX to work with React: it only adds the provider.

## Search tips

- The Next.js side (`@next/mdx`, `mdx-components.tsx` conventions) is documented in the `nextjs` set.
- "Provider" means passing components through context. Passing them as `components={{…}}` works without a package.
