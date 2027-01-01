---
title: Configuration explorer
description: See how cloudflare.config.ts describes each part of an application, and what each typed field means.
source_url: https://developers.cloudflare.com/cf/projects/config-explorer/
last_updated: 2026-09-29
---

# Configuration explorer

`cloudflare.config.ts` is a TypeScript file, so every field has a type and a description. Use the configuration explorer to see how the file describes the main parts of an application: project settings, the Worker, bindings, triggers, and exports.

Select a category, then select a highlighted field to see its type, description, default value, and accepted options. Editors with TypeScript support show the same information in autocomplete and hover text as you write the file, and type checking flags values that do not match.

To learn how to structure a project's configuration, refer to [Programmatic configuration](https://developers.cloudflare.com/cf/projects/cloudflare-config/). To return different configuration for each environment, refer to [Modes](https://developers.cloudflare.com/cf/projects/#modes).

Select a highlighted line to show its type and description below it.

Generated from `@cloudflare/config`1.3.1

defineConfig6 optionsWorker21 optionsBindings41 optionsTriggers5 optionsExports7 options

### defineConfig

import { defineConfig } from "cf/config";

import \* as entrypoint from "./src/index" with { type: "cf-worker" };

#### isPreview, mode

```ts
export default defineConfig(({ isPreview, mode }) => ({
```

`isPreview`: context value

`isPreview: boolean`

Whether the config is evaluated for a [Preview](https://developers.cloudflare.com/workers/previews/).

`mode`: context value

`mode: string | undefined`

The [mode](https://developers.cloudflare.com/cf/projects/cloudflare-config/#select-a-mode) that the config is evaluated in, such as `"staging"`, set with the `--mode` flag. Without the flag, Vite defaults to `"development"` when developing and `"production"` when building, the Vitest integration defaults to `"test"`, and other tools leave it `undefined`.

#### accountId

```ts
accountId: "<ACCOUNT_ID>",
```

`accountId`: optional

`accountId?: string`

The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.

#### complianceRegion

```ts
complianceRegion: mode === "fedramp" ? "fedramp-high" : "public",
```

`complianceRegion`: optional

`complianceRegion?: "public" | "fedramp-high"`

The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.

Default: `"public"`

#### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

#### name

```ts
name: isPreview ? "example-preview" : "example-worker",
```

`name`: required

`name: string`

The name of the Worker.

#### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

#### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

},

#### containers

```ts
containers: [],
```

`containers`: optional

`containers?: ConfigInput<ContainerConfig>[]`

The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

}));

### Worker

import { bindings, defineConfig, exports, triggers } from "cf/config";

import \* as entrypoint from "./src/index" with { type: "cf-worker" };

#### mode

```ts
export default defineConfig(({ mode }) => ({
```

`mode`: context value

`mode: string | undefined`

The [mode](https://developers.cloudflare.com/cf/projects/cloudflare-config/#select-a-mode) that the config is evaluated in, such as `"staging"`, set with the `--mode` flag. Without the flag, Vite defaults to `"development"` when developing and `"production"` when building, the Vitest integration defaults to `"test"`, and other tools leave it `undefined`.

#### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

#### name

```ts
name: mode === "staging" ? "images-staging" : "images",
```

`name`: required

`name: string`

The name of the Worker.

#### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

#### compatibilityFlags

```ts
compatibilityFlags: ["nodejs_compat"],
```

`compatibilityFlags`: optional

`compatibilityFlags?: string[]`

[Compatibility flags](https://developers.cloudflare.com/workers/configuration/compatibility-flags/) that turn individual runtime behavior changes on or off, regardless of `compatibilityDate`.

#### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

#### assets

```ts
assets: {
```

`assets`: optional

`assets?: { /** * How requests for HTML files are handled. Refer to * [HTML handling](https://developers.cloudflare.com/workers/static-assets/routing/advanced/html-handling/). * * @default "auto-trailing-slash" */ htmlHandling?: "auto-trailing-slash" | "drop-trailing-slash" | "force-trailing-slash" | "none"; /** * How requests that do not match an asset are handled. Refer to * [Routing behavior](https://developers.cloudflare.com/workers/static-assets/#routing-behavior). * * @default "none" */ notFoundHandling?: "single-page-application" | "404-page" | "none"; /** * The URL path prefix that assets are served from, such as `"/docs"`. * Refer to * [Serving a subdirectory](https://developers.cloudflare.com/workers/static-assets/routing/advanced/serving-a-subdirectory/). * * @default "/" */ basePath?: string; /** * Whether requests * [invoke the Worker first](https://developers.cloudflare.com/workers/static-assets/routing/worker-script/#run-your-worker-script-first), * before assets are matched. `true` applies to all requests, and path * patterns to matching requests. Patterns prefixed with `!` are excluded. * * @default false * * @example * ```ts * runWorkerFirst: ["/api/*", "!/api/docs/*"] * ``` */ runWorkerFirst?: string[] | boolean; }`

How requests are routed to the Worker's [static assets](https://developers.cloudflare.com/workers/static-assets/). The build tool determines which files are assets.

#### htmlHandling

```ts
htmlHandling: "auto-trailing-slash",
```

`htmlHandling`: optional

`htmlHandling?: "auto-trailing-slash" | "drop-trailing-slash" | "force-trailing-slash" | "none"`

How requests for HTML files are handled. Refer to [HTML handling](https://developers.cloudflare.com/workers/static-assets/routing/advanced/html-handling/).

Default: `"auto-trailing-slash"`

},

#### domains

```ts
domains: ["images.example.com"],
```

`domains`: optional

`domains?: Array<string | CustomDomain>`

[Custom domains](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/) that serve the Worker. A string serves production traffic. Use a `CustomDomain` object to also, or only, serve Previews. Domain settings are applied when the Worker is deployed. Preview uploads use the existing domains without applying them.

#### triggers

```ts
triggers: [
```

`triggers`: optional

`triggers?: Trigger[]`

Event triggers that invoke the Worker: fetch routes, queue consumers, cron schedules, Email Routing addresses, and raw sockets. Create entries with `triggers.fetch()`, `triggers.queue()`, `triggers.scheduled()`, `triggers.email()`, or `triggers.connect()`. Refer to [Declare triggers](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-triggers).

#### scheduled

```ts
triggers.scheduled({
```

`scheduled`: builder

`scheduled(options: ScheduledTriggerOptions): ScheduledTrigger;`

A trigger that invokes the Worker's `scheduled()` handler on a [cron schedule](https://developers.cloudflare.com/workers/configuration/cron-triggers/).

#### Options (1)

- `schedule: string`: The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

#### schedule

```ts
schedule: "0 * * * *",
```

`schedule`: required

`schedule: string`

The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

}),

],

#### tailConsumers

```ts
tailConsumers: [
```

`tailConsumers`: optional

`tailConsumers?: Array<{ /** The name of the Tail Worker. */ worker: string; }>`

[Tail Workers](https://developers.cloudflare.com/workers/observability/logs/tail-workers/) that receive the Worker's tail events in their `tail()` handler.

{

#### worker

```ts
worker: "log-sink",
```

`worker`: required

`worker: string`

The name of the Tail Worker.

},

],

