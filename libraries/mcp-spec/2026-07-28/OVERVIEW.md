# Model Context Protocol (MCP) specification, revision 2026-07-28

The Model Context Protocol specification, revision **2026-07-28** (the latest
stable revision; MCP revisions are named by date). Taken from the official
repository `github.com/modelcontextprotocol/modelcontextprotocol` at release tag
`2026-07-28` (commit `5f5440bb`). Includes every specification page for this
revision, the authoritative TypeScript schema and the JSON Schema generated from it,
the "Key Changes" pages for 2026-07-28 and 2025-11-25, the 2026-07-28 learning and
tutorial docs, the extensions docs and the SEPs (Specification Enhancement
Proposals). Specification and schema are Apache-2.0 (some older contributions MIT);
other docs are CC-BY-4.0.

**This revision is a big break from 2025-11-25.** MCP is now stateless: there is no
`initialize` handshake and no `Mcp-Session-Id` session; every request carries its
protocol version and client capabilities in `_meta`. A client or server that still
speaks 2025-11-25 interoperates through the backward-compatibility rules in
`specification/basic/versioning.mdx`. The full 2025-11-25 spec is **not** in this set.

## Layout

| Path | What it holds |
|---|---|
| `content/specification/index.mdx`, `architecture/` | Overview; architecture and design principles (hosts, clients, servers) |
| `content/specification/basic/` | Base protocol: messages, `resultType`, error codes, statelessness, `_meta` keys, JSON Schema dialect (`index.mdx`); `versioning.mdx` (version and extension negotiation, legacy compatibility) |
| `content/specification/basic/transports/` | `stdio.mdx`, `streamable-http.mdx`, custom transports (`index.mdx`) |
| `content/specification/basic/patterns/` | `mrtr.mdx` (Multi Round-Trip Requests), `progress.mdx`, `cancellation.mdx`, `subscriptions.mdx` |
| `content/specification/basic/authorization/` | OAuth-based authorization, authorization server discovery, client registration, security considerations |
| `content/specification/server/` | `discover.mdx`, `tools.mdx`, `resources.mdx`, `prompts.mdx`; `utilities/` = pagination, completion, logging, caching |
| `content/specification/client/` | `elicitation.mdx`, `sampling.mdx`, `roots.mdx` |
| `content/specification/deprecated.mdx` | Registry of deprecated features |
| `content/release-notes/` | `2026-07-28-key-changes.mdx` (vs 2025-11-25) and `2025-11-25-key-changes.mdx` (vs 2025-06-18) |
| `content/api-reference/schema-ts.md` | `schema.ts` verbatim plus every JSON example it includes: the definitive field-level reference |
| `content/docs/` | Learn (`learn/architecture`, `client-concepts`, `server-concepts`, `versioning`), build a server/client, connect local/remote servers, debugging, Inspector, security tutorials (`tutorials/security/`) |
| `content/extensions/` | Extensions overview and client matrix, MCP Apps, auth extensions (OAuth client credentials, enterprise-managed authorization), Tasks |
| `content/seps/` | The 41 SEPs plus `index.mdx` (design rationale, e.g. `2575-stateless-mcp`, `2567-sessionless-mcp`, `2322-MRTR`) |
| `api/schema.ts`, `api/schema.json`, `api/examples/` | Schema files unchanged (JSON Schema 2020-12) |

## Where to look for…

