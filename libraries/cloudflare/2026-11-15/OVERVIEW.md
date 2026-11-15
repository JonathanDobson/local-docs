# Cloudflare developer platform docs (snapshot 2026-11-15)

Cloudflare's developer platform documentation for **Workers** (including Wrangler,
the runtime APIs, bindings, Node.js compatibility, static assets, testing and
examples), **Pages**, **R2**, **D1**, **Workers KV**, **Durable Objects**, **Queues**,
**Turnstile**, **Workers AI** and **Hyperdrive**, plus the dated changelog posts for
those products. Cloudflare's docs are not versioned, so this set is a snapshot of
developers.cloudflare.com taken on 2026-11-15 (source repo `cloudflare/cloudflare-docs`,
branch `production`, commit `34d908a`). Each page is the site's own rendered Markdown,
so `<Render>` partials, Wrangler config tabs, TypeScript/JavaScript examples and the
Wrangler command reference are already expanded. Every page's front matter carries its
`source_url` and the site's `last_updated` date. The current Wrangler release on npm at
snapshot time was **4.162.0**. Licence: CC BY 4.0, © Cloudflare, Inc.

## Layout

`content/` mirrors the site's URL paths. A page that has child pages is
`<path>/_index.md`; other pages are `<path>.md`.

| Folder | What it holds |
|---|---|
| `workers/` | Workers: `get-started/`, `wrangler/` (CLI: `commands/` one page per command group, `configuration.md` = every Wrangler config key, `environments.md`, `install-and-update.md`, `deprecations.md`), `configuration/` (compatibility dates/flags, cron triggers, env vars, secrets, routing, placement), `runtime-apis/` (reference: fetch, Request/Response, HTMLRewriter, streams, WebSockets, TCP sockets, Web Crypto, RPC, `handlers/`, `bindings/`, `nodejs/`), `static-assets/`, `testing/` (Vitest integration, Miniflare), `local-development/`, `vite-plugin/`, `observability/`, `platform/` (limits, pricing, changelog), `examples/`, `tutorials/`, `framework-guides/`, `languages/` (JavaScript, TypeScript, Python, Rust) |
| `pages/` | Pages: get started (Git integration, Direct Upload, C3), `configuration/`, `functions/` (file-based routing, middleware, bindings, `api-reference.md`, plugins), `framework-guides/`, `platform/` (limits, changelog) |
| `r2/` | R2 object storage: buckets, objects, `api/workers/` (Workers binding API reference), `api/s3/` (S3-compatible API), `api/tokens.md`, data migration, R2 Data Catalog/SQL pages that live under R2, `platform/` (limits, pricing, release notes) |
| `d1/` | D1 (serverless SQLite): `worker-api/` (binding API reference), `sql-api/`, `wrangler-commands.md`, `best-practices/` (read replication, indexes, import/export), Time Travel, `platform/` (limits, pricing, release notes) |
| `kv/` | Workers KV: `api/` (get/put/delete/list reference), `concepts/` (namespaces, bindings, how KV works), `reference/` (KV commands, data model), `platform/` |
| `durable-objects/` | Durable Objects: `api/` (reference: base class, state, storage — `sqlite-storage-api.md` — alarms, namespace, id, stub), `best-practices/` (WebSockets/hibernation, stubs and RPC), `concepts/`, `reference/` (migrations, data location), `release-notes/` |
| `queues/` | Queues: `configuration/` (`javascript-apis.md` = producer/consumer API reference, batching and retries, dead-letter queues, pull consumers, consumer concurrency), `platform/` (limits, changelog), examples, tutorials |
| `turnstile/` | Turnstile: `get-started/` (client-side rendering, `server-side-validation.md` siteverify, widget management, mobile), `concepts/`, `additional-configuration/`, `troubleshooting/` (testing keys, error codes), `migration/` (from reCAPTCHA/hCaptcha), `reference/`, `changelog.md` |
| `workers-ai/` | Workers AI: `get-started/`, `configuration/` (bindings, REST, OpenAI-compatible endpoints), `features/` (JSON mode, function calling, batch, fine-tunes/LoRA), `models/` (one page per catalog model), `platform/` (pricing, limits), `changelog.md` |
| `hyperdrive/` | Hyperdrive: `get-started.md`, `configuration/` (connect to Postgres/MySQL providers, local development, caching, private databases via Tunnel), `concepts/`, `examples/`, `platform/` |
| `changelog/<product>/` | Dated changelog posts (`YYYY-MM-DD-slug.md`) from developers.cloudflare.com/changelog for each product, 2024-2026 |

