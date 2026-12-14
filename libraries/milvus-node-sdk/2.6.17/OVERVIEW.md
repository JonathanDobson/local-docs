# Milvus Node.js SDK 2.6.17 (`@zilliz/milvus2-sdk-node`)

The official Node.js/TypeScript client for the Milvus vector database, at npm
release **2.6.17** (tag `v2.6.17`, 2026-06-02), the newest 2.x release. It
comes from three official sources: the SDK repository `milvus-io/milvus-sdk-node`
at the tag (README, `llms.txt`, the SDK's own guide site, examples, and the
TypeScript source of the public API wrapped verbatim as Markdown pages); the
per-method Node SDK API reference for v2.6.x from `milvus-io/web-content` (what
milvus.io/api-reference/node shows); and the GitHub release notes for every
v2.6.x release. The 3.x line (npm latest 3.0.11) is **not** covered.

## Layout

| Folder | What it holds |
| --- | --- |
| `content/milvus-sdk-node/README.md` | Install, compatibility table, quick start, a compact API tour (connect, collections, insert, search, query, hybrid search, iterators, HttpClient). |
| `content/milvus-sdk-node/llms.txt` | Task-oriented cheat sheet written for LLM use: key constraints and copy-ready recipes. |
| `content/milvus-sdk-node/Retry.md` | How the client retries failed gRPC calls. |
| `content/milvus-sdk-node/docs/content/` | The SDK's guide site (MDX): `getting-started/`, `core-concepts/` (client configuration, data types and schemas), `operations/` (insert/upsert, delete, query and search, hybrid search, iterators, bulk writer, databases), `management/` (collections, indexes, partitions, users/roles, resource groups), `advanced/` (full-text search, global cluster, HttpClient, best practices, AWS Lambda / Vercel / Cloudflare), `reference/` (API list, migration and compatibility, troubleshooting). |
| `content/milvus-sdk-node/examples/` | `milvus/` (HelloMilvus, HelloSparse, QueryIterator, PartitionKey, DynamicSchema ...), `LangChain/`, `nextjs/` (API routes and `lib/milvus-client.ts`). Code files are `<name>.ts.md`. |
| `content/api-reference/web-content/` | One page per method or type, grouped as on milvus.io: `Client/`, `Collections/`, `Management/` (indexes, load, flush, compaction), `Vector/` (insert, upsert, delete, search, hybridSearch, query, iterators, rerankers), `Partitions/`, `Database/`, `Authentication/`, `ResourceGroup/`, `DataImport/`. |
| `content/api-reference/milvus/` | The SDK's TypeScript source, one page per file: `MilvusClient.ts`, `grpc/` (BaseClient, GrpcClient, Collection, Data, MilvusIndex, Partition, Database, User, Resource), `http/` (HttpClient mixins), `types/` (request/response interfaces), `const/` (enums and defaults), `utils/` (rerankers, function helpers, validation), `bulkwriter/`. |
| `content/release-notes/` | GitHub release notes `v2.6.0-rc1` to `v2.6.17`. |

## Where to look for…

- **Connecting (address, token, username/password, database, TLS, timeout)** —
  `docs/content/core-concepts/client-configuration.mdx`; the README "Connect to
  Milvus" section; the `ClientConfig` interface in
  `api-reference/milvus/types/Client.ts.md` (`address`, `token`, `username`,
  `password`, `database`, `ssl`, `tls`, `timeout`, `maxRetries`, `pool`);
  `web-content/Client/MilvusClient.md`. Wait for `client.connectPromise`.
  Default port and timeouts: `api-reference/milvus/const/defaults.ts.md`
  (`DEFAULT_MILVUS_PORT = 19530`, `DEFAULT_CONNECT_TIMEOUT` 15 s).
- **createCollection with a schema and functions (BM25)** —
  `web-content/Collections/createCollection.md`, `FieldType.md`,
  `FunctionObject.md`, `FunctionType.md`;
  `docs/content/management/collection-management.mdx`;
  `docs/content/advanced/full-text-search.mdx` (VarChar field with
  `enable_analyzer: true`, a `SparseFloatVector` output field, a function with
  `type: FunctionType.BM25`, `SPARSE_INVERTED_INDEX` with metric `BM25`).
  Source: `_createCollection` in `api-reference/milvus/grpc/Collection.ts.md`.
  Adding a function later: `web-content/Collections/addCollectionFunction.md`.
- **createIndex params** — `web-content/Management/createIndex.md`,
  `CreateIndexParam.md`, `IndexType.md`, `MetricType.md`;
  `docs/content/management/index-management.mdx` (HNSW `M`/`efConstruction`,
  IVF `nlist`, FLAT, AUTOINDEX, metric types); JSON-path indexes (`json_path`,
  `json_cast_type`) in `release-notes/v2.6.0.md`; enum `IndexType` in
  `api-reference/milvus/const/milvus.ts.md`.
