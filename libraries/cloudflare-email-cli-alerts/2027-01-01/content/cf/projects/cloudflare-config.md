---
title: Programmatic configuration
description: Configure Workers projects with a typed cloudflare.config.ts file.
source_url: https://developers.cloudflare.com/cf/projects/cloudflare-config/
last_updated: 2026-09-29
---

# Programmatic configuration

`cloudflare.config.ts` is the typed configuration file for a Workers project. Its default export can define a Worker, Container applications, and account settings. Because the file is a TypeScript module, it can use imports, functions, environment variables, and asynchronous values.

`cf` supports the latest versions of the Node.js LTS releases and the latest active release of Node.js. Bun is not supported: when `cf` runs on Bun, loading the file fails with `cloudflare.config.ts loading is not supported on Bun`. Most `cf` commands load the nearest `cloudflare.config.ts`, including commands that only call the Cloudflare API, so this applies to any `cf` command you run inside the project.

Set `"type": "module"` in the project's `package.json`. Without it, Node.js prints a warning each time it loads the file. With `"type": "commonjs"`, loading fails with `Cannot use import statement outside a module`.

## Create the minimum configuration

Import the configuration helpers from `cf/config`. Add `cf` as a development dependency so the project can resolve that import. Projects created with [`cf init`](https://developers.cloudflare.com/cf/get-started/first-worker/) already include it.

```
npm i -D cf
```

```
yarn add -D cf
```

```
pnpm add -D cf
```

A Worker requires `name` and `compatibilityDate`. A Worker that runs code also requires `entrypoint`.

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { defineConfig } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

### name

```ts
name: "example-worker",
```

`name`: required

`name: string`

The name of the Worker.

### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

},

});

The `cf-worker` import attribute lets TypeScript infer the Worker module, binding types, and exported classes.

An assets-only Worker can omit `entrypoint`. Its build implementation must provide the asset source. A deployable build must contain a Worker bundle, static assets, or both.

