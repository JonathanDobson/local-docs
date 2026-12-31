# Vite 8.4.6 — overview

The guides and the config reference of Vite, from the `vitejs/vite` repository at tag `v8.4.6` (2026-12-24).

## Layout

- `content/guide/` — features, env variables, assets, build, deployment, SSR, plugins, troubleshooting, migration from v7.
- `content/config/` — every option: `shared-options.md`, `server-options.md`, `build-options.md`, `preview-options.md` and others.
- `content/release-notes/` — announcements of 8.0, 8.1 and 8.4, and `CHANGELOG-v8.md`.

## Where to look for…

| Task | File (in `content/`) |
|---|---|
| Start a project, `index.html`, commands | `guide/index.md`, `guide/cli.md` |
| `.env` files, `VITE_` prefix, `import.meta.env` | `guide/env-and-mode.md` |
| Path alias (`@/…`) | `config/shared-options.md` (`resolve.alias`, `resolve.tsconfigPaths`) |
| Port, host, proxy | `config/server-options.md` |
| Images and the `public` folder | `guide/assets.md` |
| CSS modules, PostCSS, JSX, TypeScript | `guide/features.md` |
| Output folder, target, chunks | `config/build-options.md`, `guide/build.md` |
| Deploy a static site | `guide/static-deploy.md` |
| Slow start or slow reload | `guide/performance.md`, `guide/dep-pre-bundling.md` |
| Write a plugin | `guide/api-plugin.md` |
| Upgrade from v7 | `guide/migration.md` |
| An error | `guide/troubleshooting.md` |

## Version notes

- Vite 8 bundles with **Rolldown** instead of esbuild and Rollup (`release-notes/announcing-vite8.md`, `guide/migration.md`).
- Vite 8 needs Node.js 20.19+ or 22.12+.

## Search tips

- Options are written as paths: `server.proxy`, `build.outDir`, `resolve.alias`. HMR means updating the page without a reload.