#### cache

```ts
cache: {
```

`cache`: optional

`cache?: { /** Whether caching is enabled. */ enabled: boolean; /** * Whether cached responses are shared between Worker versions. * * @default false */ crossVersionCache?: boolean; }`

[Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/) settings for the Worker.

#### enabled

```ts
enabled: true,
```

`enabled`: required

`enabled: boolean`

Whether caching is enabled.

#### crossVersionCache

```ts
crossVersionCache: true,
```

`crossVersionCache`: optional

`crossVersionCache?: boolean`

Whether cached responses are shared between Worker versions.

Default: `false`

},

#### placement

```ts
placement: {
```

`placement`: optional

`placement?: { /** The placement mode. */ mode: "off" | "smart"; /** A location hint that Smart Placement uses to place the Worker. */ hint?: string; } | { /** The placement mode. */ mode?: "targeted"; /** * The cloud region to run the Worker near, such as `"aws:us-east-1"`. */ region: string; } | { /** The placement mode. */ mode?: "targeted"; /** * The host and port to run the Worker near, such as * `"db.example.com:5432"`. */ host: string; } | { /** The placement mode. */ mode?: "targeted"; /** The hostname to run the Worker near, such as `"api.example.com"`. */ hostname: string; }`

[Placement](https://developers.cloudflare.com/workers/configuration/placement/) settings, which control where the Worker runs.

#### mode

```ts
mode: "smart",
```

`mode`: required

`mode: "off" | "smart"`

The placement mode.

},

#### limits

```ts
limits: {
```

`limits`: optional

`limits?: { /** The maximum CPU time per invocation, in milliseconds. */ cpuMs?: number; /** The maximum number of subrequests per invocation. */ subrequests?: number; }`

[Limits](https://developers.cloudflare.com/workers/platform/limits/) for each invocation of the Worker. They are enforced when deployed, not during local development.

#### cpuMs

```ts
cpuMs: 50,
```

`cpuMs`: optional

`cpuMs?: number`

The maximum CPU time per invocation, in milliseconds.

#### subrequests

```ts
subrequests: 100,
```

`subrequests`: optional

`subrequests?: number`

The maximum number of subrequests per invocation.

},

#### logpush

```ts
logpush: true,
```

`logpush`: optional

`logpush?: boolean`

Whether the Worker's trace events are sent to [Workers Logpush](https://developers.cloudflare.com/workers/observability/logs/logpush/). This does not create a Logpush job.

Default: `false`

#### observability

```ts
observability: {
```

`observability`: optional

`observability?: { /** Whether logs are enabled. Shorthand for `logs.enabled`. */ enabled?: boolean; /** * The fraction of requests that are logged, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether query strings are removed from request URLs in logs and traces. * * @default false */ redactQueryString?: boolean; /** [Workers Issues](https://developers.cloudflare.com/workers/observability/issues/) settings. */ issues?: { /** Whether Issues are enabled. */ enabled?: boolean; }; /** * [Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/) * settings. */ logs?: { /** Whether logs are enabled. */ enabled?: boolean; /** * The fraction of requests that are logged, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether [invocation logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs) * are recorded. * * @default true */ invocationLogs?: boolean; /** * Whether logs are stored by Cloudflare, where they can be queried in the * dashboard. * * @default true */ persist?: boolean; /** * The names of the * [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) * that logs are exported to. */ destinations?: string[]; }; /** * [Tracing](https://developers.cloudflare.com/workers/observability/traces/) * settings. */ traces?: { /** Whether traces are enabled. */ enabled?: boolean; /** * The fraction of requests that are traced, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether traces are stored by Cloudflare, where they can be queried in * the dashboard. * * @default true */ persist?: boolean; /** * The names of the * [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) * that traces are exported to. */ destinations?: string[]; }; }`

[Observability](https://developers.cloudflare.com/workers/observability/) settings for the Worker's logs and traces.

#### enabled

```ts
enabled: true,
```

`enabled`: optional

`enabled?: boolean`

Whether logs are enabled. Shorthand for `logs.enabled`.

#### logs

```ts
logs: {
```

`logs`: optional

`logs?: { /** Whether logs are enabled. */ enabled?: boolean; /** * The fraction of requests that are logged, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether [invocation logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs) * are recorded. * * @default true */ invocationLogs?: boolean; /** * Whether logs are stored by Cloudflare, where they can be queried in the * dashboard. * * @default true */ persist?: boolean; /** * The names of the * [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) * that logs are exported to. */ destinations?: string[]; }`

[Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/) settings.

#### persist

```ts
persist: true,
```

`persist`: optional

`persist?: boolean`

Whether logs are stored by Cloudflare, where they can be queried in the dashboard.

Default: `true`

},

#### traces

```ts
traces: {
```

`traces`: optional

`traces?: { /** Whether traces are enabled. */ enabled?: boolean; /** * The fraction of requests that are traced, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether traces are stored by Cloudflare, where they can be queried in * the dashboard. * * @default true */ persist?: boolean; /** * The names of the * [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) * that traces are exported to. */ destinations?: string[]; }`

[Tracing](https://developers.cloudflare.com/workers/observability/traces/) settings.

#### persist

```ts
persist: true,
```

`persist`: optional

`persist?: boolean`

Whether traces are stored by Cloudflare, where they can be queried in the dashboard.

Default: `true`

},

},

#### access

```ts
access: {
```

`access`: optional

`access?: { /** * Simulated Access authentication for * [local development](https://developers.cloudflare.com/workers/configuration/cloudflare-access/#test-ctxaccess-locally). */ dev?: { /** The Access application audience tag (`aud`). */ aud: string; /** The identity returned by `ctx.access.getIdentity()`. */ identity?: Record<string, unknown>; }; }`

[Cloudflare Access](https://developers.cloudflare.com/workers/configuration/cloudflare-access/) settings for the Worker.

#### dev

```ts
dev: {
```

`dev`: optional

`dev?: { /** The Access application audience tag (`aud`). */ aud: string; /** The identity returned by `ctx.access.getIdentity()`. */ identity?: Record<string, unknown>; }`

Simulated Access authentication for [local development](https://developers.cloudflare.com/workers/configuration/cloudflare-access/#test-ctxaccess-locally).

#### aud

```ts
aud: "<ACCESS_AUD>",
```

`aud`: required

`aud: string`

The Access application audience tag (`aud`).

},

},

#### images

```ts
images: {
```

`images`: optional

`images?: { /** * Settings for * [transformation URLs](https://developers.cloudflare.com/images/optimization/transformations/url/#worker-configuration) * under `/cdn-cgi/image/`. */ urlTransformations?: { /** * Whether transformation URLs are enabled. Set it to `false` to disable * them, overriding any zone setting. */ enabled: boolean; /** * The origins that source images can be fetched from, without the * protocol, such as `"images.example.com"`, `"*.example.com"`, or * `"images.example.com/uploads/"`. When set, only these origins are * allowed, and the Worker's own zone is not implied. `["*"]` allows any * origin, which lets anyone use the Worker to transform images from any * site. Up to 10 entries. */ allowedOrigins?: string[]; }; }`

