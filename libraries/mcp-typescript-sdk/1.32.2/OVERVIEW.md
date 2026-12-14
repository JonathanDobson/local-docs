# MCP TypeScript SDK 1.32.2 (`@modelcontextprotocol/sdk`)

The official TypeScript SDK for the Model Context Protocol (MCP), v1.x line, at
release **1.32.2** (npm `@modelcontextprotocol/sdk`, published 2026-10-23). v1.x is
the maintenance line: the repo's `main` branch is now the v2 monorepo (separate
`@modelcontextprotocol/server` / `@modelcontextprotocol/client` packages), so
everything here except `content/v2-migration/` was taken from the git tag `1.32.2`
of github.com/modelcontextprotocol/typescript-sdk (commit `3b73021`). It holds the
README, the five guides from `docs/`, every runnable example, the public
TypeScript source wrapped verbatim as Markdown pages, release notes for 1.29.0 to
1.32.2, and the v1-to-v2 migration guide from `main`.

## Layout

| Folder | What it holds |
| --- | --- |
| `content/typescript-sdk/README.md` | Install (`npm install @modelcontextprotocol/sdk zod`), core concepts, tables of every example |
| `content/typescript-sdk/docs/` | `server.md` (transports, DNS rebinding, bearer auth, tools/resources/prompts, completions, logging, multi-node), `client.md`, `capabilities.md` (sampling, elicitation, experimental tasks), `protocol.md` (ping, progress, cancellation, pagination, capability and version negotiation, JSON Schema 2020-12), `faq.md` |
| `content/typescript-sdk/examples/` | `src/examples/` wrapped: `server/`, `client/`, `shared/inMemoryEventStore.ts`, and `README.md` (how to run them, multi-node deployment diagrams) |
| `content/typescript-sdk/{VERSIONING,DEPENDENCY_POLICY,ROADMAP}.md` | Semver and breaking-change policy, dependency policy, roadmap |
| `content/api-reference/src/` | The source, one page per file (`<file>.ts.md`): `server/` (`mcp.ts`, `index.ts`, `stdio.ts`, `streamableHttp.ts`, `webStandardStreamableHttp.ts`, `express.ts`, `sse.ts`, `completable.ts`, `middleware/hostHeaderValidation.ts`, `auth/`), `client/`, `shared/` (`protocol.ts`, `transport.ts`, `metadataUtils.ts`, `uriTemplate.ts`…), `types.ts`, `spec.types.ts`, `inMemory.ts`, `validation/`, `experimental/tasks/` |
| `content/api-reference/package.json.md` | `package.json`: exports map, dependencies, peerDependencies, `engines` |
| `content/release-notes/` | GitHub release notes, one file per release, 1.29.0 to 1.32.2 |
| `content/v2-migration/` | From `main` (not this version): `upgrade-to-v2.md` (v1 to v2, codemod plus manual changes), `support-2026-07-28.md` (v2 only), `index.md` |

## Where to look for…

