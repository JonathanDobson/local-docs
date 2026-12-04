# OpenTelemetry JavaScript 3.1.2 (SDK + contrib instrumentations)

OpenTelemetry's JavaScript implementation for Node.js and browsers: the API, the SDK
(traces, metrics, logs), OTLP exporters, and the contrib instrumentation libraries
(Express, HTTP, pg, AWS SDK, Lambda, and so on). This set covers **SDK 3.1.2**. The stable
packages are at 3.1.2 and the experimental packages (`sdk-node`, OTLP exporters,
`instrumentation`, `instrumentation-http`) at **0.302.0**; both come from the same commit.
It also covers **`@opentelemetry/api` 1.10.0** and the **opentelemetry-js-contrib**
packages at the `auto-instrumentations-node-v0.84.1` tag, which depends on
`sdk-node ^0.302.0`. Sources: the two GitHub repositories at those tags, plus the
rendered opentelemetry.io pages for JS, zero-code JS, SDK configuration and concepts
(an unversioned snapshot from 2026-12-04).

## Layout

| Folder | What it holds |
|---|---|
| `content/sdk/` | opentelemetry-js at v3.1.2. `doc/` has the developer guides (`tracing.md`, `metrics.md`, `context.md`, `propagation.md`, `esm-support.md`, `instrumentation-guide.md`, `exporter-guide.md`) and `doc/3.x/` holds the migration guide and announcement. `packages/` holds the stable packages and `experimental/packages/` the 0.x ones (sdk-node, OTLP exporters, instrumentation-http/grpc/fetch, Prometheus exporter). `api/` and `semantic-conventions/` hold those packages. Changelogs: `CHANGELOG.md` and `experimental/CHANGELOG.md`. |
| `content/contrib/` | opentelemetry-js-contrib. `packages/<name>/README.md` covers each instrumentation, propagator, resource detector and sampler. `PACKAGE-VERSIONS.md` gives each package's version at this tag. `CHANGELOG.md` is the repo-level changelog. |
| `content/website/languages/js/` | opentelemetry.io JS guides: getting started (Node.js, browser), instrumentation, exporters, sampling, resources, context, propagation, serverless, libraries. |
| `content/website/zero-code/js/` | Zero-code (automatic) instrumentation for Node.js, and its environment-variable configuration. |
| `content/website/languages/sdk-configuration/` | Language-neutral `OTEL_*` environment variables (general, OTLP exporter) and declarative (YAML file) configuration. |
| `content/website/concepts/` | Signals (traces, metrics, logs, baggage, profiles), context propagation, resources, sampling, semantic conventions, glossary. |

## Where to look for…

- **Getting started in Node.js** → `content/website/languages/js/getting-started/nodejs.md`
- **Zero-code auto-instrumentation** (`node --require @opentelemetry/auto-instrumentations-node/register`) → `content/contrib/packages/auto-instrumentations-node/README.md`, `content/website/zero-code/js/_index.md`
- **Environment variables** (`OTEL_SERVICE_NAME`, `OTEL_EXPORTER_OTLP_*`, `OTEL_NODE_RESOURCE_DETECTORS`, `OTEL_NODE_ENABLED_INSTRUMENTATIONS`) → `content/website/zero-code/js/configuration.md`, `content/website/languages/sdk-configuration/general.md` and `otlp-exporter.md`, `content/sdk/experimental/packages/opentelemetry-sdk-node/README.md`
- **`NodeSDK` setup in code** → `content/sdk/experimental/packages/opentelemetry-sdk-node/README.md`
- **Upgrading from SDK 2.x** → `content/sdk/doc/3.x/migration-guide.md`
- **Tracer provider, span processors, samplers** → `content/sdk/packages/sdk-trace/README.md`
- **Metrics (views, readers, aggregation)** → `content/sdk/doc/metrics.md`, `content/sdk/packages/sdk-metrics/README.md`
- **Logs** → `content/sdk/packages/sdk-logs/README.md`, `content/contrib/packages/instrumentation-pino/`, `instrumentation-winston/`, `instrumentation-bunyan/`
- **OTLP exporters** (http/json, http/protobuf, grpc) → `content/sdk/experimental/packages/exporter-trace-otlp-*/README.md`, `opentelemetry-exporter-metrics-otlp-*`, `exporter-logs-otlp-*`, and `content/website/languages/js/exporters.md`
- **A specific library's instrumentation** (Express, Koa, pg, mongoose, ioredis, undici, NestJS…) → `content/contrib/packages/instrumentation-<lib>/README.md`, with its version in `content/contrib/PACKAGE-VERSIONS.md`. Fastify is not here: its contrib instrumentation was removed in favour of `@fastify/otel` (see `content/contrib/archive/instrumentation-fastify/README.md`).
- **AWS**: `instrumentation-aws-sdk`, `instrumentation-aws-lambda`, `propagator-aws-xray`, `propagator-aws-xray-lambda`, `id-generator-aws-xray`, `sampler-aws-xray`, `resource-detector-aws` (all under `content/contrib/packages/`). Lambda guidance is in `content/website/languages/js/serverless.md`.
- **ESM / `--import` loader hooks** → `content/sdk/doc/esm-support.md`
- **Browser** → `content/website/languages/js/getting-started/browser.md`, `content/contrib/packages/auto-instrumentations-web/`, `content/sdk/experimental/packages/opentelemetry-instrumentation-fetch/`
- **Writing your own instrumentation** → `content/sdk/doc/instrumentation-guide.md`, `content/sdk/experimental/packages/opentelemetry-instrumentation/README.md`
- **What changed in a release** → `content/sdk/CHANGELOG.md` (stable), `content/sdk/experimental/CHANGELOG.md` (0.x)

