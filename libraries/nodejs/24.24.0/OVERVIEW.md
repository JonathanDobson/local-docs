# Node.js 24.24.0 (24.x LTS "Krypton")

The official Node.js API reference for **v24.24.0**, the newest release of the
Node.js 24 long-term-support line (a security release dated 2026-12-09). It is the
Markdown source that nodejs.org/docs/v24.24.0/api/ is built from, taken from
`doc/api/` in github.com/nodejs/node at tag `v24.24.0` (commit `5ce7963b`), plus the
full 24.x changelog (`doc/changelogs/CHANGELOG_V24.md`, 24.0.0 to 24.24.0). Licence: MIT.

## Layout

- `content/api-reference/` — one Markdown page per built-in module or topic (68
  files). `index.md` lists them all; `documentation.md` explains the Stability index;
  `synopsis.md` is a first "hello world" server. Each page keeps the generator's HTML
  comments: `<!-- YAML ... -->` blocks record `added:` / `changes:` / `deprecated:`
  versions with PR links, and stability is a `> Stability: N - Label` line.
- `content/release-notes/CHANGELOG_V24.md` — every 24.x release, newest first, each
  with "Notable Changes" and the full commit list (`SEMVER-MINOR`/`SEMVER-MAJOR` tags,
  CVE ids for security releases).

## Where to look for…

| Task | File / section |
|---|---|
| **node:test runner** — `test()`, `describe()`/`it()` aliases, `suite()`, hooks (`before`, `beforeEach`…), `skip`/`todo`/`only`, test tags | `test.md` ("`describe()` and `it()` aliases", "Subtests", "Test tags") |
| Mocking in tests — `mock.fn()`, `mock.method()`, `mock.timers`, `mock.module()` (needs `--experimental-test-module-mocks`, Stability 1.0) | `test.md` "Mocking", "Class: `MockTracker`"; `cli.md` `--experimental-test-module-mocks` |
| Running tests from the CLI — `--test`, `--test-name-pattern`, `--test-only`, `--test-concurrency`, `--test-isolation`, `--test-reporter`, `--test-shard`, `--test-timeout`, `--test-update-snapshots`, `--test-rerun-failures` | `test.md` "Running tests from the command line"; `cli.md` `### --test…` entries |
| Test coverage — `--experimental-test-coverage` (Stability 1), `--test-coverage-include/-exclude`, `--test-coverage-lines/-branches/-functions` thresholds | `test.md` "Collecting code coverage"; `cli.md` |
| Watch mode — `node --test --watch` (test-runner watch is Stability 1); `node --watch`, `--watch-path`, `--watch-preserve-output` (watch mode stable since v22.0.0) | `test.md` "Watch mode"; `cli.md` `--watch` |
| **Running TypeScript natively** — type stripping (Stability 2 - Stable since v24.12.0; on by default; no type checking; `tsconfig.json` ignored), `.ts`/`.mts`/`.cts` (`.tsx` unsupported), `import type` required, recommended tsconfig (`erasableSyntaxOnly`, `verbatimModuleSyntax`, `rewriteRelativeImportExtensions`) | `typescript.md` "Type stripping", "Determining module system", "Importing types without `type` keyword" |
| Unsupported TS syntax — `enum`, `namespace` with runtime code, parameter properties, import aliases need `--experimental-transform-types` (Stability 1.2, implies `--enable-source-maps`), else `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX`; decorators are a parser error; `paths` aliases don't work; no TS under `node_modules`; `--no-strip-types` disables it | `typescript.md` "TypeScript features", "Paths aliases", "Type stripping in dependencies"; `cli.md` |
| **node:sqlite** — `DatabaseSync`, `StatementSync`, `prepare()`, `exec()`, `function()`, `aggregate()`, `createTagStore()`, sessions/changesets, `backup()`, type conversion | `sqlite.md` (Stability 1.2 - Release candidate since v24.15.0; unflagged since v22.13.0/v23.4.0; `node:` scheme only; `--no-experimental-sqlite` disables it) |
| **ESM vs CommonJS** — how a file's module system is decided (`"type"`, `.mjs`/`.cjs`, syntax detection, `--input-type`), `exports`/`imports`, conditional exports, dual packages | `packages.md` "Determining module system", "Package entry points"; `esm.md` "Interoperability with CommonJS"; `modules.md` |
| **`require(esm)`** — loading ES modules with `require()` (stable since v24.15.0; fails on top-level `await` with `ERR_REQUIRE_ASYNC_MODULE`), `process.features.require_module`, `module-sync` condition | `modules.md` "Loading ECMAScript modules using `require()`"; `packages.md` "Conditional exports" |
| ESM features — `import.meta` (`dirname`, `filename`, `main`, `resolve`), import attributes, JSON/Wasm modules, top-level `await`; module customization hooks | `esm.md`; `module.md` |
| **fetch / Web APIs** — `fetch`, `WebSocket`, `URLPattern` (global in 24), `AbortController`, Web Streams, Web Crypto, `localStorage` (`--experimental-webstorage`), `EventSource` (experimental), `navigator` | `globals.md`; `webstreams.md`; `webcrypto.md`; `url.md` |
| HTTP proxy from env (`NODE_USE_ENV_PROXY`, `HTTP_PROXY`/`NO_PROXY`) | `http.md`; `cli.md`; changelog 24.5.0 |
| **child_process spawn** — `spawn()`, `exec()`, `execFile()`, `fork()`, sync variants, `shell` option, stdio (DEP0190: passing `args` with `shell: true` is deprecated) | `child_process.md` "`child_process.spawn(command[, args][, options])`"; `deprecations.md` DEP0190 |
| **fs.watch** — `recursive` option (Linux supported since v19.1.0, via inotify), caveats and availability per platform; `fs.watchFile`; `fs.glob` | `fs.md` "`fs.watch(filename[, options][, listener])`", "Caveats", "Availability" |
| **Signals and process events** — `'exit'`, `'beforeExit'`, `'uncaughtException'`, `'unhandledRejection'`, `'warning'`, signal events (`SIGINT`, `SIGTERM`…), `process.exitCode`, `process.kill()` | `process.md` "Event: …", "Signal events" |
| **Permission model** — `--permission` (Stability 2), `--permission-audit`, `--allow-fs-read`, `--allow-fs-write`, `--allow-child-process`, `--allow-worker`, `--allow-addons`, `--allow-wasi`, `--allow-inspector`, `--allow-openssl-store`; `process.permission.has()`; `ERR_ACCESS_DENIED` | `permissions.md`; `cli.md` |
| **CLI flags and env vars** — every option, `NODE_OPTIONS`, `--env-file`, `--config-file` / `node.config.json` | `cli.md`; `environment_variables.md` |
| Errors and deprecation codes — every `ERR_*` code, every `DEP0xxx` | `errors.md`; `deprecations.md` |
| Workers, streams, events, crypto, util | `worker_threads.md`, `stream.md`, `events.md`, `crypto.md`, `util.md` |
| Single executable applications (`node:sea`) | `single-executable-applications.md` |