[Cloudflare Images](https://developers.cloudflare.com/images/) settings for the Worker. To use Images from the Worker's code, add an Images binding to `env`.

#### urlTransformations

```ts
urlTransformations: {
```

`urlTransformations`: optional

`urlTransformations?: { /** * Whether transformation URLs are enabled. Set it to `false` to disable * them, overriding any zone setting. */ enabled: boolean; /** * The origins that source images can be fetched from, without the * protocol, such as `"images.example.com"`, `"*.example.com"`, or * `"images.example.com/uploads/"`. When set, only these origins are * allowed, and the Worker's own zone is not implied. `["*"]` allows any * origin, which lets anyone use the Worker to transform images from any * site. Up to 10 entries. */ allowedOrigins?: string[]; }`

Settings for [transformation URLs](https://developers.cloudflare.com/images/optimization/transformations/url/#worker-configuration) under `/cdn-cgi/image/`.

#### enabled

```ts
enabled: true,
```

`enabled`: required

`enabled: boolean`

Whether transformation URLs are enabled. Set it to `false` to disable them, overriding any zone setting.

#### allowedOrigins

```ts
allowedOrigins: ["images.example.com"],
```

`allowedOrigins`: optional

`allowedOrigins?: string[]`

The origins that source images can be fetched from, without the protocol, such as `"images.example.com"`, `"*.example.com"`, or `"images.example.com/uploads/"`. When set, only these origins are allowed, and the Worker's own zone is not implied. `["*"]` allows any origin, which lets anyone use the Worker to transform images from any site. Up to 10 entries.

},

},

#### workersDev

```ts
workersDev: false,
```

`workersDev`: optional

`workersDev?: boolean`

Whether the Worker is served on its <a href="https://developers.cloudflare.com/workers/configuration/routing/workers-dev/">`workers.dev`</a> URL, `<name>.<subdomain>.workers.dev`. Defaults to `true` when the Worker has no fetch triggers or `domains`, and `false` otherwise.

#### previewUrls

```ts
previewUrls: true,
```

`previewUrls`: optional

`previewUrls?: boolean`

Whether [Version URLs](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/), such as `<version-prefix>-<name>.<subdomain>.workers.dev`, and `workers.dev` Preview URLs are enabled. Defaults to the value of `workersDev`.

#### experimental

```ts
experimental: {
```

`experimental`: optional

`experimental?: { /** * [Tail Workers](https://developers.cloudflare.com/workers/observability/logs/tail-workers/) * that receive the Worker's tail events in their `tailStream()` handler. */ streamingTailConsumers?: Array<{ /** The name of the Tail Worker. */ worker: string; }>; /** * Whether the Worker is an internal-only first-party Worker. * * @internal */ firstPartyWorker?: boolean; }`

Experimental features. They may change or be removed without a major version bump.

#### streamingTailConsumers

```ts
streamingTailConsumers: [
```

`streamingTailConsumers`: optional

`streamingTailConsumers?: Array<{ /** The name of the Tail Worker. */ worker: string; }>`

[Tail Workers](https://developers.cloudflare.com/workers/observability/logs/tail-workers/) that receive the Worker's tail events in their `tailStream()` handler.

{

#### worker

```ts
worker: "streaming-log-sink",
```

`worker`: required

`worker: string`

The name of the Tail Worker.

},

],

},

#### unsafe

```ts
unsafe: {
```

`unsafe`: optional

`unsafe?: { /** * Fields added to the Worker's upload metadata, which override fields set * by the rest of the config. */ metadata?: Record<string, unknown>; /** * Cap'n Proto schemas to upload with the Worker, as source schemas or a * compiled schema. */ capnp?: { /** The directory that `sourceSchemas` are resolved from. */ basePath: string; /** The paths of the `.capnp` source schemas. */ sourceSchemas: string[]; compiledSchema?: never; } | { basePath?: never; sourceSchemas?: never; /** The path of a compiled schema. */ compiledSchema: string; }; }`

Worker settings that this config does not model, passed through without validation.

#### metadata

```ts
metadata: { build: "docs-example" },
```

`metadata`: optional

`metadata?: Record<string, unknown>`

Fields added to the Worker's upload metadata, which override fields set by the rest of the config.

},

#### env

```ts
env: {
```

`env`: optional

`env?: Record<string, Binding | false | null | undefined>`

Bindings on the Worker's `env` object, keyed by name. Create entries with the `bindings` methods, such as `bindings.kv()`. Entries set to `false`, `null`, or `undefined` are omitted, so bindings can be included conditionally. Refer to [Declare bindings](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-bindings).

#### text

```ts
API_ORIGIN: bindings.text("https://api.example.com"),
```

`text`: builder

`text<T extends string>(value: T): TextBinding<T>;`

A text [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/).

#### d1

```ts
DATABASE: bindings.d1({
```

`d1`: builder

`d1(options?: D1BindingOptions): D1Binding;`

A binding to a [D1 database](https://developers.cloudflare.com/d1/worker-api/).

#### Options (4)

- `id?: string`: The ID of the database.
- `name?: string`: The name of the database.
- `jurisdiction?: string`: The jurisdiction that an automatically provisioned database is created in.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### name

```ts
name: "images-db",
```

`name`: optional

`name?: string`

The name of the database.

}),

#### r2

```ts
IMAGES: bindings.r2({
```

`r2`: builder

`r2(options?: R2BindingOptions): R2Binding;`

A binding to an [R2 bucket](https://developers.cloudflare.com/r2/api/workers/workers-api-reference/).

#### Options (3)

- `name?: string`: The name of the bucket.
- `jurisdiction?: string`: The jurisdiction that the bucket is in.
- `dev?: BindingDevOptions & { /** * Credentials for the local S3-compatible endpoint. This option is * experimental. */ experimentalS3Credentials?: { /** The access key ID. */ accessKeyId: string; /** The secret access key. */ secretAccessKey: string; }; }`: Options that only apply during local development.

#### name

```ts
name: "source-images",
```

`name`: optional

`name?: string`

The name of the bucket.

}),

},

#### exports

```ts
exports: {
```

`exports`: optional

`exports?: Record<string, Export>`

Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

#### worker

```ts
Admin: exports.worker({
```

`worker`: builder

`worker(options?: WorkerEntrypointExportOptions): WorkerEntrypointExport;`

An [entrypoint](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/rpc/#named-entrypoints) that the Worker exports, either the default export or a `WorkerEntrypoint` class.

#### Options (1)

- `cache?: { /** Whether caching is enabled. */ enabled: boolean; }`: [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

#### cache

```ts
cache: {
```

`cache`: optional

`cache?: { /** Whether caching is enabled. */ enabled: boolean; }`

[Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

#### enabled

```ts
enabled: true,
```

`enabled`: required

`enabled: boolean`

Whether caching is enabled.

},

}),

#### durableObject

```ts
Counter: exports.durableObject({
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectCreatedExportOptions<TContainer>): DurableObjectCreatedExport<TContainer>;`

A [Durable Object](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#define-a-durable-object-class) class that the Worker exports.

#### Options (4)

- `state?: "created"`: The lifecycle state of the class.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

#### storage

```ts
storage: "sqlite",
```

`storage`: required

`storage: "sqlite"`

The SQLite storage backend, recommended for new classes.

}),

},

},

}));