## Version notes (SDK 3.x)

All from `content/sdk/doc/3.x/migration-guide.md` and `announcement.md`:

- The minimum Node.js version is **>=22.15.0** for every SDK package. `@opentelemetry/api` and `semantic-conventions` keep their wider ranges.
- **`@opentelemetry/sdk-trace` replaces `sdk-trace-base`, `sdk-trace-node` and `sdk-trace-web`.** The old READMEs in `packages/opentelemetry-sdk-trace-*` now only say the package has been removed. npm still shows `@opentelemetry/sdk-trace-base` "latest" at 2.12.x for that reason.
- **`@opentelemetry/api-logs` has been removed.** Its APIs moved into `@opentelemetry/api`, and `sdk-logs` is now stable (3.x).
- Packages ship **dual CJS/ESM** builds. Bundlers have new requirements for packages with platform-specific code.
- Removed packages: `propagator-jaeger`, `exporter-jaeger`, `shim-opentracing`, `shim-opencensus`.
- Experimental package numbers jumped from 0.223.x to **0.300.x** to mark the 3.x generation. 2.x gets high-severity and security fixes until 2027-09-30 (v2.12.x / 0.223.x).
- `sdk-node`, `instrumentation`, `instrumentation-http`, `exporter-prometheus`, `core`, `context-async-hooks` and `otlp-exporter-base` each have API changes; the migration guide has a section for each.
- Contrib packages are versioned independently and are not part of the "SDK 3" release. Even so, `auto-instrumentations-node` 0.84.1 is built on sdk-node 0.302.0.
- The **ADOT JS distro** (`@aws/aws-distro-opentelemetry-node-autoinstrumentation` 0.15.0; see the `adot` set) is still built on SDK 2.x.

## Search tips

- The "core" repo is opentelemetry-js, the "contrib" repo is opentelemetry-js-contrib. "Stable" packages are 1.x and above (now 3.x); "experimental" packages are 0.x and live under `experimental/packages/`.
- Folder names drop the scope: `opentelemetry-sdk-node/` is `@opentelemetry/sdk-node` and `opentelemetry-instrumentation-http/` is `@opentelemetry/instrumentation-http`.
- "Zero-code" (automatic) instrumentation means the `register` entry point plus `OTEL_*` environment variables. "Code-based" (manual) instrumentation means using the API directly.
- Signal names: traces, metrics, logs, baggage, profiles. Exporter protocol values: `grpc`, `http/protobuf`, `http/json`.
- opentelemetry.io pages may lag the SDK. Where they disagree, trust the package README at this tag. Tabbed code samples on those pages appear as **TypeScript** / **JavaScript** sections.
