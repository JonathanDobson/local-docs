# Next.js 16.4.6 — overview

Next.js is Vercel's React framework for full-stack web apps: file-system routing,
server rendering and prerendering, caching, Server Functions, image/font/script
optimisation and the Turbopack bundler. This set is the official documentation at
the **v16.4.6** release tag (the latest stable release on 2026-11-24, a backport
release on the 16.4 line), taken from the `docs/` folder of `github.com/vercel/next.js`
— the same MDX source nextjs.org renders — plus GitHub release notes for every stable
16.x release, the 16.0–16.4 announcement posts and the November 2026 security release
post from nextjs.org/blog. See `manifest.json` for commits and gaps. The previous set,
`libraries/nextjs/16.4.5/`, is still in the library; a pre-release set is at
`libraries/nextjs/16.5.0-canary.62/`.

**Two routers.** Next.js has two routing systems. The **App Router** (`app/`
directory, `01-app/`) is the current one and where all new features land. The
**Pages Router** (`pages/` directory, `02-pages/`) is the **older router**: still
supported, but the docs recommend migrating to the App Router. Unless the question
is about a `pages/` project (`getServerSideProps`, `getStaticProps`, `_app.js`,
`_document.js`, API Routes), read `01-app/`.

## Layout

| Folder | What it holds |
|---|---|
| `content/index.mdx` | Docs home: what Next.js is, App Router vs Pages Router |
| `content/01-app/01-getting-started/` | The App Router tutorial path: installation, project structure, layouts and pages, linking, Server and Client Components, fetching/mutating data, caching, revalidating, error handling, CSS, images, fonts, metadata, route handlers, proxy, deploying, upgrading |
| `content/01-app/02-guides/` | ~80 task guides: authentication, data security, caching (with and without Cache Components), ISR, instant navigation, prefetching, streaming, forms/Server Actions, environment variables, self-hosting, deploying to platforms, static exports, internationalisation, testing (Jest, Vitest, Playwright, Cypress), migrating (from CRA, Vite, Pages Router), upgrading (v14, v15, v16, codemods, agent upgrade), AI agents and MCP |
| `content/01-app/api-reference/` | App Router API reference: `01-directives` (`use client`, `use server`, `use cache`, `use cache: private`, `use cache: remote`), `02-components` (Font, Form, Image, Link, Script), `03-file-conventions` (page, layout, route, proxy, error, loading, not-found, parallel/intercepting routes, `01-metadata` files, `02-route-segment-config`), `04-functions` (cookies, headers, cacheLife, cacheTag, updateTag, revalidatePath/Tag, redirect, navigation hooks, after, connection, ...), `05-config` (every `next.config.js` option, TypeScript, ESLint), `06-cli` (`create-next-app`, `next`), `07-adapters` (Build Adapters API) |
| `content/01-app/04-glossary.mdx` | Next.js's own glossary of terms |
| `content/02-pages/` | **Pages Router (older router)**: getting started, guides, `03-building-your-application` (routing, rendering, data fetching), `api-reference/` (components, file conventions, functions such as `getStaticProps`/`getServerSideProps`, config, CLI, adapters) |
| `content/03-architecture/` | Accessibility, Fast Refresh, the Next.js Compiler, supported browsers |
| `content/04-community/` | Contribution guide (how the docs are written), Rspack |
| `content/release-notes/v16.*.md` | GitHub release notes for all stable 16.x releases (v16.0.0–v16.4.6); mostly lists of PRs |
| `content/release-notes/blog/` | Announcement posts for 16, 16.1, 16.2, 16.3, 16.4 and companion posts (16.2/16.3 AI and Turbopack, 16.3 Instant Navigations) — the readable "what's new" — and `november-2026-security-release.md` (the security fixes shipped in 16.4.5) |

Pages Router pages that nextjs.org shares with the App Router (those with a
`source:` key in their frontmatter) were filled in with the shared text, keeping
only the Pages-Router-specific parts, as the website does. Each App Router page has
had its Pages-Router-only parts removed, and vice versa.

## Where to look for…

