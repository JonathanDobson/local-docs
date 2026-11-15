# node-postgres (pg) 8.23.1

node-postgres is the `pg` npm package: a collection of Node.js modules for talking
to PostgreSQL (callbacks, promises/async-await, connection pooling, prepared
statements, cursors, streaming, native libpq bindings, type parsing, query
pipelining). This set is the source of the node-postgres.com site
(`docs/pages` in `brianc/node-postgres`) at the release tag `pg@8.23.1`
(commit `0980cef`), plus the READMEs of `pg` and its companion packages at the
same tag and the 8.x section of `CHANGELOG.md`. Companion versions shipped with
this tag: pg-pool 3.14.0, pg-cursor 2.22.1, pg-query-stream 4.17.1,
pg-connection-string 2.14.1, pg-protocol 1.16.1, pg-native 3.9.1,
pg-cloudflare 1.4.1.

## Layout

| Folder | Holds |
|---|---|
| `content/index.mdx` | Welcome: compatibility, install |
| `content/announcements.mdx` | Dated announcements (pg 8.0 release notes, 2017 code-execution advisory) |
| `content/features/` | Guides: connecting, queries, pooling, transactions, types, ssl, pipelining, native, esm, callbacks |
| `content/guides/` | Pool sizing, project structure, async Express, upgrading (7.0, 8.0) |
| `content/api-reference/` | The site's "API" pages (`/apis/*` on the live site): `client`, `pool`, `result`, `cursor`, `types`, `utilities` |
| `content/packages/` | Package READMEs: `pg`, `pg-pool`, `pg-cursor`, `pg-query-stream`, `pg-connection-string`, `pg-native`, `pg-cloudflare` |
| `content/release-notes/CHANGELOG.md` | Changelog entries for pg 8.0.0 through 8.23.0 (minor releases only) |

## Where to look for…

| Task | File |
|---|---|
| `Client` constructor options (`user`, `connectionString`, `ssl`, timeouts, `pipeline`…) | `content/api-reference/client.mdx` (`new Client`) |
| `client.query` signatures, `QueryConfig` (`text`, `values`, `name`, `rowMode`, `types`) | `content/api-reference/client.mdx`, `content/features/queries.mdx` |
| Pool options (`max`, `min`, `idleTimeoutMillis`, `maxUses`, `maxLifetimeSeconds`, `allowExitOnIdle`, `onConnect`) | `content/api-reference/pool.mdx` (`new Pool`) |
| Checking out / releasing clients, `release(true)`, pool events, `totalCount`/`idleCount`/`waitingCount` | `content/api-reference/pool.mdx` |
| Environment variables, connection URIs, Unix sockets | `content/features/connecting.mdx`, `content/packages/pg-connection-string.md` |
| Parameterized queries, prepared statements, row mode | `content/features/queries.mdx` |
| Transactions (must use one checked-out client, never `pool.query`) | `content/features/transactions.mdx` |
| SSL, self-signed certs, `sslnegotiation: 'direct'`, channel binding (`enableChannelBinding`) | `content/features/ssl.mdx` |
| Query pipelining (`pipeline: true`) | `content/features/pipelining.mdx` |
| Result object (`rows`, `fields`, `rowCount`, `command`) | `content/api-reference/result.mdx` |
| Cursors / streaming large results | `content/api-reference/cursor.mdx`, `content/packages/pg-query-stream.md` |
| Type parsing (dates, json, uuid; strings by default) | `content/features/types.mdx` (the Types API page defers to the external pg-types docs) |
| Escaping identifiers/literals | `content/api-reference/utilities.mdx` (`escapeIdentifier`, `escapeLiteral`) |
| Transaction status | `content/api-reference/client.mdx` (`client.getTransactionStatus`) |
| ESM vs CommonJS imports | `content/features/esm.mdx` |
| Native bindings | `content/features/native.mdx`, `content/packages/pg-native.md` |
| Cloudflare Workers | `content/packages/pg-cloudflare.md`, `content/guides/pool-sizing.md` |
| Pool sizing with many instances / serverless | `content/guides/pool-sizing.md` |
| Upgrading from 7.x | `content/guides/upgrading.md`, `content/announcements.mdx` |

## Version notes (8.x, from the changelog)

- **8.23.0** adds query pipelining (`pipeline: true` on Client or Pool;
  read-only `client.pipeline`). Each pipelined query gets its own error boundary.
- **8.22.0** adds `sslnegotiation=direct` for PostgreSQL 17+ (also via the
  connection string or `PGSSLNEGOTIATION`).
- **8.21.0**: proper SASL SCRAM error handling, node 26 support, a
  `scramMaxIterations` config option (not documented on any page), and
  `client.getTransactionStatus()` (returns `'I'`, `'T'`, `'E'` or `null`).
- **8.20.0** adds the Pool `onConnect` option for async setup of new clients.
- **8.19.0** deprecates the internal query queue and passes connection
  parameters to the password callback.
- **8.18.0**: `connect` now returns the client instance (previously `void`).
- **8.16.0** pool `min`; **8.15.0** ESM import support (CommonJS still works);
  **8.14.0** SCRAM-SHA-256-PLUS (channel binding); **8.13.0** per-query timeout;
  **8.12.0** `queryMode` option to force the extended query protocol.
- **8.0.0** (breaking): SSL now defaults to `rejectUnauthorized: true`; use
  `ssl: { rejectUnauthorized: false }` for the old behaviour with self-signed certs.
- Officially supported Node versions are only those within Node's LTS lifetime
  (`content/guides/upgrading.md`).

## Search tips

- The live site calls the API section `/apis/...`; here those pages are in
  `content/api-reference/`. Internal links in the pages still point at `/apis/...`.
- Postgres-style option names use snake_case (`statement_timeout`,
  `query_timeout`, `lock_timeout`, `idle_in_transaction_session_timeout`,
  `application_name`); node-postgres's own options use camelCase
  (`connectionTimeoutMillis`, `idleTimeoutMillis`, `keepAlive`, `maxUses`).
- Pool clients are returned with `client.release()`; `release(true)` destroys the
  client instead of returning it.
- `pg-cursor` and `pg-query-stream` are separate npm packages, used by passing
  an instance to `client.query(...)`.
- `types.setTypeParser` and the type OIDs live in the external `pg-types`
  package and are not covered here.
- Pages use site components (`<Alert>`, `<Info>`); their text is inline.