`cloudflare.config.ts` does not have an `assets.directory` field. In Vite projects, the static assets are the output of Vite's client build, which includes Vite's `publicDir` directory (`public` by default). Projects that build with Wrangler set the directory in a generated `wrangler.config.ts` file. For details, refer to [How cf runs your project](https://developers.cloudflare.com/cf/projects/#how-cf-runs-your-project).

## Understand the default export

Use `defineConfig()` for the default export. The helper returns the value you pass to it and preserves literal values for TypeScript inference.

| Field | Required | Purpose |
| --- | --- | --- |
| `accountId` | No | Sets the default account for `cf` commands |
| `complianceRegion` | No | Selects `public` or `fedramp-high` |
| `worker` | Development and builds | Defines the Worker |
| `containers` | No | Defines Container applications |

`cf` API commands can read an account-only default export. The Cloudflare Vite plugin and Wrangler require `worker` for development and builds.

Use the [configuration explorer](https://developers.cloudflare.com/cf/projects/config-explorer/) to inspect the generated fields, builder methods, and nested options.

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { bindings, defineConfig, triggers } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

### defineConfig, mode

```ts
export default defineConfig(({ mode }) => {
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

`mode`: context value

`mode: string | undefined`

The [mode](https://developers.cloudflare.com/cf/projects/cloudflare-config/#select-a-mode) that the config is evaluated in, such as `"staging"`, set with the `--mode` flag. Without the flag, Vite defaults to `"development"` when developing and `"production"` when building, the Vitest integration defaults to `"test"`, and other tools leave it `undefined`.

const isStaging = mode === "staging";

return {

### accountId

```ts
accountId: "<ACCOUNT_ID>",
```

`accountId`: optional

`accountId?: string`

The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.

### complianceRegion

```ts
complianceRegion: "public",
```

`complianceRegion`: optional

`complianceRegion?: "public" | "fedramp-high"`

The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.

Default: `"public"`

### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

### name

```ts
name: isStaging ? "example-staging" : "example-worker",
```

`name`: required

`name: string`

The name of the Worker.

### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

### env

```ts
env: {
```

`env`: optional

`env?: Record<string, Binding | false | null | undefined>`

Bindings on the Worker's `env` object, keyed by name. Create entries with the `bindings` methods, such as `bindings.kv()`. Entries set to `false`, `null`, or `undefined` are omitted, so bindings can be included conditionally. Refer to [Declare bindings](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-bindings).

### text

```ts
MESSAGE: bindings.text(isStaging ? "staging" : "production"),
```

`text`: builder

`text<T extends string>(value: T): TextBinding<T>;`

A text [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/).

},

### triggers, scheduled, schedule

```ts
triggers: [triggers.scheduled({ schedule: "0 * * * *" })],
```

`triggers`: optional

`triggers?: Trigger[]`

Event triggers that invoke the Worker: fetch routes, queue consumers, cron schedules, Email Routing addresses, and raw sockets. Create entries with `triggers.fetch()`, `triggers.queue()`, `triggers.scheduled()`, `triggers.email()`, or `triggers.connect()`. Refer to [Declare triggers](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-triggers).

`scheduled`: builder

`scheduled(options: ScheduledTriggerOptions): ScheduledTrigger;`

A trigger that invokes the Worker's `scheduled()` handler on a [cron schedule](https://developers.cloudflare.com/workers/configuration/cron-triggers/).

### Options (1)

- `schedule: string`: The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

`schedule`: required

`schedule: string`

The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

},

};

});

## Evaluate configuration

`defineConfig()`, `defineWorker()`, and `defineContainer()` each accept an object, a promise, or a function. A function can return an object or a promise.

Functions receive this context:

| Property | Purpose |
| --- | --- |
| `mode` | Identifies the selected mode, which [depends on the command](#select-a-mode) when you omit `--mode` |
| `isPreview` | Is `true` when the configuration is evaluated for a [Worker Preview](https://developers.cloudflare.com/cf/projects/#deploy-a-preview) |

Return one complete configuration for each mode. Programmatic configuration does not merge environment blocks.

## Reuse definitions

Use `defineWorker()` when another configuration file needs to import a Worker definition. Use `defineContainer()` when a Durable Object export and the `containers` array need to reference the same Container.

These helpers do not replace the default export. The default export must still use `defineConfig()`.

## Configure the Worker

The `worker` object supports these fields:

| Field | Required | Purpose |
| --- | --- | --- |
| `name` | Yes | Sets the Worker name |
| `compatibilityDate` | Yes | Selects a Workers runtime compatibility date |
| `entrypoint` | Conditional | Selects the Worker module |
| `assets` | No | Sets runtime request behavior for built assets |
| `cache` | No | Configures Worker cache behavior |
| `compatibilityFlags` | No | Turns on runtime compatibility flags |
| `domains` | No | Publishes the Worker to custom domains |
| `env` | No | Declares bindings and inline values |
| `exports` | No | Configures named Worker, Durable Object, and Workflow exports |
| `limits` | No | Sets CPU and subrequest limits |
| `logpush` | No | Sends trace events to Workers Logpush |
| `observability` | No | Configures logs, traces, and sampling |
| `placement` | No | Configures smart or targeted placement |
| `previewUrls` | No | Controls [version preview URLs](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/) |
| `tailConsumers` | No | Sends events to Tail Workers |
| `triggers` | No | Declares routes, queues, schedules, and sockets |
| `unsafe` | No | Passes unsupported metadata through to deployment |
| `workersDev` | No | Controls the `workers.dev` route |

The `assets` object controls runtime behavior only. It configures HTML handling, not-found handling, and whether matching requests run the Worker first. It does not select the asset source.

Use `domains` for custom domains. Use `triggers.fetch()` for routes.

## Use typed builder values

The `bindings`, `triggers`, and `exports` builders return ordinary configuration objects. Each object has a literal `type` field that identifies its kind.

The `type` field lets TypeScript select the valid options for each kind. For example, a queue trigger accepts batching options, while a scheduled trigger requires a cron expression. The configuration loader uses the same fields for runtime validation.

Use builders instead of writing `type` fields directly. Builders preserve literal values and generic type arguments for Worker type inference.

## Declare bindings

Each key under `worker.env` becomes a binding name in Worker code. The builder method selects the binding's runtime type.

This configuration declares inline values, a D1 database, a Queue, and a secret:

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { bindings, defineConfig } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

type Job = {

id: string;

operation: "index" | "delete";

};

### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

### name

```ts
name: "example-worker",
```

`name`: required

`name: string`

The name of the Worker.

### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

### env

```ts
env: {
```

`env`: optional

`env?: Record<string, Binding | false | null | undefined>`

Bindings on the Worker's `env` object, keyed by name. Create entries with the `bindings` methods, such as `bindings.kv()`. Entries set to `false`, `null`, or `undefined` are omitted, so bindings can be included conditionally. Refer to [Declare bindings](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-bindings).

### text

```ts
API_ORIGIN: bindings.text("https://api.example.com"),
```

`text`: builder

`text<T extends string>(value: T): TextBinding<T>;`

A text [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/).

### json

```ts
FEATURES: bindings.json({ search: true }),
```

`json`: builder

`json<T extends Json>(value: T): JsonBinding<T>;`

A JSON [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/).

### d1, name

```ts
DATABASE: bindings.d1({ name: "application-db" }),
```

`d1`: builder

`d1(options?: D1BindingOptions): D1Binding;`

A binding to a [D1 database](https://developers.cloudflare.com/d1/worker-api/).

### Options (4)

- `id?: string`: The ID of the database.
- `name?: string`: The name of the database.
- `jurisdiction?: string`: The jurisdiction that an automatically provisioned database is created in.
- `dev?: BindingDevOptions`: Options that only apply during local development.

`name`: optional

`name?: string`

The name of the database.

### queue, name

```ts
JOBS: bindings.queue<Job>({ name: "application-jobs" }),
```

`queue`: builder

`queue<TBody = unknown>(options?: QueueBindingOptions): TypedQueueBinding<TBody>;`

A producer binding to a [queue](https://developers.cloudflare.com/queues/configuration/javascript-apis/).

### Options (3)

- `name?: string`: The name of the queue.
- `deliveryDelay?: number`: The number of seconds to wait before delivering a message.
- `dev?: BindingDevOptions`: Options that only apply during local development.

`name`: optional

`name?: string`

The name of the queue.

### secret

```ts
API_KEY: bindings.secret(),
```

`secret`: builder

`secret(): SecretBinding;`

A [secret](https://developers.cloudflare.com/workers/configuration/secrets/) that the Worker requires. Secret values are set outside the config.

},

},

});

The generated `Env` type contains these runtime types:

| Binding | Inferred runtime type |
| --- | --- |
| `API_ORIGIN` | `"https://api.example.com"` |
| `FEATURES` | `{ search: true }` |
| `DATABASE` | `D1Database` |
| `JOBS` | `Queue<Job>` |
| `API_KEY` | `string` |

Your Worker receives the inferred type through `env`:

`src/index.js`:

```js
export default {
	async fetch(_request, env) {
		await env.JOBS.send({
			id: "example-job",
			operation: "index",
		});

		const result = await env.DATABASE.prepare("SELECT 1").first();
		return Response.json({
			origin: env.API_ORIGIN,
			search: env.FEATURES.search,
			result,
		});
	},
};
```

`src/index.ts`:

```ts
export default {
	async fetch(_request, env) {
		await env.JOBS.send({
			id: "example-job",
			operation: "index",
		});

		const result = await env.DATABASE.prepare("SELECT 1").first();
		return Response.json({
			origin: env.API_ORIGIN,
			search: env.FEATURES.search,
			result,
		});
	},
} satisfies ExportedHandler<Env>;
```

The Cloudflare Vite plugin writes `.cloudflare/types/index.d.ts` during development and builds. Outside the Vite workflow, `cf workers types` writes the same file.

TypeScript wildcard patterns skip dot-prefixed directories, so include the generated directory explicitly. The `.ts` extensions in the examples on this page also need `allowImportingTsExtensions`:

`tsconfig.json`:

```json
{
	"compilerOptions": {
		"allowImportingTsExtensions": true,
		"noEmit": true
	},
	"include": ["src", "cloudflare.config.ts", ".cloudflare/types"]
}
```

The builder API includes these methods:

| Area | Builder methods |
| --- | --- |
| Inline values | `text`, `json`, `secret` |
| Storage and data | `d1`, `kv`, `r2`, `hyperdrive`, `analyticsEngineDataset`, `artifacts`, `pipeline` |
| AI and media | `ai`, `aiSearch`, `aiSearchNamespace`, `agentMemory`, `browser`, `images`, `media`, `stream`, `vectorize` |
| Messaging | `queue`, `sendEmail` |
| Worker composition | `assets`, `dispatchNamespace`, `durableObject`, `worker`, `workerLoader`, `workflow` |
| Network and security | `federatedCredential`, `mtlsCertificate`, `oidcToken`, `rateLimit`, `secretsStoreSecret`, `vpcNetwork`, `vpcService` |
| Platform metadata | `flagship`, `logfwdr`, `versionMetadata` |

Required options differ by binding. TypeScript completion shows the options for each builder.

### Type cross-Worker bindings

`bindings.worker()`, `bindings.durableObject()`, and `bindings.workflow()` accept a Worker name or a Worker definition. Import a Worker definition to validate its export names at compile time.

For example, an API Worker can export its definition:

Select a highlighted line to show its type and description below it.

api/cloudflare.config.ts

import { defineConfig, defineWorker, exports } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

#### defineWorker

```ts
export const apiWorker = defineWorker({
```

`defineWorker`: function

`defineWorker<T extends ConfigInput<WorkerConfig>>(config: T): T;`

Defines a Worker configuration that you can pass to `worker` in `defineConfig()`. Pass a Worker configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

#### Options (21)

- `name: string`: The name of the Worker.
- `compatibilityDate: string`: The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.
- `compatibilityFlags?: string[]`: [Compatibility flags](https://developers.cloudflare.com/workers/configuration/compatibility-flags/) that turn individual runtime behavior changes on or off, regardless of `compatibilityDate`.
- `entrypoint?: string | WorkerModule`: The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.
- `assets?: { /** * How requests for HTML files are handled. Refer to * [HTML handling](https://developers.cloudflare.com/workers/static-assets/routing/advanced/html-handling/). * * @default "auto-trailing-slash" */ htmlHandling?: "auto-trailing-slash" | "drop-trailing-slash" | "force-trailing-slash" | "none"; /** * How requests that do not match an asset are handled. Refer to * [Routing behavior](https://developers.cloudflare.com/workers/static-assets/#routing-behavior). * * @default "none" */ notFoundHandling?: "single-page-application" | "404-page" | "none"; /** * The URL path prefix that assets are served from, such as `"/docs"`. * Refer to * [Serving a subdirectory](https://developers.cloudflare.com/workers/static-assets/routing/advanced/serving-a-subdirectory/). * * @default "/" */ basePath?: string; /** * Whether requests * [invoke the Worker first](https://developers.cloudflare.com/workers/static-assets/routing/worker-script/#run-your-worker-script-first), * before assets are matched. `true` applies to all requests, and path * patterns to matching requests. Patterns prefixed with `!` are excluded. * * @default false * * @example * ```ts * runWorkerFirst: ["/api/*", "!/api/docs/*"] * ``` */ runWorkerFirst?: string[] | boolean; }`: How requests are routed to the Worker's [static assets](https://developers.cloudflare.com/workers/static-assets/). The build tool determines which files are assets.
- `domains?: Array<string | CustomDomain>`: [Custom domains](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/) that serve the Worker. A string serves production traffic. Use a `CustomDomain` object to also, or only, serve Previews. Domain settings are applied when the Worker is deployed. Preview uploads use the existing domains without applying them.
- `triggers?: Trigger[]`: Event triggers that invoke the Worker: fetch routes, queue consumers, cron schedules, Email Routing addresses, and raw sockets. Create entries with `triggers.fetch()`, `triggers.queue()`, `triggers.scheduled()`, `triggers.email()`, or `triggers.connect()`. Refer to [Declare triggers](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-triggers).
- `tailConsumers?: Array<{ /** The name of the Tail Worker. */ worker: string; }>`: [Tail Workers](https://developers.cloudflare.com/workers/observability/logs/tail-workers/) that receive the Worker's tail events in their `tail()` handler.
- `cache?: { /** Whether caching is enabled. */ enabled: boolean; /** * Whether cached responses are shared between Worker versions. * * @default false */ crossVersionCache?: boolean; }`: [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/) settings for the Worker.
- `placement?: { /** The placement mode. */ mode: "off" | "smart"; /** A location hint that Smart Placement uses to place the Worker. */ hint?: string; } | { /** The placement mode. */ mode?: "targeted"; /** * The cloud region to run the Worker near, such as `"aws:us-east-1"`. */ region: string; } | { /** The placement mode. */ mode?: "targeted"; /** * The host and port to run the Worker near, such as * `"db.example.com:5432"`. */ host: string; } | { /** The placement mode. */ mode?: "targeted"; /** The hostname to run the Worker near, such as `"api.example.com"`. */ hostname: string; }`: [Placement](https://developers.cloudflare.com/workers/configuration/placement/) settings, which control where the Worker runs.
- `limits?: { /** The maximum CPU time per invocation, in milliseconds. */ cpuMs?: number; /** The maximum number of subrequests per invocation. */ subrequests?: number; }`: [Limits](https://developers.cloudflare.com/workers/platform/limits/) for each invocation of the Worker. They are enforced when deployed, not during local development.
- `logpush?: boolean`: Whether the Worker's trace events are sent to [Workers Logpush](https://developers.cloudflare.com/workers/observability/logs/logpush/). This does not create a Logpush job.
- `observability?: { /** Whether logs are enabled. Shorthand for `logs.enabled`. */ enabled?: boolean; /** * The fraction of requests that are logged, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether query strings are removed from request URLs in logs and traces. * * @default false */ redactQueryString?: boolean; /** [Workers Issues](https://developers.cloudflare.com/workers/observability/issues/) settings. */ issues?: { /** Whether Issues are enabled. */ enabled?: boolean; }; /** * [Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/) * settings. */ logs?: { /** Whether logs are enabled. */ enabled?: boolean; /** * The fraction of requests that are logged, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether [invocation logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs) * are recorded. * * @default true */ invocationLogs?: boolean; /** * Whether logs are stored by Cloudflare, where they can be queried in the * dashboard. * * @default true */ persist?: boolean; /** * The names of the * [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) * that logs are exported to. */ destinations?: string[]; }; /** * [Tracing](https://developers.cloudflare.com/workers/observability/traces/) * settings. */ traces?: { /** Whether traces are enabled. */ enabled?: boolean; /** * The fraction of requests that are traced, from `0` to `1`. * * @default 1 */ headSamplingRate?: number; /** * Whether traces are stored by Cloudflare, where they can be queried in * the dashboard. * * @default true */ persist?: boolean; /** * The names of the * [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) * that traces are exported to. */ destinations?: string[]; }; }`: [Observability](https://developers.cloudflare.com/workers/observability/) settings for the Worker's logs and traces.
- `access?: { /** * Simulated Access authentication for * [local development](https://developers.cloudflare.com/workers/configuration/cloudflare-access/#test-ctxaccess-locally). */ dev?: { /** The Access application audience tag (`aud`). */ aud: string; /** The identity returned by `ctx.access.getIdentity()`. */ identity?: Record<string, unknown>; }; }`: [Cloudflare Access](https://developers.cloudflare.com/workers/configuration/cloudflare-access/) settings for the Worker.
- `images?: { /** * Settings for * [transformation URLs](https://developers.cloudflare.com/images/optimization/transformations/url/#worker-configuration) * under `/cdn-cgi/image/`. */ urlTransformations?: { /** * Whether transformation URLs are enabled. Set it to `false` to disable * them, overriding any zone setting. */ enabled: boolean; /** * The origins that source images can be fetched from, without the * protocol, such as `"images.example.com"`, `"*.example.com"`, or * `"images.example.com/uploads/"`. When set, only these origins are * allowed, and the Worker's own zone is not implied. `["*"]` allows any * origin, which lets anyone use the Worker to transform images from any * site. Up to 10 entries. */ allowedOrigins?: string[]; }; }`: [Cloudflare Images](https://developers.cloudflare.com/images/) settings for the Worker. To use Images from the Worker's code, add an Images binding to `env`.
- `workersDev?: boolean`: Whether the Worker is served on its <a href="https://developers.cloudflare.com/workers/configuration/routing/workers-dev/">`workers.dev`</a> URL, `<name>.<subdomain>.workers.dev`. Defaults to `true` when the Worker has no fetch triggers or `domains`, and `false` otherwise.
- `previewUrls?: boolean`: Whether [Version URLs](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/), such as `<version-prefix>-<name>.<subdomain>.workers.dev`, and `workers.dev` Preview URLs are enabled. Defaults to the value of `workersDev`.
- `experimental?: { /** * [Tail Workers](https://developers.cloudflare.com/workers/observability/logs/tail-workers/) * that receive the Worker's tail events in their `tailStream()` handler. */ streamingTailConsumers?: Array<{ /** The name of the Tail Worker. */ worker: string; }>; /** * Whether the Worker is an internal-only first-party Worker. * * @internal */ firstPartyWorker?: boolean; }`: Experimental features. They may change or be removed without a major version bump.
- `unsafe?: { /** * Fields added to the Worker's upload metadata, which override fields set * by the rest of the config. */ metadata?: Record<string, unknown>; /** * Cap'n Proto schemas to upload with the Worker, as source schemas or a * compiled schema. */ capnp?: { /** The directory that `sourceSchemas` are resolved from. */ basePath: string; /** The paths of the `.capnp` source schemas. */ sourceSchemas: string[]; compiledSchema?: never; } | { basePath?: never; sourceSchemas?: never; /** The path of a compiled schema. */ compiledSchema: string; }; }`: Worker settings that this config does not model, passed through without validation.
- `env?: Record<string, Binding | false | null | undefined>`: Bindings on the Worker's `env` object, keyed by name. Create entries with the `bindings` methods, such as `bindings.kv()`. Entries set to `false`, `null`, or `undefined` are omitted, so bindings can be included conditionally. Refer to [Declare bindings](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-bindings).
- `exports?: Record<string, Export>`: Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

#### name

```ts
name: "api-worker",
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

#### worker

```ts
Admin: exports.worker(),
```

`worker`: builder

`worker(options?: WorkerEntrypointExportOptions): WorkerEntrypointExport;`

An [entrypoint](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/rpc/#named-entrypoints) that the Worker exports, either the default export or a `WorkerEntrypoint` class.

#### Options (1)

- `cache?: { /** Whether caching is enabled. */ enabled: boolean; }`: [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

#### durableObject, storage

```ts
Counter: exports.durableObject({ storage: "sqlite" }),
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectCreatedExportOptions<TContainer>): DurableObjectCreatedExport<TContainer>;`

A [Durable Object](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#define-a-durable-object-class) class that the Worker exports.

#### Options (4)

- `state?: "created"`: The lifecycle state of the class.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

`storage`: required

`storage: "sqlite" | "legacy-kv"`

The SQLite storage backend, recommended for new classes. The key-value storage backend, for namespaces that already use it.

},

});

#### defineConfig, worker

```ts
export default defineConfig({ worker: apiWorker });
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

#### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

A second Worker can import that definition:

Select a highlighted line to show its type and description below it.

web/cloudflare.config.ts

import { bindings, defineConfig } from "cf/config";

import { apiWorker } from "../api/cloudflare.config.ts";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

#### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

#### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

#### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

#### name

```ts
name: "web-worker",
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

#### worker

```ts
API: bindings.worker({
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
worker: apiWorker,
```

`worker`: required

`worker: TWorker`

The name or definition of the Worker to bind to. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.

#### exportName

```ts
exportName: "Admin",
```

`exportName`: optional

`exportName?: TExportName`

The name of the export to bind to. Defaults to the default export.

}),

#### durableObject

```ts
COUNTERS: bindings.durableObject({
```

`durableObject`: builder

`durableObject<TWorker extends WorkerReference, TExportName extends DurableObjectExportName<TWorker>>(options: DurableObjectBindingOptions<TWorker, TExportName>): DurableObjectBinding<TWorker, NoInfer<TExportName>>;`

A binding to a [Durable Object](https://developers.cloudflare.com/durable-objects/api/) class.

#### Options (2)

- `worker: TWorker`: The name or definition of the Worker that exports the class. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.
- `exportName: TExportName`: The exported class name of the Durable Object.

#### worker

```ts
worker: apiWorker,
```

`worker`: required

`worker: TWorker`

The name or definition of the Worker that exports the class. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.

#### exportName

```ts
exportName: "Counter",
```

`exportName`: required

`exportName: TExportName`

The exported class name of the Durable Object.

}),

},

},

});