**API reference folders.** Folder names follow the site's URLs rather than the library's
`api-reference/` convention, so files map one-to-one to live pages. The binding/runtime
API reference is in: `workers/runtime-apis/`, `d1/worker-api/`, `kv/api/`,
`r2/api/workers/workers-api-reference.md`, `durable-objects/api/`,
`queues/configuration/javascript-apis.md`, `pages/functions/api-reference.md`.

## Where to look for…

| Task | File(s) |
|---|---|
| Create a first Worker | `workers/get-started/guide.md`, `workers/get-started/_index.md` |
| Every Wrangler config key (`wrangler.jsonc` / `wrangler.toml`) | `workers/wrangler/configuration.md` |
| Wrangler CLI commands and flags | `workers/wrangler/commands/<group>.md` (`general.md` has `dev`, `deploy`, `types`, …; `d1.md`, `kv.md`, `r2.md`, `queues.md`, `hyperdrive.md`, `pages.md`, …) |
| Install / update Wrangler, deprecations | `workers/wrangler/install-and-update.md`, `workers/wrangler/deprecations.md`, `workers/wrangler/migration/` |
| Compatibility dates and every compatibility flag | `workers/configuration/compatibility-dates.md`, `workers/configuration/compatibility-flags.md` |
| Node.js APIs in Workers (`nodejs_compat`) | `workers/runtime-apis/nodejs/` |
| fetch handler, Request/Response, `ctx.waitUntil` | `workers/runtime-apis/handlers/fetch.md`, `workers/runtime-apis/request.md`, `workers/runtime-apis/response.md`, `workers/runtime-apis/context.md` |
| Bindings overview, service bindings and RPC (`WorkerEntrypoint`) | `workers/runtime-apis/bindings/_index.md`, `workers/runtime-apis/bindings/service-bindings/`, `workers/runtime-apis/rpc/` |
| Environment variables, secrets, `.dev.vars` | `workers/configuration/environment-variables.md`, `workers/configuration/secrets.md` |
| Static assets (`assets`, `run_worker_first`, `not_found_handling`) | `workers/static-assets/` (`binding.md`, `routing/`, `headers.md`, `redirects.md`) |
| Move a Pages project to Workers | `workers/static-assets/migration-guides/migrate-from-pages.md` |
| Local development and testing | `workers/local-development/`, `workers/vite-plugin/`, `workers/testing/vitest-integration/`, `workers/testing/miniflare/` |
| Limits and pricing | `workers/platform/limits.md`, `workers/platform/pricing.md`, and `<product>/platform/limits.md` / `pricing.md` |
| KV read/write/list | `kv/api/read-key-value-pairs.md`, `kv/api/write-key-value-pairs.md`, `kv/api/list-keys.md` |
| D1 queries from a Worker (`prepare`, `bind`, `batch`, sessions) | `d1/worker-api/d1-database.md`, `d1/worker-api/prepared-statements.md`, `d1/best-practices/read-replication.md` |
| R2 from a Worker / via S3 API, multipart uploads | `r2/api/workers/workers-api-reference.md`, `r2/api/workers/workers-multipart-usage.md`, `r2/api/s3/` |
| Durable Objects: SQLite storage, alarms, WebSockets, migrations | `durable-objects/api/sqlite-storage-api.md`, `durable-objects/api/alarms.md`, `durable-objects/best-practices/websockets.md`, `durable-objects/reference/durable-objects-migrations.md` |
| Queues producer/consumer, retries, DLQ | `queues/configuration/javascript-apis.md`, `queues/configuration/batching-retries.md`, `queues/configuration/dead-letter-queues.md` |
| Turnstile widget and siteverify | `turnstile/get-started/client-side-rendering/`, `turnstile/get-started/server-side-validation.md`, `turnstile/troubleshooting/testing.md` |
| Workers AI `env.AI.run` and model pages | `workers-ai/configuration/bindings.md`, `workers-ai/models/<model>.md` |
| Hyperdrive to Postgres/MySQL | `hyperdrive/get-started.md`, `hyperdrive/configuration/` |
| What changed recently | `workers/platform/changelog/_index.md`, `<product>/platform/release-notes/_index.md` or `.../changelog.md`, `changelog/<product>/` |