### Bindings

import { bindings, defineConfig } from "cf/config";

import \* as entrypoint from "./src/index" with { type: "cf-worker" };

export default defineConfig({

#### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

#### name

```ts
name: "binding-showcase",
```

`name`: required

`name: string`

The name of the Worker.

#### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

#### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

#### env

```ts
env: {
```

`env`: optional

`env?: Record<string, Binding | false | null | undefined>`

Bindings on the Worker's `env` object, keyed by name. Create entries with the `bindings` methods, such as `bindings.kv()`. Entries set to `false`, `null`, or `undefined` are omitted, so bindings can be included conditionally. Refer to [Declare bindings](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-bindings).

#### agentMemory

```ts
MY_AGENT_MEMORY: bindings.agentMemory({
```

`agentMemory`: builder

`agentMemory(options: AgentMemoryBindingOptions): AgentMemoryBinding;`

A binding to an [Agent Memory](https://developers.cloudflare.com/agent-memory/api/workers-api/) namespace, which agents use to persist and recall memory.

#### Options (2)

- `namespace: string`: The name of the namespace, which must exist when the Worker is deployed.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### namespace

```ts
namespace: "my-namespace",
```

`namespace`: required

`namespace: string`

The name of the namespace, which must exist when the Worker is deployed.

}),

#### ai

```ts
MY_AI: bindings.ai(),
```

`ai`: builder

`ai<TAiModelList extends AiModelListType = AiModels>(options?: AiBindingOptions): TypedAiBinding<TAiModelList>;`

A binding to [Workers AI](https://developers.cloudflare.com/workers-ai/configuration/bindings/).

#### Options (1)

- `dev?: BindingDevOptions`: Options that only apply during local development.

#### aiSearch

```ts
MY_AI_SEARCH: bindings.aiSearch({
```

`aiSearch`: builder

`aiSearch(options: AiSearchBindingOptions): AiSearchBinding;`

A binding to an [AI Search](https://developers.cloudflare.com/ai-search/api/search/workers-binding/) instance in the `"default"` namespace.

#### Options (2)

- `name: string`: The name of the instance, which must exist when the Worker is deployed.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### name

```ts
name: "my-resource",
```

`name`: required

`name: string`

The name of the instance, which must exist when the Worker is deployed.

}),

#### aiSearchNamespace

```ts
MY_AI_SEARCH_NAMESPACE: bindings.aiSearchNamespace({
```

`aiSearchNamespace`: builder

`aiSearchNamespace(options: AiSearchNamespaceBindingOptions): AiSearchNamespaceBinding;`

A binding to an [AI Search namespace](https://developers.cloudflare.com/ai-search/api/namespaces/workers-binding/), which can create and manage the instances in it.

#### Options (2)

- `namespace: string`: The name of the namespace, which must exist when the Worker is deployed.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### namespace

```ts
namespace: "my-namespace",
```

`namespace`: required

`namespace: string`

The name of the namespace, which must exist when the Worker is deployed.

}),

#### analyticsEngineDataset

```ts
MY_ANALYTICS_ENGINE_DATASET: bindings.analyticsEngineDataset(),
```

`analyticsEngineDataset`: builder

`analyticsEngineDataset(options?: AnalyticsEngineDatasetBindingOptions): AnalyticsEngineDatasetBinding;`

A binding to an [Analytics Engine](https://developers.cloudflare.com/analytics/analytics-engine/) dataset.

#### Options (2)

- `name?: string`: The name of the dataset to write to.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### artifacts

```ts
MY_ARTIFACTS: bindings.artifacts({
```

`artifacts`: builder

`artifacts(options: ArtifactsBindingOptions): ArtifactsBinding;`

A binding to an [Artifacts](https://developers.cloudflare.com/artifacts/api/workers-binding/) namespace, which provides Git-compatible file storage.

#### Options (2)

- `namespace: string`: The name of the namespace.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### namespace

```ts
namespace: "my-namespace",
```

`namespace`: required

`namespace: string`

The name of the namespace.

}),

#### assets

```ts
MY_ASSETS: bindings.assets(),
```

`assets`: builder

`assets(): AssetsBinding;`

A binding to the Worker's [static assets](https://developers.cloudflare.com/workers/static-assets/binding/).

#### browser

```ts
MY_BROWSER: bindings.browser(),
```

`browser`: builder

`browser(options?: BrowserBindingOptions): BrowserBinding;`