Import the other configuration file with its `.ts` extension. Node.js loads `cloudflare.config.ts` with its own module resolution, which does not add extensions. An import without the extension fails with a `Cannot find module` error (`ERR_MODULE_NOT_FOUND`). Because API commands also load the nearest configuration file, the error breaks ordinary API commands in that directory too.

TypeScript rejects unknown export names. It also infers the `API` Remote Procedure Call (RPC) methods and the Durable Object stub type from the imported entrypoint.

Use a Worker name when the target definition cannot be imported. TypeScript can validate the binding shape, but it cannot validate the remote export name.

## Declare triggers

Each `triggers` method returns a typed event declaration. Add these values to the `worker.triggers` array.

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { defineConfig, triggers } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

### name

```ts
name: "example-worker",
```

`name`: required

`name: string`

The name of the Worker.

### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

### triggers

```ts
triggers: [
```

`triggers`: optional

`triggers?: Trigger[]`

Event triggers that invoke the Worker: fetch routes, queue consumers, cron schedules, Email Routing addresses, and raw sockets. Create entries with `triggers.fetch()`, `triggers.queue()`, `triggers.scheduled()`, `triggers.email()`, or `triggers.connect()`. Refer to [Declare triggers](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-triggers).

### fetch

```ts
triggers.fetch({
```