- **Registering a tool with `inputSchema` / `outputSchema`** — `docs/server.md` "Tools" (the `calculate-bmi` example); full signature in `api-reference/src/server/mcp.ts.md` (`registerTool(name, config, cb)` where config takes `title`, `description`, `inputSchema`, `outputSchema`, `annotations`, `_meta`); runnable stdio example in `examples/server/mcpServerOutputSchema.ts.md`.
- **Tool annotations** — `ToolAnnotationsSchema` in `api-reference/src/types.ts.md` (`title`, `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`); used with `annotations: { title, readOnlyHint: true, openWorldHint: false }` in `examples/server/simpleStreamableHttp.ts.md`.
- **Returning `structuredContent`** — `docs/server.md` "Tools"; `CallToolResultSchema` in `types.ts.md`. `McpServer` validates output in `mcp.ts.md` (`validateToolOutput`): a tool with an `outputSchema` that returns no `structuredContent` fails with "Output validation error". Image, audio, embedded resource and `resource_link` results are also in `docs/server.md`.
- **Deprecated vs current registration APIs** — `mcp.ts.md`: `tool()`, `resource()` and `prompt()` overloads are marked `@deprecated` in favour of `registerTool`, `registerResource`, `registerPrompt`. Runtime changes: `RegisteredTool.enable()/disable()/update()/remove()` and `sendToolListChanged()` (`docs/server.md` "Tool change notifications").
- **stdio transport** — server: `docs/server.md` "stdio", `api-reference/src/server/stdio.ts.md` (`StdioServerTransport`); client: `docs/client.md` "stdio transport", `api-reference/src/client/stdio.ts.md` (`StdioClientTransport`, `getDefaultEnvironment`).
- **Streamable HTTP with sessions** — `docs/server.md` "Streamable HTTP" and "Stateless vs stateful sessions"; options (`sessionIdGenerator`, `onsessioninitialized`, `onsessionclosed`, `enableJsonResponse`, `eventStore`, `maxRequestBodySize`) in `api-reference/src/server/webStandardStreamableHttp.ts.md`; the Node wrapper `StreamableHTTPServerTransport` in `server/streamableHttp.ts.md`. Examples: `simpleStreamableHttp.ts` (stateful, resumability with `InMemoryEventStore`, idle-session cap), `simpleStatelessStreamableHttp.ts` (`sessionIdGenerator: undefined`), `jsonResponseStreamableHttp.ts`, `honoWebStandardStreamableHttp.ts`.
- **DNS-rebinding protection / `allowedHosts`** — `docs/server.md` "DNS rebinding protection"; `api-reference/src/server/express.ts.md` and `server/middleware/hostHeaderValidation.ts.md`. The transport's own `allowedHosts`, `allowedOrigins` and `enableDnsRebindingProtection` options are `@deprecated` ("Use external middleware").
- **Express helper** — `createMcpExpressApp({ host, allowedHosts })` in `api-reference/src/server/express.ts.md`: default host `127.0.0.1`; for `127.0.0.1`, `localhost` or `::1` it adds `localhostHostValidation()`, for `0.0.0.0`/`::` without `allowedHosts` it only warns.
- **Resources** — `docs/server.md` "Resources" (`registerResource`, binary resources, `ResourceTemplate`, subscribing via `SubscribeRequestSchema` and `sendResourceUpdated`); completions with `completable()` under "Completions".
- **Prompts** — `docs/server.md` "Prompts" (`registerPrompt`, images and embedded resources in prompts, `sendPromptListChanged`).
- **Logging and notifications** — `docs/server.md` "Logging" (`server.sendLoggingMessage({ level, data }, extra.sessionId)`, `logging/setLevel` filtering, `capabilities: { logging: {} }`); progress and cancellation in `docs/protocol.md` and `examples/server/progressExample.ts.md`.
- **Errors** — tool failures: return `isError: true` (`docs/server.md` "Error handling"); `McpServer` also turns an exception thrown in a tool handler into an `isError: true` result (`createToolError` in `mcp.ts.md`), except `UrlElicitationRequired`. Protocol errors: `McpError` and `ErrorCode` (`ConnectionClosed`, `RequestTimeout`, `InvalidParams`, `MethodNotFound`, `UrlElicitationRequired` = -32042…) in `types.ts.md`.
- **Low-level server** — `api-reference/src/server/index.ts.md` (`Server`) and `shared/protocol.ts.md` (`Protocol`, `setRequestHandler`, `request`, `notification`, `RequestOptions`).
- **Clients** — `docs/client.md`; `api-reference/src/client/index.ts.md` (`Client`, `callTool`, `listTools`); `client/streamableHttp.ts.md`, `client/sse.ts.md`; OAuth in `client/auth.ts.md` and `client/auth-extensions.ts.md` (`ClientCredentialsProvider`, `PrivateKeyJwtProvider`).
- **Server auth** — `docs/server.md` "Bearer token authentication" (`requireBearerAuth`, `expectedResource`); `api-reference/src/server/auth/`.
- **Migrating between versions** — within 1.x: the "Upgrade notes" in `release-notes/1.31.0.md` and `1.32.0.md`, plus `typescript-sdk/VERSIONING.md`; to v2: `v2-migration/upgrade-to-v2.md` (codemod `npx @modelcontextprotocol/codemod@latest v1-to-v2 .`, then manual changes: deprecated `.tool()`/`.prompt()`/`.resource()` removed, `McpError` renamed `ProtocolError`, `extra` becomes `ctx`).