A binding to a headless browser in [Browser Run](https://developers.cloudflare.com/browser-run/reference/browser-binding-api/).

#### Options (1)

- `dev?: BindingDevOptions`: Options that only apply during local development.

#### analyticsSql

```ts
MY_ANALYTICS_SQL: bindings.analyticsSql(),
```

`analyticsSql`: builder

`analyticsSql(options?: AnalyticsSqlBindingOptions): AnalyticsSqlBinding;`

A binding to [Analytics SQL](https://developers.cloudflare.com/workers/runtime-apis/bindings/analytics-sql/) for querying analytics datasets.

#### Options (1)

- `dev?: BindingDevOptions`: Options that only apply during local development.

#### d1

```ts
MY_D1: bindings.d1(),
```

`d1`: builder

`d1(options?: D1BindingOptions): D1Binding;`

A binding to a [D1 database](https://developers.cloudflare.com/d1/worker-api/).

#### Options (4)

- `id?: string`: The ID of the database.
- `name?: string`: The name of the database.
- `jurisdiction?: string`: The jurisdiction that an automatically provisioned database is created in.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### dispatchNamespace

```ts
MY_DISPATCH_NAMESPACE: bindings.dispatchNamespace(),
```

`dispatchNamespace`: builder

`dispatchNamespace(options?: DispatchNamespaceBindingOptions): DispatchNamespaceBinding;`

A binding to a [Workers for Platforms](https://developers.cloudflare.com/cloudflare-for-platforms/workers-for-platforms/configuration/dynamic-dispatch/) dispatch namespace.

#### Options (3)

- `namespace?: string`: The name of the dispatch namespace.
- `outbound?: { /** The name of the outbound Worker. */ worker: string; /** * The names of parameters that the dispatch Worker can send to the outbound * Worker. */ parameters?: string[]; }`: The [outbound Worker](https://developers.cloudflare.com/cloudflare-for-platforms/workers-for-platforms/configuration/outbound-workers/) that handles outbound requests from Workers in the namespace.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### durableObject

```ts
MY_DURABLE_OBJECT: bindings.durableObject({
```

`durableObject`: builder

`durableObject<TWorker extends WorkerReference, TExportName extends DurableObjectExportName<TWorker>>(options: DurableObjectBindingOptions<TWorker, TExportName>): DurableObjectBinding<TWorker, NoInfer<TExportName>>;`

A binding to a [Durable Object](https://developers.cloudflare.com/durable-objects/api/) class.

#### Options (2)

- `worker: TWorker`: The name or definition of the Worker that exports the class. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.
- `exportName: TExportName`: The exported class name of the Durable Object.

#### worker

```ts
worker: "my-worker",
```

`worker`: required

`worker: TWorker`

The name or definition of the Worker that exports the class. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.

#### exportName

```ts
exportName: "MyDurableObject",
```

`exportName`: required

`exportName: TExportName`

The exported class name of the Durable Object.

}),

#### federatedCredential

```ts
MY_FEDERATED_CREDENTIAL: bindings.federatedCredential({
```

`federatedCredential`: builder

`federatedCredential<TProvider extends FederatedCredentialProvider>(options: FederatedCredentialBindingOptions<TProvider>): FederatedCredentialBinding<TProvider>;`

A binding that sends requests to a provider's API with credentials that the platform gets by exchanging the Worker's OIDC identity. `provider` picks the other options and the runtime type, such as `AwsCredentialBinding` for `"aws"`.

/\* settings \*/

}),

#### flagship

```ts
MY_FLAGSHIP: bindings.flagship(),
```

`flagship`: builder

`flagship(options?: FlagshipBindingOptions): FlagshipBinding;`

A binding to a [Flagship](https://developers.cloudflare.com/flagship/binding/) app for evaluating feature flags.

#### Options (2)

- `id?: string`: The ID of the Flagship app.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### realtimeKit

```ts
MY_REALTIME_KIT: bindings.realtimeKit({
```

`realtimeKit`: builder

`realtimeKit(options: RealtimeKitBindingOptions): RealtimeKitBinding$1;`

A binding to a [RealtimeKit](https://developers.cloudflare.com/realtime/realtimekit/) app.

#### Options (2)

- `id: string`: The ID of the RealtimeKit app.
- `dev?: BindingDevOptions`: Options that only apply during local development. RealtimeKit has no local simulator, so set `remote` to `true` to use the remote app.

#### id

```ts
id: "resource-id",
```

`id`: required

`id: string`

The ID of the RealtimeKit app.

}),

#### hyperdrive

```ts
MY_HYPERDRIVE: bindings.hyperdrive({
```

`hyperdrive`: builder

`hyperdrive(options: HyperdriveBindingOptions): HyperdriveBinding;`

A binding to a [Hyperdrive](https://developers.cloudflare.com/hyperdrive/) configuration.

#### Options (2)

- `id: string`: The ID of the Hyperdrive configuration.
- `dev?: BindingDevOptions & { /** The database connection string used during local development. */ connectionString?: string; }`: Options that only apply during local development.

#### id

```ts
id: "resource-id",
```

`id`: required

`id: string`

The ID of the Hyperdrive configuration.

}),

#### images

```ts
MY_IMAGES: bindings.images(),
```

`images`: builder

`images(options?: ImagesBindingOptions): ImagesBinding$1;`

A binding to [Cloudflare Images](https://developers.cloudflare.com/images/optimization/binding/).

#### Options (1)

- `dev?: BindingDevOptions`: Options that only apply during local development.

#### json

```ts
MY_JSON: bindings.json({ feature: true }),
```

`json`: builder

`json<T extends Json>(value: T): JsonBinding<T>;`

A JSON [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/).

#### kv

```ts
MY_KV: bindings.kv(),
```

`kv`: builder

`kv<TKey extends string = string>(options?: KvBindingOptions): TypedKvBinding<TKey>;`

A binding to a [Workers KV](https://developers.cloudflare.com/kv/api/) namespace.

#### Options (2)

- `id?: string`: The ID of the KV namespace.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### logfwdr

```ts
MY_LOGFWDR: bindings.logfwdr({
```

`logfwdr`: builder

`logfwdr(options: LogfwdrBindingOptions): LogfwdrBinding;`

A binding that forwards logs to logfwdr.

#### Options (1)

- `destination: string`: The destination to forward logs to.

#### destination

```ts
destination: "my-destination",
```

`destination`: required

`destination: string`

The destination to forward logs to.

}),

#### media

```ts
MY_MEDIA: bindings.media(),
```

`media`: builder

`media(options?: MediaBindingOptions): MediaBinding$1;`

A binding to [Media Transformations](https://developers.cloudflare.com/stream/transform-videos/bindings/).

#### Options (1)

- `dev?: BindingDevOptions`: Options that only apply during local development.

#### otlp

```ts
MY_OTLP: bindings.otlp(),
```

`otlp`: builder

`otlp(options?: OtlpBindingOptions): OtlpBinding;`

Binding that sends OpenTelemetry (OTLP) traces from the Worker to Observability.

#### Options (1)

- `dev?: BindingDevOptions`: OTLP has no local simulator. Set remote to true to send traces to Observability during development.

#### mtlsCertificate

```ts
MY_MTLS_CERTIFICATE: bindings.mtlsCertificate({
```

`mtlsCertificate`: builder

`mtlsCertificate(options: MtlsCertificateBindingOptions): MtlsCertificateBinding;`

A binding to an uploaded [mTLS certificate](https://developers.cloudflare.com/workers/runtime-apis/bindings/mtls/).

#### Options (2)

- `id: string`: The ID of the uploaded certificate.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### id

```ts
id: "resource-id",
```

`id`: required

`id: string`

The ID of the uploaded certificate.

}),

#### pipeline

```ts
MY_PIPELINE: bindings.pipeline({
```

`pipeline`: builder

`pipeline<TRecord extends PipelineRecord = PipelineRecord>(options: PipelineBindingOptions): TypedPipelineBinding<TRecord>;`

A binding that writes to a [Pipelines stream](https://developers.cloudflare.com/basin-pipelines/streams/writing-to-streams/).

#### Options (2)

- `streamId: string`: The ID of the stream to write to.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### streamId

```ts
streamId: "value",
```

`streamId`: required

`streamId: string`

The ID of the stream to write to.

}),

#### k2

```ts
MY_K2: bindings.k2({
```

`k2`: builder

`k2(options: K2BindingOptions): K2Binding;`

A producer binding to a [K2](https://developers.cloudflare.com/k2/features/produce/#produce-from-a-worker) stream.

#### Options (2)

- `id: string`: The ID of the stream to write to.
- `dev?: BindingDevOptions`: Options that only apply during local development. The binding always uses the remote stream, so set `remote` to `true` to suppress the warning. `false` is not supported.

#### id

```ts
id: "resource-id",
```

`id`: required

`id: string`

The ID of the stream to write to.

}),

#### oidcToken

```ts
MY_OIDC_TOKEN: bindings.oidcToken({
```

`oidcToken`: builder

`oidcToken(options: OidcTokenBindingOptions): OidcTokenBinding$1;`

A binding that issues short-lived OpenID Connect tokens for the Worker's identity.

#### Options (3)

- `audience: string`: The audience (`aud` claim) of the tokens that the binding issues. It must be 1 to 2048 printable ASCII characters, with no whitespace.
- `alg?: "ES256" | "RS256"`: The JWS algorithm that signs the tokens. Use `"RS256"` for verifiers that only accept RS256.
- `dev?: BindingDevOptions`: Options that only apply during local development. There's no local signer: with `remote: true`, the binding signs real tokens through a remote dev session of the deployed Worker, with the subject `worker:<script tag>:dev`.

#### audience

```ts
audience: "value",
```

`audience`: required

`audience: string`