`fetch`: builder

`fetch(options: FetchTriggerOptions): FetchTrigger;`

A trigger that invokes the Worker's `fetch()` handler for requests that match a [route](https://developers.cloudflare.com/workers/configuration/routing/routes/).

### Options (2)

- `pattern: string`: The [route](https://developers.cloudflare.com/workers/configuration/routing/routes/) pattern, such as `"example.com/*"`.
- `zone?: string`: The name or ID of the zone that the pattern belongs to. Required when the pattern is ambiguous.

### pattern

```ts
pattern: "api.example.com/*",
```

`pattern`: required

`pattern: string`

The [route](https://developers.cloudflare.com/workers/configuration/routing/routes/) pattern, such as `"example.com/*"`.

### zone

```ts
zone: "example.com",
```

`zone`: optional

`zone?: string`

The name or ID of the zone that the pattern belongs to. Required when the pattern is ambiguous.

}),

### queue

```ts
triggers.queue({
```

`queue`: builder

`queue(options: QueueConsumerTriggerOptions): QueueConsumerTrigger;`

A trigger that invokes the Worker's `queue()` handler when messages arrive on a [queue](https://developers.cloudflare.com/queues/).

### Options (8)

- `name: string`: The name of the queue to consume.
- `deadLetterQueue?: string`: The name of the [dead letter queue](https://developers.cloudflare.com/queues/configuration/dead-letter-queues/) for messages that fail to be consumed.
- `maxBatchSize?: number`: The maximum number of messages per batch.
- `maxBatchTimeout?: number`: The maximum number of seconds to wait to fill a batch with messages.
- `maxConcurrency?: number`: The maximum number of concurrent consumer invocations. If unset, the consumer scales to keep up with the message backlog. Refer to [Consumer concurrency](https://developers.cloudflare.com/queues/configuration/consumer-concurrency/).
- `maxRetries?: number`: The maximum number of retries for each message.
- `retryDelay?: number`: The number of seconds to wait before retrying a message.
- `visibilityTimeoutMs?: number`: The number of milliseconds before pulled messages become visible again.

### name

```ts
name: "application-jobs",
```

`name`: required

`name: string`

The name of the queue to consume.

### maxBatchSize

```ts
maxBatchSize: 10,
```

`maxBatchSize`: optional

`maxBatchSize?: number`

The maximum number of messages per batch.

### maxRetries

```ts
maxRetries: 3,
```

`maxRetries`: optional

`maxRetries?: number`

The maximum number of retries for each message.

}),