| Task | File |
|---|---|
| Version negotiation (`io.modelcontextprotocol/protocolVersion` in `_meta`, `MCP-Protocol-Version` header, `UnsupportedProtocolVersionError` code `-32022`) | `specification/basic/versioning.mdx` |
| "Lifecycle"/initialize: replaced by `server/discover` and per-request `_meta`; talking to legacy `initialize` servers (dual-era clients, compatibility matrix) | `specification/server/discover.mdx`, `specification/basic/versioning.mdx` (Backward Compatibility with Initialization-Based Versions), `specification/basic/index.mdx` (Statelessness) |
| Tools: `tools/list`, `tools/call`, `inputSchema`, `outputSchema`, `structuredContent`, `annotations`, tool names, `x-mcp-header`, stateful tools via explicit handles (Stateful Tools) | `specification/server/tools.mdx`; hint fields (`readOnlyHint`, `destructiveHint`, …) in `api-reference/schema-ts.md` (`ToolAnnotations`) |
| Tool errors: protocol errors (JSON-RPC, e.g. `-32602` unknown tool) vs tool execution errors (`isError: true`, input validation errors) | `specification/server/tools.mdx` (Error Handling); error-code ranges in `specification/basic/index.mdx` (Error Codes) |
| Resources: list/read, templates, subscriptions, annotations | `specification/server/resources.mdx` |
| Prompts | `specification/server/prompts.mdx` |
| Streamable HTTP: one POST per request, SSE or JSON response, headers (`Mcp-Method`, `Mcp-Name`), server validation, `Origin` validation (403), binding to localhost (127.0.0.1) | `specification/basic/transports/streamable-http.mdx` (Security & Endpoint, Request Metadata, Server Validation) |
| `Mcp-Session-Id`, GET stream, `Last-Event-ID` resumability: removed in this revision; what a server does when an older client sends them | `streamable-http.mdx` (Earlier Streamable HTTP Revisions), `release-notes/2026-07-28-key-changes.mdx` |
| stdio: newline-delimited JSON-RPC, `stderr` logging, shutdown, legacy probing | `specification/basic/transports/stdio.mdx` |
| Authorization (OAuth 2.1, Protected Resource Metadata, `resource_metadata`, scopes, step-up, refresh tokens, Client ID Metadata Documents) | `specification/basic/authorization/`; tutorial `docs/tutorials/security/authorization.mdx`; security best practices `docs/tutorials/security/security_best_practices.mdx` |
| Pagination (`cursor` / `nextCursor`) | `specification/server/utilities/pagination.mdx` |
| Caching of list results (`ttlMs`, `cacheScope`) | `specification/server/utilities/caching.mdx` |
| Progress (`progressToken`, `notifications/progress`) | `specification/basic/patterns/progress.mdx` |
| Cancellation (HTTP: close the response stream; stdio: `notifications/cancelled`), timeouts | `specification/basic/patterns/cancellation.mdx` |
| Server-to-client change notifications (`subscriptions/listen`) | `specification/basic/patterns/subscriptions.mdx` |
| Elicitation (form mode, URL mode), sampling, roots — now delivered via MRTR (`InputRequiredResult`, `inputRequests`, `inputResponses`, `requestState`) | `specification/client/elicitation.mdx`, `client/sampling.mdx`, `client/roots.mdx`, `specification/basic/patterns/mrtr.mdx` |
| Tasks (long-running requests): an extension `io.modelcontextprotocol/tasks` now, not core | `extensions/tasks/overview.mdx`; changes in `release-notes/2026-07-28-key-changes.mdx` |
| Extensions and their negotiation (`extensions` capability field) | `extensions/overview.mdx`, `specification/basic/versioning.mdx` (Extension Negotiation) |
| What changed in this revision | `release-notes/2026-07-28-key-changes.mdx`; deprecations in `specification/deprecated.mdx` |
| Exact field names and types of any message | `api-reference/schema-ts.md` (or `api/schema.json`) |

## Version notes (2026-07-28 vs 2025-11-25)

From `release-notes/2026-07-28-key-changes.mdx`:

- **Stateless protocol**: `initialize` / `notifications/initialized` removed; each
  request carries `io.modelcontextprotocol/protocolVersion` and
  `io.modelcontextprotocol/clientCapabilities` in `_meta`. New required
  `server/discover` RPC (SEP-2575).
- **No sessions**: `Mcp-Session-Id` removed from Streamable HTTP (SEP-2567); the HTTP
  GET endpoint and `resources/subscribe`/`unsubscribe` replaced by
  `subscriptions/listen`; SSE resumability (`Last-Event-ID`) removed — a broken
  stream loses the request, which the client re-issues with a new ID.
- **MRTR** replaces server-initiated requests (`roots/list`,
  `sampling/createMessage`, `elicitation/create`): servers return
  `InputRequiredResult` (`resultType: "input_required"`). Every result carries a
  required `resultType` (SEP-2322).
- `ping`, `logging/setLevel` and `notifications/roots/list_changed` removed; log
  level is per-request via `io.modelcontextprotocol/logLevel`.
- Tasks moved out of core into the `io.modelcontextprotocol/tasks` extension
  (SEP-2663).
- Minor: required `Mcp-Method` / `Mcp-Name` headers (SEP-2243); `ttlMs` /
  `cacheScope` on list results (SEP-2549); resource-not-found error code
  `-32002` → `-32602`; `inputSchema`/`outputSchema` allow any JSON Schema 2020-12
  keywords and `structuredContent` any JSON value (SEP-2106); error-code range
  `-32020` to `-32099` reserved for the spec.
- **Deprecated**: Roots, Sampling and Logging (SEP-2577); HTTP+SSE transport;
  Dynamic Client Registration in favour of Client ID Metadata Documents.

## Search tips

- Normative words are bold: **MUST**, **SHOULD**, **MAY**.
- `_meta` keys are namespaced `io.modelcontextprotocol/…`
  (`protocolVersion`, `clientCapabilities`, `clientInfo`, `serverInfo`, `logLevel`,
  `subscriptionId`).
- "Modern" = per-request-metadata versions; "legacy" = versions with the
  `initialize` handshake; "dual-era" = supports both (`basic/versioning.mdx`, Terminology).
- Links in pages point at site paths like `/specification/2026-07-28/server/tools`;
  locally that is `content/specification/server/tools.mdx`.