The audience (`aud` claim) of the tokens that the binding issues. It must be 1 to 2048 printable ASCII characters, with no whitespace.

}),

#### queue

```ts
MY_QUEUE: bindings.queue(),
```

`queue`: builder

`queue<TBody = unknown>(options?: QueueBindingOptions): TypedQueueBinding<TBody>;`

A producer binding to a [queue](https://developers.cloudflare.com/queues/configuration/javascript-apis/).

#### Options (3)

- `name?: string`: The name of the queue.
- `deliveryDelay?: number`: The number of seconds to wait before delivering a message.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### r2

```ts
MY_R2: bindings.r2(),
```

`r2`: builder

`r2(options?: R2BindingOptions): R2Binding;`

A binding to an [R2 bucket](https://developers.cloudflare.com/r2/api/workers/workers-api-reference/).

#### Options (3)

- `name?: string`: The name of the bucket.
- `jurisdiction?: string`: The jurisdiction that the bucket is in.
- `dev?: BindingDevOptions & { /** * Credentials for the local S3-compatible endpoint. This option is * experimental. */ experimentalS3Credentials?: { /** The access key ID. */ accessKeyId: string; /** The secret access key. */ secretAccessKey: string; }; }`: Options that only apply during local development.

#### rateLimit

```ts
MY_RATE_LIMIT: bindings.rateLimit({
```

`rateLimit`: builder

`rateLimit(options: RateLimitBindingOptions): RateLimitBinding;`

A binding to a [rate limiter](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/).

#### Options (3)

- `namespace: string`: The ID of the rate limiting namespace.
- `simple: { /** The maximum number of requests allowed in the time period. */ limit: number; /** The length of the period, in seconds. */ period: 10 | 60; }`: The rate limit to apply.
- `scope?: "global"`: `"global"` counts requests across all Cloudflare locations. When omitted, requests are counted per location.

#### namespace

```ts
namespace: "my-namespace",
```

`namespace`: required

`namespace: string`

The ID of the rate limiting namespace.

#### simple

```ts
simple: {
```

`simple`: required

`simple: { /** The maximum number of requests allowed in the time period. */ limit: number; /** The length of the period, in seconds. */ period: 10 | 60; }`

The rate limit to apply.

#### limit

```ts
limit: 1,
```

`limit`: required

`limit: number`

The maximum number of requests allowed in the time period.

#### period

```ts
period: 10,
```

`period`: required

`period: 10 | 60`

The length of the period, in seconds.

},

}),

#### secret

```ts
MY_SECRET: bindings.secret(),
```

`secret`: builder

`secret(): SecretBinding;`

A [secret](https://developers.cloudflare.com/workers/configuration/secrets/) that the Worker requires. Secret values are set outside the config.

#### secretsStoreSecret

```ts
MY_SECRETS_STORE_SECRET: bindings.secretsStoreSecret({
```

`secretsStoreSecret`: builder

`secretsStoreSecret(options: SecretsStoreSecretBindingOptions): SecretsStoreSecretBinding;`

A binding to a [Secrets Store](https://developers.cloudflare.com/secrets-store/integrations/workers/) secret.

#### Options (2)

- `storeId: string`: The ID of the Secrets Store.
- `secretName: string`: The name of the secret.

#### storeId

```ts
storeId: "store-id",
```

`storeId`: required

`storeId: string`

The ID of the Secrets Store.

#### secretName

```ts
secretName: "my-secret",
```

`secretName`: required

`secretName: string`

The name of the secret.

}),

#### sendEmail

```ts
MY_SEND_EMAIL: bindings.sendEmail({
```

`sendEmail`: builder

`sendEmail(options?: SendEmailBindingOptions): SendEmailBinding;`

A binding for [sending email](https://developers.cloudflare.com/email-service/configuration/send-bindings/) from the Worker.

#### Options (6)

- `destinationAddress: string`: The only verified address that the binding can send email to.
- `allowedDestinationAddresses?: never`: 
- `destinationAddress?: never`: 
- `allowedDestinationAddresses: string[]`: The only verified addresses that the binding can send email to.
- `allowedSenderAddresses?: string[]`: The only addresses that the binding can send email from.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### destinationAddress

```ts
destinationAddress: "value",
```

`destinationAddress`: required

`destinationAddress: string`

The only verified address that the binding can send email to.

}),

#### stream

```ts
MY_STREAM: bindings.stream(),
```

`stream`: builder

`stream(options?: StreamBindingOptions): StreamBinding$1;`

A binding to [Cloudflare Stream](https://developers.cloudflare.com/stream/manage-video-library/bindings/).

#### Options (1)

- `dev?: BindingDevOptions`: Options that only apply during local development.

#### text

```ts
MY_TEXT: bindings.text("production"),
```

`text`: builder

`text<T extends string>(value: T): TextBinding<T>;`

A text [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/).

#### vectorize

```ts
MY_VECTORIZE: bindings.vectorize({
```

`vectorize`: builder

`vectorize(options: VectorizeBindingOptions): VectorizeBinding;`

A binding to a [Vectorize](https://developers.cloudflare.com/vectorize/reference/client-api/) index.

#### Options (2)

- `name: string`: The name of the index.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### name

```ts
name: "my-resource",
```

`name`: required

`name: string`

The name of the index.

}),

#### versionMetadata

```ts
MY_VERSION_METADATA: bindings.versionMetadata(),
```

`versionMetadata`: builder

`versionMetadata(): VersionMetadataBinding;`

A binding to the Worker version's [metadata](https://developers.cloudflare.com/workers/runtime-apis/bindings/version-metadata/).

#### vpcNetwork

```ts
MY_VPC_NETWORK: bindings.vpcNetwork({
```

`vpcNetwork`: builder

`vpcNetwork(options: VpcNetworkBindingOptions): VpcNetworkBinding;`

A binding to a [VPC network](https://developers.cloudflare.com/workers-vpc/configuration/vpc-networks/).

#### Options (5)

- `tunnelId: string`: The ID of the Cloudflare Tunnel to route traffic through. Mutually exclusive with `networkId`.
- `networkId?: never`: 
- `dev?: BindingDevOptions`: Options that only apply during local development.
- `tunnelId?: never`: 
- `networkId: string`: The ID of the network to route traffic through. Mutually exclusive with `tunnelId`.

#### tunnelId

```ts
tunnelId: "tunnel-id",
```

`tunnelId`: required

`tunnelId: string`

The ID of the Cloudflare Tunnel to route traffic through. Mutually exclusive with `networkId`.

}),

#### vpcService

```ts
MY_VPC_SERVICE: bindings.vpcService({
```

`vpcService`: builder

`vpcService(options: VpcServiceBindingOptions): VpcServiceBinding;`

A binding to a [VPC service](https://developers.cloudflare.com/workers-vpc/configuration/vpc-services/).

#### Options (2)

- `id: string`: The ID of the VPC service.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### id

```ts
id: "resource-id",
```

`id`: required

`id: string`

The ID of the VPC service.

}),

#### worker

```ts
MY_WORKER: bindings.worker({
```

`worker`: builder