### scheduled, schedule

```ts
triggers.scheduled({ schedule: "0 * * * *" }),
```

`scheduled`: builder

`scheduled(options: ScheduledTriggerOptions): ScheduledTrigger;`

A trigger that invokes the Worker's `scheduled()` handler on a [cron schedule](https://developers.cloudflare.com/workers/configuration/cron-triggers/).

### Options (1)

- `schedule: string`: The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

`schedule`: required

`schedule: string`

The [cron expression](https://developers.cloudflare.com/workers/configuration/cron-triggers/#supported-cron-expressions) that sets the schedule, such as `"0 * * * *"`.

### email, addresses

```ts
triggers.email({ addresses: ["support@example.com"] }),
```

`email`: builder

`email(options: EmailTriggerOptions): EmailTrigger;`

A trigger that invokes the Worker's `email()` handler for email that [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) receives at the given addresses.

### Options (1)

- `addresses: string[]`: The [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) addresses that the Worker handles. Each entry is a recipient address, such as `"support@example.com"`, or a catch-all, such as `"*@example.com"`.

`addresses`: required

`addresses: string[]`

The [Email Routing](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) addresses that the Worker handles. Each entry is a recipient address, such as `"support@example.com"`, or a catch-all, such as `"*@example.com"`.

### connect, protocol, port

```ts
triggers.connect({ protocol: "tcp", port: 5432 }),
```

`connect`: builder

`connect(options: ConnectTriggerOptions): ConnectTrigger;`

A trigger that invokes the Worker's <a href="https://developers.cloudflare.com/workers/runtime-apis/handlers/connect/">`connect()` handler</a> for TCP or UDP connections on a port.

### Options (6)

- `port: number`: The port to listen on.
- `address?: string`: The address to bind to.
- `protocol: "tcp"`: The transport protocol.
- `protocol: "udp"`: The transport protocol.
- `idleTimeoutMs?: number`: The idle timeout in milliseconds after which a peer flow is closed.
- `maxPendingBytes?: number`: The maximum number of pending datagram bytes per peer flow.

`protocol`: required

`protocol: "tcp" | "udp"`

The transport protocol.

`port`: required

`port: number`

The port to listen on.

],

},

});

The builder provides these trigger methods:

| Method | Event |
| --- | --- |
| `fetch` | A route receives HTTP traffic |
| `queue` | A queue delivers messages |
| `scheduled` | A cron schedule runs |
| `email` | Email Routing receives matching email |
| `connect` | TCP or UDP traffic reaches the configured port |

Set `protocol` to `"tcp"` or `"udp"` in `triggers.connect()`. UDP triggers also accept `idleTimeoutMs` and `maxPendingBytes`.

Triggers control which events invoke a Worker. They do not create `env` bindings. TypeScript checks the options for each trigger, while Workers runtime types provide the handler signatures.

## Declare exports

The `worker.exports` map describes how the platform manages module exports. Each key must match the `default` export or a named class exported by the entrypoint.

Use `exports.worker()` to configure a `WorkerEntrypoint`. It accepts an optional per-entrypoint cache setting. Use `exports.durableObject()` to declare a Durable Object class and its lifecycle state. Use `exports.workflow()` to declare a class that extends `WorkflowEntrypoint`.

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { defineConfig, exports } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

### name

```ts
name: "example-worker",
```

`name`: required

`name: string`

The name of the Worker.

### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

### exports

```ts
exports: {
```

`exports`: optional

`exports?: Record<string, Export>`

Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

### worker, cache, enabled

```ts
default: exports.worker({ cache: { enabled: false } }),
```

`worker`: builder

`worker(options?: WorkerEntrypointExportOptions): WorkerEntrypointExport;`