## Version notes (24.x, from the changelog)

- **24.0.0** (2025-05-06): V8 13.6 (`Float16Array`, explicit resource management,
  `RegExp.escape`, `Error.isError`, Wasm Memory64), npm 11, `AsyncLocalStorage` uses
  `AsyncContextFrame` by default, `URLPattern` global, `--experimental-permission`
  renamed to `--permission`, test runner waits for subtests automatically, Undici 7.
  Deprecations/removals: runtime deprecation of `url.parse()` and `SlowBuffer`,
  `tls.createSecurePair` removed, `args` with `shell` in `spawn`/`execFile` deprecated.
- 24.2.0: `import.meta.main`; HTTP/2 priority signalling removed.
- 24.3.0: type stripping no longer emits an experimental warning.
- 24.5.0: OpenSSL 3.5, `--experimental-wasm-modules` unflagged, built-in proxy support
  for `http`/`https` (`NODE_USE_ENV_PROXY`), `tls.setDefaultCACertificates()`.
- 24.7.0: post-quantum crypto in `node:crypto`; 24.8.0: HTTP/2 network inspection.
- 24.10.0: `.env` file support marked stable. 24.11.0: line enters **LTS** ("Krypton").
- **24.12.0**: type stripping marked **stable**.
- **24.15.0**: `require(esm)` and the module compile cache marked stable; `node:sqlite`
  promoted to **release candidate** (Stability 1.2).
- 24.19.0: `stream.compose` stable; argon2 and encapsulate/decapsulate crypto stable;
  `--experimental-import-text` added.
- **24.23.0**: `--experimental-config-file` renamed `--config-file` and stable (old
  names kept as aliases); `process.ref`/`unref` graduated.
- **24.24.0**: security release (http2, tls, crypto, net, permission CVEs; OpenSSL
  3.5.10, undici 7.30.4).

Stability in this release: `typescript.md` type stripping is **2 - Stable**;
`--experimental-transform-types` is **1.2 - Release candidate**; `sqlite.md` is
**1.2 - Release candidate** ("hopefully ready to become stable… may still" change, per
`documentation.md`). The sqlite page does not say whether it prints an
`ExperimentalWarning`; `documentation.md` says experimental features "may also emit a
warning", and `--no-experimental-sqlite` turns the module off.

## Search tips

- Search the Stability line: `Stability: 1.2`, `Stability: 1 - Experimental`.
- Version history is inside `<!-- YAML` comments: search `added: v24` or
  `version: v24.15.0` to find what changed in a given release.
- CLI options are headed ``### `--flag-name` `` in `cli.md`; error codes are headed
  ``### `ERR_SOMETHING` `` in `errors.md`; deprecations ``### DEP0190: …``.
- Module pages are named after the module without `node:` (`child_process.md`,
  `worker_threads.md`); the TypeScript page is `typescript.md` ("Modules: TypeScript"),
  the test runner is `test.md`, the CommonJS page is `modules.md`, and `module.md` is the
  `node:module` API (hooks, compile cache, `register`).
- Changelog sections are anchored `<a id="24.15.0"></a>`; notable items are tagged
  `**(SEMVER-MINOR)**`.