| Task | File(s) |
|---|---|
| Create a project, system requirements | `01-app/01-getting-started/01-installation.mdx`, `01-app/api-reference/06-cli/create-next-app.mdx` |
| Routing: layouts, pages, dynamic segments, route groups, parallel/intercepting routes | `01-app/01-getting-started/03-layouts-and-pages.mdx`, `01-app/api-reference/03-file-conventions/` (`layout.mdx`, `page.mdx`, `dynamic-routes.mdx`, `route-groups.mdx`, `parallel-routes.mdx`, `intercepting-routes.mdx`, `default.mdx`) |
| Server vs Client Components, `'use client'` | `01-app/01-getting-started/05-server-and-client-components.mdx`, `01-app/02-guides/server-and-client-boundary.mdx`, `01-app/api-reference/01-directives/use-client.mdx` |
| Data fetching, streaming, Suspense | `01-app/01-getting-started/06-fetching-data.mdx`, `01-app/02-guides/streaming.mdx`, `01-app/api-reference/04-functions/fetch.mdx` |
| Caching with Cache Components (`'use cache'`, `cacheLife`, `cacheTag`) | `01-app/01-getting-started/08-caching.mdx`, `01-app/api-reference/01-directives/use-cache.mdx`, `04-functions/cacheLife.mdx`, `04-functions/cacheTag.mdx`, `05-config/01-next-config-js/cacheComponents.mdx`, `01-app/02-guides/migrating-to-cache-components.mdx` |
| Caching in apps **without** Cache Components (older model) | `01-app/02-guides/caching-without-cache-components.mdx`, `04-functions/unstable_cache.mdx` |
| Revalidation (`updateTag`, `revalidateTag`, `revalidatePath`, `refresh`) | `01-app/01-getting-started/09-revalidating.mdx`, `01-app/02-guides/how-revalidation-works.mdx`, matching files in `01-app/api-reference/04-functions/` |
| Mutations, forms, Server Actions | `01-app/01-getting-started/07-mutating-data.mdx`, `01-app/02-guides/forms.mdx`, `01-app/02-guides/server-actions.mdx`, `01-directives/use-server.mdx` |
| API endpoints (Route Handlers) | `01-app/01-getting-started/15-route-handlers.mdx`, `03-file-conventions/route.mdx`, `04-functions/next-request.mdx`, `next-response.mdx` |
| Proxy (formerly Middleware) | `01-app/01-getting-started/16-proxy.mdx`, `03-file-conventions/proxy.mdx` (`middleware.mdx` covers the deprecated name) |
| Request data: cookies, headers, params, searchParams | `04-functions/cookies.mdx`, `headers.mdx`, `03-file-conventions/page.mdx`, `04-functions/next-root-params.mdx` |
| Errors, not-found, loading states | `01-app/01-getting-started/10-error-handling.mdx`, `03-file-conventions/error.mdx`, `not-found.mdx`, `loading.mdx`, `04-functions/catchError.mdx` |
| Metadata, SEO, OG images, sitemap, robots | `01-app/01-getting-started/14-metadata-and-og-images.mdx`, `04-functions/generate-metadata.mdx`, `03-file-conventions/01-metadata/` |
| Authentication and data security | `01-app/02-guides/authentication.mdx`, `authentication-with-cache-components.mdx`, `data-security.mdx` |
| `next.config.js` options | `01-app/api-reference/05-config/01-next-config-js/<option>.mdx` (one file per option, e.g. `images.mdx`, `turbopack.mdx`, `redirects.mdx`, `output.mdx`) |
| `useServerInsertedHTML` (CSS-in-JS registries; new page in 16.4.6) | `01-app/api-reference/04-functions/use-server-inserted-html.mdx`, `01-app/02-guides/css-in-js.mdx` |
| CLI (`next dev/build/start/upgrade`, flags) | `01-app/api-reference/06-cli/next.mdx` |
| Environment variables | `01-app/02-guides/environment-variables.mdx` |
| Deploying and self-hosting | `01-app/01-getting-started/17-deploying.mdx`, `01-app/02-guides/self-hosting.mdx`, `deploying-to-platforms.mdx`, `01-app/api-reference/07-adapters/` |
| Upgrading to 16, breaking changes, codemods | `01-app/02-guides/upgrading/version-16.mdx`, `upgrading/codemods.mdx`, `upgrading/agent-upgrade.mdx` |
| Pages Router data fetching (`getStaticProps`, `getServerSideProps`, `getStaticPaths`) | `02-pages/03-building-your-application/03-data-fetching/`, `02-pages/api-reference/03-functions/` |
| Moving from Pages Router to App Router | `01-app/02-guides/migrating/app-router-migration.mdx` |

