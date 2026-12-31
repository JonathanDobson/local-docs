# React Router v8 release notes (8.0.0 to 8.5.5)

## v8.5.5

Date: 2026-12-16

### Patch Changes

- `react-router` - Align lazy route discovery manifest responses with document route discovery behavior ([#15937](https://github.com/remix-run/react-router/pull/15937))
- `react-router` - Fix effects that depend on `fetcher.data` not running when another update renders before the router's transition commits ([#15756](https://github.com/remix-run/react-router/pull/15756))
- `react-router` - Align optional segments in route definitions with the existing optional segment limit in `matchPath` ([#15939](https://github.com/remix-run/react-router/pull/15939))
- `react-router` - Apply `<Links crossOrigin>` to the stylesheet preload/prefetch links added during client-side navigations and by `<Link prefetch>` so the browser can reuse them instead of fetching the stylesheets twice ([#15927](https://github.com/remix-run/react-router/pull/15927))
  - A `crossOrigin` on an individual link descriptor still takes precedence
  - This also applies to the prefetch links `<PrefetchPageLinks>` renders for a route's `links`, unless `<PrefetchPageLinks crossOrigin>` is specified
- `react-router` - Improve handling of invalid sessions in in-memory session storage ([#15940](https://github.com/remix-run/react-router/pull/15940))
- `react-router` - Reject redirect and navigation targets that begin with three or more slashes, or with a backslash after the first two slashes ([#15932](https://github.com/remix-run/react-router/pull/15932))
  - Protocol-relative destinations must be exactly `//` followed by a host, as before. `//example.com/path` still works when passed explicitly
  - Scheme-prefixed destinations with extra slashes, such as `https:///example.com/path`, are rejected as external navigations
- `@react-router/architect` - Don't return expired sessions from `createArcTableSessionStorage` when the `ttl` attribute is set ([#15886](https://github.com/remix-run/react-router/pull/15886))
  - DynamoDB deletes expired items lazily and reads still return them until then, so `getSession` now treats an item whose TTL has passed as missing, matching the memory and file session storages
- `@react-router/architect` - Improve handling of invalid sessions in Architect table session storage ([#15940](https://github.com/remix-run/react-router/pull/15940))
- `@react-router/dev` - Bump `@remix-run/node-fetch-server` dependency ([#15920](https://github.com/remix-run/react-router/pull/15920))
- `@react-router/express` - Align `X-Forwarded-Proto` handling with the dev server ([#15934](https://github.com/remix-run/react-router/pull/15934))
  - With `trust proxy` enabled, only `http` or `https` is used for `request.url`. Other values fall back to the connection's protocol
- `@react-router/node` - Replace invalid file-session IDs with fresh sessions so subsequent commits persist their data, and reject non-string IDs before filesystem access ([#15793](https://github.com/remix-run/react-router/pull/15793))
- `@react-router/node` - Bump `@remix-run/node-fetch-server` dependency ([#15920](https://github.com/remix-run/react-router/pull/15920))
- `@react-router/serve` - Bump `@remix-run/node-fetch-server` dependency ([#15920](https://github.com/remix-run/react-router/pull/15920))

### Unstable Changes

⚠️  _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `react-router` - Align RSC manifest responses with document route discovery behavior ([#15937](https://github.com/remix-run/react-router/pull/15937))
  - Include top-level routes when sending all route patches, so RSC Data Mode apps with multiple top-level routes receive every route
- `react-router` - Fix `future.unstable_routePatternMatching` not matching route paths that start with an optional segment (e.g. `:lang?/categories`) ([#15711](https://github.com/remix-run/react-router/pull/15711))
- `react-router` - Ignore the `rsc-action-id` header on `GET` and `HEAD` requests in `unstable_routeRSCServerRequest` so a document URL always responds with HTML instead of the RSC payload ([#15936](https://github.com/remix-run/react-router/pull/15936))
- `react-router` - Treat `.data` as part of the path in RSC requests so `/route.data` only matches a `route.data` route instead of running the `route` route without the middleware exported from its lazy route module ([#15936](https://github.com/remix-run/react-router/pull/15936))
- `react-router` - Don't render a server `ErrorBoundary` or `Layout` in RSC route discovery patches, since patched routes aren't matched and their middleware doesn't run ([#15936](https://github.com/remix-run/react-router/pull/15936))
  - Patches still include the early `errorElement` when the route's `ErrorBoundary` and `Layout` are client components
  - A route's server error UI renders when the route is matched, after its middleware
- `react-router` - Sanitize errors passed to a server `ErrorBoundary` in RSC production builds, matching the errors client `ErrorBoundary` components receive ([#15936](https://github.com/remix-run/react-router/pull/15936))
  - An `Error` is replaced with a generic `Error("Unexpected Server Error")` without a stack when `NODE_ENV` is `production`
  - Route error responses keep their `status`, `statusText` and `data`, and the original `Error` inside internal error responses is sanitized the same way
  - `onError` still receives the original error
- `react-router` - Don't render the server `ErrorBoundary`, `HydrateFallback` or `Layout` of RSC routes below the boundary rendering an error, since an ancestor's middleware may have thrown before their middleware ran ([#15936](https://github.com/remix-run/react-router/pull/15936))
  - Client `ErrorBoundary` and `HydrateFallback` components are still included for those routes when the route has no `Layout` or a client `Layout`

**Full Changelog**: [`v8.5.4...v8.5.5`](https://github.com/remix-run/react-router/compare/react-router@8.5.4...react-router@8.5.5)

## v8.5.4

Date: 2026-12-09

### What's Changed

#### Setting Response Headers and Status in RSC (unstable)

RSC Server Functions don't return a `Response`, so until now there was no way to set a cookie or a 4xx status from one without redirecting. This release adds two unstable APIs for RSC Data and RSC Framework modes: `unstable_responseHeaders()` and `unstable_responseStatus()`. They set the headers and status on the response React Router creates for the request, which also carries the revalidated UI.

```tsx
"use server";

import {
  unstable_responseHeaders,
  unstable_responseStatus,
} from "react-router";
import { themeCookie } from "./cookies.server.ts";

export async function setTheme(formData: FormData) {
  let theme = formData.get("theme");
  if (typeof theme !== "string") {
    unstable_responseStatus(400);
    return { error: "Theme is required" };
  }
  unstable_responseHeaders().append(
    "Set-Cookie",
    await themeCookie.serialize(theme),
  );
}
```

Both APIs also work in loaders, actions, resource routes, and middleware (before calling `next()`). They don't apply to a fresh `Response` that middleware returns or throws, and they can't set headers React Router manages, such as `Content-Type` and `Location`. See [Setting Response Headers and Status](https://reactrouter.com/how-to/react-server-components#setting-response-headers-and-status) for the full rules.

### Patch Changes

- `react-router` - Throw the documented error when an absolute child route path shares only a string prefix with its parent path (i.e. `/users` nested under `/user`) instead of silently matching it at `/user/s` ([#15863](https://github.com/remix-run/react-router/pull/15863))
  - When the parent routes have no optional segments, an absolute child path with optional segments now throws the same error when none of its variants fits its parent path (i.e. `/not/users/:id?` nested under `/users`), instead of being silently discarded
- `react-router` - Don't rethrow a route's initial server loader error from a later `serverLoader()` call when `clientLoader.hydrate` is `true` ([#15865](https://github.com/remix-run/react-router/pull/15865))
- `react-router` - Pass fetcher submissions to `shouldRevalidate` through consecutive redirects, as navigations already do ([#15866](https://github.com/remix-run/react-router/pull/15866))
  - When a `fetcher.submit` action redirects to a location whose loader or revalidating fetcher redirects again, `shouldRevalidate` on the next location now receives the fetcher's `formMethod`/`formData`
  - A 307/308 redirect from a loader after a `<Form>` or fetcher submission redirect no longer re-submits that submission to the redirect target; it loads the target with a `GET`
- `react-router` - Fix navigations stuck in a `loading` state with an `Expected fetcher` error after a fetcher redirect ([#15870](https://github.com/remix-run/react-router/pull/15870))
  - When a fetcher action or loader redirects and the same fetcher key is loaded or submitted again before that redirect navigation completes, the redirect no longer marks the new call's fetcher as done, and later navigations no longer reject with `Expected fetcher: <key>`
  - When a fetcher's loader redirects during `router.revalidate()`/`useRevalidator().revalidate()`, the redirect navigation now completes instead of staying in `loading` forever
- `react-router` - Stop a navigation interrupted while awaiting `getContext`, so it no longer commits after the newer navigation or leaves `navigation.state` stuck at `"loading"` ([#15718](https://github.com/remix-run/react-router/pull/15718))
- `react-router` - Fix `<Link mask>` and `navigate(to, { mask })` writing a different URL to the address bar than the link's `href` when using a `basename` or a relative mask ([#15875](https://github.com/remix-run/react-router/pull/15875))
  - Relative masks resolve from the root, the same way as the `href`, and the `basename` is prepended before the URL is written to history
  - A same-origin absolute mask URL (i.e. `http://localhost/app/images/1`) is trimmed to its path, search and hash, without the `basename` if it already has one, instead of becoming `/http:/localhost/...`; navigating with a cross-origin mask throws
  - An object mask (i.e. `{ pathname: "/images/2" }`) no longer inherits the current mask's search and hash in `navigate()`, matching the `href` `<Link>` renders and how `to` resolves
  - `useLocation().mask` no longer includes the `basename` after a back/forward navigation to a masked history entry
  - A search- or hash-only mask without a current mask now writes the root URL (i.e. `/app?image=2`), matching the `href` it renders, instead of keeping the current pathname
- `react-router` - Reload the page when a manifest mismatch target only differs by its hash ([#15840](https://github.com/remix-run/react-router/pull/15840))
  - Fetcher discovery on a URL with a hash previously assigned `location.href` to the current document, which only moved the fragment and left the old build in place
- `react-router` - Align `createMemoryHistory().createURL()` with browser and static history URL creation ([#15836](https://github.com/remix-run/react-router/pull/15836))
  - Treat leading `//` and `\\` as path separators instead of a protocol-relative host, so data routers in memory environments build loader/action request URLs with the expected pathname
  - Encode trailing spaces at the end of the supplied URL instead of trimming them
- `react-router` - Remove a route's `loaderData` when its middleware throws after `next()` ([#15865](https://github.com/remix-run/react-router/pull/15865))
- `react-router` - Use filenames for file fields in `text/plain` form submissions ([#15854](https://github.com/remix-run/react-router/pull/15854))
- `react-router` - Preserve falsy `location.state` values in `createBrowserHistory()` and `createHashHistory()` ([#15821](https://github.com/remix-run/react-router/pull/15821))
  - Use nullish coalescing when reading `history.state.usr` so falsy values (`false`, `0`, `""`, `NaN`) are not coerced to `null` across `<BrowserRouter>`, `<HashRouter>`, `createBrowserRouter()`, `createHashRouter()`, and `<HydratedRouter>`
- `react-router` - Revalidate all selected loaders when the page URL contains a stale `_routes` parameter ([#15849](https://github.com/remix-run/react-router/pull/15849))
  - Fixes a missing loader result after submitting a form or fetcher following a middleware redirect
- `react-router` - Fix unmatched navigations crashing when multiple top-level routes have no root layout route ([#15650](https://github.com/remix-run/react-router/pull/15650))
  - Preserve the synthetic 404 match when synchronizing route elements so unmatched navigations and revalidations reach the default error boundary
- `react-router` - Skip revalidation after an action throws `data()` with a 4xx/5xx status, matching actions that throw or return a `Response` and exposing the status as `actionStatus` to `shouldRevalidate` ([#15837](https://github.com/remix-run/react-router/pull/15837))
- `@react-router/dev` - Don't watch files in the `reactRouter` Vite plugin's child compiler during `vite preview` and prerendering, which previously watched the build output and slowed down large prerenders ([#15539](https://github.com/remix-run/react-router/pull/15539))
- `@react-router/dev` - Pick up edited `.env` values when the Vite dev server restarts, which previously kept the old values because they had already been written to `process.env` ([#15859](https://github.com/remix-run/react-router/pull/15859))
  - Prerendering now loads the `.env` files for the build's `--mode` only, instead of also filling in values from `.env.production`
- `@react-router/dev` - Skip type generation during `vite preview` in Framework and RSC Framework modes, and during prerendering in Framework Mode ([#15856](https://github.com/remix-run/react-router/pull/15856))
- `@react-router/dev` - Avoid broken route chunks when exported function or class declarations are shared by multiple route exports ([#15336](https://github.com/remix-run/react-router/pull/15336))
- `@react-router/express` - Fix request URL ports behind Express proxies by using the port from `X-Forwarded-Host` when Express trusts the connection. The proxy must include any non-default public port in `X-Forwarded-Host` so that the request URL matches the action origin. ([#15760](https://github.com/remix-run/react-router/pull/15760))
- `@react-router/fs-routes` - Keep ordinary filenames that end in `_index`, such as `search_index.tsx`, from being treated as index routes ([#15879](https://github.com/remix-run/react-router/pull/15879))

### Unstable Changes

⚠️ _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `react-router` - Reload the document when an RSC server function returns a rerender from a different client version ([#15342](https://github.com/remix-run/react-router/pull/15342))
- `react-router` - Fix an "Element type is invalid" error in RSC when loader data pushes a client route `Component`, `ErrorBoundary` or `HydrateFallback` past React Flight's row size limit ([#15664](https://github.com/remix-run/react-router/pull/15664))
- `react-router` - Align RSC Server Function error behavior with route actions ([#15893](https://github.com/remix-run/react-router/pull/15893))
- `react-router` - Skip rendering an RSC route's server `Component` when the route has a `loader`, has no `clientLoader`, holds an error, and has no entry in `loaderData` ([#15391](https://github.com/remix-run/react-router/pull/15391))
  - The client renders the applicable error boundary instead, so this avoids a wasted server render and a secondary error passed to `onError`
- `react-router` - Keep earlier HMR updates and newly discovered routes in RSC Framework Mode when another HMR update arrives before a navigation ([#15895](https://github.com/remix-run/react-router/pull/15895))
- `react-router` - Fix RSC requests failing with `TypeError: immutable` when middleware returns a Flight response from `fetch()` ([#15729](https://github.com/remix-run/react-router/pull/15729))
- `react-router` - Don't render the server Component of a route without a `loader` that holds an error in RSC Framework and RSC Data modes, such as when its middleware throws ([#15865](https://github.com/remix-run/react-router/pull/15865))
  - The route fetches its element on a later navigation that matches it
- `react-router` - Add `unstable_responseHeaders()` and `unstable_responseStatus()` for setting the response headers and status from RSC server functions, loaders, actions, resource routes, and middleware ([#15729](https://github.com/remix-run/react-router/pull/15729))
  - Server functions can set cookies without redirecting, and return a 4xx status when a submission fails
  - Header calls are applied to the response React Router creates for the route, so middleware sees them after `next()`, and `Set-Cookie` headers are always appended
  - A fresh `Response`, `data()`, or redirect that middleware returns or throws, before or after `next()`, doesn't get the headers unless middleware copies them from the response `next()` returns, while error responses React Router renders do
  - The status replaces the one React Router would use for the route's response, except for redirects, errors, and responses middleware returns or throws
  - Headers React Router manages, such as `Content-Type` and `Location`, can't be set, and both APIs throw once the response has been created
  - `unstable_getRequest()` now also works in RSC resource routes
- `react-router` - Fix a tab freeze on React 19.3 when a server component throws `redirect()` inside a `<Suspense>` boundary during a client-side navigation in RSC Framework and RSC Data modes ([#15884](https://github.com/remix-run/react-router/pull/15884))
- `@react-router/dev` - Fix generated route IDs in RSC Framework Mode to match Framework Mode, so `useRouteLoaderData` and `unstable_useRoute` can find routes by ID ([#15593](https://github.com/remix-run/react-router/pull/15593))
- `@react-router/dev` - Reload the page in RSC Framework Mode when HMR adds or removes a route's `clientLoader`, `clientAction` or `clientMiddleware`, instead of continuing without it ([#15895](https://github.com/remix-run/react-router/pull/15895))
- `@react-router/serve` - Fix `react-router-serve` exiting at startup for an API-only (`ssr: "unstable_api-only"`) build whose `routeDiscovery` config sets `mode: "lazy"` without a `manifestPath` ([#15841](https://github.com/remix-run/react-router/pull/15841))

**Full Changelog**: [`v8.5.3...v8.5.4`](https://github.com/remix-run/react-router/compare/react-router@8.5.3...react-router@8.5.4)

## v8.5.3

Date: 2026-11-24

### Patch Changes

- `react-router` - Forward all `NavigateOptions` from `<RouterProvider>`'s `navigator.push()` and `navigator.replace()` to `router.navigate()` ([#15781](https://github.com/remix-run/react-router/pull/15781))
  - Options such as `mask`, `defaultShouldRevalidate`, `flushSync`, and `viewTransition` now reach the router from `<Link>`, `useNavigate()`, and `useSearchParams()` inside descendant `<Routes>` in Data and Framework modes
- `react-router` - Prevent fetcher action revalidation from completing a navigation with stale route matches while lazy route discovery is pending ([#15731](https://github.com/remix-run/react-router/pull/15731))
- `react-router` - Fix a circular type error when arrow function route components access `matches` from `Route.ComponentProps` ([#15163](https://github.com/remix-run/react-router/pull/15163))
  - Use the current route's `loaderData` type directly so TypeScript can resolve `matches` without evaluating the component's own props again
- `react-router` - Fix `useBlocker` blocking a second time when the destination route updates search params in a mount effect ([#15538](https://github.com/remix-run/react-router/pull/15538))
- `react-router` - Read `encType` and `formEncType` case-insensitively in `<Form>` and `useSubmit` ([#15776](https://github.com/remix-run/react-router/pull/15776))
  - Submit `Multipart/Form-Data` as `multipart/form-data`
- `react-router` - Restore the router location of a masked hash history entry on back and forward navigation ([#15771](https://github.com/remix-run/react-router/pull/15771))
- `react-router` - Prevent `<HydratedRouter>` from re-rendering the previous route during navigation ([#15823](https://github.com/remix-run/react-router/pull/15823))
  - Avoid a loop with `<Navigate state={...} replace>` that could exceed Safari's limit on `history.replaceState()` calls
- `react-router` - Keep the current route's `actionData` while a submission to another route is loading ([#15716](https://github.com/remix-run/react-router/pull/15716))
- `react-router` - Reject excessively large optional route path combinations in `matchPath`. Each pattern may contain up to 12 optional (`?`) markers. ([#15827](https://github.com/remix-run/react-router/pull/15827))
- `react-router` - Let the browser handle clicks on links with a `download` attribute ([#15815](https://github.com/remix-run/react-router/pull/15815))
  - Apply this behavior to `<Link download>` and custom links built with `useLinkClickHandler`
- `react-router` - Suppress nonce hydration warnings when using `<ServerRouter nonce>` ([#15721](https://github.com/remix-run/react-router/pull/15721))
  - Cover critical CSS and HTML link descriptors rendered by `<Links>`
  - Cover developer scripts rendered by the default root error boundary and hydrate fallback
- `react-router` - Fix blocked back/forward navigations in a memory router landing on the wrong history entry when the requested delta goes past the first or last entry ([#15779](https://github.com/remix-run/react-router/pull/15779))
- `react-router` - Preserve `caseSensitive` on client routes in Framework Mode and `createRoutesStub()` ([#15808](https://github.com/remix-run/react-router/pull/15808))
  - Forward `route.caseSensitive` in `createClientRoutes()` so client hydration, client-side navigation, lazy route discovery, and HMR match `createServerRoutes()` and `createStaticHandlerDataRoutes()`
  - Forward `route.caseSensitive` in `createRoutesStub()`
- `react-router` - Preserve loader data for the current routes when a background fetcher finishes during a navigation ([#15806](https://github.com/remix-run/react-router/pull/15806))
  - Keep layout content visible when the navigation reuses that data
- `react-router` - Discard invalid persisted scroll positions so new positions can be saved when the page is hidden ([#15794](https://github.com/remix-run/react-router/pull/15794))
- `react-router` - Fix `session.unset()` to remove both regular and flashed values for the given key ([#15811](https://github.com/remix-run/react-router/pull/15811))
  - Accept flash-only keys in typed sessions
- `react-router` - Keep `NavLink` inactive in the prerendered Framework SPA fallback and set its active state from the browser URL after hydration ([#15818](https://github.com/remix-run/react-router/pull/15818))
- `react-router` - Handle leading double slashes in static router `encodeLocation()` ([#15805](https://github.com/remix-run/react-router/pull/15805))
  - Prevent `TypeError: Invalid URL` during SSR in `<ServerRouter>`, `<StaticRouterProvider>`, and `<StaticRouter>`, including when rendering query-only or hash-only `<NavLink>` destinations on double-slash request URLs
- `react-router` - Fix unhandled single-fetch stream completion rejections while preserving errors for callers awaiting completion or deferred values ([#15765](https://github.com/remix-run/react-router/pull/15765))
- `react-router` - Treat session cookies with an invalid payload shape as empty sessions ([#15809](https://github.com/remix-run/react-router/pull/15809))
  - Pass only nonempty string session IDs to storage adapters
  - Accept only non-array objects as data for cookie-backed sessions
- `@react-router/architect` - Preserve binary response bodies and text byte order marks in `sendReactRouterResponse` ([#15814](https://github.com/remix-run/react-router/pull/15814))
  - Preserve binary bodies even when their content type is absent from `binaryTypes`
  - Preserve a leading byte order mark in text bodies
- `@react-router/dev` - Keep the dev server running when a route has an invalid export with `ssr: false` and `prerender` ([#15591](https://github.com/remix-run/react-router/pull/15591))
  - Report the invalid export as a Vite error
- `@react-router/dev` - Allow `.server` imports in Vitest tests that run in Node with the default middleware-mode server ([#15563](https://github.com/remix-run/react-router/pull/15563))
  - Continue checking `.server` imports in Browser Mode and when the test runner's Vite server listens, such as single-project runs with `--ui` or `--api`
- `@react-router/dev` - Fix a circular type error when arrow function route components access `matches` ([#15163](https://github.com/remix-run/react-router/pull/15163))
  - Generate the current route's entry in `Matches` with `loaderData` directly to avoid a circular reference to the route module
- `@react-router/dev` - Allow web workers to import JSX modules, including components that use hooks, during development ([#15635](https://github.com/remix-run/react-router/pull/15635))

### Unstable Changes

⚠️ _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `react-router` - Report RSC loader, action, and middleware errors through `unstable_matchRSCServerRequest`'s `onError` handler ([#15598](https://github.com/remix-run/react-router/pull/15598))
  - Log request errors with `console.error` by default unless the request was aborted
  - Report middleware errors that occur after a form action consumes the request body
  - Avoid duplicate logging when rendering the default error boundary during SSR in RSC Data and RSC Framework modes
- `react-router` - Avoid false 404s in RSC Framework and RSC Data modes when navigating while eager route discovery is still streaming route definitions ([#15801](https://github.com/remix-run/react-router/pull/15801))
- `react-router` - Improve handling of invalid requests in RSC Framework and RSC Data modes ([#15828](https://github.com/remix-run/react-router/pull/15828))

**Full Changelog**: [`v8.5.2...v8.5.3`](https://github.com/remix-run/react-router/compare/react-router@8.5.2...react-router@8.5.3)

## v8.5.2

Date: 2026-11-18

### Patch Changes

- `react-router` - Keep navigation metadata consistent after a submission action throws an error ([#15621](https://github.com/remix-run/react-router/pull/15621))
  - Use the committed history action for loader `dataStrategy` navigation types and loading navigation history actions
- `react-router` - Cancel the discarded response body for `HEAD` requests, so a resource route streaming a file no longer leaks its file descriptor ([#15634](https://github.com/remix-run/react-router/pull/15634))
  - Keep observing nested deferred promise rejections after cancelling a data response so they cannot crash the server
- `react-router` - Preserve streamed `<Suspense>` boundaries during hydration in development ([#15382](https://github.com/remix-run/react-router/pull/15382))
  - Wrap the critical CSS reset in `React.startTransition` to prevent React 19 from silently discarding the server HTML and rendering the boundary on the client
- `react-router` - Fix submissions to root form actions containing search parameters or a hash when a `basename` is configured ([#15725](https://github.com/remix-run/react-router/pull/15725))
- `react-router` - Fix `href()` to throw for `null` required parameters and omit `null` splat parameters without a trailing slash, matching the behavior for `undefined` and the defined types ([#15754](https://github.com/remix-run/react-router/pull/15754))
- `react-router` - Fix generated `MetaArgs.matches` types to stop at the current route instead of appending an unknown, possibly undefined tail ([#15697](https://github.com/remix-run/react-router/pull/15697))
- `react-router` - Improve path generation and URL validation across `href()`, `generatePath()`, links, forms, fetchers, and redirects ([#15785](https://github.com/remix-run/react-router/pull/15785))
- `react-router` - Stop `redirect()`, `redirectDocument()` and `replace()` from setting `status: 302` on the `ResponseInit` passed to them ([#15753](https://github.com/remix-run/react-router/pull/15753))
  - Later responses created from the same init object no longer get status 302, and a frozen init no longer throws
- `react-router` - Clear an `<Await>` render error when it receives a new `resolve` value, so the error element no longer stays on screen after navigating to a route whose data renders fine ([#15695](https://github.com/remix-run/react-router/pull/15695))
- `react-router` - Run `clientMiddleware` during RSC client navigations and preserve it when route components update via HMR ([#15763](https://github.com/remix-run/react-router/pull/15763))
- `react-router` - Handle `HEAD` resource responses consistently in RSC Framework and RSC Data modes ([#15783](https://github.com/remix-run/react-router/pull/15783))
- `react-router` - Fix initial rendering of RSC routes with a `clientLoader` and no `HydrateFallback` ([#15763](https://github.com/remix-run/react-router/pull/15763))
- `react-router` - Fix `<ScrollRestoration>` throwing an uncaught error before hydration when `sessionStorage` is unavailable ([#15566](https://github.com/remix-run/react-router/pull/15566))
  - The inline restore script already logged the storage error, but its cleanup call accessed `sessionStorage` again and threw (e.g. Chrome with "Block all cookies", sandboxed cross-origin iframes)
  - The error is still logged with `console.error`; only the second, uncaught throw is removed
- `react-router` - Fix `useBlocker` leaving behind a stale blocker that keeps blocking navigation after its component is hidden and shown again with `<Activity>`, or after the router is recreated ([#15710](https://github.com/remix-run/react-router/pull/15710))
- `@react-router/architect` - Fix the request URL when the `Host` header is an IPv6 address (e.g., `[::1]:3333`), which made `new URL()` throw ([#15660](https://github.com/remix-run/react-router/pull/15660))
- `@react-router/architect` - Fix `sendReactRouterResponse` throwing `TypeError: immutable` when a `fetch()` response sets cookies ([#15714](https://github.com/remix-run/react-router/pull/15714))
- `@react-router/cloudflare` - Improve handling of invalid sessions in Workers KV session storage ([#15772](https://github.com/remix-run/react-router/pull/15772))
- `@react-router/dev` - Cache client route chunk analysis using normalized route paths and disable dependency optimization in the child compiler, including explicitly included dependencies ([#15329](https://github.com/remix-run/react-router/pull/15329))
- `@react-router/dev` - Serialize concurrent type generation to prevent filesystem races between `react-router dev` and `react-router typegen` ([#15293](https://github.com/remix-run/react-router/pull/15293))
  - Report a timeout with cleanup instructions if the typegen lock cannot be acquired within 30 seconds
- `@react-router/dev` - Pass route component props to exports declared with export specifiers ([#15544](https://github.com/remix-run/react-router/pull/15544))
  - Pass props such as `loaderData` and `params` to `default`, `ErrorBoundary`, and `HydrateFallback` exports
  - Support re-exports such as `export { default } from "./component"` and local aliases such as `export { Page as default }`
- `@react-router/dev` - Improve handling of prerendered redirect destinations in Framework Mode and unstable RSC Framework Mode ([#15786](https://github.com/remix-run/react-router/pull/15786))
- `@react-router/dev` - Declare an empty source map for the placeholder chunk of a route export that can't be split, so Rollup no longer warns that `react-router:split-route-modules` dropped the source map ([#15520](https://github.com/remix-run/react-router/pull/15520))
- `@react-router/dev` - Preserve RSC client middleware when route components update via HMR ([#15763](https://github.com/remix-run/react-router/pull/15763))
- `@react-router/dev` - Fix RSC Framework Mode builds failing with "Vite RSC assets manifest not found" when using `@vitejs/plugin-rsc` 0.5.36 or later ([#15672](https://github.com/remix-run/react-router/pull/15672))
  - Preserve client version checks when the client build uses `write: false`
- `@react-router/dev` - Avoid adding `isbot` to dependencies when `ssr: false` ([#15668](https://github.com/remix-run/react-router/pull/15668))
- `@react-router/node` - Keep handling errors from a cancelled Node stream until it closes, so a `HEAD` request for a file that fails to open no longer crashes the process ([#15634](https://github.com/remix-run/react-router/pull/15634))
- `@react-router/node` - Release the reader acquired by `readableStreamToString` when consumption finishes or fails ([#15592](https://github.com/remix-run/react-router/pull/15592))
  - Allow callers to acquire a reader again afterward
- `create-react-router` - Allow project scaffolding to complete when `git add` or the initial `git commit` fails ([#15737](https://github.com/remix-run/react-router/pull/15737))
- `create-react-router` - Derive the generated package name from the project directory basename ([#15698](https://github.com/remix-run/react-router/pull/15698))
  - Handle absolute paths, trailing separators, and paths entered at the directory prompt

**Full Changelog**: [`v8.5.1...v8.5.2`](https://github.com/remix-run/react-router/compare/react-router@8.5.1...react-router@8.5.2)

## v8.5.1

Date: 2026-10-27

### What's Changed

#### `<Await unstable_promise>`

In Data and Framework modes, including their unstable RSC variants, client components can opt into React's `use()` API with `<Await unstable_promise>`. This keeps support for render-prop children, `useAsyncValue`, and `useAsyncError` while accepting promise-like values without modifying the source promise.

> **Warning:** The `unstable_promise` prop is unstable and may change in minor or patch releases.

```tsx
import { Suspense } from "react";
import { Await } from "react-router";

<Suspense fallback={<p>Loading reviews...</p>}>
  <Await
    unstable_promise={reviewsPromise}
    errorElement={<p>Could not load reviews</p>}
  >
    {(reviews) => <Reviews items={reviews} />}
  </Await>
</Suspense>;
```

Pass exactly one of `resolve` or `unstable_promise`; the existing `resolve` API remains supported. With `unstable_promise`, `errorElement` handles promise rejections, while errors thrown when rendering children bubble to the nearest React error boundary.

Streamed promises are also tracked during decoding so settled server content stays visible during hydration updates when using either `<Await>` API or `React.use()` directly.

### Patch Changes

- `react-router` - Fix `URIError: URI malformed` when an `ssr: false` dev server receives a URL path with a malformed percent-encoding ([#15649](https://github.com/remix-run/react-router/pull/15649))
- `react-router` - Bound server route manifest processing for paths with expensive route expansion ([#15703](https://github.com/remix-run/react-router/pull/15703))
  - Fall back to initial route discovery during server rendering and RSC document/data requests
  - Account for the number and depth of candidate branches when using regex matching
- `react-router` - Encode commas within paths sent to the lazy route discovery manifest endpoint so routes with commas in their paths are discovered correctly ([#15640](https://github.com/remix-run/react-router/pull/15640))
- `react-router` - Fix fetcher revalidation errors bubbling to the root error boundary instead of the nearest boundary above the route that owns the fetcher ([#15676](https://github.com/remix-run/react-router/pull/15676))
- `react-router` - Avoid duplicate history entries when posting a `<Form>` to the current URL with an encoded `action` ([#15679](https://github.com/remix-run/react-router/pull/15679))
  - Replace the current history entry when the `action` contains characters that get percent-encoded, such as spaces or non-ASCII characters
- `react-router` - Fix an unhandled promise rejection when the browser skips a `viewTransition` navigation, for example in a hidden tab ([#15582](https://github.com/remix-run/react-router/pull/15582))
- `react-router` - Bubble rejected `lazy.Component` imports on loader-less routes to the nearest error boundary ([#15658](https://github.com/remix-run/react-router/pull/15658))
  - Render the error boundary instead of a blank page
- `react-router` - Preserve pending fetcher mutation revalidation when an older navigation or background reload completes to prevent stale loader data ([#15686](https://github.com/remix-run/react-router/pull/15686))
  - Keep newer fetcher loads cancellable and preserve them when earlier revalidations finish or abort, preventing older responses from overwriting fresh fetcher data
- `react-router` - Retry rejected `lazy` route imports instead of caching failures permanently ([#15689](https://github.com/remix-run/react-router/pull/15689))
- `react-router` - Revalidate loader data when a fetcher action redirect is not followed ([#15557](https://github.com/remix-run/react-router/pull/15557))
  - Revalidate when an action redirect is ignored because a newer navigation started or the fetcher unmounted while the action was running
  - Include shared parent loaders when another navigation completed while the action was running
  - Continue to respect `shouldRevalidate`
  - Return fetchers to `idle` when a revalidation completes a pending navigation started by another fetcher's redirect
- `react-router` - Avoid adding an incompatible `document.startViewTransition()` overload to the global `Document` type ([#15680](https://github.com/remix-run/react-router/pull/15680))
  - Allow transition results to be assigned to the DOM `ViewTransition` type
- `react-router` - Skip `deleteData` in `destroySession` when the session has no ID ([#15639](https://github.com/remix-run/react-router/pull/15639))
  - Avoid failures when destroying a session without a cookie on storage that rejects an empty key
- `react-router` - Surface the host's 404 response when a SPA fallback route has no prerendered data ([#15646](https://github.com/remix-run/react-router/pull/15646))
  - Request single-fetch `.data` files for hydrating routes with a server `loader` in an `ssr: false` app with a `prerender` config
  - Avoid the internal "No result found for routeId" error for non-prerendered parameterized paths served via the SPA fallback
- `react-router` - Improve turbo-stream decoding validation and object property handling ([18e1fbd](https://github.com/remix-run/react-router/commit/18e1fbd))
- `@react-router/architect` - Preserve binary request bodies in the Architect adapter ([#15652](https://github.com/remix-run/react-router/pull/15652))
  - Avoid decoding base64-encoded bodies to UTF-8 strings for content types other than `multipart/form-data`
- `@react-router/dev` - Use resolved Vite environment output directories when reading and writing build artifacts ([#15480](https://github.com/remix-run/react-router/pull/15480))
  - Finalize server-bundle manifest paths after asynchronous Vite configuration hooks complete
  - Preserve output-directory overrides applied when creating a Vite build environment
- `@react-router/dev` - Run prerendering after other Vite plugins finish their application build hooks ([#15481](https://github.com/remix-run/react-router/pull/15481))
  - Close React Router's build resources when another plugin's application build hook fails during `react-router build`
- `@react-router/serve` - Avoid writing a blank line to stderr when the server shuts down successfully ([#15641](https://github.com/remix-run/react-router/pull/15641))
- `create-react-router` - Fix package manager command execution on Windows by handling `.cmd` shims properly ([#15565](https://github.com/remix-run/react-router/pull/15565))

### Unstable Changes

⚠️ _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `react-router` - Add an opt-in `<Await unstable_promise={promise}>` implementation based on React's `use()` API ([#15678](https://github.com/remix-run/react-router/pull/15678))
  - Use `React.use` instead of React Router's internal promise tracking
  - Accept promise-like values and retain `errorElement`, `useAsyncValue`, and `useAsyncError` support
  - Handle only promise rejections with `errorElement` when using `unstable_promise`, allowing child render errors to bubble to the nearest React error boundary
  - Track streamed promises during decoding so settled server content stays visible during hydration updates with either Await API or direct `React.use()`
- `react-router` - Fix `URIError: URI malformed` when an API-only (`ssr: "unstable_api-only"`) server receives a URL path with a malformed percent-encoding ([#15649](https://github.com/remix-run/react-router/pull/15649))
- `react-router` - Fix duplicate headers when throwing a redirect from an RSC server function ([#15667](https://github.com/remix-run/react-router/pull/15667))

**Full Changelog**: [`v8.5.0...v8.5.1`](https://github.com/remix-run/react-router/compare/react-router@8.5.0...react-router@8.5.1)

## v8.5.0

Date: 2026-10-19

### What's Changed

#### View Transition Deprecations

React Router's view transition APIs are now marked deprecated in favor of React's [`<ViewTransition>`](https://react.dev/reference/react/ViewTransition) component, available in React 19.3+. The existing APIs will continue to work for the duration of React Router v8 and will be removed in v9.

To use `<ViewTransition>`, wrap it around an `<Outlet>` in a persistent layout:

```tsx
import { ViewTransition } from "react";
import { Outlet } from "react-router";

export default function Layout() {
  return (
    <ViewTransition>
      <Outlet />
    </ViewTransition>
  );
}
```

When migrating, remove the `viewTransition` props/options and replace `useViewTransitionState`, `NavLink`'s `isTransitioning`, and `.transitioning` styles with React's View Transition classes. Note using `<ViewTransition>` requires React transitions be enabled, so do not set `useTransitions={false}` on your router component. See the [migration guide](https://reactrouter.com/how-to/view-transitions) for examples and compatibility considerations.

#### API-only Mode (unstable)

Framework Mode can now serve static HTML while retaining a runtime server for loaders, actions, revalidation, and lazy route discovery. This allows you to deploy your static HTML files to a CDN on one origin while having them hit server loader/actions on a runtime server potentially on another origin.

Enable API-only Mode in `react-router.config.ts`:

```ts
import type { Config } from "@react-router/dev/config";

export default {
  ssr: "unstable_api-only",
  // Optionally serve complete HTML for selected paths:
  prerender: ["/", "/about"],
} satisfies Config;
```

If you are running your API server on a separate origin, set `unstable_apiServerOrigin` in your config to route API calls to the proper origin (and ensure you configure CORS and `allowedActionOrigins` appropriately). See [Rendering Strategies](https://reactrouter.com/start/framework/rendering#api-only-mode-unstable) for deployment details.

#### Custom Fetch and Request Metadata (unstable)

In Framework Mode, pass `unstable_fetch` to `<HydratedRouter>` in `app/entry.client.tsx` to customize JavaScript-issued server data and route discovery requests:

```tsx
import { hydrateRoot } from "react-dom/client";
import { HydratedRouter, type unstable_RouterFetch } from "react-router/dom";

const customFetch: unstable_RouterFetch = (request, context) => {
  let headers = new Headers(request.headers);
  headers.set("X-App-Request-Type", context.type);
  return fetch(request, { headers });
};

hydrateRoot(document, <HydratedRouter unstable_fetch={customFetch} />);
```

The callback receives a constructed `Request` and context identifying initialization, navigation, fetcher, revalidation, or manifest requests. Navigation-initiated data requests also include `navigationType` (`"PUSH"`, `"REPLACE"`, or `"POP"`). Data Mode data strategies receive equivalent metadata through `unstable_initiator` and `unstable_navigationType`. See [Custom Fetch](https://reactrouter.com/how-to/custom-fetch) and [Data Strategy](https://reactrouter.com/how-to/data-strategy#request-metadata-unstable) for more information.

#### Application-Controlled Route Discovery (unstable)

In Framework Mode, enable `future.unstable_customRouteDiscovery` to discover selected destinations or complete the running client's route manifest:

```ts
import type { Config } from "@react-router/dev/config";

export default {
  future: { unstable_customRouteDiscovery: true },
} satisfies Config;
```

Custom discovery is optional: enabling the flag preserves automatic route discovery and built-in manifest-mismatch recovery unless you provide a custom `onManifestMismatch` handler. You do not need to call `unstable_useRouteDiscovery` to retain this behavior.

```tsx
import { Outlet, unstable_useRouteDiscovery } from "react-router";

function Layout() {
  unstable_useRouteDiscovery({
    async onManifestMismatch(event) {
      await event.loadAllRoutes();
    },
  });
  return <Outlet />;
}
```

The hook exposes `discoverRoutes(paths)`, `loadAllRoutes()`, and a shared `state` (`"partial"`, `"loading"`, or `"complete"`). Discovery loads route metadata without navigating, running loaders/actions, or prefetching route modules. With lazy discovery, custom mismatch handlers can load the running client's full manifest or let the pending operation cancel while preserving the current screen and data. See [Application-Controlled Route Discovery](https://reactrouter.com/how-to/route-discovery) for cancellation and recovery details.

### Minor Changes

- `react-router` - Deprecate React Router's view transition APIs in favor of React's `<ViewTransition>` component, available in React 19.3 and later ([#15493](https://github.com/remix-run/react-router/pull/15493))
  - Deprecate the `viewTransition` props/options, `useViewTransitionState`, and `NavLink`'s `isTransitioning` render prop and `transitioning` class
  - Preserve existing behavior, including support for older React versions
  - See the [migration guide](https://reactrouter.com/how-to/view-transitions) for a navigation example and compatibility considerations

### Patch Changes

- `react-router` - Declare `@types/react` and `@types/react-dom` as optional peer dependencies so the shipped type definitions resolve React types under strict (non-hoisted) node_modules layouts ([#15528](https://github.com/remix-run/react-router/pull/15528))
- `react-router` - Render the `HydrateFallback` of a route discovered through `patchRoutesOnNavigation` during initial hydration ([#15537](https://github.com/remix-run/react-router/pull/15537))
  - Routes discovered during initial hydration are now exposed in `state.matches` while their loaders run, so `<RouterProvider>` renders down to the discovered route's `HydrateFallback` instead of rendering nothing
- `react-router` - Fix router state recovery when updates occur before `RouterProvider` subscribes, including when other subscribers are already attached, and report current client errors once without replaying server errors during hydration ([#15637](https://github.com/remix-run/react-router/pull/15637))
- `react-router` - Fix `matchPath` not treating a static segment as optional when it contains characters outside `[\w-]` ([#15425](https://github.com/remix-run/react-router/pull/15425))
- `react-router` - Stop revalidating a fetcher after `fetcher.reset()`, so its cleared data no longer comes back on the next revalidation ([#15633](https://github.com/remix-run/react-router/pull/15633))
- `@react-router/dev` - Fix critical CSS collection in dev registering server-only route imports as client dependencies, which triggered dependency re-optimization and full page reloads ([#15595](https://github.com/remix-run/react-router/pull/15595))
- `@react-router/dev` - Fix intermittent `Prerender: Request failed for ... connect ECONNREFUSED` errors during prerendering ([#15325](https://github.com/remix-run/react-router/pull/15325))
  - Send requests to the address the Vite preview server bound to
  - Avoid re-resolving `localhost` for each request, which could select a different address family (`127.0.0.1` vs `::1`)
- `@react-router/express` - Fix the request URL losing its port when the `Host` or `X-Forwarded-Host` header is an IPv6 address (e.g., `[::1]:3000`) ([#15559](https://github.com/remix-run/react-router/pull/15559))
- `@react-router/node` - Write file session data to a temporary file and rename it into place so concurrent commits of the same session can no longer corrupt its file ([#15620](https://github.com/remix-run/react-router/pull/15620))
  - Preserve existing session file permissions when replacing the file

### Unstable Changes

⚠️ _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `react-router` - Add an `unstable_fetch` prop to `<HydratedRouter>` to customize JavaScript-issued manifest and server data requests in conventional Framework Mode ([#15586](https://github.com/remix-run/react-router/pull/15586))
  - The function receives the intended request as well as context identifying the type of request
  - Data request context includes `navigationType` (`"PUSH"`, `"REPLACE"`, or `"POP"` for navigation-initiated requests, including reloaded fetchers; `null` otherwise)
    - Data strategies receive equivalent metadata through `unstable_initiator` and `unstable_navigationType`
  - The custom fetch context is a discriminated union, so narrowing `type` to `"navigation"` guarantees a non-null `navigationType`, while other data requests have a `null` `navigationType`
    - Fetchers reloaded after an initialization redirect retain the `"initialization"` type and include their fetcher key
  - Like other router initialization options, the implementation is captured when the singleton router is created and thus subsequent prop changes are ignored
  - Browser-managed data prefetches from `<Link prefetch>` use native `<link rel="prefetch">` elements and do not call the custom implementation
  - Use the callback for custom fetch options, custom headers, safe request retries, or response header inspection
  - Return response bodies unchanged so React Router can decode its manifest and Turbo Stream data protocols
- `react-router` - Support API-only Framework Mode with runtime server data loading, actions, revalidation, and lazy route discovery ([#15601](https://github.com/remix-run/react-router/pull/15601))
  - Hydrate prerendered pages from build-time data and fetch server loader data when hydrating a SPA fallback
  - Preserve normal loader revalidation and server-action support for eagerly loaded and lazily discovered routes, and honor loader opt-outs when making server data requests
- `@react-router/dev` - Add `unstable_apiServerOrigin` to configure the origin for API-only loader, action, and route discovery requests ([#15601](https://github.com/remix-run/react-router/pull/15601))
- `react-router` - Add `unstable_useRouteDiscovery` for application-controlled route discovery in conventional Framework Mode ([#15602](https://github.com/remix-run/react-router/pull/15602))
  - Discover selected destinations or load the running client's full route manifest without loading route modules
  - Compose manifest-mismatch handlers, with shared recovery and cancellation that preserves application state
  - Keep full-manifest failures catchable without rendering error boundaries, whether mismatch handlers use the hook or event's `loadAllRoutes()`
  - Cancel pending revalidation alongside a canceled navigation, retaining existing data and settling interrupted fetchers before restoring Back/Forward history
  - Enable `future.unstable_customRouteDiscovery` to opt in
    - Apps without the flag retain existing discovery behavior
  - Call `event.defaultBehavior()` from a custom mismatch handler to explicitly run built-in recovery
- `@react-router/dev` - Add the `future.unstable_customRouteDiscovery` flag to opt into application-controlled route discovery in conventional Framework Mode ([#15602](https://github.com/remix-run/react-router/pull/15602))
- `react-router` - Return middleware short-circuit responses as-is for document requests in RSC modes, including resource routes, instead of decoding non-RSC bodies as Flight ([#15628](https://github.com/remix-run/react-router/pull/15628))
  - Include server middleware in both eager and lazy RSC route configuration types
  - Preserve HTML rendering for cached Flight responses returned by middleware, and pass through raw responses that replace the result of `next()`
- `react-router` - Fix `<Await>` failing to server render promises decoded from an RSC payload, which caused the Suspense boundary to switch to client rendering ([#15597](https://github.com/remix-run/react-router/pull/15597))
- `react-router` - Fix an RSC server crash when a client aborts a document request while the HTML stream waits for the RSC payload ([#15612](https://github.com/remix-run/react-router/pull/15612))
- `react-router` - Fix the `unstable_useRouterState` documentation example to call the imported alias ([#15535](https://github.com/remix-run/react-router/pull/15535))
- `@react-router/dev` - Fix source maps for route modules in unstable RSC Framework Mode ([#15479](https://github.com/remix-run/react-router/pull/15479))

**Full Changelog**: [`v8.4.0...v8.5.0`](https://github.com/remix-run/react-router/compare/react-router@8.4.0...react-router@8.5.0)

## v8.4.0

Date: 2026-09-15

### What's Changed

#### Reduced Route Component Re-renders

In 8.4.0, we reworked our internal data router contexts to be more granular which will reduce re-renders for components using hooks to access only some router state. For example, your component won't automatically re-render when `navigation.state` transitions to `loading` if it only calls `useLocation`. 4 internal contexts are now used:

- Current location info (`useLocation`, `useSearchParams`, `useMatches`)
- Pending navigation/revalidation info (`useNavigation`, `useRevalidation`)
- Router loader/action data (`useLoaderData`, `useActionData`)
- Fetcher info (`useFetcher`, `useFetchers`)

#### More Efficient Route Matching (unstable)

Data Mode can now opt into a more efficient route matcher powered by `@remix-run/route-pattern`. Synthetic Chromium benchmarks reduced navigation and fetcher completion times by ~19–38% with 100 routes and ~71–88% with 1,000 routes, excluding network latency and React rendering.

Route definitions and path generation APIs such as `generatePath` and `href` continue to use React Router path syntax. Before enabling the flag, call `unstable_preloadRoutePattern()` so applications that do not opt in avoid downloading the new matcher.

This also comes with a new `unstable_validateParams` route field that accepts keyed regular expressions. When a parameter fails validation, matching continues to later routes. Optional parameters that are not present are not validated.

```ts
import { createBrowserRouter } from "react-router";
import { unstable_preloadRoutePattern } from "react-router/route-pattern";

unstable_preloadRoutePattern();

let router = createBrowserRouter(
  [
    {
      path: "/:drink",
      unstable_validateParams: {
        drink: /^(wines|whiskeys|sakes|beers)$/,
      },
    },
    {
      path: "/:food",
      unstable_validateParams: {
        food: /^(meats|veggies|cheeses|sweets)$/,
      },
    },
  ],
  {
    future: {
      unstable_routePatternMatching: true,
    },
  },
);
```

The legacy matching APIs (`matchRoutes`, `matchPath`, and `useMatch`) continue to use the previous regex-based matcher and may produce slightly different results. Use the new `router.match()` API when you need to match with the opted-in router. This API is private and unstable along with the flag, and will stabilize as the first-class matching API when the flag stabilizes.

### Minor Changes

- `react-router` - Deprecate the `createStaticRouter({ branches })` option ([#15297](https://github.com/remix-run/react-router/pull/15297))
  - `createStaticRouter` now caches route branches internally, ignores `branches`, and logs a deprecation warning when the option is provided
  - The deprecated `EntryContext.branches` property remains available for compatibility but is always an empty array

### Patch Changes

- `react-router` - Prevent stale route discovery during manifest version-mismatch recovery ([#15489](https://github.com/remix-run/react-router/pull/15489))
  - Keep concurrent manifest responses pending while a document reload is in progress
  - Report a discovery error when a previous reload failed to resolve a version mismatch instead of loading a stale route or reloading repeatedly
  - Fail pending requests if a document reload does not complete within five seconds or the document is restored from the back-forward cache, allowing subsequent requests to recover
- `react-router` - Preserve lazy route module import errors during SPA navigations instead of replacing them with a missing `dataStrategy` result error ([#15464](https://github.com/remix-run/react-router/pull/15464))
- `react-router` - Switch to more granular internal router contexts to avoid unnecessary route component re-renders when unrelated data router state changes ([#15376](https://github.com/remix-run/react-router/pull/15376))
  - ⚠️ This contains some breaking changes to exported `UNSAFE_` contexts, so please review carefully if you are using those unsafe exports
- `react-router` - Correctly escape streamed RSC redirect locations in meta tag attributes ([#15491](https://github.com/remix-run/react-router/pull/15491))
- `react-router` - Avoid unintended `document.startViewTransition` calls during initial hydration and `router.revalidate()` calls ([#15484](https://github.com/remix-run/react-router/pull/15484))
- `react-router` - Fix `SingleFetchNoResultError` thrown when a fetcher revalidates against a splat route during lazy route discovery ([#15395](https://github.com/remix-run/react-router/pull/15395))
  - Track discovery per fetcher load so revalidation waits for the current load's discovery, even when the fetcher key is reused, while still restarting interrupted loaders after discovery completes
- `react-router` - Preserve the underlying decode failure as the `cause` of the `Unable to decode turbo-stream response` error ([#15450](https://github.com/remix-run/react-router/pull/15450))
- `@react-router/dev` - Fix action submissions behind an HTTPS reverse proxy in `react-router dev` and `vite preview` by using `X-Forwarded-Proto` when constructing `request.url` ([#15466](https://github.com/remix-run/react-router/pull/15466))
  - No React Router configuration is required
  - The URL host continues to come from `Host`, not `X-Forwarded-Host`
  - Configure reverse proxies to overwrite client-supplied `X-Forwarded-Proto` headers
  - Do not expose dev or preview servers publicly
- `@react-router/dev` - Pass development conditions as CLI flags when relaunching the dev process ([#15435](https://github.com/remix-run/react-router/pull/15435))
- `@react-router/dev` - Fix stack trace locations for split route modules when source maps are enabled in the `reactRouter` Vite plugin ([#15440](https://github.com/remix-run/react-router/pull/15440))
- `@react-router/node` - Fix a memory leak in `writeReadableStreamToWritable` and `writeAsyncIterableToWritable` that retained memory for the lifetime of a long-running stream ([#15500](https://github.com/remix-run/react-router/pull/15500))
  - Preserve error handling when a producer closes the destination while reading the next chunk

### Unstable Changes

⚠️ _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `react-router` - Add a Data Mode `future.unstable_routePatternMatching` flag for more efficient route matching powered by `@remix-run/route-pattern` ([#15298](https://github.com/remix-run/react-router/pull/15298))
  - Add an `unstable_validateParams` route field to reject invalid parameter values and continue matching
- `react-router` - Document access control requirements for RSC Server Functions ([#15490](https://github.com/remix-run/react-router/pull/15490))
  - Treat every Server Function as a public endpoint that must perform all of its own access control checks
  - Recommend route actions when access control should be provided by route middleware

**Full Changelog**: [`v8.3.1...v8.4.0`](https://github.com/remix-run/react-router/compare/react-router@8.3.1...react-router@8.4.0)

## v8.3.1

Date: 2026-08-27

### Patch Changes

- `react-router` - Fix `Expected fetcher: <key>` error thrown on navigation when a fetcher is aborted during its post-action revalidation ([#15365](https://github.com/remix-run/react-router/pull/15365))
- `react-router` - Fix lazy route discovery caching a path as discovered when the triggering navigation was aborted after the manifest response settled but before the route tree was patched, which permanently (for the session) shadowed the real route behind a catch-all or produced 404s on every subsequent visit ([#15399](https://github.com/remix-run/react-router/pull/15399))
- `react-router` - Improve route matching performance for long paths ([#15417](https://github.com/remix-run/react-router/pull/15417))
- `react-router` - Improve validation of action request origins ([#15419](https://github.com/remix-run/react-router/pull/15419))
- `react-router` - Fix `<ScrollRestoration>` leaving `history.scrollRestoration` set to `"auto"` after a bfcache restore, which let the browser restore scroll on subsequent history traversals before the destination route had rendered ([#15397](https://github.com/remix-run/react-router/pull/15397))
- `react-router` - Properly respect the `relative` option in `useSubmit`/`fetcher.submit` when resolivng the `action` path ([#15400](https://github.com/remix-run/react-router/pull/15400))
- `react-router` - Add additional URL validation on client side navigations/redirects ([#15445](https://github.com/remix-run/react-router/pull/15445))
- `@react-router/dev` - Bump `@remix-run/node-fetch-server` dependency ([#15447](https://github.com/remix-run/react-router/pull/15447))
- `@react-router/dev` - Generate JavaScript entry files at package build time so `react-router reveal --no-typescript` does not require Prettier at runtime ([#15373](https://github.com/remix-run/react-router/pull/15373))
  - Deprecate the `--no-typescript` flag ahead of its removal in React Router v9
- `@react-router/node` - Bump `@remix-run/node-fetch-server` dependency ([#15447](https://github.com/remix-run/react-router/pull/15447))
- `@react-router/node` - fix: Prevent client disconnects during streaming from crashing the Node process ([#15324](https://github.com/remix-run/react-router/pull/15324))
- `@react-router/serve` - Bump `@remix-run/node-fetch-server` dependency ([#15447](https://github.com/remix-run/react-router/pull/15447))
- `@react-router/serve` - Serve `/.well-known/*` files from the client build directory. Express 5's static middleware ignores every dot-segment path by default, so RFC 8615 well-known URIs — ACME challenges, Android's `assetlinks.json`, Apple's `apple-app-site-association` — fell through to the request handler and came back as app-rendered HTML instead of the static file. Other dotfiles remain hidden. ([#15340](https://github.com/remix-run/react-router/pull/15340))

**Full Changelog**: [`v8.3.0...v8.3.1`](https://github.com/remix-run/react-router/compare/react-router@8.3.0...react-router@8.3.1)

## v8.3.0

Date: 2026-07-22

### What's Changed

#### RSC Entry Updates

This release includes several updates for unstable RSC apps that use custom entry files. Apps using the default RSC Framework entries do not need any changes.

If you maintain custom RSC entries, review the generated unstable change notes for the new client version, subresource integrity, and CSP nonce wiring. Custom `entry.rsc.tsx` files should pass the generated client version to `unstable_matchRSCServerRequest`, and custom `entry.ssr.tsx` files may need to pass the generated import map integrity data and request nonce through React's HTML renderer.

### Minor Changes

- `@react-router/dev` - Restart `react-router dev` with `--conditions=development` when not already configured ([#15291](https://github.com/remix-run/react-router/pull/15291))

### Patch Changes

- `react-router` - Encode path params in `href`/`generatePath` per RFC 3986 path-segment rules instead of `encodeURIComponent` ([#15310](https://github.com/remix-run/react-router/pull/15310))
  - Characters that are valid literally in a path segment (`$ & + , ; = : @` — RFC 3986 `pchar`) are no longer percent-encoded, so values like a semver build `1.0.0+1` interpolate unchanged instead of becoming `1.0.0%2B1`
  - Structural/unsafe characters (`/ ? # %`, whitespace, non-ASCII) are still escaped exactly as before
- `react-router` - Use `crypto.randomUUID()` for `createMemorySessionStorage` session ids ([#15302](https://github.com/remix-run/react-router/pull/15302))
  - `createMemorySessionStorage` is only intended for local development and testing - sessions are lost when the server restarts
- `react-router` - Fix `NavLink` not applying its `pending` state when `to` has a trailing slash ([#15300](https://github.com/remix-run/react-router/pull/15300))
- `@react-router/architect` - Allow `typescript@7` to be used ([#15317](https://github.com/remix-run/react-router/pull/15317))
- `@react-router/cloudflare` - Allow `typescript@7` to be used ([#15317](https://github.com/remix-run/react-router/pull/15317))
- `@react-router/dev` - Allow `typescript@7` to be used ([#15317](https://github.com/remix-run/react-router/pull/15317))
- `@react-router/express` - Allow `typescript@7` to be used ([#15317](https://github.com/remix-run/react-router/pull/15317))
- `@react-router/fs-routes` - Allow `typescript@7` to be used ([#15317](https://github.com/remix-run/react-router/pull/15317))
- `@react-router/node` - Allow `typescript@7` to be used ([#15317](https://github.com/remix-run/react-router/pull/15317))
- `@react-router/remix-routes-option-adapter` - Allow `typescript@7` to be used ([#15317](https://github.com/remix-run/react-router/pull/15317))

### Unstable Changes

⚠️ _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `react-router` - Preserve RSC route component metadata so routes with a `clientLoader` can skip unnecessary server requests once their components have rendered while still fetching missing server-rendered elements ([#15323](https://github.com/remix-run/react-router/pull/15323))
- `react-router` - Harden RSC CSRF code paths ([#15311](https://github.com/remix-run/react-router/pull/15311))
- `react-router` - Fix server crash (`TypeError: Invalid state: Unable to enqueue`) when a request is aborted while the RSC HTML stream has a pending flush ([#15286](https://github.com/remix-run/react-router/pull/15286))
  - Handle cancellation of the `injectRSCPayload` readable side, clear the pending flush, and cancel the underlying RSC payload stream
- `react-router` - Detect stale RSC clients during lazy route discovery and reload the destination document ([#15318](https://github.com/remix-run/react-router/pull/15318))

  #### Migration

  Apps using the default RSC Framework entry do not need to make any changes. Apps with a custom `entry.rsc.tsx` should import the generated client version and pass it to `unstable_matchRSCServerRequest`:

  ```tsx
  import clientVersion from "virtual:react-router/unstable_rsc/client-version";

  return unstable_matchRSCServerRequest({
    // ...
    clientVersion,
  });
  ```

- `react-router` - Add CSP nonce support to RSC document rendering ([#15320](https://github.com/remix-run/react-router/pull/15320))
  - Add `nonce` options to `unstable_routeRSCServerRequest` and `unstable_RSCStaticRouter`
  - Forward the nonce to the HTML renderer and apply it to injected RSC payload scripts and nonce-aware framework components

  To adopt nonce-based CSP, update your `entry.ssr.tsx` (run `react-router reveal entry.ssr` first in RSC Framework Mode) to generate a fresh nonce for each request. Pass it to `routeRSCServerRequest`, spread the `renderHTML` options into React's HTML renderer, pass `options.nonce` to `RSCStaticRouter`, and use the same nonce in the `Content-Security-Policy` response header:

  ```tsx
  const nonce = crypto.randomUUID();
  const response = await routeRSCServerRequest({
    request,
    serverResponse,
    createFromReadableStream,
    nonce,
    async renderHTML(getPayload, options) {
      const payload = getPayload();
      return renderHTMLToReadableStream(
        <RSCStaticRouter getPayload={getPayload} nonce={options.nonce} />,
        {
          ...options,
          bootstrapScriptContent,
          formState: await payload.formState,
          signal: request.signal,
        },
      );
    },
  });
  response.headers.set(
    "Content-Security-Policy",
    `script-src 'self' 'nonce-${nonce}'`,
  );
  ```

- `@react-router/dev` - Add `unstable_rsc/client-version` client build version virtual module ([#15318](https://github.com/remix-run/react-router/pull/15318))

- `@react-router/dev` - Support the `subResourceIntegrity` config option in RSC Framework Mode ([#15321](https://github.com/remix-run/react-router/pull/15321))

  #### Migration guide

  No changes are required when using the default RSC SSR entry. If you maintain a custom `app/entry.ssr.tsx`, import the new virtual module and pass its hashes to React's `importMap` render option:

  ```diff
  +import subResourceIntegrity from "virtual:react-router/unstable_rsc/subresource-integrity";

  return renderToReadableStream(<RSCStaticRouter getPayload={getPayload} />, {
    ...options,
    bootstrapScriptContent,
    formState,
  + importMap: subResourceIntegrity
  +   ? { integrity: subResourceIntegrity }
  +   : undefined,
    signal: request.signal,
  });
  ```

**Full Changelog**: [`v8.2.0...v8.3.0`](https://github.com/remix-run/react-router/compare/react-router@8.2.0...react-router@8.3.0)

## v8.2.0

Date: 2026-07-08

### What's Changed

#### Web Streams Default Server Entry

Non-Node runtime Framework Mode apps no longer need a custom `entry.server.tsx` file using React's `renderToReadableStream` API. Apps with `@react-router/{node,express,serve}` dependencies will continue to default to `renderToPipeableStream`, while non-Node apps default to `renderToReadableStream`.

Because Web Streams are stable in Node 22+, Node apps can also opt-into the Web Streams default entry with the new `future.unstable_enableNodeReadableStream` flag:

```ts filename=react-router.config.ts
import type { Config } from "@react-router/dev/config";

export default {
  future: {
    unstable_enableNodeReadableStream: true,
  },
} satisfies Config;
```

This flag has no effect if you have a custom `entry.server.tsx` keep using their custom entry file. It only applies to the default entry used if one doesn't exist.

Node apps opting-into the Web Streams API _might_ even see a small performance boost because React Router already uses Web Streams internally, so this avoids additional conversions between Web/Node streams. If you see perf changes one way or another upon adopting this flag, please let us know!

### Minor Changes

- `@react-router/dev` - Add a Web Streams default server entry for non-Node Framework mode apps ([#15290](https://github.com/remix-run/react-router/pull/15290))
  - Apps using `@react-router/node`, `@react-router/express`, or `@react-router/serve` continue to use the `renderToPipeableStream` default server entry
  - Apps without those Node server adapter dependencies use a `renderToReadableStream` default server entry
  - Non-Node apps with their own `entry.server.tsx` may be able to remove it in favor of the default if it is not doing anything custom
- `@react-router/dev` - Detect `nub` as a supported package manager when installing framework dependencies ([#15276](https://github.com/remix-run/react-router/pull/15276))
- `create-react-router` - Detect `nub` as a supported package manager when creating new projects ([#15276](https://github.com/remix-run/react-router/pull/15276))

### Patch Changes

- `react-router` - Fix `href()` to properly stringify and URL-encode param values, matching `generatePath()` ([#15277](https://github.com/remix-run/react-router/pull/15277))
  - splat params preserve path separators while encoding each segment individually
- `react-router` - Fix dynamic param extraction for routes with optional static segments ([#15200](https://github.com/remix-run/react-router/pull/15200))
  - When a route path contains optional static segments (e.g. `/school?/user/:id`), the internal regex's incorrectly shifted parameter indices resulting in incorrect parameter extraction
  - Consecutive optional static segments (e.g. `/one?/two?`) were only partially handled
- `react-router` - Preserve navigation blocker state through a revalidation ([#15246](https://github.com/remix-run/react-router/pull/15246))
- `react-router` - Fix route ranking for dynamic parameters with static extension suffixes ([#15273](https://github.com/remix-run/react-router/pull/15273))
  - These were not being detected as dynamic param segments and instead got incorrectly scored higher as a static segment
  - This meant they could potentially tie truly static routes like `/sitemap.xml` and outrank them based on definition order
  - These are now correctly identified as dynamic parameter segments and scored correctly
- `react-router` - Use ReactFormState types instead of unknown ([#15263](https://github.com/remix-run/react-router/pull/15263))
- `@react-router/dev` - Detect user `rolldownOptions` config in Vite 8+ ([#15278](https://github.com/remix-run/react-router/pull/15278))

### Unstable Changes

⚠️ _[Unstable features](https://reactrouter.com/community/api-development-strategy#unstable-flags) are not recommended for production use_

- `@react-router/dev` - Add the [`future.unstable_enableNodeReadableStream`](https://reactrouter.com/upgrading/future#futureunstable_enablenodereadablestream) flag to opt Node Framework mode apps into using `renderToReadableStream` instead of `renderToPipeableStream` ([#15290](https://github.com/remix-run/react-router/pull/15290))
  - This flag has no effect if you have your own `entry.server.tsx`

**Full Changelog**: [`v8.1.0...v8.2.0`](https://github.com/remix-run/react-router/compare/react-router@8.1.0...react-router@8.2.0)

## v8.1.0

Date: 2026-06-29

### What's Changed

#### Agent Skills Installation via `create-react-router`

`create-react-router` can now setup the React Router [Agent Skill](https://github.com/remix-run/react-router/tree/main/.agents/skills/react-router) in your new project. Interactive shells will issue a prompt on whether to include the skills, and they will be included by default with when running with `--yes` or in non-interactive shells. You can skip the skill addition with the `--no-agent-skills` CLI flag.

#### Observability Metadata

The Instrumentation APIs `info` parameter usually corresponds roughly to the inputs to the thing being instrumented (`handler`, `loader`, etc.). For route level instrumentations such as loaders, this contains useful information like the `pattern` (i.e., `/blog/:slug`) that allows you to report information that is easily aggregated by pattern, instead of having to manually deduce one from the request url.

However, for outer layers such as the `handler` or a router `navigate` call - we can't provide a `pattern` because we haven't yet done any route matching, so it wasn't easy to report at those levels based on a generic route pattern.

The internal instrumentation results now contain relevant metadata in `result.meta` for these outer instrumentation layers. For server `handler` instrumentations, we also expose the `statusCode` of the outgoing HTTP response:

```ts
export const instrumentations = [
  {
    handler(handler) {
      handler.instrument({
        async request(handleRequest) {
          let result = await handleRequest();

          // Available to server `handler`, and router `navigate`/`fetch` instrumentations
          let normalizedUrl = result.meta?.url;
          let routePattern = result.meta?.pattern;
          let routeParams = result.meta?.params;

          // Available to server `handler` only
          let statusCode = result.statusCode;
        },
      });
    },
  },
];
```

Please see the [docs](https://reactrouter.com/how-to/instrumentation#result-metadata) for more information.

### Minor Changes

- `react-router` - Return route metadata from server request, client navigation, and client fetcher instrumentations ([#15235](https://github.com/remix-run/react-router/pull/15235))
  - Adds result metadata after instrumented calls complete, including the URL, matched route pattern, and params
  - Adds known HTTP status codes to server request handler instrumentation results
- `create-react-router` - Add a default-on CLI option to include the official React Router agent skill in generated projects ([#15213](https://github.com/remix-run/react-router/pull/15213))
  - New projects include `.agents/skills/react-router` by default when running with `--yes` or in non-interactive shells
  - Interactive runs prompt to include the skill, defaulting to yes
  - Use `--no-agent-skills` to skip copying the skill

### Patch Changes

- `@react-router/dev` - Fix a regression with the new prerendering plugin where the `react-router.config.ts` `buildEnd` hook would run before prerendering was completed ([#15211](https://github.com/remix-run/react-router/pull/15211))
- `@react-router/dev` - Fixed `react-router typegen` crashes under the Bun runtime when Babel default imports are already unwrapped ([#15214](https://github.com/remix-run/react-router/pull/15214))
- `@react-router/dev` - Replace the deprecated `envFile:false` Vite config with `envDir:false` to eliminate a deprecation warning when using vite@8.1.0+ ([#15230](https://github.com/remix-run/react-router/pull/15230))
- `@react-router/dev` - Only add the `"node"` Vite server condition for Framework mode apps that declare a Node server adapter dependency ([#15242](https://github.com/remix-run/react-router/pull/15242))
  - This prevents non-Node SSR runtimes from resolving Node-specific package exports by default
- `@react-router/serve` - Use Node's built-in networking APIs to find an available port and remove the `get-port` dependency ([#15239](https://github.com/remix-run/react-router/pull/15239))
- `create-react-router` - Use Node's built-in utilities for CLI argument parsing, ANSI-stripping, and child process execution to remove the `arg`, `strip-ansi`, and `execa` dependencies ([#15231](https://github.com/remix-run/react-router/pull/15231))

**Full Changelog**: [`v8.0.1...v8.1.0`](https://github.com/remix-run/react-router/compare/react-router@8.0.1...react-router@8.1.0)

## v8.0.1

Date: 2026-06-18

### Patch Changes

- `react-router` - Remove the obsolete `AppLoadContext` type export accidentally left over from v7 now that middleware is always enabled and server request context is provided through `RouterContextProvider`. ([#15207](https://github.com/remix-run/react-router/pull/15207))

**Full Changelog**: [`v8.0.0...v8.0.1`](https://github.com/remix-run/react-router/compare/react-router@8.0.0...react-router@8.0.1)

## v8.0.0

Date: 2026-06-17

### What's Changed

React Router v8 is here!

We introduced a new [Open Governance](https://remix.run/blog/rr-governance) model last year and this marks the first major release on our new planned yearly major release cadence. We chose the June timeframe this year to align with the EOL timeframe for Node 20. Node 22 is [scheduled](https://nodejs.org/en/about/previous-releases) to reach EOL in the May 2027 timeframe so we'll be aiming for a v9 release around the same time next year.

Our [API Development Strategy](https://reactrouter.com/community/api-development-strategy) aims to make major releases relatively boring by introducing breaking changes ahead of time behind [Future Flags](https://reactrouter.com/upgrading/v7). If you've adopted all active future flags in v7, then from a React Router API surface you're in good shape for v8. All `future.v8_*` flags have been removed (or lifted to a top-level config) and their behaviors are now the default.

#### Baseline Support

React Router v8 updates the following minimum supported versions:

- Node 22.22.0+
  - Starting with v8, React Router will officially support all Active LTS node versions and only the **latest** minor branch of Maintenance LTS versions
  - This better allows us to bump minimum Maintenance LTS versions to account for newly released security patches
  - It also allows us to more quickly and easily adopt new Active LTS features backported to Maintenance LTS lines
  - Upgraded minimum Maintenance LTS versions will be done in React Router minor releases
- React 19.2.7+
- Vite 7+

To modernize the library, React Router is now published as an ESM-only module and tsconfig `target`/`lib` fields have been updated to ES2022 across the board

#### Adopted Future Flag Behavior

The following v8 future flags have been removed and their behaviors are now the default:

- `future.v8_trailingSlashAwareDataRequests`
- `future.v8_passThroughRequests`
- `future.v8_middleware`
- `future.v8_viteEnvironmentApi`
- `future.v8_splitRouteModules` has been moved to a to a top-level `splitRouteModules` config option and is enabled by default

#### Removed `react-router-dom`

In v7, we collapsed the DOM APIs into `react-router/dom`, but to ease the v6->v7 upgrade we continued re-exporting everything through `react-router-dom`. We have now dropped `react-router-dom`, so if you didn't get around to swapping your imports in v7, you will need to swap them to `react-router` and `react-router/dom` for v8.

#### Removed deprecated `meta` `data` fields

The `data` fields passed to route module `meta` functions were deprecated in v7 and are remove din v8. Use `loaderData` instead of `data` on `MetaArgs` and each item in `MetaArgs.matches`.

#### Cloudflare Vite Plugin

The React Router Cloudflare dev proxy (`@react-router/dev/vite/cloudflare`) has been removed in v8. Cloudflare projects should use [`@cloudflare/vite-plugin`](https://developers.cloudflare.com/workers/vite-plugin/) instead.

#### `@react-router/architect` `useRequestContextDomainName`

The `@react-router/architect` `createRequestHandler` `useRequestContextDomainName` option has been removed as that is now the default behavior in v8.

#### Pre-rendering Flow

In v7 we had a `future.unstable_previewServerPrerendering` flag that would opt you into a new pre-rendering flow using the Vite preview server (leveraging the Vite environment API). Now that the Vite environment API is always available on our new Vite 7+ baseline, we dropped this flag and the preview server flow has replaced our old pre-rendering implementation. It _should_ be a non-breaking change but if you see issues, please let us know!

### Major Changes

- `react-router` - Update minimum Node version to 22.22.0 ([#14928](https://github.com/remix-run/react-router/pull/14928))
- `react-router` - Update minimum React version to 19.2.7 ([#15062](https://github.com/remix-run/react-router/pull/15062))
- `react-router` - Remove the `future.v8_trailingSlashAwareDataRequests` flag ([#15100](https://github.com/remix-run/react-router/pull/15100))
  - Trailing slash-aware data request URLs are now the default behavior.
- `react-router` - Remove `future.v8_passThroughRequests` flag - the raw incoming `request` is now always passed through to `loader`/`action`. Use `url` for the normalized URL without React Router-specific implementation details (`.data` suffixes, `index`/`_routes` search params). ([#15079](https://github.com/remix-run/react-router/pull/15079))
- `react-router` - Remove `future.v8_middleware` flag — middleware is always enabled in v8 ([#15078](https://github.com/remix-run/react-router/pull/15078))
  - The `future.v8_middleware` flag has been removed; middleware is now always enabled
  - The `context` parameter passed to `loader`, `action`, and `middleware` functions is always a `RouterContextProvider` instance
  - `getLoadContext` functions in custom servers must return a `RouterContextProvider` — returning a plain object is no longer supported
  - The `MiddlewareEnabled` type (previously exported as `UNSAFE_MiddlewareEnabled`) has been removed since the conditional it gated is now unconditional
  - The `Future` module augmentation pattern (`interface Future { v8_middleware: true }`) is no longer needed to type `context` in Data Mode
- `react-router` - Remove `future.v8_passThroughRequests` flag - the raw incoming `request` is now always passed through to `loader`/`action`. ([#15079](https://github.com/remix-run/react-router/pull/15079))
- `react-router` - Move `future.v8_splitRouteModules` to a top-level `splitRouteModules` config option and change the default behavior to `true` ([#15086](https://github.com/remix-run/react-router/pull/15086))
  - Set `splitRouteModules: false` to keep route modules in a single chunk
  - Set `splitRouteModules: "enforce"` to require all routes to be splittable
- `@react-router/dev` - Removed the `future.v8_viteEnvironmentApi` flag because the Vite Environment API is always enabled ([#15077](https://github.com/remix-run/react-router/pull/15077))
- `@react-router/dev` - Removed the `future.unstable_previewServerPrerendering` flag and make prerendering with the Vite Environment API the default. ([#15077](https://github.com/remix-run/react-router/pull/15077))
- `react-router` - Update `tsconfig.json` `target`/`lib` from `ES2020 -> ES2022` ([591853e](https://github.com/remix-run/react-router/commit/591853e))
- `react-router` - Switch the published packages in `packages/` to ESM-only. ([#14895](https://github.com/remix-run/react-router/pull/14895)) ([59ebcf1](https://github.com/remix-run/react-router/commit/59ebcf1))
- `react-router` - Remove deprecated `data` parameter in favor of `loaderData` for `meta` APIs (to align with `Route.ComponentProps`) ([#14931](https://github.com/remix-run/react-router/pull/14931))
  - `Route.MetaArgs`, `Route.MetaMatch`, `MetaArgs`, `MetaMatch`, `Route.ComponentProps.matches`, `UIMatch`
- `react-router` - Remove internal `hasErrorBoundary` field added to `router.routes` when using a data router ([#15074](https://github.com/remix-run/react-router/pull/15074))
  - This should not impact user-facing code since this was an internal prop and was computed based on the presence of `ErrorBoundary` or `errorElement` on your route
  - `hasErrorBoundary` is no longer accepted on `RouteObject` (`IndexRouteObject`/`NonIndexRouteObject`), `DataRouteObject`, `<Route>` JSX props, or as a key in `lazy` route definitions.
  - The `MapRoutePropertiesFunction` signature no longer requires returning `hasErrorBoundary`; the router infers it directly.
- `react-router` - Remove `react-router-dom` package ([#15076](https://github.com/remix-run/react-router/pull/15076))
  - In v7 everything DOM-specific was collapsed into `react-router/dom`
    - `react-router-dom` was kept around as a convenience so existing v6 app imports would still work
  - For v8, you will need to swap `react-router-dom` imports:
    - `RouterProvider`/`HydratedRouter` should be imported from `react-router/dom`
    - Everything else should be imported from `react-router`
- `@react-router/architect` - Bump `@architect/functions` to v8 ([#15106](https://github.com/remix-run/react-router/pull/15106))
- `@react-router/architect` - Remove the `useRequestContextDomainName` option from `createRequestHandler` - this is now the default behavior ([#15188](https://github.com/remix-run/react-router/pull/15188))
- `@react-router/dev` - Remove `@react-router/dev/vite/cloudflare` dev proxy export; use `@cloudflare/vite-plugin` instead ([#15077](https://github.com/remix-run/react-router/pull/15077))
  - Drops support for `wrangler@3` as a peer dependency of `@react-router/dev`
- `@react-router/dev` - Require Vite 7+ and make the Vite Environment API build path mandatory ([#15077](https://github.com/remix-run/react-router/pull/15077))
- `@react-router/express` - Bump dependencies ([#15106](https://github.com/remix-run/react-router/pull/15106))
  - Bumped `express` from `^4.19.2` to `^4.22.2`
  - Bumped the `express` peer dependency from `^4.17.1 || ^5` to `^4.22.2 || ^5`
  - Bumped `@types/express` from `^4.17.9` to `^4.17.25`
- `@react-router/node` - Switch from `@mjackson/node-fetch-server` to `@remix-run/node-fetch-server` now that we can directly use ESM-only packages ([#14930](https://github.com/remix-run/react-router/pull/14930))
- `@react-router/serve` - Switch from `@mjackson/node-fetch-server` to `@remix-run/node-fetch-server` now that we can directly use ESM-only packages ([#14930](https://github.com/remix-run/react-router/pull/14930))
- `create-react-router` - Switch from `@remix-run/web-fetch` to native `fetch` internally. ([#14929](https://github.com/remix-run/react-router/pull/14929))
  - This removes the underlying `HTTPS_PROXY` support that `node-fetch` and subsequently `@remix-run/web-fetch` supported

### Minor Changes

- `react-router` - Bump dependencies ([#15080](https://github.com/remix-run/react-router/pull/15080))
  - Bumped `cookie` from `^1.0.1` to `^1.1.1`
  - Bumped `set-cookie-parser` from `^2.6.0` to `^3.1.0`
- `@react-router/cloudflare` - Bump `@cloudflare/workers-types` fromn `^4.20260520.1` to `^4.20260527.1` ([#15106](https://github.com/remix-run/react-router/pull/15106))
- `@react-router/dev` - Bump dependencies ([#15080](https://github.com/remix-run/react-router/pull/15080))
  - Bumped `@babel/core` from `^7.27.7` to `^7.29.7`
  - Bumped `@babel/generator` from `^7.27.5` to `^7.29.7`
  - Bumped `@babel/parser` from `^7.27.7` to `^7.29.7`
  - Bumped `@babel/plugin-syntax-jsx` from `^7.27.1` to `^7.29.7`
  - Bumped `@babel/preset-typescript` from `^7.27.1` to `^7.29.7`
  - Bumped `@babel/traverse` from `^7.27.7` to `^7.29.7`
  - Bumped `@babel/types` from `^7.27.7` to `^7.29.7`
  - Bumped `dedent` from `^1.5.3` to `^1.7.2`
  - Bumped `jsesc` from `3.0.2` to `3.1.0`
  - Bumped `lodash` from `^4.17.21` to `^4.18.1`
  - Bumped `prettier` from `^3.6.2` to `^3.8.3`
  - Bumped `@remix-run/node-fetch-server` from `^0.13.0` to `^0.13.3`
  - Bumped `react-refresh` from `^0.14.0` to `^0.18.0`
  - Bumped `semver` from `^7.3.7` to `^7.8.1`
  - Bumped `tinyglobby` from `^0.2.14` to `^0.2.16`
  - Bumped `valibot` from `^1.2.0` to `^1.4.1`
- `@react-router/dev` - Replace `cookie` and `set-cookie-parser` with `cookie-es` ([#15109](https://github.com/remix-run/react-router/pull/15109))
- `@react-router/dev` - Removed the `vite-node` dependency in favor of Vite's native module runner APIs ([#15104](https://github.com/remix-run/react-router/pull/15104))
- `@react-router/serve` - Bump `express` from `4.21.2` to `5.2.1` ([#15101](https://github.com/remix-run/react-router/issues/15101))
- `create-react-router` - Bump dependencies ([#15080](https://github.com/remix-run/react-router/pull/15080))
  - Bumped `execa` from `5.1.1` to `9.6.1`
  - Bumped `log-update` from `^5.0.1` to `^8.0.0`
  - Bumped `semver` from `^7.3.7` to `^7.8.1`
  - Bumped `sort-package-json` from `^1.55.0` to `^3.6.1`
  - Bumped `strip-ansi` from `^6.0.1` to `^7.2.0`
  - Bumped `tar-fs` from `^2.1.3` to `^3.1.2`

### Patch Changes

- `react-router` - Ensure client middleware errors load lazy route error boundaries before bubbling ([#15086](https://github.com/remix-run/react-router/pull/15086))
- `react-router` - Remove explicit `onSubmit` type override from `SharedFormProps` to fix deprecation warning with `@types/react@19.x` ([#14932](https://github.com/remix-run/react-router/pull/14932)) ([59ebcf1](https://github.com/remix-run/react-router/commit/59ebcf1))
- `react-router` - Update package builds to preserve individual module files in published artifacts. Public APIs and documented import paths are unchanged. ([#15092](https://github.com/remix-run/react-router/pull/15092))
  - Updated package TypeScript configs to support modern module syntax used by the build configuration.
- `react-router` - Migrate package builds from `tsup` to `tsdown`. Published package entry points and public APIs are unchanged. ([#15092](https://github.com/remix-run/react-router/pull/15092))
- `react-router` - Upgrade React Router's TypeScript tooling to TypeScript 6. Runtime behavior and public APIs are unchanged. ([#15092](https://github.com/remix-run/react-router/pull/15092))
- `@react-router/architect` - Bump dependencies ([#15080](https://github.com/remix-run/react-router/pull/15080))
  - Bumped `@types/aws-lambda` from `^8.10.82` to `^8.10.161`
- `@react-router/dev` - Bump dependencies ([#15080](https://github.com/remix-run/react-router/pull/15080))
  - Bumped `@babel/core` from `^7.29.0` to `^7.29.7`
  - Bumped `@babel/generator` from `^7.29.1` to `^7.29.7`
  - Bumped `@babel/parser` from `^7.29.3` to `^7.29.7`
  - Bumped `@babel/plugin-syntax-jsx` from `^7.28.6` to `^7.29.7`
  - Bumped `@babel/preset-typescript` from `^7.28.5` to `^7.29.7`
  - Bumped `@babel/traverse` from `^7.29.0` to `^7.29.7`
  - Bumped `@babel/types` from `^7.29.0` to `^7.29.7`
  - Bumped `babel-dead-code-elimination` from `^1.0.6` to `^1.0.12`
  - Bumped `chokidar` from `^4.0.0` to `^5.0.0`
  - Bumped `es-module-lexer` from `^1.3.1` to `^2.1.0`
  - Bumped `exit-hook` from `2.2.1` to `5.1.0`
  - Bumped `isbot` from `^5.1.11` to `^5.1.40`
  - Bumped `p-map` from `^7.0.3` to `^7.0.4`
  - Bumped `pathe` from `^1.1.2` to `^2.0.3`
  - Bumped `pkg-types` from `^2.3.0` to `^2.3.1`
  - Bumped `react-refresh` from `^0.14.0` to `^0.18.0`
  - Bumped `semver` from `^7.8.0` to `^7.8.1`
  - Bumped `tinyglobby` from `^0.2.14` to `^0.2.16`
  - Bumped `valibot` from `^1.4.0` to `^1.4.1`
- `@react-router/dev` - Fix Windows libuv assertion (`!(handle->flags & UV_HANDLE_CLOSING)` in `src/win/async.c`) during prerendering by using `node:http` instead of `fetch` for internal prerender requests against the Vite preview server ([#15077](https://github.com/remix-run/react-router/pull/15077))
- `@react-router/fs-routes` - Bump dependencies ([#15091](https://github.com/remix-run/react-router/pull/15091))
  - Bumped `minimatch` from `^9.0.0` to `^10.2.5`
- `@react-router/node` - Bump dependencies ([#15106](https://github.com/remix-run/react-router/pull/15106))
  - Bumped `@remix-run/node-fetch-server` from `^0.13.0` to `^0.13.3`
- `@react-router/serve` - Bump dependencies ([#15091](https://github.com/remix-run/react-router/pull/15091))
  - Bumped `@remix-run/node-fetch-server` from `^0.13.0` to `^0.13.3`
  - Bumped `get-port` from `5.1.1` to `7.2.0`

**Full Changelog**: [`v7.18.0...v8.0.0`](https://github.com/remix-run/react-router/compare/react-router@7.18.0...react-router@8.0.0)