- **search with filter, group_by_field, params** — `web-content/Vector/search.md`;
  `docs/content/operations/data-operations-query.mdx`; `SearchSimpleReq` in
  `api-reference/milvus/types/Search.ts.md` (`filter` (alias `expr`),
  `exprValues` filter templates, `params`, `group_by_field`, `group_size`,
  `strict_group_size`, `ids` for search by primary key, `rerank`); `search()` in
  `api-reference/milvus/grpc/Data.ts.md`.
- **hybridSearch with rerankers (RRF, weighted)** — `web-content/Vector/hybridSearch.md`,
  `web-content/Vector/RerankerObj.md`, `FunctionScore.md`;
  `docs/content/operations/hybrid-search.mdx`; `RRFRanker(k = 60)` and
  `WeightedRanker(weights)` in `api-reference/milvus/utils/Search.ts.md`;
  `RANKER_TYPE` in `const/milvus.ts.md`. In `grpc/Data.ts.md`,
  `hybridSearch = this.search` (one implementation).
- **queryIterator / searchIterator** — `web-content/Vector/queryIterator.md`,
  `searchIterator.md`; `docs/content/operations/iterators.mdx`;
  `examples/milvus/QueryIterator.ts.md`; `queryIterator()` in `grpc/Data.ts.md`.
- **upsert (including partial update) / delete** — `web-content/Vector/upsert.md`,
  `delete.md`, `deleteEntities.md`; `docs/content/operations/data-operations-insert.mdx`
  (`partial_update`), `data-operations-delete.mdx`; `UpsertReq` in
  `types/Insert.ts.md`.
- **addCollectionField (add a field to an existing collection)** —
  `web-content/Collections/addCollectionField.md`, `addCollectionFields.md`;
  `docs/content/management/collection-management.mdx`; `addCollectionField()` in
  `grpc/Collection.ts.md`.
- **Consistency levels** — `web-content/Collections/ConsistencyLevelEnum.md`;
  enum `ConsistencyLevelEnum` (`Strong`, `Session`, `Bounded`, `Eventually`,
  `Customized` (deprecated)) in `const/milvus.ts.md`. The SDK's
  `createCollection` defaults `consistency_level` to `'Bounded'` (see
  `grpc/Collection.ts.md`); `search`/`query` accept `consistency_level` per call.
- **Which Milvus server versions 2.6.17 supports** — the compatibility table in
  `README.md` and `docs/content/reference/migration-compatibility.mdx`: Milvus
  v2.6.0+ → SDK latest 2.6 (older servers: SDK 2.5.12 for v2.5, 2.4.9 for v2.4).
  Node.js 18+ minimum, 20+ recommended (same page). `release-notes/v2.6.0.md`
  lists the Milvus 2.6 features it added.
- **Load before search** — `loadCollection` / `loadCollectionSync` in
  `web-content/Management/` and `collection-management.mdx`; `llms.txt` "Key
  Constraints".
- **HTTP (REST) client for serverless / edge** — `docs/content/advanced/http-client.mdx`,
  `api-reference/milvus/HttpClient.ts.md`, `api-reference/milvus/http/`.
- **Errors and troubleshooting** — `docs/content/reference/troubleshooting.mdx`,
  `Retry.md`, `api-reference/milvus/const/error.ts.md`.

## Version notes

- 2.6.0 targets Milvus 2.6: JSON path indexes, INT8 vectors, text embedding
  functions (`FunctionType.TEXTEMBEDDING`), `addCollectionField(s)`,
  `runAnalyzer`; functions as rerankers came in 2.6.0-rc2.
- 2.6.1: partial update for upsert (`partial_update`), MinHash index for binary
  vectors, geometry data type. 2.6.2: struct array fields, function score for
  search. 2.6.4 fixed `WeightedRanker` and `RRFRanker`, broken since 2.6.2.
  2.6.5: timestamptz.
- 2.6.10: collection function management (add/alter/drop), search by IDs, gRPC
  keepalive 10 s with 5 s timeout. 2.6.12: global cluster routing,
  FlushAll APIs, search highlighter, `batchDescribeCollections`.
- 2.6.15: array field operations in upsert. 2.6.16–2.6.17: dependency security
  fixes (parquetjs fork).
- `MilvusClient.sdkInfo` reports the SDK version and recommended Milvus version
  (`reference/migration-compatibility.mdx`).

## Search tips

- Method names are camelCase, but request fields are snake_case:
  `collection_name`, `field_name`, `index_type`, `metric_type`, `output_fields`,
  `group_by_field`, `consistency_level`, `enable_dynamic_field`.
- `filter` and `expr` are the same thing on search/query; Milvus calls a filter a
  "boolean expression". Template values go in `exprValues`.
- Full-text search = a **BM25 function** plus a sparse vector field; search it by
  passing the raw text as `data`.
- The type names to search for are `CreateCollectionReq`, `FieldType`,
  `FunctionObject`, `SearchSimpleReq`, `HybridSearchReq`, `RerankerObj`,
  `QueryIteratorReq`, `UpsertReq`, `AddCollectionFieldReq`, `CreateIndexesReq`.
- `api-reference/milvus/grpc/*.ts.md` carries JSDoc comments with parameter
  descriptions and examples above each method.