## Version notes

- **MCP protocol versions** (`types.ts`): `LATEST_PROTOCOL_VERSION = '2025-11-25'`,
  `DEFAULT_NEGOTIATED_PROTOCOL_VERSION = '2025-03-26'`, `SUPPORTED_PROTOCOL_VERSIONS`
  = `2025-11-25`, `2025-06-18`, `2025-03-26`, `2024-11-05`, `2024-10-07`. The README
  says v1.x implements the spec up to 2025-11-25 and that the 2026-07-28 spec is
  not planned for v1.x (it is in v2).
- **zod**: `peerDependencies` and `dependencies` both say `"zod": "^3.25 || ^4.0"`
  (peer, not optional). The SDK imports from `zod/v4` internally; your code may use
  `zod/v3` or `zod/v4`. Also depends on `zod-to-json-schema` `^3.25.1`. `engines.node`
  is `>=18`.
- **Support**: v2 was released 2026-07-27; v1.x gets bug fixes and security updates
  for at least six months after that (README).
- **1.32.2**: optional `Transport` properties typed with explicit `| undefined`;
  registering after `connect()` allowed when the capability was declared.
- **1.32.0**: HTTP client transports follow redirects only within the same origin
  (set `redirectPolicy: 'follow'` on `StreamableHTTPClientTransport` /
  `SSEClientTransport` to restore); new opt-in `maxToolInputElements` on `McpServer`
  and `expectedResource` on `requireBearerAuth`; `tools/call` and `prompts/get` may
  omit `arguments`.
- **1.31.0**: stored OAuth tokens and client info carry an `issuer` field; pass
  `expectedIssuer` to `ClientCredentialsProvider`, `PrivateKeyJwtProvider`,
  `StaticPrivateKeyJwtProvider` (omitting it is deprecated).
- **1.30.1**: HTTP request bodies read with a size limit (`maxRequestBodySize`,
  default 4 MiB, `DEFAULT_MAX_REQUEST_BODY_SIZE` in `server/requestBody.ts`) and
  JSON-RPC batch length bounded.
- **1.30.0**: Content-Type validated by parsed media type; SSE keep-alive comment
  frames from the Streamable HTTP server transport; stdio buffer limit; zod issues
  formatted in errors.
- **1.29.0**: servers and clients can advertise `extensions` in capabilities;
  `size` field on resources; typings exports.
- HTTP+SSE (protocol 2024-11-05) is deprecated, kept for backwards compatibility.

## Search tips

- Import paths end in `.js`: `@modelcontextprotocol/sdk/server/mcp.js`,
  `.../server/stdio.js`, `.../server/streamableHttp.js`, `.../server/express.js`,
  `.../types.js`. Source pages are named after the `.ts` file (`mcp.ts.md`).
- The high-level class is `McpServer`; the low-level one is `Server`. The handler's
  second argument is `extra` (`RequestHandlerExtra`, with `sessionId`, `signal`,
  `authInfo`, `sendNotification`) — in v2 it is called `ctx`.
- Schemas are zod objects named `<Thing>Schema` (`CallToolResultSchema`,
  `ToolAnnotationsSchema`); `spec.types.ts` holds the plain spec types.
- "Elicitation" = server asking the user for input (form or URL mode); "sampling" =
  server asking the client's LLM; "tasks" = experimental long-running tool calls
  (`registerToolTask`, `experimental/tasks/`).
- `docs/` links point at `../src/examples/...`; those files are under
  `content/typescript-sdk/examples/` here.
