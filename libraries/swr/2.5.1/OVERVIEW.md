# SWR 2.5.1 — overview

The official documentation of SWR, Vercel's React hooks for data fetching, for version **2.5.1**, from the `vercel/swr-site`
repository (English pages), with the release notes of 2.5.0 and 2.5.1.

## Layout

- `content/*.md` — guides: data fetching, revalidation, mutation, pagination, Suspense, Next.js, TypeScript and others.
- `content/api-reference/api.md` — parameters, return values and every option with its default.
- `content/advanced/` — cache, how state changes over time, performance, React Native, devtools.
- `content/examples/` — six complete examples. `content/release-notes/` — 2.5.0, 2.5.1, and `blog/` with the 1.0 and 2.0 posts.

## Where to look for…

| Task | File |
|---|---|
| First steps | `content/getting-started.md` |
| Why data loads again on focus, on a timer, on reconnect | `content/revalidation.md` |
| Option names and defaults | `content/api-reference/api.md` |
| Set a fetcher or options for the whole app | `content/global-configuration.md` |
| Change data, optimistic updates | `content/mutation.md`, `content/examples/optimistic-ui.md` |
| Skip a request until something is known | `content/conditional-fetching.md` |
| Pages and infinite loading | `content/pagination.md` |
| `isLoading` or `isValidating` | `content/advanced/understanding.md` |
| Next.js, Server Components, `cacheData` | `content/with-nextjs.md` |
| Errors and retries | `content/error-handling.md` |
| Clear the cache, `unload` | `content/advanced/cache.md` |

## Version notes

- 2.5.0 added `unload()` and the experimental `cacheData` option of `SWRConfig` for data preloaded in Server Components.
- `content/pagination.md` still has a note about versions before 0.3.0. It is the source's own old text.

## Search tips

- SWR says "revalidate" for loading again, "mutate" for changing cached data, and "key" for the first argument.