## Version notes

### What changed in the docs from 16.4.5 to 16.4.6

From a diff of `docs/` at v16.4.5 and v16.4.6 (36 files, all App Router). 16.4.6 is a
backport release; its GitHub note lists three fixes (Tailwind pinned to 4.3.3 in
`create-next-app`, automatic compression of Route Handler responses, Turbopack dev GC
fixes). No API was removed or deprecated in the docs. Paths are under `content/01-app/`.

- **New page:** `api-reference/04-functions/use-server-inserted-html.mdx` documents
  `useServerInsertedHTML` (Client Components only, callback runs on every flush, no
  nonce added to returned scripts). `02-guides/css-in-js.mdx` and
  `02-guides/preventing-flash-before-hydration.mdx` now link to it.
- **Proxy limitations:** `01-getting-started/16-proxy.mdx` has a new "Limitations"
  section: `use cache` and `use server` have no effect in Proxy (no directive
  transforms), and `fetch` `cache`/`next.revalidate`/`next.tags` options don't cache.
  `use-cache.mdx` adds that `cacheLife`/`cacheTag` throw when called from Proxy;
  `use-server.mdx` and `03-file-conventions/proxy.mdx` point to the same limits.
- **Testing helper name corrected:** `03-file-conventions/proxy.mdx` now names
  `unstable_doesMiddlewareMatch` from `next/experimental/testing/server` (16.4.5's page
  said `unstable_doesProxyMatch`).
- **Status codes with Cache Components:** `03-file-conventions/loading.mdx`,
  `02-guides/streaming.mdx`, `04-functions/not-found.mdx`, `forbidden.mdx`,
  `unauthorized.mdx` now say the prerendered shell is sent first, so a request-time
  `notFound()`/`forbidden()`/`unauthorized()` in the page keeps a `200` (plus
  `noindex`), even with an empty shell or `instant = false`; return a real `404` from
  Proxy. `route-segment-config/instant.mdx` and `02-guides/building.mdx`: `instant = false`
  only turns off validation; the route still prerenders and streams.
- **`use cache`:** `use-cache.mdx` notes some hosting providers do not store runtime
  `use cache` output, and that only exported functions from a `'use cache'` file reach
  Client Components. `04-functions/unstable_cache.mdx` now says to keep `unstable_cache`
  for non-`fetch` data that must persist across deployments.
- **Request-time APIs:** `04-functions/cookies.mdx`, `use-search-params.mdx`,
  `connection.mdx`, `io.mdx` and `02-guides/production-checklist.mdx` separate the
  behaviour with and without Cache Components (`<Suspense>` streams only that subtree);
  `io()` works inside `"use cache"`, `connection()` there throws.
- **Images:** `02-components/image.mdx` rewrites `dangerouslyAllowSVG` (SVG is never
  optimized; the default `false` rejects SVG in the Image Optimization API; prefer
  `unoptimized`).
- **Upgrade guide:** `02-guides/upgrading/version-16.mdx` adds a table of experimental
  flags removed in 16.x minors: `experimental.viewTransition` (removed 16.3.0) and
  `experimental.appNewScrollHandler` (removed 16.4.0).
- **Other:** `02-guides/backend-for-frontend.mdx` rewrites the proxying Route Handler
  as an allow-list (`ENDPOINTS`) with `redirect: 'error'` and adds CDN-caching and
  rate-limit warnings; `01-getting-started/04-linking-and-navigating.mdx` and
  `02-guides/single-page-applications.mdx` read `window.location` in `pushState`
  examples; `generate-metadata.mdx` explains that HTML-limited bots wait for
  `generateMetadata`; `not-found.mdx`/`forbidden.mdx`/`unauthorized.mdx` file conventions
  warn that the file ships with every route under its segment;
  `migrating/app-router-migration.mdx` notes `router.push()`/`replace()` don't return a
  Promise; `08-turbopack.mdx` adds a `v16.4.0` row for `import.meta.glob` `base` keys.

