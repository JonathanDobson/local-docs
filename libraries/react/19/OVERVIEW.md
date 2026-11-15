# React 19 (latest stable: 19.3.1)

The official React documentation from react.dev, describing the React 19 line as of
19.3 (newest stable release 19.3.1, 2026-10-14). Taken from `src/content` of
[reactjs/react.dev](https://github.com/reactjs/react.dev) at `main` @46a54e0
(react.dev is not tagged per release; it always documents the current major), plus
GitHub release notes for every stable 19.x release from the React repository
(now `react/react`, formerly `facebook/react`). Content is CC BY 4.0.

## Layout

| Folder | What it holds |
|---|---|
| `content/learn/` | The Learn section: installation and setup, describing the UI, adding interactivity, managing state, escape hatches (refs, effects, custom hooks), TypeScript, editor setup, the tic-tac-toe tutorial. `learn/react-compiler/` covers React Compiler introduction, installation, incremental adoption and debugging. |
| `content/api-reference/react/` | `react` package: every hook (`useState` … `useEffectEvent`, `useActionState`, `useOptimistic`), components (`<Activity>`, `<Fragment>`, `<Suspense>`, `<StrictMode>`, `<Profiler>`, `<ViewTransition>`), APIs (`cache`, `cacheSignal`, `lazy`, `memo`, `startTransition`, `use`, `addTransitionType`, `act`, `captureOwnerStack`), and legacy APIs (`Component`, `forwardRef`, `createElement`, …). |
| `content/api-reference/react-dom/` | `react-dom`: `createPortal`, `flushSync`, `browser`, resource preloading (`preload`, `preinit`, …); `components/` (common props, `<form>`, `<input>`, `<link>`, `<meta>`, `<script>`, `<title>` …); `hooks/` (`useFormStatus`); `client/` (`createRoot`, `hydrateRoot`); `server/` (`renderToPipeableStream`, `renderToReadableStream`, `resume`, …); `static/` (`prerender`, `resumeAndPrerender`, …). |
| `content/api-reference/rsc/` | React Server Components, Server Functions, and the `'use client'` / `'use server'` directives. |
| `content/api-reference/react-compiler/` | Compiler options (`compilationMode`, `target`, `gating`, `logger`, `panicThreshold`), compiling libraries, and the `"use memo"` / `"use no memo"` directives. |
| `content/api-reference/eslint-plugin-react-hooks/` | The plugin and each lint (`rules-of-hooks`, `exhaustive-deps`, `purity`, `refs`, `set-state-in-effect`, `static-components`, …). |
| `content/api-reference/rules/` | The Rules of React (pure components and hooks, rules of hooks). |
| `content/api-reference/dev-tools/` | React Performance Tracks and the experimental `react-devtools-cdt-mcp`. |
| `content/errors/`, `content/warnings/` | Error decoder page and explanations of specific warnings (invalid hook call, unknown prop, `react-test-renderer` deprecation …). |
| `content/blog/` | The full react.dev blog, by date (2020–2026). |
| `content/community/` | Team, conferences, meetups, and `versioning-policy.md`. |
| `content/versions.md` | Release history with links to every 19.x changelog. |
| `content/release-notes/` | GitHub release notes, one file per stable tag (`v19.0.0.md` … `v19.3.1.md`). |

## Where to look for…

- **Starting a new app / installing React** → `learn/installation.md`, `learn/creating-a-react-app.md`, `learn/build-a-react-app-from-scratch.md`, `learn/add-react-to-an-existing-project.md`
- **Mounting an app (`createRoot`) and hydration** → `api-reference/react-dom/client/createRoot.md`, `hydrateRoot.md`
- **Hooks reference** → `api-reference/react/hooks.md` and the per-hook pages (`useState.md`, `useEffect.md`, …)
- **When not to use an effect** → `learn/you-might-not-need-an-effect.md`, `learn/separating-events-from-effects.md`, `api-reference/react/useEffectEvent.md`
- **Forms and actions** → `api-reference/react-dom/components/form.md`, `api-reference/react/useActionState.md`, `api-reference/react-dom/hooks/useFormStatus.md`, `api-reference/react/useOptimistic.md`
- **Server Components / Server Functions** → `api-reference/rsc/server-components.md`, `server-functions.md`, `use-client.md`, `use-server.md`
- **Server rendering and streaming** → `api-reference/react-dom/server/` (`renderToPipeableStream` for Node streams, `renderToReadableStream` for Web Streams); partial pre-rendering → `api-reference/react-dom/static/prerender.md`, `resumeAndPrerender.md`, `server/resume.md`
- **Animations** → `api-reference/react/ViewTransition.md`, `addTransitionType.md`
- **Hiding UI while keeping state** → `api-reference/react/Activity.md`
- **Browser-only subtrees during SSR** → `api-reference/react-dom/browser.md`
- **React Compiler setup** → `learn/react-compiler/installation.md`, `api-reference/react-compiler/configuration.md`
- **Lint errors** → `api-reference/eslint-plugin-react-hooks/lints/<rule>.md`
- **TypeScript** → `learn/typescript.md`; React 19 type changes in `blog/2024/04/25/react-19-upgrade-guide.md`
- **Upgrading from 18** → `blog/2024/04/25/react-19-upgrade-guide.md` (breaking changes, removed APIs, codemods)
- **A minified production error code** → `errors/index.md` (site decodes codes at /errors/<code>; only a few codes have pages here)

## Version notes

- **19.3** (2026-09-09; `blog/2026/09/09/react-19-3.md`, `release-notes/v19.3.0.md`): `<ViewTransition>` and `addTransitionType` are stable (previously experimental); refs on `<Fragment>` give a `FragmentInstance`; new `react-dom` API `browser()` with an `onBrowserBailout` option on the server APIs; Trusted Types integration; Server Components can render `<Context>` imported from a `'use client'` module; transitions now render independently instead of being entangled.
- **19.2** (2025-10-01; `blog/2025/10/01/react-19-2.md`): `<Activity>`, `useEffectEvent`, `cacheSignal`, Performance Tracks, Partial Pre-rendering (`prerender` + `resume`), batched Suspense boundary reveals for SSR, Web Streams support for Node, `eslint-plugin-react-hooks` v6, and the default `useId` prefix changed to `_r_` (was `:r:` in 19.0, `«r»` in 19.1).
- **19.0** (2024-12-05; `blog/2024/12/05/react-19.md`): Actions, `useActionState`, `useOptimistic`, `useFormStatus`, `use`, `ref` as a prop, rendering `<Context>` as a provider, document metadata and stylesheet support, resource preloading APIs. Breaking changes and removed APIs (e.g. `propTypes`, string refs, legacy context, `ReactDOM.render`, UMD builds; `element.ref` and `react-test-renderer` deprecated) are in the upgrade guide.
- Security advisories for React Server Components: `blog/2025/12/03/…` and `blog/2025/12/11/…`; fixes landed in the 19.0.x/19.1.x/19.2.x patch releases.
- Pre-release pages are marked in front matter: `version: experimental` (`experimental_taintObjectReference`, `experimental_taintUniqueValue`, `react-devtools-cdt-mcp`) and `version: rc` (`eslint-plugin-react-hooks/index.md`). Everything else documents stable 19.x.

## Search tips

- Headings carry anchor IDs in the form `{/*anchor-id*/}`; site links are URLs like `/reference/react/useState`, which map to `content/api-reference/react/useState.md` here.
- Pages are built from site components: `<Intro>`, `<Pitfall>`, `<Note>`, `<DeepDive>`, `<Sandpack>` (runnable examples, code inside), `<Recap>`, `<Challenges>`/`<Solution>`. Search the text inside them normally.
- React-specific terms: "Transition" (a non-urgent update via `startTransition`/`useTransition`), "Action" (async function passed to a transition or a form `action`), "Server Function" (formerly "Server Action" for ones used in forms), "Activity" (hide/restore UI while keeping state), "Performance Tracks" (Chrome DevTools profiler integration), "Fragment refs".
- GitHub release notes for patch releases are short; the blog posts are the readable overviews.