An [entrypoint](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/rpc/#named-entrypoints) that the Worker exports, either the default export or a `WorkerEntrypoint` class.

### Options (1)

- `cache?: { /** Whether caching is enabled. */ enabled: boolean; }`: [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

`cache`: optional

`cache?: { /** Whether caching is enabled. */ enabled: boolean; }`

[Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

`enabled`: required

`enabled: boolean`

Whether caching is enabled.

### worker, cache, enabled

```ts
Admin: exports.worker({ cache: { enabled: true } }),
```

`worker`: builder

`worker(options?: WorkerEntrypointExportOptions): WorkerEntrypointExport;`

An [entrypoint](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/rpc/#named-entrypoints) that the Worker exports, either the default export or a `WorkerEntrypoint` class.

### Options (1)

- `cache?: { /** Whether caching is enabled. */ enabled: boolean; }`: [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

`cache`: optional

`cache?: { /** Whether caching is enabled. */ enabled: boolean; }`

[Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/#per-entrypoint-caching) settings for the entrypoint, which override the Worker's `cache` settings.

`enabled`: required

`enabled: boolean`

Whether caching is enabled.

### durableObject, storage

```ts
Counter: exports.durableObject({ storage: "sqlite" }),
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectCreatedExportOptions<TContainer>): DurableObjectCreatedExport<TContainer>;`

A [Durable Object](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#define-a-durable-object-class) class that the Worker exports.

### Options (4)

- `state?: "created"`: The lifecycle state of the class.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

`storage`: required

`storage: "sqlite" | "legacy-kv"`

The SQLite storage backend, recommended for new classes. The key-value storage backend, for namespaces that already use it.

### workflow

```ts
OrderWorkflow: exports.workflow({
```

`workflow`: builder

`workflow(options: WorkflowExportOptions): WorkflowExport;`

A [Workflow](https://developers.cloudflare.com/workflows/build/workers-api/#declare-workflows-in-exports) that the Worker exports. The export must be a class that extends `WorkflowEntrypoint`.

### Options (7)

- `events?: ArtifactsEventSubscription[]`: The [Artifacts events](https://developers.cloudflare.com/artifacts/guides/event-subscriptions/) that start instances of the Workflow.
- `name: string`: The name of the Workflow.
- `limits?: { /** * The maximum number of * [steps](https://developers.cloudflare.com/workflows/build/workers-api/#workflow-step-limits) * that an instance can run. */ steps?: number; }`: Limits for instances of the Workflow.
- `concurrency?: { /** * The maximum number of instances that can * [run at the same time](https://developers.cloudflare.com/workflows/build/concurrency-limits/#per-workflow-concurrency-limits). */ limit?: number; }`: Concurrency settings for the Workflow.
- `schedules?: string | string[]`: [Cron schedules](https://developers.cloudflare.com/workflows/build/trigger-workflows/#schedule-a-workflow-directly) that start instances of the Workflow.
- `defaultRetention?: { /** * The retention period for instances that completed successfully or were * terminated. */ successRetention?: number | string; /** The retention period for instances that errored. */ errorRetention?: number | string; }`: The [default retention](https://developers.cloudflare.com/workflows/build/workers-api/#default-instance-retention) for instances of the Workflow, used when an instance does not set its own. Values are milliseconds or a duration string, such as `"3 days"`.
- `jurisdiction?: (typeof WORKFLOW_JURISDICTIONS)[number]`: The [jurisdiction](https://developers.cloudflare.com/workflows/reference/data-location/) that the Workflow's instances run and store data in. It cannot be changed after the Workflow is created.

### name

```ts
name: "order-workflow",
```

`name`: required

`name: string`

The name of the Workflow.

### limits, steps

```ts
limits: { steps: 100 },
```

`limits`: optional

`limits?: { /** * The maximum number of * [steps](https://developers.cloudflare.com/workflows/build/workers-api/#workflow-step-limits) * that an instance can run. */ steps?: number; }`

Limits for instances of the Workflow.

`steps`: optional

`steps?: number`

The maximum number of [steps](https://developers.cloudflare.com/workflows/build/workers-api/#workflow-step-limits) that an instance can run.

### concurrency, limit

```ts
concurrency: { limit: 10 },
```

`concurrency`: optional

`concurrency?: { /** * The maximum number of instances that can * [run at the same time](https://developers.cloudflare.com/workflows/build/concurrency-limits/#per-workflow-concurrency-limits). */ limit?: number; }`

Concurrency settings for the Workflow.

`limit`: optional

`limit?: number`

The maximum number of instances that can [run at the same time](https://developers.cloudflare.com/workflows/build/concurrency-limits/#per-workflow-concurrency-limits).

### defaultRetention

```ts
defaultRetention: {
```

`defaultRetention`: optional

`defaultRetention?: { /** * The retention period for instances that completed successfully or were * terminated. */ successRetention?: number | string; /** The retention period for instances that errored. */ errorRetention?: number | string; }`

The [default retention](https://developers.cloudflare.com/workflows/build/workers-api/#default-instance-retention) for instances of the Workflow, used when an instance does not set its own. Values are milliseconds or a duration string, such as `"3 days"`.

### successRetention

```ts
successRetention: "3 days",
```

`successRetention`: optional

`successRetention?: number | string`

The retention period for instances that completed successfully or were terminated.

### errorRetention

```ts
errorRetention: "7 days",
```

`errorRetention`: optional

`errorRetention?: number | string`

The retention period for instances that errored.

},

}),

},

},

});

The builders describe exported code. They do not create JavaScript exports. The entrypoint must still export `Admin`, `Counter`, and `OrderWorkflow`.

`exports.workflow()` requires a `name`, which must be unique within the account. It also accepts `limits.steps`, `concurrency.limit` to cap how many instances of the Workflow run at the same time (refer to [Concurrency limits](https://developers.cloudflare.com/workflows/build/concurrency-limits/#per-workflow-concurrency-limits)), `schedules` for cron schedules that start instances, `defaultRetention`, and `jurisdiction`. Retention values accept milliseconds or a duration string, such as `"3 days"`. `jurisdiction` restricts where the instances of the Workflow run and store data, and cannot be changed after the Workflow is created. Refer to [Data location](https://developers.cloudflare.com/workflows/reference/data-location/).

To bind to a Workflow, from the same Worker or another one, use `bindings.workflow()`. It requires the Workflow's `name`, the `worker` that defines it (a Worker name or a Worker definition), and the `exportName` of its class, such as `bindings.workflow({ name: "order-workflow", worker: "example-worker", exportName: "OrderWorkflow" })`.

### Manage Durable Object lifecycle

The `exports` map replaces an ordered Durable Object migration history. Keep live classes in the map. Add temporary tombstones when a class is deleted, renamed, or transferred.

The key of each entry is the Durable Object class name. The `state` field selects the valid lifecycle options:

| State | Purpose |
| --- | --- |
| `created` or omitted | Declares a live class with `sqlite` or `legacy-kv` storage |
| `deleted` | Retires a namespace after its class is removed |
| `renamed` | Renames the key to the live class named by `renamedTo` |
| `expecting-transfer` | Prepares the destination Worker to receive a namespace from `transferFrom` |
| `transferred` | Transfers ownership to the same-account Worker named by `transferredTo` |

Use `sqlite` for new classes. A live or incoming class that uses `sqlite` can attach a Container definition. You cannot attach a Container to a `legacy-kv` class or a tombstone.

#### Distinguish exports from bindings

Exports and bindings serve different purposes:

| Configuration | Purpose |
| --- | --- |
| `exports.Counter` | Declares the class and manages its namespace lifecycle |
| `env.COUNTERS` | Injects a namespace binding under `env.COUNTERS` |
| `ctx.exports.Counter` | Accesses a class exported by the same Worker without an `env` binding |

Live Durable Object exports become typed properties on `ctx.exports`. A Worker does not need an `env` binding to call its own class.

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { defineConfig, exports } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

##### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

##### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

##### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

##### name

```ts
name: "counter-worker",
```

`name`: required

`name: string`

The name of the Worker.

##### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

##### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

##### compatibilityFlags

```ts
compatibilityFlags: ["enable_ctx_exports"],
```

`compatibilityFlags`: optional

`compatibilityFlags?: string[]`

[Compatibility flags](https://developers.cloudflare.com/workers/configuration/compatibility-flags/) that turn individual runtime behavior changes on or off, regardless of `compatibilityDate`.

##### exports

```ts
exports: {
```

`exports`: optional

`exports?: Record<string, Export>`

Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

##### durableObject, storage

```ts
Counter: exports.durableObject({ storage: "sqlite" }),
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectCreatedExportOptions<TContainer>): DurableObjectCreatedExport<TContainer>;`

A [Durable Object](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#define-a-durable-object-class) class that the Worker exports.

##### Options (4)

- `state?: "created"`: The lifecycle state of the class.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

`storage`: required

`storage: "sqlite" | "legacy-kv"`

The SQLite storage backend, recommended for new classes. The key-value storage backend, for namespaces that already use it.

},

},

});

`src/index.js`:

```js
import { DurableObject } from "cloudflare:workers";

export class Counter extends DurableObject {
	getValue() {
		return this.ctx.storage.get("value");
	}
}

export default {
	async fetch(_request, _env, ctx) {
		const id = ctx.exports.Counter.idFromName("global");
		const stub = ctx.exports.Counter.get(id);
		return Response.json({ value: await stub.getValue() });
	},
};
```

`src/index.ts`:

```ts
import { DurableObject } from "cloudflare:workers";

export class Counter extends DurableObject {
	getValue() {
		return this.ctx.storage.get<number>("value");
	}
}

export default {
	async fetch(_request, _env, ctx) {
		const id = ctx.exports.Counter.idFromName("global");
		const stub = ctx.exports.Counter.get(id);
		return Response.json({ value: await stub.getValue() });
	},
} satisfies ExportedHandler<Env>;
```

The generated types include live and incoming Durable Object exports. Tombstones do not appear on `ctx.exports`.

#### Rename or delete a class

A rename keeps the old name as a tombstone. The destination name must appear as a live entry in the same map. Remove the old class from the Worker code.

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { defineConfig, exports } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

##### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

##### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

##### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

##### name

```ts
name: "counter-worker",
```

`name`: required

`name: string`

The name of the Worker.

##### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

##### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

##### exports

```ts
exports: {
```

`exports`: optional

`exports?: Record<string, Export>`

Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

##### durableObject, storage

```ts
Counter: exports.durableObject({ storage: "sqlite" }),
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectCreatedExportOptions<TContainer>): DurableObjectCreatedExport<TContainer>;`

A [Durable Object](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#define-a-durable-object-class) class that the Worker exports.

##### Options (4)

- `state?: "created"`: The lifecycle state of the class.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

`storage`: required

`storage: "sqlite" | "legacy-kv"`

The SQLite storage backend, recommended for new classes. The key-value storage backend, for namespaces that already use it.

##### durableObject

```ts
OldCounter: exports.durableObject({
```

`durableObject`: builder

`durableObject(options: DurableObjectRenamedExportOptions): DurableObjectRenamedExport;`

A Durable Object class [renamed](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#rename-a-durable-object-class) to the live class named by `renamedTo`.

##### Options (2)

- `state: "renamed"`: The lifecycle state of the class.
- `renamedTo: string`: The new name of the class, which must have a live entry in `exports`.

##### state

```ts
state: "renamed",
```

`state`: required

`state: "renamed"`

The lifecycle state of the class.

##### renamedTo

```ts
renamedTo: "Counter",
```

`renamedTo`: required

`renamedTo: string`

The new name of the class, which must have a live entry in `exports`.

}),

##### durableObject, state

```ts
UnusedCounter: exports.durableObject({ state: "deleted" }),
```

`durableObject`: builder

`durableObject(options: DurableObjectDeletedExportOptions): DurableObjectDeletedExport;`

A deleted Durable Object class, whose namespace and data are [permanently deleted](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#delete-a-durable-object-class).

##### Options (1)

- `state: "deleted"`: The lifecycle state of the class.

`state`: required

`state: "deleted"`

The lifecycle state of the class.

},

},

});

Before you delete a namespace, remove every binding to that class. The uploaded Worker must not export a class marked as `deleted`.

Deployment responses identify stale tombstones that are safe to remove. Keep each tombstone until it appears in that response, then remove it from the map. You do not need to retain the complete migration history.

#### Transfer a class between Workers

A namespace transfer uses two deployments. Both Workers must use the same Cloudflare account.

First, deploy the destination Worker with an incoming live entry:

Select a highlighted line to show its type and description below it.

destination/cloudflare.config.ts

import { defineConfig, exports } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

##### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

##### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

##### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

##### name

```ts
name: "destination-worker",
```

`name`: required

`name: string`

The name of the Worker.

##### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

##### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

##### exports

```ts
exports: {
```

`exports`: optional

`exports?: Record<string, Export>`

Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

##### durableObject

```ts
Counter: exports.durableObject({
```

`durableObject`: builder

`durableObject<TContainer extends ContainerDefinition | undefined = undefined>(options: DurableObjectExpectingTransferExportOptions<TContainer>): DurableObjectExpectingTransferExport<TContainer>;`

A Durable Object class that [receives](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#transfer-a-durable-object-class-between-workers) a namespace from another Worker. It becomes a live class when the other Worker deploys its `"transferred"` entry.

##### Options (5)

- `state: "expecting-transfer"`: The lifecycle state of the class.
- `transferFrom: string`: The name of the Worker to transfer the namespace from.
- `storage: "sqlite"`: The SQLite storage backend, recommended for new classes.
- `container?: TContainer`: The Container application to attach to the Durable Object, from `defineContainer()`.
- `storage: "legacy-kv"`: The key-value storage backend, for namespaces that already use it.

##### state

```ts
state: "expecting-transfer",
```

`state`: required

`state: "expecting-transfer"`

The lifecycle state of the class.

##### storage

```ts
storage: "sqlite",
```

`storage`: required

`storage: "sqlite" | "legacy-kv"`

The SQLite storage backend, recommended for new classes. The key-value storage backend, for namespaces that already use it.

##### transferFrom

```ts
transferFrom: "source-worker",
```

`transferFrom`: required

`transferFrom: string`

The name of the Worker to transfer the namespace from.

}),

},

},

});

