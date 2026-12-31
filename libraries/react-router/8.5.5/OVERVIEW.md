# React Router 8.5.5 — overview

The official React Router documentation at tag `react-router@8.5.5` (2026-12-16).

React Router has three **modes**, and most pages say which ones they apply to: *framework* (Vite plugin, `app/routes.ts`, route
modules), *data* (`createBrowserRouter`, loaders) and *declarative* (`<BrowserRouter>`, no loaders). Read `content/start/modes.md`
first and then use only the pages for the mode of your app.

## Layout

- `content/start/framework/`, `start/data/`, `start/declarative/` — the main guides, one folder per mode.
- `content/how-to/` — single tasks (error boundaries, forms, middleware, file routes). `content/explanation/` — how things work.
- `content/api-reference/` — `components/`, `hooks/`, `data-routers/`, `framework-conventions/`, `utils/` and more.
- `content/tutorials/`, `content/upgrading/`, `content/release-notes/v8-releases.md` (8.0.0 to 8.5.5).

## Where to look for…

| Task | File (in `content/`) |
|---|---|
| Which mode do I use? | `start/modes.md` |
| Define routes, nested routes, `:id` params | `start/framework/routing.md`, `start/data/routing.md`, `start/declarative/routing.md` |
| Links, active links, moving by code | `start/framework/navigating.md`, `api-reference/components/Link.md`, `NavLink.md` |
| Load data | `start/framework/data-loading.md`, `start/data/data-loading.md` |
| Change data (actions, forms) | `start/framework/actions.md`, `start/data/actions.md` |
| Everything a route file can export | `start/framework/route-module.md` |
| Read params and search params | `api-reference/hooks/useParams.md`, `useSearchParams.md`, `start/declarative/url-values.md` |
| Show a loading state | `start/framework/pending-ui.md` |
| Errors and 404 | `how-to/error-boundary.md`, `how-to/status.md` |
| Redirect | `api-reference/utils/redirect.md` |
| File-based routes | `how-to/file-route-conventions.md` |
| App without a server | `how-to/spa.md` |
| Upgrade from v7 | `upgrading/v7.md` |

## Version notes

- v8.0.0 removed the package `react-router-dom`: import from `react-router`, and DOM-only parts from `react-router/dom`.
- v8 needs Node.js 22.22 or later and React 19.2.7 or later. Framework mode also needs Vite 7 or later.
- In `meta`, use `loaderData`. The old `data` field is gone.

## Search tips

- Name the mode in the question ("data mode loader"). `Route.LoaderArgs` types belong to framework mode only.