## Version notes (as of 2026-11-15)

- **Pages vs Workers:** the Pages landing page says Workers supports most Pages use
  cases and tells readers to start new projects with Workers; see
  `workers/static-assets/migration-guides/migrate-from-pages.md`.
- **Wrangler configuration** examples are shown in both `wrangler.jsonc` and
  `wrangler.toml` (JSONC first); new projects created with C3 get `wrangler.jsonc`.
- **Cloudflare CLI (`cf`)**: some recent pages and changelog posts show each example
  twice, first for the new Cloudflare CLI (`cf`, configured with `cloudflare.config.ts`),
  then for Wrangler. The `cf` product docs themselves are not in this set.
- **Upcoming defaults for compatibility date 2026-11-17** (changelog posts dated
  2026-11-02): JavaScript Workers use the new module registry (URL-based module
  resolution and `import.meta`) and receive client disconnects via `request.signal`
  by default. See `changelog/workers/2026-11-02-module-registry-default.md` and
  `changelog/workers/2026-11-02-request-signal-default.md`, and
  `workers/configuration/compatibility-flags.md`.
- **Source maps** are uploaded by default by Wrangler and `cf`
  (`changelog/workers/2026-10-20-source-maps-on-by-default.md`).
- **Static assets `assets.base_path`** (Wrangler 4.148.0 or later) serves assets from a
  URL prefix (`changelog/workers/2026-11-11-static-assets-base-path.md`).
- Durable Objects: SQLite-backed classes are declared with `new_sqlite_classes` in
  migrations; stubs can be obtained with `getByName`.
- The Workers runtime changelog (`workers/platform/changelog/_index.md`) lists V8
  upgrades and runtime fixes by date; Wrangler's own release notes are on GitHub
  (cloudflare/workers-sdk releases) and are not included.

## Search tips

- The config file is the **Wrangler configuration file**: `wrangler.jsonc` /
  `wrangler.json` / `wrangler.toml`. Binding sections are `kv_namespaces`,
  `r2_buckets`, `d1_databases`, `durable_objects`, `queues`, `hyperdrive`, `ai`,
  `services`, `assets`; set `compatibility_date` and `compatibility_flags`
  (e.g. `nodejs_compat`).
- Bindings are reached through the `env` parameter (`env.MY_KV.get(...)`,
  `env.DB.prepare(...)`, `env.AI.run(...)`); runtime-only modules import from
  `cloudflare:workers` (`DurableObject`, `WorkerEntrypoint`, `env`).
- Local dev runs on **Miniflare** / `workerd`; local secrets live in `.dev.vars` or
  `.env`; `wrangler types` generates the `Env` type.
- "C3" = `create-cloudflare` (`npm create cloudflare@latest`). "Smart Placement" is
  under `workers/configuration/placement.md`.
- Turnstile server-side check = **siteverify**
  (`https://challenges.cloudflare.com/turnstile/v0/siteverify`); the form field is
  `cf-turnstile-response`.
- Tabbed examples appear as consecutive code blocks without their tab labels
  (JavaScript, then TypeScript, then Python; npm, then yarn, then pnpm).
- Links in the text point at the live site (`https://developers.cloudflare.com/...`);
  turn a URL path into a file path here by dropping the host and adding `.md`
  (or `/_index.md` for section pages).