### Earlier 16.x releases

From `01-app/02-guides/upgrading/version-16.mdx`, the release-notes blog posts and
API pages' "Version History" tables:

- **16.0 (breaking):** minimum Node.js `20.9.0` and TypeScript `5.1.0`; Turbopack is
  the default bundler for `next dev` and `next build` (opt out with `--webpack`);
  `turbopack` config moved from `experimental` to top level. Request-time APIs are
  async only — `await params`, `await searchParams`, `await cookies()`,
  `await headers()`, `await draftMode()`. `middleware.ts` is deprecated and renamed
  `proxy.ts`. `cacheComponents` became a top-level stable option (replacing
  `experimental.dynamicIO` / `experimental.useCache` / `experimental.ppr`).
  `revalidateTag(tag)` needs a second `cacheLife` profile argument; new `updateTag()`
  and `refresh()`. Removed: AMP, `next lint` (use ESLint or Biome directly),
  `serverRuntimeConfig`/`publicRuntimeConfig`, `unstable_rootParams`. Parallel route
  slots need an explicit `default.js`. `next/image` defaults changed
  (`minimumCacheTTL` 4 hours, `qualities` `[75]`, `16` removed from `imageSizes`,
  `maximumRedirects` 3, local IPs blocked unless `dangerouslyAllowLocalIP`; local
  `src` with query strings needs `images.localPatterns`); `images.domains` and
  `next/legacy/image` deprecated. React 19.2.
- **16.1:** Turbopack file-system caching for `next dev`, experimental bundle
  analyzer, `next dev --inspect`.
- **16.2:** `unstable_catchError()` and the `unstable_retry` prop for `error.tsx`,
  `transitionTypes` prop on `next/link`, `next start --inspect`.
- **16.3:** Instant Navigations (Partial Prefetching via `partialPrefetching`, the
  `instant` route segment export), `catchError` and the `error.js` `retry` prop
  became stable, `next/root-params` and `io()` added, `agentRules` config,
  TypeScript 7 type checking, lower dev memory.
- **16.4:** Cache Components recommended for every app and on by default in
  `create-next-app` (App Router); `ensureStatic` route segment config;
  `next upgrade --agent`, `experimental.agentUpgrade` and `experimental.agentFeedback`;
  React 19.3; smaller Turbopack disk cache and production bundles.

## Search tips

- Pages use site URLs in links: `/docs/app/api-reference/functions/cookies` is
  `content/01-app/api-reference/04-functions/cookies.mdx` (folders carry `NN-`
  ordering prefixes; `index.mdx` is the folder's own page).
- **Cache Components** is the name of the current caching/rendering model
  (`cacheComponents: true`, `'use cache'`, `cacheLife`, `cacheTag`). Questions about
  older `fetch` caching, `export const revalidate`/`dynamic`, or `unstable_cache`
  belong to "caching without Cache Components".
- **Partial Prerendering (PPR)** = a static shell plus streamed dynamic parts; there
  is no separate `ppr` flag any more. **Partial Prefetching** is a different thing
  (what `<Link>` prefetches).
- **Proxy** = what was called **Middleware** (`proxy.ts`).
- **Request-time APIs** = `cookies()`, `headers()`, `searchParams`, `draftMode()`
  (older pages and codemods call them "Dynamic APIs").
- **Server Function** = any `'use server'` function; a **Server Action** is a
  Server Function used as a form action or passed to a Client Component.
- **Route Handler** = an App Router `route.ts` endpoint; **API Routes** are the
  Pages Router equivalent (`pages/api/`).
- Code blocks have `filename="..."` and `switcher` attributes; most examples exist
  in both TypeScript and JavaScript.
- Next.js's own definitions: `content/01-app/04-glossary.mdx`.