`worker<TWorker extends WorkerReference, TExportName extends WorkerEntrypointExportName<TWorker> | undefined = undefined>(options: WorkerBindingOptions<TWorker, TExportName>): WorkerBinding<TWorker, NoInfer<TExportName>>;`

A binding to a [Worker](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/).

#### Options (4)

- `worker: TWorker`: The name or definition of the Worker to bind to. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.
- `exportName?: TExportName`: The name of the export to bind to. Defaults to the default export.
- `props?: Record<string, unknown>`: Properties made available to the bound Worker as `ctx.props`.
- `dev?: BindingDevOptions`: Options that only apply during local development.

#### worker

```ts
worker: "my-worker",
```

`worker`: required

`worker: TWorker`

The name or definition of the Worker to bind to. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.

}),

#### workerLoader

```ts
MY_WORKER_LOADER: bindings.workerLoader(),
```

`workerLoader`: builder

`workerLoader(): WorkerLoaderBinding;`

A binding to a [Worker Loader](https://developers.cloudflare.com/workers/runtime-apis/bindings/worker-loader/).

#### workflow

```ts
MY_WORKFLOW: bindings.workflow({
```

`workflow`: builder

`workflow<TWorker extends WorkerReference, TExportName extends WorkflowExportName<TWorker>>(options: WorkflowBindingOptions<TWorker, TExportName>): WorkflowBinding<TWorker, NoInfer<TExportName>>;`

A binding to a [Workflow](https://developers.cloudflare.com/workflows/build/workers-api/).

#### Options (3)

- `name: string`: The name of the Workflow.
- `worker: TWorker`: The name or definition of the Worker that exports the Workflow. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.
- `exportName: TExportName`: The exported class name of the Workflow.

#### name

```ts
name: "my-resource",
```

`name`: required

`name: string`

The name of the Workflow.

#### worker

```ts
worker: "my-worker",
```

`worker`: required

`worker: TWorker`

The name or definition of the Worker that exports the Workflow. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.

#### exportName

```ts
exportName: "MyWorkflow",
```

`exportName`: required

`exportName: TExportName`

The exported class name of the Workflow.

}),

},

},

});

### Triggers

import { defineConfig, triggers } from "cf/config";

import \* as entrypoint from "./src/index" with { type: "cf-worker" };

export default defineConfig({

#### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

#### name

```ts
name: "trigger-showcase",
```

`name`: required

`name: string`

The name of the Worker.

#### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

#### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

#### triggers

```ts
triggers: [
```

`triggers`: optional

`triggers?: Trigger[]`

Event triggers that invoke the Worker: fetch routes, queue consumers, cron schedules, Email Routing addresses, and raw sockets. Create entries with `triggers.fetch()`, `triggers.queue()`, `triggers.scheduled()`, `triggers.email()`, or `triggers.connect()`. Refer to [Declare triggers](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-triggers).

#### fetch

```ts
triggers.fetch({
```

`fetch`: builder

`fetch(options: FetchTriggerOptions): FetchTrigger;`

A trigger that invokes the Worker's `fetch()` handler for requests that match a [route](https://developers.cloudflare.com/workers/configuration/routing/routes/).

#### Options (2)

- `pattern: string`: The [route](https://developers.cloudflare.com/workers/configuration/routing/routes/) pattern, such as `"example.com/*"`.
- `zone?: string`: The name or ID of the zone that the pattern belongs to. Required when the pattern is ambiguous.

#### pattern

```ts
pattern: "example.com/*",
```

`pattern`: required

`pattern: string`

The [route](https://developers.cloudflare.com/workers/configuration/routing/routes/) pattern, such as `"example.com/*"`.

#### zone

```ts
zone: "example.com",
```

`zone`: optional

`zone?: string`

The name or ID of the zone that the pattern belongs to. Required when the pattern is ambiguous.

}),

#### queue

```ts
triggers.queue({
```

`queue`: builder

`queue(options: QueueConsumerTriggerOptions): QueueConsumerTrigger;`

A trigger that invokes the Worker's `queue()` handler when messages arrive on a [queue](https://developers.cloudflare.com/queues/).

#### Options (8)

- `name: string`: The name of the queue to consume.
- `deadLetterQueue?: string`: The name of the [dead letter queue](https://developers.cloudflare.com/queues/configuration/dead-letter-queues/) for messages that fail to be consumed.
- `maxBatchSize?: number`: The maximum number of messages per batch.
- `maxBatchTimeout?: number`: The maximum number of seconds to wait to fill a batch with messages.
- `maxConcurrency?: number`: The maximum number of concurrent consumer invocations. If unset, the consumer scales to keep up with the message backlog. Refer to [Consumer concurrency](https://developers.cloudflare.com/queues/configuration/consumer-concurrency/).
- `maxRetries?: number`: The maximum number of retries for each message.
- `retryDelay?: number`: The number of seconds to wait before retrying a message.
- `visibilityTimeoutMs?: number`: The number of milliseconds before pulled messages become visible again.

#### name

```ts
name: "jobs",
```

`name`: required

`name: string`

The name of the queue to consume.

#### maxBatchSize

```ts
maxBatchSize: 20,
```

`maxBatchSize`: optional

`maxBatchSize?: number`

The maximum number of messages per batch.

}),

#### scheduled

```ts
triggers.scheduled({
```

`scheduled`: builder

`scheduled(options: ScheduledTriggerOptions): ScheduledTrigger;`

A trigger that invokes the Worker's `scheduled()` handler on a [cron schedule](https://developers.cloudflare.com/workers/configuration/cron-triggers/).

#### Options (1)

- `schedule: string`: The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

#### schedule

```ts
schedule: "0 * * * *",
```

`schedule`: required

`schedule: string`

The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

}),

#### email

```ts
triggers.email({
```

`email`: builder

`email(options: EmailTriggerOptions): EmailTrigger;`

A trigger that invokes the Worker's `email()` handler for email that [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) receives at the given addresses.

#### Options (1)

- `addresses: string[]`: The [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) addresses that the Worker handles. Each entry is a recipient address, such as `"support@example.com"`, or a catch-all, such as `"*@example.com"`.

#### addresses

```ts
addresses: ["support@example.com"],
```

`addresses`: required

`addresses: string[]`

The [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) addresses that the Worker handles. Each entry is a recipient address, such as `"support@example.com"`, or a catch-all, such as `"*@example.com"`.

}),

#### connect

```ts
triggers.connect({
```

`connect`: builder

`connect(options: ConnectTriggerOptions): ConnectTrigger;`

A trigger that invokes the Worker's <a href="https://developers.cloudflare.com/workers/runtime-apis/handlers/connect/">`connect()` handler</a> for TCP or UDP connections on a port.

#### Options (6)

- `port: number`: The port to listen on.
- `address?: string`: The address to bind to.
- `protocol: "tcp"`: The transport protocol.
- `protocol: "udp"`: The transport protocol.
- `idleTimeoutMs?: number`: The idle timeout in milliseconds after which a peer flow is closed.
- `maxPendingBytes?: number`: The maximum number of pending datagram bytes per peer flow.

#### protocol

```ts
protocol: "tcp",
```

`protocol`: required

`protocol: "tcp"`

The transport protocol.

#### port

```ts
port: 5432,
```

`port`: required

`port: number`