Then deploy the source Worker with a transfer tombstone:

Select a highlighted line to show its type and description below it.

source/cloudflare.config.ts

import { defineConfig, exports } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

##### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

##### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

##### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

##### name

```ts
name: "source-worker",
```

`name`: required

`name: string`

The name of the Worker.

##### entrypoint

```ts
entrypoint,
```

`entrypoint`: optional

`entrypoint?: string | WorkerModule`

The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets.

##### compatibilityDate

```ts
compatibilityDate: "<COMPATIBILITY_DATE>",
```

`compatibilityDate`: required

`compatibilityDate: string`

The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date.

##### exports

```ts
exports: {
```

`exports`: optional

`exports?: Record<string, Export>`

Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-exports).

##### durableObject

```ts
Counter: exports.durableObject({
```

`durableObject`: builder

`durableObject(options: DurableObjectTransferredExportOptions): DurableObjectTransferredExport;`

A Durable Object class whose namespace is [transferred](https://developers.cloudflare.com/durable-objects/reference/durable-objects-migrations/#transfer-a-durable-object-class-between-workers) to another Worker in the same account. The other Worker must first deploy an `"expecting-transfer"` entry.

##### Options (2)

- `state: "transferred"`: The lifecycle state of the class.
- `transferredTo: string`: The name of the Worker to transfer the namespace to.

##### state

```ts
state: "transferred",
```

`state`: required

`state: "transferred"`

The lifecycle state of the class.

##### transferredTo

```ts
transferredTo: "destination-worker",
```

`transferredTo`: required

`transferredTo: string`

The name of the Worker to transfer the namespace to.

}),

},

},

});

