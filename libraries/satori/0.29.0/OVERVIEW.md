# Satori 0.29.0 — overview

Satori turns HTML and CSS into SVG. Next.js uses it inside `ImageResponse` (`next/og`) to draw preview pictures (Open Graph images).
**0.29.0 is the version inside Next.js 16.5.3**: its built-in copy of `@vercel/og` (1.0.1) names `satori@0.29.0` in its own file.

## Layout and where to look

| Task | File (in `content/`) |
|---|---|
| Which CSS works in a preview picture | `satori.md`, section "CSS" (one table per group) |
| Images, fonts (TTF, OTF, WOFF; not WOFF2), emoji, languages | `satori.md` |
| Default size, cache headers and options of `ImageResponse` | `vercel-og.md` |
| Default styles of `p`, `h1`, `div`… | `default-element-styles.md` |
| All options of `satori()` | `api-reference/types.md` |
| Changes between versions | `release-notes/releases.md` |

For the Next.js side (`opengraph-image.tsx`, `next/og`) see the `nextjs` set.

## Things to know

- Layout is flexbox only: `display` can be `flex`, `contents` or `none`. There is no grid.
- `calc`, `z-index`, 3D transforms and right-to-left languages are not supported. CSS variables are.
- The table of supported CSS comes from the README and is not complete: `padding` is missing there.
- `vercel-og.md` says Noto Sans is the built-in font. The package itself ships Geist (`Geist-Regular.ttf`).
- WebP images work since 0.29.0.

## Search tips

- Properties are written as in JavaScript: `backgroundImage`, `borderRadius`, `objectFit`.