The port to listen on.

}),

],

},

});

### Exports

import { defineConfig, exports } from "cf/config";

import \* as entrypoint from "./src/index" with { type: "cf-worker" };

export default defineConfig({

#### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

#### name

```ts
name: "export-showcase",
```

`name`: required

`name: string`

The name of the Worker.

#### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

#### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

#### exports

```ts
exports: {
```

`exports`: optional

`exports?: Record<string, Export>`

Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

#### durableObject

```ts
LiveClass: exports.durableObject({
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectCreatedExportOptions<TContainer>): DurableObjectCreatedExport<TContainer>;`

A [Durable Object](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#define-a-durable-object-class) class that the Worker exports.

#### Options (4)

- `state?: "created"`: The lifecycle state of the class.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

#### storage

```ts
storage: "sqlite",
```

`storage`: required

`storage: "sqlite"`

The SQLite storage backend, recommended for new classes.

}),

#### durableObject

```ts
RemovedClass: exports.durableObject({
```

`durableObject`: builder

`durableObject(options: DurableObjectDeletedExportOptions): DurableObjectDeletedExport;`

A deleted Durable Object class, whose namespace and data are [permanently deleted](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#delete-a-durable-object-class).

#### Options (1)

- `state: "deleted"`: The lifecycle state of the class.

#### state

```ts
state: "deleted",
```

`state`: required

`state: "deleted"`

The lifecycle state of the class.

}),

#### durableObject

```ts
OldClass: exports.durableObject({
```

`durableObject`: builder

`durableObject(options: DurableObjectRenamedExportOptions): DurableObjectRenamedExport;`

A Durable Object class [renamed](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#rename-a-durable-object-class) to the live class named by `renamedTo`.

#### Options (2)

- `state: "renamed"`: The lifecycle state of the class.
- `renamedTo: string`: The new name of the class, which must have a live entry in `exports`.

#### state

```ts
state: "renamed",
```

`state`: required

`state: "renamed"`

The lifecycle state of the class.

#### renamedTo

```ts
renamedTo: "NewClass",
```

`renamedTo`: required

`renamedTo: string`

The new name of the class, which must have a live entry in `exports`.

}),

#### durableObject

```ts
OutgoingClass: exports.durableObject({
```

`durableObject`: builder

`durableObject(options: DurableObjectTransferredExportOptions): DurableObjectTransferredExport;`

A Durable Object class whose namespace is [transferred](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#transfer-a-durable-object-class-between-workers) to another Worker in the same account. The other Worker must first deploy an `"expecting-transfer"` entry.

#### Options (2)

- `state: "transferred"`: The lifecycle state of the class.
- `transferredTo: string`: The name of the Worker to transfer the namespace to.

#### state

```ts
state: "transferred",
```

`state`: required

`state: "transferred"`

The lifecycle state of the class.

#### transferredTo

```ts
transferredTo: "target-worker",
```

`transferredTo`: required

`transferredTo: string`

The name of the Worker to transfer the namespace to.

}),

#### durableObject

```ts
IncomingClass: exports.durableObject({
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectExpectingTransferExportOptions<TContainer>): DurableObjectExpectingTransferExport<TContainer>;`

A Durable Object class that [receives](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#transfer-a-durable-object-class-between-workers) a namespace from another Worker. It becomes a live class when the other Worker deploys its `"transferred"` entry.

#### Options (5)

- `state: "expecting-transfer"`: The lifecycle state of the class.
- `transferFrom: string`: The name of the Worker to transfer the namespace from.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

#### state

```ts
state: "expecting-transfer",
```

`state`: required

`state: "expecting-transfer"`

The lifecycle state of the class.

#### storage

```ts
storage: "sqlite",
```

`storage`: required

`storage: "sqlite"`

The SQLite storage backend, recommended for new classes.

#### transferFrom

```ts
transferFrom: "source-worker",
```

`transferFrom`: required

`transferFrom: string`

The name of the Worker to transfer the namespace from.

}),

#### worker

```ts
ApiEntrypoint: exports.worker({
```

`worker`: builder

`worker(options?: WorkerEntrypointExportOptions): WorkerEntrypointExport;`

An [entrypoint](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/rpc/#named-entrypoints) that the Worker exports, either the default export or a `WorkerEntrypoint` class.

#### Options (1)

- `cache?: { /** Whether caching is enabled. */ enabled: boolean; }`: [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

#### cache

```ts
cache: {
```

`cache`: optional

`cache?: { /** Whether caching is enabled. */ enabled: boolean; }`

[Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

#### enabled

```ts
enabled: true,
```

`enabled`: required

`enabled: boolean`

Whether caching is enabled.

},

}),

#### workflow

```ts
CheckoutWorkflow: exports.workflow({
```

`workflow`: builder

`workflow(options: WorkflowExportOptions): WorkflowExport;`

A [Workflow](https://developers.cloudflare.com/workflows/build/workers-api/#declare-workflows-in-exports) that the Worker exports. The export must be a class that extends `WorkflowEntrypoint`.

#### Options (7)

- `events?: ArtifactsEventSubscription[]`: The [Artifacts events](https://developers.cloudflare.com/artifacts/guides/event-subscriptions/) that start instances of the Workflow.
- `name: string`: The name of the Workflow.
- `limits?: { /** * The maximum number of * [steps](https://developers.cloudflare.com/workflows/build/workers-api/#workflow-step-limits) * that an instance can run. */ steps?: number; }`: Limits for instances of the Workflow.
- `concurrency?: { /** * The maximum number of instances that can * [run at the same time](https://developers.cloudflare.com/workflows/build/concurrency-limits/#per-workflow-concurrency-limits). */ limit?: number; }`: Concurrency settings for the Workflow.
- `schedules?: string | string[]`: [Cron schedules](https://developers.cloudflare.com/workflows/build/trigger-workflows/#schedule-a-workflow-directly) that start instances of the Workflow.
- `defaultRetention?: { /** * The retention period for instances that completed successfully or were * terminated. */ successRetention?: number | string; /** The retention period for instances that errored. */ errorRetention?: number | string; }`: The [default retention](https://developers.cloudflare.com/workflows/build/workers-api/#default-instance-retention) for instances of the Workflow, used when an instance does not set its own. Values are milliseconds or a duration string, such as `"3 days"`.
- `jurisdiction?: (typeof WORKFLOW_JURISDICTIONS)[number]`: The [jurisdiction](https://developers.cloudflare.com/workflows/reference/data-location/) that the Workflow's instances run and store data in. It cannot be changed after the Workflow is created.

#### name

```ts
name: "checkout-workflow",
```

`name`: required

`name: string`

The name of the Workflow.

#### limits

```ts
limits: {
```

`limits`: optional

`limits?: { /** * The maximum number of * [steps](https://developers.cloudflare.com/workflows/build/workers-api/#workflow-step-limits) * that an instance can run. */ steps?: number; }`

Limits for instances of the Workflow.

#### steps

```ts
steps: 100,
```

`steps`: optional

`steps?: number`

The maximum number of [steps](https://developers.cloudflare.com/workflows/build/workers-api/#workflow-step-limits) that an instance can run.

},

}),

},

},

});