Lifecycle changes take effect when a version is deployed, not when it is uploaded. Deploy an export-changing version to 100% of traffic before you split traffic with other versions. The platform rejects split deployments whose versions disagree about `exports`.

### Attach a Container

Define a Container once. Reference it from a Durable Object export and add it to the top-level `containers` array.

Select a highlighted line to show its type and description below it.

cloudflare.config.ts

import { bindings, defineConfig, defineContainer, exports } from "cf/config";

import \* as entrypoint from "./src/index.ts" with { type: "cf-worker" };

#### defineContainer

```ts
const imageProcessor = defineContainer({
```

`defineContainer`: function

`defineContainer<T extends ConfigInput<ContainerConfig>>(config: T): T;`

Defines a Container application that you can list in `containers` in `defineConfig()` or attach to a Durable Object export with its `container` option.

name: "image-processor",

image: { dockerfile: "./Dockerfile" },

instanceType: "lite",

maxInstances: 1,

});

#### defineConfig

```ts
export default defineConfig({
```

`defineConfig`: function

`defineConfig<T extends ConfigInput<CloudflareConfig>>(config: T): T;`

Defines the default export of `cloudflare.config.ts`. Pass a configuration object, a promise that resolves to one, or a function that receives the config context (`isPreview` and `mode`) and returns either.

#### Options (4)

- `accountId?: string`: The ID of the Cloudflare account to use. The `CLOUDFLARE_ACCOUNT_ID` environment variable takes precedence, but a deploy fails if they differ.
- `complianceRegion?: "public" | "fedramp-high"`: The compliance region to use for API requests. The `CLOUDFLARE_COMPLIANCE_REGION` environment variable takes precedence.
- `worker?: ConfigInput<WorkerConfig>`: The project's Worker.
- `containers?: ConfigInput<ContainerConfig>[]`: The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

#### worker

```ts
worker: {
```

`worker`: optional

`worker?: ConfigInput<WorkerConfig>`

The project's Worker.

#### name

```ts
name: "image-worker",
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
ImageProcessor: exports.durableObject({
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

`storage: "sqlite" | "legacy-kv"`

The SQLite storage backend, recommended for new classes. The key-value storage backend, for namespaces that already use it.

#### container

```ts
container: imageProcessor,
```

`container`: optional

`container?: TContainer`

The Container application to attach to the Durable Object, from `defineContainer()`.

}),

},

#### env

```ts
env: {
```

`env`: optional

`env?: Record<string, Binding | false | null | undefined>`

Bindings on the Worker's `env` object, keyed by name. Create entries with the `bindings` methods, such as `bindings.kv()`. Entries set to `false`, `null`, or `undefined` are omitted, so bindings can be included conditionally. Refer to [Declare bindings](https://developers.cloudflare.com/cf/projects/cloudflare-config/#declare-bindings).

#### durableObject

```ts
IMAGE_PROCESSOR: bindings.durableObject({
```

`durableObject`: builder

`durableObject<TWorker extends WorkerReference, TExportName extends DurableObjectExportName<TWorker>>(options: DurableObjectBindingOptions<TWorker, TExportName>): DurableObjectBinding<TWorker, NoInfer<TExportName>>;`

A binding to a [Durable Object](https://developers.cloudflare.com/durable-objects/api/) class.

#### Options (2)

- `worker: TWorker`: The name or definition of the Worker that exports the class. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.
- `exportName: TExportName`: The exported class name of the Durable Object.

#### worker

```ts
worker: "image-worker",
```

`worker`: required

`worker: TWorker`

The name or definition of the Worker that exports the class. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead.

#### exportName

```ts
exportName: "ImageProcessor",
```

`exportName`: required

`exportName: TExportName`

The exported class name of the Durable Object.

}),

},

},

#### containers

```ts
containers: [imageProcessor],
```

`containers`: optional

`containers?: ConfigInput<ContainerConfig>[]`

The project's [Container](https://developers.cloudflare.com/containers/) applications. Link each one to a Durable Object with the `container` option of `exports.durableObject()`.

});

Container names must be unique. Each Container can be linked to only one Durable Object export.

`cf deploy` applies supported Container application changes. `cf workers versions create` prepares images for Durable Object-managed Containers, but it does not apply Container applications.

## Set account defaults

Set `accountId` and `complianceRegion` at the top level of the default export. Supported compliance regions are `public` and `fedramp-high`.

For API commands, `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_COMPLIANCE_REGION` override these values. When neither the environment nor the configuration sets an account, `cf` resolves one from your credentials. For the full order, refer to [Select an account](https://developers.cloudflare.com/cf/get-started/#select-an-account).

For commands that deploy Build Output (`cf deploy`, `cf previews deploy`, `cf workers versions create`, and `cf workers triggers deploy`), `cf` reads `accountId` and `complianceRegion` from the Build Output instead of re-evaluating `cloudflare.config.ts`. If `CLOUDFLARE_ACCOUNT_ID` or `CLOUDFLARE_COMPLIANCE_REGION` is set to a different value from what Build Output recorded, the command fails before making any API requests, including with `--dry-run`.

`cf` searches from the current directory toward the filesystem root and uses the nearest `cloudflare.config.ts` file.

When an API command reads account defaults, `cf` executes the module and resolves the default export. If the default export is a function, `cf` calls it with `isPreview: false` and the mode passed with `--mode`. Without `--mode`, the mode is `undefined`, while a Vite build of the same project uses `production`. If `accountId` depends on the mode, pass `--mode` explicitly to API commands so they target the same account as your builds.

API commands do not evaluate nested `worker` or `containers` factories, and they do not validate Worker fields. Syntax errors, import errors, and top-level runtime errors in the module still break them.

## Select a mode

Pass `--mode <NAME>`, or `-m <NAME>`, to evaluate function-form configuration for a named mode. Project commands also pass the mode to the build:

```sh
cf build --mode staging
cf deploy --mode staging
```

When you omit `--mode`, the default depends on the tool that evaluates the configuration:

| Command | Default mode |
| --- | --- |
| `cf dev` with the Cloudflare Vite plugin | `development` |
| `cf build`, `cf deploy`, and other commands that build with Vite | `production` |
| `vitest` with the Workers Vitest integration | `test` |
| Commands that build with Wrangler | `undefined` |
| API commands, such as `cf d1 list` | `undefined` |

When `cf` runs a framework's own command, only Vite and Astro accept `--mode`. For other frameworks, the command stops with an error that says the detected command does not currently support `--mode`.

Build Output records the mode in its root `config.json`. A deploy with `--prebuilt` uses the recorded mode unless you pass `--mode`, which must match it. For the rule and examples, refer to [Deploy a prebuilt build](https://developers.cloudflare.com/cf/projects/#deploy-a-prebuilt-build).
