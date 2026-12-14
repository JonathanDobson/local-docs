# Node.js 26.13.1 (Active LTS 'Lithium') — overview

The official Node.js API reference for **v26.13.1**, the newest release of the
26.x line, which became Active LTS ('Lithium') with 26.13.0 on 2026-10-28. The
pages are the Markdown sources of <https://nodejs.org/docs/v26.13.1/api/>, taken
unchanged from `doc/api` in `nodejs/node` at tag `v26.13.1` (commit
`e9c27764`). The full Node.js 26 changelog (`doc/changelogs/CHANGELOG_V26.md` at
the same tag) is included too. Licence: MIT.

## Layout

- `content/api-reference/` — one page per core module or topic, named as on the
  site (`fs.md` → `/api/fs.html`). `index.md` is the table of contents.
- `content/release-notes/CHANGELOG_V26.md` — every 26.x release from 26.0.0
  (2026-05-05) to 26.13.1 (2026-11-11): notable changes, then all commits.

Each page opens with `> Stability: N` (0 Deprecated, 1 Experimental with
sub-levels 1.0 Early development / 1.1 Active development / 1.2 Release
candidate, 2 Stable, 3 Legacy). Version history for an API sits in an HTML
comment just under its heading: `<!-- YAML added: vX changes: ... -->`.

## Where to look for…

| Task | File |
|---|---|
| Every command-line flag (`--watch`, `--env-file`, `--config-file`, `--import`) | `api-reference/cli.md` |
| Environment variables (`NODE_OPTIONS`, …) | `api-reference/cli.md`, `api-reference/environment_variables.md` |
| ES modules, `import`, loaders, `import.meta` | `api-reference/esm.md` |
| CommonJS, `require`, `require(esm)` | `api-reference/modules.md` |
| `package.json` fields: `"exports"`, `"imports"`, `"type"` | `api-reference/packages.md` |
| Running `.ts` files (type stripping) | `api-reference/typescript.md` |
| Customising module resolution (`module.register`, hooks) | `api-reference/module.md` |
| Files and directories (`fs/promises`, streams, watch) | `api-reference/fs.md` |
| HTTP servers/clients, `fetch` globals | `api-reference/http.md`, `https.md`, `http2.md`, `globals.md` |
| Streams (classic) and the experimental iterable streams | `api-reference/stream.md`, `api-reference/stream_iter.md`, `webstreams.md` |
| Crypto (`node:crypto`, Web Crypto) | `api-reference/crypto.md`, `api-reference/webcrypto.md` |
| Built-in test runner (`node --test`, mocks, coverage) | `api-reference/test.md` |
| Permission model (`--permission`, `--allow-fs-read`, …) | `api-reference/permissions.md` |
| Built-in SQLite | `api-reference/sqlite.md` |
| Threads, child processes, cluster | `api-reference/worker_threads.md`, `child_process.md`, `cluster.md` |
| `AsyncLocalStorage` / context propagation | `api-reference/async_context.md` |
| Native addons, Node-API | `api-reference/addons.md`, `api-reference/n-api.md` |
| Error codes (`ERR_*`) | `api-reference/errors.md` |
| Deprecation codes (`DEP0xxx`) and removals | `api-reference/deprecations.md` |
| What changed in a 26.x release | `release-notes/CHANGELOG_V26.md` |

## Version notes

From the changelog and page history at this tag:

- **26.13.1** (2026-11-11) is a security release: http2, tls/https and
  permission-model fixes, plus llhttp 9.4.4, undici 8.12.4, sqlite 3.54.1.
- **26.13.0** only marks the move to LTS. Coming from Node.js 24 or 22: since
  Node.js 25 the official Linux binaries link against `libatomic`, which some
  distributions need installed separately.
- **26.0.0**: the `Temporal` API is enabled by default; V8 14.6 (adds
  `Map.prototype.getOrInsert()` / `getOrInsertComputed()` and
  `Iterator.concat()`); Undici 8. Removed: `http.Server.prototype.writeHeader()`
  (use `writeHead()`) and the legacy `_stream_wrap`, `_stream_readable`, … modules.
- TypeScript: type stripping is Stable; the `--experimental-transform-types`
  flag was removed in v26.0.0 (see `typescript.md`).
- `--experimental-config-file` was renamed to `--config-file` (see `cli.md`).
- `node:sqlite` is no longer behind `--experimental-sqlite`, Stability 1.2
  (release candidate).
- Experimental modules in this line: `ffi.md` (`--allow-ffi`), `vfs.md`
  (`--experimental-vfs`), `stream_iter.md` (`node:stream/iter`,
  `--experimental-stream-iter`), `dtls.md` (`--experimental-dtls`), `quic.md`
  (`--experimental-quic`).

## Search tips

- Modules are imported with the `node:` prefix (`node:fs`, `node:test`); the page
  name is the module name (`child_process.md`, `worker_threads.md`, `perf_hooks.md`).
- "Node-API" / "N-API" is `n-api.md`; "SEA" is
  `single-executable-applications.md`; "diagnostic report" is `report.md`.
- When a feature was added or changed, search the YAML history blocks
  (`added: v26.`, `pr-url:`) or the changelog's "Notable Changes" sections.
- Error codes are headings in `errors.md` (``### `ERR_REQUIRE_ESM` ``), deprecations
  are headings in `deprecations.md` (`### DEP0003: ...`).
